<a id="開発引き継ぎ記録"></a>
# Development and verification log

[![English](../../../images/nav/lang-en.svg)](PROGRESS-021.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/PROGRESS-021.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/PROGRESS-021.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/PROGRESS-021.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../PROGRESS.md)

[All entries](PROGRESS.md) · 2001–2024

<a id="開発記録19012000を参照できるようにする"></a>
## Restore navigation to development entries 1901–2000

From `21d5e8e3` on develop, the four history indexes link to entries 1901–2000. The Japanese page keeps the original notes and the English page shows the verification record captured at the time. The Spanish and Simplified Chinese pages provide summaries with links to the detailed evidence in the same commit. Next, reconcile the remaining history pages and existing links. [History index](PROGRESS.md)

<a id="最近の開発記録を4言語で復元する"></a>
## Restore recent development records

From `784500a1` on develop, the reader can regenerate a selected archive without renumbering earlier pages. Entries 2001–2023 cover Portable DSP, Phrase auditioning and Tools persistence, and are linked from all four indexes. Earlier index rows remain intact. The next step is to verify remaining history archives the same way. [History index](PROGRESS.md)

<a id="portable-dspの4言語マニュアルを揃える"></a>
## Align the four Portable DSP manuals

From `d87902be` on develop, all four manuals cover band-pass, notch, bell EQ, 24-bit WAV, MCP format discovery and OSTFP replay. The check matched 321 code blocks, 231 source anchors and 351 local links, including language navigation. The maintained manuals now require source code and anchor parity. The preceding Windows and macOS distribution and Portable DSP CI passed. Ubuntu stopped at the repository-wide translation check: 14,365 of 49,503 collected segments were missing. Next, reconcile the generated development history with the existing readers. [Portable DSP manual](../sdk/portable-dsp/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47595295605/job/145910742462)

<a id="sdkの4言語apiリファレンスを再生成する"></a>
## Regenerate the SDK API readers

From `02e56c56` on develop, reviewed text covers saved device automation, generation Providers, meter and candidate checks. The 164 generated pages had no missing translations and passed checks on API names, examples, language switches and 63,331 local links. The four operation guides add six freeze summaries and link to the complete original contracts and examples. Portable DSP and Windows and macOS distribution passed; Ubuntu stopped at the global translation check. The full operation guide and history still need work. Next, reconcile the Portable DSP manual. [API reference by language](../../../../sdk/reference/README.md) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47594242484/job/145907410127)

<a id="music-generation-engineの4言語資料を文書索引につなぐ"></a>
## Link the four Music Generation Engine editions

From `2f07cc3a` on develop, the four existing editions became one document in reader generation. Removing duplicate source entries reduced missing catalog segments from 18,802 to 15,946. The check covered four indexes, language buttons, ten shared anchors, local links and generated API links to each language. Missing translations, stale examples and ungenerated history remain. Restore the other readers from the catalog collection. [Design proposal](../../../MUSIC_GENERATION_ENGINE.md)

<a id="wavツールの対応形式をmcpから取得する"></a>
## Discover WAV formats through MCP

