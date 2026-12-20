<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-032.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-032.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-032.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-032.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 3101–3200

<a id="wasapiのパケット時刻で欠落と波形差を区別"></a>
## Distinguish unavailable intervals from PCM differences with packet timestamps

In the divergent capture, the recurring marker stayed 48000 frames apart on the QPC clock. In concatenated PCM it appeared 1440 frames early in cycle three and 3840 in cycle four. The simultaneous master comparison over the first three cycles located 1440 unobserved frames and 64 received frames with differing samples. The remaining 142496 frames matched exactly. The continuous control matched all 144000 frames.

<a id="マスター挿入エフェクトの出力も同時に照合"></a>
## Compare the master insert output in the same run

A unity-gain CLAP effect on an independent DAW master provided a third observation alongside the instrument and WASAPI captures. All three waveforms matched exactly in four completed runs, and the earlier offsets did not recur. Controls changing the master and WASAPI waveforms separately were refused with the affected measurement point and first differing frame.

<a id="ループ波形のずれをインストラメントの後段まで絞り込み"></a>
## Localize loop timing differences downstream of the instrument

CLAP callback output and WASAPI process audio were captured simultaneously. In all three completed runs, callback PCM matched the reference waveform. Two of those runs diverged in the process capture in cycle two. The verifier reports the layer where the waveform differs and rejects truncated PCM sidecars. Host mixing and capture remain possible sources of the offset.

<a id="発音が残る区間を実際のdawでループ"></a>
## Measure a native DAW loop that crosses sounding notes

An independent DAW ran three measured cycles at 48 kHz over frames 12001 through 60000. Every C5 began at frame 48000 and received Note Off with the same ID at the return to frame 12001. After its short release, the A4 was not reconstructed and the output was silent until the next C5. Cycles two and three matched exactly in stereo PCM. The checker refused a Note Off addressed to a different cycle and an altered waveform.

The corresponding cycle PCM agreed exactly in two of the three runs. The remaining run recorded the same event timing but produced audio in the expected silent interval at song frame 47041 of the second cycle. The verifier reports the first difference in both song and capture coordinates.

<a id="再生中に発音中のインストラメントを切り替え"></a>
## Switch sounding instrument instances during playback

An independent DAW ran two instances and switched their CLAP gates together at frame 42026 at 48 kHz. Each 126025-frame stereo waveform matched the expected splice exactly in live playback, offline export and export after reopening. The outgoing Note Off at 45000 did not affect the incoming voice using the same local ID. Sending Note Off to the incoming voice at that time failed both event and waveform checks.

<a id="無音の事前処理を任意のサンプル位置で開く"></a>
## Open muted preparation at an exact sample

An independent DAW processed the instrument from the beginning with a CLAP signal switch after it. At 48 kHz, the live, offline and reopened waveforms matched the continuous reference exactly from frames 12001 and 12003. A new process reproduced the saved frame-12001 render. Mixer mute at the same target opened 479 frames late in live playback and 287 frames late offline, and strict verification refused it.

<a id="発音中のシークでノートを復元しない経路を実測"></a>
## Measure a seek path that does not reconstruct a sounding note

An independent DAW jumped backward during playback to song frame 12000 at 48 kHz. The CLAP trace recorded Note Off for the sounding A4 and no restart of that note. The WASAPI process output went silent after a 480-frame release. The samples after the release matched a separate cold-start bounce from the seek position exactly. The following C5 sounded at song frame 48000. The verifier rejected an altered note ID and an altered sample in the silent interval.

<a id="dawprojectの受け取り前に代替wavの欠落を検出"></a>
## Detect a missing fallback WAV before receiving a DAWproject

The receiving example returns separate findings for a stale DAWproject identity and a missing embedded fallback WAV. Both refusals preserved every byte of the input and the prepared files. An independent DAW importing the incomplete project directly reported the omitted audio and created no audio clip.

<a id="ostfpの内蔵素材が欠落したときに宣言位置を特定"></a>
## Locate declarations for missing embedded OSTFP assets

Python and TypeScript preflight distinguishes absent ZIP members from duplicate path declarations. Findings include the Manifest path field and the relevant asset or companion document ID. The existing error code still applies. DAWproject export refused inputs missing the source WAV, fallback WAV or native state and preserved the original OSTFP and previously exported project byte for byte.

<a id="必須プリセットの照合に失敗しても既存のwavを保持"></a>
## Preserve the existing WAV when required preset verification fails

The installed Python and JavaScript SDKs rechecked OSTFP handoff. New controls confirm that a missing required preset or a hash mismatch returns the same diagnostic when a WAV is already present, while preserving every byte of both the original OSTFP and the existing WAV.

<a id="2つの独立dawで同じtool提案を照合"></a>
## Verify the same Tool proposal in two independent DAWs

On Windows x64, two independent DAWs used the same Tool descriptor, request, proposal and Core candidate through companion scripts. Native save, reopen in a new process and Undo were checked in both. The selected note changed from 100 to 90 and the other stayed at 96. A competing edit to 101 caused the stale proposal to be refused. A single native Undo in the second host reversed the competing edit. Next, verify missing-data diagnostics and original preservation in OSTFP handoff with assets, presets and fallback renders.

<a id="独立dawでtoolのベロシティ提案を保存再読込"></a>
## Save and reopen a Tool velocity proposal in an independent DAW

The bridge staged a negotiated velocity proposal in Core and applied it to the corresponding MIDI take using an independent DAW's editing API. Save and reopen retained the selected note's change from 100 to 90 and the other note at 96. Undo returned the first note to 100. A competing edit to 101 led to rejection of the stale proposal. The verifier checks the Tool proposal, staged candidate, DAW observations and saved project identities.

<a id="原本と同じバイトに戻った後も古いプレビューを拒否"></a>
## Reject stale previews after restoring the original bytes

The SQLite reference host saved a competing edit after preview and then restored the original bytes. It rejected the revision-1 proposal at revision 3 without adding Undo. After reopening the store, a fresh preview could apply the same proposal. Undo returned the original bytes at revision 5. The retained SQLite snapshots verify three operations each for standalone Core and OSTFP.

