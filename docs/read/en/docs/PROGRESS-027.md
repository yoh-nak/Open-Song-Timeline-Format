<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-027.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-027.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-027.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-027.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 2601–2700

<a id="coreとtool参照をホスト内で同じ改訂として保存"></a>
## Save Core and its Tool reference in the same host revision

The prototype stores Core bytes and their companion JSON together in the existing SQLite checkpoint. The test covers competing saves, Undo from an outdated revision, retrying the same request and reopening both members of the saved pair.

<a id="coreとtool参照の保存が途中で止まった場合を検証"></a>
## Compare the current files with the previous and intended pairs. If only one file was changed and the other still matches the previous pair, report the pending replacement. Bytes outside both versions produce a conflict. This check classifies the candidates and preserves the input files.

Check an interrupted save of Core and its Tool reference

<a id="隣接するtool参照と単体coreの結び付けを検証"></a>
## The experimental companion records the SHA-256 of the standalone Core bytes. Moving or renaming the pair preserves the match. Replacing the Core under the same name reports a mismatch before any reference is used. The official OSTFP companion role and save update contract remain draft decisions.

Test the link between an adjacent Tool reference and standalone Core

<a id="toolが未導入の状態で別の編集を保存"></a>
## Save a separate project edit while the Tool is unavailable

Both SDKs edited the title in standalone Core and OSTFP, reopened the result in another directory and verified that the adjacent test JSON retained the Tool reference and settings byte for byte. When the test placed the reference inside an OSTFP, both SDKs could read it, but their existing write paths refused the save and preserved the original.

<a id="同じtoolの標準入出力を2つの参考ホストで照合"></a>
## Compare a Tool over standard input and output in two reference hosts

The Python and JavaScript reference hosts each connect to the Tool installed in the same temporary package. For standalone Core and OSTFP the tests compare request and proposal contents, preview, save and Undo, refusal and response ID mismatch.

<a id="標準入出力で編集案を受け取りプレビューとundoを確認"></a>
## Receive an edit proposal over stdio and verify preview and Undo

The host receives a velocity proposal over the initialized connection and applies it through the existing Editing Profile reference host. Standalone Core and OSTFP tests cover preview cancellation, Apply, reopen, Undo, a declined proposal and an unmatched response ID.

<a id="独立したtoolと標準入出力で初期化"></a>
## Initialize an independent Tool over standard input and output

The reference host checks the chosen descriptor against the Tool ID, package version, runtime capabilities and settings schemas in its reply. The tests covered a split response, mismatches, invalid frames and an initialization timeout.

<a id="保存済みtool参照から互換候補を選ぶ"></a>
## Select a compatible package from a saved Tool reference

The prototype filters inventory candidates by Tool ID, version, settings schema and required edit operations. It selects a version from the highest-priority root with an eligible package and reports a conflict if the identity of equal-precedence packages is unverified.

<a id="記述子から環境に合う起動候補を確認"></a>
## Find the entry point for a target environment in the descriptor

The discovery prototype uses the existing SDK to read Editing Profile capabilities and filters entry points by OS, CPU and transport. It verifies that the entry names a regular file inside the package.

<a id="一時フォルダからostf-toolsの記述子を探索"></a>
## Discover OSTF Tools descriptors in temporary folders

The example scans the specified roots in priority order and checks the descriptor at the expected depth and the ID and version against its placement. It reports bad descriptors individually and continues to the other candidates. Executables are left unopened.

<a id="ostf-toolsの検索先案を3つのosの入力で確認"></a>
## Check proposed OSTF Tools search roots with inputs for three platforms

The discovery draft example builds its search order from the user root, the registered additional roots and the system roots. The test uses synthetic Windows known folders, macOS Application Support and Linux XDG inputs.

<a id="起動後に変わった能力で編集を要求しない場合を検証"></a>
## Verify when a change to live capabilities prevents an edit request

Hosts reject a Tool that drops an advertised host requirement or adds an unadvertised revision. A Tool may add a requirement, but the host withholds the edit when that requirement is unavailable. The test preserves both capability descriptions and checks the project and Undo history.

<a id="選択した編集に対応するtoolだけを起動"></a>
## Launch only a Tool that supports the selected edit

