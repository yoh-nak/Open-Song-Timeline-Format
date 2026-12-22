# SDK compatibility tables

[![English](../../docs/images/nav/lang-en.svg)](compatibility.md) [![日本語](../../docs/images/nav/lang-ja.svg)](compatibility.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](compatibility.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](compatibility.zh.md)

[← SDK feature reference](README.md) · Machine-assisted text.

<a id="capabilities"></a>
## Maturity by feature

- Stable scope covers guaranteed contracts. Limited support covers implemented extensions with specific limits.
- Preview interfaces may change. A release candidate is packaged for evaluation. Experimental features are prototypes. A reference example covers only the sample.
- Unsupported means no qualifying implementation. Out of scope means deliberately excluded. A dash (—) means no evidence is recorded.

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Score and project I/O](../SCOPE.json) | Stable scope | TypeScript and Python. Stability covers only the nine SDK 1.0 contracts. |
| [Native OSTFP reading (Package C)](../FEATURES.tsv) | Stable scope | ABI 1 covers archive verification, external asset preflight and verified Score overview. Full project operations have separate contracts. |
| [OSTFP C++ and Rust readers](../cpp/README.md#ostfp-stable-reading) | Stable scope | Bounded archive and Score reading. The C++ and Rust source contracts are verified independently. |
| [OSTF Lite](../reference/README.md#lite-stable-scope) | Stable scope | Lite 1.0 conversion to Core and bounded Core/OSTFP export in TypeScript, JavaScript and Python. Review reported omissions before saving. |
| [MusicXML exchange](notation.md#xml-status) | Limited support | Initial tempo and repeats for an existing score. Full notation round trips are unverified. |
| [Score layout](../score-layout/FEATURES.tsv) | Preview | Coordinates for one staff and measure. No full engraving guarantee. |
| [Multi-measure rests](../multi-rests/FEATURES.tsv) | Preview | Grouped display and editing. Reveal by Performance Tick supports fixed visits in one part. |
| [Phrase editing](notation.md#delete) | Reference example | Python examples for a selected voice. A published example ZIP does not extend SDK guarantees. |
| [Score recognition](notation.md#recognition) | Experimental | PDF and PNG fixtures produce candidate scores. Scanner and DAW integration unverified. [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |
| [Arrangement generation](score.md#arrangement) | Experimental | Compare and undo candidates in a reference host. External AI and DAW use unverified. |
| [Portable DSP effects](effects.md#dsp-status) | Preview | Query the installed library. The C ABI example splits stereo planar packets by frame and event limits. Single blocks and offline effects have separate contracts. |
| [Keys instruments](effects.md#keys) | Stable scope | Windows (x64) C ABI 1, block rendering and KeysState 1 restore. Real-time deadlines excluded. |
| [Offline pitch processing](../portable-dsp/FEATURES.tsv) | Preview | Mono PCM16 rendering through C ABI. Audition and editing prototypes are separate. |
| [Audio editing](pitch.md#audio-editing) | Experimental | Prototype for range selection and boundary checks. Warp rendering is planned. |
| [Built-in singing synthesis](singing.md#ipa) | Preview | WAV preview using a limited IPA inventory, constant tempo and up to 60 seconds. |
| [External singing engines](singing.md#singing) | Experimental | Offline reference workflow. CPython is required for synthesis. No real-time verification. |
| [Vocal MIDI exchange](singing.md#midi) | Reference example | Python SMF 1 example for monophonic parts. Phonetics and timbre are excluded. |
| [Harmonic and percussive separation](analysis.md#separation) | Preview | HPSS produces two offline estimates. They do not identify instruments. |
| [Pitch-guided extraction](analysis.md#attacks) | Preview | pitch-comb needs note spans and frequencies. Other sounds can share harmonics. |
| [Onset analysis](analysis.md#analysis) | Experimental | Offline mono onset analysis and optional candidate filtering. No automatic score edits. [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [Instrument stems](../source-separation/README.md) | Unsupported | No qualified method is registered for instrument-stems. |
| [OSTF Tools negotiation](../typescript/FEATURES.tsv) | Limited support | SDK extension for draft contracts. Available functions depend on the host and revision. [Tools](../../examples/sdk/tool-session/README.md) |
| [Plug-in hosting](hosts.md#mac-playback) | Experimental | Reference hosts cover selected formats and platforms. See the host table for details. |
| [AAX adapter](../../docs/DEVELOPMENT_PLAN.ja.md) | Out of scope | Outside the Tools adapter scope. A saved format identifier can still be present. |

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
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core events / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#en) | [.mid¹](../../examples/sdk/singing/import-smf.md#en) | ¹ Python singing example. Monophonic parts, attack and release velocities. Tempo and meter changes in both directions. Opt-in sharing requires a tick gap between equal pitches across parts. No phonetics or timbre. No direct SVP, VSQ/VSQX, VPR or UST/USTX conversion. MIDI alone yields one clip per part. With the paired export report, restore disjoint clips. [Status](singing.md#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | Tempo / repeats | — | Core / OSTFP | — | Preview, then stage supported repeats. Full notation round trip unverified. |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | Offline effects example. Check rate and channel limits per effect. |

<a id="hosts"></a>
## Host and plug-in compatibility

Reference fixtures only. A saved state is evidence for recall. It does not establish preset browsing, portable preset exchange or compatibility with arbitrary third-party plug-ins.

| Format | Discover | Load | Read parameters | Change | Presets / state | Multiple instances |
|---|---|---|---|---|---|---|
| VST3 · Windows | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Two instances of one product |
| CLAP · Windows | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Paired with VST3 |
| VST3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Two VST3 instances and pairing with CLAP |
| CLAP · macOS | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Paired with VST3 or AUv3 |
| AUv3 · macOS | ✓ | ✓ | ✓ | Apply / Undo | Save / reopen | Paired with CLAP |
| AUv2 | — | — | — | — | — | — |
| AAX | × | × | × | × | × | × |

✓ Reference test · × Outside Tools scope. A saved aax identifier describes a device. See [scope](../../docs/DEVELOPMENT_PLAN.ja.md), [native tests](../../docs/SDK_COVERAGE_PLAN.md) and [host procedures](../../docs/SDK_ADOPTION.md).

[macOS · Core Audio](hosts.md#mac-playback)

<a id="engines"></a>
## Engines and dependencies

| Route | Runs in | External requirements | Model |
|---|---|---|---|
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
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | Notation export compared with MIDI playback | [Studio + SDK (dev)](../../docs/STUDIO_INTEGRATION.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [Offline SDK (dev)](../../docs/STUDIO_INTEGRATION.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [Status](pitch.md#pitch) | [Studio native](../../docs/STUDIO_INTEGRATION.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[Status](analysis.md#separation) | [Unconfirmed](../../docs/STUDIO_INTEGRATION.md#separation) |
| Singing | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Studio native](../../docs/STUDIO_INTEGRATION.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3](../../docs/STUDIO_INTEGRATION.md#tools) |
