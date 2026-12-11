<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-031.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-031.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-031.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-031.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 3001–3013

<a id="sdk-100を正式公開"></a>
## SDK 1.0.0 published

The same commit passed distribution and nine minimum-runtime operation checks on Windows, Ubuntu and macOS. Portable DSP C ABI compatibility was verified. The five public downloads matched the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. The OSTF specification remains 6.0.0.

[Public recording.](../../../releases/receipts/SDK-1.0.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.0.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48756368171)

<a id="sdk-100の正式公開候補を作成"></a>
## Prepare the SDK 1.0.0 release candidate

Isolated Windows distribution tests passed for npm and the wheel. The stable APIs already in published SDK 0.15.0 were unchanged and two TypeScript OSTFP repeat APIs were added. Publication requires a three-platform verification of the candidate commit itself.

[Release qualification and distribution](RELEASE_POLICY.ja.md#sdk-1-0-release-qualification)

<a id="ostfpの反復apiをsdk-10の安定化候補に追加"></a>
## Propose the OSTFP repeat APIs for SDK 1.0

The two TypeScript OSTFP repeat APIs were verified as additions against published SDK 0.15.0. On Windows, all nine operations ran at the runtime floors. Candidate ZIPs for static routing and recording review matched Python.

[Proposed stable operations](SDK_COVERAGE_PLAN.md#sdk-1-0-stability-scope)

<a id="sdk-0150を互換性検証の基準に採用"></a>
## SDK 0.15.0 becomes the compatibility baseline

The published npm and wheel matched the hashes in the receipt. Standalone Core repeat import joined the proposed stability scope. All 16 TypeScript and 18 Python entries across nine operations retained their declarations and call forms. On Windows, MusicXML conversions passed at the runtime floors and the Portable DSP C client ran with the candidate DLL.

[SDK 0.15.0 publication receipt](../../../releases/receipts/SDK-0.15.0.json)

<a id="ostfpの反復プレビューで録音のフレームを確認"></a>
## Review recording frames in an OSTFP repeat preview

TypeScript and JavaScript can review native PCM WAVE windows. The shared example matches Python for each Visit's source frames, asset SHA-256 and candidate ZIP. It rejects altered reviews and returns the original ZIP when reusing the saved plan.

[Import example with a recording review](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="typescriptとjavascriptでostfpにmusicxmlの反復を取り込む"></a>
## Import MusicXML repeats into OSTFP from TypeScript and JavaScript

The isolated npm and Python wheel installations matched the repeat preview and staged bytes for an OSTFP with static Production routing. The fixture verified asset preservation and refusal of stale archives, stale measure maps and altered previews. Recording review remains available in Python. Hosted CI was not run.

[OSTFP repeat import example](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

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