The reference hosts check the shared revision, operation, target and required host features before launch. They use the same conditions to check live capabilities before requesting an edit.

<a id="不正な事前の能力宣言をtool起動前に拒否"></a>
## Reject invalid capability declarations before starting the Tool

Both reference hosts reject offers with missing fields, declarations larger than 64 KiB and duplicate operation-target pairs before starting the Tool. Both standalone Core and OSTFP retain the project and Undo history.

<a id="apiリファレンスの生成差分を一度に報告"></a>
## Report generated API reference differences together

One check reports changed, missing and obsolete generated API reference files. It displays the affected filenames and the regeneration command.

<a id="sdk配布検証の実例リンクとwav引数試験を修正"></a>
## Fix example links and the WAV argument check in SDK distribution verification

Regenerated API reference links point to the same reference-host calls in all four reading editions. The Portable DSP WAV audition test checks that the CLI rejects a zero-frame measurement window during argument validation.

<a id="未宣言の実行時操作が加わった場合は提案を要求しない"></a>
## Stop before requesting an edit when runtime adds an unadvertised operation

The reference hosts compare the prelaunch and live capability descriptions. A Tool adding an operation cannot receive an edit request. A control verifies that a narrower offer can still apply an edit and undo it.

<a id="事前の能力宣言を実行時に広げていないか照合する"></a>
## Check that runtime capabilities stay within the prelaunch offer

The Editing Profile preflight example can now check whether the runtime description only narrows the prelaunch offer. It reports added revisions, new operation-target pairs and relaxed host requirements.

<a id="事前に対応していた操作を実行時に拒否するケースを検証する"></a>
## Verify when the live Tool withdraws a prelaunch offer

The test starts with an eligible prelaunch capability declaration and a live Tool without a common revision. It retains both descriptions and checks that the host sends no edit request and preserves the project.

<a id="toolを起動する前に既存のediting-profile能力を照合する"></a>
## Check existing Editing Profile capabilities before launching a Tool

An offline example reads host and Tool capability JSON and reports whether the selected operation and target agree at revision 1. A saved describe reply can be compared with the prelaunch result.

<a id="toolが実際に返した能力記述子を保存する"></a>
## Retain the capability descriptors actually returned by Tools

The standard-I/O check can retain the descriptor bytes both reference hosts received. Offline replay checks editing eligibility from the revision, operation, target and host features.

<a id="不正なtool記述子は編集を始める前に拒否する"></a>
## Reject an invalid Tool descriptor before editing

The JavaScript and Python reference hosts now exercise rejection of a Tool descriptor with an invalid revisions field. They return a diagnostic without sending a proposal request or changing storage or Undo.

<a id="異なるtoolの編集結果を保存済み記録で比較する"></a>
## Compare retained editing results from different Tools

The comparison validates two standard-I/O captures before comparing editing requests, proposals, preview, saving, reopening and Undo outcomes.

<a id="外部toolを同じediting-profileの試験に接続する"></a>
## Connect an external Tool to the same Editing Profile test

The standard-I/O checker now accepts a caller-provided Tool interpreter and script. It records both hashes and supports offline verification of the same editing contract.

<a id="python製の参照toolを2つのホストで動かす"></a>
## Run the Python Tool against both reference hosts

A Python reference Tool now runs over standard I/O. JavaScript and Python hosts use the same editing contract for note velocity, note splits and scale additions.

<a id="接続先の対応リビジョンや対象が合わないときに編集を止める"></a>
## Refuse a Tool without a shared revision or matching target

Standard-I/O Editing Profile verification now includes Tools with no shared revision or no matching operation target. Both hosts must withhold the edit request and preserve the project and Undo state.

<a id="標準入出力の証跡にホストの起動スクリプトを結び付ける"></a>
## Bind standard-I/O evidence to the host entry script

The checker can record the SHA-256 of the entry script passed to the external host executable. Offline verification can check the supplied script against that record.

<a id="windowsをediting-profileの標準入出力検証に加える"></a>
## Add Windows to standard-I/O Editing Profile checks

Distribution checks for preview, Apply, Undo and SQLite persistence now include Windows. Evidence verification can also check the Git commit and the checker and Tool digests.