<a id="ostf-toolsで古くなったプレビューの適用を拒否"></a>
## Reject stale previews in OSTF Tools

A new control saves a competing edit after previewing note velocity, note split or scale addition. For standalone Core and OSTFP, the check requires refusal based on the file hash or SQLite revision, preservation of the competing project and unchanged Undo depth. Retained evidence includes the preview candidate and the working input seen during preview.

<a id="ostfp補助文書の宣言と中身の不一致を特定"></a>
## Locate conflicts between OSTFP companion declarations and contents

Python and TypeScript preflight distinguish format and version mismatches in a Manifest descriptor from a bound companion's own format or version and its Score version pin. Findings carry the document ID, member path and JSON Pointer. Unknown optional supplements remain readable as original bytes.

<a id="ostfpの版不一致をフィールド単位で診断"></a>
## Diagnose OSTFP version mismatches at field level

OSTFP preflight in Python and TypeScript distinguishes the package version, the Score version declared in the Manifest and the version in the bound Score member. It reports the member path and JSON Pointer of each mismatch. When reading is blocked, it still returns the identity of the original bytes already captured so the host can retain them. Format mismatches follow the same rule.

<a id="ネイティブ配布工程でシーク後の波形と失敗例を検証"></a>
## Verify post-seek waveforms and failure controls in the native distribution

The Windows, Linux and macOS distribution jobs now replay pre-seek history through the C ABI and retain the restored waveform and two failure controls. The Windows x64 Release and Debug builds produced identical bytes for each case. The restored output matched the reference within 7.46e-9. The shortened gain ramp and the empty envelope failed at the first sample. The Windows distribution command and 19 focused tests passed. Linux and macOS execution is pending.

<a id="処理区間の途中へシークするときのオートメーションを照合"></a>
## Verify automation when seeking inside a processor span

A Windows x64 DAW sought to project frame 4750 within a processor span. The reference used the original gain ramps for the preceding 654 frames and the 11 measured spans after the seek. The 2346 stereo frames matched with maximum absolute error 7.46e-9. A control that shortened the history span and recomputed its ramp exceeded tolerance at the first sample. Eighteen focused tests passed and the previous boundary-seek reports replayed.

<a id="シーク位置までの検出信号から圧縮状態を復元"></a>
## Restore compression state from detector history at a seek

In a Windows x64 DAW the adapter preprocessed 704 detector frames before playing from frame 4800. The remaining 2296 stereo frames matched the uninterrupted capture byte for byte. Starting without the history used the same 11 spans but exceeded tolerance at the first sample, with a maximum error of 0.025585. The verifier gained a post-seek comparison and 18 focused tests passed.

<a id="実再生で圧縮状態が区間をまたいで継続することを検証"></a>
## Verify continuous compression state during live playback

Normal playback and a boundary-reset control used the same Windows x64 DAW, the same module and the same 15 spans. Normal playback matched the reference within 7.46e-9. The reset control first exceeded tolerance at project frame 4800 and failed with a maximum error of 0.08818. That capture matched the reset reference within 1.50e-8. Seventeen focused tests passed.

<a id="sdkから独立したサイドチェイン実装で参照波形を照合"></a>
## Compare the reference waveform with an SDK-independent sidechain implementation

A C++ reference processor that does not link Portable DSP ran during live playback after a second DAW saved and reopened its project. The C++ reference and the SDK compressor each matched the reference waveform for their respective measured partition within 7.46e-9. Both recorded zero observed heap and I/O operations within the measured spans. The verifier can require different modules and rejected a repeated module in that mode. Sixteen focused tests passed.

<a id="2つの独立dawでサイドチェインの実再生を照合"></a>
## Compare sidechain playback in two independent DAWs

The second DAW saved and reopened its project. WASAPI process capture recorded the audio and the observer recorded 15 DSP spans within 480-frame host callbacks. The same module also ran in the existing 1024-frame host case. Both runs matched their partition-specific references within 7.46e-9. Capture bytes differed and the observed memory and I/O counts were zero in both cases. The checker recomputed the results from evidence and refused a duplicated host executable and modified PCM. Sixteen focused tests passed.

<a id="実再生のdsp処理区間ごとにメモリーとioを観測"></a>
## Observe memory and I/O in each live DSP span

On Windows x64 the controls detected one allocation, one free and one file read before playback. The DSP-thread debug CRT hook and process I/O counters recorded zero events across all 9 and 30 adapter spans with host settings of 1024 and 144 frames. Both waveforms matched the reference within 7.46e-9. The verifier rejected shifted observation coordinates and, in strict mode, synthetic nonzero counts. Fifteen tests passed. Other allocators, blocking waits and whole-host real-time safety remain unverified.

<a id="独立dawの実再生で可変dsp処理区間を照合"></a>
## Compare variable DSP spans during live playback in an independent DAW

Recorded host callbacks separately from variable DSP calls inside the adapter. Live playback in an independent Windows x64 DAW with 1024-frame and 144-frame callbacks produced 9 and 30 processor calls in the same compared extent. Against the reference, both 3000-frame 48 kHz stereo captures were within 7.46e-9. A shifted span with unchanged length was refused. Fourteen focused tests passed. The variable lengths are inside the adapter; host callback lengths were fixed for each run.

<a id="可変ブロックの検証を3環境の配布ワークフローに追加"></a>
## Add variable-block evidence to the three-platform distribution workflow

The Linux, macOS and Windows distribution jobs retain and recheck detector PCM, output, controls and the C ABI library. The Windows x64 distribution procedure ran locally, and separate Release and Debug libraries produced byte-identical output. Missing evidence and a mismatched OS label were rejected. Eleven tests passed. Linux and macOS execution awaits CI.

<a id="可変ブロックで検出信号と圧縮状態の継続を照合"></a>
## Verify detector input and compressor state across variable blocks

