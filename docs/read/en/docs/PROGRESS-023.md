<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-023.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-023.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-023.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-023.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 2201–2300

<a id="portable-dspのc音源をチャンネル別バッファに直接レンダーする"></a>
## Render Portable DSP C instruments directly into separate channel buffers

The single and polyphonic sine instruments gained C APIs for separate channel buffers. The external C example switches layouts with two notes sounding and checks both channels against interleaved rendering. It also verifies that rejecting overlapping buffers or an unknown event preserves note state and output.

<a id="apple向けc-abiの公開シンボルを公開ヘッダーから生成する"></a>
## Generate Apple C ABI exports from the public header

The Portable DSP Apple linker configuration now uses the public declarations in `c_api.h`. A Darwin CMake configuration on Windows matched the previous 49 functions, read a multiline declaration and detected duplicate or unrecognized declarations at configuration time.

<a id="wavとmcpの音源機能をネイティブ一覧から取得する"></a>
## Discover WAV and MCP instrument features from the native library

The sine voice, delay send and voice-pool WAV and MCP examples determine whether to offer note choke, gain and frequency changes from C ABI capability IDs. Older libraries without the list use brief isolated audio tests to select supported events.

The Apple shared library export list now includes the capability function that was missing in the previous macOS CI run.

<a id="portable-dspの共有ライブラリから処理機能を調べる"></a>
## Discover processing capabilities in the Portable DSP shared library

The C ABI enumerates capability IDs. An external application can offer a lookahead limiter or per-note pitch changes according to the loaded library. The previous pkg-config check built and ran the C example on Ubuntu after relocation to an installation path without spaces.

<a id="ostf-toolsのアダプター適用範囲を明確にする"></a>
## Clarify the OSTF Tools adapter scope

The parameter catalog and development plan place AAX outside adapter specification, implementation and conformance and explain the existing format identifier in Production Session. Ubuntu failed the Portable DSP pkg-config flag check for a path with spaces. The relocation check now uses a path without spaces, and the guide directs users with such paths to CMake.

<a id="pkg-configでインストール済みportable-dspのc-abiを見つける"></a>
## Find the installed Portable DSP C ABI with pkg-config

The optional Portable DSP C ABI now installs pkg-config metadata. Windows verified a custom nested library and header layout in an install path with spaces and matched the metadata version to the shared library's runtime ABI. Ubuntu CI checks discovery and compilation after relocating the installation.

<a id="cmakeでportable-dspの必要なコンポーネントを指定する"></a>
## Select installed Portable DSP components in CMake

The installed CMake package can require the optional C ABI during configuration. Windows verified Core-only and C ABI builds in separate install paths, built both external consumers, and confirmed that missing required components are rejected.

<a id="試聴で測ったピークをスコア上の位置に対応付ける"></a>
## Relate measured audition peaks to their exact score positions

The Phrase audit reports the exact fractional Source Tick for each measured peak. Windows checked both tempo maps against independent frame-to-tick calculations, and a fractional-boundary fixture confirmed that positioning uses the exact boundary rather than its rounded display frame.

<a id="フレーズ比較図にスコアのテンポ変更位置を示す"></a>
## Mark score tempo changes on Phrase comparison plots

The Phrase comparison SVG draws each score's Source Tick markers at their rendered sample frames. Windows verified different tempo-change positions on a shared 90000-frame scale and checked rejection of invalid standalone markers.

<a id="フレーズ試聴のフレーム位置をスコアのsource-tickに対応付ける"></a>
## Relate Phrase audition frames to the Score's Source Ticks

The Phrase example can expose a tempo-boundary table with exact rational frames and rounded sample positions. Windows checked a cropped 6/8 excerpt with a tempo change, fractional frame boundaries, and separate clock summaries for both scores in an MCP comparison.

<a id="フレーズの2つの版でピークとrmsを比較する"></a>
## Compare the measured levels of two Phrase auditions

Phrase audition now compares the same selection in two scores. On Windows the PCM24 bass comparison matched the two separately saved WAVs and detected higher RMS after a velocity edit. A second score with a different duration was refused.

<a id="フレーズ試聴のピークとrmsを図にする"></a>
## Plot peak and RMS for a Phrase audition

