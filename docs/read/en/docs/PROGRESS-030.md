<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-030.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-030.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-030.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-030.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 2901–2945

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