Variable block lists must cover the declared range exactly. The Windows x64 C ABI processed 3000 stereo frames at 48 kHz in eight blocks, including one-frame blocks. The same detector samples produced byte-identical output in one call. Peak absolute error against the automation reference was 7.46e-9. Reversing the block order while retaining the same total and resetting compressor state at every boundary each failed. Ten tests passed. This observation covers the offline native reference.

<a id="検出フェーダーのオートメーションを再生方式別に照合"></a>
## Check detector fader automation independently for offline and live playback

Saved dB automation in an independent Windows x64 DAW matched linear amplitude interpolation over 1024-frame export and 480-frame playback blocks. An isolated detector capture verified the interpolation, and a continuous compressor-envelope reference checked the output. Across 3000 stereo frames at 48 kHz, pre-fader was exact and peak post-fader error was 7.46e-9. Reopen and Undo matched. Giving playback the offline partition failed only the live comparison. Nine tests passed.

<a id="検出トラックのフェーダーを変えてプリポストの動作を照合"></a>
## Compare pre- and post-fader detector taps after a fader change

An independent Windows x64 DAW changed the detector fader to −6.0206 dB. The pre-fader waveform stayed identical and the post-fader detector attenuation changed compression. Across 3000 stereo frames at 48 kHz, peak post-fader error was 1.49e-8. Reopen and process playback reproduced both waveforms. Undo restored the post-fader route and output exactly. A control with the tap declaration reversed was refused. Eight sidechain tests passed. The measurements use a saved static fader value.

<a id="保存したサイドチェイン経路とdawの実再生を照合"></a>
## Match saved sidechain routing and independent DAW playback

The checker matches a saved host route record with the OSTFP archive, device, state and port and with the imported stereo program and mono detector media. In an independent Windows x64 DAW, all 3000 stereo frames at 48 kHz matched the expected wet, reopened, detector-off and real-time playback. A record that pointed the detector to the program track was refused. Seven tests passed. The check covers the prepared input and saved route. Fader changes need separate testing.

<a id="独立dawの再生記録を固定dspグラフの事前診断に接続"></a>
## Connect independent DAW playback evidence to fixed DSP graph preflight

A reference command compares dry, processed, reopened and process playback for the fixed gain/filter/delay graph. In an independent Windows x64 DAW the 96000 stereo frames at 48 kHz were identical. The replay verifies identities for the host, DSP module, saved project and recordings. Replacing the module failed verification. Seven tests passed and the source OSTFP retained its original bytes. Observations cover process-output PCM.

<a id="dspを実行する前に参照コールバックの観測条件を確認"></a>
## Check reference callback observations before DSP execution

After matching the selected DSP graph to the native implementation, an optional requirement assesses timing, heap activity and process I/O separately. On Windows x64 it covered 150 windows each for gain/filter/delay and the sidechain path. A separate gain-path run showed one I/O counter increase and failed the reference requirement. Missing or wrong-path receipts kept the requirement pending, and the actual host's real-time qualification remained open. Eleven tests passed and the input OSTFP remained byte-identical.

<a id="独立dawの実再生でワーカーから待機音源へ引き継ぎ"></a>
## Hand off to a worker-prepared instrument during live playback in an independent DAW

A worker prepared 3120 source frames during live playback in an independent Windows x64 DAW. With measured 144- and 1024-frame blocks, the router chose retained PCM at 6144, kept it when readiness arrived, and switched at 9168. The retained pass was exact and peak error in the two instrument passes was 5.96e-8. The instrument callback maxima were 13.1 and 60.1 microseconds, within their block periods. Delaying preparation past the next boundary silenced only the third pass, which failed comparison. The verifier now supports requiring exact agreement on individual passes. All 42 MPE tests passed. Measurements cover the instrument callback and pre-mute output.

<a id="clap参照ホストで古い準備結果と更新後の代替pcmを照合"></a>
## Verify stale preparation against an updated PCM fallback in the CLAP reference host

A real worker prepared the standby instrument and published the generation and next event position once. Publication during a cycle kept the existing route. At the next boundary after a range change, the host discarded the stale preparation and selected the PCM for the updated range. When preparation completed for that range, instrument output matched the reference sample for sample. Three Windows x64 CLAP tests and eight SDK 1.0.0 OSTFP replays passed. Worker publication and device deadlines in an independent DAW remain unverified.

<a id="独立dawの実再生で準備状態に応じた代替pcm選択を検証"></a>
## Verify readiness-based retained PCM selection during live DAW playback

An independent Windows x64 DAW ran at 48 kHz with 1024-frame callbacks. With readiness absent at frame 6144, the router selected verified retained PCM. The test readiness signal arrived at 8000, and the route stayed latched until the instrument took over at 9168. The retained pass matched exactly; absolute error on the two instrument passes peaked at 5.96e-8. The Float32 capture verifier was added and all 42 focused MPE tests passed. Actual worker publication and deadlines in this DAW remain unverified.

<a id="独立dawで音源代替pcm音源の切り替え波形を照合"></a>
## Compare the instrument-to-PCM-to-instrument transition in an independent DAW

An independent DAW scheduled two CLAP instances restored from the same state, with authorized retained PCM between them. All 9072 frames matched before and after save and reopen. The new repetition check rejected a replacement of the first frame of the middle window as a mismatch in the second pass. All 41 focused MPE tests passed.

<a id="待機音源が間に合わないループで検証済みpcmを使う"></a>
## Use verified PCM when a loop's standby instrument is late

The reference host withheld the worker at the wrap and emitted a 3024-frame cycle of fallback PCM without waiting. It selected silence when both the prepared result and PCM were stale. A newly prepared instrument then matched the continuous signal at the next wrap. Three CLAP tests and five verified OSTFP replays passed on Windows x64.

<a id="待機clap音源の準備をワーカーで実行"></a>
## Prepare the standby CLAP instrument on a worker thread

A separate thread reset the standby instrument and processed the prefix before the loop. The pending swap returned without waiting, and three passes matched the continuous PCM after preparation completed. Across eight Windows x64 runs, the slower of the two preparations per run took 0.1937 to 0.2574 ms. The offline driver waits for completion before the boundary block.

