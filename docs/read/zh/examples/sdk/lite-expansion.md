<a id="lite-100-展開例"></a>
# 展开 Lite 1.0.0 歌曲

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](lite-expansion.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/lite-expansion.md)



6.0 的 develop 分支使用 `.ostfl` 保存新的 Lite 歌曲。仍可打开 5.4 示例中的 `.ostfl.json`。仅文件名发生变化。

<a id="3拍子の2小節を試す"></a>
## 试用两个 3/4 拍小节

打开示例或复制下方 JSON。安装 Python SDK 后，在仓库根目录执行这些命令。请为输出的 Core、还原的 Lite 和转换报告选择新文件名。

[practice.ostfl](../../../../../examples/sdk/practice.ostfl)

```text
ostf-lite expand examples/sdk/practice.ostfl practice.ostf --report expand-report.json
ostf-lite collapse practice.ostf restored.ostfl
```

`expandLite(value, 16)` 又是 `expand_lite(value, 16)` 下面是JSON的逻辑值。

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

![两个小节，960 PPQ。音符在第一小节第一拍的三分之一处开始，持续四分之一拍。只有第一小节有和弦。](../../../../images/workflows/zh/practice-chart.svg)

两个小节在 960 PPQ 下长 5760 tick。只有第一小节有 Am。音符在第 320 tick 开始，持续 240 tick，力度未指定。空歌词字符串保留为一个乐句。使用 Python CLI 和 JavaScript SDK 展开后再转回 Lite，得到相同的音乐数据。

expandLiteBytes 和 expand_lite_bytes 保留输入的 UTF-8 字节并返回展开的 Core 值。时值为 0.25000000000000001 或出现重复 JSON 键时会被拒绝。

保存 convertLiteToCore 或 convert_lite_to_core 的输出副本。长度和 SHA-256 标识这份输出的确切字节。两个 SDK 均以 UTF-8 输出日文。序列化时数字的写法可能不同。

转回 Lite 时，旋律轨道名为 Melody，默认速度省略。若修改了音符 ID，严格导出会指出该位置并拒绝转换，因为重新展开时会赋予原先的 ID。

独立 Core 文件可用 convertCoreToLite 或 convert_core_to_lite 转换。速度 120.10 可写作 120.1。如果 120.10000000000000001 会被舍入为 120.1，转换将停止。

只修改音符 ID 时，LiteCollapseError 在 /tracks/0/clips/0/notes/0/id 报告 different-value。

仅封装 Score 的 OSTFP 必须满足清单标题与 Score 一致，且无附属文档、素材、绑定、元数据或扩展。只有在包装项目标识可舍弃时，才将 projectId 传给 convertOstfpToLite 或 convert_ostfp_to_lite。源指纹覆盖整个归档。

5.4 官方例子 `03-musical-expression.ostfp` 将其交付到相同的API,并指定 I/O 的 URI 时,拒绝报告 `losses` 接下来的内容就来了。空的 `pointer` 指的是完整的表达文档。`04-portable-dsp.ostfp` 是的 `production.json`、`dsp.json`补充文件 `example.json` 以此顺序回来。可以从报告中获取转换器ZIP的SHA-256和Bit Manager。

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

兩種語言的Converter 可以確認三種損失,相同於固定版本的官方例子。下一个命令是终端代码1 ,将JSON报告返回标准输出,包括播放指示、表达文件和项目ID位置。

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl
```

最小包装的分数单元,如果创作者可以使用项目 ID 来确认和放弃的拉普,最终 `--wrapper-project-id ID` 要指定。经过严格的转换,将Lite 输入到新文件中,并返回终端代码 0 和 I/O 的识别信息。

传入源和输出 URI 可获得报告，例如 urn:example:lite-source 和 urn:example:core-output。成功报告中包含每份数据的 SHA-256 和字节数。

如果音符和片段的 ID 都改变，issues 会分别记录 different-value 和对应的原始位置。

传入 URI 后，严格转换会将音符 ID 的更改标为 identity-change，状态为 rejected。报告包含原始文件的 SHA-256，不含 output 项。

若清单标题与 Score 不同，且音符 ID 也与展开结果不同，报告会指出 manifest.json 中的 /title 和 Score 成员中的音符 ID。

如果第一个音符延伸到段落末尾之后，严格导出会在 /tracks/0/clips/0/notes/0/duration 报告 timing-not-representable。

如果只在 Song 中添加副标题，可在 projectCoreToLite 或 project_core_to_lite 中授权省略 subtitle。成功报告使用 allow-loss 并列出 /song/subtitle。返回的原件保留副标题。

省略 Song.languages 时，歌词文档中的语言仍保留。损失列表只列出前者，Lite 输出中保留 lyricLanguage。

共享转换用例检查数值精度、Unicode、字节数限制和拒绝报告。两个 SDK 各自通过了涵盖这些数据和仅含 Score 项目投影的四项针对性测试。

[饰 饰 JSON](../../../../../sdk/fixtures/lite-cases.json) · [饰 饰 饰 饰 饰 JSON](../../../../../sdk/fixtures/lite-collapse-cases.json)

Am、F、C、G 四个和弦都能用 Lite 表示。排练用的 Core 还含有副标题和歌曲语言列表。若音乐人只允许省略副标题，SDK 将在 /song/languages 处停止导出。报告记录原始 Core 的 URI、字节数和 SHA-256，策略为 allow-loss、状态为 rejected，且没有输出文件记录。音乐人决定可省略哪些信息前，仍可继续使用原始文件。

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

乐队需要项目中的四个和弦。打开示例并允许省略歌曲副标题和语言列表。SDK 返回带和弦进行的 Lite 文件，报告中列出被省略的两个字段在 Score 中的位置。源文件的 SHA-256 对应整个项目。如果项目包含录音或制作文档，请保留项目并查看拒绝报告。

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。
