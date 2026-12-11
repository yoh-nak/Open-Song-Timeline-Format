<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 3001–3007

<a id="sdk-0150を正式公開"></a>
## SDK 0.15.0 published

The same commit passed distribution checks on Windows, Ubuntu and macOS. The release contains the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five downloads matched the bytes verified before publication. The specification edition is OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.15.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48741472230)

<a id="sdk-0150の公開判定"></a>
## SDK 0.15.0 release assessment

SDK 0.15.0 covers finite MusicXML repeats in standalone Core and Portable DSP WAV-processing examples. It uses OSTF 6.0.0. Compare the candidate commit and its packages on Windows, Ubuntu and macOS against SDK 0.14.0.

<a id="typescriptとjavascriptで単体coreにmusicxmlの反復を取り込む"></a>
## Import MusicXML repeats into standalone Core from TypeScript and JavaScript

The finite-repeat operation maps written MusicXML measures onto the playback order of an existing Core 6.0.0 score. TypeScript and JavaScript Conversion now provide preview and staging APIs. The preview and candidate bytes matched the established Python example. The nine-operation stability proposal remains unchanged.

[Measure map and worked example](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="sdk-10に向けて配布物と最低ランタイムを照合"></a>
## SDK 1.0 distribution and minimum runtime preparation

The locally built SDK 0.14.0 npm archive and wheel passed nine checks on Windows with Node.js 22.0.0 and Python 3.11.0. Source ZIP verification now compares the SDK scope, npm lockfile and package versions. The formal candidate still requires checks of its exact commit on three platforms.

[Qualifying the SDK 1.0 candidate](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="sdk-10の安定化候補を言語別の対応表に掲載"></a>
## SDK 1.0 candidate operations in the language coverage table

The coverage table lists the input conditions and public APIs for nine proposed stable operations in TypeScript/JavaScript and Python. The checker compares the operations and 32 API links in each of the four reader editions with the machine-readable scope. The table records the published SDK 0.14.0 results and the checks required on packages of the 1.0 candidate.

[SDK 1.0 proposed stable operations](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="安定api候補の差分を配布検証で確認"></a>
## Distribution checks review changes to proposed stable APIs

The verifier checks the operation, exported name, before and after hashes, and compatibility rationale when a TypeScript declaration or Python call form changes. The published 0.14.0 evidence and the local comparison passed without changes. Tests rejected unreviewed changes and duplicate or stale records.

<a id="sdk-0140を互換性検証の基準に採用"></a>
## SDK 0.14.0 becomes the compatibility baseline

The published SDK 0.14.0 npm archive and wheel matched the receipt and were compared with packages rebuilt on Windows. TypeScript declarations and Python call forms matched for all nine stability candidates. A C consumer built from the published source also produced the same result with the working ABI 1 library.

[SDK 0.14.0 published verification report](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.14.0/SDK-0.14.0-verification.json)
