<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-014.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-014.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-014.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-014.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 1301–1331

<a id="ostf-toolsの仕組みを5枚の図で解説"></a>
## Explain OSTF Tools in five diagrams

Illustrated discovery and negotiation, commit, synchronization, VST3 transport, and persistence in four languages.

[How OSTF Tools works](../../../OVERVIEW.md#tools)

<a id="ostf-toolsの同期クライアントをsdkに実装"></a>
## OSTF Tools Sync Client to SDK

TypeScript and Python’s Tool side have added re-acquisition based on the latest modifications, old responses destroyed, and cut-out view disabled. We performed the same harmony editing and Undo in both languages and verified that the old responses or other subscription responses were not included in the display view. The actual VST3 also confirmed re-connection with the rejection of the old response, repeated notifications, and read permits. Official release is reserved.

[Synchronization of the tool side.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md#using-the-sdk-in-the-tool)

<a id="ostf-toolsの同期ホストをsdkに実装"></a>
## OSTF Tools Sync Hosts to SDK

Added subscription, modification notifications and snapshots with reading range to TypeScript and Python. Even when we edited the harmony, the internal harmony was updated while keeping the note side choice, and Undo confirmed that it would come as a new modification in both languages. Official release is reserved. We opened the same VST3 in Windows for two instances, and verified that both the views are updated in Editing and Undo. Confirmation in independent DAW remains.

[The project is synchronized.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="開いているostf-toolsのプロジェクト同期を策定"></a>
## Open OSTF Tools Project Sync.

We added the specification to notify all the Tools that are subscribed, regardless of the screen display range, of the same project changes. Each tool automatically updates the permitted background data, and the old suggestions are not confirmed. SDK subscription processing and connection to VST3 is not implemented.

[The project is synchronized.](../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

<a id="第三者daw向けの受け入れ手順を公開"></a>
## Publication of third-party acceptance procedures for DAW.

Connecting external hosts to the common test of the real VST3 so that they can match the DAW storage, re-read and Undo. I connected the reference host to the external entrance and checked the test device. Third party DAW's conformity results are obtained by conducting the same test on the DAW adapter.

[Third party DAW exam procedure.](../examples/sdk/tools-editing/README.md#run-a-third-party-host-adapter)

<a id="実vst3の共通提案とsqliteのundoを検証"></a>
## Real VST3 common suggestions and SQLite's Undo check

Anonymous Windows VST3 received three operations proposals in common IID and compared them with single Core and OSTFP. The Python reference host re-connected SQLite and confirmed the rejection of old modifications, original consistency after Undo and the maintenance of separate projects. Third-party DAW remains a work to verify the same test input for real editing and connecting to the Undo.

[The real VST3 exam procedure.](../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)

<a id="共通のostf-toolで2つの参照ホストを照合"></a>
## Combining two reference hosts with a common OSTF Tool

The same test tool was connected to the JavaScript and Python reference host and compared editing, re-read and Undo with single scores and OSTFP. The following is to verify the real plugin transfer of the common proposal and the independent DAW’s storage and connection to the Undo.

[2 Hosts recovery procedure.](../examples/sdk/tools-editing/README.md)

<a id="ostf-tools編集プロファイルを策定"></a>
## Create the OSTF Tools editing profile.

Two DAWs defined a common contract for the note operation of the same Tool and the audio level addition to confirm, save and re-download. Next, connect the common path to the reference host and compare the results of 2 hosts using the same tool and input.

[Edit the profile.](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

<a id="フリーズと解除の保存仕様"></a>
## Freeze and discharge.

Production Session defines the freezing state, render reference, exchange, deactivation and failure treatment to maintain the original track. Structural testing is done in JSON scheme pieces. The SDK implementation and real sound travel test is the next project.

[Freeze is specific.](../spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="json構造図を4言語化し形式一覧と照合"></a>
## Localize JSON diagrams in four languages and audit format coverage

Generated full parameter diagrams in English, Japanese, Spanish and Simplified Chinese. The index covers 19 specification families and seven fixed JSON entry points. The previous 57 schemas are joined by 13 development drafts and a diagram of OSTF Tools runtime messages.

Confirmed the same row numbers and reference targets in all four languages. SDK execution tests were outside this documentation change. Update the translated descriptions and diagrams alongside future schema changes.

[Open the full JSON diagrams](../../../OVERVIEW.md#schema-trees)

<a id="全jsonパラメーターを仕様書の画像として図示"></a>
## Draw all JSON parameters as static specification images

The diagrams put the full hierarchy, schema descriptions and numbered references in static images. The illustrated index links each format and the cross-file map.

[Static JSON diagrams](../../../images/schema-diagrams/README.md)

<a id="全jsonパラメーターの参照ツリーを生成"></a>
## Generate linked JSON trees from the schemas

The generator builds navigable field trees for the current edition. The optional offline bundle adds every schema pinned in the 5.4 baseline.

[JSON parameter trees](../../../OVERVIEW.md#schema-trees)

<a id="midi楽譜の変換とプラグイン状態を図解"></a>
## Diagram MIDI, notation exchange and plug-in state

Six illustrations cover MIDI 2.0, expression, DAWproject, MusicXML, notation marks and plug-in state. The proposed notation adapter preserves printed marks and reports derived playback decisions.

[Conversion and playback design](../../../guides/en/score.md#format-exchange)

<a id="歌唱データと歌唱ソフトへの受け渡しを図解"></a>
## Illustrate vocal data and singing editor exchange

Three figures describe the vocal timeline, expression controls and proposed exchange with Synthesizer V and VOCALOID. Native project conversion and editor round trips remain unverified.

[DAW](../../../guides/en/score.md#vocal-arrangement)

<a id="曲とdawの保存項目を図示"></a>
## Show the JSON behind the song and project

The diagram uses a real demo to distinguish score ticks, clip-relative notes, source audio frames and the ZIP asset binding. It also shows runtime transport and the saved fields for repeated sections, takes and automation.

[DAW](../../../OVERVIEW.md#song-storage)

<a id="トラックからミキサーへの接続を図示"></a>
## Follow track data into the mixer

Four languages now show the links between track, MIDI messages, vocal data, instrument devices, recording inputs, channel controls and bus routes. The example project shows a direct output and a send from the same channel.

[DAW](../../../OVERVIEW.md#track-connections)

<a id="2つのチャンネルから同じバスへ送る"></a>
## Send two channels to one bus

The melody and recording each have a send to the parallel bus. Use a unique send ID throughout the mixer, even for disabled sends. If a later send repeats an ID, the routing report points to that entry with duplicate-send-id.

[two-sends.ostfp](../../../../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="歌唱レーンとサーバーでの呼び出しを図示"></a>
## Show vocal lanes and native server requests

The overview shows melody, backing vocals, displayed words and pronunciation beside the stored fields. A C++ request opens an OSTFP package and a Rust request opens a Core score. Both illustrate returning the title and track names to the browser.

[DAW tracks](../../../OVERVIEW.md#daw-tracks) · [Server request path](../../../OVERVIEW.md#choose-sdk)

<a id="dawのトラックとマスターの保存先"></a>
## Where DAW tracks and the master are saved

The illustrated overview now follows five DAW lanes into Lite, Core and Production Session. The production example routes both the melody and recording to its master. The score-only package has no production document. On Windows the headless C++ and Rust examples both read the same title and lead track. The application supplies the web interface.

The two diagrams were rendered in all four languages. The original Core clock implementation passed all five CI jobs on Windows, Linux and macOS.

[DAW](../../../OVERVIEW.md#daw-tracks) · [SDK](../../../OVERVIEW.md#choose-sdk) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46472468393)

<a id="スコアに保存したテンポでオーディオの境界を求める"></a>
## Match an audio boundary to the tempo saved in the score

On Windows the C++ and Rust examples each passed 65 checks against fractions calculated from the original decimals, including invalid inputs. All 54 checks for identifying a supplied recording also passed after the C++ examples began sharing their file reader.

`develop` · `e4a6a75c3bdd380332c337fc57b7b6444ac57fe6` · [selection_frames.cpp](../../../../examples/sdk/selection_frames.cpp) · [check_native_sample_frames.py](../../../../tools/check_native_sample_frames.py)

<a id="オーディオの選択境界で端数フレームを保持する"></a>
## Keep fractional frames at an audio selection boundary

Rust read the original decimal tempos and measured 441/10 frames for one source tick and 63504/1 for two beats at 44100 Hz. The Windows library suite passed 22 tests and skipped ten external-fixture tests. The executable matched 112 C++ reference vectors and 72 independently calculated rational durations.

The five CI jobs for the Lite filename amendment passed on Windows, Linux and macOS. [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46464967447)

`sdk/rust/src/score_frames.rs` · [selection_time.rs](../../../../sdk/rust/examples/selection_time.rs)

The C++ overview stores BPM as a double. Its frame fraction is exact for that stored value. At 480 PPQ and 44100 Hz, one tick at 120.1 BPM gives 64651283713228800/1408547695956241 through the C++ overview and 55125/1201 through the Rust source-byte query. At 120 BPM both give 735/16.

<a id="liteの曲を-ostfl-で保存する"></a>
## Save a Lite song as .ostfl

The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

Both SDKs expanded five renamed examples and the original 5.4 example to the same song content. A Python CLI round trip preserved that content for all six. All five renamed files retained their original SHA-256.

[D6-112](../spec/6.0/SPECIFICATION.md#lite-filename) · [practice.ostfl](../../../../examples/sdk/practice.ostfl)

<a id="rustで選択区間の秒数を読む"></a>
## Time a selection in the Rust preview

The Rust preview measured 1.44 seconds across two beats at 62.5 and 125 BPM. The Windows library suite passed 20 tests and skipped ten that require external fixtures.

`sdk/rust/examples/selection_time.rs` · `examples/sdk/decimal-clocks.candidate.ostf`

<a id="3拍子の2小節を試す"></a>
## Try a two-bar song in 3/4

Both installed SDKs expanded the illustrated 3/4 practice chart and recovered the same musical values. The Python CLI report matched the actual input and output bytes. Nine additional checks in each binding covered duplicate input keys, rounded numbers, edited IDs, timing beyond a section, and the distinction between song and lyric language.

`develop` · `cd759baa2ef54e38246f9b3a2e241b51262030c1` · [practice.ostfl.json](../../../../examples/sdk/practice.ostfl) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46456710895)

<a id="曲を切り替えても変換元を特定する"></a>
## Keep the source URI when the musician switches songs

A JavaScript regression covers five public conversion operations and a rejected package export. A mutable host selection and inherited getters supplied both locations. After switching to a second file, every report kept the original selection and the unchanged score member path.

`develop` · `a7fa0b1357a765890fa2a7adc82e9144454a4bf3` · [Core → Lite](../../../guides/en/score.md#lite-projection)

<a id="開いたファイルから書き出し操作を選ぶ"></a>
## Choose an export by its input file

Each binding now declares separate bounded conversion offers for a standalone score and a score-only project. Both affected profile tests passed in each language. The previously timed-out CLI suite passed when repeated with the same installed packages. A separate JavaScript check found that changing the selected file while an export was pending could put the new URI beside the old score fingerprint. The next change will capture the locations at invocation.

`develop` · `b536d10f874b7bba55a964ae67b3ff1cef4998c7` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46454156801)

<a id="スコアだけのプロジェクトから4つのコードを渡す"></a>
## Export four chords from a score-only project

The JavaScript and Python bindings exported the four chords from a score stored under music/rehearsal.ostf, with a loss entry for each authorized omission. Tests rejected an unapproved language list, a different project ID and an extra companion. Each binding uses its own emitted bytes for the output fingerprint. The TypeScript declaration now exposes the completed report to consumers using strict type checking.

`develop` · `2729f05d02fe1c08832d94bfa01b1fd300c4d8b7` · [rehearsal.ostfp](../../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../../examples/sdk/lite-projection/list-omissions.mts)

<a id="liteに書き出せないときに元の曲を残す"></a>
## Keep the original song when a Lite export is refused

With only subtitle authorized, the earlier SDKs returned the languages pointer without a rejection report. The development SDKs now preserve the input artifact identity, requested policy and remaining loss in a rejected report. JavaScript passed three focused conversion regressions and Python passed the corresponding three. The four manuals use the existing diagram of this same chord progression. Next extend the same explicit projection to an otherwise dispensable score-only package, retaining the package identity and the exact score member path.

On Windows the installed npm package and wheel returned the same rejection report. The example score and report passed their respective schemas. In a score-only project both strict readers identified the archive and located subtitle and languages in its nested score member.

`develop` · `50329c68d0b4109ec9e783446480d2a85db77d4f` · [Core → Lite](../../../guides/en/score.md#lite-projection) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46446500277)

<a id="候補版の回帰試験でインストール先のvalidatorを使う"></a>
## Use the installed Validator throughout candidate verification

The mixed-depth example and the exchange of audit records passed all five CI jobs at d15fae7c. The new candidate test at 9b6edad0 attempted to launch the source-tree Validator during the isolated package check. The Linux runner had no source build. The corrected test launches the Validator from the same npm installation for both graph and audit checks.

The complete local Windows package check passed with the corrected test. The owner selected develop-only for this execution. Work proceeds on the branch; publication is deferred.

For the next Lite milestone, a standalone score containing both subtitle and languages reproduced a missing rejection report. The requested omission covered only the subtitle. The SDK returned the languages pointer but no report identifying the source. The next check will assert the exact input identity, requested policy, refusal reason and absence of a Lite output.

`develop` · `9b6edad0e4ed9ebae31e96e31db6348b0e4b2523` · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46442330128) · [SDK 0.11.0](releases/SDK-0.11.0.md)

<a id="rmsで小さな差を保持し候補版の配布範囲を確定"></a>
## Preserve quiet errors in RMS and freeze the SDK candidate

At d15fae7c the RMS of 33 full-scale differences followed by 34 one-step differences rounded down to 1.4036199695327995. Reversing the sample pairs gave a different verdict at a tolerance of 1.4036199695328. Both corrected SDKs returned 1.4036199695328022 in both orders, matching the independent integer and Decimal calculation. The installed test selection now includes the complete observation regression.

Verify SDK 0.11.0 as a candidate against the clean source commit. Compare installed package identities, capability declarations, both PCM examples and both audit directions on the three CI systems. Inspect the release source ZIP and its checksums. The next development milestone will use a remaining documented operation after the candidate contents are pinned.

`develop` · `d15fae7cbd2784ecee85140c40f5e756a5c8617b` · [SDK 0.11.0](releases/SDK-0.11.0.md) · [JSON](../../../../sdk/fixtures/pcm-depth-comparison.json)

<a id="チャンネル数が違う録音の監査記録をsdk間で交換"></a>
## Exchange a channel-mismatch audit between SDKs

The installed Windows JavaScript and Python SDKs each produced an audit for a synthetic project with a 24-bit stereo take and a 16-bit mono reference. Each Validator checked the other SDK’s saved record, including the project pin and both recordings, and rejected six invalid input cases. No peak or RMS value was produced. The four illustrated guides now show the two frames and why a channel comparison stops.

CI for dedc7a76 caught three generated API pages pointing to the older test instead of the new runnable example. Regenerated the pages and their language editions. Next verify the clean distribution jobs and freeze the candidate with the existing recording-comparison scope.

`develop` · `dedc7a76b634dabfc701859163acb0b722b08ff0` · [PCM](../../../guides/en/audio.md#pcm-depth) · [CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/46440432406)
