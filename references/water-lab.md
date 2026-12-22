# 水样检测算例 · A worked example in laboratory scheduling

[中文示例](../assets/examples/water-lab-zh.pptx) · [English example](../assets/examples/water-lab-en.pptx) · [中英对照预览 / Preview](../assets/examples/preview.jpg) · [假设与数据 / Source](../assets/examples/water-lab.tex)

三批水样同时到达，一台仪器要逐批检测。给三个监测站分别出报告时，先处理哪一批会影响谁？这是一组虚构的教学数据。文稿第 1–5 页用于讲述，第 6 页演示如何回应追问。两种语言均保留可编辑的文字、原生表格和逐页备注。

## 怎样讲清一个决策

| 页 | 讲述任务 | 核对依据 |
| --- | --- | --- |
| 2 | 用一个点代表一份水样。沿站点、仪器和报告的方向读图。 | Laboratory workflow 中三站各 8、2、1 份，整批执行且无切换开销。 |
| 3 | 沿色块右端读出报告时刻。按站点保留相同颜色和字母。 | Two orders 中两行端点依次为 8、10、11 和 1、3、11，单位均为分钟。 |
| 4 | 按站点对齐后再算平均，比较收益和代价。 | 站点等权。平均等待从 29/3 变为 15/3 分钟，A 站多等 3 分钟。 |
| 5 | 在环境监测的问题中，区分每份水样和每个监测站。 | Aggregation 中标记比例按水样为 3/11，按站点等权为 (25% + 50% + 0%)/3。 |
| 6 | 委员提出新的时限时，先判断原方案是否仍可行。 | Deadline 中 A 站最迟第 9 分钟拿到报告，只有 C 可以排在 A 前面。三个可行顺序中 C、A、B 的平均等待最短。 |

**迁移到计算机系统答辩。** 可把单台仪器替换成单个工作进程，把批次替换成不可抢占的作业，比较队列顺序。先查真实系统是否允许并发、抢占或批次合并。若这些约束变化，重新推导时间线。区分等待调度的时间、周转时间和全部作业的完成时间。这里从到达算到出报告，类比作业周转时间。

## Editable figures

The process figure and timeline were created with FigWeft from the fictional [source](../assets/examples/water-lab.tex). Each slide uses one high-resolution image for the diagram. Edit the SVG or draw.io source, export it and replace that image in your own layout. PowerPoint text, notes and tables remain editable. You can use these assets without installing FigWeft.

| Figure | 中文图源 | English source |
| --- | --- | --- |
| 检测流程 / Workflow | [SVG](../assets/examples/figures/flow-zh.svg) · [draw.io](../assets/examples/figures/flow-zh.drawio) | [SVG](../assets/examples/figures/flow-en.svg) · [draw.io](../assets/examples/figures/flow-en.drawio) |
| 执行时间线 / Timeline | [SVG](../assets/examples/figures/time-zh.svg) · [draw.io](../assets/examples/figures/time-zh.drawio) | [SVG](../assets/examples/figures/time-en.svg) · [draw.io](../assets/examples/figures/time-en.drawio) |

To adapt the example, change the question, assumptions and timings together. Verify the widths and boundaries in both rows, update the station-level comparisons and recalculate the backup slide. The time to the last report and the mean time per station answer different questions.
