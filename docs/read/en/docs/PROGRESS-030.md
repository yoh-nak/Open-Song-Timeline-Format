<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 2901–3000

<a id="wavと処理設定をプレビューと照合して書き出す"></a>
## Check the WAV and processing settings against the preview

The preview supplies SHA-256 identities for the WAV and processing settings. Windows tests allowed a different block size and rejected changes to the WAV or settings. A source update during processing also stopped the export without publishing a file.

[Portable DSP example](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wavを書き出す前に処理後の最大値を確認"></a>
## Check output peaks before exporting a WAV

The read-only operation runs the chain with lookahead compensation and uses the same PCM rounding and ceiling as export to report each channel peak. On Windows, PCM16 and PCM24 preview reports matched the exports. MCP checks used three libraries with different shelf support.

[Portable DSP example](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="wav処理チェーンで低域と高域を調整"></a>
## Low and high shelves in the WAV processing chain

The shelves run between the low-pass and limiter. On Windows, PCM24 output matched the interleaved WAV reference byte for byte across block sizes. MCP shows both settings, the low shelf alone, or neither, according to the loaded library.

[Portable DSP example](../sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="sdk-0140を正式公開"></a>
## SDK 0.14.0 published

The same commit passed distribution checks on Windows, Ubuntu and macOS. The release contains the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five downloads matched the bytes verified before publication. The specification edition is OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.14.0.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.14.0) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48730977824)

<a id="sdk-0140の公開判定"></a>
## SDK 0.14.0 release assessment

SDK 0.14.0 covers low- and high-shelf filters and distribution compatibility checks. It targets OSTF 6.0.0. Before publication, the candidate commit needs distribution tests on Windows, Ubuntu and macOS and artifact hash checks. The SDK 1.0 stable API declaration and independent DAW interoperability are future work.

<a id="高域シェルフを追加"></a>
## High shelf added

The existing biquad can now boost or cut the high end. The design is available in C++, C ABI 1, Python, WAV export and local MCP. The existing serial renderer can replay its saved OSTFP coefficients.

<a id="低域シェルフをwavとostfpで利用"></a>
## Low shelf for WAV and OSTFP

Portable DSP now exports low-shelf-filtered PCM WAV and measures the effect through MCP. Export can check the source and settings against its preview. A saved OSTFP with the same coefficients was rendered through the native runtime and both SDKs.

<a id="低域シェルフの係数設計を追加"></a>
## Low-shelf coefficient design added

Portable DSP now designs low-shelf coefficients for its existing biquad through C++, C ABI 1 and the Python example. Distribution CI tracks published C symbols and capability IDs on three platforms alongside the historical client replacement test.

<a id="安定化候補のapiを操作単位で照合"></a>
## Compatibility evidence for each proposed stable operation

The compatibility report records the TypeScript declarations and Python call forms from the released and candidate packages for each operation. It checks the root and functional entry points and ties changes to the affected operation. The aggregate check compares the report with the scope and rejects missing operations or API names.

<a id="3環境の最低バージョン検証を配布ciへ追加"></a>
## Three-platform minimum-version replay added to distribution CI

Distribution CI now runs the npm archive and wheel on Windows, Ubuntu and macOS using Node.js 22.0.0 and Python 3.11.0. The aggregation verifies logs for nine proposed stability operations, MusicXML results, runtime platforms and distribution SHA-256 hashes.

<a id="windowsの最低対応バージョン候補で9項目を照合"></a>
## Nine operations verified at the proposed Windows minimum versions

The published SDK 0.13.2 npm archive and wheel matched the release receipt. Nine proposed operations passed on Windows x64 with Node.js 22.0.0 and Python 3.11.0. The opening-tempo and repeats results for MusicXML matched the published Ubuntu artifacts byte for byte. macOS, Linux and the 1.0 candidate need their own runs.

<a id="typescriptの公開関数が参照する型も照合"></a>
## Compatibility checks follow types referenced by TypeScript exports

The published SDK 0.13.2 npm archive and wheel are now the compatibility baseline. The TypeScript check follows the types referenced by exported parameters and return values and identifies the affected public name and entry point when a referenced type changes.

<a id="sdk-0132を正式公開"></a>
## SDK 0.13.2 published

The same commit passed Windows, Ubuntu and macOS CI and received the release tag. The published files are the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five public downloads matched the verified byte lengths and SHA-256 hashes. The specification remains OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.13.2.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.2) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48720276989)

<a id="sdk-0132の公開範囲"></a>
## SDK 0.13.2 release scope

SDK 0.13.2 is a maintenance candidate for OSTF 6.0.0. It strengthens SDK 0.13.1 compatibility checks and adds a way to compare OSTF Tools transaction journals with traces and saved OSTFP files. Distribution tests on Windows, Ubuntu and macOS and verification of artifacts from the exact release commit precede publication.

<a id="実vst3の参照ホストが取引ログを採取"></a>
## Native VST3 reference host records transactions

