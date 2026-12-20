<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-019.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-019.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-019.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-019.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 1801–1900

<a id="24ビットwavのdcオフセットを除去する"></a>
## Remove DC offset from a 24-bit WAV

From develop 275e9e49. The standalone WAV tool keeps each PCM24 channel mean as a fraction and subtracts it. Windows CLI checked positive and negative midpoints, clipping at both endpoints, odd-byte mono, stereo across multiple blocks, empty input and existing output protection. An MCP input whose corrected mean was 0 gave the same output and measurements as CLI. Next was investigating WAVE_FORMAT_EXTENSIBLE PCM input and defining read conditions that distinguish container width from valid bits. Formal release remained on hold. [DC offset correction](../sdk/portable-dsp/README.md#center-a-wav-around-zero)

<a id="24ビットwavの極性を反転して飽和数を報告する"></a>
## Invert 24-bit WAV polarity and report saturation

From develop 3ccae5b1. The standalone WAV tool inverts polarity in all PCM24 channels or in one selected channel. Windows CLI checked negative endpoint saturation and its count, preservation of unselected channels, multiple blocks, two inversions without saturation and empty input. MCP inverted just the right channel. Mono conversion then showed a one-step residual due to saturation and cancellation of ordinary samples. Next was testing the rational mean, rounding and saturation when removing PCM24 DC offset. Formal release remained on hold. [Polarity inversion procedure](../sdk/portable-dsp/README.md#invert-the-polarity-of-a-wav)

<a id="24ビットの左右を平均してモノラルにする"></a>
## Average 24-bit stereo to mono

From develop 4ddbb716. The standalone WAV tool preserves PCM24 bit depth when converting to mono. Windows CLI checked left-right cancellation, positive and negative midpoints, full scale, empty input, processing block boundaries and rejection of mono input. MCP checked a 3-frame output and measured peak. Existing tests passed. Next was adding PCM24 polarity inversion and checking a single-channel inversion and saturation at the negative endpoint. Formal release remained on hold. [Mono conversion procedure](../sdk/portable-dsp/README.md#convert-a-stereo-wav-to-mono)

<a id="24ビットwavの前後をトリムして元の位置を記録する"></a>
## Trim the ends of a 24-bit WAV and record the source position

From develop c161949a. The standalone WAV tool trims PCM24 ends and returns the original start position and total frame count. Windows CLI checks covered dropping frames exactly at the ±1 threshold, odd-length mono, stereo block boundaries, silence within the range, and silent or empty input. MCP recorded source start frame 1 and passed the result into a later fade with the original bit depth. Next was averaging stereo PCM24 to mono, checking rounding at midpoints and cancellation. Formal release remained on hold. [Trim procedure](../sdk/portable-dsp/README.md#trim-quiet-audio-from-the-ends-of-a-wav)

<a id="24ビットwavにフェードをかける"></a>
## Apply fades to a 24-bit WAV

From develop 8e012b8c. Linear fading in the standalone WAV tool preserves PCM24 bit depth. Windows CLI checks covered odd-length mono, empty input, byte identity without fades and 8,194 frames of stereo. Both stereo fades crossed processing blocks, and all samples matched an independent calculation. MCP checked the measured peak and output schema, and the WAV matched CLI byte for byte. Next was trimming PCM24 ends and confirming that later fades can use the original source positions. Formal release remained on hold. [Fade procedure](../sdk/portable-dsp/README.md#fade-the-beginning-and-end-of-a-wav)

<a id="24ビットwavのピークを指定値にそろえる"></a>
## Normalize a 24-bit WAV to a specified peak

From develop de68e80f. The standalone WAV tool can normalize to a target peak while preserving PCM24 bit depth. Windows CLI tests checked the positive limit, negative full scale, silent or empty input and stereo with peaks across processing blocks. MCP verified the measured peak and clip count and matched CLI WAV output byte for byte. Next was using the same PCM24 output path for fades and checking range endpoints and block boundaries. Formal release remained on hold. [Normalization procedure](../sdk/portable-dsp/README.md#normalize-a-wav-to-a-target-peak)

<a id="24ビットwavのゲインを調整する"></a>
## Adjust gain in a 24-bit WAV

From develop c207b509. The standalone WAV tool applies fixed gain while preserving PCM24 bit depth. Windows CLI checks covered unity gain with byte identity, positive and negative rounding at half gain, clipping of 3 samples at double gain, muting, maximum float32 gain and stereo across multiple blocks. MCP results and WAV bytes matched CLI. Existing tests including PCM16 passed. Next was connecting target-peak normalization for PCM24 to the same gain operation. Formal release remained on hold. [Gain procedure](../sdk/portable-dsp/README.md#apply-gain-to-a-wav-file)

<a id="24ビットステレオwavを左右に分けて再結合する"></a>
## Split and rejoin a 24-bit stereo WAV

From develop 0eb0bac0. Channel selection and stereo joining in the standalone WAV tool support 3-byte PCM24. Splitting and rejoining matched the original WAV byte for byte with 4,103 frames and empty input in Windows CLI, and with an odd-length 3-frame example in MCP. CLI checks covered the output byte-rate limit and mixed bit depths. PCM16 analysis and processing regressions passed in CLI and MCP. Next was checking rounding, saturation and result reporting when applying gain while preserving PCM24 width. Formal release remained on hold. [Split and rejoin channels](../sdk/portable-dsp/README.md#split-and-rejoin-a-stereo-wav-with-mcp)

<a id="24ビットwavをサンプル値を保って連結する"></a>
## Join 24-bit WAVs while preserving sample values

From develop b8c58313. The standalone WAV tool appends matching PCM24 files in playback order. Windows CLI checks covered odd and even mono byte counts, stereo across multiple blocks and empty input. The two ranges extracted from the joined file matched both inputs byte for byte. Mixed bit depths were rejected before output in either order. MCP output schema and bytes were checked. Next was verifying PCM24 channel splitting and joining. Formal release remained on hold. [WAV joining procedure](../sdk/portable-dsp/README.md#append-one-wav-after-another)

<a id="24ビットwavの前後に無音を追加する"></a>
## Add silence to both ends of a 24-bit WAV

From develop ea1a79e0. The standalone WAV tool can add silence of a chosen length before and after PCM24 audio. Windows CLI checks covered odd-length mono, stereo with silence spanning multiple blocks, empty input and adding zero frames. Extracting the original range recovered the source WAV. Requests whose audio data fit but whose RIFF size exceeded the limit after padding were rejected. MCP output and re-extraction bytes matched expectations, and CLI and MCP regressions passed. Next was joining matching PCM24 files and checking each range against its source. Formal release remained on hold. [Add silence procedure](../sdk/portable-dsp/README.md#add-silence-to-the-ends-of-a-wav)

<a id="24ビットwavを逆再生用に書き出す"></a>
## Write a 24-bit WAV for reverse playback

From develop e866b1d8. The standalone WAV tool can reverse PCM24 frame order. The Windows CLI output for 3 mono frames, 8,201 stereo frames and empty input matched independent WAVs, and reversing twice restored the original bytes. MCP checks covered a 3-frame round trip and the output schema. Existing CLI and MCP tests passed. Next was adding silence to both ends of PCM24 and accounting for padding in the RIFF size limit and frame-width calculations. Formal release remained on hold. [Reverse playback export procedure](../sdk/portable-dsp/README.md#reverse-a-wav-in-time)

<a id="24ビットwavの指定区間を切り出す"></a>
## Extract a range from a 24-bit WAV

From develop 547da118. Standalone WAV extraction supports 3-byte PCM24. CLI, local JSON and MCP preserve sample values, bit depth, sample rate and channel order. Windows CLI tests covered odd-length mono data, empty ranges, stereo across multiple blocks, out-of-range requests and protection of existing files. MCP output passed schema checks and matched CLI WAV bytes. Existing PCM16 tests passed. Next was reversing PCM24 frames with the same output header and checking boundaries and padding. Formal release remained on hold. [Extraction procedure](../sdk/portable-dsp/README.md#extract-a-pcm-frame-range-to-a-new-wav)

<a id="独立wavツールで24ビットpcmを解析する"></a>
## Analyze 24-bit PCM with the standalone WAV tool

From develop 914d31db. CLI, local JSON and MCP can analyze 3-byte integer PCM in mono and stereo. Peak, RMS, DC offset, crest factor and stereo and Mid/Side measurements use 8,388,608 as full scale. Windows checks covered odd-sized mono data, reads crossing 4,096 frames, a one-step stereo difference, DC offset comparison with PCM16 and rejection of PCM24 output operations. Existing PCM16 tests passed. The next step for preserving PCM24 bytes in range extraction was reviewing output headers and odd-byte padding. Formal release remained on hold. [Analysis procedure](../sdk/portable-dsp/README.md#measure-peak-and-rms-in-a-wav-file)

<a id="通知待ちでも適用済みの結果を再取得する"></a>
## Retrieve an applied result while notification is pending

From develop 9fc65854. An authorized client can retrieve the committed result for the same request with `sync: pending` while the Project Sync notification is pending. Windows VST3 and CLAP reference tests checked no duplicate writes, rejection of changed payloads under the same ID and of retrieval from an old connection, deferral of new edits and Undo, and results after notification recovered. OSTFP, SQLite and Project Sync regressions passed. Next was verifying PCM24 reads and normalization in standalone WAV analysis. External transports were unverified. Formal release remained on hold. [Reproduce the check](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="プラグインの読み取り中に切断された操作を止める"></a>
## Stop an operation if the client disconnects during a plug-in read

From develop 668784a3. The shared reference host rechecks connection and authorization after reading plug-in state. A disconnect immediately after a Windows VST3 or CLAP read blocked catalog access, preview, commit, result retrieval and Undo. Native state, project revision and host Undo were checked on rejection. Existing OSTFP, SQLite and Project Sync tests passed. Next was checking how the common operation endpoint distinguishes a pending sync notification from an applied result. Independent DAWs and remote connections were unverified. Formal release remained on hold. [Reproduce the check](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="処理前後のクレストファクターを比較する"></a>
## Compare crest factor before and after processing

From develop df4faf1a. Crest factor can be compared for the same range and windows. In a real file, half gain preserved the ratio. Double gain clipped one sample and lowered it from about 1.8974 to 1.7888. The difference is null when either side is silent. CLI and local JSON results matched, and existing checks including MCP schema validation passed. Next was reviewing PCM24 support in the standalone WAV reader. Formal release remained on hold. [Comparison procedure](../sdk/portable-dsp/README.md#compare-crest-factor-before-and-after-processing)

<a id="独立portable-dspでwavのクレストファクターを測る"></a>
## Measure WAV crest factor with standalone Portable DSP

From develop d921f7f7. The peak-to-RMS ratio for each PCM16 WAV channel can be reported over a selection and per window. A five-frame stereo example gave √5 on the left and √(5/2) on the right. Checks covered silence, an empty selection and a short final window. CLI and MCP JSON matched, and existing CLI, local JSON and MCP tests passed. Next was comparing the ratio over identical windows before and after processing. Formal release remained on hold. [Portable DSP analysis guide](../sdk/portable-dsp/README.md#measure-per-channel-crest-factor)

<a id="カタログ差分の読込失敗から再取得する"></a>
## Retry a failed catalog delta read

From develop 5088a122. One native VST3 or CLAP catalog change was read before the other device’s read failed. The unavailable outcome yielded no partial results. A retry returned each missed update once. Changing the subscription during the second read yielded closed regardless of whether that read succeeded. OSTFP, SQLite, Undo and Project Sync regressions passed for both formats. Measuring WAV crest factor from peak and RMS in standalone Portable DSP was next. Formal release remained on hold. [Reproduce the retry](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="閲覧権限のあるカタログだけ差分を取得する"></a>
## Fetch catalog changes within read permissions

From develop 918873a2. Subscribed clients in the reference host can query catalog deltas. VST3 and CLAP renames were detected without advancing the Project Sync revision. The response excluded unauthorized entries. Tests covered refetch, subscription replacement, reconnect, removal of a readable target and disconnect in both directions. OSTFP, SQLite and Project Sync regressions passed for both formats. Next was testing read failures, subscription invalidation and retry during a delta query. Formal release remained on hold. [Reproduce the delta query](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="1つのプロジェクトで各デバイスのカタログ改訂を独立に扱う"></a>
## Keep device catalog revisions independent in one project

From develop ce5457ca. With dedicated VST3 and CLAP devices open together, a notification refreshed only its sender’s catalog. The host rejected that device’s stale proposal and accepted the other device’s previewed proposal. Apply advanced the shared project revision and blocked stale proposals. Undo restored both devices’ state bytes and preserved their separate catalog revisions. OSTFP, SQLite and Project Sync regression tests passed. Next was client detection of authorized catalog changes independently of project revisions. Formal release remained on hold. [Reproduce with test plug-ins](../examples/sdk/tools-editing/README.md#multi-metadata-rescan)

<a id="vst3のパラメーター名変更を共通カタログへ反映する"></a>
## Reflect VST3 parameter name changes in the common catalog

From develop 2cf5de8e, a dedicated VST3 test module notifies kParamTitlesChanged when restoring state. The host reads Recalled gain and advances the catalog revision by one, preserving the value and project revision. It refuses the old proposal and Undo of a fresh edit restores state bytes. The equivalent CLAP test, normal VST3 audio and OSTFP, SQLite and Project Sync for both formats passed. Next was checking that a notification from one device in a shared project cannot advance the other's catalog revision. Formal release stayed on hold. [VST3 reproduction steps](../examples/sdk/tools-editing/README.md#vst3-metadata-rescan)

<a id="clapのメタデータ通知でカタログ改訂を進める"></a>
## Advance catalog revision on CLAP metadata notifications

From develop e37949f5, a dedicated CLAP test plug-in changes the display name from Gain to Recalled gain on state restore and emits metadata and value notices together. The reference host advanced the catalog revision by one and both SDKs checked the changed name. Gain and project revision were preserved, and the old proposal was refused. A subsequent value notice left the catalog revision unchanged. A fresh edit and Undo verified the original state bytes. Eleven CLAP tests and VST3/CLAP save and sync regressions passed. Next was connecting VST3 title changes to the same catalog path. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#clap-metadata-rescan)

<a id="clapの状態復元で実機の値更新通知を受け取る"></a>
## Receive native value refresh notices when restoring CLAP state

From develop 560c7e79, the CLAP test host reports the count of native value rescans to the reference client. Each valid restore triggered one CLAP_PARAM_RESCAN_VALUES; corrupt state caused no notification or write. Restore to 25% retained catalog and project revisions, then the host rejected an old proposal and applied a fresh edit to 50%. Undo restored the 25% state bytes. Ten CLAP tests and VST3/CLAP save, SQLite and Project Sync checks passed. Next was verifying metadata notification and catalog revision through the same path. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#clap-value-rescan)

<a id="ローカルharmonyワーカーへ固定拍子を渡す"></a>
## Send fixed meter to a local Harmony worker

From develop f933dbf3, both SDKs' local worker examples can explicitly select protocol 2. A separate worker distinguished 3/4 and 6/8 bars of the same 2880 ticks and selected the progression accordingly. The old response version and mismatched meter and bar length were rejected. With the bundled worker, 6/8 Core hashes matched between protocol versions. Seven tests passed, including existing protocol 1. Next was checking catalog refresh notifications from real CLAP in the reference host. Formal release stayed on hold. [Local worker example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

<a id="harmony-providerへ固定拍子を渡す"></a>
## Pass fixed meter to a Harmony Provider

From develop aec96133, both SDKs pass fixed meter in HarmonyGenerationContext.meter, distinguishing equal-length 3/4 and 6/8. Older candidates without meter can be applied after checking against the original score; candidates specifying the wrong meter are rejected. There were 145 passing JavaScript tests, 116 Python tests and five existing local-worker tests. Regenerating four fixed 6/8 bars produced identical 5622-byte Core in both SDKs, matching the preceding result. Next was adding an explicit meter path for local workers. Formal release stayed on hold. [API reference](../sdk/API_REFERENCE.md)

<a id="固定68の4小節をコード生成から試聴までつなぐ"></a>
## Connect chord generation to audition in four fixed 6/8 bars

From develop 4a5ecddc, the existing composition examples in both SDKs use a fixed 6/8 template. With seed 4, each chord in C, Dm, F, C lasts 1440 Source Ticks. Both SDKs produced matching 5622-byte Core with eight lead notes, eight bass notes and 32 drum hits. Validator gave zero diagnostics. Standalone Portable DSP rendered 96 events to 288000 stereo frames at 48 kHz, with identical WAV bytes at 257 and 4096 frames per block. Seven generation and composition tests and six audition tests passed. Next was supplying meter so Harmony Providers can distinguish equal-length 3/4 and 6/8. Formal release stayed on hold. [Diagram and audition steps](../../../MUSIC_GENERATION_ENGINE.md)

<a id="固定68の2小節を独立portable-dspで試聴する"></a>
## Audition two fixed 6/8 bars with standalone Portable DSP

From develop e6b1798f, both SDKs' two-bar examples and the audition support fixed 6/8. The 3397-byte Core with four lead notes, four bass notes and 16 drum hits matched, with zero diagnostics from both Validators. The standalone C ABI rendered a 144000-frame stereo WAV at 48 kHz, identical byte for byte at 257 and 4096 frames per block. Six generation and five audition example tests passed. Next was connecting chord generation to fixed 6/8 audition in four-bar compose-offline. Formal release stayed on hold. [Generation and audition guide](../../../MUSIC_GENERATION_ENGINE.md)

<a id="カタログ更新後に旧undoの実機書き込みを止める"></a>
## Stop stale Undo from writing after a catalog update

From develop 9884d42e, Windows VST3 and CLAP committed 62.5% gain before the test mapping changed. The old Undo returned catalog-changed and preserved native state and project revision. A fresh 12.5% edit used the current catalog, and its Undo restored the exact state bytes from 62.5%. Existing OSTFP, SQLite and Project Sync checks passed. Next was generating a fixed 6/8 two-bar Phrase in both SDKs for audition with standalone Portable DSP. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="カタログ更新後の古いゲイン編集案を止める"></a>
## Block stale gain proposals after a catalog update

From develop ec01949e, VST3 and CLAP adapters reproduced catalog changes after preview and after host validation. Stale revisions returned catalog-changed, and IDs absent from the authorized catalog returned denied. Both retained native state, project revision and Undo. A fresh proposal with the same request ID could be applied and undone. Real audio, OSTFP, SQLite and eight-step Project Sync tests passed. Next was checking old Undo and fresh edits when the catalog changes after Apply. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="意味idが同じ複数デバイスから操作先を選ぶ"></a>
## Choose a target when multiple devices share a semantic ID

From develop 670dafc6, when VST3 and CLAP both expose gain under the same semantic ID, the reference client waits for a target selection before proposing an edit. Both state byte sequences and project revision 1 remained intact. Read-only connections and connections without access to the target also made no proposal. Native editing after selection, Undo and existing OSTFP, SQLite and Project Sync tests passed. Next was verifying re-query and refusal when the catalog revision changes after target selection. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="vst3とclapのゲインを意味idで見つける"></a>
## Find VST3 and CLAP gain by semantic ID

From develop 9eb0cbe8, both reference hosts publish their test linear gain with a description, semantic ID and provenance. The client checks meaning and unit in its authorized catalog and proposes using the parameter's own ID. Windows VST3 ID 17 and CLAP ID 0 verified the same request, 25% audio, readback and Undo. Existing JavaScript and Python catalog, OSTFP save and restore, SQLite and Project Sync tests passed. Shared vocabulary, external connections, independent DAWs, AU and AAX remained unverified. Next was verifying no writes take place until the client selects a target when multiple candidates have the same semantic ID. Formal release stayed on hold. [Reference test](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="固定68のbassとphraseを生成する"></a>
## Generate Bass and Phrase in fixed 6/8

From develop 733912f9, Bass generates root and fifth as one dotted quarter note each. In the 480 PPQ example, the notes begin at Source Tick 1440 and 2160 and last 720 ticks each. Checks covered the custom Provider's 6/8 beat data, preservation of other tracks and reopening a Phrase with two melody notes, two bass notes and eight drum hits. Both SDKs produced byte-identical Core and zero Validator diagnostics. JavaScript passed 145 tests and Python 116. Formal release stayed on hold. Next was checking the format-independent operation boundary in the reference host against the multi-plug-in design. [Generation guide](../../../MUSIC_GENERATION_ENGINE.md) · [OSTF Tools design](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="固定68のメロディーを付点四分音符2つで生成する"></a>
## Generate a fixed 6/8 melody with two dotted quarter notes

From develop 6cb56992, an empty fixed 6/8 clip can take the root and fifth for one beat each. The 960 PPQ example starts at Source Tick 2880 and 4320, with 1440 ticks each. Both SDKs sent 6/8 and the two beat intervals to a custom Provider and produced the same 980-byte Core. Reopening a score-only OSTFP gave the same Core and both Validators gave zero diagnostics. Odd PPQ, protected areas, wrong note counts and invalid beat intervals were refused. Next was checking fixed 6/8 Bass against the same clock. Formal release stayed on hold. [Melody API](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

<a id="clap音源で1ブロックに128件の音量変更を処理する"></a>
## Process 128 volume changes in one block on a CLAP instrument

From develop 45804d58, identical volume events sent to standalone DSP and the eight-voice CLAP instrument produced matching output across 128 consecutive 256-frame blocks at 48 kHz. The Windows reference host ran three trials with 20,000 callbacks per path in each. CLAP medians were 30.4–31.8 µs, P99 was 108.7–157.2 µs and the three runs exceeded 5.33 ms 4, 4 and 1 times. The existing Pitch Bend measurement and all ten CLAP tests passed. Next was adding fixed 6/8 to offline Melody Generator. Formal release stayed on hold. [Measurement setup and reproduction](../sdk/portable-dsp/README.md#measure-polyphonic-clap-note-volume)

<a id="独立clap音源で発音中のノートの音量を変える"></a>
## Change a sounding note's volume in the standalone CLAP instrument

From develop ea4a1c59, the one- and eight-voice CLAP reference instruments route note volume events with explicit MIDI channel and key to existing `note_gain`. Multipliers 0.5, 2 and 0.5 applied in sequence to velocity-derived gain while the same key on a different channel kept its volume. Whole 128-frame and split 64-frame output matched standalone DSP sample for sample. An invalid value left output and note state intact. Ten Windows CLAP tests passed. Next was measuring processing time and output under many note volume events. Formal release stayed on hold. [Real-device test](../sdk/portable-dsp/README.md#clap-sine-note-volume)

<a id="実機を元に戻せないときは旧セッションを終了する"></a>
## Close the old session when native state cannot be restored

From develop e2985587, tests forced the second restore to fail and prevented rollback of the first in both VST3/CLAP and a pair of identical VST3 instances. The host published no sync notice and revoked old subscriptions, local inspection, edits and receipt retrieval. It retained saved revision 14 exactly and reopened both states from it. The new session saved an edit at revision 15 and restored the original ZIP with Undo at revision 16. Next was checking per-note gain in standalone Portable DSP CLAP instruments. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="再読込中に確定した新しい保存を保持する"></a>
## Preserve a newer save committed during reload

From develop a32da9d8, real-device tests restored saved revision 10 while another Node process committed revision 11. Both VST3 with CLAP and the two-VST3 configuration restored live state to its pre-reload values while preserving the revision 11 ZIP and earlier sync view. Reopened sessions started from revision 11, and edit 12 followed by Undo 13 exactly restored the winning ZIP. Next was testing that subscriptions and grants expire when native rollback itself fails. Formal release stayed on hold. [Reproduction steps](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="別プロセスが保存したostfpを複数デバイスに反映する"></a>
## Apply an OSTFP saved by another process to multiple devices

From develop 2433eb44, multiple devices can reload the next OSTFP saved by another Node process. With real VST3 and CLAP, and with two matching VST3 instances, forcing the second restore to fail rolled back the first as well and preserved the saved ZIP and sync revision. A successful retry restored both devices before a single revision publication. Undo after a fresh edit restored the other process's ZIP. Next was testing contention when a newer save commits during restore. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#reload-an-external-multi-device-save)

<a id="同じvst3製品を2つ挿したときの状態を区別する"></a>
## Distinguish the states of two instances of the same VST3 product

From develop d01ba45d, a saved destination can be selected by channel ID and device ID. Two copies of the same product on one Production channel verified independent saves, Undo for the second and reopen on real modules. Both SDKs resolved the same individual references. Undo preserved the first value and restored the ZIP that preceded the second save. Assigning the same destination to two instances was refused before restoring state. Existing VST3 and CLAP save and automation tests passed. Next was applying a shared checkpoint saved by another process to all open native instances. Formal release stayed on hold. [Reproduction steps](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="vst3とclapを同じostfpに保存する"></a>
## Save VST3 and CLAP in the same OSTFP

From develop 203a1f10, real VST3 and CLAP share an OSTFP checkpoint in SQLite. The test saved VST3 at 50% and then CLAP at 37.5%. Undoing CLAP restored the exact preceding ZIP with VST3 still at 50%. Score, WAV and the other device state were preserved and both SDKs resolved the same saved references. An unsaved value on the other device blocked view publication while retaining the committed ZIP and the unsaved value. Edit and Undo also worked after reopening. Next was identifying saved instances of the same product by device ID. Formal release stayed on hold. [Real-device procedure for two devices](../examples/sdk/tools-editing/README.md#save-both-devices-in-one-ostfp)

<a id="複数デバイスの編集確定と同期ビュー発行をまとめる"></a>
## Unify multi-device edit commit and sync view publication

From develop 7a329955, Apply, Undo and sync view publication share one path in the real VST3 and CLAP reference host. Preview, stale proposals, calls after disconnect and retries emitted no new revision. When view capture failed, the host kept the real device value and last published view, then retried only synchronization to deliver a new revision. Existing OSTFP checks passed in 17 stages per format. The shared path currently handles immediate numeric edits in memory. Next was binding both formats into one OSTFP checkpoint and verifying save and Undo preserve the other device. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="複数デバイスの操作権限をproject-sync購読に結ぶ"></a>
## Bind multi-device permissions to a Project Sync subscription

From develop 393da969, the VST3 and CLAP reference host ties client operation rights to its subscription. Replacing a VST3 subscription with title-only access revoked listing, read, edit, receipt recovery and Undo on the old connection. Reconnecting could not retrieve old receipts. The connected client read the committed result and could edit and undo CLAP. Existing OSTFP save and Undo were checked over 17 stages per format. This example explicitly publishes a view after commit. Next was unifying commit and publication and verifying that failure or retry emits no extra revision. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="接続ごとにデバイスの表示と編集結果を制限する"></a>
## Restrict device visibility and edit results per connection

From develop b7e8ad77, two editors and a read-only client connected to the same VST3 and CLAP project. Visibility was restricted by client. Two commits on the same VST3 using the same request ID yielded independently retrievable receipts. Another client's Undo, stale revisions and read-only edits were refused. Listing, reading, retries and Undo were rejected for the disconnected client. A remaining client undid its VST3 change and kept editing and restoring CLAP. Existing direct, OSTFP, SQLite and Project Sync tests passed. Formal release stayed on hold. Next was binding multi-device clients to Project Sync subscriptions and testing scope changes and revocation. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="1つのプロジェクトからvst3とclapのゲインを操作する"></a>
## Control VST3 and CLAP gain from one project

From develop 1974b343, one reference host opened real VST3 and CLAP together and a JavaScript client used the same list, preview, commit, read and Undo sequence. Both formats rendered at 25% and Undo restored original state bytes. The other device stayed intact. It rejected hidden targets, mismatched target IDs, stale revisions and Undo after write permission was revoked. Existing OSTFP, SQLite and Project Sync tests passed. Public SDK APIs and release handling were the same as the previous milestone. Next was isolating permissions and results per user in the same project. [Reproduction steps](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="保存済みの点の削除とundoを別toolに同期する"></a>
## Sync saved-point removal and Undo to another Tool

From develop 7ab2392a, Python, JavaScript and two real VST3 Tools compared 12 stages covering removal, Undo, a competing value update and removal after reconfirming. Preview, revoked permission, losing proposals, stale values and requests to remove the last point triggered no additional reads. CLAP selection stayed intact; VST3 and CLAP audio and existing insertion and replacement sync were verified. Independent DAWs, AU and AAX remained unverified, and formal release stayed on hold. Next was using one entry point in the VST3/CLAP reference host to list, query, edit and undo targets. [Sync reproduction steps](../examples/sdk/tools-editing/README.md#sync-removal-of-a-saved-device-point)

<a id="実vst3-toolから保存済みの点を削除する"></a>
## Remove a saved point from a real VST3 Tool

From develop 71aead03, the real VST3 proposal uses the observed value as `before` and `after: null` to remove a point. Saved bytes matched both SDKs. When another connection first saved 0.75 at that point, the stale removal was rejected. Undo of a proposal based on the latest value restored the winning ZIP exactly. Revoked permissions, removal of the final point, audio and existing insertion and replacement sync regressions were checked. Formal release stayed on hold. Next was verifying that another Tool receives committed removal, Undo and contention outcomes. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#request-removal-of-a-saved-device-point)

<a id="保存済みオートメーションの点を削除する"></a>
## Remove a saved automation point

From develop 3ad7636b, both SDKs can remove one existing point from a numeric device step lane. Removing Source Tick 1 produced identical ZIPs, and real VST3 and CLAP retained the preceding value at frames 1 and 2. Removing the first point left the baseline unresolved until the new first point. Removing the final remaining point was rejected. Separate-process Undo restored the original ZIP and VST3 audio, and existing insertion, replacement and sync tests passed. Next was proposing removal from a Tool and checking the observed value and original ZIP. Formal release stayed on hold. [API contract](../sdk/API_REFERENCE.md#remove-a-saved-device-automation-point)

<a id="挿入undo競合で確定した点を別toolに同期する"></a>
## Sync insertion, Undo and winning competing points to another Tool

From develop f42987ac, Python, JavaScript and two real VST3 Tools checked 13 stages covering the initial empty position, insertion, Undo, a save on another lane and a conflict at the same position. The VST3 watcher read `null → 0.125 → null` and then `0.375` from the save that won. Preview, refusal and stale retries caused no extra reads. Existing replacement and proposal-refresh sync checks passed. Formal release stayed on hold. Next was deleting an existing point and checking the retained value and Undo in both SDKs. [Real-device sync example](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="実vst3-toolの挿入案で保存とundoを検証する"></a>
## Verify save and Undo for an insertion from a real VST3 Tool

From develop 02d50f5b, a real Windows VST3 Tool declares insertion at a free Source Tick and returns its proposal through the shared interface. The returned bytes matched both SDKs. The Tool rejected requests targeting another lane or specifying numeric `before`. The host verified the reply, saved it in SQLite, rejected a conflict at the same Tick and restored the exact prior ZIP through Undo. Formal release stayed on hold. Next was checking committed insertion, winning competing saves and Undo in another Tool's Project Sync view. [Reproduction with the real Tool](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="空き位置への挿入をtoolから提案する"></a>
## Propose an insertion at an empty position from a Tool

From develop 423a5845, a Tool can propose adding a point at an empty position using `insert-saved-device-automation-point` with `before: null`. Proposal bytes matched across SDKs, and replace-only permission could not negotiate insertion. The existing SQLite reference host verified preview, revocation, commit and Undo. A competing connection saving the same Tick first caused the stale proposal to be refused. Retargeting the latest ZIP still returned `occupied-point`. Real VST3 and CLAP audio and existing replacement and sync checks passed. Next was connecting a real VST3 Tool that returns insertion proposals. Formal release stayed on hold. [Proposal reproduction steps](../examples/sdk/tools-editing/README.md#request-an-insertion-at-an-empty-source-tick)

<a id="保存済みの空いているsource-tickに点を挿入する"></a>
## Insert a point at an unused Source Tick in saved automation

From develop dd8bd82d, both SDKs can insert one point at a free position in a numeric device step lane. Inserting at Source Tick 2 produced identical ZIPs, and only sample frame 2 of the real Windows VST3 output changed from 0.5 to 0.125. CLAP audio, prior points and other members stayed intact, and Undo restored ZIP and audio. Undo after reinsertion following a competing save preserved the CLAP edit saved first. Existing replacement and sync and music-generation array insertion regressions also passed. Next was connecting this to a Tool proposal checking the free position and original ZIP. Formal release stayed on hold. [API](../sdk/API_REFERENCE.md#insert-a-saved-device-automation-point)

<a id="型付きパラメーター提案の検証を両sdkで公開する"></a>
## Expose typed parameter proposal validation in both SDKs

From develop a9f9e054, validation previously in reference examples is available directly in the TypeScript/JavaScript and Python development SDKs. Across 23 immediate-edit and 26 automation cases, they agreed on rejection precedence, values and units, and block and frame bounds. Real VST3 Boolean and automation, real CLAP choice, and all 17 save, Undo and reopen stages for both formats passed. The API index and four-language documentation were updated. Formal release stayed on hold. Next was inserting a point at an unused Source Tick in saved automation and checking timing and Undo. [API contract](../sdk/API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

<a id="保存履歴17段階を実vst3-toolで読み直す"></a>
## Replay the 17-stage save history on real VST3 Tools

From develop 070ab42c, each real VST3 and CLAP save history supplies view data from Python and JavaScript to two real VST3 Tools for a byte-level comparison across 17 stages. Reopen replaced both subscriptions and rejected notices from the old connection and replies below the requested revision. Duplicate notices and rejected edits caused no additional reads. A rebuilt probe passed existing parameter sync and saved automation regressions. Next was making typed proposal validation a public API in both SDKs. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存と再オープンをjavascriptでも照合する"></a>
## Verify typed-edit storage and reopen in JavaScript as well

From develop fb73cc7c, JavaScript reads the 17 OSTFP stages recorded per format by the Python reference host with real VST3 and CLAP. ZIP identity, displayed gain, sync revision and notices matched for edits, Undo, concurrent saves and edits after reopening. Snapshots from the old instance were rejected. The existing eight-step real VST3 ABI test also passed. Next was replaying the new history through the real VST3 sync ABI and checking subscription replacement on reopen. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="最新の保存から新しい実プラグインを開き直す"></a>
## Reopen the latest save in fresh real plug-in instances

From develop b48cfdd3, a saved OSTFP can be loaded into fresh processing instances and start a separate Project Sync session while retaining its save revision. New Windows VST3 and CLAP processes restored SQLite revision 8 and rejected proposals from the old session. A fresh edit and Undo saved SQLite revisions 9 and 10, and sync notified revisions 2 and 3 of the new instance. Undo exactly restored the reopened ZIP and native state. Next was replaying this save-and-reopen history in JavaScript too. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="応答の回収より後続の保存が先だった場合に最新のzipを保つ"></a>
## Keep the latest ZIP when a newer save wins before reply recovery

From develop 7ab4bc7a, a real VST3 or CLAP Apply saved revision 7, then another Node process saved revision 8 before the original reply. SQLite still verified revision 7's record, but the host did not publish the stale notice and retained the latest ZIP and preceding audio. Preview and Apply requested reopening, while prior committed results remained retrievable. Next was opening a new session from the latest save, refusing old requests and verifying fresh edits and Undo. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="undoの保存応答が途切れたときに復元結果を回収する"></a>
## Recover an Undo result after its save reply is interrupted

From develop 2b928789, Undo checks the same SQLite save records. On real VST3 and CLAP, interruption before commit preserved the preceding edit and the ability to retry Undo. Losing a reply after commit announced revision 3, with the original ZIP restored, exactly once. A separate process could recover the same Undo receipt and the first Apply result stayed available. Next was testing a later save by another process before reply recovery, requiring reopen without publishing stale state. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集の保存応答が途切れたときに結果を回収する"></a>
## Recover a typed edit's save result after an interrupted reply

From develop 73f4c0bd, an interrupted save response triggers a SQLite receipt check against the original revision, save-candidate bytes and operation ID. On real VST3 and CLAP, interruption before commit rolled back state. When another proposal committed and its reply was lost, recovery returned saved revision 2 and notified once. Recovery and retry did not rewrite the plug-in or SQLite. Undo, contention and reload tests passed too. Next was losing an Undo response after commit and announcing the restored ZIP and revision once. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="競合に勝った保存を再読込して編集を再開する"></a>
## Reload the winning save and resume editing

From develop bef6c84b, the reference host can reload the next committed revision after a save race. On real VST3 and CLAP, revision 4 changed the target to 37.5% and its peer to 50%, notified once and rejected the stale losing proposal. A fresh 62.5% proposal committed revision 5. Undo restored the winning ZIP and native state exactly and notified revision 6. Missing several revisions required reopening and did not update display or audio. Next was losing an Apply response after commit and recovering the revision exactly once from SQLite results. Formal release stayed on hold. [Reload steps](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付き編集が保存競合に負けたときの音声を復元する"></a>
## Restore audio when a typed edit loses a save race

From develop a6584c7f, after the typed edit changed the real plug-in to 50%, a separate Node process saved the other device to SQLite just before OSTFP save. On both real VST3 and CLAP, the losing edit returned `stale` and restored 25% audio and native state bytes. The winning revision 4 ZIP was retained and the losing edit emitted no notice and left no valid Undo. Next was reloading the winning save in the reference host, rejecting the old proposal and verifying editing from the new revision. Formal release stayed on hold. [Reproducing save contention](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="型付きパラメーターの適用とundoを保存同期する"></a>
## Save and synchronize typed parameter Apply and Undo

From develop c4b31e7b, the reference path saves a committed native value as OSTFP device state before notifying Project Sync. In Windows VST3 and CLAP, changing the target from 25% to 50% saved revision 2 and let a separate client retrieve 50%. The peer stayed at 25%; Undo restored the original ZIP and 25% and announced revision 3. Preview, unit mismatch, stale requests and committed retries sent no new notice. Next was creating actual SQLite save contention and checking that the losing edit restores audio and creates neither a notice nor an Undo entry. Formal release stayed on hold. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#saved-typed-parameter)

<a id="接続解除と同時にパラメーター操作の権限を閉じる"></a>
## Revoke parameter access when a client disconnects

From develop b36ded60, reference-host parameter access is bound to Project Sync subscriptions. With real Windows VST3 and CLAP, disconnecting one client blocked only that client from the catalog, results, edits and subscription. Replacing a subscription with score-only access, or closing the project, revoked the old path. Reconnecting uses a new scope. Existing save, reopen, SQLite and eight-step real VST3 sync checks passed. Formal release stayed on hold. Next was connecting typed Apply and Undo to saved device-state checkpoints and checking that separate connections receive only committed values. [Reference host reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="クライアントごとに適用結果を分ける"></a>
## Isolate Apply results by client

From develop e3d4b91a, the reference host issues per-client scopes and accepts only operations permitted by both host and client. On real Windows VST3 and CLAP, two clients used the same request ID independently and could not retrieve each other's results. Read-only, revoked and reissued scopes were checked, and Undo restored the original state bytes. Existing simultaneous retries, storage, SQLite and real VST3 sync passed. Formal release stayed on hold. Next was revoking that client's query and result retrieval when it disconnects from the host. [Reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用中の同時再送を一つの変更にまとめる"></a>
## Coalesce simultaneous retries during Apply into one change

From develop 0c03ba9c, the reference host serializes queries, Apply and Undo. Tests on Windows VST3 and CLAP paused after the first write but before recording the Apply result, then sent both a retry with the same ID and a different proposal. Both waited for the first commit. The same request recovered the original result and the changed proposal was rejected as a conflict. One native write and one Undo restored audio and state bytes. SQLite and eight-step real VST3 sync passed. Formal release stayed on hold. Next was binding request IDs to host-issued caller scope and checking that one client cannot recover another client's receipt. [Reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="適用応答を失ったときに同じ結果を回収する"></a>
## Recover the same Apply result after losing the response

From develop b582505c, the typed immediate-edit reference host includes request IDs. On real Windows VST3 and CLAP, retrying the same ID and proposal bytes returned only the original Apply result even after Undo. Changed proposals conflicted and revoked access was denied, without additional plug-in writes. Save, reopen, SQLite and eight-step live VST3 sync passed. The current reference covers sequential calls and in-memory session retention. Formal release stayed on hold. Next was serializing concurrent calls in `plugin_parameter_host.py` and checking a simultaneous retry applies only once. [Reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="ネイティブ値の精度エラーでも直前のundoを保つ"></a>
## Keep the previous Undo after a native value precision error

From develop dd1aea41, a real typed CLAP edit attempted 25% to 25.5%. Preview passed because it was in range, but Apply returned `invalid-value` because Float32 readback could not represent it exactly. Audio stayed at 25%, revision and state bytes stayed as last committed and existing Undo restored 37.5%. Save, reopen, SQLite and Project Sync regressions for real VST3 and CLAP passed. Formal release stayed on hold. Next was retrying the same request through the shared entry point after losing a reply and checking Undo was retained. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="同じ型付き提案でvst3とclapのゲインを編集する"></a>
## Edit VST3 and CLAP gain with the same typed proposal

From develop 6e8e4000, the Python reference host takes typed proposals directly and checks the authorized catalog shared by both formats before Apply and Undo. Windows verified matching request bytes from both SDKs, real plug-in audio at 37.5%, 25% and 37.5%, and refusal for unexposed IDs, unit mismatch, permissions and stale proposals. State reopen, SQLite and eight-step live VST3 sync also passed. Coverage is immediate numeric edits. AU, AAX and independent DAWs were unverified, and formal release stayed on hold. Next was reproducing CLAP exact-representation refusal from the host entry point in `check_native_parameter.py` and checking revision and existing Undo. [Reproduction on real plug-ins](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグイン形式を横断するostf-tools操作を設計する"></a>
## Design OSTF Tools operations across plug-in formats

Using develop 18614e30 as the baseline, the review covered the Parameter Catalog, live VST3 and CLAP tests and vendor documentation. The proposal starts with a shared entry point for host-managed query, Apply, native readback and Undo. Real AU checks and conditions for integrating AAX into an independent host remained unverified. This milestone updated documentation. Next was checking the common boundary for immediate numeric writes in `examples/sdk/tools-editing/typed_parameter_gate.py` and live examples. [Research and design report](OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)

<a id="保存競合と提案の再取得を実vst3-toolへ同期する"></a>
## Sync save contention and proposal refresh to a real VST3 Tool

From develop 3221eae9, seven steps covering save contention, renewed proposals and Undo were sent from both SDK histories to two real Windows VST3 Tools. View bytes and retrieval counts matched. Committed revisions 2–5 reloaded, while losing proposals and stale retries after Undo caused zero reads. The existing real sync runs of seven steps narrowing access and eight steps for parameter state also passed. Formal release stayed on hold. Next was inserting a numeric step point at an unused Source Tick and checking timing and Undo to the original ZIP. [Sync steps for real Tools](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="競合保存とundoの後に実vst3-toolから提案を取得し直す"></a>
## Refresh a real VST3 Tool proposal after a competing save and Undo

From develop 93d69869, when a CLAP save had already committed revision 2, the stale VST3 proposal was rejected. A fresh proposal from the real Tool saved as revision 3. Undo at revision 4 yielded the same ZIP as revision 2 and kept the prior CLAP lane and its 12.5% output. The revision 2 proposal was rejected even with the same hash. A refreshed proposal saved at revision 5. Checks covered the seven-step contention and refresh sync in both SDKs, matching native-state assets and existing live VST3 ABI sync. Formal release stayed on hold. Next was delivering those seven steps to the real Tool in `sdk/cpp/tests/tools_project_sync_vst3.cpp`. [Comparison by revision](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="実vst3-toolから保存ポイントの編集提案を受け取る"></a>
## Receive a saved-point edit proposal from a real VST3 Tool

From develop 5afc7680, the real Windows VST3 fixture declares saved-point editing, accepts six selection fields over the shared proposal ABI, and returns the proposed value. Returned bytes matched both SDK proposals. The Tool rejected an unrelated CLAP lane and the host rejected a reply with a substituted revision. The real Tool proposal passed permission, contention, save, audio, Undo and Project Sync checks. The existing two-host comparison also passed all 30 pairs and 60 results. Formal release stayed on hold. Next was rejecting stale proposals after an external save or Undo and saving only proposals obtained at the current revision. [Reproduction of a proposal from a real Tool](../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3)

<a id="保存済みポイントの同期を実vst3-toolに届ける"></a>
## Deliver saved-point sync to a real VST3 Tool

From develop 39fd196f, Windows VST3 Project Sync ABI replayed the seven-step saved-point history from both SDKs. Two real Tool instances per history checked exact view bytes on save and Undo, refusal of old replies and removed subscriptions, and counts of reloads. Existing eight-step native sync, SQLite and real audio regressions passed. Contention was verified in SDK reference hosts. Formal release stayed on hold. Next was connecting the edit proposal itself to the VST3 Tool request ABI from `sdk/cpp/tests/tools_vst3_profile_fixture.hpp`. [Reproduction in real Tools](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="保存とundoを購読中のtoolへ同期する"></a>
## Synchronize save and Undo with subscribed Tools

From develop c33613a3, committed checkpoints for saved automation points feed Project Sync in both SDKs. Viewed data and notifications agreed at seven replay steps and three contention steps. The VST3 value became 0.125 on save revision 2 and returned to 0.25 after Undo revision 3. Narrowing access to the title rejected previous subscription replies and notifications. Preview, refused, stale and losing competing proposals sent no extra notices; only the winning CLAP commit notified. The existing eight-step VST3 ABI sync passed. Saved-point sync was verified in SDK reference hosts. Formal release stayed on hold. Next was delivering the seven steps to real VST3 Tools in `sdk/cpp/tests/tools_project_sync_vst3.cpp`. [Reproducing notifications and view scope](../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)

<a id="toolの保存編集提案を権限改訂保存競合で照合する"></a>
## Check Tool save proposals for permissions, revisions and storage contention

From develop 86e35638, Tool proposals can edit saved automation points. TypeScript and Python generated matching proposal bytes and did not negotiate the edit with playback permission alone. The Python reference host checked target, scope, revision, ZIP hash and current value, then rechecked permission just before commit. When another SQLite writer committed first, the target ZIP was not overwritten and the rejected proposal had no Undo entry. Only an approved edit changed real audio to 12.5%, and separate-process Undo restored the original ZIP and 25% output. Formal release stayed on hold. Next was using `examples/sdk/tools-editing/native_parameter_sync.py` to deliver save and Undo to authorized Tools and verify that refusals publish no update. [Proposal contract and reproduction steps](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="保存済みのデバイスオートメーションを編集してundoする"></a>
## Edit saved device automation and undo it

From develop df07b393, TypeScript and Python provide a save-candidate API for updating an existing numeric step point by Source Tick. Candidate ZIPs matched across SDKs; Score, WAV and native state stayed byte-identical while the intended Production value and Manifest hash changed. VST3 went from 25% to 12.5% and CLAP stayed at 25%. After reopening SQLite revision 2, an Undo in a separate process restored the original ZIP and 25% output at revision 3. Stale ZIPs, absent points, invalid values and linear lanes were rejected. Formal release stayed on hold. Next was using `examples/sdk/tools-editing/typed_parameter_gate.py` to check Tool proposals against live permissions and revisions before saving. [API and reproduction steps](../examples/sdk/tools-editing/README.md#edit-and-undo-a-saved-device-automation-point)

<a id="シーク先の保持ゲインを復元してから再生する"></a>
## Restore the gain at the seek position before playback

From develop 3f4d14d4, VST3 and CLAP test modules checked a seek to sample 2. Restoring a dedicated native state for the saved lane's 50% gain before render gave 0.5, 0.25, 0, 0 in mono or left. An unprepared instance, original 100% state or different-format state did not start rendering. Adjacent-block checks and ten CLAP CTests passed. Processing that needs audio history remained ongoing. Formal release stayed on hold. Next was editing one saved step lane by Source Tick through the existing save and Undo path while preserving original Score and native-state bytes. [Seek reproduction steps](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="同じ実プラグインで隣接ブロックの値を引き継ぐ"></a>
## Carry adjacent block values in the same real plug-in

From develop cf97c90a, the same VST3 and CLAP instances replayed blocks starting at absolute samples 0, 4 and 8. First output was 1, 0.5, 0.5, 0.25. The second block inherited 25% and muted at offset 0, and the event-free third block stayed silent. Both formats rejected an incorrect 100% start for the second block after completing the first. Six plans in both SDKs, existing VST3 gain and Tool discovery, and ten CLAP CTests passed. Formal release stayed on hold. Next was comparing explicit carried-value restore at seek with refusal of unprepared playback. [Audio table for adjacent blocks](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存レーンを途中から始まるブロックに割り当てる"></a>
## Map a saved lane to blocks starting partway through

From develop f3db23d1, both SDKs agreed on four-frame plans starting at samples 0, 1, 2, 4 and 5. A prior value carries over and a change on the left boundary stays at offset 0. A change on the right goes to the next block; a region with no changes holds only its start value. Rounding collision refusal and native audio for the first block were checked again. Later blocks were verified at plan level. Formal release stayed on hold. Next was playing adjacent blocks starting at samples 0 and 4 in the same real CLAP and VST3 instances using the existing probes. [Comparison of five blocks](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="保存したデバイスレーンを実プラグインで再生する"></a>
## Play saved device lanes on real plug-ins

From develop 643dedb8, VST3 and CLAP device lanes were saved in OSTFP and reopened by both SDKs. At 48 kHz, Source Ticks 0, 1, 4 and 6 across a tempo change gave exact sample positions 0, 1, 3 and 4. Both adapters converted normalized values to shared gain and produced matching audio. Frame 4 remained for the next block, and rounding collisions were rejected before application. Original native-state bytes were checked and shared proposal regression passed. Formal release stayed on hold. Next was testing mid-lane starting values and block boundaries in `examples/sdk/tools-editing/check_saved_automation.py` and `read-saved-automation.mjs`. [Saved lane reproduction steps](../examples/sdk/tools-editing/README.md#render-a-saved-device-automation-lane)

<a id="vst3とclapのオートメーション出力を照合する"></a>
## Compare automation output in VST3 and CLAP

From develop 692890e8, VST3 has a multipoint verification mode. On Windows the same proposal reached the VST3 parameter queue and the CLAP event list. Mono and left channel matched at four samples (1, 0.5, 0.5, 0.25), with 25% carried over. VST3 rejected a queue with a later invalid offset before applying it and preserved output and gain. Existing VST3 immediate gain, choice and Tool discovery checks and ten CLAP CTests also passed. Formal release stayed on hold. Next was converting a saved Source Tick lane to a block proposal using Production device automation evaluation and `readCoreSourceFramePositions`. [Reproduction in both formats](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="clapで指定フレームにオートメーションを適用する"></a>
## Apply CLAP automation at specified frames

From develop 81aa6b63, approved proposals reach the real CLAP Gain module. Four Windows frames had gains of 100%, 50%, 50% and 25% on both channels, and the final 25% was read back. Both SDKs agreed. Preview, revoked permission and retrying the same block ID caused no extra render. A native current value differing from the proposal's expectation was also refused. Ten CLAP CTests passed. Formal release stayed on hold. Next was adding a multipoint test mode to `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` to verify mono output from the same proposal. [Audio samples and reproduction steps](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="オートメーション提案をブロック単位で検証する"></a>
## Validate automation proposals by block

From develop 3a250357, an automation proposal carries a host-issued block ID and sample-frame positions. Both SDKs agreed on 24 decisions and passed 20 existing immediate-edit cases. Validation checks read and automation permissions, rejecting ordinary write permission alone, expired blocks, and duplicate, out-of-range or reversed frames. This test covers pre-application decisions. Formal release stayed on hold. Next was passing validated proposals to `sdk/portable-dsp/examples/clap/host_test.cpp` and checking stereo output. [Automation proposal reproduction](../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)

<a id="vst3とclapで3択の提案を照合する"></a>
## Verify three-choice proposals in VST3 and CLAP

From develop ef478285, the VST3 three-choice module has a distinct class ID. VST3 normalized values 0, 0.5 and 1 and CLAP integers 0, 1 and 2 map to the same proposal IDs. Windows checked mute, unity and double gain with VST3 mono and CLAP stereo. Both SDKs agreed on decisions, Undo restoration of audio and state bytes, and double gain after opening a fresh instance. VST3 Boolean, numeric gain and Tool discovery checks passed. Formal release stayed on hold. Next was testing sample-frame automation proposals and explicit permissions starting at `sdk/portable-dsp/examples/clap/host_test.cpp`. [Reproduction for both formats](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="clapの3択をidで適用する"></a>
## Apply one of three CLAP choices by ID

From develop 1325873b, CLAP has a separate three-choice test module with a dedicated ID. Display order differs from native value order, and both SDKs verified stable choice IDs. On Windows, unity, double gain and mute produced the expected stereo output. Undo restored samples and state bytes, and another instance reproduced saved double gain. Display labels, numbers, unknown IDs, revoked permissions and stale revisions were rejected. Ten CLAP CTests and the CLAP and VST3 Boolean rechecks passed. Formal release stayed on hold. Next was adding a three-choice VST3 test mode in `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp`. [Choice reproduction steps](../examples/sdk/tools-editing/README.md#apply-and-undo-a-clap-choice)

<a id="vst3とclapで同じ真偽値の提案を照合する"></a>
## Verify the same Boolean proposal in VST3 and CLAP

From develop 4c40265f, a VST3 switch test mode has its own class ID. On Windows VST3 received the same Boolean proposal as CLAP and rejected wrong types, revoked permissions and stale revisions. Four VST3 mono samples and four samples per CLAP channel confirmed mute, Undo restoring state and output, and mute in fresh instances. Existing VST3 gain and Tool discovery checks passed. Formal release stayed on hold. Next was mapping choice IDs to three native values starting with `sdk/portable-dsp/examples/clap/gain_plugin.cpp`. [Reproduction in VST3 and CLAP](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="clapの真偽値で無音化undo再読込を照合する"></a>
## Verify CLAP Boolean mute, Undo and reopen

From develop b627ebb0, the Portable DSP CLAP example includes a separate test switch. Native 0 and 1 map to JSON Booleans and both SDKs agree on the same proposal. On Windows, four samples per stereo channel confirmed mute after approval, restoration of original audio and state bytes after Undo, and reproduction of mute in a fresh instance. Numeric 0, revoked rights and old revisions were rejected. Nine CLAP CTests and existing numeric, storage and sync tests passed. Formal release stayed on hold. Next was adding a separately identified VST3 switch in `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp` to verify the same proposal in both real formats. [Boolean diagram and reproduction](../examples/sdk/tools-editing/README.md#apply-and-undo-a-boolean-clap-switch)

<a id="型付き提案を実プラグインのゲインに適用する"></a>
## Apply typed proposals to real plug-in gain

From develop af304fe3, Python reference-host validation connects to Windows VST3 and CLAP gain. Unit mismatches and revoked permissions were refused, with audio and state bytes preserved and no native write. Approved Apply and Undo yielded 37.5%, 25%, 37.5% on both modules. OSTFP reopen, SQLite contention and VST3 Project Sync tests passed. Formal release stayed on hold. Next was checking a Boolean against native values and audio starting with `sdk/portable-dsp/examples/clap/gain_plugin.cpp` and `sdk/cpp/tests/tools_vst3_parameter_fixture.hpp`. [Reproduction with real plug-ins](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="型付きの編集提案を適用前に照合する"></a>
## Check typed edit proposals before applying them

From develop bdec4d78, the JavaScript and Python examples precheck typed proposals. Both check target ID, both revisions, current read and write grants, previous value, and the new value's type and range. Decisions matched on 20 shared cases and both passed the existing numeric-edit tests. This example runs the checks before application. Formal release stayed on hold. Next was attaching `examples/sdk/tools-editing/check_native_parameter.py` to the real gain path and verifying refusals preserve state and audio. [Validation reproduction steps](../examples/sdk/tools-editing/README.md#check-typed-proposals-before-dispatch)

<a id="プラグインのパラメーターを共通の型で照会する"></a>
## Query typed plug-in parameters through a common catalog

From develop 79f7abae, TypeScript and Python can read parameter catalogs. Both SDKs verified numeric, Boolean and choice types, ranges, units, current values and read, write, automation and modulation permissions. All 17 shared refusal cases passed. Windows checks read VST3 and CLAP gain in both SDKs, applied 25% from 37.5% and undid to 37.5%. Existing save-contention and VST3 Project Sync tests passed. Native Boolean and choice writes, automation, modulation, AU, AAX and independent DAWs were unverified. Formal release stayed on hold. [Catalog diagram](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Next was starting with `sdk/fixtures/tool-parameter-catalog.json` and `examples/sdk/tools-editing/plugin-parameter-host.mjs` to check proposal target ID, revisions, current write access and value type in the host.

<a id="プラグイン状態ビューをvst3の同期インターフェースで届ける"></a>
## Deliver a plug-in state view through the VST3 sync interface

From develop 27360ade, two real Windows VST3 Tool instances independently replayed eight-step views recorded by JavaScript and Python. Checks covered retrieved bytes, rejection of stale revision responses and notifications queued before access narrowed, and no extra reads on duplicates or save conflicts. The regular VST3 sync checks passed too. Independent DAW operation was unverified. Formal release stayed on hold. [VST3 reproduction steps](../examples/sdk/tools-editing/README.md#replay-the-parameter-views-through-vst3)

Next was defining a format-independent catalog for exposed parameter types, ranges, units, conversions and supported operations, and verifying it in both SDKs.

<a id="別のtoolへ許可範囲内でプラグイン状態を同期する"></a>
## Sync plug-in state to another Tool within its permissions

From develop b040f67f, the eight-step SQLite replay saving real plug-in state is connected to Project Sync in both SDKs. The Tool with CLAP selected retained its selection and refreshed the VST3 change from 25% to 62.5% and Undo in the background. The other Tool received only VST3. Notifications contain only subscription ID and revision. Checks covered reading an old subscription and a delayed reply after narrowing access to the song title, duplicate notices and rejected competing saves. Coverage was limited to the in-process reference implementation. Formal release stayed on hold. [Synchronization diagram](../examples/sdk/tools-editing/README.md#refresh-authorized-plug-in-views-in-another-tool)

Next was delivering the view to a native Tool using existing VST3 Project Sync transport and checking that a revoked view cannot reappear.

<a id="状態の保存とundoをsqliteで競合させる"></a>
## Test competing state saves and Undo with SQLite

From develop 3f4972ba, native state replacement uses conditional SQLite saves. Separate checkpoints retain the original ZIP and edited identity. Another process queries the commit receipt and runs Undo. With rollback journal and WAL on Windows, revision 3 Undo matched the original OSTFP exactly. A CLAP save that won in another process caused the stale VST3 save to fail without issuing Undo for an uncommitted edit. Stale Undo after revision 6 was also rejected. Reopened ZIPs matched across modes and real modules confirmed 25% and 25% in revision 3, and 62.5% and 25% in revision 6. Independent DAW integration was unverified. Formal release stayed on hold. [Save and Undo diagram](../examples/sdk/tools-editing/README.md#save-and-undo-with-a-competing-writer)

Next was publishing committed plug-in state into authorized Project Sync views and checking stale revisions and revoked access.

<a id="既存ostfpのvst3状態だけを差し替える"></a>
## Replace only the VST3 state in an existing OSTFP

From develop 1f30a9b2, TypeScript and Python have an API for conditional native state replacement in OSTFP 2.0.0. On Windows, both updated ZIPs were identical and fresh instances restored VST3 to 62.5% and CLAP to 25%. Core, unrelated WAV and CLAP state were preserved byte for byte. Stale ZIP identities and different plug-in IDs were rejected. Identical state returned the original ZIP and length changes updated both declarations. Formal release stayed on hold. [API contract](../sdk/API_REFERENCE.md#replace-saved-vst3-or-clap-state) · [Reproduction with real modules](../examples/sdk/tools-editing/README.md#replace-one-saved-device-state)

Next was making a state replacement compete with other edits in a persisted project and checking commit, Undo and reopen results.

<a id="ostfpからプラグイン状態と音声を復元する"></a>
## Restore plug-in state and audio from OSTFP

From develop ed10fb12, real VST3 and CLAP state can be saved in the same OSTFP and resolved from each Production device through the Manifest. JavaScript and Python agreed on plug-in IDs, byte counts and SHA-256. New instances both returned 25% and matched audio and recaptured bytes. Swapped bindings, missing data and modified ZIP member bytes were rejected before restore. Current 6.0 schemas reported zero Manifest, Production and Core errors. All eight Windows CLAP host and validator checks passed. Restoration between independent DAWs remained unverified. Formal release stayed on hold. [Saving and reopening diagram](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

Next was conditionally replacing one device's native state in an existing OSTFP and checking other slots and assets were preserved.

<a id="保存したプラグイン状態を新規インスタンスで復元する"></a>
## Restore saved plug-in state in a fresh instance

From develop 348a4b47, committed native state was written to separate temporary files per format and loaded into newly opened Windows VST3 and CLAP instances. Both restored 25% and the expected audio, and their recaptured state matched the originals. Truncation, modified headers, trailing data and the other format were rejected while retaining restored values, audio and state. The VST3-only 25.5% case and eight existing CLAP tests passed. OSTFP storage and independent DAW operation were unverified. Formal release stayed on hold. [State restoration diagram](../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)

Next was binding native state to OSTFP pluginState assets and restoring fresh instances from the original bytes extracted on reopen.

<a id="同じ操作でvst3とclapの音声を照合する"></a>
## Compare VST3 and CLAP audio using the same operation

From develop 996930ec, standalone Portable DSP CLAP gain joins the common reference host. On Windows, VST3 ID 17 and CLAP ID 0 mapped to shared Gain and showed 37.5%, 25%, 37.5% with the same request and result. Stale Undo left a separate 50% change intact. CLAP rejected 25.5% beforehand because it cannot read it back exactly in Float32. An initial LLVM-MinGW build could not resolve the runtime library; a static-link rebuild passed eight CLAP host and validator checks and the bridge checks for both formats. Independent DAW use and OSTFP state storage remained unverified. Formal release stayed on hold. [Comparison reproduction instructions](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

Next was capturing the edited native state and restoring both value and audio in a new instance of the same module.

<a id="共通の編集要求とundoを実vst3に接続する"></a>
## Connect shared edit requests and Undo to a live VST3

From develop 4e2c1aa2, the Python reference host checked byte-identical requests from both SDKs and applied them to a running Windows VST3 instance. Apply and Undo read back 35%, 25.5% and 35%, with four mono samples checked at each stage. Revoked access and a different instance were rejected. After a separate change to 50%, stale Undo and stale native-value writes were rejected, retaining 50%. Save and reopen, timeline automation and independent DAW verification remained. Formal release stayed on hold. [Diagram and reproduction instructions](../examples/sdk/tools-editing/README.md#apply-the-same-request-to-a-live-vst3)

Next was using the same request for standalone Portable DSP CLAP gain and comparing CLAP parameter and audio readback with VST3.

<a id="vst3の設定変更が音声に届くことを確認する"></a>
## Verify that VST3 parameter changes reach the audio

From develop 88eff80f, the regular effect in the VST3 test module exposes Gain. On Windows, setting only the controller value left processing unchanged. Queuing values at the start of the block changed four samples from 35% to 25.5% and back to 35%. Offset 1 was rejected without changing output or processor value. Tool discovery and velocity proposals also passed. Connecting SDK proposals, saving and reopening, and validation in an independent DAW remained. Formal release stayed on hold. [Windows reproduction instructions](../sdk/cpp/README.md#windows-native-module-smoke-test)

Next was sending the common parameter request to the native host and checking an authorized change and Undo on the same instance.

<a id="2つの参照ホストでプラグインの操作結果を照合する"></a>
## Compare plug-in operation results in two reference hosts

From develop 62b298f5, the Python reference host is available. JavaScript and Python replayed the same 19 steps and agreed on query, commit, refusal and Undo results and request-byte SHA-256. The committed mix was 25.5%, restored to 35% after Undo. On Windows JavaScript passed 18 tests and Python passed 12 existing tests plus the shared 19-step test. These checks used a simulated backend. Formal release stayed on hold. [Shared test](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Next was adding an exposed parameter to a VST3 test module and checking the host operation against real processing blocks.

<a id="模擬プラグインの公開パラメーターを操作する"></a>
## Edit an exposed parameter of a simulated plug-in

From develop 78a30599, the Node.js reference host used an existing OSTF Tools proposal to change reverb mix from 35% to 25%, then undo it back to 35%. Windows passed three reference tests and 14 existing negotiation and editing tests. Native integration, saving and reopening had not been verified. Formal release stayed on hold. [Reproduction instructions](../examples/sdk/tools-editing/README.md#try-one-plug-in-parameter-edit)

Next was connecting the same operation to the Python reference host and comparing requests and results.
