# OSTF SDK 0.7.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.7.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.7.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.7.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.7.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.7.0.md)



A singer starts the s of “Sa” before the chorus downbeat. The clip starts at tick 3840. The written s starts 120 ticks earlier, at 3720, and ends at 3880. The vowel a follows from 3880 to 4440.

SDK 0.7.0 adds one phoneme query and one event type to both bindings. Existing calls and files need no migration. OSTF 6.0.0 and the C++ and Rust previews retain their published scope.

Events are sorted by score start. At a shared start, explicit orders must be distinct and present on every event. If all omit order, the SDK retains file order for display and the pronunciation order is unresolved. A clip without timed events gives an empty list, even when a lyric has a written pronunciation.

`readCorePhonemeWindow` · `read_core_phoneme_window` · `CoreWindowPhoneme` · `core-phoneme-window`

[EN](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/en/score.md#phoneme-window) · [JA](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/ja/score.md#phoneme-window) · [ES](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/es/score.md#phoneme-window) · [ZH](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/docs/guides/zh/score.md#phoneme-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/sdk/API_REFERENCE.md#read-the-consonant-before-a-note) · [JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.7.0/examples/sdk/phoneme-window/read.py)
