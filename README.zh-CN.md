# 博士答辩 PPT

**简体中文** · [English](README.md) · [模板预览](assets/preview.jpg) · [下载完整 ZIP](https://github.com/Jinghao-coding/phd-defense-ppt/archive/refs/heads/main.zip)

`phd-defense-ppt` 是一个帮助你准备博士答辩的 Codex 技能。它从论文提炼总问题，梳理各项工作的关系，逐页核对结论与证据，再按讲述顺序编写演讲者备注和备答页。

**可以使用任意模板。** 沿用学校母版、局部修改现稿，或从空白页面开始都可以。页面、图中标签和讲稿可以分别指定语言。下方模板和 [FigWeft](https://github.com/Jinghao-coding/figweft) 均按需选用。

## 在 Codex 中使用

首次安装时，在终端运行以下命令。

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Jinghao-coding/phd-defense-ppt.git "$HOME/.agents/skills/phd-defense-ppt"
```

也可以下载并解压 ZIP，将解压后的文件夹改名为 `phd-defense-ppt`，放到 `~/.agents/skills/` 下。确认技能入口为 `~/.agents/skills/phd-defense-ppt/SKILL.md`。打开新的 Codex 会话，提供论文、现稿或模板后即可使用。

**从论文规划一场答辩**

> 用 $phd-defense-ppt 帮我准备 20 分钟的博士答辩，沿用学院模板。请逐页列出要讲清的结论、论文出处、配图和预计用时。把可能被追问的推导放到备答页。

**对照现稿修改讲稿**

> 用 $phd-defense-ppt 只改第 4 到 8 页的备注，保留英文页面。中文讲稿要顺着指图顺序讲清因果，检查第 3 页到第 4 页、第 8 页到第 9 页的衔接。

## 中英文模板与示例

两套模板用同一组虚构的公交调度数据，分别演示怎样讲透一个问题、怎样串起多项研究。只需要模板时，可以直接用 PowerPoint 打开以下文件。

| 讲述方式 | 中文 | English |
| --- | --- | --- |
| 围绕一个研究问题展开 · 12 页 | [模板](assets/focus-zh.potx?raw=1) · [示例](assets/focus-zh.pptx?raw=1) | [Template](assets/focus-en.potx?raw=1) · [Example](assets/focus-en.pptx?raw=1) |
| 用研究框架串起多项工作 · 17 页 | [模板](assets/framework-zh.potx?raw=1) · [示例](assets/framework-zh.pptx?raw=1) | [Template](assets/framework-en.potx?raw=1) · [Example](assets/framework-en.pptx?raw=1) |
| 水样检测与现场问答 · 6 页 | [示例](assets/examples/water-lab-zh.pptx?raw=1) | [Example](assets/examples/water-lab-en.pptx?raw=1) |

打开 **POTX** 后，在“开始 → 新建幻灯片”中选择版式。每份模板提供 12 种版式，可自行增删。**PPTX** 示例均含逐页讲稿。建议对照研究框架示例的第 4、5 页，看已有方法和未解问题如何逐行对应。再翻到第 6、7 页，看如何从研究全貌过渡到当前工作。

<details>
<summary>展开查看两套公交调度示例</summary>

![两套中英文答辩示例中的结果图、方案对照和研究框架](assets/preview.jpg)

</details>

## 一个算例如何引出答辩追问

三个监测站同时送来水样，共用一台检测仪。**两种顺序都在第 11 分钟完成检测，谁能更早拿到报告？** 顺着每个色块的右端，就能读出对应站点拿到报告的时刻。

![先检测大批次时，三个站点分别在第 8、10、11 分钟拿到报告。先检测小批次时，出报告的时刻变为第 1、3、11 分钟。](assets/examples/figures/time-zh.svg)

在这个虚构算例中，三站的平均等待时间从约 9.67 分钟降到 5 分钟，A 站却多等了 3 分钟。第 6 页接着回答评委可能提出的问题。如果 A 站最迟要在第 9 分钟拿到报告，怎样安排才能让三站的平均等待时间最短？

[中英对照预览](assets/examples/preview.jpg) · [查看原始假设和数据](assets/examples/water-lab.tex) · [下载 draw.io 时间线](assets/examples/figures/time-zh.drawio?raw=1)

### 按需使用 FigWeft 绘图

水样示例附有用 FigWeft 绘制的[流程图和时间线源文件](references/water-lab.md)。每幅复杂配图在 PPT 中只占一个图片对象。修改时可以编辑 SVG 或 draw.io 图源，再替换整图。表格仍可直接在 PowerPoint 中修改。

已安装 FigWeft 时，可以让 Codex 根据论文方法部分绘制流程图，逐条核对箭头与原文，再放入现有母版。没有安装时，可以沿用原图、项目绘图脚本或其他编辑工具。详见 [FigWeft 集成说明](references/figweft-integration.md)。

## 在本地检查文稿

可选的只读检查脚本仅依赖 Python 3.9 及以上版本的标准库。在仓库根目录运行以下命令。

```sh
python3 scripts/inspect_pptx.py assets/examples/water-lab-zh.pptx --require-notes
python3 scripts/inspect_pptx.py assets/framework-zh.potx --json
```

脚本会列出版式、隐藏页、备注情况和组内对象数量。只改讲稿时，还可以对照原稿和已确认的文字检查修改范围。换行、遮挡和投影可读性需要结合渲染后的页面核对。

[答辩主线](references/narrative-design.md) · [模板使用说明](references/templates.md) · [英文与双语答辩](references/english-defense.md) · [讲稿与备答](references/speaker-notes.md) · [交付检查](references/inspection.md) · [技能入口](SKILL.md)
