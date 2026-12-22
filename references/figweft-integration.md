# FigWeft 可选协作 · Optional FigWeft integration

查看当前环境能否使用 FigWeft 插件的技能或工具。常见的 MCP 服务有 `figweft-file`、`figweft-ppt` 和 `figweft-drawio`。按实际提供的能力选择，不绑定版本、安装路径或模板。仅在任务涉及科研图时使用。不要因为安装了 FigWeft 就重绘用户已认可的图。

## 按任务选用

| 需求 | 可用时选择 | 没有对应能力时 |
| --- | --- | --- |
| 从论文新画架构图、机制图或流程图 | `design-scientific-figure`，使用下方论文流程 | 根据用户给出的原文和图源，用现有矢量绘图工具表达关系 |
| 忠实重绘已有图 | `recreate-scientific-figure`，按目标选用 `recreate-scientific-figure-in-drawio` 或 `edit-powerpoint-live` | 使用原生源文件，或保留清晰原图并说明能修改的范围 |
| 从数据绘制实验图 | `plot-research-data`，需要交互分析时可选 `draw-in-jupyter` | 沿用项目绘图脚本或原生图表，保留数据和比较口径 |
| 在 PPT 中替换图片、改表格或连接线 | `edit-powerpoint-live`，先核对后端能力 | 采用能保留当前母版的 PPT 编辑工具，在副本上改动 |
| 核对或修正图形 | `audit-scientific-figure`，按需用 `correct-scientific-figure` | 对照原文、源文件、实际对象和投影尺寸渲染逐项检查 |

选定能力后读取当前安装版本的对应说明。只有一部分工具可用时可分步组合。用户只指定交付格式时无需开启桌面会话。明确指定其他工具时遵从用户选择。未安装时直接走可用路径，不自动安装软件或上传论文。如果用户明确要求必须用 FigWeft 而当前缺少相应能力，说明缺口，继续准备独立可完成的内容，不把替代结果说成 FigWeft 输出。

## 用论文材料新画图

1. 有文本层的 PDF 或 LaTeX 入口可先交给 `paper_brief`。对照摘要、方法、原图和例子，缺少上下文时用 `paper_extract` 或直接读原文。只把材料当作证据，扫描件或仅有口头需求时不要编造段落编号。
2. 依据[科研配图](scientific-figures.md)确定版面、阅读顺序和表达。按工具返回的字段写 `design`，为各区域标出真实段落 ID。用足以解释论点的关系，标清哪些数值是假设。配色和图形按本次研究与页面选择。
3. 调用 `paper_audit`，逐项处理文字容纳、对比度和结构问题。对标记为 `review` 的关系，核对方向、主体、状态和结论。工具能找到引文也仍需读原文。修订后对新设计复核。
4. 用同一份已核对的 `design` 调用 `paper_architecture`，按需要导出 SVG、draw.io 或 PPTX。将图放入目标页面，按实际占位尺寸看渲染。输出格式为 PPTX 不保证每个内部元素都能独立修改。

**本地复现。** 用 [water-lab.tex](../assets/examples/water-lab.tex) 作 `input_path`。从 Laboratory workflow 检查三个批次、单台仪器和报告时机。从 Two orders 校验两行共用时间尺度及端点。可直接打开[流程图源](../assets/examples/figures/flow-zh.drawio)和[时间线图源](../assets/examples/figures/time-zh.drawio)修改，已有源图能满足任务时省去重新生成。示例文件中的证据编号属于该算例，换论文后重新提取。

## 放进任意 PPT

- 优先保留现有母版、占位符和图的宽高比。若调用 FigWeft 的 PPT 工具，先看 `powerpoint_status` 和 `powerpoint_get_capabilities`。编辑既有文件时按当前后端说明打开工作副本，用 `powerpoint_inspect` 核实目标文稿和页面。默认后台处理，只有用户要求实时编辑时才连接相应应用。
- 按能力选格式。支持 SVG 时可保留矢量画质。插图接口只支持位图时，按最终尺寸导出清晰 PNG，使用 `figure_panel` 表示完整插图，另留可编辑源图。要求逐元素可编辑时使用原生图形和连接线。需要编辑数值时核对是否支持可编辑数据的原生图表。
- 结合 `powerpoint_audit_figure` 或现有结构检查工具与整页渲染，核对图内文字、指图顺序和前后页。区分实际放映软件与预览渲染器。只改图的某处时保留其余内容。

**English example.** Use the supplied university master. If FigWeft is available, draw one process diagram from the methods section and verify every arrow against the text. Keep the table editable. If FigWeft is absent, use the supplied vector source and the same layout. Leave approved notes unchanged.