<a id="試聴wavを書き出さずにエフェクトの測定値を取得する"></a>
## Measure audition effects without saving a WAV

The audition client now has a measurement-only mode. Gain and low-pass plans return peak and RMS over the same MCP path, with optional frame windows.

<a id="保存済みゲインレーンの試聴でも入力を照合する"></a>
## Check the preview inputs for saved gain-lane auditions

The saved gain-lane audition measures peak and RMS over local MCP, then checks the same WAV, gain plan and frame range at export. The measurements are included in the audition report.

<a id="生成フレーズのローパス書き出しに測定結果を引き継ぐ"></a>
## Bind a generated Phrase audition export to its low-pass preview

The audition client previews the low-pass effect over local MCP and checks the WAV, cutoff plan and frame range when exporting. The audition report adds peak and RMS before and after filtering.

<a id="ローパスの測定を配布ジョブで保存再現する"></a>
## Capture and replay low-pass measurements in distribution jobs

Distribution jobs save the cutoff plan, input WAV and comparison report on three platforms, then verify them with an independent Linux build. Windows replay with a separate build matched four measurement windows and both render hashes and rejected a modified RMS value.

<a id="ローパス区間と全体レンダーを独立して照合する"></a>
## Verify a low-pass excerpt against a separate full render

A new example renders a low-pass excerpt and compares it with the same PCM from a separate full render. It recomputes the preview peak and RMS from WAV samples and returns measurements and hashes as JSON. Windows tests detected altered PCM and an altered window RMS.

<a id="24ビットwavのローパス測定と書き出しを照合する"></a>
## Compare low-pass measurements and exports for two 24-bit WAV encodings

The same cutoff plan processed both packed PCM24 and 24 valid bits in a 32-bit WAV container. Windows measured matching peak and RMS and produced matching PCM. Invalid padding after the measured range was rejected. The preview identifies the 32-bit input container.

<a id="ローパスの書き出しをプレビューの入力に結び付ける"></a>
## Bind low-pass exports to the preview inputs

CLI and MCP can verify the WAV, cutoff plan and source-frame range against the preview. Windows confirmed identical exports and no output when the plan or selection changed, or when the WAV changed before publication.

<a id="書き出す前にローパスのピークとrmsを測る"></a>
## Measure low-pass peak and RMS before exporting

The CLI and MCP now offer a read-only cutoff plan preview. On Windows they returned the same results, and their peaks and RMS matched the source and rendered PCM16. A bad change after the selected frames was rejected.

<a id="カットオフ変更を保ってローパスの区間を書き出す"></a>
## Export a low-pass excerpt with its scheduled cutoff changes

A low-pass cutoff plan now accepts a source-frame range. Windows confirmed that the excerpt used the preceding audio and cutoff changes and matched the same PCM slice from the full render.

<a id="保存したゲイン抜粋を配布ジョブで再現検証する"></a>
## Verify the saved gain excerpts in the distribution workflow

A single command can check archive files, compare the excerpt PCM with the full render and recompute window peaks and RMS. Windows replay passed with an independent library. Altered WAV or RMS data were rejected even with updated hashes. The distribution workflow replays all three platforms' captures with an independent Linux build.

<a id="ostfpゲイン抜粋の再現用ファイルを配布試験に残す"></a>
## Retain the saved gain excerpt as distribution replay evidence

The distribution tests now retain the WAVs, plan, preview, render result and checked input identities from the external MCP gain excerpt. The archive records the SHA-256 of each file.

<a id="確認済みのゲインプレビューから書き出す"></a>
## Render from a checked gain preview

Gain preview can return SHA-256 for the WAV and plan together with the selected frame range. Rendering can require the same inputs. Windows rejected changed files, plans and ranges and discarded a staged output when the WAV changed just before publication.

<a id="保存したostfpのゲイン計画を外部ツールで区間再現する"></a>
## Replay an excerpt from saved OSTFP gain automation in an external tool

The OSTFP gain plan spanning a tempo change was exported and sent to a standalone MCP adapter alongside PCM24 audio. On Windows the 12-frame export and its three measurement windows matched the corresponding audio in the full render.

<a id="選択したゲインプレビュー区間をwavに書き出す"></a>
## Save a selected gain-preview range as a WAV

