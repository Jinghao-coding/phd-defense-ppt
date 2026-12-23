#!/usr/bin/env python3
"""Reproduce the synthetic scheduling study with Python 3.9+ and no dependencies.

Each batch arrives at zero. The GPU never idles. The next available CPU
takes the oldest ready branch. Times are in ms. No planning time is charged.
The program prints a JSON report and never accesses the network or local data.
"""

import json
from itertools import permutations
from math import ceil, factorial
from random import Random
from statistics import mean

SEED = 20261223
BATCHES = 300
BASE = tuple(range(6))
ORDERS = list(permutations(BASE))
BLOCKS = [o for o in ORDERS if all(o[j] // 2 == o[j + 1] // 2 for j in (0, 2, 4))]


def finish(order, p, q, cores):
    """Return the finish time of each branch in original branch order."""
    gpu = 0
    free = [0] * cores
    out = [0] * len(p)
    for i in order:
        gpu += p[i]
        if cores >= len(p):
            out[i] = gpu + q[i]
        else:
            cpu = free.index(min(free))
            free[cpu] = out[i] = max(free[cpu], gpu) + q[i]
    return out


def requests(order, p, q, cores):
    t = finish(order, p, q, cores)
    return [max(t[i], t[i + 1]) for i in (0, 2, 4)]


def score(order, p, q, cores):
    return sum(requests(order, p, q, cores))


def best(orders, p, q, cores):
    # min breaks ties in candidate order, recorded in the guide.
    return min(orders, key=lambda o: score(o, p, q, cores))


def summary(rows):
    values = sorted(x for row in rows for x in row)
    return {
        "avg": mean(values),
        "p95": values[ceil(0.95 * len(values)) - 1],
        "last": mean(max(row) for row in rows),
    }


def single(rng):
    rows = []
    for n in (2, 3, 4, 5, 6):
        costs = {key: [] for key in ["input", "gpu", "long", "optimal"]}
        for _ in range(BATCHES):
            p = [rng.randint(1, 5) for i in range(n)]
            q = [rng.randint(1, 12) for i in range(n)]
            a = list(range(n))
            for key, order in [
                ("input", a),
                ("gpu", sorted(a, key=p.__getitem__)),
                ("long", sorted(a, key=lambda i: -q[i])),
            ]:
                costs[key].append(max(finish(order, p, q, n)))
            costs["optimal"].append(
                min(max(finish(o, p, q, n)) for o in permutations(a))
            )
        assert costs["long"] == costs["optimal"]
        rows.append(
            dict(
                branches=n,
                permutations=factorial(n),
                **{k: mean(v) for k, v in costs.items()},
                wins=sum(x < y for x, y in zip(costs["long"], costs["input"])),
            )
        )
    return rows


def insert(order, p, q):
    variants = [order]
    for i in BASE:
        rest = order[:i] + order[i + 1 :]
        for j in BASE:
            if i != j:
                variants.append(rest[:j] + (order[i],) + rest[j:])
    return best(variants, p, q, 6)


def batch_study(rng):
    strategies = [
        "input",
        "global_long",
        "short_block",
        "best_block",
        "one",
        "two",
        "all",
    ]
    measures = {key: [] for key in strategies}
    pools = [1, 2, 3, 4, 6]
    sizes = [1, 4, 16, 64, 720]
    queues = {m: {k: [] for k in sizes} for m in pools}
    for _ in range(BATCHES):
        p = [rng.randint(1, 5) for i in BASE]
        q = [rng.randint(1, 12) for i in BASE]
        ranking = sorted(ORDERS, key=lambda o: score(o, p, q, 6))
        short = sorted([0, 2, 4], key=lambda i: p[i] + p[i + 1])
        order = tuple(i for j in short for i in sorted([j, j + 1], key=lambda b: -q[b]))
        one = insert(order, p, q)
        candidates = [
            BASE,
            sorted(BASE, key=lambda i: -q[i]),
            order,
            best(BLOCKS, p, q, 6),
            one,
            insert(one, p, q),
            ranking[0],
        ]
        for key, plan in zip(strategies, candidates):
            measures[key].append(requests(plan, p, q, 6))
        for m in pools:
            if m == 6:
                for k in sizes:
                    queues[m][k].append(measures["all"][-1])
                continue
            pos = 0
            low = float("inf")
            chosen = None
            for k in sizes:
                for o in ranking[pos:k]:
                    row = requests(o, p, q, m)
                    if sum(row) < low:
                        low, chosen = sum(row), row
                queues[m][k].append(chosen)
                pos = k
    # Check the block-exchange argument against all 48 contiguous orders.
    assert list(map(sum, measures["short_block"])) == list(
        map(sum, measures["best_block"])
    )
    ref = [sum(r) for r in measures["all"]]
    grouped = {
        key: dict(
            **summary(rows),
            matches=sum(sum(r) == v for r, v in zip(rows, ref)),
            last_worse=sum(max(r) < max(b) for r, b in zip(rows, measures["all"])),
        )
        for key, rows in measures.items()
    }
    limited = {
        m: {
            k: dict(
                **summary(rows),
                matches=sum(sum(a) == sum(b) for a, b in zip(rows, ms[720])),
                requests_later_than_k1=sum(
                    x > y for a, b in zip(rows, ms[1]) for x, y in zip(a, b)
                ),
            )
            for k, rows in ms.items()
        }
        for m, ms in queues.items()
    }
    return grouped, limited


def predict(rng):
    cases = ["stable", "shift"]
    models = ["recent", "two", "four", "adaptive", "oracle"]
    thresholds = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5]
    sensitivity = {s: {str(t): [] for t in thresholds} for s in cases}
    switches = {s: 0 for s in cases}
    results = {s: {k: [] for k in models} for s in cases}
    abs_error = {s: {k: [] for k in models} for s in cases}
    for _ in range(BATCHES):
        p = [rng.randint(1, 5) for i in BASE]
        center = [rng.randint(3, 10) for i in BASE]
        noise = [[rng.randint(-2, 2) for i in BASE] for _ in range(5)]
        for s in cases:
            samples = [
                [
                    (13 - c if s == "shift" and j >= 3 else c) + noise[j][i]
                    for i, c in enumerate(center)
                ]
                for j in range(5)
            ]
            true = samples[-1]
            # Training-free trigger: compare six branch durations with their previous means.
            shift = mean(
                abs(samples[3][i] - mean(row[i] for row in samples[:3])) for i in BASE
            )
            short = shift > 2
            switches[s] += int(short)
            for key, window in zip(models, [1, 2, 4, 1 if short else 4, 0]):
                estimated = (
                    [
                        sum(row[i] for row in samples[4 - window : 4]) / window
                        for i in BASE
                    ]
                    if window
                    else true
                )
                plan = best(ORDERS, p, estimated, 2)
                results[s][key].append(requests(plan, p, true, 2))
                abs_error[s][key].extend(abs(x - y) for x, y in zip(estimated, true))
            for t in thresholds:
                choice = "recent" if shift > t else "four"
                sensitivity[s][str(t)].append(results[s][choice][-1])

    def tally(s, k):
        row = results[s][k]
        recent = results[s]["recent"]
        return dict(
            **summary(row),
            mae=mean(abs_error[s][k]),
            better=sum(sum(x) < sum(y) for x, y in zip(row, recent)),
            worse=sum(sum(x) > sum(y) for x, y in zip(row, recent)),
            equal_optimal=sum(
                sum(x) == sum(y) for x, y in zip(row, results[s]["oracle"])
            ),
        )

    return {
        s: dict(
            {k: tally(s, k) for k in models},
            switches=switches[s],
            sensitivity={k: summary(rows)["avg"] for k, rows in sensitivity[s].items()},
        )
        for s in cases
    }


def running_example():
    p, q = [2] * 6, [8, 3, 3, 2, 6, 2]
    ranking = sorted(ORDERS, key=lambda o: score(o, p, q, 6))
    plans = [BASE, sorted(BASE, key=lambda i: -q[i]), insert(BASE, p, q)]
    plans += [best(ranking[:k], p, q, 2) for k in (1, 4, 64)]
    return [
        {
            "order": [i + 1 for i in o],
            "rank": ranking.index(tuple(o)) + 1,
            "independent": requests(o, p, q, 6),
            "two_cores": requests(o, p, q, 2),
        }
        for o in plans
    ]


def main():
    assert len(BLOCKS) == 48 and len(ORDERS) == 720
    assert finish([0, 1], [2, 2], [8, 3], 2) == [10, 7]
    assert finish([1, 0], [2, 2], [8, 3], 2) == [12, 5]
    a = single(Random(SEED))
    b, c = batch_study(Random(SEED + 1))
    d = predict(Random(SEED + 2))
    print(
        json.dumps(
            {
                "seed": SEED,
                "batches": BATCHES,
                "single": a,
                "batch": b,
                "queues": c,
                "estimates": d,
                "example": running_example(),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