The Windows reference host captured its transaction log while applying a native VST3 proposal using the published SDK 0.13.1. Editing and saving ran in a separate process from reopening. The replay checked eight transaction events, eleven Project Sync stages and seven OSTFP files. Import refused a log with an altered storage revision for a rejected proposal.

<a id="独立dawのproject-sync取引ログを照合"></a>
## Checking independent DAW Project Sync transactions

The Project Sync checker can compare a host transaction log with the adapter trace and OSTFP exports. It checks eight events covering save, Undo, Redo and reopen, rejection revisions, proposal results and saved hashes. Fifteen regression tests passed, including import, replay and refusal of mismatches with fixture logs. Capture from an independent DAW remains open.

<a id="公開ソースでportable-dspのwindows-c-abiを照合"></a>
## Windows Portable DSP C ABI replay from published source

Built Windows x64 DLLs from the published SDK 0.13.1 source with MSVC and LLVM-MinGW. The C executable linked against 0.13.0 produced identical output with both replacements. All 64 declared ABI 1 functions and 35 capability IDs were available. External C and C++ consumer tests and the Debug CRT heap probe also passed under MSVC.

<a id="windowsの下限に近いランタイムで安定化候補を実行"></a>
## Windows replay near the proposed runtime floors

Verified the released SDK 0.13.1 npm archive and wheel and ran tests for the nine proposed stable operations on Windows with Node.js 22.0.0 and Python 3.11.9. The MusicXML opening tempo and repeat evidence matched the published CI artifacts byte for byte.

<a id="sdk-10の安定化候補を操作単位で記録"></a>
## SDK 1.0 stability proposal by operation

The scope records the public names, input formats and verification references for nine operations based on the SDK 0.13.1 release. The installed npm and wheel passed the eight functional entry-point checks with the proposed public names. The proposal includes Core and OSTFP reading, conversion and validation, bounded DSP and PCM operations, and offline phrase generation.

<a id="typescriptの型差分を公開名と入口で特定"></a>
## Finding TypeScript declaration changes by entry point and export

The audit now maps the public names of each entry point to their direct declarations in addition to comparing the full declaration files. It records the before and after SHA-256 values for changed exports. Narrowing the generatePhrase argument in a test-only declaration copy identified the same change through the root and the Generation entry point.

<a id="pythonの引数省略時の互換性を確認"></a>
## Python compatibility for omitted arguments

Verified the identity of the live audio Comp omission marker within each module of the released wheel and candidate installation. The replay covered 138 method signatures and 14 default values. It refused replacements with a different object or None. The published wheel also passed the weighted-selection checks for an omitted draw and an explicit None.

<a id="python公開クラスのメソッド互換性を検証"></a>
## Compatibility of public Python class methods

Compared the published SDK 0.13.1 wheel with the same edition in an isolated installation and checked 138 method signatures through the root and functional entry points. Eight comparable constant defaults matched. The report lists six defaults that require review.

<a id="sdk-0131を互換性検証の基準に更新"></a>
## SDK 0.13.1 as the compatibility baseline

Rechecked the public APIs using the released npm archive and wheel in isolated directories and matched the packages to the published SHA-256 values. The replay covered 30 export surfaces, 66 declaration files, Python signatures for all eight groups, and SQLite handoff and recovery. The aggregator rejected seven reports with missing or inconsistent evidence. The updated hosted workflow has yet to run.

<a id="sdk-0131を正式公開"></a>
## SDK 0.13.1 published

The same commit passed Windows, Ubuntu and macOS CI and received the release tag. The published files are the npm archive, Python wheel, source ZIP, verification report and SHA-256 list. All five public downloads matched the verified byte lengths and SHA-256 hashes. The specification remains OSTF 6.0.0.

[Public recording.](../../../releases/receipts/SDK-0.13.1.json) · [GitHub Releases](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.13.1) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48710068136)

<a id="sdk-0131の公開範囲"></a>
## SDK 0.13.1 release scope

SDK 0.13.1 is the maintenance candidate for distribution and compatibility verification with OSTF 6.0.0. Tagging requires the exact candidate commit to pass the Windows, Ubuntu and macOS distribution checks and verification of its packages. Independent DAW interoperability and the SDK 1.0 stable API scope remain open.

<a id="累積変更を分離したソースツリーで検証"></a>
## Checked the accumulated changes in a separate source tree

Verified four-language documentation in a temporary source tree made from the source archive and 54 local changed files. The untracked draft stayed in its original location. Checks passed for 636 pages, 89,683 local links, 195 illustrations, the public API index and the distribution workflow's static validation.

<a id="ostf-tools検証スクリプトの改行を環境間で統一"></a>
## Use consistent line endings in OSTF Tools verification scripts

Restored the Windows checkpoint checker to the published LF line endings and pinned both reference host scripts to LF. With automatic Windows line-ending conversion enabled, all three extracted files still matched the commit byte for byte. The macOS AUv3 and mixed AUv3/CLAP evidence also passed with the worktree checker.

<a id="公開時のmacos-auv3clap保存記録をwindowsで再照合"></a>
## Rechecked the published macOS AUv3 and CLAP saves on Windows