The CLI and MCP can render the same source-frame range selected in the gain preview. On Windows a PCM24 excerpt starting during a ramp matched a slice of the full render. An out-of-range excerpt and an input truncated after the selection both prevented publication.

<a id="ゲインプレビューでwavの任意区間を測る"></a>
## Measure a selected WAV range in gain preview

Gain preview can now measure a range defined by a starting input frame and frame count. It follows the original timeline, including ramps that started before the range. Windows verified a PCM24 preview starting inside a ramp against the rendered WAV and rejected a range extending beyond the input.

<a id="linuxmacoswindowsのサイドチェイン記録を再現する"></a>
## Replay retained sidechain captures from Linux, macOS and Windows

The GitHub Actions distribution tests that require curve checksums passed on Linux, macOS and Windows. All 87 renders were reproduced from the downloaded archives using an independent Windows build. The platform observations and audio identities matched the hosted cross-platform comparison. [GitHub Actions](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48075718493/job/147527494471)

<a id="ゲインレンダーでクリッピングを拒否する"></a>
## Reject clipping during gain-plan rendering

Gain-plan rendering can stop before publishing when a sample must be clamped to the PCM bounds. Windows PCM16 and PCM24 checks removed the staged file after late clipping and successfully saved full-scale samples already within range.

<a id="ゲインプレビューでクリップしたサンプルを数える"></a>
## Count clipped samples in the gain preview

Gain preview can return counts of out-of-range PCM samples per channel for the whole file and for each window. Windows PCM16 and PCM24 tests returned zero for samples already within the limits and counted the samples clamped after amplification.

<a id="ゲインプランの測定を時間区間ごとに表示する"></a>
## Report gain-plan measurements in time windows

Gain-plan preview now offers fixed source-frame windows alongside whole-file peak and RMS values. The Windows PCM16 and PCM24 tests also checked a shorter final window against measurements made independently from the rendered WAV. Each response allows up to 256 windows.

<a id="ゲインプランの適用結果を保存前に測る"></a>
## Measure gain-plan results before saving

The CLI and MCP can apply a gain plan and return per-channel before and after peak and RMS values without writing a WAV. On Windows both agreed, and the results matched the rendered PCM16 and PCM24 samples including rounding and clipping.

<a id="mcpでゲインプランを事前検査する"></a>
## Preflight WAV gain plans through MCP

The CLI and MCP gain-plan preflight read the source PCM and check the schedule. They return the stream dimensions and the end boundary of the final event. Windows verified matching summaries and rejection of a ramp past the end without creating an output.

<a id="フレーム単位のゲインプランをmcpからレンダーする"></a>
## Render frame-addressed gain plans through MCP

Portable DSP gain plans can now be supplied through MCP. On Windows, a two-frame ramp starting at frame 1 produced the same WAV in one-frame MCP blocks and three-frame CLI blocks. A mismatched file length, a ramp beyond the end and a fractional frame position were rejected without an output.

<a id="配布用の再現試験で曲線チェックサムを必須にする"></a>
## Require curve checksums in distribution replay tests

The sidechain comparison can now require SHA-256 in every automated report. The workflow enables it both on individual platforms and in the cross-platform comparison. The default comparison can still verify older captures.

<a id="保存した測定レポートで曲線も照合する"></a>
## Verify the curve in the saved measurement report

Automated sidechain reports now record the curve SHA-256. Changing the saved events alone is rejected before replay. All 58 retained Linux and Windows renders were reproduced from older reports that lack the curve checksum.

<a id="測定レポートの入力wavをレンダーにも引き継ぐ"></a>
## Pass measurement input WAV identities to the renderer

The sidechain measurement client now passes both the program and detector WAV checksums to the renderer. A Windows MCP test replaced the detector before rendering. Both fixed and curve measurements rejected the changed file without publishing a WAV.

<a id="固定サイドチェインの入力をレンダー前に検査する"></a>
## Check fixed sidechain inputs before rendering

The fixed sidechain CLI and MCP now offer a read-only preflight. It validates PCM and checks that the sample rate and frame count match, then returns both WAV checksums. On Windows the CLI and MCP agreed, a mismatched detector sample rate was rejected, and the returned identities were accepted by the renderer.

