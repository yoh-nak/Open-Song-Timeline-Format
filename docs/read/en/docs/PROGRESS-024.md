<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-024.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-024.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-024.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-024.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 2301–2400

<a id="sdkからサイドチェーンの接続ゲインを保存する"></a>
## Save a sidechain connection gain through the SDK

TypeScript and Python gained an API for changing an OSTFP sidechain connection gain. The Windows check compared every member from both SDKs. Native CLAP reopened the edit and matched an independent calculation over 4,500 frames. The next check runs the same edit in the three GitHub reference jobs. The formal release remains on hold.

<a id="保存したサイドチェーンの接続ゲインを編集する"></a>
## Edit the saved sidechain connection gain

The Windows reference host saved a detector connection gain reduction of about 6.02 dB. Reopening halved the detector amplitude and the CLAP output matched an independent calculation. Score, WAV and plug-in state bytes were preserved. Stale revisions and edits targeting a different device were refused. Formal release remains on hold.

<a id="clapサイドチェーンの再生結果をos間で照合する"></a>
## Compare CLAP sidechain replay across operating systems

The GitHub Linux evidence and local Windows evidence were compared. All 4,500 stereo frames matched byte for byte before editing, after saving and after the adapter reopened. Saved content and routing matched as well. A CI job now gathers and compares results from all three operating systems. Formal release remains on hold.

<a id="clapの保存と再読込を3つのosで共通検証する"></a>
## Share CLAP Save and Reopen checks across three operating systems

The same checker for the reference replay and adapter Save and Reopen is wired into Linux, macOS and Windows CI. The shared check passed locally on Windows and exported the saved OSTFP, 4,500 PCM frames, routing observation and receipt. GitHub will run the new checks on the other operating systems. Formal release remains on hold.

<a id="clapの保存と再読込をホストアダプターで自動実行する"></a>
## Run CLAP Save and Reopen through a host adapter

On Windows the JavaScript reference adapter ran separately for Save and Reopen. The checker compared the saved OSTFP, 4,500 PCM frames and routing observation, and refused an adapter that changed the input copy. GitHub conformance now exports the run results. Formal release remains on hold.

<a id="ホストによるostfpの保存と再読込を照合する"></a>
## Verify a host's OSTFP save and reopened capture

The Windows reference test reopened a saved OSTFP with reordered ZIP members and verified that the submitted archive and 4,500 PCM frames matched the expected CLAP edit. It refused audio from before the edit and a save containing an unrelated mixer gain change. Formal release remains on hold.

<a id="clapの変更前と保存後を別プロセスで照合する"></a>
## Compare CLAP before and after save in separate processes

The Windows reference host edited threshold and ratio through OSTF Tools and saved the state in OSTFP. A fresh process reopened the file. Both captures matched the expected audio for all 4,500 frames, and the sidechain connection and audio assets were preserved. The checker rejected the original audio or receipt presented as the saved result. Formal release remains on hold.

<a id="clapの実ポートと素材参照を接続記録で照合する"></a>
## Compare the live CLAP port and audio inputs in a routing observation

On Windows, the JavaScript reference host opened CLAP and recorded the detector port it used, the source, state, both WAV slices and the resulting PCM. The checker compared the observation with OSTFP and rejected a different port, target, audio slice or capture identity even with unchanged PCM. Formal release remains on hold.

<a id="ホストのclap出力と入力ostfpを照合記録に残す"></a>
## Record CLAP host output and input OSTFP in a capture receipt

The Windows run captured output from the JavaScript reference host and generated a comparison receipt with the host name, build, input OSTFP and PCM identities. Rechecking rejected a different input archive and an edited receipt claiming routing restoration. The receipt records the PCM match and leaves internal DAW routing unverified. Formal release remains on hold.

<a id="第三者ホスト向けにclap再生の検証セットを出力する"></a>
## Export a CLAP replay fixture for external hosts

The Windows reference host exported the input OSTFP, reference PCM and receipt. Without starting a plug-in, the checker resolved the saved route and assets and compared 4,500 frames with an independent calculation. It rejected modified PCM even after its digest was refreshed. The GitHub check now exports the reference bundle. Formal release remains on hold.

<a id="clap不在時の3つの方針を照合する"></a>
## Verify three unavailable CLAP policies

The Windows reference host verified dry input, silence and suspended preview under their saved policies. Same-name candidates with a different ID or with the same ID in another format were left unselected. The Score title edit retained state and routing in each case. Loading the original CLAP effect reproduced the same processed audio. Seven state regression tests passed. Formal release remains on hold.