The Phrase client can write an SVG from measured audition windows while leaving the WAV temporary. A Windows PCM24 test checked that the peak bars and RMS lines match the measured values, including the final partial window, and checked refusal to overwrite the SVG.

<a id="フレーズ試聴の音量変化を短い区間ごとに測る"></a>
## Measure how the level changes during a Phrase audition

Phrase audition can now measure peak, peak position and RMS in consecutive windows using the native inspector. On Windows, a 90000-frame PCM24 bass audition produced three 24000-frame windows and one 18000-frame window matching the saved WAV inspection. Oversized and zero-window requests were rejected.

<a id="フレーズ試聴を保存せずに長さと音量を測る"></a>
## Measure a Phrase audition without saving its WAV

The Phrase audition can now report duration and per-channel peak and RMS through the standalone Portable DSP inspector. Windows matched temporary PCM16 and PCM24 measurements to independently inspected saved WAVs and preserved the Score and saved audio.

<a id="フレーズ試聴のwav形式をレンダー前に確認する"></a>
## Check the WAV output before rendering a Phrase excerpt

The Phrase audition gained an output description that reads the MCP voice pool's advertised WAV format. On Windows, the reported PCM16 and PCM24 settings matched actual rendering while the query preserved both the Score and any existing WAV.

<a id="ノートから音を合成する前にwav出力形式を確認する"></a>
## Discover the output WAV format for synthesized notes

The three sine WAV tools expose the output encoding by requested bit depth and the classic PCM format tag. Windows CLI defaults and MCP requests for packed PCM24 matched the generated WAV headers.

<a id="c-abiを使う音声処理のwav形式を事前に確認する"></a>
## Discover WAV profiles for the C ABI file effects

The C ABI WAV file effects expose the accepted widths and output encoding through CLI and MCP. On Windows with Python 3.12, the MCP band-pass test processed all three extensible widths and matched the advertised output format to the written WAV headers.

<a id="wavを組み合わせる前に2つの入力の互換性を確認する"></a>
## Check WAV input compatibility before combining files

The standalone WAV tool reports the fields that must match for stereo join and concatenation. The Windows MCP check inspected both inputs and predicted that stereo join would reject different frame counts while concatenation would accept them.

<a id="portable-dspのwav処理を呼ぶ前に出力形式を確認する"></a>
## Check Portable DSP WAV output formats before invoking a tool

WAV-writing operations expose their format tag, channel counts and encoding map in the CLI, local JSON tool and MCP. Input with 24 valid bits in a 32-bit container yields classic packed PCM24. Windows CLI and MCP checks compared the advertised mapping with generated WAV headers.

<a id="portable-dspのwavツールで有効ビット数と格納幅を照会する"></a>
## Discover Portable DSP WAV valid bits by container width

The standalone WAV CLI and MCP expose the accepted valid-bit counts by container width for extensible integer PCM. The supported pairs are 16 in 16, 24 in 24 and 24 in 32. The metadata drove tests of mono and stereo inputs, which also confirmed that an input with 32 valid bits does not create an output file.

<a id="portable-dspのwavツールで入力のチャンネルマスクを照会する"></a>
## Discover the Portable DSP WAV input channel masks

The standalone WAV CLI and MCP now advertise accepted WAVE_FORMAT_EXTENSIBLE input masks. Mono reports 4 and stereo reports 3, and stereo-only tools and mono-input stereo join advertise the applicable layouts. Windows CLI and MCP checks confirmed an unsupported mask does not create an output file.

<a id="外部daw向けにmcp再オープンの検証手順を追加"></a>
## Add external DAW evidence for MCP reopening

An offline checker verifies external MCP replies and two OSTFP exports. It checks proposals that were valid before the gate, the reopened session identity, the saved state bindings for both devices and the exact winning OSTFP bytes. The Windows reference ran in both SQLite journal modes. Measured evidence from an independent DAW is still needed.

The external checker now also covers an MCP session that closed after failed native rollback. It verifies that the old connection cannot discover, read or edit and that a new connection retains the latest OSTFP. The Windows reference verified both reopening cases with SQLite rollback journal and WAL.

The checker also covers a closed MCP session whose attempted write never committed. It compares the OSTFP before the edit, after closure and after reopen and verifies that the reopened value matches the original. The Windows reference tested both SQLite rollback journal and WAL.