<a id="固定設定のサイドチェインでも入力wavを照合する"></a>
## Check input WAVs for fixed sidechain compression

Fixed sidechain compression now accepts checked WAV identities through CLI and MCP. On Windows the two outputs matched, and a request with a mismatched detector identity was rejected. Fixed and automated replay both preserved saved output and reproduced all 58 Linux and Windows captures.

<a id="保存済みの検出wavを再レンダー時にも照合する"></a>
## Recheck the saved detector WAV during replay

Sidechain curve replay now passes the saved input WAV checksums to the renderer. On Windows, replacing the detector WAV after verification prevented replay and preserved the retained output. The independent Windows library reproduced all 58 outputs from the retained Linux and Windows captures.

<a id="事前検査のチェックサムをレンダー時に照合する"></a>
## Verify preflight checksums at render time

CLI and MCP sidechain rendering can now accept the input identities returned by preflight. On Windows, checked inputs rendered successfully, and changing the PCM or curve was rejected without publishing an output. A test that modified the detector during rendering also left no published WAV.

<a id="事前検査で入力wavと曲線のsha-256を取得する"></a>
## Report input WAV and curve SHA-256 during preflight

CLI and MCP curve checks can return WAV names, byte counts and SHA-256 digests, plus a digest of the original events. On Windows the digests matched independent calculation in CLI and MCP. JSON formatting kept the digest unchanged and event or WAV changes affected the corresponding digest. Inspection rejects a WAV changed during the check.

<a id="レンダー前に統合後のサイドチェイン曲線を取得する"></a>
## Read the merged sidechain curve before rendering

The read-only sidechain checker now optionally returns the merged changes. It retains declared dB values and omitted controls and produces one entry per changed frame. On Windows, the CLI and MCP checks passed and the plan returned by MCP rendered a WAV identical to the source plan.

<a id="レンダー前にwavとサイドチェイン曲線を検査する"></a>
## Check the WAV inputs and sidechain curve before rendering

The CLI and MCP can validate PCM, matching sample rates and frame counts, and event bounds and conflicts without creating a WAV. The result contains both input event count and the merged change-frame count. On Windows two events at one frame counted as one change, and out-of-range events and mismatched sample rates were rejected.

<a id="同じフレームの分割イベントをそのまま配布試験に残す"></a>
## Retain same-frame input entries in distribution tests

The capture retains all five input events, including the separate entries that share a frame, alongside the measurement report and WAV. The output matched the combined curve on Windows and a separate build reproduced it at block lengths of one and five frames. The earlier Linux and Windows sparse-curve artifacts also matched in all 54 fresh renders.

<a id="同じフレームの異なるサイドチェイン変更をまとめて適用する"></a>
## Apply separate sidechain changes together at the same frame

Threshold, ratio and detector gain changes can be specified as separate events at the same frame when each changes a different control. On Windows, events from separate lanes produced the same WAV as a combined event. Duplicate changes to the same control in a frame were rejected. The measurement report retains the input event count.

<a id="省略形式と全項目を明示した曲線のwavを配布試験で照合する"></a>
## Compare sparse and explicit automation WAVs in distribution tests

The capture keeps the sparse curve and its measurement report alongside the explicit example. Both WAVs matched on Windows, and a separately built library reproduced the sparse form in blocks of one and five frames. The earlier Linux and Windows detector gain curve artifacts also matched in all 50 fresh renders.

<a id="サイドチェイン自動化で変更する項目だけを指定する"></a>
## Specify only the changed controls in sidechain automation

WAV sidechain automation can now specify just the changed threshold, ratio or detector gain. Omitted controls retain their previous values. On Windows, a five-frame sequence that changes the controls individually matched the explicit form at block lengths of one, two and five frames. CLI, MCP and saved-measurement replay also matched.

<a id="検出ゲイン曲線の5フレームを配布成果物に残す"></a>
## Retain the five-frame detector gain curve in distribution artifacts

The capture retains the five-frame WAV, curve and report for gain changes, hold and return to unity on a packed PCM24 stereo detector. A separate Windows library matched the output in blocks of one, two and five frames. The earlier fixed-gain Linux and Windows distribution artifacts also matched in all 44 fresh renders.

