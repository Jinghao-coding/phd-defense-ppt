# English and mixed-language defenses

Choose slide language, figure labels and speaker notes separately. Retain official program names and established technical terms. For a formal cover, “Doctoral Dissertation Defense” and “PhD Thesis Defense” are both usable. Follow the institution’s wording when supplied.

## From a dissertation to a talk

Start with a specific question the committee can answer by the end. State what each study contributes, where its evidence comes from and which assumptions affect the result. Keep the author's role distinct from the work of collaborators. Change the order of a translated sentence if that makes the spoken explanation easier to follow.

| Purpose | Slide wording | Spoken explanation |
| --- | --- | --- |
| Introduce a constraint | Three stations share one analyzer | All three batches arrive together. Once testing starts, the instrument stays with that batch until it finishes. |
| Explain a decision | Testing the smallest batch first changes who waits | Follow the right edge of each block. That is when the station gets its report. |
| Qualify a result | The mean falls to 5 minutes, but station A waits 3 minutes longer | The last report still goes out at minute eleven. The benefit depends on which waiting times matter. |
| Answer a question | A deadline changes the order | If A needs its report by minute nine, only one minute of work can go first. That leaves room for C. |

For Q&A, answer the question in the first sentence. Give the specific comparison or derivation and explain the limit of what it establishes. If asked about an untested condition, separate the observed result from the proposed test.

## Bilingual checks

- Keep a short glossary for repeated labels, symbols, units and baselines. Distinguish time spent testing from time until a report is ready. Preserve the difference between a percentage change and a change in percentage points.
- Match slides by meaning after translation. Reflow long English labels, check line breaks and subscripts, and inspect the chart legend at presentation size. Verify the numbers, uncertainty and scope in both languages.
- Use the requested language for surrounding material. Keep approved wording intact when the user only asks for an update to the other language.

## Walk through the evidence

In the [search example](retrieval.md), show the two paths first. Keep the same nodes on slides 2 and 4 and the same time scale on slides 3 and 5. Show both completion times before taking the maximum. Use the curve crossing on slide 7 to explain when the preferred order changes. On slide 8, change only the assumption that searches run on separate cores.

Prefer [FigWeft](figweft-integration.md) for new editable diagrams when it is available. Keep the labels inside native nodes, bind the connectors and retain the chart workbook. Check [typography](typography.md) in the target slide size.

## Ready-to-use prompts

> Use $phd-defense-ppt to prepare a 20-minute defense from my dissertation. Use the supplied master. Build the argument around the strongest result and its main limitation. Include English speaker notes and put derivations for committee questions after the closing slide.

> Use $phd-defense-ppt to review only the first five slides. Give replacement titles and explain how each slide leads to the next. Leave the file unchanged.

> Use $phd-defense-ppt to revise the speaker notes in Chinese for my English deck. Keep every visible slide unchanged. Check each transition against the adjacent slides.

> Use $phd-defense-ppt to illustrate the methods section. Use FigWeft if available. Keep the chart data editable, the existing aspect ratio and the reference terminology.

See [optional templates](templates.md) or the [worked laboratory example](water-lab.md).