External host evidence can now verify a fresh Apply and its Undo after reopening. Receipts and catalogs show values and revisions. The verifier checks that only the target device's saved state changes and that Undo restores the exact reopened OSTFP. The Windows reference verified both SQLite journal modes.

The external checker also compares untouched OSTFP members, including the Score and recorded audio, byte for byte across Apply. Windows reference evidence rejected a valid OSTFP with a changed Score or WAV even after updating the digests.

The external MCP checker also compares unrelated settings within Manifest and Production Session. Changes are limited to the target state digest and byte length plus the resulting Production Session digest. Reformatting JSON passed, while changing an unrelated channel gain or the Manifest title was rejected.

<a id="応答前に別の保存が入っても二つの成功記録を保つ"></a>
## Keep both save receipts when a newer save precedes the reply

The test committed an Apply, committed another save through a separate connection, then lost the first response. The old MCP session required reopening when native rollback failed. The new session loaded the latest OSTFP and value. Storage retained both success receipts, and Undo of the earlier Apply could not overwrite the newer OSTFP. Windows VST3 and CLAP passed with both SQLite rollback journal and WAL.

The reference fix prevents an edit preview on another plug-in after successful native rollback still leaves the project needing reopen. All instances give the same reopen result for new previews and Apply, and the last published catalog remains readable. Windows VST3 and CLAP passed in both SQLite rollback journal and WAL.

<a id="mcpの再接続で失敗した編集の応答記録を照合する"></a>
## Check an interrupted edit receipt after MCP reconnect

After both the Apply save and native rollback failed, the MCP host process exited and a new host reopened the same OSTFP. The failed Apply had no success receipt, and proposals addressed to the old session were rejected. A fresh proposal could save, and Undo restored the previous OSTFP byte for byte. Windows VST3 and CLAP passed with both SQLite rollback journal and WAL.

When the Undo save and native rollback failed, reconnecting MCP retained the previously committed Apply and its OSTFP. Storage held the successful Apply receipt and no successful Undo receipt. A new MCP connection inherited neither the earlier session’s replies nor its Undo history. Both SQLite rollback journal and WAL passed.

<a id="適用undoの保存に失敗し復元できないセッションを閉じる"></a>
## Close the session if a failed Apply or Undo cannot roll back

When a saved Apply or Undo failed and its native plug-in could not roll back, the reference host raised an exception and kept catalog and Project Sync access open. It now returns a reopen-required status and closes existing clients and subscriptions. Eight native Windows VST3 and CLAP Apply and Undo cases passed, with values recovered from the last committed OSTFP.

Eight Windows VST3 and CLAP Apply and Undo cases verified the same reopen response and session closure if the rollback fails after write access is revoked between native staging and saving. The existing MCP tests for successful rollback passed with both SQLite rollback journal and WAL.

<a id="閉じたセッションから外部クライアントが編集できないことを確認"></a>
## Verify that an external client cannot edit a closed session

A previously connected JSON-pipe client checked six replies. After shutdown it received an empty instance list and a null catalog, and preview, Apply, receipt lookup and Undo were denied. The four native Windows VST3 and CLAP cases also matched the published JSON Schema.

<a id="プラグイン状態を復元できないときはセッションを閉じる"></a>
## Close a session when plug-in state rollback fails

The test injected an adapter failure after a native Boolean or choice restore, followed by a rollback failure. The reference host closed catalog, edit, and existing Project Sync access. A fresh session reopened the saved OSTFP and restored both instances’ values and audio. Four Windows native VST3 and CLAP cases passed.

<a id="再同期中に新しい保存があれば最新のostfpを開き直す"></a>
## Reopen the newest OSTFP after a save overtakes reload

A second host saved a newer revision while a live plug-in was loading Boolean or choice state. The host restored its previous native state and audio without publishing the overtaken revision. A fresh session reopened the OSTFP and matched both instances’ typed values and audio to the latest save. Four Windows VST3 and CLAP cases passed.

<a id="プラグイン状態の取り込みに失敗しても再試行できる"></a>
## Retry a failed plug-in state reload

The test simulated an adapter reporting failure after loading native state. The host recovered the prior state and audio. It preserved the saved OSTFP and Project Sync revision and published a new revision only when retry succeeded. Four native Windows VST3 and CLAP Boolean and choice cases passed.