<a id="clapが利用できない環境でostfpを編集する"></a>
## Edit an OSTFP while CLAP is unavailable

The Windows reference host reported the missing plug-in and previewed the dry program under the saved bypass policy. Editing the Score title and saving OSTFP retained plug-in state, routing and audio assets. A fresh CLAP process reproduced the original processed audio sample for sample. Seven state regression tests passed. Formal release remains on hold.

<a id="javascriptとpythonで同じclap入力を復元する"></a>
## Restore the same CLAP inputs with JavaScript and Python

On Windows, both SDKs independently resolved the program and detector WAV slices from the same OSTFP. The connection and input slices agreed, and 4,500 frames of stereo output from separate CLAP processes matched byte for byte. Seven state regression tests passed. Formal release remains on hold.

<a id="clapの主入力と検出入力を別々の素材から復元する"></a>
## Restore CLAP program and detector inputs from separate assets

The Windows reference host restored 4,500 frames from the stereo and mono WAV assets in OSTFP, each with a different saved offset. With different waveforms on the left and right, whole-block and split-block processing matched sample for sample. Both channels returned to the saved program input after release. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="clapサイドチェーンのリリースを複数ブロックで照合する"></a>
## Verify the CLAP sidechain release across processing blocks

The Windows reference host read 4,500 detector frames from a saved WAV region. Splitting at the first silent detector frame and processing the rest in 127-frame blocks matched the single-block result sample for sample. Both channels matched an independent calculation during attenuation and recovery, and returned to the original level. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="clapサイドチェーンのフェーダーとミュートを照合する"></a>
## Verify CLAP sidechain fader and mute settings

The Windows reference host reopened six OSTFP files and compared pre-fader, post-fader and route gain using both output channels. Following mute silenced the detector. The signal remained when mute following was off, and a disabled route also sent silence. Seven state regression tests passed. Formal release remains on hold.

<a id="保存したclapサイドチェーンの入力を復元する"></a>
## Restore the saved CLAP sidechain input

The Windows reference host resolved one mono WAV frame from the OSTFP connection and resource binding and sent it to the live CLAP port. It rejected a port ID mismatch and supplied silence to the unconnected instance. It checked output after save and Undo. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="clapサイドチェーンの設定をostfpで再現する"></a>
## Restore CLAP sidechain settings from OSTFP

The Windows reference host identified two CLAP instances on one mixer channel by device ID and saved the edited instance to OSTFP. Fresh processes reproduced each instance's settings and audio output. The score, WAV and peer state were preserved byte for byte, and Undo restored the original ZIP. Fifteen CLAP tests and seven state regression tests passed. Formal release remains on hold.

<a id="ostf-toolsからclapサイドチェーンを操作する"></a>
## Control the CLAP sidechain through OSTF Tools

The Windows reference host read threshold and ratio from the loaded CLAP compressor and exposed them in the OSTF Tools catalog. Preview preserved settings and audio. Applying and undoing the selected parameter changed reduction between 9 dB and 13.5 dB with an active detector. A silent detector passed the main input through. All 15 CLAP tests passed. Formal release remains on hold.

<a id="clapサイドチェーンの処理中に設定を読み込む"></a>
## Recall CLAP sidechain settings during processing

The Windows reference host loaded the same saved settings while processing audio. Automation produced 3 dB of reduction in the active block, and the recalled settings produced 6 dB in the next block. The host received a rescan and read the recalled values. All 15 CLAP tests passed. Formal release remains on hold.

<a id="clapサイドチェーンを別インスタンスで再現する"></a>
## Replay CLAP sidechain settings in a fresh instance

The Windows reference host loaded saved threshold and ratio settings into a fresh CLAP instance. With the same main input and key, both instances matched direct C++ processing sample for sample across whole and split blocks. All 15 CLAP tests passed. Formal release remains on hold.

<a id="clapサイドチェーンのしきい値と比率を調整する"></a>
## Adjust threshold and ratio in the CLAP sidechain

The CLAP host can access threshold and ratio. Changes take effect at the requested sample frame and preserve the detector envelope. The reference host verified state save and recall, multiple changes at one position and unchanged settings after a failed block. The formal release remains on hold.

<a id="clapホストでサイドチェーンを試す"></a>
## Try a sidechain in the CLAP reference host

Added a Portable DSP CLAP example with a stereo main input and a mono detector input. The reference host checked detector-driven gain, block splitting, in-place processing and rejection of invalid connections against the direct C++ processor. The formal release remains on hold.

<a id="2本のwavでサイドチェーンを実行する"></a>
## Run a sidechain with two WAV files

