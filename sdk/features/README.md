# SDK feature reference

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[API](../reference/README.md) · [C ABI](../abi/README.md) · [SDK](../README.md)

Choose a task in section 1. Use the **Development** column for versions, test results and limits. Some examples require a separate build. Machine-assisted text.

1. [Feature reference](#features)
2. [Development and verification](#capabilities) · [Test records](#development)
3. [DSP and effects catalog](#dsp)
4. [Format compatibility matrix](#formats)
5. [Host and plug-in compatibility](#hosts)
6. [Engines and dependencies](#engines)
7. [Integration and verification](#integration)

<a id="features"></a>
## 1. Feature catalog

<!-- Keep usage here. Update versions, platforms, test results, limitations and evidence under #development. -->

| Feature | What you can do | How to use | Development |
|---|---|---|---|
| Staged arrangement | Compare two Python selections in JavaScript, apply one and undo. Repeat and vary a motif with bass and drums. Set rests, offbeats and lengths. | [Tools v1](../../examples/sdk/scoped-generation/README.md#staged-review) · [SQLite](../../examples/sdk/scoped-generation/README.md#saved-rounds) · [Motif](../../examples/sdk/scoped-generation/README.md#motif) · [Timing](../../examples/sdk/scoped-generation/README.md#timed-parts) | [Status](#arrangement) |
| MIDI / OSTF | Inspect notes and controller events in a tick range. Keep the original project bytes for comparison. | [MIDI](../../docs/guides/en/score.md#midi-messages) · [OSTFP](../cpp/include/ostf/package_c.h) | [OSTF](#core-status) · [MIDI](#midi) |
| Notation / MusicXML | Inspect score layout and preview an initial tempo or repeats before staging an edit. | [Layout](../score-layout/README.md) · [MusicXML](../../examples/sdk/musicxml-playback/README.md) | [Status](#xml-status) |
| Score recognition | Extract a candidate Core score from a PDF or PNG. | [Score recognition](../../examples/sdk/score-recognition/README.md#printed-spacing) | [Status](#recognition) |
| Delete a phrase | Erase a chord and later notes in one voice. Keep later bars and other voices in place. Optionally group the empty bars into multi-measure rests. | [stage_phrase_delete](../multi-rests/README.md#delete-phrase) | [Status](#delete) |
| Stretch a phrase | Scale durations and spacing around the fixed selection start. Reject fractional ticks. | [stage_phrase_stretch](../multi-rests/README.md#stretch-phrase) | [Status](#stretch) |
| Transpose a phrase | Shift chords and later notes by whole semitones in one voice. Keep ties, dynamics, other voices and the key signature. | [stage_phrase_transpose](../multi-rests/README.md#transpose-phrase) | [Status](#transpose) |
| Quantize note onsets | Snap the selected voice to a grid while keeping note lengths and IDs. | [stage_phrase_quantize](../multi-rests/README.md#phrase-quantize) | [Public preview 0.19.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.19.0-rc.1) · [0.19.0-rc.1](../../docs/releases/receipts/multi-rests-v0.19.0-rc.1.json) Windows x64 · candidate ZIP verified · one supported Core voice · external DAW and audio untested. |
| Quantize strength | Move the selected voice partway to the grid while keeping its timing variation. | [strength_percent](../multi-rests/README.md#phrase-quantize-strength) | Verified reference example · Windows x64 · standalone Core; DAW and audio unverified. · [Candidate ZIP verified](../../docs/releases/receipts/multi-rests-v0.21.0-rc.1.json) |
| Inspect repeated notes | Find the playback positions of a written selection by voice, retaining note IDs and visit IDs. 0.18.0-rc.1 · Candidate. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [inspect_phrase_visits](../multi-rests/README.md#phrase-visits) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.18.0-rc.1.json) |
| Locate sounding notes | Find the measure, staff and current tied fragment for each sounding note in a voice. [0.20.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.20.0-rc.1) · Public preview. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [inspect_playhead](../multi-rests/README.md#playhead) · [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.20.0-rc.1.json) |
| Follow a multi-measure rest | Locate the current bar within a saved rest group by Performance Tick. 0.22.0-rc.1 · Candidate. One part, fixed visits. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14) | [inspect_rest_playhead](../multi-rests/README.md#rest-playhead) · [check.py](../multi-rests/check.py) |
| Keys DSP | Recreate audio from saved instrument state and MIDI to compare playback after a delay. | [C++17](../../examples/sdk/keys-recovery/README.md#cpu-batch) | [Status](#keys) |
| Portable DSP | Adjust level and tone or add reverb to a recording. | [DSP](#dsp) · [WASAPI](../../examples/sdk/effects-host/README.md) | [DSP](#dsp-status) · [Delay](#delay) |
| Singing synthesis | Audition aligned syllables as WAV or send individual voices to a worker. | [WAV / MIDI](../../examples/sdk/singing/README.md) · [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) | [IPA](#ipa) · [Host](#singing) |
| Pitch editing | Retune a measured monophonic phrase with a cents curve while preserving frame count. | [offline-pitch-v1](../abi/README.md#portable_dsp_c_pitch_render) | [Status](#pitch) |
| Separation and analysis | Separate attacks from sustained sound, extract a guided pitch or estimate onsets. | [HPSS](../source-separation/README.md) · [audio-analysis](../../examples/sdk/audio-analysis/README.md) | [HPSS](#separation) · [Analysis](#analysis) |
| OSTF Tools | Discover a tool, negotiate a revision and ask the host to confirm or undo an edit. | [Tools](../../examples/sdk/tool-session/README.md) · [Undo](../../examples/sdk/tools-editing/README.md) | [Tools](#tools-status) · [Hosts](#hosts) |

<a id="capabilities"></a>
## 2. Development and verification

### Maturity by operation

Implemented means the named operation exists. Preview interfaces can change. Experimental entries are reproducible examples. Unsupported means the specified route is unavailable. A dash elsewhere means no evidence in this review.

| Operation | Maturity | Boundary |
|---|---|---|
| <a id="core-status"></a>[Core / OSTFP / Lite](../reference/README.md) | Implemented | Read, scoped edits and supported projections. Review losses before accepting. |
| [Score recognition](../../examples/sdk/score-recognition/README.md#printed-spacing) | Experimental | [Status](#recognition) |
| <a id="xml-status"></a>MusicXML | Implemented | Stage selected tempo and repeat data into an existing score. |
| <a id="dsp-status"></a>Portable DSP / HPSS / pitch-comb | Preview | C ABI availability depends on the installed library and capability query. |
| <a id="ipa"></a>WAV / IPA | Preview | Internal singing, constant tempo, limited phonemes, up to 60 s. |
| singing-host/1 | Experimental | Node.js verifies singing-transfer/2 and can regenerate voices. C++17 plays the confirmed cast without an interpreter. Separate synthesis requires CPython. [Status](#singing)  [Per-voice regeneration or stored playback](../../examples/sdk/offline-singing/hybrid-duet.md#en) · Windows x64 C++17 + CPython 3.12.14 · 13/13 · offline · continuous/1  [Independent offline audition](../../examples/sdk/offline-singing/audition-duet.md#en) · Windows x64 · Node 24.19.0 · harmonic-mixed/1 |
| <a id="tools-status"></a>[OSTF Tools](../../examples/sdk/tool-session/README.md) / [audio-analysis](../../examples/sdk/audio-analysis/README.md) | Experimental | Optional host contracts and offline analysis examples have separate requirements. [audio-analysis](#analysis) |
| instrument-stems / AAX | Unsupported | No qualified instrument-stems method. AAX is outside the Tools adapter scope. |

<a id="development"></a>
<!-- 2026-12-21. Keep each result with its tested version, OS, host, limits and evidence. -->
### Verification records by feature

Results apply only to the listed versions, environments and examples.

#### Arrangement and notation

| Feature | Version, test scope and limitations | Evidence |
|---|---|---|
| <a id="arrangement"></a>Staged arrangement | Four Windows in-memory cases cover new and reused harmony, layout changes and bridge regeneration. Reference example only, no real DAW or live AI. Eight SQLite tests include three levels of Undo and Redo across restarts and retention of displaced choices. SDK 1.1.27 · CPython 3.12.14 · Node.js 24.19.0 The four-bar example reduced the bridge leap from 8 to 5 semitones. No listening assessment. Four-bar v2 timing example with 43 attacks instead of 50. No DAW test. | [test_staged_review.py](../../examples/sdk/scoped-generation/test_staged_review.py) · [test_saved_session.py](../../examples/sdk/scoped-generation/test_saved_session.py) · [test_patterns.py](../../examples/sdk/scoped-generation/test_patterns.py) · [test_rhythm_demo.py](../../examples/sdk/scoped-generation/test_rhythm_demo.py) |
| <a id="delete"></a>Delete a phrase | 0.15.0-rc.1 · Candidate. One part. No DAW or rendering test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.15.0-rc.1.json) |
| <a id="stretch"></a>Stretch a phrase | 0.16.0-rc.1 · Candidate. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.16.0-rc.1.json) |
| <a id="transpose"></a>Transpose a phrase | [0.17.0-rc.1](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/multi-rests-v0.17.0-rc.1) · Public preview. One voice in one part. No DAW or renderer test. (D6-113, Windows x64 CLI, CPython 3.12.14, SDK 1.1.27) | [check_note_entry.py](../multi-rests/check_note_entry.py) · [ZIP SHA-256](../../docs/releases/receipts/multi-rests-v0.17.0-rc.1.json) |
| <a id="recognition"></a>Score recognition | Windows Python CLI, study PDF and synthetic PNG. Both stem directions at two spacings. 16 matching Core candidates, 32 blocked. No scanner or DAW. | [Score recognition](../../examples/sdk/score-recognition/README.md#printed-spacing) |

#### Instruments and audio effects

| Feature | Version, test scope and limitations | Evidence |
|---|---|---|
| <a id="keys"></a>Keys DSP · 0.26.0-rc.1 | Windows 11 x64, 48 kHz, 480 frames. Normal recovery up to 8192 frames. With playback stopped, replay up to 32768 frames and retain the original player on failure. All 24 silent WASAPI refills matched. Eight recoveries exceeded 10 ms. Audible output and DAWs unverified. | [--long-gap](../../examples/sdk/keys-recovery/README.md#long-gap) · [WASAPI](../../examples/sdk/keys-recovery/README.md#refill-pairs) · [Start](../../examples/sdk/keys-recovery/README.md#restart-stages) · [CPU](../../examples/sdk/keys-recovery/README.md#cpu-batch) |
| <a id="delay"></a>Ping Pong Delay | rc.5 · Offline stereo example on Windows x64, 44.1/48 kHz. Dry/Wet ramps preserve feedback. No DAW timing guarantee. | [ping-mix.csv](../../examples/sdk/effects-host/ping-mix.csv) |
| <a id="feedback"></a>Feedback | Feedback ramps at fixed 50% mix, 36 positions and subsequent echoes. No limiter. | [ping-returns.csv](../../examples/sdk/effects-host/ping-returns.csv) |
| <a id="both"></a>Dry/Wet + Feedback | Simultaneous Dry/Wet and feedback ramps, 72 checks plus subsequent returns. | [ping-both.csv](../../examples/sdk/effects-host/ping-both.csv) |
| <a id="seek"></a>Seek | 36 stopped seeks during both ramps matched continuous audio and meter history. rc.5 · Windows x64 · 44.1/48 kHz · Two fixed delay lines, 64-frame crossfades. 44 offline seeks matched audio and meter history. No DAW timing guarantee. Reversing the crossfade mid-ramp preserved audio and meter history at 50 stopped seeks. | [ping-both-seek.csv](../../examples/sdk/effects-host/ping-both-seek.csv) · [ping-time-seek.csv](../../examples/sdk/effects-host/ping-time-seek.csv) · [ping-time-reverse.csv](../../examples/sdk/effects-host/ping-time-reverse.csv) |
| <a id="pitch"></a>Pitch | [C99 edge study](../../tools/pitch_edge_study.md#edge-native) · Windows x64, Node 24 + installed C ABI 1 or C++17, 12 exact replays each. Single voiced span, mono 44.1 kHz. External experiment, no DAW or listening checks. [A/B](../../tools/pitch_edge_study.md#edge-listen) · f2 +200 cents, Edge 159 muted, 6 synthetic ratings only. [Offset study](../../tools/pitch_edge_study.md#offsets) · 52 overlapping ranges, 156 C99 replays, 14 of 312 ends adjusted. Edge preview muted only. [C99 smoothing](../../tools/pitch_edge_study.md#smooth-native) · 156 WAV hashes matched Python, 4 changed, 308 ends unchanged. [Audio Editing](../../tools/audio_editing.md#en) · Python preview, 44 + 12 measurements checked, 12 replays. Warp rendering planned. | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) |

#### Singing and MIDI

| Feature | Version, test scope and limitations | Evidence |
|---|---|---|
| <a id="singing"></a>singing-host/1 | Experimental source only. Local receiver kit rebuilt after extraction. Windows x64. Two stems, mix and six block reads matched. No DAW or realtime test. | [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) |
| <a id="midi"></a>MIDI · SMF 1 | Restored channels 3 and 16 after splitting clips, reordering parts and editing lyrics. Seven mismatches rejected. Matching source MIDI restored 24/12/36 clocks per click. Distinct channels 1–16 by track ID. Restored 3 and 16 after reordering with the original MIDI. Two nonoverlapping clips restored with the export report. MIDI alone yields one clip per part. Windows Python 3.12.14 tests covered 4096 events of each type separately. No DAW test. | [Windows Python 3.12.14 tests](../../examples/sdk/singing/check_import_smf.py) |

#### Separation and analysis

| Feature | Version, test scope and limitations | Evidence |
|---|---|---|
| <a id="analysis"></a>audio-analysis | Windows x64, Python 3.12.14 offline, 44.1 kHz mono. No DAW verification or automatic edits. [Pre-onset level](../../examples/sdk/audio-analysis/prelevel.md) · 26 piano excerpts from 13 recordings. [Instrument timing](../../examples/sdk/audio-analysis/instruments.md) · Four solo instruments, 8 recordings, 16 excerpts. [String advance](../../examples/sdk/audio-analysis/strings-advance.md) · −10 ms, 4 string takes, 20 separate excerpts. onset-string-misses/1 · [Repeat diagnostics](../../examples/sdk/audio-analysis/string-misses.md) · 24 string repeats, 20 excerpts. onset-string-ranking/1 · [Weak peak ranking](../../examples/sdk/audio-analysis/string-ranking.md) · Four rankings, 1/3/5 additions per excerpt. | [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| <a id="attacks"></a>pitch-comb | Windows x64, installed rc.3 and Python 3.12.14. [36 recording starts](../../tools/separation_attacks.md) from four takes of one singer. First 40 ms RMS loss 2.18–10.33 dB. Rapid singing untested. [Offline filter experiment](../../tools/separation_attacks.md#filter) reduced both leakages in 29/36 cases. RMS fell in 11. Outside the SDK. | [HPSS / pitch-comb](../source-separation/README.md) |
| <a id="separation"></a>HPSS / pitch-comb | [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64, offline C host and dynamically loaded module with shared and static libraries. Mono/stereo HPSS and pitch-comb, progress and cancellation. No DAW or VST3 test. [Public verification](../../docs/releases/receipts/source-separation-v2026.12.21-rc.4.json) [separation-host/1](../../examples/sdk/separation-host/README.md#en) · Windows x64 C++17 offline example with rc.4. Rejects stale results after edits, undo, replacement and reopening. Full clip copy, no DAW test. [separation-host/2](../../examples/sdk/separation-host/README.md#blocks) · Windows x64 rc.4 block host. 8 kHz mono 180 s and stereo 90 s plus 37 frames. Temporary files, offline only. [separation-host/3](../../examples/sdk/separation-host/README.md#wav) · Windows x64 Python 3.12.14, rc.4. Two PCM16 WAVs matched the whole-clip reference on 12 renders. Eight rollback cases. No project import. | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) |

#### Host playback

| Feature | Version, test scope and limitations | Evidence |
|---|---|---|
| <a id="mac-playback"></a>macOS · VST3 | [Core Audio](../../docs/MAC_PLUGINS.md#core-audio) · After stopping, the same VST3 processor played a different selection with identical stereo PCM to a fresh instance. Stop and disconnect released the voice and cancelled the next note on the muted 48 kHz output. VST3 tempo changes and offline early stop passed at 44.1, 48 and 96 kHz. Both channels matched before muting the default output at 48 kHz. External DAWs and speakers remain untested. | [Mac reference hosts tested gain edits, inverse edits and state recall on Apple Silicon and Rosetta](../../docs/MAC_PLUGINS.md#en) |

<a id="dsp"></a>
## 3. DSP and effects catalog

Block means a prepared processing path for a stream. Check callback deadlines on the target host. File means an offline example. Channel counts refer to this path only. M = mono, S = stereo, N = configured channels.

| Processor | Channels | Path | Result and limit |
|---|---|---|---|
| [Gain / Clip / tanh](../abi/README.md#portable_dsp_c_process_gain) | Float32 × N | Block | Scale or distort samples in place. Fixed gain does not clip automatically. |
| [Gain ramp / Delay](../abi/README.md#portable_dsp_c_delay_create) | N | Block | Smooth volume changes or delay by fixed frames. Retain history across blocks. |
| [Ping Pong Delay](../../examples/sdk/effects-host/README.md#en) | S | File | Alternate echoes between left and right while varying the mix and feedback. [Status](#delay) |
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
## 4. Format compatibility matrix

Read and write refer to the named data. Import and export refer to moving it between workflows. Only the listed paths are covered.

| Format | Read | Write | Import | Export | Conversion and limits |
|---|---|---|---|---|---|
| [OSTF Core](../reference/python/archive.md#open_project) | Score | Scoped edits | Lite | Lite | Check whether expansion restores the logical content. |
| [OSTFP](../cpp/include/ostf/package_c.h) | ZIP | SDK | Score + assets | OSTFP | Use the SDK to save. C preflight only reports readiness. |
| [OSTF Lite](../reference/python/migrate.md#expand_lite) | .ostfl | .ostfl | Core | Core | Chords, melody and sections. Review omissions when reducing Core. |
| [MIDI](../reference/python/score.md#read_core_midi_event_window) | Core events / SMF 1¹ | SMF 1¹ | [.mid¹](../../examples/sdk/singing/import-smf.md#en) | [.mid¹](../../examples/sdk/singing/import-smf.md#en) | ¹ Python singing example. Monophonic parts. Tempo and meter changes in both directions. Assign distinct channels 1–16 by track ID. No phonetics or timbre. Direct SVP, VSQ/VSQX, VPR and UST/USTX conversion is unimplemented. MIDI alone yields one clip per part. With the paired export report, restore disjoint clips. [Status](#midi) |
| [MusicXML](../reference/python/migrate.md#stage_musicxml_repeat) | Tempo / repeats | — | Core / OSTFP | — | Preview, then stage supported repeats. Full notation round trip unverified. |
| [WAV](../portable-dsp/README.md#overdrive-distortion-and-fuzz) | PCM16/24 | WAV | PCM | WAV | Offline effects example. Check rate and channel limits per effect. |

<a id="hosts"></a>
## 5. Host and plug-in compatibility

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

[macOS · Core Audio](#mac-playback)

<a id="engines"></a>
## 6. Engines and dependencies

| Route | Runs in | External requirements | Model |
|---|---|---|---|
| [IPA → WAV](../../examples/sdk/singing/README.md) | Python | Internal synthesis example | None |
| [singing-host/1](../../examples/sdk/offline-singing/singing-host.md) · [C++17](../../examples/sdk/offline-singing/native-singing.md) · [OSTFP](../../examples/sdk/offline-singing/singing-project.md) · [C++17 PCM](../../examples/sdk/offline-singing/stored-duet.md) | Node.js / C++17 / CPython 3.12 | CPython is needed for synthesis. C++17 can play a confirmed cast without Python. | Engine dependent |
| [HPSS / pitch-comb](../source-separation/README.md) | C++17 / C | Separate CPU library. Guided mode needs note spans and Hz. [Status](#attacks) | None |
| [Portable DSP](../portable-dsp/README.md) | C++17 | Build separately. Enable C ABI for C consumers. | None |
| [Tools](../../examples/sdk/tool-session/README.md) | Host + adapter | Compatible module, host permission and negotiated operations. | Plug-in dependent |

<a id="integration"></a>
## 7. Integration and verification

[Studio integration by operation](../../docs/STUDIO_INTEGRATION.md) · The Studio column links to source-level findings for main and local development. Reference-host tests cover only the host tested.

| Task | Standalone | C ABI | External app or reference host | Studio |
|---|---|---|---|---|
| [OSTFP](../reference/python/archive.md#open_project) | [SDK](../README.md) | [C](../../examples/sdk/check_ostfp_package_c.c) | [Tools](../../docs/SDK_COVERAGE_PLAN.md) | [SDK](../../docs/STUDIO_INTEGRATION.md#ostfp) |
| MusicXML | [Python / TypeScript](../../examples/sdk/musicxml-playback/README.md) | — | Notation export compared with MIDI playback | [Studio + SDK (dev)](../../docs/STUDIO_INTEGRATION.md#musicxml) |
| Keys DSP | [C++17](../../examples/sdk/keys-recovery/clock_recovery.cpp) | — | [Windows WASAPI](../../examples/sdk/keys-recovery/README.md#scheduler) · [GetThreadTimes](../../examples/sdk/keys-recovery/README.md#cpu-batch) | — |
| Portable DSP | [C++](../portable-dsp/README.md) | [C99](../portable-dsp/examples/c-api/main.c) | [Windows WASAPI](../../examples/sdk/effects-host/README.md) · [CLAP](../../docs/SDK_ADOPTION.md) | [Offline SDK (dev)](../../docs/STUDIO_INTEGRATION.md#dsp) |
| Pitch | [C++](../portable-dsp/README.md) | [PCM16](../portable-dsp/examples/c-api/pitch_worker.c) | [Python / Node](../portable-dsp/examples/c-api/verify_pitch_node.py) · [Status](#pitch) | [Studio native](../../docs/STUDIO_INTEGRATION.md#pitch) |
| HPSS / pitch-comb | [CPU](../source-separation/README.md) | [HPSS](../source-separation/examples/installed-c/main.c) · [Pitch](../source-separation/examples/installed-c/pitch.c) · [planar](../source-separation/include/ostf_separation.h) | [planar_host](../source-separation/examples/installed-c/planar.c) → [clip_worker](../source-separation/examples/installed-c/worker.c) · [ostf_separation_planar_v1](../source-separation/README.md#planar) ·[Status](#separation) | [Unconfirmed](../../docs/STUDIO_INTEGRATION.md#separation) |
| Singing | [Python](../../examples/sdk/singing/README.md) | — | [Node → Python](../../examples/sdk/offline-singing/singing-host.md) | [Studio native](../../docs/STUDIO_INTEGRATION.md#singing) |
| OSTF Tools | [Apply / Undo](../../examples/sdk/tools-editing/README.md) | — | [VST3 / CLAP / AUv3](../../docs/SDK_COVERAGE_PLAN.md) | [VST3](../../docs/STUDIO_INTEGRATION.md#tools) |