<a id="保存直前に競合したプラグイン編集を取り消す"></a>
## Roll back a plug-in edit that loses at save time

A second host saved an Undo after the first host wrote a Boolean or choice to its plug-in. The first edit was rejected, native state and audio were restored, and the saved OSTFP was preserved. The rejected edit left no Apply receipt or active Undo. Reconciliation loaded the second host’s Undo. Four native Windows VST3 and CLAP cases passed. The earlier confirmation-stage conflict passed both native AUv3 cases in macOS CI.

<a id="保存の競合後に型付きのプロジェクト状態を再同期"></a>
## Resynchronize typed project state after a competing save

The other host’s earlier save was preserved. The proposal awaiting confirmation was refused without a native write, save or receipt. Project Sync and audio after reconciliation were checked in four native VST3 and CLAP cases and simulated AUv3.

<a id="真偽値選択肢の編集をostfpに保存して照合"></a>
## Save and verify Boolean and choice edits in OSTFP

Four native VST3 and CLAP tests on Windows verified reopening the edited OSTFP, preserving types in Project Sync, keeping the peer device state and audio, and restoring the exact original ZIP on Undo. Both native AUv3 cases passed the same save, reopen and Undo checks in macOS CI.

<a id="auv3の真偽値選択肢の参照試験を追加"></a>
## Add AUv3 Boolean and choice reference replays

The adapter maps existing gain values to Boolean and choice values. The replay checks common-host edit and Undo, fresh-instance restore and unchanged peer PCM. The simulated AUv3 sequence and all four native VST3 and CLAP tests passed on Windows. Both live AUv3 cases passed on macOS CI.

<a id="配布ciで検出したapi例の行リンクを再生成"></a>
## Regenerate API example line links flagged by distribution CI

The external pipe check moved the Python API reference example lines. The links were regenerated with Python 3.13.9, the CI version, and applied to the four reading editions.

<a id="共通ホストで真偽値と選択肢の編集undoを検証"></a>
## Verify Boolean and choice edits and Undo in the shared host

Connected Boolean and choice edits for VST3 and CLAP to the shared JSON pipe host. Four native tests confirmed value and audio restoration, no duplicate applies on retry, and state restore on a fresh instance.

<a id="編集の前にプラグイン一覧とカタログの一致を確認"></a>
## Check plug-in discovery against the catalog before editing

Reference clients match the instance ID, format and product ID, and compare the project revision across both devices. Five mismatches were rejected before editing. The Windows VST3 and CLAP pipe and MCP tests verified edit and Undo.

<a id="プラグイン一覧の応答スキーマを共通化"></a>
## Share the reply schema for the plug-in instance list

Published the instance-list reply shape over the JSON pipe and MCP. The JavaScript reference pipe test and the Windows native VST3 and CLAP MCP replay passed.

<a id="ostf-toolsのプラグイン形式の対象を更新"></a>
## Update the OSTF Tools plug-in format scope

The development scope is VST3, CLAP and AU. AAX was removed from the proposal and roadmap.

<a id="直接組み立てたostf-tools提案の改訂を検証"></a>
## Validate the revision of a directly constructed OSTF Tools proposal

Fixed Python accepting a boolean revision. TypeScript and Python agreed on seven revision cases for directly constructed proposals and on the existing proposal decisions.

<a id="overviewに音楽生成とプラグイン設定の図を追加"></a>
## Illustrate music generation and plug-in settings in the Overview

The four reading editions show how Music Generation creates and adopts candidates, and how a host loads VST3, CLAP or AUv3 and lets clients query, apply, save and undo parameter changes.

<a id="sdk-0120の正式公開"></a>
## OSTF SDK 0.12.0 published

Distribution tests passed on Windows, Ubuntu and macOS. All five GitHub Releases assets were downloaded and matched the byte counts and SHA-256 digests verified before publication. [SDK 0.12.0 publication record](../../../releases/receipts/SDK-0.12.0.json)

<a id="sdk-0120の公開準備"></a>
## Preparing SDK 0.12.0 for release

Updated the four reading paths and the Overview and regenerated the API reference from the public declarations. The TypeScript build and type check, 145 JavaScript tests and 116 Python tests passed locally. Next, verify distribution from the release commit and the assets on GitHub.

