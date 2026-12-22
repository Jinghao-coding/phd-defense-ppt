# 图文检索中的分支调度 · Scheduling text and image search

[中文 PPTX](../assets/examples/retrieval-zh.pptx) · [English PPTX](../assets/examples/retrieval-en.pptx) · [中文预览](../assets/examples/retrieval-zh.jpg) · [English preview](../assets/examples/retrieval-en.jpg)

这是用假设时长推导的教学算例。两路同时就绪，在同一张 GPU 上依次编码，各用 2 ms。各自编码完成后，两个独立的 CPU 核分别做文本检索和图像检索，耗时 8 ms 和 3 ms。允许编码和检索重叠，忽略传输与汇合开销。请求要等两个结果都到齐。第 7、8 页分别只改变一个条件。

## 怎样让每一页引出下一页

| 页 | 听众现在知道什么 | 下一步要看哪里 |
| --- | --- | --- |
| 1–2 | 一条请求分成两路，两次编码争用 GPU。 | 沿依赖图从请求走到汇合点。既然编码一样长，能否让较短的分支先完成？ |
| 3 | 图像结果在 5 ms 就绪，整条请求却要等 12 ms。 | 在 5 ms 的位置向上看，文本检索才执行了 1 ms。 |
| 4 | 问题出在较长的检索启动太晚。 | 回到第 2 页的同一张图，只突出文本路径，区分共享的 GPU 和独立的两个核。 |
| 5 | 先编码文本能让长检索与图像编码重叠。 | 保持第 3 页的行序、零点和横轴，比较图像晚 2 ms 与请求早 2 ms。 |
| 6 | 每一行先算两路返回时刻，再取较晚值。 | 10 ms 也是文本路径单独执行的下界。这个结论依赖给定时长吗？ |
| 7 | 只将文本检索时长从 2 ms 改到 8 ms，曲线在 3 ms 相交。 | 看交点左右谁更快，并指出差距为什么不会超过一次编码的时长。 |
| 8 | 若两个检索共用一个核，两种顺序都需 13 ms。 | 回到原始时长，CPU 从 2 ms 连续工作 11 ms。让听众看改变哪个假设会消除收益。 |

## 在 PowerPoint 中修改

- 第 2、4 页的 6 个节点各自带文字，6 条连接线绑定到两端。选择窗格中的 `Search A` 对应文本检索。复制文件后试着移动它，核对进出两条线。改变时长时也要改同一节点在另一页的数值。
- 第 3、5、8 页的每条资源轨道是一张原生单行表。选中相邻单元格的边界可调整区间宽度。第 3、5 页每毫秒为 60 pt，第 8 页为 55 pt。改变分界时同步检查刻度和总宽度。
- 第 6 页可以直接编辑表格。第 7 页选中原生折线图，使用“图表设计 → 编辑数据”打开内嵌工作簿。图表与前页表格相互独立，改动假设后须重算各页、更新备注。无需安装 FigWeft 即可继续编辑。

## Check the numbers

Let `t` be text search time in ms, with image search fixed at 3 ms. Both encoders take 2 ms and the searches use separate cores. When the image runs first, completion takes `max(2 + 3, 4 + t)`. When text runs first it takes `max(2 + t, 4 + 3)`. The workbook contains the following calculated examples.

| Text search (ms) | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Image first (ms) | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| Text first (ms) | 7 | 7 | 7 | 7 | 8 | 9 | 10 |

The diagrams on slides 2 and 4 use native nodes and attached connectors. Each resource lane is a single editable table. The line chart on slide 7 has its own embedded workbook. Edit the values in **Chart Design → Edit Data** and update the related labels, timings and notes. On slide 8, a shared CPU core removes the benefit because it stays busy until both searches finish.
