# PhD Defense PPT

**English** · [简体中文](README.zh-CN.md) · [Use in Codex](#try-it-in-codex) · [Templates](#powerpoint-templates-and-examples) · [Download ZIP](https://github.com/Jinghao-coding/phd-defense-ppt/archive/refs/heads/main.zip)

`phd-defense-ppt` is a Codex skill for turning a dissertation into a talk. Connect each research question to a method and its evidence, then write speaker notes that follow the figures. Use any slide master or start from scratch.

## A full 48-slide defense in Chinese · Scheduling multimodal search requests

**[Download editable PPTX](assets/examples/retrieval-defense-zh.pptx?raw=1)** · [Read all 48 slides as a PDF](docs/retrieval-defense-zh.pdf) · [Preview 12 slides](assets/examples/retrieval-defense-zh.jpg) · [Slide guide in Chinese](references/retrieval-defense.md) · [Simulation code](scripts/simulate_retrieval.py)

**Image search finishes in 5 ms. Why does the user wait 12 ms?** Four studies follow a text-and-image query as the service chooses which input to encode first, interleaves requests, queues work on shared CPU cores and estimates search times.

[![Slides 3, 10, 26 and 36 show the motivating query, research framework, execution timeline and experimental results. Open the full PDF.](docs/retrieval-defense-preview.jpg)](docs/retrieval-defense-zh.pdf)

**43 main slides and five backup slides, all with speaker notes.** Slides 7 and 8 pair prior work with open questions. Slide 10 maps out four studies, and slide 40 returns to the same diagram with the answers. Edit the ten charts in PowerPoint or reproduce the synthetic experiments in Python.

## Try it in Codex

For a new installation, run the following in a terminal.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Jinghao-coding/phd-defense-ppt.git "$HOME/.agents/skills/phd-defense-ppt"
```

Alternatively, extract the ZIP, rename the extracted folder to `phd-defense-ppt` and put it in `~/.agents/skills/`. Check that `phd-defense-ppt/SKILL.md` sits directly inside the skill folder. Start a new Codex session and attach your dissertation, deck or template. You can choose the languages of the slides, figure labels and speaker notes separately.

**Plan a talk**

> Use $phd-defense-ppt to plan a 20-minute defense using my university template. For each slide, give the claim, its source in the dissertation, the visual and the time needed. Move detailed derivations to backup slides.

**Rehearse an existing deck**

> Use $phd-defense-ppt to revise only the speaker notes on slides 4–8. Keep the English slides intact. Write Chinese notes that follow the order in which I point to the figure. Check the transitions from slide 3 and into slide 9.

## PowerPoint templates and examples

The two templates use the same fictional bus schedules. Compare them to see how the order of the argument changes. You can open these files directly in PowerPoint without installing the skill.

| Approach | English | 中文 |
| --- | --- | --- |
| Short search example · 8 slides | [Example](assets/examples/retrieval-en.pptx?raw=1) | [示例](assets/examples/retrieval-zh.pptx?raw=1) |
| One research question · 12 slides | [Template](assets/focus-en.potx?raw=1) · [Example](assets/focus-en.pptx?raw=1) | [模板](assets/focus-zh.potx?raw=1) · [示例](assets/focus-zh.pptx?raw=1) |
| Multiple studies · 17 slides | [Template](assets/framework-en.potx?raw=1) · [Example](assets/framework-en.pptx?raw=1) | [模板](assets/framework-zh.potx?raw=1) · [示例](assets/framework-zh.pptx?raw=1) |
| Lab experiment and Q&A · 6 slides | [Example](assets/examples/water-lab-en.pptx?raw=1) | [示例](assets/examples/water-lab-zh.pptx?raw=1) |

Open a **POTX** and use **Home → New Slide** to choose from 12 layouts. Each **PPTX** includes speaker notes. In the 17-slide deck, compare slides 4 and 5 to see how each existing approach leads to an open question. Slides 6 and 7 show how to introduce the studies and then focus on one.

<details>
<summary>Preview the two bus scheduling decks</summary>

![Chinese and English slides with a chart, comparison tables and a study overview](assets/preview.jpg)

</details>

## An eight-slide example

**Why does the user still have to wait when image search finishes early?** In the first schedule the image result is ready at 5 ms, yet the request takes 12 ms. Reversing the encoding order delays the image result by 2 ms and delivers the complete response 2 ms sooner.

[English PPTX](assets/examples/retrieval-en.pptx?raw=1) · [中文 PPTX](assets/examples/retrieval-zh.pptx?raw=1) · [Assumptions and calculations](references/retrieval.md)

![Six slides trace a search request through the dependency graph, two schedules, the calculation and a sensitivity analysis](assets/examples/retrieval-en.jpg)

Slides 2 and 4 keep the same nodes in place to show which path matters. Slides 3 and 5 put both schedules on the same scale. Slide 6 checks the arithmetic. Slide 7 varies one input to find the crossover. Slide 8 answers a committee question about sharing a CPU core. All timings are hypothetical.

## Edit the figures in PowerPoint

For new diagrams and figure edits, the skill prefers [FigWeft](https://github.com/Jinghao-coding/figweft) when available. The retrieval and lab examples use native PowerPoint objects drawn with FigWeft. You can edit them without the plugin.

- **Diagram** — On slide 4 of the full defense, select `文本检索` (text search) in the Selection Pane. Move it to see both connectors follow.
- **Timeline** — On slide 26, drag a cell boundary in a resource row to adjust the interval. Keep the shared scale and update the related numbers and notes.
- **Results** — Select the line chart on slide 16 and use **Chart Design → Edit Data** to change the embedded workbook.

The English examples use Arial. The Chinese retrieval and lab decks pair Microsoft YaHei with Times New Roman. A supplied slide master takes priority.

[FigWeft integration](references/figweft-integration.md) · [Typography](references/typography.md) · [Lab slide preview](assets/examples/preview.jpg) · [Lab figure sources](references/water-lab.md)

## Check a deck locally

The optional read-only inspector uses the Python 3.9+ standard library. From the repository root, try these commands.

```sh
python3 scripts/inspect_pptx.py assets/examples/retrieval-defense-zh.pptx --figures --require-notes
python3 scripts/inspect_pptx.py assets/framework-en.potx --json
```

It reports layouts, hidden slides, speaker notes and objects inside groups. Use `--figures` to see connector bindings, chart workbooks and declared fonts. For notes-only revisions, it can compare the deck with an original and approved text. Review rendered slides for wrapping, overlap and legibility.

[English and bilingual defenses](references/english-defense.md) · [Template guide](references/templates.md) · [Inspection guide](references/inspection.md) · [Skill instructions](SKILL.md)

Released under the [MIT License](LICENSE).