<a id="同じチャンネルのvst3-2台を実際に保存して照合する"></a>
## Verify two VST3 instances saved on one channel

The Windows trial used two instances of one VST3 product and verified eight OSTFP exports with both devices on the same channel, during the run and offline. The checker detected a report with consistently swapped device IDs. The formal release remains on hold.

<a id="同一製品のauv3を2台挿した場合の保存状態を検査する"></a>
## Check saved state for two instances of the same AUv3 product

The macOS trial with two instances of one AUv3 product now requests eight OSTFP exports. A synthetic trial with both devices on the same channel detected state misrouting when their bindings were swapped. The formal release remains on hold.

<a id="auv3とclapの保存状態をmacosとubuntuで照合する"></a>
## Check saved AUv3 and CLAP state on macOS and Ubuntu

Configured the macOS AUv3 and CLAP reference trial to export eight OSTFPs, including intermediate saves, and Ubuntu to recheck state per device. The formal release remains on hold.

<a id="編集対象以外のプラグイン状態が変わらないことを照合する"></a>
## Verify that saved plug-in state changes only on the edited device

Windows VST3 and CLAP saved OSTFP exports before the first Apply and right after the second. The live and offline checks confirmed that each edit changes only the targeted device's native state, and regressions rejected unintended changes. The formal release remains on hold.

<a id="sqliteから書き出したostfpをオフラインで検証する"></a>
## Verify OSTFP exports from SQLite offline

The Windows VST3 and CLAP reference host exported six saved OSTFPs from SQLite. Device bindings were verified during the run and offline. The checker also rejected a missing export and an OSTFP from another stage. The formal release remains on hold.

<a id="直接保存したostfpからデバイスの紐付けを確認する"></a>
## Verify device bindings from directly saved OSTFP files

The checker compares the device IDs reported by the external host with Production in the directly saved OSTFP. The Windows VST3 and CLAP reference trial verified product identity and bound native state. The formal release remains on hold.

<a id="外部ホストのカタログ応答を操作前に検証する"></a>
## Validate external host catalog replies before further operations

The external host conformance checker applies the same validation to live catalog replies and recorded evidence. Duplicate JSON members, unsupported catalogs and replies for the wrong instance prevent the next request. The Windows VST3 and CLAP reference trial passed. The formal release remains on hold.

<a id="同じostfpを開き直す試験で再試行前にカタログを照合する"></a>
## Validate same-OSTFP reopen catalogs before retry

The same-OSTFP reopen trial now validates both device catalogs before previewing and retrying an old proposal across sessions. The Windows VST3 and CLAP reference hosts passed the live and offline replay. The formal release remains on hold.

<a id="ostf-toolsの再読込後にカタログを照合する"></a>
## Validate OSTF Tools catalogs immediately after reopening

When reopening the saved OSTFP and the checkpoint after Undo, the checker validates both catalogs before requesting a receipt or another edit. The Windows VST3 and CLAP reference hosts passed the replay. The formal release remains on hold.

<a id="portable-dspのclapサンプルとゲイン制御を4言語化"></a>
## Review the Portable DSP CLAP examples and gain control in four languages

Added four-language coverage of CLAP state, planar buffers and frame-level gain control. Eleven Windows host and independent validator tests passed on freshly built CLAP examples. The formal release remains on hold.

<a id="portable-dspのwav編集とチャンネル操作を4言語化"></a>
## Review Portable DSP WAV editing and channel operations in four languages

Added four-language coverage of fades, trimming, DC correction, channel operations, concatenation, reversal, silence padding and polarity inversion. Nineteen relevant PCM16 and PCM24 checks passed against the current Windows WAV CLI. The formal release remains on hold.

<a id="portable-dspの波形比較切り出し正規化を4言語化"></a>
## Review Portable DSP waveform comparison, extraction and normalization in four languages

Added four-language coverage of peak-based extraction, SVG waveforms, before-and-after comparisons, and PCM16 extraction and normalization. The formal release remains on hold.

<a id="portable-dspの区間別wav測定を4言語化"></a>
## Review Portable DSP windowed WAV measurements in four languages

Added four-language coverage for Mid/Side, stereo similarity, DC offset, RMS, PCM16 limits, peak positions and extraction. The formal release remains on hold.

