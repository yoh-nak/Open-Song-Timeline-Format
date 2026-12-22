# Maturity by feature

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← Catalog](README.md) · [Compatibility tables](compatibility.md)

<!-- Generated from sdk/features/daw.json and maturity.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[DAW workflow coverage](#daw) · [Feature maturity and evidence](#details)

<a id="daw"></a>
## DAW workflow coverage

**24 tasks** · Direct **5** · Partial **10** · Example **5** · Host-led **4**

The SDK includes separately built instrument and DSP modules here. It supplies score I/O and audio processing. Plan for host-managed recording, playback timing and mixing.

Direct covers the named processing within its limits. Partial covers one stage. Example means a reference workflow. Host-led means no SDK implementation of the main task was verified.

Counts cover the selected tasks only. They measure neither development effort nor overall DAW completeness. Follow a task for evidence.

| DAW task | Coverage | What the SDK provides | What the host supplies |
|---|---|---|---|
| [Open and save OSTFP](../SCOPE.json) | Direct | Read scores and assets and save supported edits. | File picker and autosave |
| [Transport and loops](../reference/python/sessions.md#inspect_score_performance_plan_route) | Partial | Resolve saved repeats and jumps in playback order. | Playback clock, seeking and loop scheduling |
| [Multitrack audio recording](../../examples/sdk/effects-host/FEATURES.tsv) | Host-led | The WASAPI example tests output. No multitrack input path verified. | Device input, arming, monitoring and disk streaming |
| [Live MIDI recording](../reference/python/score.md#read_core_midi_event_window) | Host-led | Reads events already stored in Core. No live capture verified. | MIDI ports, timestamps and latency compensation |
| [Piano roll](../reference/python/score.md#read_core_note_window) | Partial | Read notes overlapping a range with pitch and full timing. | Grid, mouse editing and audition |
| [MIDI file exchange](singing.md#midi) | Example | Python SMF 1 example for monophonic vocal parts. | General polyphonic import and track mapping |
| [Quantize and swing](notation.md#swing-quantize) | Example | Single-voice example with adjustable strength and grid limits. | Multi-track selection and preview |
| [Tempo and meter maps](notation.md#xml-status) | Partial | Import initial MusicXML tempo. The SMF example carries tempo and meter changes. | Tempo curves, clock sync and metronome |
| [Audio clip editing](../reference/python/archive.md#stage_ostfp_native_audio_region_crop) | Partial | Stage moves and trims of bound regions without rewriting the WAV. | Waveform view, crossfades and commit |
| [Take comping](../reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) | Partial | Stage a take or silence for one repeat while preserving other choices. | Recording lanes, audition and joins |
| [Time stretching and warp](pitch.md#audio-editing) | Host-led | Analysis windows are available. No general warp renderer verified. | Warp markers and time-stretch engine |
| [Offline mono pitch shift](../portable-dsp/FEATURES.tsv) | Direct | Render mono PCM16 through the pitch ABI. | Select intervals and supply pitch data |
| [Undo and redo](score.md#arrangement) | Example | SQLite example restores arrangement history across restarts. | Unified history across all editors |
| [Keyboard synthesis](effects.md#keys) | Direct | Keys ABI 1 renders blocks and restores state on Windows x64. | Schedule MIDI and meet device deadlines |
| [Sampler and drum pads](../FEATURES.tsv) | Host-led | Package assets can be read. No general sampler verified. | Key zones, velocity layers and voice allocation |
| [Channel mixer](effects.md#dsp-status) | Partial | Apply gain and smooth changes in audio blocks. | Track summing, pan law, solo and mute |
| [Buses, sends and sidechains](../reference/python/audio.md#render_portable_dsp_serial) | Partial | Serial DSP accepts a separate detector signal for compression. | Build the bus graph, returns and delay compensation |
| [Serial insert effects](../../examples/sdk/serial-dsp/stable.md#serial) | Direct | Render supported DSP chains from matched PCM input. | Choose the chain and supply buffers |
| [Parameter automation](../reference/python/archive.md#insert_ostfp_device_automation_point) | Partial | Edit step automation points at source ticks in OSTFP. | Record gestures, interpolate and schedule playback |
| [Third-party plug-ins](compatibility.md#hosts) | Example | Reference hosts cover selected VST3, CLAP and AUv3 configurations. | Scan, isolate and qualify each plug-in |
| [Loudness and spectrum metering](../portable-dsp/FEATURES.tsv) | Direct | C++17 meters analyze the supplied samples. | Choose tap points and draw meters |
| [Track freeze](../reference/python/archive.md#stage_draft_track_freeze) | Partial | Draft API packages a verified render and preserves the source. | Render the track and switch playback sources |
| [Mixdown and WAV export](compatibility.md#formats) | Partial | Serial DSP produces PCM. WAV writing is shown in offline examples. | Render all tracks, mix buses, handle tails and encode |
| [Stem export](../../examples/sdk/offline-singing/native-stems.md) | Example | Node and C# example exchanges two synthesized vocal stems. | Select and batch-render arbitrary tracks or buses |

<a id="details"></a>
## Feature maturity and evidence

Follow each feature link for evidence. The rating covers only the stated interface and environment. Machine-assisted text.

[Scores and projects](#area-files) · [Notation and editing](#area-notation) · [Arrangement](#area-arrangement) · [Instruments and DSP](#area-sound) · [Pitch and audio editing](#area-pitch) · [Singing](#area-voice) · [Analysis and separation](#area-analysis) · [Tools and hosts](#area-tools)

- Stable scope covers guaranteed contracts. Limited support covers implemented extensions with specific limits.
- Preview interfaces may change. A release candidate is packaged for evaluation. Experimental features are prototypes. A reference example covers only the sample.
- Unsupported means no qualifying implementation. Out of scope means deliberately excluded. A dash (—) means no evidence is recorded.

<a id="area-files"></a>
## Scores and projects

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Score and project I/O](../SCOPE.json) | Stable scope | TypeScript and Python. Stability covers only the nine SDK 1.0 contracts. |
| [Native OSTFP reading (Package C)](../FEATURES.tsv) | Stable scope | ABI 1 covers archive verification, external asset preflight and verified Score overview. Full project operations have separate contracts. |
| [OSTFP reader · C++](../cpp/README.md#ostfp-stable-reading) | Stable scope | Source compatibility for validation and score reading within the supported package profile. |
| [OSTFP reader · Rust](../rust/README.md) | Stable scope | Read-only source contract for supported packages. No stable binary ABI. |
| [OSTF Lite](../reference/README.md#lite-stable-scope) | Stable scope | Lite 1.0 conversion to Core and bounded Core/OSTFP export in TypeScript, JavaScript and Python. Review reported omissions before saving. |
| [Lite note windows](../API_REFERENCE.md#read-a-lite-note-window) | Stable scope | TypeScript, JavaScript and Python return full note gates overlapping a half-open Lite 1.0.0 Source Tick window. |
| [Packaged plug-in state](../typescript/FEATURES.tsv) | Stable scope | Stable replacement and reopening of one locally bound VST3, CLAP or AU state in OSTFP. Native restoration and playback are separate. |
| [Native restore assessment](../python/src/ostf_sdk/FEATURES.tsv) | Stable scope | Check archive, device, renderer identity and saved state before native restoration. The host applies and verifies the state. |
| [PCM audit](../typescript/FEATURES.tsv) | Stable scope | TypeScript, JavaScript and Python verify the saved report, complete resource identities and package or external resource origins. |

<a id="area-notation"></a>
## Notation and editing

| Feature | Maturity | Scope and limits |
|---|---|---|
| [MusicXML exchange](notation.md#xml-status) | Stable scope | Initial tempo into Core and one mapped finite repeat into Core or OSTFP. No MXL or export. |
| [Score layout](../score-layout/FEATURES.tsv) | Preview | Coordinates for one staff and measure. No full engraving guarantee. |
| [Melody notation](../../examples/sdk/notation-melody/stable.md#melody) | Stable scope | One voice in 4/4 on an eighth-note grid. Create, replace and reopen with ties and rests. TypeScript and Python, Windows x64, 159 cases. Optional features remain scoped. |
| [Grouped meter](../grouped-meter/FEATURES.tsv) | Preview | Python and JavaScript calculate group spans. Tested in Windows command-line clients. |
| [Multi-measure rests](../multi-rests/FEATURES.tsv) | Preview | Grouped display and editing. Reveal or split by Performance Tick with fixed visits in one part. |
| [Rest grouping suggestions](../typescript/FEATURES.tsv) | Preview | Optional v1 flag in TypeScript and Python. Suggestions leave the score unchanged. |
| [Note and chord editing](../FEATURES.tsv) | Reference example | Python examples edit individual notes and chord voicings in supported Core scores. |
| [Phrase editing](notation.md#delete) | Reference example | Python examples for a selected voice. A published example ZIP does not extend SDK guarantees. |
| [Rhythm quantization](notation.md#swing-quantize) | Reference example | One voice, with strength and swing. Swing positions must fit the notation grid. |
| [Score playback tracking](notation.md#playhead) | Reference example | Map repeated passages to sounding notes in one voice. No DAW display test. |
| [Score recognition](notation.md#recognition) | Experimental | PDF and PNG fixtures produce candidate scores. Scanner and DAW integration unverified. [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |

<a id="area-arrangement"></a>
## Arrangement

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Generation candidate validation](../../examples/sdk/generation-validation/README.md#validation) | Stable scope | Python and TypeScript guarantee the order, severity and evidence references of seven local diagnostics for inspected candidates. Adoption remains with the host. |
| [Arrangement generation](score.md#arrangement) | Experimental | Compare and undo candidates in a reference host. External AI and DAW use unverified. |
| [Rhythm accompaniment](../../examples/sdk/scoped-generation/README.md#groove) | Experimental | The reference receiver checks drum timing and supports undo. No DAW or listening test. |

<a id="area-sound"></a>
## Instruments and DSP

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Keys instruments](effects.md#keys) | Stable scope | Windows (x64) C ABI 1, block rendering and KeysState 1 restore. Real-time deadlines excluded. |
| [Sine synthesizer](../portable-dsp/FEATURES.tsv) | Preview | C++17 single voices and voice pools. Windows tests cover software synthesis. |
| [Serial DSP rendering](../../examples/sdk/serial-dsp/stable.md#serial) | Stable scope | TypeScript and Python · Portable DSP 1.0.0 from reset, mono/stereo offline. Windows x64, SDK 1.1.27 and development builds, 50 cases each. Native ABI and real-time hosts excluded. |
| [Portable DSP block processing](effects.md#dsp-status) | Preview | Query the installed library. Stereo C ABI examples cover planar packet splitting and stopped replay using retained PCM and events. |
| [Filters and EQ](compatibility.md#dsp) | Preview | Prepare filter coefficients before processing audio blocks. |
| [Dynamics](compatibility.md#dsp) | Preview | Linked compression supports mono or stereo sidechain input. Check channel limits per effect. |
| [Stereo delay](effects.md#delay) | Preview | Ping-pong delay with mix and feedback changes. Offline checks at 44.1 and 48 kHz. |
| [Offline reverb](../portable-dsp/FEATURES.tsv) | Preview | Hall, Room, Plate and reverse reverb. C ABI plans for the first three use 48 kHz. |
| [Loudness and spectrum](../portable-dsp/FEATURES.tsv) | Preview | C++17 meters include stereo analysis. Playback and offline coverage differ. |

<a id="area-pitch"></a>
## Pitch and audio editing

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Offline pitch processing](../portable-dsp/FEATURES.tsv) | Preview | Mono PCM16 rendering through C ABI. Audition and editing prototypes are separate. |
| [Audio editing](pitch.md#audio-editing) | Experimental | Prototype for range selection and boundary checks. Warp rendering is planned. |
| [Pitch curve editing](pitch.md#audio-editing) | Experimental | Python and Node agree on 12 WAV excerpts. Fractional endpoints need a rounding choice. |
| [Pitch audition](pitch.md#audition) | Experimental | Muted browser playback and mock responses only. No listener ratings. |

<a id="area-voice"></a>
## Singing

| Feature | Maturity | Scope and limits |
|---|---|---|
| [IPA to WAV preview](singing.md#ipa) | Preview | WAV preview using a limited IPA inventory, constant tempo and up to 60 seconds. |
| [Internal Python singing engine](../python/src/ostf_sdk/FEATURES.tsv) | Experimental | Internal offline PCM implementation on Windows. No public Python API. |
| [External singing engines](singing.md#singing) | Experimental | Offline reference workflow. CPython is required for synthesis. No real-time verification. |
| [Hybrid vocal playback](singing.md#hybrid) | Experimental | Windows C++17 and CPython switch each voice between saved audio and offline synthesis. |
| [Vocal stem exchange](../../examples/sdk/offline-singing/native-stems.md) | Reference example | Node and C# exchange two synthesized voices on Windows. Offline block checks only. |
| [Vocal MIDI exchange](singing.md#midi) | Reference example | Python SMF 1 example for monophonic parts. Phonetics and timbre are excluded. |

<a id="area-analysis"></a>
## Analysis and separation

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Harmonic and percussive separation](analysis.md#separation) | Preview | HPSS produces two offline estimates. They do not identify instruments. |
| [Pitch-guided extraction](analysis.md#attacks) | Preview | pitch-comb needs note spans and frequencies. Other sounds can share harmonics. |
| [Planar clip separation](../source-separation/FEATURES.tsv) | Preview | Native offline processing uses separate channel buffers and stages the entire result. |
| [Block-based separation host](analysis.md#separation-blocks) | Reference example | Python offline host for mono and stereo at 8 kHz. No real-time guarantee. |
| [Onset analysis](analysis.md#analysis) | Experimental | Offline mono onset analysis, weak peak filtering and false positive attribution. No automatic edits. [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [Instrument stems](../source-separation/README.md) | Unsupported | No qualified method is registered for instrument-stems. |

<a id="area-tools"></a>
## Tools and hosts

| Feature | Maturity | Scope and limits |
|---|---|---|
| [Tools · TypeScript / JavaScript](../typescript/FEATURES.tsv) | Stable scope | TypeScript/JS · Highest shared revision, eligible operations in tool order or null. Host execution remains separate. [API](../typescript/README.md#tools-negotiation) |
| [Tools negotiation · Python](../python/src/ostf_sdk/FEATURES.tsv) | Stable scope | Highest shared revision, eligible operations in tool order or None. No execution or authorization. [API](../python/README.md#tools-negotiation) |
| [VST3 host](hosts.md#mac-playback) | Experimental | Windows and macOS reference hosts tested two instances of the same product. |
| [CLAP host](compatibility.md#hosts) | Experimental | Windows and macOS reference hosts test state recall and use alongside VST3. |
| [AUv3 host](compatibility.md#hosts) | Experimental | macOS reference host with CLAP. AUv2 has no recorded verification. |
| [AAX adapter](../../docs/DEVELOPMENT_PLAN.ja.md) | Out of scope | Outside the Tools adapter scope. A saved format identifier can still be present. |