From `2e2545ae` on develop, `tools/list` exposes input and output formats for filters and the standalone WAV tools. Both Windows server tests passed. They identified 24-in-32 PCM as input-only and inspection as having no output format. Ubuntu Portable DSP passed the preceding 24-in-32 check. With API links fixed, Windows and macOS distribution passed. Ubuntu packaging passed, then localization stopped with 18,715 missing segments. Next, compare the gap with the previous catalog. [Format discovery](../sdk/portable-dsp/README.md#discover-input-and-output-wav-formats) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593450748/job/145904919802)

<a id="32ビット枠に格納された24ビットwavを処理する"></a>
## Filter 24-bit WAV in a 32-bit container

From `b9d4fe74` on develop, five WAV filters accept 24 valid bits in 32-bit WAVE_FORMAT_EXTENSIBLE PCM. They write packed PCM24 and report `sourceContainerBits: 32`. On Windows Python 3.12, equivalent packed and 24-in-32 inputs produced identical CLI and MCP output. Full-width PCM32, nonzero padding and truncated input were rejected without output. Prior and current DLL tests passed. Next, check GitHub Actions and align the format descriptors with existing WAV tools. [Usage guide](../sdk/portable-dsp/README.md#filter-24-bit-recordings-stored-in-a-32-bit-wav)

<a id="python-apiリファレンスのサンプル参照を更新する"></a>
## Refresh Python API example links

From `3e684023` on develop, regeneration moved the example line links for `inspect_native_ostfp_candidate` and `render_portable_dsp_serial`. Windows reproduced the distribution failure before the change and passed the read-only `tools/check_public_api_index.mjs` check afterward. Next, check hosted distribution and PCM24. [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="ハイパスとローパスで24ビットwavを処理する"></a>
## Process PCM24 with high-pass and low-pass

From `d7f8a48f` on develop, high-pass and low-pass use packed PCM24. In a 481-frame stereo Windows test, low-pass preserved signed DC below one PCM16 step and high-pass removed it. Outputs matched byte for byte across 256-frame CLI and 127-frame MCP blocks on both DLLs. Portable DSP CI passed. Distribution detected stale generated Python audio API text; investigate with `tools/check_public_api_index.mjs`. [Usage guide](../sdk/portable-dsp/README.md#apply-a-low-pass-to-a-pcm16-or-pcm24-wav) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463708) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47593003755/job/145903463942)

<a id="3種類のフィルターで24ビットwavを処理する"></a>
## Process PCM24 through three WAV filters

From `2d9cb5e6` on develop, bell EQ, notch and band-pass added packed PCM24 to CLI and local MCP. The mono Windows signal below one PCM16 step was retained by band-pass, with identical results across 257- and 1024-frame blocks. Checks also covered odd RIFF padding, byte-identical 0 dB bell bypass, notch attenuation and no output from truncated data. PCM16 tests passed on both DLLs and Ubuntu passed the band-pass OSTFP replay. Next, reuse the I/O for cutoff filters. [PCM24 usage](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47592487054/job/145901833356)

<a id="バンドパスをostfpに保存して再生する"></a>
## Replay a band-pass in OSTFP

From `45ca264b` on develop, the existing Biquad comparison gained `--band-pass`. On Windows, Python and JavaScript matched all 4,800 stereo Float64 frames at 48 kHz, and Float32 rounding matched the C ABI. At Q 5, gain was 0.000 dB at 1200 Hz and −28.092 dB at 6000 Hz. Both Validators reported zero diagnostics and all three existing Python comparisons passed. Next, check Ubuntu and evaluate reuse of PCM24 I/O. Independent DAW replay remained unverified. [Comparison procedure](../sdk/portable-dsp/README.md#band-pass-biquad-project)

<a id="バンドパスをwavとローカルmcpから使う"></a>
## Expose the band-pass to WAV and MCP

From `c40c753e` on develop, the PCM16 WAV CLI and MCP `portable_dsp_wav_band_pass` isolate a selected band. Windows stereo at 48 kHz measured 0.000 dB at 1200 Hz and −28.099 dB at 6000 Hz. CLI at 1024 frames and MCP at 257 produced identical WAVs. Invalid values, no overwrite and absence on the old DLL were checked. Native CI passed on Ubuntu, Windows and macOS. Next, add OSTFP replay in `examples/sdk/compare-high-pass-biquad.py`. [WAV and MCP](../sdk/portable-dsp/README.md#apply-the-band-pass-to-a-wav-or-over-local-mcp) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591945506)

<a id="portable-dspで周波数帯を取り出す"></a>
## Design a band-pass in Portable DSP

From `7ccea7f8` on develop, C++, the C ABI preview and Python gained a band-pass designer. Windows Release passed 14 native tests and nine Python tests with each DLL. At 48 kHz and Q 5, the 1200 Hz center was 0 dB within tolerance and 6000 Hz retained less than 5% amplitude. Float32 output matched at 257 and 1024 frames. Invalid C settings preserved existing coefficients. Earlier notch OSTFP and MCP checks passed on Ubuntu and WAV jobs completed on Windows and macOS. Next, verify hosted band-pass and connect WAV processing. [Band-pass example](../sdk/portable-dsp/README.md#isolate-a-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47591538708/job/145898831804)

<a id="ノッチフィルターをostfプロジェクトに保存して再生する"></a>
## Replay a notch in OSTFP

From `2ac10d54` on develop, `--notch` extends the Biquad comparison. Windows Python and JavaScript matched 4800 stereo Float64 frames at 48 kHz, and Float32 rounding matched the C ABI. With Q 1, the final 50 ms measured −92.133 dB at 60 Hz and −1.597 dB at 120 Hz. Both Validators reported zero diagnostics and the high-pass and bell EQ examples passed. Next, check `portable-dsp-standalone` on Ubuntu. Independent DAW replay remains unverified. [OSTFP comparison](../sdk/portable-dsp/README.md#peaking-eq-biquad-project)

<a id="ノッチフィルターをwavとローカルmcpから使う"></a>
## Apply a notch to WAV and over MCP

From `053fd2e4` on develop, a PCM16 CLI and `portable_dsp_wav_notch` use the same processor. On Windows stereo at 48 kHz, 60 Hz fell by more than 75 dB RMS in the final 100 ms, while 120 Hz changed by −0.076 dB. CLI at 1024 frames and MCP at 257 produced identical WAV bytes. Invalid settings, no overwrite and absence on the older DLL were checked. The older DLL suite and preceding native CI passed on Ubuntu, Windows and macOS. Hosted results and independent DAWs remained open. Next, start the saved-notch comparison in `examples/sdk/compare-high-pass-biquad.py` and its JavaScript companion. [WAV and MCP example](../sdk/portable-dsp/README.md#apply-the-notch-to-a-wav-or-over-local-mcp) · [CI evidence](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590570483)

<a id="portable-dspでノッチフィルターの係数を作る"></a>
## Design notch filter coefficients

From `a6281992` on develop, C++, the C ABI preview and Python can design a notch from frequency and Q. Windows Release passed 14 native and eight Python tests and identified the missing function on an older DLL. At 48 kHz, the last 100 ms measured −153.6281 dB at 60 Hz and −0.0765 dB at 120 Hz on a separate channel. Processing at 257 and 1024 frames matched byte for byte. The earlier bell EQ OSTFP replay hash was unchanged, and Ubuntu passed the previous two-SDK replay and Validators. Next, check hosted results and expose WAV and MCP. [Notch example](../sdk/portable-dsp/README.md#remove-a-narrow-tone-with-a-notch-filter) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47590128450/job/145894312007)

<a id="ピーキングeqをostfプロジェクトに保存して再生する"></a>
## Replay bell EQ in OSTFP

From `757ed729` on develop, the Biquad comparison uses `--peaking-eq` to place standalone coefficients in a 48 kHz OSTFP. Two Windows runs produced identical archives and audio artifacts. Python and JavaScript matched all 4800 stereo Float64 frames, and Float32 rounding matched the standalone C ABI. Gain measured +6.000 dB at 1200 Hz and +0.241 dB at 6000 Hz. Both Validators reported zero diagnostics and the previous high-pass example passed. Ubuntu passed the earlier WAV and MCP example. Next, verify the new OSTFP replay on Ubuntu. [Reproduction procedure](../sdk/portable-dsp/README.md#peaking-eq-biquad-project) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589739274/job/145893052590)

<a id="ピーキングeqをwavとローカルmcpから使う"></a>
## Apply bell EQ to WAV and over MCP

From `5161b52b` on develop, PCM16 CLI and local MCP expose bell EQ. The Windows stereo test at 48 kHz measured +6.000 dB at 1200 Hz and +0.241 dB at 6000 Hz. The 257-frame MCP and 1024-frame CLI matched byte for byte. At 0 dB, output matched the input. Invalid center or Q wrote no file and existing files were protected. The older DLL advertised high-pass without the new EQ. Next, check Linux MCP and replay the coefficients in an OSTF Biquad. [WAV and MCP input](../sdk/portable-dsp/README.md#apply-a-bell-eq-to-a-pcm16-wav) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47589370819/job/145891864809)

<a id="portable-dspでピーキングeqの係数を作る"></a>
## Design bell EQ coefficients

From `ea60f838` on develop, `design_peaking_eq` accepts center, Q and gain in standalone C++, the shared C ABI preview and Python. Windows Release passed 14 native and seven Python tests. At 48 kHz, +6 dB at 1200 Hz gave about 1.995 times the input amplitude, and Float32 matched across 257 and 1024 frames. Checks included invalid settings and rounding near unstable poles. The preceding Ubuntu short-note audition passed. Next, verify Linux and macOS and connect WAV I/O and MCP. [EQ example](../sdk/portable-dsp/README.md#boost-or-cut-one-frequency-band) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588841263/job/145890187282)

<a id="短いノートを元の長さの中で試聴する"></a>
## Audition short notes within their saved length

From `13dff15f` on develop, audition adjusts the shared attack and release to fit the shortest selected note. Twelve Windows tests passed. A 200-frame bass note in bar 2 of 6/8 used 100 frames each for attack and release. The direct and MCP WAVs matched for all 90000 frames and were silent after the note. Existing WAV hashes matched. Next, check the short note in `portable-dsp-standalone`. [Audition procedure](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588490936/job/145889058506)

<a id="生成したフレーズのパートを選んで試聴する"></a>
## Audition selected parts of a generated Phrase

From `39614b13` on develop, direct and MCP auditions gained `--part`. Eleven Windows tests passed, and an absent part wrote no output. In bar 2 of 6/8 with a tempo change, the bass-only audition with note velocity matched across both paths for 90000 stereo frames. Default full-mix and velocity-aware hashes stayed the same. The existing bar and track diagram covers solo playback. Ubuntu passed the earlier velocity audition. Next, compare the selected-part case in `portable-dsp-standalone`. [Audition procedure](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [Ubuntu CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47588077514/job/145887749312)

<a id="試聴でノートのベロシティーを反映する"></a>
## Use saved note velocity in auditions

From `b270a5d8` on develop, direct and MCP auditions gained `--note-velocity`. Ten Windows tests passed. Rendering bar 2 of 6/8 with a tempo change and all velocities at 64 produced identical 90000 stereo PCM16 frames at 48 kHz, using 257-frame MCP and 4096-frame direct blocks. Default gain matched the existing WAV hash. The existing diagram still applies because the option only changes note gain. Linux CI had replayed both Windows and macOS device evidence. Next, compare the audition in `portable-dsp-standalone`. [Audition procedure](../../../MUSIC_GENERATION_ENGINE.md#audition-four-composed-bars) · [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587740191/job/145887014969)

<a id="再起動後に保存済みデバイスとの対応を照合する"></a>
## Verify saved device bindings after restart

From `b3569871` on develop, the native host lists each instance's saved channel and device IDs. On Windows the VST3 and CLAP run passed Save, restart, Undo and replay with `--require-device-bindings`. Replays that shared, swapped or omitted a saved binding while retaining product IDs were refused. The previous Linux CI had checked the origin commit and checker identity of both Windows and macOS artifacts. Next, verify same-product AUv3 instances on macOS and replay on Linux. [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587477776/job/145886186704) · [Verification procedure](../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)

<a id="公開した検証記録を作成コミットと照合する"></a>
## Verify published evidence against its source commit

From `7884dc3a` on develop, `--source-commit` records the generating SHA on both CI hosts. Linux checks this SHA and the actual checker file identity. Windows VST3 and CLAP verified and recorded a test SHA and rejected a different SHA or checker digest. Existing evidence still replayed in default mode. The preceding Linux job replayed artifacts from both Windows and macOS. Next, review the new SHA-pinned CI and use the same method with another host. [Linux CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/47587252208/job/145885437189)
