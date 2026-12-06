# OSTF SDK 0.2.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.2.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.2.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.2.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.2.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.2.0.md)



A piano-roll or arrangement tool can now read the melody notes that overlap a selection in a standalone OSTF Lite 1.0.0 song. The TypeScript/JavaScript and Python bindings preserve authored order, simultaneous notes, full note gates and omitted velocity. The interval uses song source ticks at 960 PPQ. Existing entry points remain available.

You can get multiple notes between the optional areas of Lite 1.0.0 in both languages. The objective is a single Lite song. The search for multiple track-Take-playing tracks of Core is the next target. The standard is OSTF 6.0.0, and C++ and Rust are the existing preview.

- Node.js 22+ — download `ostf-sdk-development-0.2.0.tgz` and run `npm install --offline ./ostf-sdk-development-0.2.0.tgz`.
- Python 3.11+ — download `ostf_sdk_development-0.2.0-py3-none-any.whl` and install using `python -m pip install --no-index ./ostf_sdk_development-0.2.0-py3-none-any.whl` in your virtual environment.
- The commit-named source ZIP includes illustrated manuals, the Lite melody example, figure generator, tests, both SDKs, and the [song library](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.2.0/examples/README.md) with Core scores, OSTFP projects and listening previews. Compare the downloaded files with `SHA256SUMS.txt`.
- The OSTF 6.0.0 specification ZIP and complete offline field reference remain available in the [specification release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0).

[Illustrated note selection](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.2.0/docs/guides/en/score.md#note-window) · [Japanese designs.](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.2.0/docs/guides/ja/score.md#note-window)