<a id="事前に状態を復元したclap音源へループ境界で切り替え"></a>
## Switch to a prepared CLAP instrument at the loop boundary

The reference host activated two CLAP instances and prepared the next one through frame 3119. It switched twice inside a 509-frame output block, and all three passes across the held-note loop matched the continuous PCM. The control without preparation could not reproduce the sound at the restart. Three focused CLAP tests passed on Windows x64.

<a id="別のdawでフリーズ区間の保持とレンダー精度を個別に照合"></a>
## Check frozen media preservation and render fidelity separately in another DAW

A second independent DAW saved the PCM24 WAV by relative reference and preserved all bytes after relocating the project. Initial, reopened and relocated PCM16 outputs were identical, with activity confined to frames 12000 through 15023. The new comparison measured a peak error of 121.53125 LSB against the source and refused it at a limit of one LSB. All 41 focused MPE tests passed.

<a id="javascript-sdkでもフリーズ音声の指定区間を照合して取り出す"></a>
## Recover a verified frozen-audio window with the JavaScript SDK

The installed JavaScript and Python SDKs recovered byte-identical WAVs and matching receipts for the measured PCM24 window and a separate PCM16 fixture. The JavaScript path refused a mismatched trusted hash, changed instrument state, an invalid range and an existing output. The original freeze and unfreeze verification also passed again.

<a id="発音中のノートをまたぐループ区間をostfpから取り出す"></a>
## Recover a loop window crossing held notes from OSTFP

The receiver extracted PCM from frame 3120 up to frame 6144 of a verified freeze. It matched a render that reconstructed the instrument through the frame before the start. An independent DAW placed three adjacent copies without the instrument, and all 9072 frames matched before and after saving and reopening. The receiver refused a mismatching freeze hash and an existing destination. All 40 focused MPE tests passed.

<a id="mpeループ前に境界の発音と余韻を診断"></a>
## Check held notes and release tails before MPE loop playback

The verified OSTFP schedule now identifies notes requiring reconstruction at a loop boundary before playback. The 16384-frame phrase previously tested in live playback was accepted with the reference instrument's 480-frame tail. A held-note boundary, a boundary cutting one frame of release state, and an unknown tail were refused with distinct diagnostics. All 38 focused MPE tests passed.

<a id="独立dawの実再生でmpeイベントを周回ごとに照合"></a>
## Compare MPE packets cycle by cycle during live DAW playback

An independent DAW played a 48 kHz loop and captured three cycles from one CLAP activation. In the 16384-frame loop, which contained all notes and release tails, all ten events per cycle matched in order and position. The scheduler dropped one injected old-generation Note Off per cycle before delivery. The unfiltered control reached eleven events per cycle and was refused. Thirty-seven MPE and seventeen related note trace tests passed.

<a id="clapとvst3で再生イベントの受け入れ判定を共通化"></a>
## Share transport event admission between CLAP and VST3

Both hosts now use the C++ reference check for receiving route and transport generation. A different route, an old or future generation, and a full block are rejected without changing the outgoing block. Both paths recorded the same diagnostic and matched continuous PCM after restart. Five CLAP and VST3 tests passed on Windows x64.

<a id="vst3の再開時に古いノート操作を隔離"></a>
## Isolate stale note events at a VST3 restart

The Windows x64 VST3 reference host moved back to frame 4000 while two notes of the same pitch were held and separately dropped the old Note Off and Volume events. Stereo PCM through frame 7299 matched continuous rendering. When old events kept the same note ID and were sent to the instrument, it accepted both and the waveform changed. The direct reference and loaded VST3 module tests passed.

<a id="mpeのループ再開で移動前のnote-offを破棄"></a>
## Drop old Note Off events when restarting an MPE loop

The CLAP reference host processed the interval from frame 4096 up to frame 6500 three times while the instrument remained active. Discarding the old-generation Note Off before it reached the instrument preserved the continuous PCM in all three passes. The current-generation Note Off with the same MIDI bytes arrived at frame 6144. In the control that forwarded the old event without checking its generation, the held note released early and changed the waveform.

<a id="独立dawで無音の事前処理と再開波形を検証"></a>
## Verify muted reconstruction and resumed audio in an independent DAW

An independent DAW used a single CLAP instrument restored from the required preset. Muting only its output before frames 3120, 4096 and 4301 preserved all ten MPE events and produced PCM identical to the continuous render from each target onward. The checker refused both an unmuted output and one with a gate one frame late. All 36 focused MPE tests passed.

<a id="mpeのシーク先で状態を再構成し連続レンダーと照合"></a>
## Rebuild MPE state at the seek target and compare with continuous rendering

The CLAP reference host sought to frames 3120 during sustained notes, 4096 at channel reuse, and 4301 during release. After resetting the instrument, it replayed the earlier events and audio processing and discarded that output. Stereo PCM from the target to the end matched the continuous render sample for sample. A control that resent only the held notes and current pressure at the target differed.

<a id="ブロック分割を変えてmpeイベントの位置と波形を照合"></a>
## Compare MPE event positions and waveforms across block partitions

Offline runs in an independent DAW covered observed 256-frame and 480-frame callbacks. The three packets at project frame 4096 kept their order as their callback offset changed from 0 to 256. Both save and reopen captures at each size matched all ten packet positions and their order, the required preset and the decoded PCM. The new option refuses repeated block offsets as evidence of a changed partition. All 35 focused MPE tests passed.

<a id="ostfpから出力した順序で単一mpe音源を駆動"></a>
## Drive one MPE instrument in the order exported from OSTFP

A single CLAP instrument in an independent DAW received the frame positions and packet order exported from the reopened OSTFP. A silent audio item supported a 48 kHz offline render without importing MIDI. All ten events arrived, including Note Off, initial pressure and Note On in order at frame 4096. The required preset matched after save and reopen, and both decoded PCM captures were identical. The new mode refused a schedule with swapped packets. All 34 focused MPE tests passed.

<a id="単一mpeインスタンスで必須プリセットとノート別表現を照合"></a>
## Verify the required preset and per-note expression in one MPE instance