<a id="サイドチェインの検出ゲインをフレーム単位で切り替える"></a>
## Switch sidechain detector gain at an exact frame

Portable DSP WAV sidechain automation events can now set detector gain. The value changes before the specified frame is processed. Events that omit it hold the previous gain. Windows checks matched attenuation, hold, boost and return to unity with a packed stereo PCM24 detector in one-, two-, three- and five-frame blocks. CLI and MCP outputs matched.

<a id="検出ゲインの減衰と増幅を配布成果物に残す"></a>
## Retain detector attenuation and boost in distribution artifacts

The distribution test saves attenuated PCM16 detection with automation and boosted packed PCM24 detection with a full-scale right channel. On Windows, the same PCM16 program frame produced left samples of 3444 and 5793 respectively. A separately built library matched both WAVs at block lengths of one and three frames.

<a id="wavを保ったままサイドチェイン検出ゲインを指定する"></a>
## Set sidechain detector gain while preserving the WAVs

The standalone Portable DSP CLI and MCP now accept gain for the external detector. Halving the detector amplitude on Windows changed the selected fixed-setting output sample from 8192 to 11585, with matching CLI and MCP WAVs. Packed PCM24 detector boost did not clip, and replay matched a measurement that also used threshold and ratio automation. Both input WAVs were preserved.

<a id="保存済みサイドチェイン試験を全種類再レンダーする"></a>
## Re-render every retained sidechain case

A separately built Portable DSP library now re-renders the detector handoff, fixed and automated PCM16, and 8,201-frame PCM24. All 36 renders matched the saved Linux and Windows GitHub WAVs. Six renders also matched an earlier Linux capture. Changing only the report’s makeup gain while retaining the WAV was detected in both PCM16 and PCM24.

<a id="githubのlinuxとwindowsの成果物を別ライブラリで再レンダーする"></a>
## Re-render the Linux and Windows GitHub artifacts with a separate library

The Linux and Windows artifacts from GitHub Actions run 48052845790 were downloaded and checked against their ZIP SHA-256 digests and producing commit. Four outputs and five saved replay receipts were verified per OS. A separately built Windows library re-rendered 24 cases in total, matching the saved WAV bytes at block lengths of one, two and three frames. The macOS result and three-platform CI comparison are pending.

<a id="別にビルドしたライブラリで検出チャンネル切り替えを再レンダーする"></a>
## Re-render detector handoffs with a separately built library

All four saved detector cases can now be re-rendered with a Portable DSP library distinct from the producer. A separate Windows build matched all 12 saved-WAV comparisons using block lengths of one, two and three frames. Replay rejected a threshold change in the report even though the WAV was unchanged. The GitHub replay of artifacts from all three platforms is pending.

<a id="検出チャンネル切り替えのwavを成果物から照合する"></a>
## Verify the detector handoff WAVs from distribution artifacts

Distribution tests now retain stereo and mono detector WAVs, fixed and automated output and measurements, and library replay receipts. On Windows, the checker matched four saved outputs and five replay receipts and detected a change to the mono-detector output WAV. The existing handoff test also passed in Linux CI. The three-platform comparison of the new artifacts and formal release are pending.

<a id="検出チャンネルの切り替えと同じフレームで設定を変える"></a>
## Change compressor settings on the detector channel handoff frame

Added a WAV test that changes the threshold and ratio on the frame where the detector peak moves from right to left. On Windows, equivalent stereo and mono detectors produced identical output, and the left peak fell from 0.25 to 0.0625 at the event. Processing blocks of one, two and three frames matched. Formal release held.

<a id="linuxとwindowsの再レンダー記録6件を照合する"></a>
## Verify six Linux and Windows replay receipts

Downloaded Linux and Windows artifacts from GitHub Actions and checked each of their three replay receipts against the saved files. Both used the same Git commit and matched their own library identities. Fixed PCM16, automated PCM16 and automated PCM24 WAVs were byte-identical across the two platforms. macOS results are pending. Formal release held.

<a id="ステレオ検出信号の左右を切り替えて同じゲインを確認する"></a>
## Verify linked stereo detector peaks when pulses switch channels

