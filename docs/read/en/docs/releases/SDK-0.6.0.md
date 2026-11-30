# OSTF SDK 0.6.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.6.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.6.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.6.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.6.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.6.0.md)


A vocal editor can open the chorus and show which notes share a syllable. In the example, one “Ah” spans D4 and F4. The next E4 has no lyric.

SDK 0.6.0 adds one read operation and two result types to both bindings. Existing callers can keep their current calls. The published OSTF 6.0.0 fields and the C++ and Rust previews are unchanged.

`readCoreLyricWindow` / `read_core_lyric_window` · `CoreLyricWindow` · `CoreWindowAlignment` · `core-lyric-window`

This read-only query follows the saved Comp on the source timeline. Clip Choices are unsupported. Invalid bounds, missing references and exhausted limits produce SDK diagnostics. A singing engine supplies pronunciation and audio.

[Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/en/score.md#lyric-window) · [Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/ja/score.md#lyric-window) · [Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/es/score.md#lyric-window) · [Read the lyrics for a selected vocal passage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/docs/guides/zh/score.md#lyric-window)

[API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/sdk/API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [TypeScript / JavaScript](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.mjs) · [Python](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.6.0/examples/sdk/lyric-window/read.py)