An independent DAW saved and reopened one MPE instrument instance after verifying its required external preset. All ten events matched in both captures, including overlapping notes of the same pitch on separate member channels and the same-frame release and initialization order. PCM before and after reopen was identical, with maximum error below 6.46e-8 against the independent waveform. The test used a fixture-specific event stage to preserve same-frame ordering.

<a id="復元したclap音源でノート別プレッシャーを再現"></a>
## Reproduce per-note pressure after restoring the CLAP instrument

The two overlapping notes of the same pitch went to separate instances restored from the same required preset. The independent DAW trace showed pressure arriving only for the first note at frame 3600. After the reference instrument update, PCM matched the reference that attenuated only the first note with maximum absolute error below 3.73e-9. PCM was identical after save and reopen. The control with both notes on one instance differed.

<a id="独立dawで必須プリセットを復元し保存再読込"></a>
## Recall the required preset in an independent DAW and verify native reopen

An independent DAW loaded the required preset. Its saved instrument state and the state saved after reopening in another process matched the original preset bytes. All 24,000 stereo Float32 frames at 48 kHz matched across reopen. A different gain produced a different control waveform, and the host rejected a preset for a different plug-in ID. Performance input used same-channel MIDI 1.0 notes.

<a id="必須プリセットのバイト列から参照音源を復元"></a>
## Recall the reference instrument from the required preset bytes

The mandatory preset was checked against both the declared hash and the saved instrument state before being sent to a CLAP reference host in a separate process. The 2,080 PCM frames with per-note expression matched the original. Missing bytes, a digest mismatch and a declared preset with different saved state were rejected before instrument loading.

<a id="必須プリセットを照合したdawprojectを独立dawで直接開く"></a>
## Directly open a DAWproject exported after required-preset verification

Moved the directly imported clip from frames 12,000–42,000 to the beginning and confirmed restoration through Undo and reopen in a separate process. Both channels of the 48 kHz stereo Float32 export matched the −3 dB reference with maximum error below 1.12e-8. Substituting a report from another OSTFP with the same WAV was rejected for differences in archive, receipt and preset.

<a id="必須プリセットを照合してdawprojectに引き継ぐ"></a>
## Verify a required preset and hand off the retained clip as DAWproject

Verified the external preset and handoff report, then exported the fallback WAV as a DAWproject clip at frames 12,000–42,000 at 48 kHz. An independent DAW saved the WAV on a sample track. PCM after reopening and moving the folder matched its initial export. The maximum difference from the source WAV was 355 PCM16 units. In a zero-start control, PCM also differed after reopening.

<a id="必須プリセット付きostfpの代替wavを別の実装で照合"></a>
## Verify an OSTFP fallback WAV with a required preset in a second implementation

Added a path that verifies a required external preset supplied by the host when opening an OSTFP, then exports the retained WAV. Missing or mismatching preset bytes are refused before creating a WAV. Python exported the audio and JavaScript reopened the same OSTFP and checked the archive, WAV, PCM and preset identities.

<a id="midi-ciの配布記録をos間で照合"></a>
## Compare MIDI-CI distribution captures across operating systems

The distribution job now rechecks the OSTFP and negotiation in each capture and compares the Score and event order. Two independent Windows runs checked the comparison path, with a synthetic OS label on the second run. Seven negative cases covering OS, commit, SDK version, file identity and duplicate evidence were refused. Actual results from all three operating systems await GitHub Actions.

<a id="保存したmidi-ciの試験結果を再照合"></a>
## Verify retained MIDI-CI test reports

The distribution job retains the OSTFP and MPE plan so the records can be checked without starting the reference responder. Windows x64 replay verified eleven session cases and four recovery cases. All seven alterations were rejected: wrong Score identity, missing case, event order, held notes, notification, retired MUID and traffic after a refusal.

<a id="midi-ciの接続と回復を配布検証に追加"></a>
## Check MIDI-CI connection and recovery in SDK distribution

The distribution job now uses the MPE plan from the installed SDK to check connection, playback stop and reconnection with a reference responder. Windows x64 local checks passed 31 Python tests, 11 session cases, four recovery cases and the WinMM parser CTest. GitHub Actions and dedicated MIDI hardware have yet to be tested.

<a id="配布用ソースzipから受入試験を再現"></a>
## Replay acceptance checks from the edition source ZIP

Added an Ubuntu distribution step that replays acceptance checks from the extracted source ZIP with installed Python and npm SDKs. It checks capability discovery, offline DSP, reference-host editing, Save, Undo and reopen, and verifies the evidence file hashes. All 2,963 file checksums matched in the source ZIP built from the current commit. The updated GitHub Actions step has yet to run.

<a id="midi-ciの応答からmpe経路を確定"></a>
## Confirm the MPE route from MIDI-CI replies

A separate reference responder exchanged MIDI-CI SysEx and confirmed profile availability, pressure support and channel allocation before generating OSTFP performance events. The resulting MIDI matched the live test fixture byte for byte. Ten refusal cases, including no response and mismatched allocation, generated no performance events. The example used known MUIDs. Physical Discovery remains to be verified.

The local cross-process check covered Discovery through performance delivery. It confirmed the destination and output path before sending. During playback, a profile withdrawal, resize or MUID invalidation stopped the remaining events. The check recorded which notes had already started. Reports for another channel still allowed all ten packets through.

The local reference link replaced the invalidated side's MUID, renegotiated the route and replayed from the beginning. It declined to restart without reset confirmation or when the peer returned its retired MUID. An independent CLAP reference instrument check reset the same two active notes, verifying silence, rejection of old Note Off messages and identical replay PCM.

Added a Windows WinMM adapter for MIDI-CI Discovery and MPE profile negotiation using explicitly named ports. Port enumeration, identity matching, SysEx bounds and timeouts were checked without opening hardware ports.

<a id="mpe音源のclap処理を計測"></a>
## Measure CLAP processing for the MPE instrument