The standalone WAV compressor can use separate program and detector files. Windows verified mixed PCM16 and PCM24 inputs, identical output at different block sizes, and rejection of mismatched sample rates, frame counts and a truncated detector WAV. The formal release remains on hold.

<a id="pythonからサイドチェーンを使う"></a>
## Use an external sidechain from Python

Added interleaved and planar external sidechain processing to the standalone Portable DSP Python compressor. Windows verified layout switching against uninterrupted processing, state preservation for invalid routing and continued ordinary compression on an older DLL. The formal release remains on hold.

<a id="c-abiからサイドチェーンを使う"></a>
## Use an external sidechain through the C ABI

Added interleaved and planar external sidechain processing to Portable DSP C ABI 1 with capability IDs. On Windows, the independent C example matched uninterrupted processing across layouts and preserved state after invalid or overlapping inputs. The formal release remains on hold.

<a id="チャンネル別バッファーでサイドチェーンを使う"></a>
## Use channel-separated buffers for sidechain processing

The Portable DSP C++ compressor now accepts channel-separated program and detector buffers. On Windows a mid-stream change from interleaved to separate channels matched a single interleaved run. Overlapping detector and output buffers and invalid samples were refused with audio and state intact. The formal release remains on hold.

<a id="独立cコンプレッサーでサイドチェーンを使う"></a>
## Use a sidechain in the standalone C++ compressor

Added support for ducking program audio using a separate mono or stereo detector in the Portable DSP C++ compressor. Windows verified identical results across split blocks while changing the detector from mono to stereo. Invalid input preserved both audio and state. The formal release remains on hold.

<a id="ostfpの処理前後を同じ時間軸で比較する"></a>
## Compare saved OSTFP audio before and after processing

Added an example that measures the WAV bound in OSTFP and the rendered WAV on matching 384-frame windows. On Windows, independent calculations agreed with both files' peaks and RMS over all 176 windows. The SVG uses common time and amplitude scales. The JSON records measurements and file SHA-256 hashes. The formal release remains on hold.

<a id="ostfpの再現音をwavで試聴する"></a>
## Listen to the saved OSTFP render as WAV

The example now writes a PCM24 `output.wav` after reopening and rendering the OSTFP. On Windows, every sample matched JavaScript's render and an independent WAV inspector agreed over 176 windows of 384 frames. The checker caught an altered WAV even with its recorded hash updated. The formal release remains on hold.

<a id="同梱wavから両sdkが独立にpcmを読み込む"></a>
## Decode the packaged WAV independently in each SDK

JavaScript now also resolves the OSTFP Core resource and decodes the packaged PCM24 WAV to Float64 input. On Windows both SDKs produced byte-identical inputs and outputs. The comparison refused modified input evidence, a PCM16 substitution and a missing Core resource binding. The formal release remains on hold.

<a id="試聴wavとエフェクトをostfpから再現する"></a>
## Reproduce the audition WAV and effects from OSTFP

Added an example that saves the audition WAV, an 880 Hz high-pass and linear gain of 0.5 in one OSTFP. On Windows the Python and JavaScript Float64 outputs matched byte for byte over 67,584 stereo frames, and the largest difference from standalone WAV processing was one PCM24 code. Both package checks reported no diagnostics. The same comparison was added to GitHub Actions on Linux. The formal release remains on hold.

<a id="試聴wavのハイパスとゲインを実測で照合する"></a>
## Verify high-pass and gain on the audition WAV

The CLAP audition WAV was processed with an 880 Hz high-pass and 0.5 linear gain, then measured on one aligned axis before and after. On Windows, the final A4 output RMS was 22.28% of the input, versus 22.35% calculated. The formal release remains on hold.

<a id="ノート図とwavの実測ピークを同じ軸で確認する"></a>
## Compare the note timeline and measured WAV peaks on one axis

The audition measures the maximum absolute PCM24 sample in every 384-frame window and plots it on the note timeline. An independent WAV inspector agreed with all 176 windows on Windows, including the silence after the chord and after the final choke. The formal release remains on hold.

<a id="試聴版のノートイベントをフレーム軸で図示する"></a>
## Draw the audition note events on a frame timeline

The comparison now draws an SVG of note starts, pitch and gain changes, releases and chokes from the WAV note program. The manual includes the audition figure, and GitHub checks regenerate and compare it. The formal release remains on hold.

<a id="clapとc-abiの演奏を試聴できる長さに伸ばす"></a>
## Extend the CLAP and C ABI performance for listening

The 1.408-second audition extends the note timings. The 67,584 stereo frames rendered by CLAP and the C ABI on Windows produced identical WAV files in PCM16 and PCM24. The formal release remains on hold.

