# OSTF SDK 0.7.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.7.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.7.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.7.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.7.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.7.0.md)



歌手在副歌强拍前发出“Sa”的辅音。片段始于 3840 tick。s 提前 120 tick，从 3720 延续到 3880。元音 a 的区间是 3880–4440。

SDK 0.7.0 为两种语言新增一个音素查询和一种事件类型。现有文件与调用无需迁移。规范沿用 OSTF 6.0.0，C++ 和 Rust 保持已发布的预览范围。

结果按源时间轴起点排序。同刻事件只要有一个指定顺序，其余也必须指定且互不重复。全部省略时保留文件顺序供显示，实际发音顺序未定。即使歌词有读音，片段未写入定时音素时也返回空列表。

`readCorePhonemeWindow` · `read_core_phoneme_window` · `CoreWindowPhoneme` · `core-phoneme-window`

[EN](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/en/score.md#phoneme-window) · [JA](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/ja/score.md#phoneme-window) · [ES](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/es/score.md#phoneme-window) · [ZH](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/zh/score.md#phoneme-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.py)
