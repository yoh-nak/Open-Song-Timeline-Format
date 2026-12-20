<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-033.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-033.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-033.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-033.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 3201–3300

<a id="保存済みゲインの変化点とフィルターディレイの処理順を検証"></a>
## Verify saved gain steps and filter/delay processing order

The test converts Production Session gain steps to sample positions and processes them through an averaging filter and delay using the C ABI. PCM matched at 48 and 96 kHz with four block partitions, including a tempo change and the last four tail frames. Reordering gain and filter changed frame 4, and the verifier rejected the changed saved order. [Numerical test and replay procedure](SDK_ADOPTION.md#render-saved-gain-steps-before-a-filter-and-delay)

<a id="代替レンダーのdaw検証を適合試験に追加"></a>
## Add the DAW retained-render check to the acceptance matrix

The acceptance matrix retains REAPER and Transit discovery results, saved projects and renders for replay without a DAW. It records the numerical render and the DAW reopen results separately. After relocating the records, the verifier refused changes to the source offset, mixer gain and copied media. [Replay the acceptance matrix](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="エフェクトが見つからないdawへ代替レンダーを引き継ぐ"></a>
## Carry the retained render into a DAW without the saved effect

The receiving example selects audio processed by gain, an averaging filter and a delay using the effect inventory. REAPER and Transit saved and reopened the placement and checked all 30,000 frames across a tempo change. The original effect settings remain in the OSTFP. [Replay the retained render](SDK_ADOPTION.md#compare-a-retained-wav-with-a-portable-dsp-render)

<a id="凍結済みostfpのプリポストフェーダーセンドを引き継ぐ"></a>
## Carry pre- and post-fader sends from a frozen OSTFP

The receiving plan now includes sends from frozen Score tracks. The verifier checked the taps in REAPER and Transit saves and compared exported PCM with a mix calculated from the native stem and retained WAV. It refused the saved projects with exchanged taps even after updating the project hashes in their observation reports. [Replay the send check](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="凍結済みostfpからバスとゲインを引き継ぐ"></a>
## Carry bus routing and gain from a frozen OSTFP

The receiving plan includes the bus and channel gains from Production Session. REAPER and Transit saved the CLAP instrument through the bus and the retained WAV directly to the master. Both DAWs reproduced their own PCM after reopening. Rewritten routing, a stale review and unsupported pan were refused while preserving the OSTFP and existing output ZIP. [Replay the bus and gain check](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="同じ複数トラックostfpを2つのdawで再現"></a>
## Reproduce the same multitrack OSTFP in two DAWs

Transit selected the native instrument state and the retained WAV from the same frozen OSTFP, then saved and reopened the project. Across REAPER and Transit, all 10,240 frames were within one PCM24 code. The verifier rejected six changes to saved notes, output routing, copied media or the final audio. [Replay steps for two DAWs](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="公開済みsdk-10と開発版のostfp試験を分ける"></a>
## Separate OSTFP tests for the published SDK 1.0 and the development build

The released Python and JavaScript SDK 1.0.0 verified legacy migration, exact preservation, retained audio, optional preset validation and refusal for a missing required preset. The development tests separately check preflight, authorized reopening and external audio placement. [Verification with the published SDK](SDK_ADOPTION.md#check-the-published-sdk-10-ostfp-reader)

<a id="複数トラックの引き継ぎを保存済み資料から再検証"></a>
## Replay the multitrack handoff from retained evidence

The conformance check now verifies route selection and saved DAW projects. It compared both PCM captures without starting the DAW and rejected six changes to the selected state or WAV, output routing, or captured audio. [Handoff replay procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="複数トラックのネイティブ音源と代替音声を同時に引き継ぐ"></a>
## Handing off native and retained audio tracks together

The receiving example selects a route for each track from the frozen OSTFP. In REAPER, one track used its native instrument and the other used its retained WAV. Both the initial render and the reopened render matched the sum of the checked stems for all 10,240 PCM frames. The missing optional preset was reported with a location. A control with a required missing preset was refused and preserved the existing output. [Multitrack receiving procedure](SDK_ADOPTION.md#choose-a-route-for-each-frozen-track)

<a id="保存済みostfpを受信アダプターで直接開く"></a>
## Opening a saved OSTFP directly in the receiving adapter

The receiver now extracts the retained WAV or saved instrument state from the frozen OSTFP, the reviewed receipt and the receiver inventory. In REAPER it built a new native test session from the note timing and state in the OSTFP. The initial fallback, reopened fallback and native route matched all 10,240 frames, and the original OSTFP was preserved. [Direct-open instructions](SDK_ADOPTION.md#open-the-frozen-audition-directly-from-ostfp)

<a id="別メーカーのdawでもostfpの代替経路を検証"></a>
## Verifying the OSTFP fallback in a second DAW

An isolated REAPER CLAP scan reproduced the same selection routes as Transit. With the instrument missing, the initial and fresh-process reopen renders matched all 10,240 frames of retained audio. With the instrument available, the saved state was restored and the native output exactly matched the previous audition in the same DAW. [Scope of the two-host verification](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="ostfpの代替経路の選択を適合試験で再検証"></a>
## Replaying OSTFP fallback selection in the adoption matrix

The adoption matrix retained the receiving host inventories, saved projects, extracted instrument state and three audio exports. From a relocated matrix it replayed the initial fallback, reopened fallback and restored native selection without running the DAW. The capability query reports the receiving adapter selection as verified and DAW-native OSTFP selection as unverified. [Replay procedure](SDK_ADOPTION.md#replay-the-receiver-scan-with-the-adoption-matrix)

<a id="受信ホストの検出結果でostfpの代替レンダーを選択"></a>
## Selecting an OSTFP fallback render from the receiving host scan

The reference adapter compared the DAW's CLAP scan with the format and stable ID checked in the OSTFP. With the instrument absent, it selected the fallback WAV and obtained identical PCM24 across 10,240 frames before and after reopening in a separate process. With the instrument present, it restored the saved state in an existing native test session and created no fallback WAV. A scan for another format was refused and both the source OSTFP and existing WAV were preserved. [Using discovery results](SDK_ADOPTION.md#select-the-retained-audition-from-a-receiver-scan)

<a id="収録pcmの差をデバイス位置と同じ時刻軸で照合"></a>
## Locating a captured PCM difference on the device clock

WASAPI process loopback recorded timestamps and copied frame counts for every packet. In the 48 kHz submission stall control, the estimated QPC timestamp of the first PCM difference fell inside the stall. The hardware positions measured on either side were frames 37,920 and 41,760. The normal playback comparison passed, and a control with missing packet evidence was refused. [Clock comparison instructions](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="デバイス位置とプロセスループバックを同じ実行で測定"></a>
## Measuring device position and process loopback in the same run

The WASAPI reference host measured the device position 250 times each in normal playback and during a deliberate submission stall at 48 kHz. Normal capture matched the 96,000-frame test signal. In the control, the device position advanced across the stall and the captured PCM first differed at marker frame 33,123. Capture packets reported no discontinuity flags or timestamp errors. [Measurement and verification procedure](SDK_ADOPTION.md#observe-hardware-position-and-loopback-pcm-in-one-run)

<a id="ホストのマスター出力とプロセス収録の連続性を検証"></a>
## Checking continuity from the host master to process loopback

The WASAPI process loopback was checked against a 144,000-frame master window in eleven 48 kHz Windows captures. Seven matched PCM over the entire window. One missed the first 1,280 frames. Three controls deliberately interrupted the capture worker and reported separate diagnostics for the missing frames and PCM differences after acquisition resumed. Physical output and whole-host deadlines remain unverified. [Continuity check instructions](SDK_ADOPTION.md#check-master-window-continuity)

<a id="サイドチェインの処理時間をホストのコールバック周期と照合"></a>
## Comparing sidechain processing time with the host callback period

The 48 kHz host recordings were replayed with DSP times summed within each host callback. Five 480-frame Transit callbacks and two 1024-frame REAPER callbacks were within period. Partially observed callbacks were counted separately. A control with recorded DSP time one nanosecond beyond the parent period failed despite matching PCM. Whole-host and audio-device deadlines remain unverified. [Test procedure](SDK_ADOPTION.md#compare-actual-processor-spans-during-daw-playback)

<a id="float32の書き出しをpcm24の検査音声と照合"></a>
## Checking Float32 exports against PCM24 test audio

The common reopen checker compared 44.1 kHz WAVs before and after reopening from the Studio Pro direct-import VST3 path and the Transit CLAP path through the MIDI bridge. It compares onset positions and sample values when the Float32 values can be represented exactly as PCM24. All 196,000 stereo frames matched after conversion. The Studio Pro test session offered only 44.1 kHz, so a direct-import VST3 comparison at 48 kHz is still unverified. [Replay command](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="2つ目のdawでは最初のvst3発音がフレーム0"></a>
## The second DAW places the first VST3 onset at frame 0

On Windows x64, we assigned VST3 test instruments to the two imported tracks in Fender Studio Pro 8.0.0.110141. The initial 44.1 kHz export and the export after reopening in the same process matched byte for byte across 196,000 stereo Float32 frames. Both initial pulses landed at frame 0 and all 16 notes agreed with the onset positions computed from the notation MIDI. The note data remained byte-identical to the data before assigning the instruments. [VST3 measurement instructions](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3の先頭発音差をホスト入力で確認"></a>
## Locate the initial VST3 onset difference at the host input

We captured the events that Transit 0.7.6 sent to the VST3 test instruments. On both channels, the first Note On arrived at offset 1 of the block at project frame 0. The positions of all 16 notes received by the instruments matched the PCM. The result held for both the first save and the reopened project, and tracing did not change the PCM. [VST3 input trace](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="vst3検査音源を追加し先頭の1フレーム差を測定"></a>
## Add VST3 test instruments and measure a one-frame difference at the start

We built separate left and right VST3 test instruments on Windows x64. The reference host verified onsets at the start and within a block at 44.1 and 48 kHz. In Transit 0.7.6, the VST3 renders of the same directly imported project delayed only the first onset on each track by one frame compared with CLAP. The other 14 onsets and the PCM from frame 2 matched. The difference persisted after reopening the project and failed exact onset verification. [Test instruments and results](../examples/sdk/musicxml-playback/README.md#measure-onsets-with-a-vst3-test-instrument)

<a id="dawprojectの直接取り込み後に音声を照合"></a>
## Verify audio after direct DAWproject import

In Transit 0.7.6 on Windows x64, we assigned test CLAP instruments to the two directly imported tracks. The 16 notes and all 213,333 stereo PCM24 frames at 48 kHz matched on initial native save and after reopening in a separate process. All onsets agreed with the notation app's MIDI. The verifier rejected a WAV delayed by one frame. [Direct import and audio verification scope](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="dawprojectの再読込記録を再照合できるようにした"></a>
## Replay of DAWproject reopen observations

The comparison converted observations from the two DAWs exactly from 480 and 960 PPQ and checked them against the preview and independent MIDI. After moving the adoption matrix, verification passed for 78 files. It rejected a changed release position on the final cello note even after refreshing the file hashes in the inventory. Each DAW is required for new observations. Retained observations can be checked without starting the DAWs. [Replay instructions](../examples/sdk/musicxml-playback/README.md#replay-saved-observations)

<a id="同じdawprojectを2つのdawで保存再読込"></a>
## Save and reopen the same DAWproject in two DAWs

On Windows x64, Fender Studio Pro 8.0.0.110141 opened the exact DAWproject bytes used in Transit 0.7.6. It saved a native file, closed it, reopened it in the same process and saved a second copy. Both DAWs agreed on all 16 pitches, starts, ends and velocities on the two tracks, as well as 108 BPM and 1/4 meter, on initial save and after reopening. The notation application's MIDI agreed on pitches and onsets. The comparison detected a changed final cello pitch in a copy of the observation. Instruments were unassigned and audio rendering was unmeasured. [DAWproject handoff steps](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="反復後の2トラックをdawprojectで引き継ぐ"></a>
## Hand off two expanded repeat tracks in DAWproject

The reference expanded a finite Visit plan into two beat-timed DAWproject MIDI clips. Transit 0.7.6 on Windows x64 imported the file and reopened a native save in a separate process. All 16 pitches and onset and release positions matched, with 108 BPM and 1/4 meter. The preview lists omissions before export. The exporter rejects an altered preview or attempts to overwrite an existing output. [DAWproject handoff steps](../examples/sdk/musicxml-playback/README.md#notation-dawproject-handoff)

<a id="441-khzの反復レンダーと2レートの証拠を検証"></a>
## Verify 44.1 kHz repeat renders and retain evidence for both rates

On Windows x64, REAPER 7.86 and Transit 0.7.6 saved the same 16 notes. All 196,000 PCM frames matched across four 44.1 kHz captures before and after reopen. The original 48 kHz report replayed byte for byte. A capture from the other rate submitted as 44.1 kHz was rejected. The adoption matrix retains the native projects, note data and WAVs for both rates and replays them without starting a DAW. [Capture verification steps](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2つのdawで反復のノートとレンダーを照合"></a>
## Compare repeat notes and renders in two DAWs

Transit 0.7.6 on Windows x64 imported 16 notes resolved from the same OSTFP and reopened the saved session in a separate process. All 213,333 PCM frames matched across the four 48 kHz offline renders, including the two REAPER 7.86 captures. The comparison rejected the control with mixed left and right outputs. The verifier now accepts captures from both DAWs. [Capture verification steps](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="複数パートの反復をdawの保存再読込で照合"></a>
## Verify multipart repeats after a DAW save and reopen

REAPER 7.86 on Windows x64 received the resolved OSTFP repeat notes on two tracks. After reopening in a separate process, the pitches and onset and release ticks of all 16 notes still matched. The 48 kHz test audio matched across all 213,333 PCM frames. Changing the final cello note in the control case caused the saved note and audio render checks to fail independently. [Capture verification steps](../examples/sdk/musicxml-playback/README.md#notation-daw-playback)

<a id="2パートの反復を楽譜アプリのmidiと照合"></a>
## Compare two-part repeats with a notation application's MIDI

The MuseScore Studio 4.7.8 export matched both SDKs' repeat plan for the onset ticks and pitches of all 16 piano and cello notes. Removing the cello's repeat markers or moving its repeat start one measure earlier caused both SDKs to report a mismatch in P2. The tests retain the original export and the measured values. [Two-part test fixtures](../examples/sdk/musicxml-playback/README.md#notation-multipart-export)

<a id="楽譜アプリが書き出したmusicxmlで変換を検証"></a>
## Verify conversion with MusicXML from a notation application

On Windows x64, MuseScore Studio 4.7.8 exported the test score. Python and Node.js checked the original and confirmed 108 BPM and eight measure visits. Both report the metronome placement and the formatting of the two endings, and create no candidate until those omissions are approved. The original export is included in the test fixtures. [Original export and reproduction steps](../examples/sdk/musicxml-playback/README.md#notation-app-export)

<a id="標準のmusicxml宣言付きでテンポと反復を取り込む"></a>
## Import tempo and repeats with the standard MusicXML declaration

The development Python and Node.js builds skip the standard MusicXML 4.0 Partwise declaration when importing tempo and repeats. Both forms produce the same data, and previews hash the complete original. Applying after removing the declaration, substituting an external DTD, or defining custom entities is rejected. Comparison with files exported by a notation application remains to be tested. [Input requirements and reproduction steps](../examples/sdk/musicxml-playback/README.md)

<a id="実装プロファイルの申告と音源の測定結果を照合"></a>
## The query now returns the operation in an Implementation Profile offer and the observation from the adoption matrix in the same JSON. The example declares independent DAW UMP delivery, and its linked capture still records no UMP delivery. The fallback example links a verified observation. A sibling operation in the same report and a stale digest were both prevented from linking.

Compare Implementation Profile declarations with instrument observations

<a id="音源の対応状況を操作別の証跡から照会"></a>
## The query now reports SDK MIDI 1.0 message preparation, MPE delivery, MIDI 2.0 file reopening and callback delivery, and retained audio separately. After relocating the combined Windows x64 matrix, 148 files were verified. Changing the independent UMP non-delivery report to success was rejected even after rebuilding the inventory.

Query scoped instrument adoption evidence by operation

<a id="2つのdawでライブ代替音声の収録を照合"></a>
## Compare live fallback captures from two DAWs

The CLAP fixture used the same preset state and PCM in Transit 0.7.6's null audio live engine. It recorded 60 callbacks at 48 kHz. All three captures, including restoration, fresh-process reopen and withheld restoration, matched the corresponding REAPER Float32 capture byte for byte. The acceptance matrix retains all six captures and the checked OSTFP and replays the checks without either DAW.

<a id="独立dawのライブ再生で代替pcmから音源へ復帰"></a>
## REAPER 7.86 on Windows x64 ran the CLAP fixture that preloaded the verified state and PCM through WASAPI. The run captured 214 callbacks with a reported block size of 144 frames and split blocks at two boundaries. It emitted retained PCM, silence and then the restored native instrument. Float32 captures were identical after reopening. The withheld-restoration control remained silent in the final cycle, and the checker rejected a nonzero sample injected into the stale cycle.

Restore the native instrument from retained PCM during independent DAW playback

<a id="同じ代替pcmで参照ホストのコールバック切り替えを検証"></a>
## Check reference callback switching with the same retained PCM

The reference host preloaded checked instrument state and PCM from the OSTFP. On Windows x64, the CLAP callback reproduced the PCM exactly while preparation was delayed, emitted silence for stale preparation and PCM, and restored the native sound within one PCM24 code. Across 185 callbacks with 257- and 509-frame partitions, the shared Debug CRT and process I/O probes observed zero operations. Independent DAW live switching remains unverified.

<a id="代替音声の引き継ぎを2つのsdkで再検証"></a>
## Reverify the retained audio handoff with two SDK bindings

JavaScript SDK 1.0 verified the original preset map and the audition Score, then reproduced the Python-staged OSTFP freeze byte for byte. PCM captured before and after reopening the DAW without the instrument matched the asset bound in the OSTFP. The matrix retained the captures and verified 98 files after relocation. A one-byte change in the reopened PCM was rejected even after the inventory was rebuilt.

<a id="音源がないdawに検証済みの代替音声を引き継ぐ"></a>
## Staged the audition verified in two hosts as a draft OSTFP freeze bound to the source Visit and preset state. Missing or changed WAV bytes, changed state and an unreviewed receipt were refused. Transit 0.7.6 on Windows x64 imported the WAV with the instrument unavailable and reproduced all 10240 PCM24 frames before and after saving and reopening. Unfreeze preserved the original instrument state and the WAV.

The audition verified in two hosts was saved as a draft OSTFP freeze bound to the source Visit and preset state. The check rejected missing or changed WAV bytes, changed state and an unapproved receipt. Transit 0.7.6 on Windows x64 imported the WAV with the instrument unavailable. All 10240 frames of PCM24 matched the original before and after save and reopen. Unfreezing preserved the original preset state and the WAV.

<a id="2つのdawで同じ音色状態と書き出しを照合"></a>
## Compare the same preset state and audio in two DAWs

An external projection applied the same CLAP state in Transit 0.7.6 on Windows x64. The 12 state bytes matched after reopening and after resaving without the instrument. Transit rendered the same acceptance note as REAPER 7.86. Both DAWs reproduced their own PCM exactly after reopening. The renders differed between hosts by at most one PCM24 code, and both missing-instrument captures were silent. The acceptance matrix can replay both sets.

<a id="dawで音色マップの保存前と再読込後のpcmを照合"></a>
## Compare DAW PCM before and after reopening the mapped preset

On Windows x64, REAPER 7.86 rendered a single note with the externally projected gain-0.5 state. The 48 kHz stereo PCM was identical before and after reopening. Onset, release and gain ratio matched within one PCM24 code, and the unavailable-instrument control was silent throughout. The acceptance matrix can retain and replay all four WAVs without loading the instrument. Automatic DAW import and real-time delivery remain unverified.

<a id="音色マップを独立照合し参照音源で試聴"></a>
## Independently verify preset maps and audition them through reference instruments

The existing MIDI Entry test now regenerates the preset maps, OSTFP files, receipts and external SoundFont. On Windows x64 the Python and JavaScript SDK 1.0 bindings matched both maps. The CLAP reference host restored gain 0.5 and FluidSynth 2.6.3 reproduced the existing Float32 PCM hash. The stale receipt and missing asset were rejected before the receiver loaded. DAW application and delivery remain unverified.

The acceptance matrix now includes the audition results. Verification checked 83 files after relocation and rejected a one-byte change to the external instrument PCM even after the inventory was rebuilt. Saved evidence can be checked without the instruments.

A separate probe projected the checked 12 bytes of CLAP state into a REAPER 7.86 test project. Reopening reported gain 0.5 and saving again preserved the exact state bytes. The empty CLAP search path kept the instrument unavailable while its state remained in the saved project. Automatic map import and DAW audio output remain unverified.

<a id="音色の割り当てを共有する草案と事前検査"></a>
## Draft a shared instrument preset map and preflight

The JSON draft binds the same Program Change to OSTFP-bound native state or a Bank and Program in an authorized external sound bank. SDK 1.0 on Windows verified both bindings and rejected stale Score and state, missing assets and an unoffered renderer. The engine checks state application and playback separately.

<a id="独立dawのmidi-20保存試験を受入マトリクスに保持"></a>
## Retain the independent DAW's MIDI 2.0 save trial in the adoption matrix

The source clip, before-save and reopened exports, native files and retargeted pressure control can now be retained together. Replay compares performance before and after reopen and recomputes the conversion changes relative to the source. The control may differ only in the note address.

<a id="独立dawの保存再読込とmidi-20変換の損失を照合"></a>
## Compare independent DAW reopen and MIDI 2.0 conversion losses

MultitrackStudio Lite 11.4.2 imported the corrected 120 BPM clip. A new process reopened a relocated copy of the saved project and MIDI. The before-save and reopened exports had the same channel-voice sequence. The group, Note On pitch attributes, some event times and the clip end differed from the source. The checker rejected a control that changed only the reopened pressure address. CLAP delivery remains a separate test.

<a id="独立dawの読み込みでmidi-20クリップのテンポ誤りを検出"></a>
## Independent DAW import exposed a MIDI 2.0 clip tempo error

MultitrackStudio Lite 11.4.2 imported the old audition at 1,200 BPM and retained that tempo on export. After correcting Set Tempo in the writer, a JZZ save preserved 120 BPM and seven UMPs. Early captures can still be replayed as evidence of delivery at explicit frame positions. The independent DAW's CLAP check awaits write access to the common plug-in directory.

<a id="保存したプロジェクト内のmidi-20クリップを照合"></a>
## Verify a MIDI 2.0 clip inside a saved project

The checker reads UMPs and timing from a clip inside a ZIP project and tests those independently of byte equality. On Windows, UAPMD 0.7.0 displayed help and reported a missing project. Both the published sample and the no-plugin control timed out before logging that loading had started. The checker matched all seven UMPs stored in the control ZIP. Host delivery was not observed.

<a id="midi-20の配送成功と未配送を保存済みの収録から再判定"></a>
## Recheck successful and absent MIDI 2.0 delivery using saved captures

The same acceptance matrix can now retain two reference-host captures and captures from an independent DAW before save and after reopen. It matches seven UMPs, timing and PCM in the reference case and checks the lack of a MIDI 2.0 declaration and UMP delivery in the independent case. It also verifies hashes for the saved project and PCM. The candidate independent host UAPMD 0.7.0 timed out at startup and during offline rendering on Windows. UMP delivery was unobserved.

<a id="設定外midiとプレッシャー誤配送の証跡を再検証"></a>
## Replay the evidence for unassigned MIDI and misaddressed pressure

One evidence bundle now verifies the saved and reopened note positions, the unassigned channel's note and release, and the configured MPE signal. The rejection changes only the pressure address and shares the original PCM. Matrix verification recomputes the accepted result and the refusal from the retained data.

<a id="設定外のmidiがclapの音声処理を止めないことを確認"></a>
## Verify that out-of-route MIDI leaves CLAP audio processing intact

Unassigned MIDI channels no longer consume the note-processing allowance. In REAPER a sent note on channel 9 appeared in both the before and reopened traces, and the two MPE members matched the reference PCM with zero error. The reference host then interleaved 257 unassigned messages while the notes sounded and matched the PCM. The independent Windows CLAP validator reported 33 passes, zero failures and 11 skips.

<a id="同じclap音源でmidi-20とmpeの経路を照合"></a>
## Check MIDI 2.0 and MPE routes on the same CLAP instrument

A new reference instrument declares MIDI 2.0 and raw MIDI. REAPER 7.86 delivered seven messages through the configured MPE route. All 8,000 stereo frames matched the C ABI reference with zero error before native save and after reopening in a fresh process. The same module matched seven UMPs and the reference PCM in the MIDI 2.0 reference host. A callback containing both encodings was refused and preserved the existing output.

<a id="独立dawのmidi-20宣言と配送を分けて確認"></a>
## Check the independent DAW's MIDI 2.0 declaration and delivery separately

REAPER 7.86 on Windows x64 loaded the MIDI 2.0-only CLAP instrument; the project was reopened in another process. The MIDI file control preserved the two note positions. The host declared CLAP notes and MIDI 1.0, and no UMP arrived over 426 and 450 callbacks respectively. The checker diagnoses advertised support and actual delivery separately.

<a id="再読込したmidi-20クリップをclap音源に送る"></a>
## Send a reopened MIDI 2.0 clip to a CLAP instrument

The reference host delivered seven UMPs from an externally resaved clip to a CLAP MIDI 2.0 note port. One block and 509-frame partitions at 48 kHz produced identical PCM. The standalone receiver agreed byte for byte after applying the output gain. With the shared Windows Debug CRT, calibration detected allocation, freeing and synchronous reading. Across 17 processing callbacks, the observed heap operations and process I/O were zero.

<a id="midi-20クリップの外部保存と再読込を照合"></a>
## Verify MIDI 2.0 clip save and reopen in an external implementation

The same two notes were exported as a MIDI 2.0 Clip File, saved by another implementation, and reopened in a separate process. All seven packets and the entire file matched byte for byte. The offline receiver produced identical PCM. The external library could read a pressure packet deliberately addressed to the other sounding note. The checker refused it before playback at frame 3600.

<a id="同じ2音の演奏表現をmidi-20の独立受信機で照合"></a>
## Verify the same two notes and their expression with the standalone MIDI 2.0 receiver

The MIDI 2.0 audition used the same Core fixture, 48 kHz timeline, gates and pressure timing as the MPE check. The Windows x64 C++ receiver played seven UMP packets. The 8,000 PCM frames matched an independent reference within about 1.02e-7. Reopening the OSTFP preserved the exact Score bytes, packets and PCM. Missing Per-Note Management was refused before output. Sending pressure to the other active note caused a difference at frame 3601.

<a id="同音高の2音をmpeで送り保存前後の表現を照合"></a>
## Verify expression on two same-pitch MPE notes before and after reopening

The same two notes used separate MPE member channels. REAPER delivered seven messages, including pressure for the first note, at the expected positions before saving and after reopening in a fresh process. The 8,000 stereo PCM frames matched the reference with zero error and matched each other byte for byte. The checker refused a capture with pressure moved to the second channel and reports the native CLAP refusal in the same report.

The adoption matrix can now retain the capture and recompute the recorded decision from the original events and PCM. Replay runs without launching the DAW or plug-in.

<a id="保存ノートclapの宛先再読込後の音声を個別に照合"></a>
## Check saved notes, CLAP addresses and audio after reopen separately

With two overlapping notes at one pitch and channel in REAPER, the saved-note observation moved the second end from 7200 to 4800. The split-channel control matched both gates and the gate-only PCM. Both captures lacked distinct CLAP note IDs and addressed pressure, so the addressed-expression check refused them. The before and reopened observations matched.

<a id="2つの独立dawの単体ostfp書き出しを照合"></a>
## Compare standalone OSTFP exports from two independent DAWs

REAPER and Transit applied the same Tool proposal, saved and reopened, then verified one Undo. Both exported byte-identical OSTFPs. REAPER recorded the Undo and Redo heads while Transit recorded its Undo lists. The matrix replays each capture and compares the common edit and export.

<a id="独立dawの保存とostfp書き出しを受入マトリクスで再検証"></a>
## Replay independent DAW saves and OSTFP exports in the acceptance matrix

The evidence combines Transit save, reopen and Undo observations with a separate OSTFP export. Moving the files to another directory reproduced the byte-identical export and both refusals. Changing a refusal reason and rebuilding the file inventory still failed replay.

<a id="独立dawの保存状態を確認してからostfpを書き出す"></a>
## Check the independent DAW save before exporting a separate OSTFP

An edited Transit project was opened in a separate process. After checking the saved file and observed notes, the exported OSTFP matched the staged candidate byte for byte. A competing edit changed the notes and was refused. Saving after Undo restored the same notes but changed the native file identity, which also refused the export.

<a id="保存したclap収録をプロジェクトの事前検査に接続"></a>
## Use retained CLAP captures in project preflight

The preflight replayed four captures for the matching fixed stereo graph and sample rate. Missing required evidence calls for a check. A rate mismatch or a modified result is refused with a diagnostic. Replay and the target host's real-time assessment each have their own result.

<a id="実dawの収録を元のバイナリなしで再検証"></a>
## Replay DAW captures without their original binaries

Timeline, seek, loop and bypass recordings became separate SDK acceptance cases. All four Windows captures reproduced their original conclusions without launching the DAWs or plug-ins. A bypass conclusion altered in the inventory still failed when recomputed from the signal.

<a id="実dawのバイパス出力と解除後の履歴を照合"></a>
## Verify actual DAW bypass output and resumed DSP history

A unity CLAP tap after Basic Graph measured dry PCM during host bypass and wet PCM after re-enabling it. REAPER matched the reset reference and Transit matched the suspended-history reference exactly. The search bounds and observed switch frames were recorded separately.

<a id="ループ折り返しの短いブロックとdsp履歴を実dawで照合"></a>
## Verify short blocks and DSP history at loop boundaries in actual DAWs

At 48 kHz, REAPER and Transit split their blocks at each loop wrap and retained DSP history. The signal matched the reference across three wraps. The Basic Graph reference processes short blocks within its prepared maximum and reports how many are below the host's advertised minimum.

<a id="シーク境界のリセットとdsp履歴を実dawで照合"></a>
## Compare seek resets and DSP history in actual DAWs

The same CLAP plug-in ran in REAPER and Transit on Windows x64 and playback jumped to frame 64,800. REAPER reset at the boundary and Transit kept four frames of history. Both matched the corresponding reference exactly. Requiring a reset refused the Transit trace with the boundary frame in the diagnostic.

<a id="portable-dspの出力位置を実dawの再生時刻で照合"></a>
## Verify Portable DSP output placement against DAW playback time

REAPER and Transit supplied CLAP playback time to locate project frame zero. The fixed graph matched the 96,000 stereo reference frames exactly at that position. The placement check rejected captures with discontinuous clocks or incomplete fixture coverage.

The Windows reference host ran 512 consecutive 144-frame calls per rate at 44.1 and 48 kHz with tracing enabled. The 1,038 calls, including the staging calls, showed no shared-CRT heap operations or process I/O increase.

<a id="portable-dsp基本グラフを独立した2つのdawで検証"></a>
## Verify the Portable DSP basic graph in two independent DAWs

The same CLAP module ran at 48 kHz in REAPER 7.86 and Transit 0.7.6 on Windows x64. The gain, filter and delay output at the plug-in tap matched the reference across 96,000 stereo frames. All 1,487 calls completed within their block periods at three block sizes. In a separate reference host, 14 calls at 44.1 and 48 kHz showed no shared-CRT allocation or free and no process I/O increase. Allocation and I/O in actual DAWs and verification on other operating systems are pending.

<a id="ostfp受入試験の結果をos間で比較"></a>
## Compare OSTFP acceptance results across operating systems

Captures now record the environment and SDK versions. The comparator checks the Manifest contents and member bytes across operating systems. A test control with different ZIP headers passed, and a capture with a substituted OSTFP was rejected. Windows execution was verified, and the CI configuration now compares Linux and macOS as well.

<a id="windows全体試験でtoolsの実行時間を調整"></a>
## Adjust Tools execution time in the Windows adoption run

The new OSTFP acceptance item passed the first Windows matrix run. The existing Tools check exceeded the overall limit, so it can now run two isolated cases at a time and report progress. The timeout for individual host invocations is unchanged.

<a id="dawを使わずにostfpの編集と保存を受入試験"></a>
## Run OSTFP edit and save acceptance without a DAW

A new acceptance run builds the input OSTFP and test Tool and checks matching edits in Python and JavaScript. The embedded mode verifies reopen and Undo, and the standalone mode preserves the source file and any existing output. The run includes refusals for an incompatible mode, profile or revision.

<a id="ostfpの保存経路をimplementation-profileで照合"></a>
## Check OSTFP save modes using the Implementation Profile

The host-owned edit and standalone export have distinct bounded offers. The Python and JavaScript SDKs returned matching findings. A mismatched save mode or byte limit refused Tool startup. A profile changed after staging refused Apply.

<a id="ostfpのプレビューを適用直前のホスト状態と照合"></a>
## Check an OSTFP preview against the host state at Apply

The preview binds the host project ID, revision, selected notes, and the source and candidate OSTFP. Apply rechecks the capabilities for the same save mode. A change to the revision, notes, archive or capabilities can cause the old proposal to be refused.

<a id="ostfpの保存方法をtool起動前に判定"></a>
## Check the OSTFP save mode before starting a Tool

The adapter checked capabilities for joint Undo of the native notes and embedded OSTFP separately from standalone OSTFP export. It refused to start the Tool when any required capability was absent and kept the requested mode. Export could require the selected mode and candidate digest to match the preflight.

<a id="別のdawでostfpを引き継ぎ追加編集を書き出す"></a>
## Hand off OSTFP to a second DAW and export a further edit

The Transit-side adapter read the OSTFP exported from the REAPER test and recovered the saved Tool reference to obtain a proposal to change velocity from 90 to 80. The experiment checked native save, reopen and Undo and exported the edited OSTFP to a new file. Transit dropped an unrecognized project field on save, so this path kept the OSTFP as a standalone file.

<a id="dawプロジェクトに埋め込んだostfpをノートと一緒にundo"></a>
## Undo the embedded OSTFP alongside notes in a DAW project

A Windows x64 DAW restored the notes and embedded OSTFP in one Undo. Separate processes reopened the edited and undone projects and checked both the notes and the archive. A change to the embedded OSTFP alone caused the old proposal to be rejected, preserving the newer archive.

<a id="javascriptとpythonで同じostfp編集を照合"></a>
## Compare the same OSTFP edit in JavaScript and Python

Both SDKs processed the same velocity proposal. The Manifest contents and the bytes of the Score, Production, Tool reference, WAV and attachment matched. A Python reference host saved the JavaScript candidate and reopened it in a fresh process. Undo restored the original. Refusal of a stale Undo preserved the newer edit.

<a id="tool参照を保ったostfpを保存再読込undo"></a>
## Save, reopen and undo an OSTFP with its Tool reference

A velocity edit staged a new OSTFP, retaining the draft Tool reference and WAV. The reference host saved the change and a fresh process reopened it. Undo restored the original archive byte for byte. A newer saved edit was preserved when the older Undo was refused.

<a id="tool参照をostfpで別のdawへ引き継ぐ"></a>
## Hand off a Tool reference to another DAW in OSTFP

An optional OSTFP metadata member carried a Tool reference read from REAPER. The Transit adapter checked the project ID and instance, discovered a compatible Tool and verified native edit, save, reopen and one Undo. If no compatible version was present, it refused to start the Tool and preserved the reference, audio and original OSTFP.

<a id="移動したdawプロジェクトからtool参照を再読込"></a>
## Reload the Tool reference from a relocated DAW project

A REAPER 7.86 project saved the portable Tool reference. A fresh process opened a copy in another directory, discovered the Tool in the destination search roots and verified Apply, reopen and Undo. Opening without local approval preserved the reference, notes and Undo history and did not start the Tool.

<a id="発見したostf-toolの提案を独立dawに適用"></a>
## Apply an installed OSTF Tool proposal in an independent DAW

From a native selection in Transit 0.7.6, the adapter compared three descriptors and connected to the approved Tool over standard I/O. The proposal changed velocity from 100 to 90, persisted across reopen and was restored with one Undo. A change to the Tool package bytes required renewed approval before launch and preserved the notes and Undo history.

<a id="実vst3から提案を取得してグループ付きクリップを分割"></a>
## Split a grouped clip using a live VST3 proposal

The REAPER editing script recorded the selected notes, group references and project change counter, then obtained an Editing Profile split from a VST3 loader in a separate process. It rechecked the selection before writing the notes. Save and reopen and a single Undo preserved the group references.

<a id="グループに属するクリップを同じidのまま分割"></a>
## Split a grouped clip while retaining its ID

REAPER 7.86 on Windows x64 preserved the audio peer, both IDs and the group when splitting notes in the MIDI clip. The state was verified on reopen in another process. One Undo in the editing session restored the original notes. A change to the group alone after preview blocked Apply even when the notes matched.

<a id="依存するクリップの置き換えを適用前に拒否"></a>
## Refuse replacement of a dependent clip before Apply

Pasting over a grouped clip in Transit 0.7.6 left the new clip outside the group. The reference preflight refused three cases: a known group, unavailable dependency coverage and a group added after preview. The clips and Undo history immediately before Apply were preserved.

<a id="2つ目のdawでノート分割を1回のundoで復元"></a>
## Restore a note split in a second DAW with one Undo

Transit 0.7.6 on Windows x64 pasted a clip prepared from the same OSTF Tools split proposal onto the target track in a single action. The split notes survived a fresh-process reopen. One Undo in the editing session restored the original clip ID and notes. The position and decoded samples of a separate 48 kHz WAV were checked.

<a id="実vst3のノート分割提案で音声付きostfpを編集"></a>
## Edit an OSTFP with audio using a live VST3 split proposal

The Windows C++ reference loader obtained a split proposal from an Editing Profile VST3. The Python reference host committed to SQLite, read the split score after reconnecting and restored the original OSTFP with one Undo. A competing WAV save was preserved. The VST3 and standard I/O reference Tools produced the same split.

<a id="素材を含むostfpでノート分割を検証"></a>
## Verify note splitting in an OSTFP with media

Saving and reopening an OSTFP split preserved the bundled WAV, attachment and audio placement. Undo restored the original ZIP byte for byte. When only the WAV changed after preview, saving was refused. The same proposal was bridged into REAPER 7.86 on Windows x64. The audio clip stayed in place before and after Apply, on reopen in a fresh process and after Undo.

<a id="独立dawでノート分割を保存再読込undo"></a>
## Save, reopen and undo a split in an independent DAW

REAPER 7.86 on Windows x64 saved two strokes and a 480-tick gap from an OSTF Tools split proposal. Another process reopened the same notes and one Undo restored the original. Refusal preserved a competing edit. Separate commands in Transit 0.7.6 reached the same result but required two Undo steps. This exercise bridges Core to the native host.

<a id="ostf-toolsの保存undo発見を受入証拠から再検証"></a>
## Replay OSTF Tools Save, Undo and discovery evidence

The acceptance matrix can revalidate editing, reopen and Undo from two reference hosts, including companion document conflicts and Tool discovery and initialization. It reads the saved inputs and outputs and compares the verification result with the recorded summary. No host or Tool is started for the replay.

<a id="受入証拠からostfp引き継ぎとレンダーを再検証"></a>
## Replay OSTFP handoff and rendering from saved acceptance evidence

Matrix verification now reruns the checks with the saved OSTFP, audio and presets. When retained renders are present, it reruns the graph and checks delay compensation, tempo boundaries, media offsets and the one-tick refusal. Verification accepts an installed JavaScript SDK. Older matrices can replay the cases they recorded.

<a id="auv3で外部wavとプリセットを照合する試験を追加"></a>
## Add an AUv3 external WAV and preset verification

The macOS job now feeds the declared range of an external OSTFP WAV and reloads the authorized preset in another process. Windows test doubles checked valid data, a one-frame shift, a non-gain change and substitutions of media or probe. Building the AUv3 probe and measuring the new route await the macOS run.

<a id="vst3プリセットと外部wavを別のdawで再読込"></a>
## Reopen a VST3 preset and external WAV in a second DAW

Transit 0.7.6 on Windows x64 verified the VST3 preset class and component state and saved them with the external WAV. After reopen in a new process, both gain settings retained matching state and all 24500 left-channel samples. The right was silent. A mismatched class, different saved state and right-channel leakage were refused. The host imported DAWproject and a reference adapter supplied the preset state to the native project.

<a id="外部wavとclapプリセットを同じdawプロジェクトで再読込"></a>
## Reopen external WAV and CLAP preset in one DAW project

Windows x64 REAPER 7.86 saved and reopened the external WAV placement with reference CLAP gain states of 0.5 and 1.0. State bytes and PCM matched. Bypassing the half-gain effect kept its state and returned unity PCM. Host Undo restored the original PCM. A verified preset with bytes different from the bound state was refused. The DAW received a projected project.

<a id="照合済み外部wavの配置を独立dawで検証"></a>
## Verify placement of authorized external WAV in an independent DAW

At 48 kHz, external WAV frames 17 through 12016 were placed at song frames 12000 through 23999. Two renders after opening the saved project in Windows x64 REAPER 7.86 produced identical PCM including the adjacent silence. The one-frame shift control was refused at frame 12000. The preset digest also matched. Loading it in a plug-in and direct OSTFP import remain separate.

<a id="ostfpの複数の必須外部素材を一度に照合"></a>
## Verify several required OSTFP external assets in one operation

The reference example now accepts a required preset and a required WAV together. On Windows x64 it checked matching assets, a missing or substituted WAV, a local read failure, a duplicate ID and a stale archive selection. Python and JavaScript preflight agreed and preserved the OSTFP and supplied files. The cross-OS comparison can include this result. This capture ran on Windows.

<a id="実際にロードできる対照dllでabiと能力照会を検証"></a>
## Verify ABI and capability inquiry with loadable control DLLs

Windows x64 separately refused ABI 0, ABI 2, a missing capability declaration, a missing function export and a duplicate capability ID. OSTFP preflight blocked only the native real-time path and preserved reading and offline status as well as the original archive hash. A historical ABI 1 client produced identical output with the original and current DLLs. Two C example tests and eleven Python tests passed. The macOS and Linux distribution jobs remain unverified.

<a id="auv3のテンポ境界とゲイン変化を照合する収録手順を追加"></a>
## Add a capture workflow for AUv3 gain at a tempo boundary

The existing AUv3 test can now save an OSTFP and two PCM captures for offline replay. The fixture changes to distinct gains at frames 511 and 512. The verifier rejected an identical one-frame delay in both captures. Five Windows tests passed with SDK 1.0.0, including output isolation and mocked reopening. The new native capture has yet to run on macOS.

<a id="別の独立dawでvst3のノートid欠落を確認"></a>
## Observe missing VST3 note IDs in a second independent DAW

The same matrix independently checked native IDs from the reference adapter's fixed schedule and channel-and-pitch fallback. It verified 81 files including both inputs. A control modified both PCM captures identically and still failed the calculated waveform check.

A reference adapter on an independent DAW clock delivered two notes of the same channel and pitch to VST3 as IDs 17 and 23. Volume affected only ID 17 and each note released independently. A fresh process reopened the project and matched the event sequence and every frame of the 10000-frame PCM capture. The result is scoped to the adapter's fixed schedule.

The acceptance matrix now records native IDs, channel-and-pitch fallback, overlap refusal and reopen separately. A matrix using live VST3 captures verified 74 evidence files. Replaying the retained inputs rejected a changed capability claim even after the file inventory was refreshed.

The optional mode identifies events without IDs by a unique channel and pitch. In an independent DAW, two same-pitch notes on separate channels sounded and released independently, with Poly Pressure applied only to the first. Overlap on one channel was refused. Each 10000-frame PCM capture matched its fresh reopen byte for byte.

The VST3 reference instrument now exposes a controller with no parameters and empty saved state, allowing a second DAW to save and reopen it. Split-channel gates persisted, but all five boundary events had unspecified note IDs in both runs. The receiver refused playback. A trace window can now exclude events after stop while rejecting disagreement between clocks inside the window.

<a id="独立dawの待機インスタンス切り替えを収録から再検証"></a>
## Replay a prepared instance switch captured in an independent DAW

A host-side MIDI stage preceded the instrument in an independent DAW. Filtering the old Note Off produced no receipt. In the control it arrived 976 frames after block start 8192. Both channels first differed at frame 9168. Each project reopened in a fresh process and reproduced its prior Float32 output byte for byte.

Live playback in an independent DAW delivered an old-generation Note Off at the frame-9168 switch. The filtered capture matched authorized OSTFP audio and the unfiltered control first differed on both channels at frame 9168. The optional CLAP fixture and replay instructions are now included.

The acceptance example replayed three retained independent DAW captures against authorized OSTFP audio, worker readiness and observed routes. All three passes matched in the 144- and 1024-frame cases. Only pass three was silent in the late control. The verifier rejected early route selection, a reported deadline overrun and missing silence frames. No new captures were recorded.

<a id="再生切り替え後に届いた古いnote-offを除外"></a>
## Reject a delayed Note Off after switching playback

In VST3 realtime process mode, PCM still matched across the switch to the standby instance. The stale-event control still changed PCM. Across 131 processor calls on Windows x64 with the Debug CRT, no CRT allocation, free or increment of process I/O counters was observed. Calibration detected allocations, frees and a synchronous read. The reference host drove the calls. Device deadlines require a separate test.

The VST3 test prepared 4000 frames of state in a second instance and switched its output at the boundary. Rejecting an old Note Off preserved both channels exactly and kept the scheduled releases. Relabeling the event with the current generation changed the first block on both channels. The Windows x64 reference host ran this test offline.

VST3 reused the common inbox for four seeks. Filtering stale Note Off and note expression yielded exact PCM in both channels against continuous playback. Removing the generation changed the first block in each control. The direct and loaded VST3 tests passed on Windows x64.

Immediately after switching to the prepared CLAP instance, an older Note Off arrived for the same route, channel and pitch. Filtering by generation gave an exact stereo PCM match against continuous playback, and the current Note Off released the note as scheduled. Removing the generation changed the waveform at the boundary. Three CLAP tests and OSTFP reopen through installed Python SDK 1.0.0 passed on Windows x64. DAW callback execution remains to be verified.

<a id="収録準備と再生指示を同期し取得遅延で欠落を再現"></a>
## Synchronize capture readiness and reproduce the gap with a read delay

Capture readiness and the play request were measured on the same QPC clock. With no injected delay, polling and event-driven capture matched the master for all three cycles. One delay of about 148 ms in the event-driven capture left the instrument and master unchanged while WASAPI had 5760 unobserved frames and differences in the next 64 received frames. Delaying capture reproduced the pattern in the fixture. The trigger of the previous spontaneous gap remains unknown.

<a id="wasapiの取得時刻を記録しイベント通知とポーリングを比較"></a>
## Compare WASAPI event notifications and polling with acquisition timestamps

The same 48 kHz loop was captured three times per wait mode. No packet-clock jump occurred inside the three-cycle comparison window, and every received PCM frame matched the master. One polling capture did not observe the first 1280 frames of the window. The previous mid-loop gap did not recur, so these runs do not establish a cause. New receipts retain acquisition time and older receipts remain verifiable.