Downloaded two macOS CI artifacts from the SDK 0.13.0 release commit and verified the GitHub SHA-256 values. The checker from the published source ZIP verified eight OSTFP exports each from the AUv3 pair and the mixed AUv3 and CLAP session, plus one AUv3 direct-save report. Windows offline replay verified the macOS observations for PCM, Undo and retained device state.

<a id="公開sdkでvst3とclapの混在保存を照合"></a>
## Verified mixed VST3 and CLAP saves with the published SDK

Using the published SDK 0.13.0 npm and wheel, the Windows reference host stored a VST3 and a CLAP device in one OSTFP. Eight OSTFP exports verified that only the edited device state changed, both PCM streams matched after restart, stale edits were refused and Undo worked. The exports and both plug-in identities were also checked offline.

<a id="nodejs-22131とpython-3119で実vst3の同期を照合"></a>
## Verified native VST3 sync with Node.js 22.13.1 and Python 3.11.9

The Windows reference host passed 11 SQLite-backed Project Sync stages with published SDK 0.13.0 on Node.js 22.13.1 and Python 3.11.9. All seven OSTFP files, three VST3 wire files and the sync trace matched the Node.js 24.19.0 and Python 3.12.14 capture byte for byte.

<a id="更新したproject-sync検査を実vst3で再実行"></a>
## Replayed the updated Project Sync checker with a native VST3

Using isolated installations of the published SDK 0.13.0, Windows reference hosting repeated all 11 Project Sync stages with the same native VST3 fixture. Seven OSTFP exports covering save, reopen, Undo, Redo and refusals, plus the VST3 descriptor, request and proposal, matched the earlier run byte for byte. Offline replay passed with the updated checker.

<a id="project-syncの実ホスト検査で取引ログの更新を確認"></a>
## Check for a fresh transaction log in live Project Sync verification

When a DAW executable and transaction log are supplied for live Project Sync, the checker refuses empty logs or logs unchanged from before the run. Import and offline verification check the retained nonempty log and its identity. Fourteen mock regression tests passed on Windows. A measurement in an independent DAW remains pending.

<a id="検証済み配布物で草案候補スキーマの工程を実行"></a>
## Ran draft and candidate schema checks on the verified packages

Checked the npm and wheel hashes against the Windows distribution report and ran the additional draft and candidate schema tests on the same installations. All 18 public-layout schemas compiled, and the regenerated catalog matched the prior Windows result. Standalone Core and OSTFP passed title and subtitle edit and reopen checks and rejected changes outside the edit.

<a id="windowsの配布検査を再実行しレポートを照合"></a>
## Completed the Windows package replay and checked its report

With the same 600-second child timeout as CI, the npm and wheel builds and distribution checks completed, including the CLI stage that previously timed out. The report, archives, profiles, notices and MusicXML, Lite and SQLite evidence were verified. This run did not enable optional draft and candidate schema checks, and the worktree had uncommitted changes, so the report is local evidence.

<a id="python-wheelの生成時刻をソースコミットに揃える"></a>
## Use the source commit timestamp when building Python wheels

Windows wheel rebuilds had identical contents in all 82 files and differed only in ZIP timestamps. Two builds using the source commit timestamp matched byte for byte, and distribution CI now uses that setting.

<a id="conversion-apiの配布検査をsdk対応表と連動"></a>
## Check installed Conversion APIs against the SDK scope

The SDK scope now supplies the Core and OSTFP to Lite report API names for checks of the functional entry point in both languages. The same scope supplies the MusicXML opening tempo feature ID checked against the installed implementation profiles. In the published 0.13.0 packages, seven Lite conversion cases met the expected outcome, candidate and diagnostic contract in both languages.

<a id="展開したソースzipから資料と曲サンプルを検証"></a>
## Verified manuals and song samples from the extracted source ZIP

Restored the 5.4 reference from the extracted source ZIP and checked 636 pages in four languages and 89,615 local links. All 13 pinned 5.4 song samples and the paired 6.0 Core and OSTFP files passed. The archive verifier now checks generated index links against every member and refused missing links and incorrect destinations.

<a id="規格とsdkのソースzipを全ファイル照合"></a>
## Verified every file in the specification and SDK source ZIP

Distribution CI now verifies the source ZIP SHA-256 and receipt, the checksums for all archive members, the specification and SDK versions, and the source commit. On Windows, two archives from the same develop commit matched byte for byte and verification covered all 2,913 files in each. Test archives with missing checksums, changed member data, or a mismatched version or commit were refused.

<a id="配布互換性とc-abiの比較基準を統一"></a>
## Use the same published baseline for package and C ABI compatibility

The npm and wheel checks, Portable DSP C ABI replay and distribution aggregation now use the same SDK 0.13.0 release receipt. The tag and receipt identify the same commit. Of the 179 Portable DSP files compared between Git and the published ZIP, 95 matched byte for byte and 84 differed only in line endings. Static workflow checks passed.