<a id="clapとc-abiで同じ演奏をwavにする"></a>
## Render the same performance to WAV with CLAP and the C ABI

CLAP and the C ABI rendered the same 640-frame performance with different block sizes. The events included gain and pitch changes while notes were sounding and a choke. On Windows every sample in both channels matched in PCM16 and PCM24. The formal release remains on hold.

<a id="clapのブロック分割と終了通知の再送を照合する"></a>
## Compare CLAP block layouts and note-end retries

The same 640 frames are partitioned in three ways to compare both audio channels and five end notifications. An additional run temporarily rejects one of two simultaneous notifications and verifies that only that notification is delivered in the next block. The test code rejected by GCC and MSVC in the preceding GitHub run was also corrected. The formal release remains on hold.

<a id="ノートオンと同時のclap演奏表現を検証する"></a>
## Check CLAP expression on the note-on frame

Pitch and volume on the same frame determine the initial pitch and attack regardless of event order. The reference host compared one 64-frame block with 16- and 48-frame blocks and confirmed two end notifications on the same frame. The formal release remains on hold.

<a id="clapノートidで同じキーの重なりを区別する"></a>
## Distinguish notes on the same key by CLAP note ID

The eight-voice reference instrument uses native CLAP note events. The reference host checked separate tuning and volume on two notes sharing a key, and verified that release and choke notifications return the original note ID. The formal release remains on hold.

<a id="clap参照音源で一音の音程を変更する"></a>
## Retune one note in the CLAP reference instrument

The monophonic and eight-voice CLAP reference instruments now accept a semitone offset for a held note. The Windows tests verified interaction with channel pitch bend, isolation of the same key on another channel, reset at note-on and rollback when a block contains an invalid value. The formal release remains on hold.

<a id="和音の一音に演奏表現を適用する"></a>
## Apply expression to one note in a chord

The WAV example changes the gain and retunes the held E4 to F4. On Windows, the independent C++ and C ABI renders used different block boundaries and agreed within one PCM code across all 49,152 stereo frames in PCM16 and PCM24. The formal release remains on hold.

<a id="独立cとc-abiの和音wavを比較する"></a>
## Compare the independent C++ and C ABI chord WAVs

On Windows, both renderers wrote the same three-note chord. All 49,152 stereo frames in PCM16 and PCM24 agreed within one PCM code. The three OS checks using the source ZIP include this comparison. Hosted results are pending. The formal release remains on hold.

<a id="独立cの和音をpcm24でも書き出す"></a>
## Export packed PCM24 from the standalone C++ chord example

The chord example now offers packed 24-bit PCM. The same performance is read back from PCM16 and PCM24 and checked for frame count, note positions and a small sample that rounds to zero in PCM16. Formal release is on hold.

<a id="配布zipから和音とwavツールの試験を実行する"></a>
## The Linux, macOS and Windows source ZIP jobs confirm that the chord WAV and WAV tool tests are both registered in the standalone example built against the installed library. Formal release is on hold.

Run the chord and WAV tool tests from the source ZIP

<a id="独立cの和音サンプルから再生用wavを書き出す"></a>
## Export a playable WAV from the standalone C++ chord example

The chord example writes a 48 kHz stereo PCM16 WAV and shares header writing and exclusive output creation with the existing WAV tool. The test reads the output back to verify note positions, silence after releases and preservation of an existing file. Formal release is on hold.

<a id="独立cの和音サンプルでボイスプールの分割処理を照合する"></a>
## Compare voice pool block partitions in the standalone C++ chord example

The chord example feeds its events to the voice pool in one block and in blocks of 8 and 17 frames. Events on a boundary go into the next block. The result is compared sample by sample with a mix of individual voices. Formal release is on hold.

<a id="clap参照ホストをwindows標準の検索パスで起動する"></a>
## Run the CLAP reference host with only the Windows system search path

The MinGW CLAP reference host now links its compiler runtime statically. Run the reference host and the independent validator with only Windows system directories in the search path. Formal release is on hold.

<a id="先読みリミッターのブロック分割を照合する"></a>
## Compare lookahead limiter block partitions

The CLAP reference host divides stereo input at 48 kHz and 44.1 kHz into regular and uneven blocks, then compares the output sample by sample. It also checks processing with the same input and output buffer. Formal release is on hold.

<a id="試聴結果と計測svgに拍子変更を示す"></a>
## Show meter changes in audition results and measurement SVGs

The score clock reports the Source Tick and exact audio-frame position of each meter change in the excerpt. The measurement SVG labels the new time signature and shares a marker with a tempo change at the same position. Formal release is on hold.