Added a distribution test that moves a full-scale pulse from right to left in a packed PCM24 stereo detector. On Windows the complete output WAV matched a mono detector with the same peaks and replays at different block lengths. Formal release held.

<a id="ライブラリ照合を含む再レンダー結果をci成果物に残す"></a>
## Retain producer-matched replay results in CI artifacts

CI sidechain artifacts retain three replay results so the library identity, block lengths and output WAV can be checked later. Three actual Windows receipts passed verification, and altered or missing receipts were rejected. Formal release held.

<a id="再レンダーに使うライブラリを測定時の記録と照合する"></a>
## Check the replay library against its recorded fingerprint

Added an option to verify the library's byte length and SHA-256 before re-rendering a saved report. A renamed copy of the same DLL reproduced three Windows measurements. The verifier rejected an equal-size DLL with one changed byte before loading it. Formal release held.

<a id="サイドチェイン検証に使用したコミットとバイナリを記録する"></a>
## Record the Git commit and binaries used for sidechain verification

CI sidechain artifacts now record the Git commit, platform, CPU architecture and SHA-256 of both native binaries. The hashes matched the Windows files independently. Comparison rejected a different commit, duplicate platform and invalid identity. Formal release held.

<a id="長いpcm24サイドチェイン測定も環境間で照合する"></a>
## Compare long PCM24 sidechain measurements across platforms

CI now retains the input, detector and output WAVs for the 8,201-frame PCM24 measurement, the six-event curve and the replays with 257- and 4,096-frame blocks for platform comparison. Two independent Windows runs matched. Verification rejected a changed replay summary and a missing capture. Formal release held.

<a id="ブロック長を変えてサイドチェインの再レンダーを照合する"></a>
## Compare sidechain replays at different processing block lengths

Added an option to replay a saved report at different processing block lengths. On Windows, the 8,201-frame PCM24 run matched exactly at 257 and 4,096 frames per block with changes at both block boundaries and the final frame. Formal release held.

<a id="保存した設定からサイドチェインwavを再生成して照合する"></a>
## Recreate and verify sidechain WAVs from saved settings

Added an option to replay the saved settings and curve in a temporary directory and compare the audio byte for byte with the saved output. A Windows run recreated four outputs from Linux and Windows CI reports exactly, and rejected a report whose automation event moved by one frame. Formal release held.

<a id="検出用wavと書き出し情報もオフラインで照合する"></a>
## Verify the detector WAV and render metadata offline

Offline sidechain comparison now verifies the detector WAV's sample rate, frame count and PCM format and checks the render stream metadata. A Windows run verified a 24-in-32 PCM detector and rejected an incorrect rate, length or padding even when the detector hash matched the report. Formal release held.

<a id="2種類のpcm24で複数区間の測定を配布試験に加える"></a>
## Test multiple measurement windows in both PCM24 layouts

Added a distribution test that renders the same 8,201 frames from packed PCM24 and 24-in-32 PCM and rechecks two 4,100-frame windows and a final frame offline. On Windows both WAV outputs matched byte for byte, and the verifier rejected a modified RMS and a missing final frame. Formal release held.

<a id="保存済みレポートのピークとrmsをオフラインで照合する"></a>
## Verify peaks and RMS offline in a saved report

The sidechain verification example can now recompute each WAV window's peak, RMS and the before-and-after differences. A Windows native run verified PCM16, packed PCM24 and 24-in-32 PCM, and rejected a changed RMS delta in a report. Formal release held.

<a id="linuxとwindowsのサイドチェイン測定結果を照合する"></a>
## Compare the Linux and Windows sidechain measurements

Downloaded the Linux and Windows measurement files from GitHub Actions and recomputed the saved peak and RMS values from PCM16. Every sample and the complete output WAV bytes matched for fixed and automated processing. macOS results are pending. Formal release held.

<a id="環境別のサイドチェイン測定をpcmから再計算する"></a>
## Recompute sidechain measurements directly from PCM across platforms

Added a CI job that gathers saved reports and WAVs from Linux, Windows and macOS and recomputes each frame's peak and RMS from PCM16. Two independent Windows captures matched every sample. The check detected a modified RMS value and a one-sample difference in the output. Hosted three-platform results are pending. Formal release held.