<a id="インストール済みc-abiからwav処理と解析を照合する"></a>
## Verify WAV processing and analysis with the installed C ABI

Added four-language entries for Python fixed gain and delay and analysis of the output through MCP. Tests against the current Windows DLL compared PCM24 filtering and WAV analysis in a separate process. The formal release remains on hold.

<a id="portable-dspのc-abiとフィルターの対応範囲を4言語化"></a>
## Review Portable DSP C ABI and filter coverage in four languages

Added four-language catalog entries for fixed gain and delay, one-pole low-pass, biquad and FIR, and support through C, Python and MCP. The formal release remains on hold.

<a id="portable-dspのwav入出力と外部接続を4言語化"></a>
## Review Portable DSP WAV and external client documentation in four languages

Added four-language catalog entries for standalone WAV gain, CLI capability discovery, Python, local JSON and MCP clients, and WAV analysis. The formal release remains on hold.

<a id="トラックフリーズの保存と解除の検証記録を4言語化"></a>
## Review Track Freeze save and unfreeze evidence in four languages

Added four-language catalog entries for Track Freeze rerender, replacement and all-track unfreeze. The Node.js and Python references agreed across 16 saved stages and three competing saves. The formal release remains on hold.

<a id="sdk対応範囲計画の同時保存とトラックフリーズを4言語化"></a>
## Review concurrent saves and Track Freeze in four languages

Added offline Project Sync evidence, concurrent operation-ID conflicts, Editing Profile, and Track Freeze verification to the four-language catalog. Formal release remains on hold.

<a id="編集送信前に2台の開始時カタログを照合する"></a>
## Verify both opening catalogs before sending an edit

The OSTF Tools checkpoint checker verifies that both devices in a new host process refer to the same project and report the expected opening revision and gains before the first edit. Windows VST3 and CLAP references passed save, reopen, Undo and evidence replay. The formal release remains on hold.

<a id="sdk対応範囲計画の音高専用購読とwal保存競合を4言語化"></a>
## Review pitch-only subscriptions and WAL save conflicts in four languages

Added pitch-only subscription replacement, title and velocity saves, WAL conflict and retry, and reopened-session authorization coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のローカル通信とwalのundoredoを4言語化"></a>
## Review local transport and WAL Undo and Redo in four languages

Added local pipe and MCP editing, AU opening-value restoration, and WAL save, Undo, Redo, and notice scope evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の保存引き継ぎとsqlite分離を4言語化"></a>
## Review cross-process saves and SQLite isolation in four languages

Added evidence for cross-language handoffs of saved edits, receipt recovery, SQLite reader isolation and WAL rollback to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の遅延通知とビュー生成の復旧を4言語化"></a>
## Review delayed notices and view recovery in four languages

Added evidence for delayed Project Sync notices, stale reply rejection, retries after view projection failures, and saved state during Undo and Redo to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のproject-sync再接続と競合を4言語化"></a>
## Review Project Sync reconnection and conflicts in four languages

Added reload and subscription replacement, delayed notices and replies, proposals after reconnect, and save-conflict-after-Redo evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の共有セッションとproject-syncを4言語化"></a>
## Review shared sessions and Project Sync in four languages

Added audio-bearing OSTFP retry and recovery, subscription grant replacement, Project Sync snapshot refresh and storage revision carry-forward coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のclap音源とdaw拡張接続を4言語化"></a>
## Review CLAP instruments and DAW extension connections in four languages

Added CLAP host tests, AI connection and cancellation recovery, and DAW extension shared-session and SQLite save evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の独立音源とボイスプールを4言語化"></a>
## Review standalone instruments and voice pools in four languages

Added standalone sine instruments, voice pools, delay routing and C ABI, Python, and MCP evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のコンプレッサーと先読みリミッターを4言語化"></a>
## Review compression and lookahead limiting in four languages

Added standalone compression, Source Tick frame mapping, clipping, and WAV, MCP, and CLAP lookahead and latency evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のフレーズ試聴とostfp保存を4言語化"></a>
## Review phrase audition and OSTFP saves in four languages

