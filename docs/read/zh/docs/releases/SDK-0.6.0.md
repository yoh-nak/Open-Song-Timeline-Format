# OSTF SDK 0.6.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.6.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.6.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.6.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.6.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.6.0.md)


歌唱编辑器可以显示副歌中哪些音符共用一个音节。示例中的“Ah”从 D4 延续到 F4，接下来的 E4 没有歌词。

SDK 0.6.0 为两种语言新增一个读取操作和两个结果类型。现有调用可继续使用。OSTF 6.0.0 的已发布字段及 C++ 和 Rust 预览版的支持范围均保持不变。

`readCoreLyricWindow` / `read_core_lyric_window` · `CoreLyricWindow` · `CoreWindowAlignment` · `core-lyric-window`

此只读查询使用源时间轴中保存的 Comp，暂不支持 Clip Choices。区间无效、引用缺失和超限会返回各自的 SDK 诊断。发音推断和歌声生成由歌唱引擎负责。

[读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window) · [读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/ja/score.md#lyric-window) · [读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/es/score.md#lyric-window) · [读取所选唱段的音符和歌词](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/zh/score.md#lyric-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [字体 / JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.py)