The Windows x64 reference host measured 980 MPE CLAP process calls. Shared Debug CRT allocations, frees and process I/O were all zero during the calls. Calibration detected five allocations, five frees and one synchronous read. PCM matched across 257- and 509-frame partitions. Wrong-channel rejection and silence after reset also passed.

The reactivated instrument played via WASAPI in an independent DAW. With the ordering stage, all ten messages arrived as planned and the capture's peak error against the reference was below 6.4e-9. With the stage unavailable, the check found same-frame reordering and a waveform mismatch.

The independent DAW's CLAP instrument was timed at actual block sizes of 144 and 1024 frames. Maximum elapsed times were 0.285 ms and 0.154 ms, respectively, and all 1619 observed calls stayed within their block periods. Both configurations matched all ten events and their positions, and the captured PCM was identical.

<a id="mpe音源なしでostfpの保存レンダーを再生"></a>
## Play an OSTFP retained render without the MPE instrument

The captured MPE playback was aligned to a linear audition Score and bound along with instrument state by the Track Freeze draft. Python and JavaScript SDK 1.0.0 produced identical frozen ZIPs, and the handoff refused altered Score or instrument state. An FX-free DAW track saved and reopened the recovered WAV, and all 10,240 stereo samples at 48 kHz matched frame for frame.

MIDI was regenerated from the unfrozen Score and passed to the DAW with the preserved gain-0.5 state. The newly loaded CLAP instrument received all ten messages before and after reopen and produced the same PCM as the frozen WAV. The candidate unfreeze ZIPs from the Python and JavaScript SDKs matched.

<a id="mpeの同一フレーム内の順序を保つdaw経路を検証"></a>
## Verify an independent DAW path that preserves same-frame MPE order

An independent DAW MIDI stage delivered Note Off, pressure initialization and Note On to the CLAP instrument in the planned order at frame 4096. The MIDI file was unchanged. All ten messages matched before and after reopen, and decoded PCM was identical. Peak error against the reference waveform was below 7e-8. The acceptance checker now verifies both traces and WAVs together.

An OSTFP with the same Score bound instrument state carrying gain 0.5. A local bridge passed the SDK-verified bytes into the native DAW project. On reopen, the setting and all events matched, and PCM matched the reference at gain 0.5. The checker rejected a default-gain comparison, a different instrument ID and an altered state member.

<a id="独立dawでmpeチャンネル再利用時の順序を検証"></a>
## Verify MPE channel reuse order in an independent DAW

A second Windows x64 DAW delivered all ten MPE messages on the expected channels and frames both before and after reopening. At frame 4096 it moved zero pressure ahead of Note Off. PCM matched across the two renders and first diverged from the reference at that frame. The acceptance scripts now export the MIDI fixture for DAW import and compare event order and waveform.

The control delayed initialization and Note On of the next note by one frame. In the same DAW all ten messages matched the control plan before and after reopening, and the waveform peak error was below 7e-8.

<a id="mpeの保存済みプランをclap参照音源で再生"></a>
## Replayed the saved MPE plan through the CLAP reference instrument

The CLAP reference instrument processed notes delivered on distinct member channels 2 and 3. Overlapping same-pitch notes, pressure scoped to one note and the release during channel reuse matched the OSTFP plan and three reference voices. Windows x64 produced identical PCM with 257- and 509-frame partitions, rejected a collapsed-channel block and reset an active note to silence.

<a id="mpeの保存チャンネルとclapの受信チャンネルを照合"></a>
## Checked saved MPE channels against the CLAP input

The same MPE MIDI fixture was imported, saved and reopened in an independent DAW. Its saved project retained MIDI channels 2 and 3, while the internal CLAP path sent the notes and pressure on channel 1. The new comparison detects channel, order and timing changes against the original OSTFP. In the FluidSynth control the channel outside the pressure target was unchanged.

<a id="vst3参照音源の処理コールバックを計測"></a>
## Measured the VST3 reference instrument process callback

The Windows x64 reference host measured 1,586 VST3 calls with overlapping notes and note-specific expression. It observed no shared Debug CRT allocations, frees or process I/O. Controls detected five allocations, five frees and one synchronous read. PCM was also verified at 44.1 and 48 kHz. Measurement on an independent DAW's audio thread remains pending.

<a id="保存ノートとvst3イベントを受入前に照合"></a>
## Checked VST3 events against saved notes before acceptance

The VST3 event capture can now be bound to saved notes and WAVs, with diagnostics for onset, release, channel and the target of pressure or Volume. In four Windows x64 captures, the first Note On arrived at frame 1 instead of saved frame 0. The separate-instance waveforms passed, and the event check detected the one-frame difference.

<a id="vst3のリアルタイム再生を書き出しと照合"></a>
## Compared VST3 live playback against export

Four 48 kHz cases ran in an independent Windows x64 DAW. VST3 events matched the export on the project timeline, and waveform-aligned WASAPI PCM matched exactly. Early release and Poly Pressure to the second note also occurred in live playback. The event comparison checks time, address, value and processing outcome, and retains VST3 process modes and trace hashes.

<a id="vst3の受信記録で早期消音とプレッシャーの対象を確認"></a>
## Observed early release and the pressure target at VST3 input

The independent DAW delivered the first Note Off at frame 2400 and Poly Pressure for the second note at 3600. The reference instrument now applies linear gain to the note named by the explicit ID. In the repeat test the PCM changed from frame 3600 and the later Note Off arrived. A host route that delivers the expression to the first note remains to be verified.

<a id="vst3参照音源を読み込んで保存と再読込を検証"></a>
## Verified VST3 reference instrument loading, save and reopen

A Windows build adds a VST3 instrument module. The reference host sends same-pitch notes and note-specific Volume through a VST3 event list and checks PCM. In an independent DAW all six configurations matched PCM after save and reopen. The two single-instance cases exposed early release. The separate-instance control matched the sum of the VST3 solo waveforms within tolerance.

<a id="vst3のノートidと音量表現をportable-dspへ接続"></a>
## Connecting VST3 note IDs and Volume expression to Portable DSP