<a id="拍子が変わるスコアを小節番号で試聴する"></a>
## Audition numbered bars in a score with meter changes

When meter changes fall on bar boundaries, the audition resolves ordinal or displayed bar numbers. The 6/8 to 4/4 test compares these intervals with explicit Source Tick selection. Formal release is on hold.

<a id="拍子が変わるスコアをsource-tickで区間試聴する"></a>
## Audition an excerpt by Source Tick in a score with meter changes

Direct and MCP auditions accept start and end Source Ticks. They require notes to fit inside the interval and use the tempo map to calculate audio frames. Formal release is on hold.

<a id="試聴wavのヘッダーと最終フレームを検査する"></a>
## Check the audition WAV header and final frame

After rendering a phrase audition, the client opens the WAV and checks its header format and frame count. It reads the final PCM frame to detect a truncated file even when the header gives the correct frame count. Formal release is on hold.

<a id="試聴wavの応答を要求した形式と照合する"></a>
## Check the audition WAV receipt against the requested format

The phrase audition client checks the WAV name, frame count, sample rate, channel count and PCM bit depth in the reply. A mismatch is an error and stops a comparison before the next render. The tests also accept the legacy PCM16 receipt that omits bit depth. Formal release is on hold.

<a id="指定したクリップを含むostfpを再読込して試聴する"></a>
## Reopen and audition an OSTFP with a reserved Clip

The new test generates the second bar of a 6/8 arrangement into a Clip spanning two bars, saves the OSTFP and reopens it. It checks that the audition events and PCM24 WAV match the regular Clip layout and that routing and the attachment survive the save. Formal release is on hold.

<a id="後続小節で指定したクリップを自動選択から外す"></a>
## Reserve Clips assigned to later bars

In the four-bar composer, automatic selection skips Clips explicitly assigned to later bars. It chooses another empty Clip under the usual rules, or reports the affected bar and Track when all candidates are reserved. Formal release is on hold.

<a id="生成先クリップの重複を作曲前に検出する"></a>
## Detect duplicate target Clips before composing

When a part in the four-bar composition example specifies the same Clip ID twice, the example reports the part and the affected bars before composing. The new test checks that both standalone Core and OSTFP reject the duplicate for a Clip spanning two bars and preserve the input bytes. Formal release is on hold.

<a id="作曲前に各小節の候補クリップを確認する"></a>
## List eligible clips for each bar before composing

Added `--list-clips` in both SDKs' offline composition examples. It lists eligible Clip IDs on the selected Tracks and the Source Tick range per bar. On Windows, both standalone Core and OSTFP returned the same list, excluded disabled Clips and preserved the input bytes. Formal release is on hold.

<a id="4小節の作曲で生成先クリップidを指定する"></a>
## Select target Clip IDs for four-bar composition

Both offline composition examples accept per-bar targets from a `--clip-map` JSON file and validate the selected Clips. Unspecified bars use the regular selection rules. Core and OSTFP tests checked the chosen targets and verified that an out-of-bar selection creates no output. The formal release remains on hold.

<a id="作曲例が条件を満たす空クリップを選ぶようにする"></a>
## Select an eligible empty Clip in the composition example

Both composer examples now require the preferred Clip to be enabled, empty and cover the complete bar. They use a unique eligible fallback on the same Track and reject ambiguous clips or a bar with existing Notes. The formal release remains on hold.

<a id="ルーティング付きostfpの生成からpcm24試聴までを照合する"></a>
## Verify routing OSTFP composition through PCM24 audition

A prepared routing OSTFP in 6/8 is composed for four bars and reopened to check its Score, attachment and Production routing. The bar-2 audition events and PCM24 WAV match the standalone Core. The formal release remains on hold.

<a id="作曲結果を新しいファイルへ保存して試聴する"></a>
## Save generated compositions to a new path and audition them

Both offline composers accept `--output`, reject overwriting existing files and leave no output when the final bar fails. The generated OSTFP and standalone Core were auditioned with the same settings and compared as PCM24 WAV. The API reference example links were regenerated. The formal release remains on hold.

<a id="既存ostfpの4小節をルーティング付きで生成する"></a>
## Arrange four bars in an existing OSTFP with routing

Both offline composer examples can open an existing OSTFP and apply Harmony and four bars of Phrase. Windows checks compare the archive bytes between SDKs, the standalone Core Score, and preservation of Production routing and attached assets. A last-bar failure produces no intermediate output. The formal release remains on hold.

<a id="フレーズ比較の2つの試聴を同じmcp接続で書き出す"></a>
## Render both phrase auditions over one MCP session

