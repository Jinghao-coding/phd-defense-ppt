# 演示文件检查 · Inspecting a presentation

在技能目录下运行 [inspect_pptx.py](../scripts/inspect_pptx.py)。脚本只用 Python 3.9 或更新版本的标准库。它以只读方式解析本地 PPTX 和 POTX，打印结果，不启动 Office，也不访问外部链接。使用其他格式时，按目标编辑器的实际放映顺序和渲染检查，无需为此转换文件。

```sh
python3 scripts/inspect_pptx.py assets/framework-zh.potx --json
python3 scripts/inspect_pptx.py assets/examples/water-lab-en.pptx --require-notes
python3 scripts/inspect_pptx.py revised.pptx --notes-only original.pptx --expect-notes approved.json
```

## 图形与字体

```sh
python3 scripts/inspect_pptx.py assets/examples/retrieval-zh.pptx --figures --require-notes
```

`--figures` 输出 JSON，按页增加 `figures`。第 2 页和第 4 页的 `connectors` 各有 6 条，查看每条线的 `source` 与 `target`。空端点可能是自由线，已写 ID 但找不到目标名称时，应回到原页核查。第 7 页的 `chart_data` 列出图表及关联内嵌包路径，另行打开工作簿核对系列范围、数值和缓存。检查报告可能含对象名称，公开前先审阅。

`slide_fonts`、`layout_fonts` 及图表的 `fonts` 分别列出文件中直接声明的字体和字号。母版和主题继承、设备替代、自动缩放后的实际字号以放映为准。结合[字体与版式](typography.md)检查关键角色，不把最小声明字号直接当成正文。

## 怎样解读

- 普通检查显示画幅、母版和版式数量，按文稿顺序列出页面。页码从 1 起，包含隐藏页。`--json` 还列出版式名称。实际自定义放映顺序和演讲者视图仍需在放映软件核实。
- `Top` 是页内顶层对象数，`Nested` 是所有组内成员数。照片、图表、表格统计包含组内对象。母版内容不计入页内对象。看是否出现大量不必要的碎片，不按固定数量判退。
- `outside_canvas` 是显式给定位置、未旋转的顶层对象中超出画布的序号。背景出血可能是刻意设计。继承位置、文字溢出、跨对象遮挡、字体替换、箭头指向和动画都要看渲染。
- `identity_fields` 仅列出核心属性中非空的作者、最后修改者、机构等字段名称。`external_relationships` 和 `embeddings` 提醒复核链接和嵌入内容。公开前另查隐藏页、备注、图源、图片、批注和工作簿内的身份信息及数据。结构检查不能代替隐私审核。

## 仅改演讲者备注

`--require-notes` 检查可见页是否有非空备注。仅要求改几页时，可省去该参数。

`--expect-notes` 接受 UTF-8 JSON 文件。键为待检查文件的页码，值为该页备注正文的完整文本。示例如下。

```json
{
  "3": "看下方的时间线。\nC 站在第一分钟就能拿到报告。"
}
```

脚本按段落和手动换行拼接正文，忽略备注页的页码、日期和缩略图。正文内的“讲稿”或“Notes”标题也要计入。仅统一换行符，不删除空格、空行或标点。默认不打印备注内容。

`--notes-only ORIGINAL` 严格比较两个文件解包后的部件，忽略标准备注页 XML 与核心、应用属性，列出变动的备注页和其他变动部件。与 `--expect-notes` 一起使用时，清单以外的备注文字发生变化也会报错。若编辑器重写 XML，或首次添加备注导致新增关系，须检查具体差异，不能直接认定画面已经改变。仅更改备注样式不属于逐字比对范围。

**退出码。** 0 表示所选检查通过，仍需阅读提示项。1 表示结构、备注或修改范围检查有异常。2 表示命令、输入或解析出错。

**English quick use.** Run the commands above from the skill directory. Add `--json` for a structured report. Use `--require-notes` to enforce nonempty notes on visible slides. For notes-only changes, pass the original file to `--notes-only` and the approved page-to-text map to `--expect-notes`. Review changed package parts and render the actual slides before delivery.