Added multi-bar generation, audition range, part and velocity selection, PCM24 and OSTFP audition, and saves that preserve production settings to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のオフライン生成とprovider連携を4言語化"></a>
## Review offline generation and Provider integration in four languages

Added minor harmony, meter-specific melody, bass, rhythm and phrases, local Provider exchange, and generated harmony audition coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のwavフィルターとオフライン生成を4言語化"></a>
## Review WAV filters and offline generation in four languages

Added WAV filter formats and measurements, the bell EQ OSTFP comparison, and offline harmony and rhythm meter, ending and seed coverage to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のfirと単体フィルター処理を4言語化"></a>
## Review FIR and standalone filters in four languages

Added FIR resources and WAV coverage, 5.4 projection comparisons, limiting and compression, and standalone filter evidence to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の保存点同期と演奏順の対応を4言語化"></a>
## Review saved-point synchronization and playback scope in four languages

Added four-language records for saved-point refresh and conflicts, playback and note queries by SDK version, C++ and Rust resource identification, and Portable DSP coverage. Formal release remains on hold.

<a id="sdk対応範囲計画のオートメーションと保存レーンを4言語化"></a>
## Review automation and saved lanes in four languages

Added evidence for step proposals, saved point insertion and removal, synchronization during conflicts, and native tempo and seek tests to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の初回保存復旧と型付き編集を4言語化"></a>
## Review first-save recovery and typed edits in four languages

Added evidence for interrupted first-save recovery, synchronization after conflicts, replay of saved edits and Undo, and CLAP and VST3 Boolean and choice cases to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のmcp保存undoと中断復旧を4言語化"></a>
## Review MCP checkpoint, Undo and interruption recovery in four languages

Added four-language evidence for save denial after grant revocation, Undo retries, direct OSTFP save and interruption recovery, and offline evidence verification. Formal release remains on hold.

<a id="sdk対応範囲計画の操作権限と混在形式の検証記録を4言語化"></a>
## Review permissions and mixed-format coverage in four languages

Added evidence for catalog refresh, proposal and Undo grants, request retries, and mixed VST3, CLAP, and AUv3 trials to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のportable-dspとカタログ更新を4言語化"></a>
## Review Portable DSP and catalog refresh coverage in four languages

Added evidence for the Portable DSP C ABI and MCP audition, VST3 and CLAP catalog refresh, and permission- and revision-scoped proposals and Undo to the four-language translation catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のmcpとオフライン音声処理を4言語化"></a>
## Review MCP and offline audio coverage in four languages

Added evidence for saved AUv3 edits over MCP, timed steps and ramps, chunked PCM retrieval, and standalone Portable DSP audition to the four-language translation catalog. Formal release remains on hold.

<a id="sdk対応範囲計画の状態復元とauv3の検証記録を4言語化"></a>
## Review state restoration and AUv3 coverage in four languages

Added reference results for plug-in state save and reload, typed parameters, AUv3 immediate edits and SQLite Undo to the four-language catalog. Formal release remains on hold.

<a id="sdk対応範囲計画のプラグイン編集と保存の検証記録を4言語化"></a>
## Review plug-in edit and save evidence in four languages

Added reference results for single- and multi-plug-in edits, Project Sync subscriptions, OSTFP save and reload, and rollback on conflicts to the four-language translation catalog. Formal release remains on hold.

<a id="独立dawでostf-toolsの保存とundoを照合する手順を追加"></a>
## Document how to verify Tools save and Undo in an independent DAW

The four reader guides now describe the reference input and the independent DAW adapter duties. The revision 6 Windows and macOS mixed-host checks passed save, restart and Undo in CI. Independent DAW execution remains unverified. Formal release remains on hold.

<a id="ostf-toolsの初回適用前に保存先のデバイスを照合"></a>
## Verify saved device bindings before the first Tools Apply

The first Apply and save-failure trials now check the instance listing and saved device IDs before sending proposals. Windows VST3 and CLAP passed revision 6 save and evidence replay, which rejected traces with the two saved bindings swapped. Revision 5 evidence also verified. Formal release remains on hold.

<a id="ostf-toolsの再起動試験で提案前の公開範囲を照合"></a>
## Check instance visibility before proposals after a Tools restart

Both sessions in the same-checkpoint reopen trial now check the instance listing before sending proposals. Windows VST3 and CLAP passed revision 5 save and evidence replay. Both sessions rejected an extra instance. Revision 4 request order also verified. Formal release remains on hold.