A reference example now passes VST3 events to the existing Portable DSP instrument. It distinguishes same-pitch notes by ID and compares targeted Volume and independent release with two separately generated voices. Windows x64 passed at 44.1 and 48 kHz with 257- and 509-frame blocks. The tests also confirmed rejection of missing and duplicate IDs and unsupported expression, and retention of PCM and voice state after failure.

<a id="clap参照音源のコールバック内メモリーとioを検証"></a>
## Measured heap and I/O in the CLAP reference instrument callback

The Windows x64 Debug build ran a 48 kHz overlap fixture with note-specific volume and cancellation. Controls detected five module CRT allocations, five frees and one synchronous read. Across 599 processing callbacks, the measured CRT allocations, frees and process I/O were all zero. PCM matched across repeated renders. Measurements inside an independent DAW callback remain pending.

<a id="リアルタイムのclapノートを再生位置で照合"></a>
## Compared real-time CLAP notes against the playhead

The CLAP seconds timeline was used to compare events with saved notes independently of the first Note On. Four Windows x64 playback cases at 48 kHz repeated the early release and expression-target results of offline export. The separate-instance control passed. Waveform-aligned WASAPI process capture matched the offline PCM exactly in all four cases.

<a id="保存ノートとclap受信記録を受入試験で照合"></a>
## Comparing saved notes with CLAP reception in acceptance tests

The saved-note and WAV comparison now accepts a CLAP capture. It returns machine-readable diagnostics for each instrument's timing, note IDs, channels and expression targets during a note's lifetime. Windows x64 captures detected early release and changed channels on a single instance. The separate-instance control passed. This change adds no public SDK API or file format.

<a id="clap音源に届くノートidと消音位置を照合"></a>
## Checked CLAP note IDs and release positions

In an independent Windows x64 DAW, overlapping A4 notes sent to one instance produced the first Note Off at frame 2400, together with the second Note On. All four events used channel 0 even with separate saved MIDI channels. Each separate instance received a 4800-frame gate. All three reopened PCM exports matched the non-tracing build exactly. In a separate test, Poly Pressure saved on channel 0 reached the second CLAP note ID. Next, verify an independent host path that preserves both the overlap and per-note expression.

<a id="保存したdawのノートと再読込後の出音を照合"></a>
## Check saved DAW notes against playback after reopening

An independent DAW saved and reopened three configurations: one channel, separate channels and separate instances. The saved project and reopened observations agreed on the notes' timing and channels. The tested MIDI 1.0 poly pressure retained its channel and pitch. The saved observations did not expose distinct note IDs, and the early release recurred on one instance.

<a id="音源の保存と再読込をノートidとpcmで照合"></a>
## Check instrument save and recall against note IDs and PCM

The installed SDK acceptance matrix now restores CLAP instrument state from OSTFP in a fresh process. It retains the original and recalled PCM, note plan and external preset for JavaScript verification against the score. If MIDI 1.0 on a shared channel cannot identify one of the notes, the capture reports the event and affected notes.

<a id="代替音声のディレイテンポ変更と素材オフセットを照合"></a>
## Check retained audio with delay, tempo changes and media offsets

Three cases now run in the installed SDK acceptance matrix. The media offset case checks timeline, input asset, retained asset and compensated graph frame ranges separately. Its PCM, verified by the Windows media reader, was also matched against a previous Transit save and reopen observation and WASAPI capture.

<a id="配布sdkで代替音声と再生区間の拒否を照合"></a>
## Check retained audio and coverage refusal with installed SDK packages

The adoption suite adds a retained-audio replay and a refusal for a playback range one tick longer. The installed Python wheel and npm package check the original OSTFP, report, saved WAV and reproduced PCM. A range mismatch returns a reason and the verification confirms that no output WAV was created.

<a id="ostfp付随文書の受入記録を保存ファイルから再照合"></a>
## Recheck OSTFP companion acceptance from saved artifacts

Saved acceptance results can now be rechecked without starting a Tool or host. Replay works after moving the evidence and checks requests, original OSTFP archives, attachments, save, reopen, and Undo results. The distribution workflow rechecks the three platform captures in a separate job and records JSON results.

<a id="ostfpの付随文書と同時編集を受入試験で再現"></a>
## Reproduce companion and concurrent OSTFP edits in acceptance checks

The acceptance check builds test OSTFP archives from the published examples. The JavaScript and Python reference hosts verify save, reopen, Undo, preservation of the attachment, and rejection after a concurrent save. The Python framed example checks companion documents and the selection before starting the Tool. If a different revision is saved while the connection opens, the host stops before requesting a proposal.

<a id="音階編集とノート分割の提案前にostfpを照合"></a>
## Check OSTFP before requesting scale edits and note splits

The shared SDK API checks companion documents for velocity, scale and note split edits. When a package contains active Expression, the reference hosts return the member path and reason. For note splits they also check source restrictions known in advance, such as the presence of lyrics.

<a id="ostfpの付随文書をostf-toolsの編集前に照合"></a>
## Check OSTFP companion documents before an OSTF Tools edit

The SDK checks dependencies before editing note velocity. The JavaScript and Python reference hosts used the same request with an OSTFP containing a simple Production route and a bound attachment. They verified save and reopen, exact attachment bytes, and full restoration of the original OSTFP with Undo. A package with active Expression returns the member path and reason before requesting a proposal. Thirteen preflight tests passed. Both reference hosts now run the same check and stop before contacting the Tool, keeping the project and Undo state intact.

<a id="ostf-toolsの編集前に選択範囲と能力を照合"></a>
## Check selection and capabilities before OSTF Tools editing

The example checks the project SHA-256 at selection time, the target, revision 1 and host features for standalone Core and score-only OSTFP. It refuses changed source, unresolved notes and withdrawn live capabilities before requesting a proposal. It shares the reference host input builder and SDK request encoder, making it possible to verify the request hash while preserving the project bytes.

<a id="ホストの事前照会で共有モードのレート変換を判定"></a>
## Check shared-mode conversion during host preflight

