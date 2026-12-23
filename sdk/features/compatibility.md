# SDK compatibility tables

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← SDK feature reference](README.md) · Machine-assisted text.

<a id="capabilities"></a>
**[Maturity by feature](maturity.md) · [Integration readiness](maturity.md#integration)**

<a id="dsp"></a>
## DSP and effects catalog

Block means a prepared processing path for a stream. Check callback deadlines on the target host. File means an offline example. Channel counts refer to this path only. M = mono, S = stereo, N = configured channels.

| Processor | Channels | Path | Result and limit |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.md#portable_dsp_c_process_gain) | Float32 × N | Block | Scale or distort samples in place. Fixed gain does not clip automatically. |
| [Gain ramp / Delay](../abi/README.md#portable_dsp_c_delay_create) | N | Block | Smooth volume changes or delay by fixed frames. Retain history across blocks. |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#en) | S | File | Alternate echoes between left and right while varying the mix and feedback. [Status](effects.md#delay) |
| [LPF / Biquad / FIR](../abi/README.md#portable_dsp_c_biquad_create) | N | Block | Shape tone. Prepare coefficients before processing. Shelf, notch and band-pass designs are available. |
| [Compressor](../abi/README.md#portable_dsp_c_compressor_process_sidechain) | N + M/S | Block | Link gain across channels. A separate detector can duck bass on kick hits. |
| [Limiter](../abi/README.md#portable_dsp_c_sample_peak_limiter_drain) | N | Block | Limit sample peaks. Compensate lookahead latency and drain the tail. |
| [Sine](../abi/README.md#portable_dsp_c_sine_voice_pool_render) | N | Block | Render single notes or chords up to the prepared voice count. |
| [Pitch](../abi/README.md#portable_dsp_c_pitch_render) | M | File | PCM16, 16–48 kHz, ≤2 s. Supply voiced spans and measurements. |
| [Room / Hall / Plate / Reverse](../abi/README.md#portable_dsp_c_reverb_inspect) | M/S → S | File | Render 48 kHz reverb. Inspect tail size first. Wet ducking requires a key signal. |
| [Overdrive / Fuzz](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | M/S | File | Compare drive settings on PCM16/24 at 16–96 kHz. |
| [Dynamic EQ](../portable-dsp/README.md#dynamic-eq-for-one-band) · [3-band](../portable-dsp/README.md#three-band-compressor) | M/S | File | Control one EQ band or compress three bands. Keep crossovers at least 200 Hz apart for the latter. |
| [Chorus](../portable-dsp/README.md#stereo-chorus) · [Flanger](../portable-dsp/README.md#stereo-flanger) · [Phaser](../portable-dsp/README.md#stereo-phaser) | S | File | Compare modulation in the stereo examples. Check mono compatibility separately. |
| [Imager](../portable-dsp/README.md#stereo-imager) · [Ducker](../portable-dsp/README.md#sidechain-ducker) | S / M,S | File | Adjust stereo width or lower backing audio. The ducker requires aligned inputs of equal length and rate. |

<a id="formats"></a>
## Format compatibility matrix

Read and write refer to the named data. Import and export refer to moving it between workflows. Only the listed paths are covered.

| Format | Read | Write | Import | Export | Conversion and limits |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | Score | Scoped edits | Lite | Lite | Check whether expansion restores the logical content. |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | Score + assets | OSTFP | Use the SDK to save. C preflight only reports readiness. |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | Chords, melody and sections. Review omissions when reducing Core. |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core events / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#en) | [.mid¹](../../examples/sdk/singing/import-smf.md#en) | ¹ Python singing example. Monophonic parts, attack and release velocities. Tempo, meter and optional running status. Opt-in sharing requires a tick gap between equal pitches across parts. No phonetics or timbre. MIDI alone yields one clip per part. With the paired export report, restore disjoint clips. [Status](singing.md#midi) |
| [SVP · Synthesizer V](conversion.md#svp) | Notes and lyrics | Notes and lyrics | → Core | Core → SVP | Stable contract · Windows Python + LibreSVIP. Three voices and 24 notes round-tripped. No guarantee for tuning, phonemes or singer identity. Editor playback untested. |
| [VSQ / UST · Legacy formats](../../examples/sdk/note-exchange.md#guide) | VSQ / UST | VSQ / UST | → Core | Core → VSQ / UST | LibreSVIP 2.9.3, Shift_JIS kana. VSQ 3 tracks/24 notes, UST 1 track/8 notes. Rechecks pitch, timing and lyrics. |
| [VSQX · VOCALOID](conversion.md#vsqx) | Notes and lyrics | Notes and lyrics | → Core | Core → VSQX | Stable contract · Windows Python + LibreSVIP. Three voices and 24 notes round-tripped. No guarantee for tuning, phonemes or singer identity. Editor playback untested. Specify the output language to prevent lyric changes. |
| [VPR · VOCALOID](conversion.md#vpr) | Notes and lyrics | Notes and lyrics | → Core | Core → VPR | Stable contract · Windows Python + LibreSVIP. Three voices and 24 notes round-tripped. No guarantee for tuning, phonemes or singer identity. Editor playback untested. Blank track names are regenerated. |
| [USTX · OpenUtau](conversion.md#ustx) | Notes and lyrics | Notes and lyrics | → Core | Core → USTX | Stable contract · Windows Python + LibreSVIP. Three voices and 24 notes round-tripped. No guarantee for tuning, phonemes or singer identity. Editor playback untested. |
| [DAWproject 1.0](conversion.md#dawproject) | Notes and velocity | Notes and velocity | → Core | Core → DAWproject | Stable contract Python CLI. Fixed 4/4 and tempo, one full-length clip per track, channel 0. Verified 24 notes and both XML schemas. No lyrics, audio, routing, devices or automation. |
| [MusicXML 4.0 · Partial import](conversion.md#musicxml-import) | .musicxml | — | Core / OSTFP | — | Stable · Uncompressed input. Import initial tempo into Core or one mapped finite repeat into Core or OSTFP. |
| [MusicXML 4.0 · Python CLI](conversion.md#musicxml-io) | .musicxml / .mxl | .musicxml / .mxl | → Core | Core → MusicXML | Stable contract · XML / MXL · Python CLI, 1–8 aligned parts with 1–2 voices each. Rechecks notes, ties, rests, chords up to eight pitches and two verses. |
| [Score recognition · PDF / PNG → OSTF](conversion.md#recognition) | PDF / PNG | — | → Core | — | Stable contract · Reviewed PDF/PNG fixtures only. Reopens the Core candidate to check note IDs, pitches and timing before accepting approval. |
| [Score PDF export · OSTF → PDF](conversion.md#pdf-export) | Core | PDF | — | Core → PDF | Stable contract · Python CLI, Windows, ReportLab 4.4.9. One treble voice, 3/4 or 4/4, 1–64 bars. Checked page breaks and re-engraved two recognition fixtures. No chords or tuplets. |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | Offline effects example. Check rate and channel limits per effect. |

<a id="hosts"></a>
## Host and plug-in compatibility

Reference fixtures only. A saved state is evidence for recall. It does not establish preset browsing, portable preset exchange or compatibility with arbitrary third-party plug-ins.

| Format | Discover | Load | Read parameters | Change | Presets / state | Multiple instances |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Two instances of one product |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Two instances of one product and pairing with VST3 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Two VST3 instances and pairing with CLAP |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Two instances of one product and pairing with VST3 or AUv3 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Paired with CLAP |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ Reference test · × Outside Tools scope. A saved aax identifier describes a device. See [scope](../../docs/DEVELOPMENT_PLAN.ja.md), [native tests](../../docs/SDK_COVERAGE_PLAN.md) and [host procedures](../../docs/SDK_ADOPTION.md).

[macOS · Core Audio](hosts.md#mac-playback)

<a id="engines"></a>
## Engines and dependencies

| Route | Runs in | External requirements | Model |
|---|---|---|---|
| [ipa-formants/1](singing.md#voice-binding) | Node.js + CPython | The host provides singer and voice font IDs, versions and the font digest. Use CPython to synthesize. | Synthetic formant data |
| [ipa-voice-transfer/1](singing.md#voice-archive) | Node.js + TypeScript SDK | Verify the package and cast. Stored WAVs can play without Python. Auto can fall back per voice. Fresh requires resynthesis. | Fonts for resynthesis only |
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | Internal synthesis example | None |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | CPython is needed for synthesis. C++17 can play a confirmed cast without Python. | Engine dependent |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | Separate CPU library. Guided mode needs note spans and Hz. [Status](analysis.md#attacks) | None |
| [Portable DSP](../portable-dsp/README.md) | C++17 | Build separately. Enable C ABI for C consumers. | None |
| [Tools](../../examples/sdk/tool-session/README.md) | Host + adapter | Compatible module, host permission and negotiated operations. | Plug-in dependent |

<a id="integration"></a>
## Integration and verification

[Studio integration by operation](../../docs/STUDIO_INTEGRATION.md) · The Studio column links to source-level findings for main and local development. Reference-host tests cover only the host tested.

| Task | Standalone | C ABI | External app or reference host | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [SDK](../../docs/STUDIO_INTEGRATION.md#ostfp) |
| [MusicXML](conversion.md#musicxml-io) | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | Notation export compared with MIDI playback | Stable contract · XML / MXL · Python CLI, 1–8 aligned parts with 1–2 voices each. Rechecks notes, ties, rests, chords up to eight pitches and two verses. |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [Offline SDK (dev)](../../docs/STUDIO_INTEGRATION.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [Status](pitch.md#pitch) | [Studio native](../../docs/STUDIO_INTEGRATION.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[Status](analysis.md#separation) | [Unconfirmed](../../docs/STUDIO_INTEGRATION.md#separation) |
| Singing | [Python](../../examples/sdk/singing/README.md) | — | [Node → C#](singing.md#stem-session) · [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Studio native](../../docs/STUDIO_INTEGRATION.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3](../../docs/STUDIO_INTEGRATION.md#tools) |