<a id="ostf-toolsのauv3clap混在試験で公開範囲を検査"></a>
## Check instance visibility in the mixed AUv3 and CLAP Tools test

The prior Windows CI passed the VST3 and CLAP save and evidence checks. The mixed AUv3 and CLAP test now checks instance visibility, and Linux rechecks the evidence produced on macOS. CI results for this change are pending. Formal release remains on hold.

<a id="ostf-toolsの保存試験で公開インスタンスを照合"></a>
## Verify visible instances in the OSTF Tools save test

The shared checker adds an option to require exactly two visible instances. JavaScript reference and evidence verification detected extra instances at initial discovery and on restart after Undo. Independent DAW verification is pending. Formal release remains on hold.

<a id="sdk対応範囲計画のpcm24処理とclapノート音量を4言語化"></a>
## Review PCM24 processing and CLAP note volume in the coverage plan

Added standalone WAV polarity inversion, DC correction, PCM24 container compatibility, extraction, joining, crest factor and CLAP note volume to the four-language translation catalog. Formal release remained on hold.

<a id="sdk対応範囲計画の冒頭の検証記録を4言語化"></a>
## Review opening SDK coverage evidence in four languages

Added the opening SDK coverage evidence on standalone WAV processing, OSTF Tools reply validation and Distributed Session receipt lookup to the four-language translation catalog. Formal release remained on hold.

<a id="ライセンス方針とサンプル一覧の翻訳を補完"></a>
## Complete license policy and example index translations

Four reader editions now include the Portable DSP and CLAP example license notices and links to the external OSTF session examples. Formal release remained on hold.

<a id="ostf-toolsの応答検証と複数形式の試験手順を4言語化"></a>
## Review OSTF Tools reply validation and mixed-format tests in four languages

Regenerated the Parameter Catalog reply schemas and the mixed VST3, CLAP and AUv3 reference procedures in four languages. Formal release remained on hold.

<a id="進捗アーカイブ021の全100件を4言語の索引に掲載"></a>
## List all 100 archive 021 entries in the four language indexes

Records 2093–2100 on distributed SDK revalidation, Portable DSP WAV input checks and four-bar generation after an intro were translated. All 100 archive 021 entries were added to the four indexes. Formal release remained on hold.

<a id="進捗アーカイブ021の配布sdk54互換出力即時編集を4言語化"></a>
## Review archive 021 distribution, 5.4 export and immediate edit

Records 2083–2092 on distribution CI evidence and offline revalidation, 5.4-compatible FIR playback, external host operation discovery and immediate-edit profile entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のマルチフォーマット設計とportable-dsp配布を4言語化"></a>
## Review archive 021 multiformat design and Portable DSP distribution

Records 2073–2082 on OSTF Tools multiformat design, standalone Portable DSP distribution and CLAP and VST3 save, restart and Undo verification entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のtrack-freeze音楽生成musicxmlを4言語化"></a>
## Review archive 021 Track Freeze, music generation and MusicXML

Records 2063–2072 on Track Freeze, the music generation API and checking MusicXML tempo and recording timings entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のwalとproject-sync証跡を4言語化"></a>
## Review archive 021 WAL and Project Sync evidence

Records 2053–2062 on WAL saves and sync, native VST3 Project Sync evidence, separate-process reload and Linux revalidation entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021の直接保存と中断復旧を4言語化"></a>
## Review archive 021 direct save and interruption recovery

Records 2043–2052 on direct OSTFP save, initial-save and Undo interruption recovery, Project Sync retries and receipt verification entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021のparameter-catalogとproject-syncを4言語化"></a>
## Review archive 021 Parameter Catalog and Project Sync

Records 2033–2042 on persisted automation, the Parameter Catalog, Project Sync subscription and recovery and the shared multiformat contract entered the four-language translation catalog. Formal release remained on hold.

<a id="進捗アーカイブ021の承認中の競合と再起動検証を4言語化"></a>
## Review archive 021 approval conflicts and restart checks

Records 2025–2032 on rejecting stale proposals, edit conflicts during approval, reopening the same saved version and timed rendering entered the four-language translation catalog. Formal release remained on hold.
