# 博士答辩 PPT

**简体中文** · [English](README.md) · [在 Codex 中使用](#在-codex-中使用) · [中英文模板](#中英文模板与示例) · [下载完整 ZIP](https://github.com/Jinghao-coding/phd-defense-ppt/archive/refs/heads/main.zip)

`phd-defense-ppt` 帮你从学位论文组织一场答辩，串起研究问题、方法与证据，并按指图顺序写好逐页讲稿。可以沿用学校模板，也可以从空白页开始。

## 48 页完整答辩示例 · 多路检索请求的协同调度方法研究

**[下载可编辑 PPTX](assets/examples/retrieval-defense-zh.pptx?raw=1)** · [在线阅读完整 PDF](docs/retrieval-defense-zh.pdf) · [12 页选览](assets/examples/retrieval-defense-zh.jpg) · [逐页讲法与复算说明](references/retrieval-defense.md) · [仿真脚本](scripts/simulate_retrieval.py)

**图像检索在第 5 毫秒就结束了，为什么用户要等到第 12 毫秒？** 从一次图文查询出发，四项研究依次讨论分支顺序、请求交错、检索排队和时长估计。

[![第 3、10、26、36 页分别展示研究背景、总体研究框架、执行时间轴和实验结果。点击阅读完整答辩。](docs/retrieval-defense-preview.jpg)](docs/retrieval-defense-zh.pdf)

**43 页主讲，5 页备答，逐页附讲稿。** 第 7、8 页逐行对照研究现状和关键挑战，第 10 页提出四个问题，第 40 页在同一张框架图上逐项回答。10 张原生图表均可编辑，合成负载实验可用 Python 复算。

## 在 Codex 中使用

首次安装时，在终端运行以下命令。

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Jinghao-coding/phd-defense-ppt.git "$HOME/.agents/skills/phd-defense-ppt"
```

也可以下载并解压 ZIP，将解压后的文件夹改名为 `phd-defense-ppt`，放到 `~/.agents/skills/` 下。确认技能入口为 `~/.agents/skills/phd-defense-ppt/SKILL.md`。打开新的 Codex 会话，提供论文、现稿或模板后即可使用。可分别指定页面、图签和讲稿的语言。

**从论文规划一场答辩**

> 用 $phd-defense-ppt 帮我准备 20 分钟的博士答辩，沿用学院模板。请逐页列出要讲清的结论、论文出处、配图和预计用时。把可能被追问的推导放到备答页。

**对照现稿修改讲稿**

> 用 $phd-defense-ppt 只改第 4 到 8 页的备注，保留英文页面。中文讲稿要顺着指图顺序讲清因果，检查第 3 页到第 4 页、第 8 页到第 9 页的衔接。

## 中英文模板与示例

两套模板用同一组虚构的公交调度数据，分别演示怎样讲透一个问题、怎样串起多项研究。只需要模板时，可以直接用 PowerPoint 打开以下文件。

| 讲述方式 | 中文 | English |
| --- | --- | --- |
| 图文检索短版 · 8 页 | [示例](assets/examples/retrieval-zh.pptx?raw=1) | [Example](assets/examples/retrieval-en.pptx?raw=1) |
| 围绕一个研究问题展开 · 12 页 | [模板](assets/focus-zh.potx?raw=1) · [示例](assets/focus-zh.pptx?raw=1) | [Template](assets/focus-en.potx?raw=1) · [Example](assets/focus-en.pptx?raw=1) |
| 用研究框架串起多项工作 · 17 页 | [模板](assets/framework-zh.potx?raw=1) · [示例](assets/framework-zh.pptx?raw=1) | [Template](assets/framework-en.potx?raw=1) · [Example](assets/framework-en.pptx?raw=1) |
| 水样检测与现场问答 · 6 页 | [示例](assets/examples/water-lab-zh.pptx?raw=1) | [Example](assets/examples/water-lab-en.pptx?raw=1) |

打开 **POTX** 后，在“开始 → 新建幻灯片”中选择版式。每份模板提供 12 种版式，可自行增删。**PPTX** 示例均含逐页讲稿。建议对照研究框架示例的第 4、5 页，看已有方法和未解问题如何逐行对应。再翻到第 6、7 页，看如何从研究全貌过渡到当前工作。

<details>
<summary>展开查看两套公交调度示例</summary>

![两套中英文答辩示例中的结果图、方案对照和研究框架](assets/preview.jpg)

</details>

## 图文检索短版 · 8 页

**图像检索先结束，为什么用户还要等？** 第一种顺序让图像分支在 5 ms 时返回，完整请求却要等 12 ms。换一下编码顺序，图像结果晚了 2 ms，完整请求反而早了 2 ms。

[中文 PPTX](assets/examples/retrieval-zh.pptx?raw=1) · [English PPTX](assets/examples/retrieval-en.pptx?raw=1) · [逐页讲法与推导](references/retrieval.md)

![图文检索的六页正文从依赖关系讲到执行时间、决策、结果和适用条件](assets/examples/retrieval-zh.jpg)

第 2、4 页保持节点位置，只突出决定完成时间的路径。第 3、5 页共用时间尺度，直接比较两次执行。第 6 页逐项计算，第 7 页改变一个条件，展示两条曲线何时相交。第 8 页回应两个检索共用 CPU 时的追问。所有时长均为教学假设。

## 在 PPT 里直接改图

如果已安装 [FigWeft](https://github.com/Jinghao-coding/figweft)，技能会优先用它绘制和调整科研图。检索和水样算例都用它绘制了原生图形。没有安装 FigWeft 也可以在 PowerPoint 中继续编辑。

- **改机制图**　在完整版第 4 页的选择窗格中选中 `文本检索`，移动节点时两端的连线会跟随。
- **改时间轴**　在第 26 页拖动单行表的列边界调整区间，保持三条轨道的刻度一致。更新受影响的数值、图例和讲稿。
- **改结果图**　在第 16 页选中折线图，用“图表设计 → 编辑数据”修改内嵌工作簿。

示例中文稿使用微软雅黑和 Times New Roman，英文稿使用 Arial。标题、加粗首句、图签和刻度分级设置。沿用已有模板时优先保留其格式。

[FigWeft 集成](references/figweft-integration.md) · [字体与版式](references/typography.md) · [水样检测预览](assets/examples/preview.jpg) · [水样检测图源](references/water-lab.md)

## 在本地检查文稿

可选的只读检查脚本仅依赖 Python 3.9 及以上版本的标准库。在仓库根目录运行以下命令。

```sh
python3 scripts/inspect_pptx.py assets/examples/retrieval-defense-zh.pptx --figures --require-notes
python3 scripts/inspect_pptx.py assets/framework-zh.potx --json
```

脚本会列出版式、隐藏页、备注情况和组内对象数量。加上 `--figures` 可逐页查看连线绑定、图表工作簿和字体声明。只改讲稿时，还可以对照原稿和已确认的文字检查修改范围。换行、遮挡和投影可读性需要结合渲染后的页面核对。

[答辩主线](references/narrative-design.md) · [模板使用说明](references/templates.md) · [英文与双语答辩](references/english-defense.md) · [讲稿与备答](references/speaker-notes.md) · [交付检查](references/inspection.md) · [技能入口](SKILL.md)

本项目采用 [MIT 许可证](LICENSE)。
