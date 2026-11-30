<a id="lite-100-展開例"></a>
# 展开 Lite 1.0.0 歌曲

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/lite-expansion.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/lite-expansion.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/lite-expansion.md) [![简体中文](../../../../images/nav/lang-zh.svg)](lite-expansion.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/lite-expansion.md)



`expandLite(value, 16)` 又是 `expand_lite(value, 16)` 下面是JSON的逻辑值。

```json
{"format":"OSTF-Lite","version":"1.0.0","title":"練習曲","meter":"3/4","sections":[{"name":"A","bars":2,"chords":["Am",null],"notes":[{"at":[1,3],"duration":0.25,"pitch":69}]}],"lyrics":""}
```

预期输出是PPQ 960,总共5760 Tick,只为前线条代码 `lite.chord.1.1` 有 Core 5.4.0。笔记在Clip中延续320 Tick至240 Tick,速度被忽略。空的 lyrics 字符串也保留为一个 lyrics 句子。这个例子没有执行。

UTF-8 的原始文件称为 expandLiteBytes 或 expand_lite_bytes。结果的原始保持下载的原始字符串,而核心则具有扩展的逻辑值。将取代笔记的长度为 0.2500000000001 的输入或同一 JSON 密钥两次描述的输入被拒绝。这个例子也没有实施。

要保存为核心文件,请使用 convertLiteToCore 或 convert_lite_to_core。保存返回输出的副本,并将输出识别器的字符长和SHA-256相匹配。日本语在SDK中以UTF-8的形式输出。由于指数标记等差异可能存在,所以识别器从实际输出的字符串中获取。这个例子没有执行。

如果您将此展例的核心逻辑值转移到 collapseToLite 或 collapse_to_lite,则您将忽略默认速度,并希望 melodyName 包含 Melody 因为有旋律轨道。例如,如果您更改了 Core 的笔记 ID,则将被拒绝,因为您无法在重新部署中获得相同的 ID。这个例子没有执行。

要从独立的 Core 文件转换,请使用 convertCoreToLite 或 convert_core_to_lite。如果 BPM 标签为 120.10 ,则可以输入 Lite 作为相同十字值的 120.1。例如,如果120.10000000000000001在SDK的数字类型中转为120.1 ,则不会返回Lite输出。这个例子没有执行。

否认只改变核心笔记 ID 的例子中,LiteCollapseError 的 reason 是 different-value,pointer 是 /tracks/0/clips/0/notes/0/id。这个例子也没有实施。

如果您在最小OSTFP中存储相同的核心,请确保Manifest的曲名与Score相匹配,并且没有相同包装文件、资产、连接数据、 meta 扩展。如果 ProjectId 已被称为 Rapper 专用,则可以将该值转移到 convertOstfpToLite 或 convert_ostfp_to_lite。转换器的标识符不单个Score,而是整个档案。这个例子没有执行。

5.4 官方例子 `03-musical-expression.ostfp` 将其交付到相同的API,并指定 I/O 的 URI 时,拒绝报告 `losses` 接下来的内容就来了。空的 `pointer` 指的是完整的表达文档。`04-portable-dsp.ostfp` 是的 `production.json`、`dsp.json`补充文件 `example.json` 以此顺序回来。可以从报告中获取转换器ZIP的SHA-256和Bit Manager。

```json
{ "code": "unsupported-companion", "documentPath": "expression.json", "pointer": "", "severity": "not-representable", "description": "Strict Lite collapse: source-member." }
```

兩種語言的Converter 可以確認三種損失,相同於固定版本的官方例子。下一个命令是终端代码1 ,将JSON报告返回标准输出,包括播放指示、表达文件和项目ID位置。

```text
ostf-convert collapse-package-lite reference/ostf-5.4.0/examples/03-musical-expression.ostfp song.ostfl.json
```

最小包装的分数单元,如果创作者可以使用项目 ID 来确认和放弃的拉普,最终 `--wrapper-project-id ID` 要指定。经过严格的转换,将Lite 输入到新文件中,并返回终端代码 0 和 I/O 的识别信息。

如果需要转换报告,请在输入URI中指定 urn:example:lite-source 或输出URI中指定 urn:example:core-output。成功时的 report.source 和 report.output 符合返回的元字符串和输出的 SHA-256 字符串。这个例子没有执行。

如果您将笔记 ID 和 clip ID 都更改,则在重定向后进行比较时, issues 将分别包含不同的值和原始位置。相同长度的序列内比较,可以独立检查多种变化。这个例子没有执行。

如果在指定 I/O 识别 URI 的严格逆转中发现笔记 ID 的不一致性,则错误报告会导致状态被拒绝,并将该位置记录为 identity-change。原始文件中的SHA-256 包含,输出项目被忽略。这个例子没有执行。

如果Manifest的曲名与Score不同,而Score的笔记 ID也与标准部署结果不同,则拒绝报告将包含 manifest.json 的 /title 和Score 成员的笔记 ID 的位置。这个例子没有执行。

如果只延长核心的第一个笔记的长度,直到部分结束之前,则逆转将被拒绝以 /tracks/0/clips/0/notes/0/duration 指示,而转换报告中则将显示时间不代表。这个例子没有执行。

如果您只添加副标题到独立核心的歌曲,则在projectCoreToLite 或 project_core_to_lite 中将被忽略的标题显示为下标题,则成功报告的 policy 将成为 allow-loss 并在 losses 中输入 /song/subtitle。返回的原件中留下副标题。这个例子没有执行。

如果歌曲中有语言,而同一韩语文档中也有语言,则当语言被明确转换时,只有前者将被记录在损失列表中,后者将留在Lite的lyricLanguage中。这个例子没有执行。

兩個SDK的開發用於確認相同入口的資料 [饰 饰 JSON](../../../../../sdk/fixtures/lite-cases.json) 是的。将输入的 JSON 字符串保持在 UTF-8 中,可以保持指数标记和圆候选人的原始数字标记。预期结果已公布,实施未实现。

在 Python CLI 中,ostf-lite expand song.lite.json song.ostf --report expand-report.json 以ostf-lite collapse song.ostf restored.lite.json 进行重定向。输出名称指定新文件。这个例子没有执行。

逆转和报告的预期结果 [饰 饰 饰 饰 饰 JSON](../../../../../sdk/fixtures/lite-collapse-cases.json) 我也写了。在原始Core的笔记 ID 被更改的情况下,报告原始识别和拒绝原因,并不返回输出结果。数据未执行。

Am、F、C、G 四个和弦都能用 Lite 表示。排练用的 Core 还含有副标题和歌曲语言列表。若音乐人只允许省略副标题，SDK 将在 /song/languages 处停止导出。报告记录原始 Core 的 URI、字节数和 SHA-256，策略为 allow-loss、状态为 rejected，且没有输出文件记录。音乐人决定可省略哪些信息前，仍可继续使用原始文件。

[Core](../../../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../../../examples/sdk/lite-projection/inspect.py)

乐队需要项目中的四个和弦。打开示例并允许省略歌曲副标题和语言列表。SDK 返回带和弦进行的 Lite 文件，报告中列出被省略的两个字段在 Score 中的位置。源文件的 SHA-256 对应整个项目。如果项目包含录音或制作文档，请保留项目并查看拒绝报告。

[rehearsal.ostfp](../../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [JavaScript](../../../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../../../examples/sdk/lite-projection/project.py)

在 JavaScript 编辑器中，用户可以在导出 Lite 时打开另一首歌。报告保留导出开始时的输入和输出 URI，包括宿主通过 getter 提供 URI 的情况。可用报告中的源文件指纹确认导出的和弦进行属于哪首歌。