The phrase comparison discovers the voice pool once and sends both audition programs and separate WAV names through one session. Measurement starts after both renders. The formal release remains on hold.

<a id="フレーズ試聴のピークとrmsを範囲全体で比較する"></a>
## Compare full-range peak and RMS for phrase auditions

The MCP Phrase example now accepts `--compare-summary-only`. It renders two temporary WAVs and uses the local WAV summary to compute peak and RMS differences. Windowed measurements provide peak positions and SVGs. The formal release remains on hold.

<a id="プラナーwav比較からmcpの範囲サマリーを利用する"></a>
## Use the MCP range summary in planar WAV comparison

The planar client discovers the WAV range-summary tool in summary-only mode. Older inspectors use a single window and return the same result shape. Both paths compare independently measured peaks with the renderer receipt. The formal release remains on hold.

<a id="ローカルjsonとmcpにwav比較サマリーを公開する"></a>
## Expose the WAV range summary over local JSON and MCP

The range peak and RMS comparison is available through `compare_summary` and `portable_dsp_wav_compare_summary`. Both use the CLI measurement implementation, and MCP clients can discover the input and output schemas. The formal release remains on hold.

<a id="ローカルwav比較で範囲全体の値だけを取得する"></a>
## Report range totals from the local WAV comparison CLI

The standalone WAV comparison CLI’s `--summary-only` option returns peak, RMS and differences by channel without building window data. It supports either a selected frame range or the whole file. The formal release remains on hold.

<a id="分割比較中のwav変更を検出する"></a>
## Detect changed WAV inputs during a batched comparison

The local CLI checks both source files after the full-range inspection and after each batch. A detected change ends the comparison with `input_changed`. Tests cover same-length rewrites and removal during inspection. The formal release remains on hold.

<a id="ローカルcliで長いwavの比較を分割して測定する"></a>
## Batch long WAV comparisons in the local CLI

The standalone WAV comparison CLI splits ranges that exceed the window limit and returns one result with absolute frame positions and the shorter final window. It measures the range RMS over the full selection. The formal release remains on hold.

<a id="ローカルcliから2つのwavを比較する"></a>
## Compare two WAV files from the local CLI

The standalone WAV tool accepts the original and processed file names with `compare` and returns aligned peaks and RMS as JSON. Its `describe-comparison` command reports supported inputs and options. The formal release remains on hold.

<a id="wav比較中の元ファイル変更を検出する"></a>
## Detect source-file changes during a WAV comparison

The planar WAV comparison client checks source identity, size and timestamps around rendering and inspection. It discards comparison measurements when it observes a change. A test rewrites an equal-length source during preflight, rendering and inspection, and verifies the client stops at each boundary. The formal release remains on hold.

<a id="wavの先読み上限をpcmの浮動小数点変換なしで調べる"></a>
## Check the WAV lookahead limit using raw PCM

Lookahead preflight validates PCM bytes directly and skips conversion to floating-point samples. It shares frame-length and 24-in-32 padding checks with the renderer. Tests covered truncated input and nonzero padding in the second block. The formal release remains on hold.

<a id="wav比較で書き出し前に先読み上限を照会する"></a>
## Check the lookahead budget before a WAV comparison

A WAV comparison with explicit lookahead or history settings checks the limit over MCP before requesting output. It reports the maximum if the selected lookahead exceeds the budget. With an older library that lacks the query, renderer preparation checks the budget. The formal release remains on hold.

<a id="ローカルmcpでwavの先読み上限を調べる"></a>
## Check the WAV lookahead limit over local MCP

The Portable DSP local MCP server reports the lookahead limit for a WAV in its audio directory and a selected history budget. Windows stdio tests matched the CLI result, rejected a destination, out-of-directory path and missing input, and verified that no files were created. The formal release remains on hold.

<a id="wavを書き出す前に先読み上限を調べる"></a>
## Check the WAV lookahead limit before rendering

The Portable DSP CLI and Python example validate a source WAV in blocks and report how many lookahead frames fit in the selected history budget before creating an output file. Windows checks covered rendering at the limit, rejection one frame above it, zero for a small budget, null with an older library, and rejection of truncated WAV and nonzero 24-in-32 PCM padding. Next is verifying access to the preflight through local MCP. The formal release remains on hold.

<a id="指定した先読みで書き出したwavを比較する"></a>
## Compare WAV renders using a selected lookahead

The independent comparison client forwards optional lookahead and history budget settings to the planar WAV tool. It verifies the reported latency and measures the resulting WAV through the separate inspector. The CLI refuses these settings for other processing modes. The formal release remains on hold.

