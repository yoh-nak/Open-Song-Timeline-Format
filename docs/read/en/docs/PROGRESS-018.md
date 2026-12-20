<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-018.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-018.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-018.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-018.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)


[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)

[All entries](PROGRESS.md) · 1701–1800

<a id="68の八分音符にキックとスネアを置く"></a>
## Place kick and snare on eighth-note positions in 6/8

From develop 1c2fde2a, Rhythm in both SDKs generates eight drum hits in 6/8. Windows passed 27 generation checks each for JavaScript and Python. The 480 PPQ example reopened the kick at Source Tick 1440, snare at 2160 and hi-hat at all six eighth-note positions. An external Provider received 6/8 and out-of-range position 6 was rejected. Both SDKs produced the same 1388-byte Core, with zero Validator diagnostics. Formal release stayed on hold. [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip)

Next was generating two dotted quarter notes in 6/8 Melody and checking each beat's Tick and Provider context.

<a id="34と68の拍を同じ進行で聞き比べる"></a>
## Compare 3/4 and 6/8 beats over the same progression

From develop 1d53efb5, an example applies 3/4 or 6/8 clicks to the same C, F, G, C. Five Windows audition tests passed. At 120 BPM and 48 kHz, each bar has 72000 frames. Clicks occur at 0, 24000, 48000 in 3/4 and at 0, 36000 in 6/8. Each six-second stereo WAV matched byte for byte with 257- and 4096-frame blocks. Formal release stayed on hold. [Audition and beat comparison](../../../MUSIC_GENERATION_ENGINE.md)

Next was putting kick and snare at eighth-note positions 0 and 3 in the 6/8 Rhythm Generator and verifying Provider context and saved notes in both SDKs.

<a id="固定68に1小節ずつコードを生成する"></a>
## Generate one chord per bar in fixed 6/8

