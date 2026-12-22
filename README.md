# PhD Defense PPT

**English** · [简体中文](README.zh-CN.md) · [Preview the slides](assets/preview.jpg) · [Download ZIP](https://github.com/Jinghao-coding/phd-defense-ppt/archive/refs/heads/main.zip)

A Codex skill for turning a dissertation into a talk. Trace each claim to the evidence, decide what belongs in the main talk, and prepare speaker notes and backup slides for committee questions.

**Bring any template.** Keep your university’s slide master, revise an existing deck, or start from a blank slide. Choose the languages of the slides, figures and notes independently. The templates below and [FigWeft](https://github.com/Jinghao-coding/figweft) are optional.

## Try it in Codex

For a new installation, run the following in a terminal.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Jinghao-coding/phd-defense-ppt.git "$HOME/.agents/skills/phd-defense-ppt"
```

Alternatively, extract the ZIP, rename the extracted folder to `phd-defense-ppt` and put it in `~/.agents/skills/`. Check that `phd-defense-ppt/SKILL.md` sits directly inside the skill folder. Start a new Codex session and attach your dissertation, deck or template.

**Plan a talk**

> Use $phd-defense-ppt to plan a 20-minute defense using my university template. For each slide, give the claim, its source in the dissertation, the visual and the time needed. Move detailed derivations to backup slides.

**Rehearse an existing deck**

> Use $phd-defense-ppt to revise only the speaker notes on slides 4–8. Keep the English slides intact. Write Chinese notes that follow the order in which I point to the figure. Check the transitions from slide 3 and into slide 9.

## PowerPoint templates and examples

Both approaches use the same fictional bus schedules. Compare them to see how the order of the argument changes. You can open these files directly in PowerPoint without installing the skill.

| Approach | English | 中文 |
| --- | --- | --- |
| One research question · 12 slides | [Template](assets/focus-en.potx?raw=1) · [Example](assets/focus-en.pptx?raw=1) | [模板](assets/focus-zh.potx?raw=1) · [示例](assets/focus-zh.pptx?raw=1) |
| Multiple studies · 17 slides | [Template](assets/framework-en.potx?raw=1) · [Example](assets/framework-en.pptx?raw=1) | [模板](assets/framework-zh.potx?raw=1) · [示例](assets/framework-zh.pptx?raw=1) |
| Lab experiment and Q&A · 6 slides | [Example](assets/examples/water-lab-en.pptx?raw=1) | [示例](assets/examples/water-lab-zh.pptx?raw=1) |

Open a **POTX** and use **Home → New Slide** to choose from 12 layouts. Each **PPTX** includes speaker notes. In the 17-slide deck, compare slides 4 and 5 to see how each existing approach leads to an open question. Slides 6 and 7 show how to introduce the studies and then focus on one.

<details>
<summary>Preview the two bus scheduling decks</summary>

![Chinese and English slides with a chart, comparison tables and a study overview](assets/preview.jpg)

</details>

## How to explain a result

Three stations send water samples to one analyzer. **Both schedules finish in 11 minutes. Does anyone get a report sooner?** Follow the right edge of each colored block.

![The first schedule delivers reports at minutes 8, 10 and 11. The second delivers them at minutes 1, 3 and 11.](assets/examples/figures/time-en.svg)

In this fictional example, the mean wait across stations falls from 9.67 to 5 minutes, yet station A waits 3 minutes longer. Slide 6 takes a committee question one step further. If A needs its report by minute 9, which order works best?

[Preview the bilingual example](assets/examples/preview.jpg) · [Check the assumptions](assets/examples/water-lab.tex) · [Edit the figure in draw.io](assets/examples/figures/time-en.drawio?raw=1)

### Optional scientific figures

The lab example includes [SVG and draw.io sources](references/water-lab.md) created with FigWeft. Each complex diagram occupies one picture in the deck. Edit the source and replace that picture to keep the slide easy to maintain. Tables remain editable in PowerPoint.

If FigWeft is available, ask Codex to draw a new workflow from your methods section, verify each arrow against the text and preserve your slide master. Without it, use an existing figure, a plotting script or another editor. See the [integration guide](references/figweft-integration.md).

## Check a deck locally

The optional read-only inspector uses the Python 3.9+ standard library. From the repository root, try these commands.

```sh
python3 scripts/inspect_pptx.py assets/examples/water-lab-en.pptx --require-notes
python3 scripts/inspect_pptx.py assets/framework-en.potx --json
```

It reports layouts, hidden slides, speaker notes and objects inside groups. For notes-only revisions, it can compare the deck with an original and approved text. Review rendered slides for wrapping, overlap and legibility.

[English and bilingual defenses](references/english-defense.md) · [Template guide](references/templates.md) · [Inspection guide](references/inspection.md) · [Skill instructions](SKILL.md)