<a id="portable-dspのabi再試験結果をci成果物に追加"></a>
## Retain Portable DSP ABI replay results as CI artifacts

The shared-library replacement test with the SDK 0.13.0 C executable saves the executable and library SHA-256 values and the observed output as JSON. Each Linux, Windows and macOS job can retain its report. The Windows report capture succeeded with byte-identical DLLs, and static workflow checks passed. The updated GitHub Actions jobs have yet to run.

<a id="portable-dspのdebugrelease導入を検証"></a>
## Verified Debug and Release installations of Portable DSP

Built Portable DSP from the published SDK 0.13.0 source ZIP with MSVC on Windows. Installed file hashes confirmed that both CMake configurations pointed to the last installed libraries when using a shared prefix. With a separate prefix per configuration, all 23 C++ sample tests and the C ABI sample test passed for each configuration. Installation guidance was updated in four languages.

<a id="npm配布物のtypescript型宣言66件を照合"></a>
## Compared 66 TypeScript declaration files in the npm packages

All 66 declaration files in published SDK 0.13.0 and the local Windows package matched after line-ending normalization. In a test copy that changed a phrase-generation argument from number to string, public export and existing consumer checks passed, and the compatibility report identified the changed file.

<a id="配布ciの集約で互換性試験の結果を確認"></a>
## Check compatibility test results during distribution CI aggregation

When distribution CI imports the compatibility report, it checks retention of public APIs, TypeScript consumer results, and bidirectional SQLite handoff and interruption recovery. It rejects reports missing required test results even when the candidate commit and package hashes match.

<a id="jsonの全項目図を4言語で再生成して照合"></a>
## Regenerated and checked the JSON parameter diagrams in four languages

Regenerated the parameter diagrams from current 6.0, the pinned 5.4 reference and the drafts. All 584 files, including 70 diagrams in each of four languages, matched the repository copies after line-ending normalization. The index lists 19 families and seven registered entry points. [JSON parameter diagrams](../../../images/schema-diagrams/ja/README.md)

<a id="公開版とローカル配布物でフレーズ生成を照合"></a>
## Compared phrase generation across released and local packages

Using SDK 0.13.0 from the release and locally built Windows packages, JavaScript and Python adopted offline candidates into 4/4 and 3/4 OSTFP projects and reopened them. All four outputs for each meter matched byte for byte. The checks covered note counts for lead, bass and drums, preservation of routing and assets, and updated Manifest and Production Session hashes.

<a id="ローカルの配布検査を一通り実行"></a>
## Run the full local distribution checks

Rebuilt the npm package and wheel from the current Windows worktree and checked the isolated CLI, grouped APIs, schema conformance and Core and OSTFP round trips. Artifact verification, including the notice files, and compatibility against the published SDK 0.13.0 also passed. The clean-candidate checker rejected this report because the worktree contained uncommitted changes. [Distribution verification instructions](RELEASE_POLICY.ja.md)

Verified the same packages with Node.js 22.0.0 and Python 3.11.9. The grouped APIs loaded, and the MusicXML opening-tempo and repeat results matched the distribution evidence byte for byte.

<a id="配布物のライセンスと第三者通知を照合"></a>
## Verify distribution licenses and third-party notices

The five license and notice files in the published SDK 0.13.0 npm package and wheel matched their sources. The Portable DSP license was also verified in the published source ZIP and the local installation. The checks rejected an npm archive missing its third-party notice, a wheel with a changed Unicode notice, and evidence with a modified notice hash. [License scopes](../LICENSE-POLICY.md)

<a id="変換apiの初回収録版と機能宣言を照合"></a>
## Verify the first release and capability declarations for Conversion APIs

The published packages confirmed that the MusicXML import APIs and Lite conversion reports first shipped in SDK 0.13.0. Both SDK profiles declare opening-tempo import. Repeat import is available through public Python APIs and covered by execution evidence. The scope table records these distinctions, and the packaged functional group check passed. [The SDK range.](../../../../sdk/SCOPE.json)

<a id="公開sdkとの互換性比較を配布ciに追加"></a>
## Compare the candidate SDK with a published SDK in distribution CI

Added an Ubuntu distribution step that checks the published SDK 0.13.0 packages and compares them against the candidate installations. The CI-pinned Node.js and Python runtimes verified 30 language and entry-point surfaces and the grouped TypeScript consumer on Windows. The updated Ubuntu job has yet to run. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

The compatibility report records the candidate commit and the SHA-256 hashes of the npm archive and wheel. The distribution summary checks them again. A test with one modified installed Python file was rejected before the public API comparison.

Replayed the updated aggregate checker locally with evidence from all three environments used for SDK 0.13.0. The original command reproduced the published report byte for byte. The updated check included the compatibility report and rejected a copy with a modified wheel SHA-256.

<a id="portable-dspの配布ciにsdk-0130のc-abi比較を追加"></a>
## Add the SDK 0.13.0 C ABI comparison to distribution CI

