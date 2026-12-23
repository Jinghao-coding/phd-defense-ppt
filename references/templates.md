# 可选模板与示例 / Optional PowerPoint templates

已有模板时，直接使用自己的文件。也可以从空白页设计，或只参考下面某一页的讲法。页面语言、讲稿语言和视觉风格都可以分别指定。

Use your own template, start from scratch, or borrow a single idea from the examples. Choose the language of the slides and speaker notes independently.

| 组织方式 / Approach | 中文空白模板 | 中文示例 | English template | English example |
| --- | --- | --- | --- | --- |
| 问题讲解 / Research question | [POTX](../assets/focus-zh.potx) | [12 页 PPTX](../assets/focus-zh.pptx) | [POTX](../assets/focus-en.potx) | [12 slides](../assets/focus-en.pptx) |
| 研究框架 / Research framework | [POTX](../assets/framework-zh.potx) | [17 页 PPTX](../assets/framework-zh.pptx) | [POTX](../assets/framework-en.potx) | [17 slides](../assets/framework-en.pptx) |

[对照预览 / Preview both approaches](../assets/preview.jpg)

[完整博士答辩示例 / Full defense in Chinese](retrieval-defense.md)从一条图文检索请求讲到四项研究和合成仿真。可查看 [48 页 PPTX](../assets/examples/retrieval-defense-zh.pptx)、[12 页选览](../assets/examples/retrieval-defense-zh.jpg)和[实验脚本](../scripts/simulate_retrieval.py)。

[图文检索算例](retrieval.md)演示如何从依赖图和时间轴讲到可复算的结果与适用范围。下载 [中文 PPTX](../assets/examples/retrieval-zh.pptx) 或 [English PPTX](../assets/examples/retrieval-en.pptx)。[字体与版式](typography.md)列出可随模板调整的字号层次。

另有带流程图、执行时间线和备答页的[水样检测算例 / Laboratory example](water-lab.md)，可直接下载[中文 PPTX](../assets/examples/water-lab-zh.pptx) 或 [English PPTX](../assets/examples/water-lab-en.pptx)。

[English slide and speaker note prompts](english-defense.md)

## 怎样借用这两套示例

- **问题讲解**　从第 3、4 页看同一个现象为什么会引出研究问题。第 6、7 页先算理想方案，再根据约束比较可行方案。第 8、9 页换到乘客视角，说明谁受益、谁多等、何时总体受益。可以只借用其中一组对照。
- **研究框架**　第 4、5 页保持行序，用相同对象串起已有办法和未解问题。第 6 页给出全图，第 7、9、12 页只突出正在讲的研究。第 16 页沿用相同列序，把问题换成证据和结论。复制示例中的原生表格即可保留配色。可按实际研究数量增减行列，短报告可省去导航页。

每份 `.potx` 从一张待填的封面开始。在 PowerPoint 的“开始 → 新建幻灯片”下拉菜单中选择版式。12 种版式包括封面、提纲、现状与问题对照、总体框架与分节导航、数据与条件、结果图与解读、公式与机制、大图与说明、双图对照、成果与个人贡献、致谢与答疑、空白。按需增删或自建版式。

每份 `.pptx` 包含可编辑的文字、表格、图表和逐页演讲者备注。上表四份示例共用一个[虚构公交算例](defense-example.md)。复用示例时先另存副本，替换文字、图表内嵌工作簿及来源说明，重写备注。若目标软件无法读取模板，可从示例副本开始。换字体或语言后检查换行和投影效果。

## How to use the examples

- **Research question.** Slides 3–4 show why the average can hide a long wait. Slides 6–7 compare an ideal solution with feasible choices. Slides 8–9 identify who gains, who loses and when the total wait falls.
- **Research framework.** Slides 4–5 keep the same row order to connect each measure to a question it leaves open. Slide 6 introduces the full table. Slides 7, 9 and 12 highlight one column at a time. Slide 16 uses the same columns to summarize the evidence. Copy the editable table to retain its formatting. Add or remove studies as needed.

Open a `.potx` to start with an empty title slide. Use **Home → New Slide** to choose from 12 named layouts, including figures, comparisons, equations, results, publications and a blank slide. You can add your own layouts.

Each `.pptx` includes editable text, tables, charts and speaker notes. The bus schedules are fictional. Save a copy before editing. Replace the example data in each chart’s embedded workbook, update the source notes and rewrite the speaker notes. If your editor cannot open a template, start with the matching example. Check line breaks after changing languages or fonts.

## 调用示例 / Example prompts

> 用 $phd-defense-ppt 沿用我上传的学院模板，把两项研究的已有方法和未解问题逐项对齐。用中文写讲稿，保留图中的英文术语。

> Use $phd-defense-ppt to design a 15-minute defense from scratch. Use English slides and Chinese speaker notes. Organize the talk around the main finding and one counterexample.