From develop ddfcee59, both SDKs generate chords for four fixed 6/8 bars. On Windows, 26 generation tests passed per language. At 481 PPQ the Provider received 1443 Ticks per bar and 6/8 survived serialization. At 960 PPQ, C, F, G, C start at 0, 2880, 5760 and 8640. The 807-byte outputs matched, with no Validator diagnostics. Formal release stayed on hold. [6/8 Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Next was comparing how 6/8 and 3/4 group beats at the same quarter-note tempo using standalone DSP audition.

<a id="8音に対する128件のpitch-bendを測定する"></a>
## Measure 128 Pitch Bend events across eight notes

From develop 49d14ee4, the CLAP reference host measures dense bends. Eight CLAP tests passed on Windows x64 Release. Sending a total of 128 bends to eight notes in 256 frames at 48 kHz produced identical stereo Float32 from standalone DSP and CLAP. Across 20,000 runs, median and P99 were 26.2 and 130.7 µs for standalone DSP and 43.9 and 308.1 µs for CLAP. Nine and 11 runs respectively exceeded the roughly 5333 µs period. Formal release stayed on hold. [Measurement steps and values](../sdk/portable-dsp/README.md#measure-polyphonic-clap-bends)

Next was adding fixed 6/8 to offline Harmony and checking positions and lengths across four bars while preserving meter.

<a id="独立clap音源でmidi-pitch-bendを再生する"></a>
## Play MIDI Pitch Bend on the standalone CLAP instrument

From develop 50e4d314, the monophonic and polyphonic CLAP instruments support channel-specific Pitch Bend. Four Windows reference-host tests and four clap-validator 0.4.1 checks passed. Channel one changed to about 493.88, 440 and 392.00 Hz while channel two stayed at 440 Hz, matching standalone DSP audio. The first conformance run hit a polyphonic event expansion limit. Preallocating expansion space let the full checks and three repeated polyphonic checks pass. Real DAWs and dense-bend timing remained unverified. Formal release stayed on hold. [Standalone CLAP documentation](../sdk/portable-dsp/README.md#clap-sine-pitch-bend)

Next was measuring response time and matching output with dense bends in a CLAP test host.

<a id="coreの小数bpmからサンプル位置を正確に求める"></a>
## Map Core fractional BPM to exact sample positions

From develop 8ceb273d, both SDKs convert Core Source Ticks into fractional frame positions and integer sample locations. They reuse Audio Model integration and calculate from BPM saved in JSON. Windows passed 121 JavaScript, 108 Python and five audition tests. The 120.5 BPM example gave frames 11950, 23900, 35851, 51851 and 67851 in both languages; WAV matched across languages and block sizes. Core Validator returned zero diagnostics. Formal release stayed on hold. [Sample position API](../sdk/API_REFERENCE.md#map-core-source-ticks-to-sample-frames)

Next was wiring standalone Portable DSP frequency changes to an optional CLAP adapter and checking received MIDI Pitch Bend and rendered audio in the reference host.

<a id="両sdkで同じpitch-bend試聴用データを作る"></a>
## Build identical Pitch Bend audition data in both SDKs

From develop 60124564, a JavaScript example reads the same Core and produces standalone DSP JSON. Five Windows tests passed. Event values matched Python for the example changing from 120 to 90 BPM and for rounding 18112.5 frames to 18112 at 160 BPM. JavaScript 1024-frame blocks and Python 257 and 4096 matched WAV bytes. The JavaScript example supports integer BPM. Formal release stayed on hold. [Audition examples in both languages](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

Next was reusing the audio phase calculation that integrates original BPM tokens so both SDKs can find exact sample positions for fractional BPM.

<a id="coreのpitch-bendを独立dspで試聴する"></a>
## Audition Core Pitch Bend with standalone DSP

From develop d476bf2c, an example reads one note and its Pitch Bend and builds standalone DSP JSON with a receiver range of ±2 semitones. Three Windows tests passed with no diagnostics from Core Validator. Frequency changes occurred at frames 24000, 36000 and 52000. At 48 kHz measured frequencies were about 440.024, 493.870, 392.012 and 440 Hz. WAV bytes matched with 257- and 4096-frame blocks. Formal release stayed on hold. [From Core to WAV](../sdk/portable-dsp/README.md#score-pitch-bend-audition)

Next was reading the same Core in the JavaScript SDK and checking that the event program and WAV matched Python.

<a id="ローカルmcpからノートの周波数を変える"></a>
## Change note frequency over local MCP

From develop d42d3a94, local MCP exposes `note-frequency` in the monophonic, delay-send and polyphonic pool tools. Windows tests with old and new DLLs passed through independent WAV inspection. For each of the three tools, changing frequency at frame 3 yielded PCM16 −11585 at frame 4. The old DLL omitted the event, returned `invalid_request` and created no WAV. Formal release stayed on hold. [Local MCP documentation](../sdk/portable-dsp/README.md)

Next was reading OSTF Pitch Bend and verifying an audition that maps score ticks to standalone DSP frames.

<a id="wavのjsonプログラムで発音中の周波数を指定する"></a>
## Specify sounding-note frequency in a WAV JSON program

From develop ac3e2ae9, `note-frequency` appears in all three WAV program descriptions. Fourteen Windows tests with old and new libraries passed. Output matched with one- and eight-frame blocks, and PCM16 at frame 2 was 17378 in both channels. The older DLL omitted the operation from discovery and refused it without creating a WAV. Formal release stayed on hold. [Standalone WAV program guide](../sdk/portable-dsp/README.md)

Next was reusing the capability check in local MCP and verifying tool output and old-DLL rejection.

<a id="独立pythonから発音中のノートを調律する"></a>
## Retune a sounding note from standalone Python

From develop 7300ffa4, monophonic and polyphonic Python instruments support `note-frequency`. Windows passed ten monophonic, six pool and 12 existing WAV tests. Splitting at the frequency change preserved identical Float32 output. Older DLLs reject the event without changing audio buffers or note state. Formal release stayed on hold. [Standalone Python guide](../sdk/portable-dsp/README.md)

Next was adding the event to WAV JSON and feature discovery and checking old and new libraries.

<a id="cから発音中のノートを調律する"></a>
## Retune a sounding note from C

From develop e1aa94e7, the existing C event adds `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY`. Windows passed 14 runtime tests and one installed C example. Samples after the frequency change were checked for single and pooled voices. All 40 exports matched between DLL versions. The old DLL rejected kind 4 and preserved the buffer and note state. Formal release stayed on hold. [C event declaration](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Next was changing frequency from standalone Python and checking split processing and old-DLL rejection behavior.

<a id="独立c音源で発音中のノートの周波数を変える"></a>
## Change a sounding note's frequency in the standalone C++ instrument

From develop b5167bf6, a sounding note accepts `note_frequency`. Windows passed 14 runtime and four installed C++ instrument examples. At 48 kHz, the change from 12000 Hz to 6000 Hz at frame 1 preserved phase and attack. Both channels gave 0.500, 0.530 and −0.500 at frames 1, 2 and 5. Block sizes made no difference and in the polyphonic test only the selected voice changed. Formal release stayed on hold. [Standalone C++ frequency change example](../sdk/portable-dsp/README.md#standalone-sine-note-frequency)

Next was adding the operation to the existing C ABI and checking old DLL compatibility and standalone C output.

<a id="別プロセスのproviderで和声的短音階を生成する"></a>
## Generate harmonic minor with a Provider in another process

From develop de211496, both local Provider examples accept `--harmonic-minor`. Five Windows interprocess tests passed. Given 3/4 and seed 9, the engine version 3 reply included degree seven, producing Am, Bdim, G♯dim and E and matching Core SHA-256 values. Existing default, correlation ID, size-limit and timeout tests also passed. Formal release stayed on hold. [Local Provider documentation](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was returning to standalone DSP to verify changing a sounding note's frequency at a sample position.

<a id="4小節の編曲でgとgを聞き比べる"></a>
## Listen to G and G♯ in a four-bar arrangement

From develop c19dc140, both composition examples support harmonic minor. Six cross-language checks passed on Windows. In each mode, both SDK Core outputs matched byte for byte with zero Validator diagnostics. Bar three changed from Em to E and the second lead note from MIDI 67 to 68, with bass and drums unchanged. The standalone DSP produced identical 48 kHz WAV at 257- and 4096-frame blocks. Differences between modes were confined to frames 180002–205712. Formal release stayed on hold. [Four-bar composition example](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was passing the mode to a local Harmony Provider in a separate process and checking its seventh-degree response in both hosts.

<a id="和声的短音階のコードを生成する"></a>
## Generate chords in harmonic minor

From develop 1e76a11d, both Harmony SDK requests accept `harmonic-minor`. Windows passed the TypeScript build, 120 JavaScript and 107 Python tests. The reopened A example gave Am, F, Bdim and E. Degrees from an external Provider go through the same checks, including Caug and G♯dim intervals. Existing minor Key and explicit Scale remain, and conflicting scales are rejected. Both SDKs wrote identical 1000-byte Core output with zero Validator diagnostics. Formal release stayed on hold. [Harmony operation contract](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Next was choosing the mode in the four-bar composition example and comparing written notes and drum positions against the chords.

<a id="ローカルmcpから発音中のノートのゲインを変える"></a>
## Change a sounding note's gain over local MCP

From develop 6035bfe2, monophonic, delay-send and voice-pool tools expose `note-gain` for compatible DLLs. Windows ran local MCP and a separate WAV inspector with old and new DLLs. All new-DLL tools produced −8192 at frame 3 and 8192 at frame 5. The old DLL supports `note-choke` and rejects gain changes with `invalid_request` without writing WAV. Formal release stayed on hold. [Local MCP documentation](../sdk/portable-dsp/README.md)

Next was adding harmonic minor to Music Generation Harmony and checking compatibility with existing keys and scales.

<a id="ゲインの変更をwavのjsonプログラムで指定する"></a>
## Specify gain changes in a WAV JSON program

From develop bdd982ac, `note-gain` is available in the WAV renderer's three description modes. Windows passed 12 tests with three library versions. Supported PCM16 output was 8192 at frame 1 and 4096 during release at frame 5. Blocks of one and eight frames produced identical WAV bytes. Older libraries and invalid events did not publish a WAV. Formal release stayed on hold. [WAV program documentation](../sdk/portable-dsp/README.md)

Next was using the same capability probe in local MCP and comparing discovery and output on old and new libraries.

<a id="独立pythonから発音中のノートのゲインを変える"></a>
## Change a sounding note's gain from standalone Python

From develop 1d9e5949, single and pooled voices support `SineEvent(..., "note-gain", ..., linear_gain=.25)`. Windows passed eight single-voice, five pool and nine existing WAV tests. An optional old-library WAV comparison was skipped. Pool Float32 output stayed identical when splitting at the change frame. DLLs predating the event preserved audio and note state after refusal. Formal release stayed on hold. [Standalone Python guide](../sdk/portable-dsp/README.md)

Next was probing the library operation before exposing the event in WAV JSON input.

<a id="cから発音中のノートのゲインを変える"></a>
## Change the gain of a sounding note from C

From develop 16c37610, the existing C event `kind` includes `PORTABLE_DSP_C_SINE_NOTE_GAIN`. Windows passed 14 runtime tests and one independent C project using the installed library. All 40 exports matched between the two DLLs. The older ABI 1 DLL rejected the new event while preserving the buffer and instrument state. Formal release stayed on hold. [C event declaration](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Next was using the operation in the standalone Python single voice and voice pool, checking different block sizes and the old DLL.

<a id="発音中のノートのゲインをサンプル位置で変える"></a>
## Change a sounding note's gain at a sample position

From develop 3950f536, the standalone C++ Sine Voice and Voice Pool support `note_gain`. The designated note changes amplitude while sounding, with other voices and oscillator phase preserved. Windows passed 14 runtime tests and three installed C++ examples. Values measured at frames 1, 3 and 5 were 0.250, −0.250 and 0.125. The existing four-bar audition WAV also matched byte for byte. Formal release stayed on hold. [Standalone C++ measurement example](../sdk/portable-dsp/README.md#standalone-sine-note-gain)

Next was sending the same event over the C ABI and checking the installed C example and DLL exports.

<a id="主音とモードを指定して4小節を作る"></a>
## Compose four bars from a selected tonic and mode

From develop 4accfa17, the composition example accepts `--key` and `--mode`. Five tests passed each on Windows from source and from isolated npm and wheel installs. D♭ major yielded D♭, B♭m, G♭, D♭, and E natural minor yielded Em, C, Am, Em. MIDI pitches confirmed the changes in roots. Both SDKs produced byte-identical Core for each key, with zero Validator diagnostics. A conflict with an existing key left no output and preserved input. Formal release stayed on hold. [Composition example with key selection](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was making gain changes apply only to a sounding note in standalone C++ and checking other voices and oscillator phase.

<a id="生成した2つのスコアを図で比較する"></a>
## Compare two generated scores in a diagram

From develop e942586b, an example reads saved Core and draws the chords and events for three tracks. On Windows, two runs produced byte-identical SVGs. Checks covered eight chord names, 40 melody and bass note names and 72 drum hits across both scores, with chord differences in bars two and three. The figure was rendered and included in the four language editions. Formal release stayed on hold. [Comparison and regeneration instructions](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was selecting tonic and mode in the four-bar composition example and verifying flat keys and natural minor.

<a id="既定とシード付きの4小節を試聴する"></a>
## Audition the default and seeded four bars

From develop 206ed578, the audition example supports `--bars 4`. Four Windows audition tests passed. Both the default and seeded versions rendered 112 events across three parts to 308571 stereo frames at 48 kHz. For each version, WAV matched byte for byte at block sizes 257 and 4096. The final frame in each bar was silent in PCM16. Formal release stayed on hold. [Render four bars to WAV](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars)

Next was reading chord, melody, bass and drum positions from the two generated Core scores and charting which bars changed.

<a id="コード進行から4小節をオフラインで編曲する"></a>
## Arrange four bars offline from a chord progression

From develop 7204ddfd, an example saves chords from Harmony and passes their positions and roots to Melody, Bass and Rhythm. Four Windows tests passed from source and in the isolated npm and wheel installs. The default yields C, F, G, C. `--seed 4 --ending plagal` yields C, Dm, F, C. Both SDKs saved byte-identical Core for each setting and Validator reported zero diagnostics. An invalid final drum clip left no intermediate output and preserved the input. Formal release stayed on hold. [Four-bar composition example and flow](../../../MUSIC_GENERATION_ENGINE.md#compose-four-bars-offline)

Next was making the same four bars playable through standalone Portable DSP.

<a id="独立dspで設計した係数をostfでも使う"></a>
## Reuse standalone DSP coefficients in OSTF

From develop 6e83bd5d, an example places a 20 Hz first-order high-pass designed by the standalone library into an existing `biquad` node. On Windows, both SDKs produced byte-identical Float64 output for 4800 stereo frames at 48 kHz. Rounded Float32 output matched the standalone C ABI Biquad byte for byte. The OSTFP and before-and-after PCM matched across two runs and Validator reported zero diagnostics. Formal release stayed on hold. [Integration example and processing diagram](../sdk/portable-dsp/README.md#high-pass-biquad-project)

Next was generating four Harmony bars and using their chords to create Melody, Bass and Rhythm together.

<a id="制作セッション付きostfpに34のphraseを保存する"></a>
## Save a 3/4 Phrase to OSTFP with a production session

From develop 0567f4b9, the routed 3/4 input example is available. Windows passed 24 generation tests per language in JavaScript and Python. Reopening showed three melody notes, two bass notes and nine drum hits starting at Source Tick 1440. Checks covered all three routes to master, attached `settings.txt` and ZIP paths. Both SDKs wrote the same 6219-byte OSTFP and Validator returned zero diagnostics for input and output. Formal release stayed on hold. [3/4 OSTFP sample](../../../../examples/sdk/phrase-routing-waltz.ostfp)

Next was passing coefficients from the standalone first-order high-pass to the existing Portable DSP Biquad node and comparing native and both SDK outputs.

<a id="ドラムの確認音を加えて3パートを試聴する"></a>
## Audition three parts with drum cues

From develop 9ced72a1, `--drum-cues` adds cue sounds mapped by Sound Slot ID. Three Windows audition tests passed, matching sample positions for 18 drum hits across two 3/4 bars. The 48 kHz stereo WAV with six melody notes, four bass notes and 18 drum hits matched byte for byte at 257 and 4096 frames per block. Unmapped Sound Slots are rejected before creating output. The preceding isolated npm and wheel checks also passed locally. Formal release stayed on hold. [Drum audition example](../../../MUSIC_GENERATION_ENGINE.md#audition-three-parts-with-drums)

Next was applying the 3/4 Phrase to OSTFP with a production session and checking saved mixer routes and assets.

<a id="固定34の2小節を生成して試聴する"></a>
## Generate and audition two bars in fixed 3/4

From develop c02091d1, the example includes a 3/4 score with display bar number 1. Windows covered the existing 4/4 and new 3/4 in generation and audition tests. Both SDKs saved identical 3/4 Core with zero Validator diagnostics. Rendering the two pitched parts at 48 kHz gave bar two at frame 77143 and 154286 frames overall. The stereo PCM16 WAV matched byte for byte with blocks of 257 or 4096 frames. Formal release stayed on hold. [3/4 input score](../../../../examples/sdk/phrase-two-bars-waltz.ostf)

Two generation tests also passed with separately installed npm packages and Python wheels, with the working-tree SDK excluded.

Next was explicitly assigning demo sounds to the three generated drum slots for auditioning all three parts together.

<a id="固定34のドラムを生成し3パートを一度に保存する"></a>
## Generate drums in fixed 3/4 and save all three parts together

From develop 2c89650a, Rhythm supports six eighth-note slots in fixed 3/4, and Phrase combines Melody, Bass and Rhythm. Windows passed 118 JavaScript and 105 Python tests. Reopening the 480 PPQ example showed three melody notes, two bass notes and nine drum hits beginning at Source Tick 1440. Out-of-range eighth-note position 6 was rejected. Both SDKs produced matching 2134-byte Core and 2759-byte score-only OSTFP outputs, with zero diagnostics in both Validators. A routed 3/4 project was not checked in this milestone. Formal release stayed on hold. [Rhythm API](../sdk/API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [Phrase API](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Next was generating two consecutive fixed 3/4 bars and connecting them to Portable DSP audition.

<a id="固定34のbassに2つのノートを置く"></a>
## Place two Bass notes in fixed 3/4

From develop e933b2e8, the example at 480 PPQ places the root from 1440 to 2400 and the fifth from 2400 to 2880. Windows passed the TypeScript build, 117 JavaScript and 104 Python tests. Checks confirmed an external Provider assigns pitches to two slots and a three-slot reply is rejected. Both languages wrote the same 970-byte Core with zero Validator diagnostics. Formal release stayed on hold. [Bass API and example](../sdk/API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip)

Next was enabling Rhythm generation in the same fixed 3/4 with an existing drum kit.

<a id="固定34のメロディーを既存クリップに生成する"></a>
## Generate fixed 3/4 melody in an existing clip

From develop 464734a5, Melody proposes one note per beat in fixed 3/4. Windows passed 116 JavaScript and 103 Python tests. At 960 PPQ the example put C, E and G at Source Ticks 2880, 3840 and 4800, with clip-relative starts 480, 1440 and 2400. Three pitches from a Provider were accepted and four were rejected. Both languages wrote the same 1039-byte Core and Validator reported zero diagnostics. Formal release stayed on hold. [Melody API and example](../sdk/API_REFERENCE.md#generate-a-melody-in-an-existing-clip)

Next was verifying a fixed 3/4 Bass recipe with the root for two beats and the fifth for one.

<a id="固定34をローカルharmony-providerに渡す"></a>
## Pass fixed 3/4 to a local Harmony Provider

From develop d228c51c, JavaScript and Python host examples accept `--waltz`. Four Windows Provider checks passed. The test worker verified 960 PPQ, 2880 Ticks per bar and seed 9. With the bundled worker, both hosts saved C, Dm, F, G at 0, 2880, 5760 and 8640, and Core SHA-256 matched. Formal release stayed on hold. [Provider example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was examining Melody's bar boundaries and note assembly and adding one-bar generation in fixed 3/4.

<a id="pcm16-wavのフィルター処理前後を独立に測る"></a>
## Measure PCM16 WAV independently before and after filtering

From develop 9c835915, WAV generated by a first-order high-pass can be compared with a separate inspector. Windows passed integrated stdio and inspector tests with old and new DLLs. With constant left input 0.25 at 48 kHz and a 20 Hz filter, windows starting at 25 and 75 ms had peaks of approximately 0.010803 and 0.000031. Four 1200-frame windows and the final frame matched the actual PCM. Original WAV bytes remained identical. Formal release stayed on hold. [Measurement and results](../sdk/portable-dsp/README.md#standalone-high-pass-measurement)

Next was checking that the JavaScript and Python Harmony Provider hosts pass the same fixed 3/4 bar length to one worker and save identical Core files.

<a id="ローカルmcpから一次ハイパスを呼び出す"></a>
## Call a first-order high-pass filter over local MCP

From develop ba903685, MCP exposes `portable_dsp_wav_high_pass` when the necessary native function exists. Windows stdio tests passed with old and new DLLs. The new DLL's WAV matched the direct CLI byte for byte. A request at Nyquist and invalid filenames were rejected. The old DLL listed its existing tools and answered high-pass calls with `unknown_tool`. Formal release stayed on hold. [Local MCP invocation example](../sdk/portable-dsp/README.md#standalone-high-pass-over-mcp)

Next was using the WAV inspector to measure DC attenuation with a constant input.

<a id="一次ハイパスをpcm16-wavに適用する"></a>
## Apply a first-order high-pass filter to PCM16 WAV

From develop 3f9dc69d, the standalone WAV command supports first-order high-pass. Windows passed three new WAV tests and five low-pass regression tests. With 48 kHz input and a 12 kHz cutoff, the three output frames were ±4096, 0 and ∓4096 across left and right. Block sizes 1, 2 and 3 matched byte for byte. An invalid cutoff or a DLL predating coefficient design produced no new WAV. Formal release stayed on hold. [WAV command](../sdk/portable-dsp/README.md#standalone-high-pass-wav)

Next was making the same WAV operation available via local MCP only when a supporting DLL is loaded.

<a id="独立pythonアプリから一次ハイパスの係数を取得する"></a>
## Obtain first-order high-pass coefficients from a standalone Python application

From develop 8f99b9e1, Python can query the standalone C library for coefficients and pass them to Biquad. Six tests passed with the new Windows DLL. The 4800-frame Float32 output matched with blocks of 257 and 1024 frames. The old DLL reported that the new function was unavailable and still passed the existing direct-coefficient path. Its results were five passes and one out-of-scope case. Formal release stayed on hold. [Python binding](../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

Next was setting a cutoff in the standalone PCM16 WAV command and verifying file I/O and continuity across blocks.

<a id="独立c-apiから一次ハイパスを設定する"></a>
## Configure a first-order high-pass filter through the standalone C API

From develop 492ff6be, C can obtain first-order high-pass coefficients and pass them to existing Biquad processing. Windows passed 14 native tests and the installed C example. Invalid settings preserved the output coefficients. The DLL retained 39 existing exports and added one within ABI 1. Other environments were unverified. Formal release stayed on hold. [C API usage](../sdk/portable-dsp/README.md#streaming-dc-block)

Next was getting the coefficients from the standalone Python example and checking both current and earlier DLLs.

<a id="ストリーミング音声のdc成分を抑える"></a>
## Reduce DC in streaming audio

From develop 73939c58, the standalone C++ API designs first-order high-pass coefficients for existing Biquad processing. On Windows, Clang 23.1.6 passed 14 native tests and the installed-library example. A constant stereo input at 48 kHz with a 20 Hz cutoff reached approximately 8.73×10⁻⁷ and −4.36×10⁻⁷ after 100 ms. Blocks of 257 and 1024 frames matched at every sample. The normative DSP graph did not change. Other toolchains remained for future verification. Formal release stayed on hold. [C++ example](../sdk/portable-dsp/README.md#streaming-dc-block)

Next was exporting the coefficient design as an additional C ABI function and checking its use with existing Biquad processing.

<a id="34のharmonyを独立portable-dspで試聴する"></a>
## Audition Harmony in 3/4 with standalone Portable DSP

From develop 0b27a57e, an audition example changes from 120 BPM to 90 BPM midway through bar two in 3/4. Four audition tests passed on Windows. At 48 kHz, verified starts were frames 0, 72000, 156000 and 252000. The installed C ABI generated a 348000-frame stereo PCM16 WAV, with identical bytes for blocks of 257 and 4096 frames. Audition on other systems was unverified. Formal release stayed on hold. [Reproduce the WAV](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was investigating streaming DC removal in the standalone runtime and clarifying where to use it versus the existing whole-WAV mean subtraction.

<a id="固定34のharmonyを4小節生成する"></a>
## Generate four bars of Harmony in fixed 3/4

From develop 7bb0c278, Harmony reads the meter at Source Tick 0 and uses four fixed 3/4 or 4/4 bars. Windows passed the TypeScript build, 115 JavaScript and 102 Python tests. Checks covered chord lengths and saved positions at 480 and 960 PPQ. Meter changes and requests off the bar boundary were rejected. Both `--waltz` examples read back C, F, G and C at 0, 2880, 5760 and 8640 with 960 PPQ. Melody, Bass, Rhythm and Phrase still cover fixed 4/4. Formal release stayed on hold. [Harmony API](../sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

Next was auditioning a 3/4 progression on standalone Portable DSP and checking byte-identical WAV output across block sizes.

<a id="生成位置と表示用の小節番号を分ける"></a>
## Separate generation positions from displayed bar numbers

From develop 7e334414, Harmony and part placement use Source Tick 0 per section 26 of the inherited Complete Manual. Windows passed the TypeScript build, 114 JavaScript and 101 Python tests. With displayed bar numbering set to 1, Harmony began at 0 and the three Phrase parts at 1920, while a request offset by one Tick was rejected. Reopening the generated Core preserved the bar number. The API index and relevant four-language pages were verified. Other environments were unverified. Formal release stayed on hold. [Generation positions and bar numbers](../../../MUSIC_GENERATION_ENGINE.md#generation-bar-numbering)

Next was extending four-bar Harmony generation to fixed 3/4 and checking it alongside existing 4/4.

<a id="両言語のホストからローカルproviderへシードを渡す"></a>
## Pass the seed to a local Provider from both host languages

From develop 91b85cc9, JavaScript and Python examples pass `--seed 9` to the same local worker. Three Windows Provider tests passed. Both returned C, Dm, F, G and the Core SHA-256 matched. Checks covered the existing seedless example and rejection of mismatched correlation IDs. Formal release stayed on hold. [Local Provider example](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Before expanding supported meters, the next step was correcting `barOrigin`. Section 26 of the inherited Complete Manual defines it as a displayed bar number, but both Windows SDKs reproduced incorrect rejection of Source Tick 0 and acceptance of 1 as the start when `barOrigin: 1`.

<a id="harmonyのコード進行をシードで選ぶ"></a>
## Choose a Harmony chord progression by seed

From develop 726c1ccf, Harmony requests and Provider inputs accept an optional 32-bit seed. In C major, `--plagal-ending --seed 4` gives C, Dm, F, C. Windows passed 113 JavaScript and 100 Python tests, with an extra TypeScript check normalizing negative zero to 0. Both SDKs produced identical 879-byte Core output with zero Validator diagnostics, and the existing OSTFP example read the same progression back. Both SDKs rejected invalid seeds and seed mismatches on adoption. Core serialization stayed the same. Formal release stayed on hold. [Using seeds](../../../MUSIC_GENERATION_ENGINE.md)

Next was passing the seed to a local separate-process Provider and checking equal results in both host languages.

<a id="tanh処理前後を独立wav検査で照合する"></a>
## Compare before and after tanh with independent WAV inspection

From develop 26ae1c00, local MCP tanh processing connects to a separate WAV inspector. Windows passed checks with the new DLL and an older hard-clip-only DLL. The new result covered three frames in windows of two and one. The first window's left peak was about 0.74985 and RMS about 0.63378, matching PCM read from WAV. The original WAV stayed byte-identical. GitHub Actions 47486504937 verified the DSP and CLAP jobs from the preceding milestone. Formal release stayed on hold. [Independent inspection example](../sdk/portable-dsp/README.md#compare-standalone-tanh-saturation)

Next was making a Harmony seed reproduce the same candidate in Music Generation Engine and verifying the seed on adoption.

<a id="ローカルmcpにtanhサチュレーションを追加する"></a>
## Add tanh saturation to local MCP

From develop 2a6b768d, MCP exposes `portable_dsp_wav_tanh_saturation` when the installed library provides it. Windows checks used three DLLs: with tanh, with only hard clipping, and from before both. The new tanh path matched direct CLI bytes with differing block sizes. Tests also checked hiding the tool for old libraries, rejecting an invalid ceiling and preserving existing WAVs. Formal release stayed on hold. [MCP invocation example](../sdk/portable-dsp/README.md#standalone-tanh-saturation-over-mcp)

Next was passing tanh output to a separate WAV inspector and checking peak and RMS against measured PCM.

<a id="tanhサチュレーションをpcm16-wavに適用する"></a>
## Apply tanh saturation to PCM16 WAV

From develop 9beb5812, a CLI applies standalone tanh to PCM16 WAV and provides a machine-readable description. Windows passed two tanh WAV tests, three existing hard-clip WAV tests and local MCP regressions. Drive 2, ceiling 0.5 and mix 0.5 measured ±20,439, ±10,335 and ±5,834, with byte-identical output for one- and two-frame blocks. A DLL predating tanh or an invalid mix produced no WAV. Formal release stayed on hold. [Tanh WAV CLI instructions](../sdk/portable-dsp/README.md#standalone-tanh-saturation-wav)

Next was making tanh WAV processing available over local MCP only with a supporting library.

<a id="ハードクリップとtanhの入出力を図で比較する"></a>
## Plot and compare the hard-clip and tanh transfer curves

From develop 686ed2a8, the procedure measures 257 points from −1 to +1 with the same installed Float32 library and draws an SVG with dry, hard-clipped and tanh curves. Input 0.25 produced 0.375 for hard clipping and about 0.315398544 for tanh, whose maximum absolute error against an independent exponential formula was about 2.97×10⁻⁸. Two Windows SVG generations matched byte for byte, with 257 points in each curve. Links from five READMEs and the figure's rendering were checked. Formal release stayed on hold. [Measured curves and reproduction command](../sdk/portable-dsp/README.md#measured-saturation-curves)

Next was reusing PCM16 processing for a tanh WAV CLI with machine-readable input and output.

<a id="独立pythonからtanhサチュレーションを使う"></a>
## Use tanh saturation from standalone Python

From develop 6baa8c43, Python exposes `TanhSaturator`. On Windows, the old and new installed DLLs passed three tanh, three hard-clip and three WAV tests. The example turned input ±0.25 into about ±0.315398544. With the old DLL, tanh was reported unavailable and hard clipping still worked. Standalone DSP and CLAP jobs in GitHub Actions 47485400039 also passed. The full documentation check still lacked translations. Formal release stayed on hold. [Python usage](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Next was measuring both operations with the same installed library and comparing the curves in an SVG.

<a id="独立c-apiからtanhサチュレーションを呼ぶ"></a>
## Call tanh saturation through the standalone C API

From develop 0ba6b21e, ABI 1 exports `portable_dsp_c_process_tanh_saturation`. Windows passed 14 native CTests and one installed-library C CTest. Checks covered symmetry at ±0.25, empty buffers and input preservation on nonfinite values. It retained all 38 existing exports and added only the new function. Formal release stayed on hold. [Using the C API](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Next was running from Python and measuring input-output curves for installed hard clipping and tanh.

<a id="独立cライブラリにtanhサチュレーションを追加する"></a>
## Add tanh saturation to the standalone C++ library

From develop 158df102, the wet signal can use a tanh curve with adjustable dry mix. Windows Clang 23.1.6 passed 14 native CTests and two installed-library CTests for hard clipping and tanh. The stereo tanh audition samples were ±0.7498323, ±0.3153985 and ±0.1780293. Checks covered splitting within a single build, planar buffers and stopping processing on nonfinite input. Formal release stayed on hold. [C++ settings and example](../sdk/portable-dsp/README.md#standalone-tanh-saturation)

Next was adding standalone tanh to the C ABI and checking compatibility with existing consumers.

<a id="ハードクリップ前後のピークとrmsを別のツールで比較する"></a>
## Compare peak and RMS before and after hard clipping with another tool

From develop 116936e7, an example passes the clipped WAV to a separate inspection process and returns peak and RMS over the same frame range. Windows local MCP tests passed on old and new DLLs. In the new-DLL stereo test the first two left frames went from peak 1.0 to 0.75 and RMS 0.790569 to 0.637377. The final frame was compared in its own window. The original WAV matched byte for byte. GitHub Actions 47484790251 passed standalone DSP jobs on three OSes including the preceding Python binding. Formal release stayed on hold. [Processing and measurement example](../sdk/portable-dsp/README.md#compare-standalone-hard-clip)

Next was reusing Float32 I/O validation and dry mixing to add standalone C++ tanh saturation.

<a id="ローカルmcpからハードクリップを呼ぶ"></a>
## Call hard clipping over local MCP

From develop e75a9e06, local MCP provides `portable_dsp_wav_hard_clip` when the standalone C library supports it. Windows checks used three DLL versions. The new DLL returned the same WAV and metadata as the direct CLI with different block sizes. Checks covered invalid ceilings, overwrite refusal and no tool exposure for old DLLs. Formal release stayed on hold. [Local MCP invocation](../sdk/portable-dsp/README.md#standalone-hard-clip-over-mcp)

Next was passing both WAVs to a separate inspector to compare peak and RMS changes.

<a id="pcm16-wavにハードクリップをかける"></a>
## Hard-clip a PCM16 WAV

From develop fb5bc8af, a CLI hard-clips PCM16 WAV with standalone Portable DSP and reports settings and results in JSON. Windows passed three WAV and three base-wrapper tests. With drive 2, ceiling 0.5 and mix 0.5, samples ±24,576, ±12,288 and ±6,144 matched across 1-, 2- and 4,096-frame blocks. Rejecting a truncated WAV left no output, and checks confirmed original preservation and no overwrite of existing output. Formal release stayed on hold. [WAV CLI usage](../sdk/portable-dsp/README.md#standalone-hard-clip-wav)

Next was exposing the operation in local MCP discovery only when the installed library provides the function.

<a id="独立pythonからハードクリップを使う"></a>
## Use hard clipping from standalone Python

From develop 675b2d3f, a Python standard-library example calls hard clipping in installed Portable DSP. Windows passed three hard-clip and four gain tests. Only the selected portion of the Float32 buffer changed, and invalid input left it intact. An earlier DLL reported the missing function while its existing gain still worked. Formal release stayed on hold. [Python example](../sdk/portable-dsp/README.md#standalone-hard-clip)

Next was adding a PCM16 WAV CLI so external tools could use the description and output of the same processing.

<a id="独立c-apiにハードクリップを追加する"></a>
## Add hard clipping to the standalone C API

From develop 4e14884c, C exposes `portable_dsp_c_process_hard_clip`. Windows passed 13 native CTests and one installed-library C consumer CTest. Checks covered stereo output, invalid ceilings and input preservation when a nonfinite value is present. All 37 existing exports stayed available and only the new function was added. ABI remains 1. Python bindings and hosted CI were separate checks. Formal release stayed on hold. [C API and settings](../sdk/portable-dsp/README.md#standalone-hard-clip)

Next was calling it from the standalone Python wrapper and checking old-library behavior and buffer bounds.

<a id="独立portable-dspでウェット信号をハードクリップする"></a>
## Hard-clip the wet signal with standalone Portable DSP

From develop a5cc9622, C++ processing supports drive, a wet ceiling and blending with the dry signal. Windows Clang 23.1.6 passed 13 native CTests and the installed-library standalone C++ test. Checks covered threshold, block splitting, per-channel I/O and input preservation with nonfinite values. In the example, input ±1 became ±0.75. With regenerated reference links, GitHub Actions 47483668296 passed isolated SDK package checks on three OSes. The Ubuntu full documentation check still had untranslated entries. Formal release stayed on hold. [Hard-clipping instructions](../sdk/portable-dsp/README.md#standalone-hard-clip)

Next was exposing the same processing through the C ABI and checking compatibility with existing exports.

<a id="生成した2小節のメロディーとベースを試聴する"></a>
## Audition two bars of generated melody and bass

From develop 5542fba9, an example converts eight lead and six bass notes from generated Core to sample positions and renders WAV with standalone Portable DSP. At 112 BPM bar two starts at frame 102,857 and the 48 kHz stereo PCM16 output has 205,714 frames. WAV bytes matched at 257- and 4,096-frame blocks, with silence at each bar end. Five Harmony and Phrase audition tests passed on Windows, including no output for empty Core. Real DAWs and other OSes were unverified. Formal release stayed on hold. [Audition instructions for two parts](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-phrase)

Next was implementing standalone Portable DSP hard clipping and verifying Float32 thresholds and block splitting.

<a id="mcpがライブラリごとに即時停止を公開する"></a>
## Expose immediate stopping per library in MCP

From develop feb5940c, the local monophonic, delay-send and polyphonic MCP tools probe the shared library's stop behavior before exposing `note-choke`. Windows checks covered a new DLL, a polyphonic DLL predating the event, and a monophonic-only DLL. On the new DLL all three tools produced PCM16 silent from frame 3. Older DLLs omit the event from their schemas and reject it with `invalid_request` without creating a WAV. Remote connections, real DAWs and other OSes were unverified. Formal release stayed on hold. [Local MCP instructions](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

Next was checking distribution CI after regeneration and preparing an example to audition generated Phrase melody and bass with standalone Portable DSP.

<a id="phrase-apiリファレンスから2小節の実行例を開く"></a>
## Open the two-bar example from the Phrase API reference

From develop 8e306e67, the Phrase API references for JavaScript, TypeScript and Python and their four reader editions were regenerated. After adding the example, CI had detected links in the index that still pointed to the old example. Local checks passed for the API index, 168 pages, 195 figures and 2,538 translation entries. Hosted CI for this commit was pending. Formal release stayed on hold. [Two-bar example](../../../MUSIC_GENERATION_ENGINE.md#sequence-two-phrase-bars)

Next was exposing immediate-stop events in MCP discovery according to what the shared library actually processes.

<a id="wavの発音プログラムで即時停止を使う"></a>
## Use immediate note stopping in a WAV note program

From develop 715593a5, note JSON `note-choke` affects WAV output, and `--describe LIBRARY` reports events supported by the actual shared library. Ten Windows WAV tests and existing MCP regressions passed. The new DLL stopped at frame 3. With an older DLL the description listed only existing events, and a rejected render did not create WAV output. Dynamic MCP exposure remained for later. CI after adding the two-bar example found that the reference index needed regeneration. Formal release stayed on hold. [WAV instructions](../sdk/portable-dsp/README.md#sine-voice-program-wav)

Next was regenerating the API reference with the new example, then reflecting each library's event support in MCP discovery.

<a id="独立python音源からノートを即時停止する"></a>
## Stop notes immediately from the standalone Python instrument

From develop 5154f817, Python `SineEvent` supports `note-choke`. Windows passed six monophonic, four polyphonic and eight existing WAV tests. A releasing note stopped at the selected frame, and a one-voice pool could start the next note at the same frame. An older ABI 1 DLL rejected the event with output unchanged and still processed ordinary notes afterward. WAV JSON and MCP exposure and CLAP integration were deferred. Formal release stayed on hold. [Standalone Python instructions](../sdk/portable-dsp/README.md#python-sine-voice)

Next was detecting whether a separately installed shared library supports the event without touching an active instrument.

<a id="インストール済みsdkで2小節の作例を検証する"></a>
## Verify the two-bar example with installed SDKs

From develop d2fd1bad, distribution verification runs the two-bar example with separately installed npm packages and Python wheels. Local Windows distribution verification finished successfully, checking matching bytes and no output when bar two fails. Earlier GitHub Actions run 47481816902 passed Windows CLAP and isolated SDK package checks on three OSes. Hosted CI for the new example was pending. Ubuntu's full documentation check still had missing translations. Formal release stayed on hold. [CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481816902)

Next was testing immediate note stopping in the standalone Portable DSP Python wrapper.

<a id="c-abiからもノートを即時停止する"></a>
## Stop a note immediately through the C ABI

From develop c5acbae0, the monophonic and polyphonic C instruments accept `PORTABLE_DSP_C_SINE_NOTE_CHOKE`. Windows passed 12 native CTests and eight existing Python WAV tests. The C example confirmed silence from the selected frame, voice reuse in that frame and rejection of a nonzero gain. The 37 DLL exports matched across versions. The older DLL rejected the event without overwriting output, and the updated DLL stopped at frame 3. Python wrapper and CLAP integration and other OS checks were deferred. Formal release stayed on hold. [Using the instrument from C](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

Next was adding the same event to the standalone Python wrapper.

<a id="独立c音源にノートの即時停止を追加する"></a>
## Add immediate note stopping to the standalone C++ instrument

From develop f3e9f611, `note_choke` immediately stops a playing or releasing note at its sample frame. A pool can reuse the freed voice for a later event on the same frame. Windows Clang 23.1.6 passed 12 CTests including existing C ABI examples. Checks covered the stop position, other IDs, preservation on invalid input and one-voice reuse. C ABI and CLAP exposure and other OS results remained separate work. Formal release stayed on hold. [Standalone C++ API usage](../sdk/portable-dsp/README.md#sine-voice-pool)

Next was adding this event while preserving compatibility with the existing C ABI.

<a id="1小節のphraseを2小節のアレンジにつなぐ"></a>
## Chain one-bar Phrases into a two-bar arrangement

From develop 14891bd2, a Core example generates C and F bars in order. Lead, bass and drums go into separate empty clips for each bar, and bar two builds from validated Core after bar one. On Windows both SDKs wrote identical 4,311-byte output and Core Validator returned zero diagnostics. Two tests using both languages checked the positions of all 38 events and that an invalid second-bar clip produced no intermediate Core. Multi-bar OSTFP transactions and live external Providers remained separate work. Formal release stayed on hold. [Two-bar example](../../../MUSIC_GENERATION_ENGINE.md#sequence-two-phrase-bars)

Next was checking Windows CLAP and SDK distribution CI and verifying the two-bar example against independently installed SDKs.

<a id="windowsのclapビルドとharmonyの改行別照合を修正する"></a>
## Fix the Windows CLAP build and verify Harmony with both newline styles

At develop cebae3ae, the standalone WAV jobs passed on Ubuntu, Windows and macOS. Disabling Windows header macro expansion fixed the CLAP reference-host compilation error seen in CI. On local Windows Clang, eight CLAP CTests and 33 independent eight-voice validator checks passed, with 11 skips and no warnings. The Harmony byte checks now verify 879 LF bytes and 895 CRLF bytes to match SDK newline preservation. Seventeen targeted tests per language passed in JavaScript and Python. Updated hosted results were pending. A separate all-language documentation check had untranslated entries. Formal release stayed on hold. [Standalone WAV CI results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47481581072)

Next was checking the updated Windows results and using the existing API to determine when one-bar Phrase candidates can be chained safely.

<a id="windowsとmacosのciで単体zipからwav合成を検証する"></a>
## Verify WAV synthesis from the standalone ZIP in Windows and macOS CI

From develop 0b07f9d5, Windows and macOS jobs extract the standalone source ZIP and test WAV synthesis against an installed C ABI. On local Windows, Clang 23.1.6 and MinGW DLL naming passed eight checks using the workflow's steps. GitHub Actions run 47479999418 confirmed the existing Ubuntu standalone ZIP, WAV and MCP jobs passed. Hosted MSVC and macOS results were pending. Separate Windows CLAP verification failed to compile at three `std::min` sites in a reference host including `windows.h`. Formal release stayed on hold. [Ubuntu verification results](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47479999418/job/145548411275)

Next was fixing the Windows build in `sdk/portable-dsp/examples/clap/host_test.cpp` and checking the WAV and CLAP GitHub Actions results.

<a id="wav合成のイベント領域をブロック単位で確保する"></a>
## Allocate WAV synthesis event storage by block

From develop dd5d55d7, the standalone Portable DSP WAV renderer sizes native storage to the busiest block. On Windows the old version rejected 1,024 spread-out events with 4,096 bytes. After the fix, 16- and 64-frame blocks produced the same expected PCM. Packing those events into one block was rejected without creating output. Eight WAV tests and local MCP regressions passed. Both audition WAVs again matched their previous SHA-256 with 4,096 bytes. Other OSes and real DAWs remained unverified. Formal release stayed on hold. [Standalone DSP WAV synthesis](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

Next was checking which OS CI jobs ran the same WAV tests against installed Portable DSP and filling the gaps.

<a id="終止形と調を選んでportable-dspで試聴する"></a>
## Choose a cadence and key to audition with Portable DSP

From develop 9438eced, the audition example accepts `--ending` and `--mode`. Three Windows tests passed. The standalone Portable DSP C ABI rendered C, Am, F, C and Am, F, Dm, Am as separate eight-second stereo PCM16 WAVs at 48 kHz. Each WAV matched byte for byte with 257- and 4,096-frame blocks, with silence at every bar ending. The default C, F, G, C kept its previous SHA-256. The old 4,096-byte limit failed to initialize the pool on this machine, so the instructions were updated to the verified 65,536 bytes. Other OSes and real DAWs remained unverified. Formal release stayed on hold. [Reproducing the audition](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was measuring the maximum event count in a single block in `sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py` so long, sparse programs could run under the same memory limit.

<a id="和声候補で下属和音から主和音に着地する"></a>
## End a Harmony candidate from subdominant to tonic

From develop 4225d969, Harmony `ending` supports `plagal`. Built-in progressions use C, Am, F, C in C major and Am, F, Dm, Am in A natural minor. For built-in and custom Providers, generation and application check the subdominant in bar three and tonic in bar four. Windows passed the TypeScript build, 112 JavaScript and 99 Python tests. Both SDKs produced matching 879-byte Core files without Validator diagnostics and read the same chords and positions back from the existing OSTFP example. Live AI and real DAWs were unverified. Formal release stayed on hold. [Harmony generation instructions](../../../MUSIC_GENERATION_ENGINE.md)

Next was choosing cadence and mode in `examples/sdk/preview-generated-harmony.py` and comparing them by listening to standalone Portable DSP WAV output.

<a id="単体ソースzipからclapのビルドまで検証する"></a>
## Verify the CLAP build from the standalone source ZIP

The standalone ZIP from develop 7b9e8d47 contains 107 files. Checksums and 31 distinct README local links were checked after extraction. From outside the checkout, Windows built the library and optional CLAP module and passed 11 library and eight CLAP CTests. Ubuntu standalone CI now builds the ZIP, extracts it and checks checksums instead of copying the working tree. Ubuntu CI after this change was unconfirmed. Formal release stayed on hold. [Standalone ZIP and build instructions](../sdk/portable-dsp/README.md)

Next was adding a subdominant-to-tonic ending to Harmony candidates while retaining compatibility with existing ending choices.

<a id="portable-dspの単体ソースzipを作る"></a>
## Build a standalone Portable DSP source ZIP

From develop 9ee7d19f, `python tools/package_source.py --portable-dsp` packages committed source, the MIT license and examples into a standalone ZIP. Two builds from one commit gave matching hashes. Windows extraction outside the checkout passed 12 library, eight standalone C++ and one standalone C CTests. The existing `--edition` ZIP for the same commit matched the previous packager byte for byte. All 38 README local links were checked. The ZIP was only built locally. Formal release stayed on hold. [Standalone build instructions](../sdk/portable-dsp/README.md)

Next was rebuilding from a commit containing the change and checking that the README FIR diagram opens from the archive alone.

<a id="テンポが途中で変わるコード進行を試聴する"></a>
## Audition a chord progression with a tempo change

From develop 3eab2eb4, tempo segment lengths accumulate as fractions. Changing from 120 to 90 BPM midway through the second bar gave exact chord starts at 0, 96,000, 208,000 and 336,000 frames. Two Windows clock tests passed and checked rejection when a boundary fell between samples. The 464,000-frame stereo WAV matched byte for byte at 257- and 4,096-frame blocks. Formal release stayed on hold. [Audition example and tempo change](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was building a local standalone Portable DSP source ZIP and verifying build and use outside the OSTF repository.

<a id="8ボイス音源の処理時間を参照ホストで測る"></a>
## Measure eight-voice instrument timing in the reference host

From develop e09fcfe1, the same audio can be timed for 20,000 blocks per path through standalone API and CLAP at 48 kHz with 256-frame blocks. Three Windows Core i5-6600 runs with eight active CLAP notes had medians of 23.8–24.0 µs and 99th percentiles of 62.2–148.3 µs. Each run had 29–34 blocks exceed the 5.333 ms buffer period, and the active-note CLAP maximum was 17.456 ms. Direct and CLAP outputs matched. Eight CLAP CTests passed. Measurements used an ordinary reference-host thread and real DAWs were unverified. Formal release stayed on hold. [Reproduction steps and measurements in four languages](../sdk/portable-dsp/README.md#measure-polyphonic-clap)

Next was checking the Harmony audition clock with tempo changes to verify mapping from OSTF Source Tick to standalone DSP sample frames.

<a id="独立した8ボイスのclap音源を追加する"></a>
## Add a standalone eight-voice CLAP instrument

From develop c2235cf1, a separate CLAP ID identifies a module using eight voices from installed Portable DSP. The first Windows build failed to load because it lacked a static-link setting. After correcting that, all eight CLAP CTests passed. The host checked A4 and E5 together, releasing only one, retaining the waveform when adding a ninth note, and gain restoration. The independent polyphonic validator gave 33 passes, 11 skips and zero failures or warnings. Real DAW operation and load were unmeasured. Formal release stayed on hold. [Eight-voice instrument specification](../sdk/portable-dsp/README.md#clap-polyphonic-sine-instrument)

Next was timing direct instrument and CLAP adapter processing on repeated 256-frame blocks in the reference host.

<a id="同時発音数を超えたときの処理を選べるようにする"></a>
## Choose a policy for voice overflow

From develop 1f41902e, C++ voice allocation can retain playing notes and skip only new note-ons at capacity. It reports the skipped count. Windows passed 12 CTests. In the one-voice test, skipping two requests exactly matched rendering only accepted events. Invalid events rejected their block without changing count or output. The default and C ABI still reject the whole block. Formal release stayed on hold. [API for voice capacity policies](../sdk/portable-dsp/README.md#sine-voice-pool)

Next was connecting this policy to polyphonic CLAP and checking load and playback as a module separate from the monophonic preview.

<a id="生成したコード進行を独立dspで試聴する"></a>
## Audition a generated chord progression with standalone DSP

From develop 4dab0eec, the app converts adopted Core chords C, F, G and C into 24 note-on and note-off audition events. At 120 BPM, PPQ 960 and 48 kHz, it mapped chord starts to exact sample frames and checked silence after each chord. Three-voice standalone DSP on Windows produced a 384,000-frame stereo WAV of 1,536,044 bytes, identical at 257- and 4,096-frame blocks. Tempo changes and real DAW playback were outside this test. Formal release stayed on hold. [Playback path and audition in four languages](../../../MUSIC_GENERATION_ENGINE.md#audition-generated-harmony)

Next was scoping a module for these multiple voices separate from the existing monophonic CLAP preview.

<a id="ローカルmcpから複数ボイスで和音を鳴らす"></a>
## Play a polyphonic chord over local MCP

From develop 97e8bc12, the tools include `portable_dsp_wav_sine_voice_pool`. The current Windows DLL rendered a one-second chord matching the CLI byte for byte. Checks covered input and output schemas, voice and memory errors, and overwrite refusal. Monophonic DLLs and DLLs without instrument support keep the tool hidden. Formal release stayed on hold. [MCP fields and example](../sdk/portable-dsp/README.md#render-sine-voice-pool-over-mcp)

Next was converting a Music Generation Engine progression to note events in the app and checking audition through standalone DSP.

<a id="jsonの複数ノートを一つのpcm16-wavにする"></a>
## Render multiple JSON notes to one PCM16 WAV

From develop ab8aca1f, `--voice-pool` processes absolute-frame note lists with multiple voices. The one-second 48 kHz stereo example includes three note-ons for C, E and G and three separate note-offs. Windows produced identical WAV bytes with blocks of 257 and 4,096 frames. Seven direct WAV tests and current MCP regressions passed. Failed allocation of the third note left no output file. Formal release stayed on hold. [JSON and command example](../sdk/portable-dsp/README.md#render-sine-voice-pool-wav)

Next was letting local MCP detect polyphonic DLLs and expose a tool separate from the monophonic command.

<a id="pythonの独立アプリから複数ボイスを呼び出す"></a>
## Call a polyphonic instrument from an independent Python application

From develop eff80eb7, Python can call `SineVoicePool` through standard-library ctypes. Windows passed three pool tests, four monophonic tests, six WAV tests and local MCP regressions with the current DLL. With two notes sounding, one voice can be released and reused. A block rejected for lack of free voices preserves state and output. With an older monophonic-only ABI 1 DLL, the single voice stays usable and the missing pool is reported explicitly. Formal release stayed on hold. [Python example in four languages](../sdk/portable-dsp/README.md#python-sine-voice-pool)

Next was a command and test example that renders overlapping notes at absolute JSON frame positions to polyphonic PCM16 WAV.

<a id="複数ボイスの音源をc-abiから使う"></a>
## Use a polyphonic instrument through the C ABI

From develop d4076e03, C ABI 1 adds creation, rendering, reset and destruction for multiple voices. Windows passed 12 library CTests and one independent C installation test. The C example checked two simultaneous notes and reuse after release. Exceeding capacity or memory bounds left output unchanged. The Windows DLL retained 33 existing exports and added four. Formal release stayed on hold. [C ABI and example](../sdk/portable-dsp/README.md#c-abi-sine-voice-pool)

Next was calling the same voice pool from Python and detecting older monophonic-only DLLs.

<a id="cの音源に同時発音数とノートidによるボイス割当を追加する"></a>
## Add polyphony and note-ID voice allocation to the C++ instrument

From develop 4bfd664f, `SineVoicePool` assigns free voices by note ID and reuses them after release. Voice count, event capacity and memory are configured during preparation. Exhausted capacity or invalid events reject a block with playback state and output unchanged. Windows passed 12 library and eight independent installed-consumer CTests. All samples matched the fixed three-voice example. Checks covered planar output, release across blocks and retriggering the same ID. Worst-case processing time was unmeasured. Formal release stayed on hold. [C++ API and usage](../sdk/portable-dsp/README.md#sine-voice-pool)

Next was exposing the same allocation through the standalone C ABI while retaining existing ABI 1 symbols.

<a id="独立したcアプリで3音の和音を鳴らす"></a>
## Play a three-note chord from an independent C++ application

From develop a96cbd0b, a runnable example plays C4, E4 and G4 on three `SineVoice` instances and releases them by note ID. Over 128 frames at 48 kHz, whole-buffer processing and 17-frame blocks matched at every sample and matched the amplitudes and envelope formulas for each note. Windows passed eight standalone application CTests. WAV regression was skipped for this run. Automatic allocation and voice reuse remained for later. Formal release stayed on hold. [Chord note and release diagram and example](../sdk/portable-dsp/README.md#mix-three-instrument-voices)

Next was designing allocation and release for multiple voices as a replacement for fixed assignment per note.

<a id="2言語のホストから同じharmony-providerを使う"></a>
## Use the same Harmony Provider from hosts in two languages

From develop f9e9cef3, the Python host can use the same out-of-process Harmony Provider. Both Windows cross-host tests passed. Core with adopted C, F, Dm and G candidates had the same SHA-256 in both languages. Each host rejected mismatched reply IDs, incorrect endings, oversized output and timeouts. Python reads stdout up to a limit and terminates an over-limit process. Live AI connectivity and other systems were unverified. Formal release stayed on hold. [Runnable examples in four languages](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was combining multiple standalone Portable DSP voices in C++ to verify chord playback and individual note-offs.

<a id="clap音源の出力ゲインを保存復元する"></a>
## Save and restore CLAP instrument output gain

From develop 954ab220, the standalone CLAP instrument saves output gain in a 12-byte state stream and can restore it in another instance. Checks covered short reads and writes, truncated input, module identity, invalid values and extra trailing bytes. In-process automation did not overwrite the restored value, and it took effect on the next A4 note. The gain effect kept its existing state bytes. Windows passed six CLAP CTests. The independent validator reported 33 passes, 11 skips and zero failures or warnings. Real DAW persistence was unverified. Formal release stayed on hold. [State format in four languages](../sdk/portable-dsp/README.md#clap-sine-instrument)

Next was returning to Music Generation Engine to verify how a Python host can use the same external Harmony Provider JSON.

<a id="clap音源にホストから操作できる出力ゲインを追加する"></a>
## Add host-controlled output gain to the CLAP instrument

From develop c5c8297a, the standalone CLAP instrument exposes `Output Gain` from 0 to 1. The dynamic host sent MIDI and gain events in one block. It checked simultaneous changes on both channels, last value winning at the same position, updates outside processing, rejection of out-of-range events and phase after unmuting. Windows passed six CLAP CTests. clap-validator 0.4.1 reported 28 passes, 16 skips and zero failures or warnings. Real DAWs and preset saving were unverified. Formal release stayed on hold. [Instrument and output gain](../sdk/portable-dsp/README.md#clap-sine-instrument)

Next was saving output gain to CLAP state and restoring it to a new instrument instance using the dynamic host.

<a id="別プロセスのharmony候補を既存のsdkで検証する"></a>
## Validate Harmony candidates from another process with the existing SDK

From develop 9a758baa, a JavaScript host example sends limited key and meter context to an independent Python process and validates the four returned degrees as an existing Harmony Provider. The host retains the original score bytes, identifiers and protected ranges. Windows passed the example and two regressions, yielding C, F, Dm and G. The host rejected mismatched correlation IDs, incorrect endings, output larger than 4 KiB and a three-second timeout. Public APIs and normative schemas required no change. Live service connections and other systems were unverified. Formal release stayed on hold. [Design diagram and reproducible steps in four languages](../../../MUSIC_GENERATION_ENGINE.md#local-harmony-provider)

Next was reviewing parameter exposure for the standalone Portable DSP CLAP instrument and verifying its first host-controlled operation.

<a id="ローカルmcpで音源とディレイを一度に処理する"></a>
## Process an instrument and delay together over local MCP

From develop 3107789b, local MCP offers `portable_dsp_wav_sine_delay_send` with a note list and delay settings. Windows passed stdio regressions on the current DLL, separate WAV inspection and tests with two older DLLs. The eight-frame example gave identical WAV bytes with one-frame MCP blocks and three-frame direct CLI blocks. Checks covered out-of-range delay or gain, overwrites, paths outside the audio folder and hiding the tool with older libraries. Formal release stayed on hold. [Arguments and instructions in four languages](../sdk/portable-dsp/README.md#mix-sine-delay-send-over-mcp)

Next was scoping a local process connection for external Music Generation Engine Providers that can reuse candidate generation and validation.

<a id="pythonから音源とディレイを一つのwavへ書き出す"></a>
## Export an instrument and delay to one WAV from Python

From develop ff5b2ca3, the C ABI instrument and fixed delay can sum direct sound and return before writing PCM16. Six Windows direct-render tests and existing MCP regressions passed. The eight-frame output matched the C++ example. Checks covered clipping after mixing and refusal of invalid gain and overwrites. A one-second stereo example with 1,920 frames of delay produced the same WAV with blocks of 257 and 4,096 frames. CI on other systems was unconfirmed. Formal release stayed on hold. [Machine-readable input, output and instructions](../sdk/portable-dsp/README.md#render-sine-delay-send-wav)

Next was exposing the mix as a separate local MCP tool so callers could choose either instrument-only rendering or a mix with delay.

<a id="独立アプリで音源とディレイをミックスする"></a>
## Mix an instrument and delay in a standalone application

From develop 89400a3a, a C++ example using installed Portable DSP mixes direct sound and delay return. All samples matched when processing eight stereo frames at 48 kHz together or in blocks of 3, 3 and 2. Both channels were −0.375 at frame 3 and only the 0.125 delay return remained at frame 7. Eight standalone application CTests passed with Windows Clang 23.1.6, including WAV regression. CI on other systems was unconfirmed. Formal release stayed on hold. [Signal flow and runnable example](../sdk/portable-dsp/README.md#mix-a-voice-with-delay)

Next was to reproduce the same processing with the installed C ABI and existing Python WAV tools before extending the MCP command.

<a id="clapリミッターで非正規化数を処理しホスト設定を復元する"></a>
## Handle subnormals and restore host settings in the CLAP limiter

From develop ff33986d, Float32 subnormals are treated as zero only inside the x86-64 audio callback. Windows clap-validator 0.4.1 reproduced a 3.22× slowdown warning once in five pre-fix runs, and in none of five post-fix runs. The new host test failed before the fix and afterward confirmed silence after latency and restoration of floating-point settings on success and failure. Six CLAP and 11 standalone library CTests passed. Other CPU architectures and actual DAW load were unmeasured. Formal release stayed on hold. [CLAP limiter specification](../sdk/portable-dsp/README.md#clap-lookahead-limiter)

Next for standalone Portable DSP was an example routing the voice to existing effects and a mixer, with processing boundary checks.

<a id="ostfpにリードベースドラムをまとめて反映する"></a>
## Apply lead, bass and drums together to OSTFP

From develop 41fe89be, TypeScript/JavaScript and Python can apply Phrase candidates together to an existing OSTFP. The API preserves three mixer routes and attachments while updating Manifest hash references for Score and Production. It rejects mismatched ZIP or embedded Core, changes to the third candidate, and projects with Audio Model. On Windows the TypeScript build and 111 JavaScript and 98 Python tests passed. Both 5,975-byte outputs matched and Validator returned zero diagnostics. Formal release stayed on hold. [Example and API guide in four languages](../sdk/API_REFERENCE.md#generate-and-apply-one-three-part-phrase)

Next was retesting subnormal-signal processing in the standalone CLAP limiter with clap-validator to reproduce the earlier warning. Networked Providers and multi-bar Phrase work remained for later.

<a id="別のローカルmcp接続で発音と無音の区間を測る"></a>
## Measure notes and silence over a separate local MCP connection

From develop 2b0078ab, a runnable example passes the WAV name from the renderer to an independent inspection server. Windows passed all MCP regressions and four direct-render tests. The eight-frame test checked per-channel peak, peak position and RMS. The one-second example matched the direct CLI WAV. Of 20 windows of 50 ms, 450–500 ms and 950–1,000 ms had zero peak and RMS. Both sounding intervals peaked at 0.25. Linux CI results were unconfirmed. Formal release stayed on hold. [Instructions and measurement chart in four languages](../sdk/portable-dsp/README.md#inspect-sine-voice-over-mcp)

Next was reviewing Melody adoption in `sdk/typescript/src/package.ts` and `sdk/python/src/ostf_sdk/_package.py` and scoping adoption of all three Phrase parts into OSTFP while preserving routing.

<a id="ローカルmcpから発音リストをwavにする"></a>
## Render a note list to WAV over local MCP

From develop 60ef12a6, the existing stdio adapter offers `portable_dsp_wav_sine_voice` with the note list as a JSON argument. Windows MCP tests passed with the current DLL and two older ABI 1 DLLs. Eight stereo frames matched the direct CLI WAV byte for byte. The tool rejected overwrites and paths outside the audio directory and stayed undiscoverable with old DLLs. Formal release stayed on hold. [Local MCP guide](../sdk/portable-dsp/README.md#sine-voice-program-over-mcp)

Next was connecting the existing separate WAV inspector so the caller could measure generated samples over another connection.

<a id="jsonの発音リストを単独でwavに書き出す"></a>
## Export a JSON note list to WAV with a standalone tool

From develop 6d2b2353, a standalone CLI takes note events at absolute sample frames and returns PCM16 WAV and a machine-readable result. Windows passed four targeted tests, 27 existing PCM16 tests and MCP regression checks. The one-second stereo example at 48 kHz had 48,000 frames, four events and 192,044 bytes, with matching WAV output at block sizes 257 and 4,096. Checks covered event order, empty WAV, invalid plans, duplicate JSON keys and preserving existing files. [Command and JSON example in four languages](../sdk/portable-dsp/README.md#sine-voice-program-wav)

Next was accepting the same JSON through local MCP arguments and checking that byte output matches the CLI. Formal release stayed on hold.

<a id="独立したpythonアプリで単音音源を使う"></a>
## Use a monophonic instrument in an independent Python application

From develop f8658da6, a runnable example calls the Portable DSP monophonic instrument via Python's ctypes. Four Windows instrument tests passed, including reporting missing instrument symbols on older ABI 1. The installed DLL generated eight frames at the expected amplitudes. The 31 existing effect tests using the shared wrapper and the MCP regressions passed. Two optional tests for another older DLL were skipped. [Python API and instructions](../sdk/portable-dsp/README.md#python-sine-voice)

Next was writing standalone PCM16 WAV from a machine-readable note list with absolute frame positions. Formal release stayed on hold.

<a id="独立したcアプリから単音音源を呼ぶ"></a>
## Call a monophonic instrument from an independent C application

From develop 3c60d6c4, C ABI 1 gained instrument creation, rendering, reset and destruction. Windows Clang 23.1.6 passed 11 library CTests and one C consumer CTest using installed files only. The DLL retained 29 symbols and exported four more. The C example verified stereo note onset and release, rejection at Nyquist, event capacity limits and unchanged output on invalid events. [C API and example in four languages](../sdk/portable-dsp/README.md#c-abi-sine-voice)

Next was using the same instrument from Python and checking detection of instrument support on older ABI 1 libraries. Formal release stayed on hold.

<a id="独立clapインストラメントでmidiから発音する"></a>
## Play notes from MIDI in a standalone CLAP instrument

From develop d5562c4a, a standalone stereo CLAP instrument uses installed Portable DSP. Windows Clang 23.1.6 with CLAP 1.2.7 passed six CTests covering A4 at 48 kHz, ignoring note-off on a different channel, velocity-zero release and reset. The initial validator run found the instrument could not activate at low rates. After the fix it worked at 8 kHz and skipped only notes at or above Nyquist. clap-validator 0.4.1 reported 19 passes, 25 skips and zero failures or warnings for the instrument. [MIDI input and instrument source in four languages](../sdk/portable-dsp/README.md#clap-sine-instrument)

Production DAWs and real-time performance were unverified. The existing CLAP limiter passed CTest again and the independent validator issued one slowdown warning on subnormal inputs. Next was the instrument C ABI, with the slowdown to be checked separately. Formal release stayed on hold.

<a id="単音音源をチャンネル別バッファーに出力する"></a>
## Render a monophonic instrument to separate channel buffers

From develop 81811b6e, `SineVoice` supports planar Float32 output. Windows Clang 23.1.6 passed 11 library CTests and six independent consumer CTests using the installed library. Both layouts matched, with phase, note onset and release preserved when switching between blocks. Aliased buffers, mismatched channel counts and null channels were rejected with output unchanged. [Planar output example](../sdk/portable-dsp/README.md#standalone-sine-planar)

Next was a standalone CLAP instrument with this output path, tested using MIDI events from a host. Formal release stayed on hold.