<a id="wav処理で先読みフレーム数と履歴用メモリを指定する"></a>
## Configure compensated lookahead in the standalone planar WAV chain

The standalone planar WAV renderer accepts lookahead and history memory settings over CLI, Python and MCP. The original defaults and receipt are preserved. Longer lookahead preserves the input duration, including short files, while over-budget requests produce no output. The formal release remains on hold.

<a id="独立pythonから先読みフレーム数の上限を取得する"></a>
## Expose the native limiter budget query to standalone Python

The Python limiter example can query the native lookahead limit before constructing a limiter. It distinguishes an unavailable optional ABI symbol from a zero-frame result and rejects integers that cannot fit a native size. Windows checked the exact preparation boundary, both older library paths and the existing stereo render. The formal release remains on hold.

<a id="c-abiから先読みフレーム数の上限を取得する"></a>
## Expose the limiter budget query through the C ABI

C hosts can query usable lookahead without allocating a limiter. The new ABI 1 capability identifies the optional symbol. The C example tests an exact-budget creation, the next frame count being rejected, no available lookahead, and a null output pointer. The formal release remains on hold.

<a id="履歴用メモリ上限から先読み可能なフレーム数を取得する"></a>
## Query the usable limiter lookahead for the host’s memory budget

The C++ limiter exposes the largest lookahead frame count for a stream and byte budget without allocating. Preparation uses the same calculation. The mono and stereo tests exercised every budget from 0 through 256 bytes, verified the last accepted setting and the first rejected setting, and checked the zero result for unsupported stream configurations. The formal release remains on hold.

<a id="独立cホストでパラメーターの範囲を表示する"></a>
## Display native parameter ranges from the standalone C++ host

The installed C++ example prints parameter IDs, units and inclusive or exclusive bounds from the public descriptors. The 44.1 kHz and 96 kHz tests confirmed the corresponding cutoff boundaries and rejected zero and invalid sample-rate text. The formal release remains on hold.

<a id="cでローパスとリミッターの設定範囲を公開する"></a>
## Expose typed C++ ranges for low-pass and limiter preparation

Low-pass and sample-peak limiting now publish typed C++ preparation descriptors for cutoff, ceiling, release and lookahead. Runtime preparation uses the bounds in those descriptors. The installed-library example checks the 48 kHz cutoff boundary, limiter endpoints and invalid parameters, and the lookahead memory budget. The formal release remains on hold.

<a id="インストール済みcライブラリで左右別の処理をつなぐ"></a>
## Run a planar filter and limiter chain against the installed C++ library

The standalone C++ example chains one-pole low-pass and lookahead limiting through host-owned stereo buffers. The installed-library CTest compared five block sizes with the interleaved reference, including one-frame and empty input. The seven-frame render compensated two frames of latency and reached a linear peak of 1.0. The formal release remains on hold.

<a id="wav全体のピークとrmsをmcpで要約する"></a>
## Report whole-file peak and RMS from the planar MCP client

The planar comparison client can request one full-range measurement and return only its channel peaks, RMS and deltas. The peak remains cross-checked against the processor receipt. A focused Windows stdio test compared the RMS values with an independent calculation from 8,193 frames of written PCM16, as well as an empty WAV. The formal release remains on hold.

<a id="区間数の上限を超えるwavを分割して比較する"></a>
## Compare long WAVs across multiple MCP inspection requests

The WAV comparison client now reads the inspector’s advertised window limit and stitches adjacent responses into one frame-aligned report. Windows tested a stereo PCM16 fixture with 8,193 frames and 4,097 windows, crossing a 4,096-window limit. Both channel peaks matched the processor’s receipt, including the right peak in the final one-frame window. The formal release remains on hold.

<a id="処理済みwavのピークを別のローカルmcpで照合する"></a>
## Verify planar WAV peaks with a second local MCP server

The example MCP client now passes the planar chain's WAV to a separate inspection server. It compares peak and RMS by window and cross-checks the maximum peak for each channel against the processing receipt. Windows tests verified two windows in a three-frame stereo PCM24 file, including a right-channel peak in the final frame. Empty mono PCM16 produced no windows and a zero peak. The formal release remains on hold.

<a id="wav処理チェーンをローカルmcpから使う"></a>
## Expose the planar WAV chain through local MCP

The optional local MCP adapter lists the planar WAV chain when the installed C library exports the low-pass and lookahead limiter functions it needs. Windows stdio checks validated the schema and matched a stereo PCM24 file and its channel peaks to the standalone CLI. The older library kept its existing tools and returned unknown_tool for the chain. The formal release remains on hold.