On Windows x64, a C executable linked against the published SDK 0.13.0 produced identical output with a locally rebuilt replacement DLL. The check also records the outcome and byte identity when both libraries are identical. The updated GitHub Actions jobs have yet to run. [Portable DSP verification](../sdk/portable-dsp/README.md)

<a id="python公開apiの既定値を照合"></a>
## Compare Python public API defaults

The comparison between the published SDK 0.12.0 wheel and the 0.13.0 installation retained 240 root API defaults. The 0.13.0 self-check compared 261 and recorded nine defaults, including functions, outside automatic comparison. The checker rejected a disposable copy with a changed numeric default even though its name and optionality were unchanged. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="typescriptの機能別入口を使う利用側コードを検証"></a>
## Verify a TypeScript consumer of the grouped entry points

A strict TypeScript consumer used the published SDK 0.13.0 to apply the MusicXML opening tempo of 108.125 to Core, receive the update through Project Sync and validate the OSTFP. Type checking rejected a disposable copy whose conversion function still had its public name but required an additional argument. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="portable-dspの公開版どうしでc-abiを照合"></a>
## Compare the C ABI across Portable DSP releases

Built Windows x64 DLLs from the SDK 0.12.0 and 0.13.0 release tags. All 48 earlier exported C functions and five public structure declarations were retained. A C executable linked against 0.12.0 produced the same result with the 0.13.0 DLL. Both libraries reported ABI 1, and the capability ID enumeration function is available in 0.13.0. [C ABI library replacement check](../sdk/portable-dsp/README.md)

<a id="sdk-0130の公開配布物でproject-syncを検証"></a>
## Verify Project Sync with the published SDK 0.13.0 packages

Installed the published npm package and wheel in isolation on Windows. The reference host and native VST3 fixture verified 11 stages and seven OSTFP files, covering save, reopen, Undo, Redo and rejection of a request from a connection established before reopening. An independent DAW run requires an adapter that records the DAW's own edits and saves. [Project Sync verification procedure](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

<a id="sdk-0130の機能別apiを互換性検証に追加"></a>
## Check compatibility for SDK 0.13.0's grouped APIs

