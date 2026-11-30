<a id="ostfp曲名編集の参照更新例"></a>
# 更新 OSTFP 曲名修改后的引用

[![English](../../../../images/nav/lang-en.svg)](../../../en/examples/sdk/ostfp-title-rebinding.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/examples/sdk/ostfp-title-rebinding.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/examples/sdk/ostfp-title-rebinding.md) [![简体中文](../../../../images/nav/lang-zh.svg)](ostfp-title-rebinding.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../examples/sdk/ostfp-title-rebinding.md)



Manifest 按 Portable DSP 1.0、Expression 1.0 和 Production 0.7 的顺序列出,并将前两者一起提到 Production 的包。每个文档的Score参考与编辑前Score的SHA-256相匹配。

1. 旧包装 `previewOstfpScoreTitleEdit` 又是 `preview_ostfp_score_title_edit` 以此为主,以此为主,以此为主,以此为主。如果确认对象是空的,每个参考更新后,SHA-256 将进入 resultingSha256(Python 的 resulting_sha256)。指的是相同的对象的参考报告相同更新后SHA-256。不压缩的ZIP32的输出巴特数量和超越上限的旗帜也被检查。例如,如果输入被压缩,而仅仅无压缩输出超过了设置的档案上限,预览会报告输出长度和过度,存储会返回资源限制错误。
2. 旧包的标识符和新曲名称 `replaceOstfpScoreTitle` 又是 `replace_ostfp_score_title` 交给我。
3. 出力各文档。 `/score/sha256` 指的是新的Score,Expression和DSP。 `/productionSha256` 即更新后的生产。Manifest 文档的目录应对每个更新后的字符串。當地資產的比特列將保留。

例如,如果Expression 包含现有报告,则不会进入更改曲名的有限输出,因为它被列入预览确认对象中。这个例子显示了预期的结果。执行未实施。

<a id="独立coreで既存の副題を置換する例"></a>
## 以独立核心替换现有副主题的例子

Core 5.4.0 的独立文件,原始存在于 `"subtitle": "春"` 以 `"subtitle": "初春"` 如果要更改,请先在 previewCoreSubtitleEdit 或 preview_core_subtitle_edit 中查看更改后的值和标识符。原名和新副标题 `replaceCoreSubtitle` 又是 `replace_core_subtitle` 交给我。所期望的输出差距仅限于字符串的托克,空白和其他甲状数据将被保留。如果原文没有副标题,则不会出现错误。这个例子没有执行。

在 OSTFP 中,从同一输入中获取包原始标识符,并将其标识符和新副标题 `replaceOstfpScoreSubtitle` 又是 `replace_ostfp_score_subtitle` 交给我。在相应范围内的同包文件中,将适用与步骤3相同的直播更新。在保存之前 previewOstfpScoreSubtitleEdit 或 preview_ostfp_score_subtitle_edit 中的副标题更改后,您可以查看受影响的参考、确认对象和适当情况下的 ZIP32 输出容量。这个例子没有执行。

独立的歌曲 `{"title":"季節"}` 如果你在API中提交空字符串的预期输出 `{"title":"季節","subtitle":""}` 要做。如果用这个输出识别器呼叫删除API,那么预期输出将与原来的歌相同。这是一个预期结果的例子,执行未实现。

添加空字符串副标题的预览会将添加前 null(Python 中的 None)和添加后作为空字符串报告。删除预览会报告相反的关系。如果您想在 OSTFP 中保存添加或删除,请使用包装原始标识符来检查输出后同包文件和Manifest的参考更新。

在 OSTFP 中添加空字符串副标题之前,使用 previewOstfpScoreSubtitleAddition 或 preview_ostfp_score_subtitle_addition。在删除之前,使用 previewOstfpScoreSubtitleRemoval 或 preview_ostfp_score_subtitle_removal。兩者都會報告需要保存的確認對象,如果沒有確認對象,也會報告無壓縮ZIP32的出力長度和超過上限的存在。这个例子没有执行。
