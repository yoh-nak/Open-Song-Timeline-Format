# OSTF SDK 0.4.0

[![English](../images/nav/lang-en.svg)](../read/en/docs/releases/SDK-0.4.0.md) [![日本語](../images/nav/lang-ja.svg)](../read/ja/docs/releases/SDK-0.4.0.md) [![Español](../images/nav/lang-es.svg)](../read/es/docs/releases/SDK-0.4.0.md) [![简体中文](../images/nav/lang-zh.svg)](../read/zh/docs/releases/SDK-0.4.0.md)

同じフレーズを繰り返す演奏で、何回目にどのテイクの音が鳴り得るかを調べられます。サンプルのメロディーは、1回目がMIDI 67、2回目がMIDI 60です。どちらも譜面では240 tickから始まります。演奏上の開始位置は240と960 tickです。

Use `readCoreVisitNoteWindow` in TypeScript or JavaScript, or `read_core_visit_note_window` in Python, for eligible note gates overlapping a half-open performance-tick window. Each occurrence carries a Visit ID, the original scored note, and the actual performance interval up to a hard cut. Queries use the saved Comp or an explicit per-Visit override, including silence. Continuous sections within a Visit preserve a held gate.

- [Score, diagram and usage](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/en/score.md#visit-note-window) · [日本語](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/ja/score.md#visit-note-window)
- [OSTF ecosystem map: Lite, Core, OSTFP, Tools, and API areas](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/OVERVIEW.md). All five language indexes group public entries by the OSTF documents or contracts they handle.
- [Runnable examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.4.0/examples/sdk/visit-note-window) · [API reference by language](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/sdk/reference/README.md)
- Download the files from this release. For Node.js 22+, run `npm install --offline ./ostf-sdk-development-0.4.0.tgz`. For Python 3.11+, run `python -m pip install --no-index ./ostf_sdk_development-0.4.0-py3-none-any.whl`.
- The source ZIP includes the specification, examples, diagrams, API and field-reference resources. The verification JSON identifies the tested commit and distribution packages. Compare the downloads with `SHA256SUMS.txt`.

This is an additive SDK update for OSTF 6.0.0. Existing source-tick callers can keep their current API. The new query supports standalone Core 6.0.0, a fixed ordered finite plan and empty Visit Parts. Conditional notes retain their probability. Clip Choices, live realization, MIDI device scheduling, additional DSP and external audio engines remain separate work. C++ and Rust retain their previous preview surfaces.