The observation reports graph version, C ABI version, client and mix rates, and measured block sizes independently. When rate preservation is required, the measured conversion from 44.1 to 48 kHz is refused, while 48 kHz in a 48 kHz mix satisfies this requirement. Missing evidence requires a check. Host callback verification, offline rendering and exact source preservation are assessed independently.

<a id="既知pcmでwindows共有モードのレート変換を照合"></a>
## Check Windows shared-mode rate conversion against known PCM

A WASAPI control independent of the DAW used 48 kHz or 44.1 kHz for the client and capture, with a default endpoint mix at 48 kHz. At 48 kHz, all 96,000 frames matched exactly. At 44.1 kHz, shared-mode conversion was active and the PCM matched before submission, but the captured output differed. Two runs had the same first difference, and capture and diagnostic hashes were recorded. The DAW's chosen playback format requires separate measurement.

<a id="441-khzの実再生で書き出しとの差を測定"></a>
## Measure 44.1 kHz playback against the export

The saved 44.1 kHz session played to MiniFuse 4 with WASAPI also set to capture at 44.1 kHz. The capture had zero discontinuities and timestamp errors. After integer-frame alignment the maximum absolute error was about 0.00116, and the checker reported the playback mismatch. Offline equality across saving, Undo and reopening was verified separately.

<a id="独立dawの実再生を書き出しと照合"></a>
## Compare independent DAW playback with its export

We opened the upgraded DAWproject directly, reopened the native save and selected MiniFuse 4 as the output. The WASAPI process capture matched all 43,000 frames of the 48 kHz stereo export. A one-frame alignment error was rejected, and the capture had zero discontinuities or timestamp errors. The measurement scope was digital process playback.

<a id="旧dawprojectのトラック参照を移し直接読み込みを検証"></a>
## Move the legacy DAWproject track reference and verify direct import

The receiving DAW omitted the clip because the legacy archive stored its track reference on Clips. The upgrade example moves the reference onto the parent Lanes while preserving audio and metadata. The DAW opened the upgraded archive directly, and clip ranges and export were verified after moving, Undo and reopening. Direct import opened a 48 kHz session even when the preceding session used 44.1 kHz.

<a id="独立dawで代替音声を変換しundoと再読込を検証"></a>
## Verify converted retained audio, Undo and reopen in an independent DAW

An independent DAW imported the verified 48 kHz asset into a 44.1 kHz session. It kept the 0.25 second start and rounded up the end to retain 27,563 frames. The exports before saving, after undoing a move and after reopening matched exactly, with silence on both sides. The example compares both channels with the saved converted asset. The original OSTFP, DAWproject and WAV stayed byte-identical.

<a id="代替音声を441-khzの受信側で再生"></a>
## Play retained audio at 44.1 kHz in the receiver

The receiver opened the 48 kHz asset and resampled it to 44.1 kHz in Chrome Web Audio. The clip still began at 0.25 seconds and the fractional end frame was dropped. All 27,562 samples matched between the resampled and scheduled clip, with silence on both sides. The original PCM16 comparison also passed at 48 kHz. A substituted asset was refused before playback.

<a id="代替音声の長さを再読込したスコアと照合"></a>
## Compare retained audio length with the reopened Score

The retained WAV path now compares Source Ticks with audio frames even when the host skips DSP replay. If the tempo changes while the document and asset hashes remain valid, the host refuses export when the stored WAV length no longer agrees. The diagnostic names the alternative and coverage field and reports the Score and asset frame ranges. JavaScript independently recomputes the positions from the Score.

<a id="ノート単位の表現と音源の設定をostfpで引き継ぐ"></a>
## Transfer note expression and instrument state with OSTFP

The reference host played overlapping notes and applied pressure to one voice, then saved the gain 0.5 state in an OSTFP. A separate process restored the native CLAP instrument and rebuilt events from the score. The 2080 frames at 48 kHz and state bytes matched the original. It refused another instrument ID and an unsupported state version. It detected an altered asset before opening the instrument. Python and JavaScript verified the package, and the original MIDI instrument path passed.

<a id="同音高ノートの強弱をwavで検証"></a>
## Verify same-pitch note expression with WAV exports

Added a WAV comparison that attenuates only the first note at frame 3600. It detects expression lost after saving, applied to both notes, or applied to the wrong note. The Windows C ABI generated identical reference WAVs with 257- and 509-frame blocks. The independent CLAP Validator reported 34 successes and 10 skips. Targeted expression and save/reopen in a DAW still need verification.

<a id="独立dawで同音高ノートの消音とプリセット復元を検証"></a>
## Overlapping A4 notes on one CLAP instance in the Windows x64 DAW both ended at the first note's release. This also happened on separate MIDI channels. Native reload and process-scoped WASAPI playback reproduced the waveform. With separate instances, the output matched the sum of the solo waveforms with maximum absolute error 7.46 × 10⁻⁹. A native preset at gain 0.5 was recalled after changing it to 0.75, and the saved state bytes and reopened waveform matched. A reusable WAV checker is available for other hosts.

Verify overlapping note release and preset recall in an independent DAW

<a id="独立dawでvst3サイドチェインとプリセットを復元"></a>
## Restore a VST3 sidechain and preset in an independent DAW

The VST3 reference plug-in now accepts the stereo program input and output with a mono detector requested by the independent DAW. The existing mono path was checked again. All 512 frames at 48 kHz matched the reference after native reopen and after undoing the route removal. A preset saved at gain 0.5 was recalled after changing the gain to 0.75. Both a fresh export and WASAPI process playback matched the expected waveform exactly.

<a id="vst3とclapで共有する検出音と比較用wavを追加"></a>
## Add shared detector and comparison WAVs for VST3 and CLAP

The same OSTFP can now produce 48 kHz WAVs for the mono detector and each format’s program input and expected output. All 512-frame files were checked against the reference host PCM. An independent DAW’s single-module scanner discovered the VST3. Converting the Windows COM-order TUID produced the canonical class ID used in the specification. The wrong class was rejected, and both SDKs checked auxiliary versus main input and mono versus stereo mismatches. The DAW was still scanning installed plug-ins, so native VST3 save and reopen remain unverified.