<a id="サイドチェイン測定のレポートとwavをciに保存する"></a>
## Retain sidechain measurement reports and WAVs in CI

The SDK distribution workflow now retains fixed and automated measurement reports, two input WAVs, two output WAVs and the curve plan. A real run on Windows produced the seven files and reverified both reports from their retained location. Hosted GitHub Actions artifacts from this change are pending. Formal release held.

<a id="同じ3フレームでサイドチェイン測定を再現する"></a>
## Reproduce a sidechain measurement with the same three frames

Added an example that creates a three-frame stereo WAV, a mono detector WAV and a JSON plan that changes the settings at frame 1. On Windows, separate MCP connections measured the fixed and automated renders. Offline verification checked the three saved WAVs. Regenerated inputs and plan matched byte for byte. Formal release held.

<a id="windowsのファイル変更試験を再現可能にする"></a>
## Make the WAV mutation test repeatable on Windows

A rapid same-size overwrite kept the file timestamps on the GitHub Actions Windows runner, so the test expecting immediate detection failed. The render-stage case now changes the size. The measurement-stage cases still check detection of same-size edits by hash. All three cases passed ten repetitions on Windows. [Windows CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48035589095/job/147371405548)

<a id="サイドチェイン測定のwavを保存後に照合する"></a>
## Verify the WAVs from a saved sidechain measurement

Added a Python standard-library example that checks a saved measurement JSON against three WAVs. On Windows the check passed for files copied to another directory and rejected a same-size detector change, an invalid path, a mismatched output name and a duplicate JSON key. Next, check the SDK distribution CI for the same verification. Formal release held.

<a id="サイドチェイン測定で使ったwavを後から確認する"></a>
## Identify the WAV files used in a sidechain measurement

Record the SHA-256 and byte count of the program, detector and output WAVs. On Windows all three files matched an independent check. Three tests withheld the report when a file changed during measurement. The broader local run timed out. Next, check CI and add an offline example that verifies a saved report. Formal release held.

<a id="サイドチェイン処理の前後を別のmcp接続で測る"></a>
## Measure sidechain processing over a second MCP connection

Render with a detector WAV and curve plan, then compare the program's peak and RMS over matching frame windows.

<a id="ローカルmcpでwavのサイドチェインを使う"></a>
## Use WAV sidechain compression over local MCP

Expose fixed settings and automation with compatible libraries. Validate the program and detector WAV names and render the same audio as the CLI.

<a id="サイドチェインの設定変更をwavに適用する"></a>
## Apply a sidechain curve to a WAV file

The renderer applies changes at the specified input WAV frames and produces identical audio with different block sizes. It leaves the destination unpublished if an event lies outside the input.

<a id="pythonでサイドチェインの設定を変更する"></a>
## Change a sidechain curve from Python

Change the threshold and ratio using sample-aligned events. The example also covers sidechain processing without events on an older DLL.

<a id="c-apiからサイドチェインの設定を変更する"></a>
## Change a sidechain curve through the C API

Reserve event storage at creation and change the threshold and ratio at a specified sample. A processing error preserves the previous settings and output.

<a id="単体cでサイドチェインの設定を変更する"></a>
## Change a sidechain curve in standalone C++

The new example changes threshold and ratio at the second sample of the first block and shows that the next block keeps those values.

<a id="macosで他のosのサイドチェインを再生する"></a>
## Replay sidechain projects from other operating systems on macOS

Reopen the OSTFP files saved by Linux and Windows in the distribution check's macOS CLAP host. Verify both sample rates with each of the three operating systems as a playback destination.

One GitHub Actions run checked all six directions between the three operating systems at 44.1 and 48 kHz. All 12 replays matched the eight saved changes and stereo PCM. [Replay results on three operating systems](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/48022516862)

<a id="windowsで他のosのサイドチェインを再生する"></a>
## Replay sidechain projects from other operating systems on Windows

Reopen the OSTFP files saved by Linux and macOS in the distribution check’s Windows CLAP host. Retain the verification log for both sample rates.

<a id="サイドチェインの再生証跡で変更位置を厳密に確認する"></a>
## Validate event positions in sidechain replay evidence

Check the type, order and bounds of event frames and reject evidence that uses a Boolean in a numeric field.