Verified 10 entry points in the published npm package and eight grouped modules in the published wheel. The checker rejected a copy missing a Core export that remained available at the Python root, and a modified copy of the installed npm package. The existing comparison against 0.12.0 also passed. [Public API compatibility checks](../sdk/API_ARCHITECTURE.ja.md#released-api-compatibility)

<a id="sdk-0130の正式公開"></a>
## OSTF SDK 0.13.0 published

Built and isolated the npm package and wheel on Windows, Ubuntu and macOS. Downloaded all five published files and verified their sizes and SHA-256 hashes. The specification edition remains OSTF 6.0.0. [The public result.](../../../releases/receipts/SDK-0.13.0.json) · [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48688019471)

<a id="sdk-0130の正式公開に向けた候補を整理"></a>
## Prepare the SDK 0.13.0 release scope

SDK 0.13.0 targets the published OSTF 6.0 specification and covers the current functional APIs, scoped MusicXML conversion, Project Sync and Portable DSP. Publication follows compatibility and distribution checks for the selected commit. [SDK 0.13.0 release notes](releases/SDK-0.13.0.md)

<a id="musicxmlの下限試験を配布アーカイブと照合"></a>
## Verify MusicXML runtime-floor tests against the distribution archives

Before running MusicXML tests, verify the installed SDK files against the original npm and wheel contents. The check also rejects a substituted file that has no effect on the conversion results. [SDK distribution verification](RELEASE_POLICY.ja.md)

<a id="不正な通知を拒否してproject-syncの更新を続ける"></a>
## Reject malformed notices and continue refreshing Project Sync

Both SDKs return the same diagnostic for a malformed notice during a pending read. The pending request keeps its subscription ID and revision, and a valid reply can still refresh the view. [Runnable Project Sync example](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="不正な読み取り範囲をostf-toolsの共通診断で拒否"></a>
## Reject invalid read scopes with a consistent OSTF Tools diagnostic

Python and JavaScript now report the same diagnostic for an object or array used as a subscription's read scope. The check used the existing subscription and edit permission to add a scale and restore the original with Undo. [Runnable Project Sync example](../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)

<a id="ostf-toolsの初期接続を記録して再検証"></a>
## Record and replay OSTF Tools initialization

The standalone Core and OSTFP editing checks retain the host's offer and the Tool's identity, operations and settings schema. Replay verifies the trace digest and the contents of the exchange. [DAW interoperability verification](../examples/sdk/tools-editing/README.md#verify-a-daw-integration-against-a-recorded-source-revision)

<a id="javascriptの機能別apiを実行時に照合"></a>
## Check JavaScript API groups at runtime

The check loads the installed npm package through the same entry points an application uses and confirms that it contains the runtime APIs declared by the source. All 66 names across eight groups matched. The check rejected a copy with a Core runtime export removed while its type declaration remained. [Installed functional API check](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="pythonの機能別apiをソースとwheelで照合"></a>
## Compare Python API groups in the source and wheel

The check compares every public name in the wheel's Python API groups with the source. All 138 names across eight groups matched. A copy whose Core public names omitted `package_score` was rejected. [Installed functional API check](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

TypeScript now runs the same comparison. All 130 declarations matched in the unmodified npm package. A copy missing a Rendering type-only export was rejected.

<a id="機能別apiの型宣言を配布検査で照合"></a>
## Check functional API type declarations in installed packages

The check verifies that the installed npm entry points share the package root declarations, including type-only exports. It matched 130 declarations across eight groups in the unmodified package and rejected a copy with an unrelated Rendering type. [Installed functional API check](../sdk/API_ARCHITECTURE.ja.md#installed-functional-api-groups)

<a id="portable-dspのc-abiで先読みより短い入力を検証"></a>
## Verify input shorter than the lookahead through the Portable DSP C ABI

With three frames of lookahead and one input frame, discard the first three frames across the process and drain outputs to recover one limited frame. The installed Windows library passed this check while switching between planar and interleaved buffers. [C ABI limiter](../sdk/portable-dsp/README.md)

<a id="reproducibilityの依存先idの診断を統一"></a>
## Align Reproducibility dependency ID diagnostics

For a fixed 5.4 OSTFP, the resource checks report the array location for duplicate dependency strings and the individual item locations for non-string values. JavaScript and Python now return the same diagnostics. [Validator contract](../sdk/API_REFERENCE.md)

<a id="60-ostfpのスコア検証にメンバーパスを追加"></a>
## Include the member path when validating the score in a 6.0 OSTFP

When a 6.0 OSTFP score has a problem such as a missing Voice reference, validation returns the actual Manifest member path along with the JSON Pointer. [Validator contract](../sdk/API_REFERENCE.md)

<a id="musicxmlの反復記号と括弧の省略を報告"></a>
## Report omitted MusicXML repeat and ending details

Repeat import reports the original part, measure and barline position when it cannot carry over details such as repeat decorations and first or second ending labels. Standalone Core and OSTFP return a partial candidate with the playback order when omissions are explicitly allowed. [Repeat import example](../examples/sdk/musicxml-playback/README.md#repeat-order-core-stage)

<a id="musicxmlのテンポ記号で省略される書式を報告"></a>
## Report omitted formatting in MusicXML tempo marks

Opening-tempo import reports the source location when it cannot carry over parentheses, fonts or similar details. The default returns no candidate. Explicit permission allows a partial conversion with the tempo value and basic mark. [MusicXML import examples](../examples/sdk/musicxml-playback/README.md)

<a id="sqliteの確定直後にプロセスが終了した場合を検証"></a>
## Verify recovery when a process exits immediately after a SQLite commit

Using the installed npm and wheel packages, the SDK in the other language reopened the checkpoint after the writer committed an event to SQLite and exited before replying. Resending the same event kept the revision and stored bytes intact. [Distribution audit procedure](RELEASE_POLICY.ja.md)

<a id="crustプレビューの試験記録を3環境で照合"></a>
## Compare C++ and Rust preview test records across three platforms

The native reader aggregation rechecks the platform, commit, SHA-256 of the logs and binaries, and test counts for Linux, macOS and Windows. [Native reader verification](RELEASE_POLICY.ja.md#native-reader-matrix)

<a id="windowsのmusicxml下限試験を配布報告と照合"></a>
## Check the Windows MusicXML runtime-floor tests against the distribution report

The distribution CI aggregation checks the Node.js and Python versions recorded by the Windows runtime-floor tests, both MusicXML results and the SHA-256 of the original distribution report. [Distribution audit procedure](RELEASE_POLICY.ja.md)

<a id="配布用cとrustで単体スコアの読み取りを検証"></a>
## Verify standalone score reading with the distributed C++ and Rust SDKs

On Windows, separate C++ and Rust consumer projects verified fractional sample positions in a standalone score and the recording’s SHA-256. C++ used an installed CMake package and Rust used a freshly built crate. The distribution workflow now runs the same checks. [Using C++](../sdk/cpp/README.md#use-the-installed-c-reader) · [Using Rust](../sdk/rust/README.md)

<a id="sdkの対応下限でmusicxmlとsqliteを検証"></a>
## Verify MusicXML and SQLite at their minimum runtime versions

The installed SDKs produced MusicXML evidence on Node.js 22.0.0 and Python 3.11.9 that matched the distribution test. The same comparison was added to the Windows workflow. SQLite save conflicts and reopen were verified on Node.js 22.13.1. [Distribution verification procedure](../sdk/README.md#隔離した配布物の検証)

<a id="musicxmlの公開範囲と配布apiを照合"></a>
## Verify the MusicXML scope against the distributed API

The scope lists MusicXML import operations by language. The installed Conversion group exposes the required functions, and compatibility with the published SDK 0.12.0 packages was checked again. [Functional API architecture](../sdk/API_ARCHITECTURE.ja.md)

<a id="保存したclapサイドチェーンを配布sdkで再現"></a>
## Replay saved CLAP sidechain settings with the distributed SDK

The Windows MSVC and LLVM-MinGW builds reopened each other’s saved sidechain curves. The LLVM-MinGW build also verified examples saved on Linux and macOS. Rendering begins only after the probe confirms native state restoration. A damaged state blocks rendering. [Save and reopen procedure](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

<a id="インストール済みportable-dspでclapを検証"></a>
## Verify CLAP using an installed Portable DSP package

The Windows LLVM-MinGW build linked CLAP modules against the installed Portable DSP package. The reference host and independent validator ran with PATH limited to Windows system directories. The CLAP instrument and C ABI produced matching stereo output in PCM16 and PCM24. [CLAP build instructions](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect)

<a id="windowsの異なるコンパイラ間でportable-dspのc-abiを照合"></a>
## Verify the Portable DSP C ABI across Windows compilers

An existing MSVC-linked C application and an LLVM-MinGW-linked C application produced the same output after replacing their DLL with one built by the other compiler. The verification uses the original import name only in its test directory and records both filenames. [C ABI verification procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="vst3とclapの状態を配布sdkで照合"></a>
## Verify VST3 and CLAP state with the distributed SDK

The distributed wheel edited VST3 and CLAP gains in turn and checked PCM after saving, restarting and Undo. The distributed npm package also opened eight OSTFP archives and checked that the other plug-in kept its state and that Undo restored the previous state. [Checkpoint verification procedure](../examples/sdk/tools-editing/README.md#verify-vst3-clap-checkpoints)

<a id="配布sdkでvst3の保存と再読込を検証"></a>
## Verify VST3 save and reopen with the distributed SDK

The VST3 save and reopen comparison uses the same installed SDK in the parent process and in its writer and reopen workers. The reference host captured 11 Project Sync stages and seven OSTFP exports, which were verified offline. [VST3 verification procedure](../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding)

<a id="sdk配布報告でmusicxmlの反復試験を確認"></a>
## Check MusicXML repeat tests in SDK distribution reports

Current distribution reports require evidence for both opening-tempo and repeat import from MusicXML. Standard verification can still examine historical reports against the evidence recorded at the time.

<a id="ostfpの反復取り込みをpython-conversion-apiで公開"></a>
## Expose OSTFP repeat import through the Python Conversion API

Review the measure map and affected members before creating an OSTFP save candidate. For an OSTFP with a recording, each Visit lists its WAVE source range. [OSTFP repeat import API](../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

<a id="ostfpの反復取り込みをpython-sdkの内部に移設"></a>
## Move OSTFP repeat import into the Python SDK

The Python package now contains package validation, recording range review and repeat candidate staging. The repeat and tempo reference commands share this code.

<a id="ostfpの反復候補を承認済みの入力から作る"></a>
## Stage an OSTFP repeat from approved inputs

The reference OSTFP workflow rejects an archive changed after preview before opening it and reports values that cannot be represented in JSON. Reapplying an existing plan returns the original archive bytes.

<a id="musicxmlの反復をpythonのconversion-apiから取り込む"></a>
## Import MusicXML repeats through the Python Conversion API

The wheel now includes preview and staging for importing a MusicXML repeat into an existing standalone Core using an explicit measure map. The existing APIs and reference commands remain available, and a separate application can call the Python entry points. [Repeat import API](../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

<a id="musicxmlの反復を録音付きostfpでプレビュー"></a>
## Preview a MusicXML repeat in an OSTFP with recordings

A project with PCM WAVE recordings can preview the source frames and window exhaustion for each Visit. Staging requires the same reviewed preview and preserves the WAV bytes. [Importing repeats with recordings](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの反復候補をnpmとwheelで照合"></a>
## Verify MusicXML repeat candidates with npm and wheel

The npm SDK opens the Core and OSTFP candidates produced with the Python wheel. It verifies note order across eight Visits and preservation of the WAV. A change to the measure mapping after preview gives the same diagnostic for standalone Core and OSTFP. [Import a MusicXML repeat](../examples/sdk/musicxml-playback/README.md#repeat-order-ostfp-stage)

<a id="musicxmlの冒頭テンポと同じ位置にある強弱ペダルの省略を報告"></a>
## Report dynamics and pedal omissions at the MusicXML opening tempo

Playback dynamics and pedal commands on the same sound element as the opening tempo are recorded as omissions. Strict conversion produces no candidate. Allowing omissions returns a tempo candidate and the original location. [MusicXML conversion procedure](../examples/sdk/musicxml-playback/README.md#inspect-the-initial-tempo-before-importing)

<a id="rustのcargoアーカイブを外部アプリから利用"></a>
## Using the Rust Cargo archive in an external application

The API group tests now ship with a small score so they can run from the local Cargo archive. Distribution verification also reads the title and track name through a separate Cargo project. [Using the Rust SDK from another application](../sdk/rust/README.md#use-the-crate-from-a-separate-application)

<a id="インストールしたc-sdkを外部プロジェクトから利用"></a>
## Using the installed C++ SDK from an external project

On Windows, an external CMake project used the relocated C++ SDK to read stored and Deflate OSTFP files. The ZIP-only configuration also passed. Distribution verification retains the external sample's executable and log. [C++ SDK installation](../sdk/cpp/README.md#use-the-installed-c-reader)

<a id="ostf-toolsの起動編集記録を配布検証の集約ジョブで照合"></a>
## OSTF Tools startup and editing evidence checked by the distribution aggregation job

The records from the three runners now include their capture operating system. The aggregation job rechecks shutdown acknowledgements, Save, Undo and restart after a conflict. [Distribution verification instructions](RELEASE_POLICY.ja.md)

<a id="外部ホスト検証にostf-toolsの終了応答を追加"></a>
## OSTF Tools shutdown added to external host verification

For standalone Core and OSTFP, the checker verifies editing and Undo after a valid acknowledgement and checks that project state is preserved after a mismatched ID or a rejection. The tool's received request and prepared reply can be retained and checked again without launching the host. [Startup and editing verification](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="ostf-toolsの接続終了を2つの参考ホストで確認"></a>
## OSTF Tools shutdown verified in two reference hosts

When a Tool opts in, the JavaScript and Python reference hosts confirm its acknowledgement and clean exit before previewing or applying the proposal. All 14 Windows tests passed, including closure on EOF for older Tools. A wrong or rejected acknowledgement or a timeout left the score, SQLite checkpoint and Undo unchanged. Independent DAWs and other operating systems remain unverified. [Reference host behavior](../examples/sdk/tools-editing/README.md#check-a-local-approval-before-starting-the-tool)

<a id="portable-dspのrelease-dllでブロック処理時間を測定"></a>
## Measure Portable DSP block processing with the Release DLL

A standalone Windows C program called FIR, automated sidechain compression and lookahead limiting in sequence. In three runs at 48 kHz with 256-frame blocks, the median over 20,000 blocks ranged from 43.5 to 44.9 µs and p99 ranged from 138.0 to 148.2 µs. The counts above the 5.333 ms block period were 1, 0 and 0. [C ABI heap measurement procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのdllをまたぐメモリー確保を検証"></a>
## Verify heap use across the Portable DSP DLL

A Windows Debug build was used to measure delay, gain ramps, FIR, sidechain compression, and lookahead limiter processing and drain through the C API. The probe observed CRT allocation and release during delay setup and teardown, and zero calls of either kind during prepared processing. [C ABI heap measurement procedure](../sdk/portable-dsp/README.md#call-fixed-gain-through-the-c-abi-preview)

<a id="portable-dspのcハンドルを並行処理で検証"></a>
## Verify separate Portable DSP C handles in parallel

Three threads processed different delay lengths with the C ABI installed on Windows. Each handle preserved its own history as processing alternated between interleaved and planar buffers. Two earlier C programs linked against ABI 1 produced identical output with the replacement DLL. [Using Portable DSP](../sdk/portable-dsp/README.md)

<a id="musicxml変換結果を配布監査に保存"></a>
## Retain MusicXML conversion results in the distribution audit

The distribution evidence now retains the opening-tempo conversion results so the matrix can check their identity across Windows, Ubuntu and macOS. With three simulated environments, the verifier detected missing and modified results. [Distribution verification procedure](RELEASE_POLICY.ja.md)

<a id="冒頭テンポ変更後の録音クリップの出力を検証"></a>
## Verify recording playback after changing the opening tempo

The five OSTFP checkpoints saved by the SDK reference host each supplied two WAV sources. An offline clip engine from a separate DAW rendered ten isolated stems at 48 kHz, which were compared with the original samples. At 100 BPM the recording start moved from frame 24,000 to 28,800, and the overdub from frame 36,000 to 43,200. Source offsets and the silent tail also matched. [Recording playback verification](../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

<a id="保存済みの再生テンポを使うmusicxml取り込みを検証"></a>
## Verify MusicXML import with a saved playback tempo

The case reuses 108.125 BPM from a valid Core 6.0 score and adds a dotted-quarter mark at 90. npm and wheel produced identical bytes. The input and four outputs passed the public Core schema. [Opening tempo verification](../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

A Windows DAW from a separate repository opened standalone Core and OSTFP files, changed six note velocities and saved copies. Both scores matched on reopen and preserved the playback timeline and printed tempo mark.

The same DAW's offline playback engine ran a test instrument that emits a short pulse for each Note On. At 48 kHz, one quarter note at 108.125 BPM produced a pulse at frame 26,636. Keeping the printed mark and changing the playback tempo to 120 BPM moved it to frame 24,000. PCM matched before and after adding the mark, and before and after the DAW resave. Hardware audio output and playback with ordinary instruments remain unverified.

<a id="conversionからostfpのスコアを取り出す"></a>
## Extract an OSTFP score from Conversion

The TypeScript and Python functional entry points now expose score extraction. A project with audio assets verified the original OSTFP bytes, extracted score bytes and list of omitted members. [Functional API architecture](../sdk/API_ARCHITECTURE.ja.md#conversion-entry-points)