<a id="wav処理のサンプルピーク上限を指定する"></a>
## Choose a sample ceiling for the planar WAV chain

The standalone WAV chain accepts a sample ceiling through the command line and Python. It passes the same value to the limiter and uses the shared PCM ceiling calculation when writing. Six Windows chain tests and nine limiter-only WAV tests passed. A −12 dBFS CLI run matched the peaks in the PCM16 file, and the PCM24 case with −9.25 dBFS matched the interleaved reference. Invalid ceilings created no output. The formal release remains on hold.

<a id="wavに書き出したチャンネル別ピークを報告する"></a>
## Report the peaks actually written by the planar WAV chain

The planar WAV example now reports `outputPeakLinear` per channel from the integer samples written after latency compensation. Windows tests matched the report to independently decoded PCM16 and PCM24, including a peak that only appears in the drained frames, and verified empty, one-frame and 24-in-32 inputs. Six WAV suites passed 41 tests. On the previous commit, the hosted macOS WAV job passed. The formal release remains on hold.

<a id="左右別に処理するローパスと先読みリミッターをwavに適用する"></a>
## Process WAV with the planar filter and limiter chain

The standalone Python example reads mono or stereo WAV in blocks and compensates two frames of lookahead. Local Windows checks matched stereo PCM16 and PCM24 output bytes against the interleaved reference with three block sizes and covered empty, single-frame and truncated inputs. Hosted checks on the prior milestone passed for the standalone job and both Windows and macOS WAV jobs. The new packaged WAV checks run on Linux, Windows and macOS. The formal release is on hold.

<a id="単体pythonで左右別のローパスと先読みリミッターをつなぐ"></a>
## Chain a low-pass and lookahead limiter on separate channels in standalone Python

A standalone Python example shares left and right buffers between a low-pass and a lookahead limiter, appends pending output and removes startup latency. A seven-frame input produced the same Float32 audio as the interleaved reference across five block sizes.

<a id="pythonのローパスバイクアッドfirを左右別に使う"></a>
## Use the Python low-pass, biquad and FIR with separate channels

The three standalone Python filters now process separate channels. Distinct left and right impulses verified that history survives layout changes. All three filters also processed interleaved audio with a library predating the planar C API.

<a id="cのローパスバイクアッドfirをチャンネル別に処理する"></a>
## Process the C low-pass, biquad and FIR in separate channels

The three Portable DSP C filters now accept separate channel input and output. The external C example uses a distinct impulse on each channel and verifies that every filter retains its history across layout changes.

<a id="pythonから先読みリミッターの末尾を左右別に取り出す"></a>
## Drain the Python lookahead limiter into separate stereo channels

The standalone Python limiter examples process separate channels and the lookahead variant can drain into separate planes. Tests mix interleaved and planar drains on the same handle and check that unwritten output is preserved. Interleaved processing and draining also passed with an older library.

<a id="先読みリミッターの末尾をチャンネル別バッファで受け取る"></a>
## Drain the lookahead limiter into separate channel buffers

The C and C++ Portable DSP APIs can drain the lookahead limiter into separate channels. The external C example switches layouts during lookahead and retrieves the two pending frames, one interleaved and one planar.

<a id="pythonのコンプレッサーを左右別のバッファで使う"></a>
## Use the Python compressor with separate stereo buffers

The standalone Python `Compressor` example adds `supports_planar` and `process_planar`. Separate-channel and interleaved processing share an envelope and report invalid buffers and non-finite values with different exceptions. Interleaved processing was also checked with a library predating separate-channel support.

<a id="portable-dspのcコンプレッサーを左右別のバッファで使う"></a>
## Use the Portable DSP C compressor with separate stereo buffers

The C ABI adds per-channel compressor input and output. The external C example verifies linked attenuation from a left-channel peak and confirms the release continues in interleaved processing after rejecting overlapping buffers or non-finite values.

<a id="pythonのディレイをチャンネル別バッファで処理する"></a>
## Process the Python delay with separate channel buffers

The standalone Python `FixedDelay` example adds `supports_planar` and `process_planar`. It borrows the channel buffers and shares delay history with interleaved processing on the same handle. Loading an older ABI 1 library also verified interleaved processing.

<a id="portable-dspのcディレイをチャンネル別バッファで処理する"></a>
## Process the Portable DSP C delay with separate channel buffers

The C ABI adds per-channel delay input and output. The external C example uses distinct left and right signals and checks that two-frame delay history continues when switching away from and back to interleaved output. It also checks overlapping outputs and a mismatched channel count.
