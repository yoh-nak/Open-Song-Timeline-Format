# OSTF SDK 0.5.0

[![English](../../../../images/nav/lang-en.svg)](SDK-0.5.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.5.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.5.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.5.0.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../releases/SDK-0.5.0.md)



You can play the same bar twice, and only read the score for the second time with TypeScript/JavaScript and Python. The first is the melodic 1 sound and the accompanying candidate 2 sound, the second is the melodic 1 sound of 960 to 1200 tick separate take. [Implementation and Execution.](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/ja/score.md#visit-parts)

Use `readCoreVisitNoteWindow` or `read_core_visit_note_window` for fixed and silent track Parts in a standalone Core 6.0.0 orderedFinite plan. Explicit Parts override the plan default. An unspecified default works if every track is resolved on every Visit. An open Part or unresolved default returns an unsupported-format diagnostic for the whole query. The six arguments and returned note record are unchanged. Silent plans can now return an empty list. Check the `core-visit-part-note-window` capability when integrating multiple SDK versions. [English guide](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/en/score.md#visit-parts) · [API contract](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

- For Node.js 22+ install the downloaded archive with `npm install --offline ./ostf-sdk-development-0.5.0.tgz`.
- For Python 3.11+ use `python -m pip install --no-index ./ostf_sdk_development-0.5.0-py3-none-any.whl`.
- The source ZIP includes the specification, field and API reference resources, illustrated manuals and runnable samples. The verification JSON and SHA-256 manifest identify this build.

OSTF remains at 6.0.0. C++ and Rust retain their preview APIs. Live improvisation, Clip Choices, external device scheduling and additional DSP engines remain outside the new query.
