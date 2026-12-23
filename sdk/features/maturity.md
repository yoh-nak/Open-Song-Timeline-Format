# Maturity by feature

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← Catalog](README.md) · [Compatibility tables](compatibility.md)

<!-- Generated from sdk/features/daw.json, integration.json and maturity.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[Integration readiness](#integration) · [DAW workflow coverage](#daw) · [Feature maturity and evidence](#details)

<a id="status"></a>
## Status overview

Each row rates one scope. A stable feature can have an experimental extension. Counts include separate boundaries and are not a completion percentage.

**Implementation**  Stable contract **19** · Limited support **5** · Preview **18** · Experimental **20** · Reference example **16**

**Plans and gaps**  Planned **3** ([Audio warp rendering](#scope-warp-render) / [Two-device collaboration](#scope-network-devices) / [Synchronized remote playback](#scope-network-playback)) · Unsupported **2** ([Compressed MXL input](#scope-mxl) / [Instrument stems](#scope-stems))

**Evidence and guarantees**  Unverified **10** ([DAW playhead display](#scope-playback-verification) / [Scanner and DAW integration](#scope-recognition-verification) / [Live AI and DAW connection](#scope-arrangement-verification) / [Accompaniment in a DAW](#scope-groove-verification) / [Pitch listening assessment](#scope-audition-verification) / [Vocal synthesis verification limits](#scope-singing-host-verification) / [External MIDI input](#scope-midi-device) / [Multichannel audio input](#scope-audio-device) / [AUv2 host](#scope-auv2) / [Playback in vocal editors](#scope-vocal-editor-check)) · No guarantee **3** ([Rust crate · compiler ABI](#scope-rust-abi) / [Keys · real-time deadlines](#scope-keys-deadline) / [DSP · real-time playback](#scope-dsp-realtime))

**Responsibility and scope**  Host responsibility **4** · Out of scope **3** ([PCM audit · perceived quality](#scope-pcm-quality) / [AAX adapter](#scope-aax) / [VSQ / UST](#scope-legacy-vocal-files))

<a id="integration"></a>
## Integration readiness

[File conversion](#area-conversion) · [Scores and projects](#area-files) · [Notation and editing](#area-notation) · [Arrangement](#area-arrangement) · [Instruments and DSP](#area-sound) · [Pitch and audio editing](#area-pitch) · [Singing](#area-voice) · [Analysis and separation](#area-analysis) · [Tools and hosts](#area-tools) · [Network collaboration](#area-network)

- **DAW · Wired (3)**　[Score and project I/O](#scope-score-io) · [Tools discovery and execution](#scope-tools-runtime) · [VST3 host](#scope-hosts)
- **DAW · Dev build (3)**　[OSTF Lite](#scope-lite) · [MusicXML 4.0 · import](#scope-musicxml) · [Offline serial DSP](#scope-serial)
- **DAW · Tested (4)**　[Sine synthesizer](#scope-sine) · [Portable DSP block processing](#scope-dsp) · [Filters and EQ](#scope-filters) · [Dynamics](#scope-dynamics)
- **Plug-in · Test host (5)**　[OSTF Synth · CLAP instrument](#scope-instrument-clap) · [Tools discovery and execution](#scope-tools-runtime) · [VST3 host](#scope-hosts) · [CLAP host](#scope-clap) · [AUv3 host](#scope-au)
- **Plug-in · Tested (4)**　[Sine synthesizer](#scope-sine) · [Portable DSP block processing](#scope-dsp) · [Filters and EQ](#scope-filters) · [Dynamics](#scope-dynamics)
- **External device · OS output (8)**　[Keys · block synthesis](#scope-keys) · [Keys · real-time deadlines](#scope-keys-deadline) · [Portable DSP · C ABI](#scope-native-dsp) · [DSP · real-time playback](#scope-dsp-realtime) · [Portable DSP block processing](#scope-dsp) · [Dynamics](#scope-dynamics) · [Stereo delay](#scope-delay) · [Loudness and spectrum](#scope-meters)

- Compare targets in each feature row. Links identify evidence for the specific path and environment.
- **Tested** means processing in a real DAW. **Wired** identifies an integration in public application code. **Dev build** uses development code or test records. **Test host** covers plug-in loading or processing in a reference host.
- **OS output** covers Windows WASAPI measurements, including muted tests. Device models, microphone input, physical MIDI and deadlines require separate checks.
- **Component** needs integration. **Example only** is a starting point. **File only** covers exchange. **Host work** needs host implementation. **Unknown** lacks evidence. **Unavailable** has no current path. **—** means inapplicable.
- Tests cover VST3 sine voices, CLAP gain and filters, and compressor sidechains. The plug-in column includes hosting. Results apply only to the recorded configurations.

<a id="daw"></a>
## DAW workflow coverage

**27 tasks** · Direct **5** · Partial **10** · Example **8** · Host-led **4**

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
| [Tempo and meter maps](conversion.md#musicxml-import) | Partial | MusicXML 4.0 initial tempo import is stable. SMF tempo and meter changes use an example. | Tempo curves, clock sync and metronome |
| [Audio clip editing](../reference/python/archive.md#stage_ostfp_native_audio_region_crop) | Partial | Stage moves and trims of bound regions without rewriting the WAV. | Waveform view, crossfades and commit |
| [Take comping](../reference/python/archive.md#stage_ostfp_audio_visit_comp_selection) | Partial | Stage a take or silence for one repeat while preserving other choices. | Recording lanes, audition and joins |
| [Time stretching and warp](pitch.md#audio-editing) | Host-led | Window analysis is experimental. Warp rendering is planned. | Warp markers and time-stretch engine |
| [Offline mono pitch shift](../portable-dsp/FEATURES.tsv) | Direct | Render mono PCM16 through the pitch ABI. | Select intervals and supply pitch data |
| [Undo and redo](score.md#arrangement) | Example | SQLite example restores arrangement history across restarts. | Unified history across all editors |
| [Keyboard synthesis](effects.md#keys) | Direct | Keys ABI 1 renders blocks and restores state on Windows x64. | Schedule MIDI and meet device deadlines |
| [Sampler and drum pads](../FEATURES.tsv) | Host-led | Package assets can be read. No general sampler verified. | Key zones, velocity layers and voice allocation |
| [Channel mixer](effects.md#dsp-status) | Partial | Apply gain and smooth changes in audio blocks. | Track summing, pan law, solo and mute |
| [Buses, sends and sidechains](../reference/python/audio.md#render_portable_dsp_serial) | Partial | Serial DSP accepts a separate detector signal for compression. | Build the bus graph, returns and delay compensation |
| [Serial insert effects](../../examples/sdk/serial-dsp/stable.md#serial) | Direct | Stable for offline Portable DSP 1.0.0 mono and stereo chains from reset. | Choose the chain and supply buffers |
| [Parameter automation](../reference/python/archive.md#insert_ostfp_device_automation_point) | Partial | Edit step automation points at source ticks in OSTFP. | Record gestures, interpolate and schedule playback |
| [Third-party plug-ins](compatibility.md#hosts) | Example | Reference hosts cover selected VST3, CLAP and AUv3 configurations. | Scan, isolate and qualify each plug-in |
| [Loudness and spectrum metering](../portable-dsp/FEATURES.tsv) | Direct | C++17 meters analyze the supplied samples. | Choose tap points and draw meters |
| [Track freeze](../reference/python/archive.md#stage_draft_track_freeze) | Partial | Draft API packages a verified render and preserves the source. | Render the track and switch playback sources |
| [Mixdown and WAV export](compatibility.md#formats) | Partial | Serial DSP produces PCM. WAV writing is shown in offline examples. | Render all tracks, mix buses, handle tails and encode |
| [Stem export](../../examples/sdk/offline-singing/native-stems.md) | Example | Node and C# example exchanges two synthesized vocal stems. | Select and batch-render arbitrary tracks or buses |
| [Network collaboration](network.md#network-delivery) | Example | Check saved ranges and the receipt before retrying a WAV edit. | Enrollment, certificate issuance, live revocation and cross-device trust policy remain host responsibilities. |
| [Project note exchange](conversion.md#dawproject) | Example | Experimental Core interchange with DAWproject and four vocal formats. Lyrics and velocity support differ. | Review losses and test in the destination editor |
| [Vocal arrangement and recall](singing.md#voice-binding) | Example | Two-voice IPA example with selective resynthesis and verified stored WAVs. | Manage cast, fonts and playback policy |

<a id="details"></a>
## Feature maturity and evidence

Follow each feature link for evidence. The rating covers only the stated interface and environment. Machine-assisted text.

[File conversion](#area-conversion) · [Scores and projects](#area-files) · [Notation and editing](#area-notation) · [Arrangement](#area-arrangement) · [Instruments and DSP](#area-sound) · [Pitch and audio editing](#area-pitch) · [Singing](#area-voice) · [Analysis and separation](#area-analysis) · [Tools and hosts](#area-tools) · [Network collaboration](#area-network)

- Stable contracts apply only to the stated interfaces and inputs. Limited support covers implemented extensions. A preview may change. A candidate is packaged for evaluation.
- Experimental means prototype. An example covers the sample workflow. Planned means explicitly documented work. Unsupported means no qualifying implementation.
- Unverified means evidence is missing. No guarantee means a property such as timing is not promised, even when measured. Host responsibilities and explicit exclusions are separate from development work.

<a id="area-conversion"></a>
## File conversion

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [DAWproject note exchange](conversion.md#dawproject)<a id="scope-exchange-dawproject"></a> | **Experimental** | File only | Unknown | — | Python, constant 4/4, one beat clip per track. 24 notes and velocities reopened. Both XML files passed XSD. No audio or plug-ins. |
| [MusicXML interchange](conversion.md#musicxml-io)<a id="scope-musicxml-roundtrip"></a> | **Experimental** | File only | Unknown | — | Python CLI. 1–8 aligned parts, 1–2 voices each. Two verses, language tags, ties for dotted and double-dotted notes and equal-length chords up to 8 pitches. No lyric extensions or repeats. |
| [MusicXML 4.0 · import](conversion.md#musicxml-import)<a id="scope-musicxml"></a> | **Stable contract** | [Dev build](../../docs/STUDIO_INTEGRATION.md#musicxml) | Unknown | — | Uncompressed input. Import initial tempo into Core or one mapped finite repeat into Core or OSTFP. |
| [Compressed MXL input](../SCOPE.json)<a id="scope-mxl"></a> | **Unsupported** | Unavailable | Unavailable | — | The importer accepts uncompressed MusicXML only. |
| [MusicXML 4.0 · Python CLI export](../../examples/sdk/musicxml-playback/roundtrip.md#guide)<a id="scope-xml-export"></a> | **Limited support** | File only | Unknown | — | 1–8 aligned SDK parts. Written verses or plain one-to-one vocal text. No phonetics. |
| [Vocal project exchange · SVP](conversion.md#svp)<a id="scope-exchange-svp"></a> | **Experimental** | File only | Unknown | — | Python via LibreSVIP. Three parts, 24 notes and lyrics round-tripped. No tuning or host verification. |
| [Vocal project exchange · VSQX](conversion.md#vsqx)<a id="scope-exchange-vsqx"></a> | **Experimental** | File only | Unknown | — | Python via LibreSVIP. Three parts, 24 notes and lyrics round-tripped. No tuning or host verification. Specify output language to avoid lyric changes. |
| [Vocal project exchange · VPR](conversion.md#vpr)<a id="scope-exchange-vpr"></a> | **Experimental** | File only | Unknown | — | Python via LibreSVIP. Three parts, 24 notes and lyrics round-tripped. No tuning or host verification. Blank track names are regenerated. |
| [Vocal project exchange · USTX](conversion.md#ustx)<a id="scope-exchange-ustx"></a> | **Experimental** | File only | Unknown | — | Python via LibreSVIP. Three parts, 24 notes and lyrics round-tripped. No tuning or host verification. |
| [VSQ / UST](../../examples/sdk/note-exchange.md#guide)<a id="scope-legacy-vocal-files"></a> | **Out of scope** | Unavailable | Unavailable | — | Legacy VSQ and UST are outside this converter. VSQX and USTX are separate formats. |
| [Playback in vocal editors](../../examples/sdk/note-exchange.md#guide)<a id="scope-vocal-editor-check"></a> | **Unverified** | Unknown | Unknown | — | The conversion checks compare note data. Opening the files and singing in the destination products remain untested. |

<a id="area-files"></a>
## Scores and projects

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Score and project I/O](../SCOPE.json)<a id="scope-score-io"></a> | **Stable contract** | [Wired](../../docs/STUDIO_INTEGRATION.md#ostfp) | Unknown | — | TypeScript and Python. Stability covers only the nine SDK 1.0 contracts. |
| [Package C · preflight](../FEATURES.tsv)<a id="scope-native-package"></a> | **Stable contract** | Component | Unknown | — | ABI 1 verifies the archive, checks supplied assets and returns a verified score overview. |
| [Package C · extended report](../SCOPE.json)<a id="scope-package-report"></a> | **Stable contract** | Component | Unknown | — | ABI 1 reports operation gates, verified external assets and saved retained-audio references when resolved. Playback requires its own checks. |
| [OSTFP reader · C++](../cpp/README.md#ostfp-stable-reading)<a id="scope-native-package-languages"></a> | **Stable contract** | Component | Unknown | — | C++17 read-only source contract for supported ZIP32 edition pairs and ASCII paths. |
| [Rust · OSTFP reader](../rust/README.md)<a id="scope-rust"></a> | **Stable contract** | Component | Unknown | — | Read-only source contract for ZIP32 packages with supported version pairs and ASCII paths. |
| [Rust · binary compatibility via Package C](../../examples/sdk/package-c-rust/README.md)<a id="scope-rust-package-c-binary"></a> | **Stable contract** | Component | Unknown | — | Windows x64 OSTFP preflight with a compatible Package C ABI 1 DLL. The executable can remain fixed across DLL changes. |
| [Rust crate · compiler ABI](../rust/README.md#package-c-binary-boundary)<a id="scope-rust-abi"></a> | **No guarantee** | — | — | — | Rust 1.85.1 and 1.86.0 reject each other's .rlib metadata. Rebuild Rust crates together or use the tested DLL C ABI. |
| [Rust-built library · replaceable Score reader](../rust/score-c-abi/README.md)<a id="scope-rust-score-c-abi"></a> | **Reference example** | Component | Unknown | — | A fixed prior client and current builds passed the Score C ABI replay on Windows x64, Linux x64 and macOS arm64. |
| [OSTF Lite](../reference/README.md#lite-stable-scope)<a id="scope-lite"></a> | **Stable contract** | [Dev build](../../docs/STUDIO_INTEGRATION.md#score) | Unknown | — | Lite 1.0 conversion to Core and bounded Core/OSTFP export in TypeScript, JavaScript and Python. Review reported omissions before saving. |
| [Lite note windows](../API_REFERENCE.md#read-a-lite-note-window)<a id="scope-lite-window"></a> | **Stable contract** | Component | Unknown | — | TypeScript, JavaScript and Python return full note gates overlapping a half-open Lite 1.0.0 Source Tick window. |
| [Plug-in state in OSTFP](../typescript/FEATURES.tsv)<a id="scope-plugin-state"></a> | **Stable contract** | Component | Component | — | Replace and reopen one exclusively bound local VST3, CLAP or AU state. |
| [Restore preflight](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-restore"></a> | **Stable contract** | Component | Component | — | Checks archive, device, renderer and state. Returns blocked or requires-check with findings. |
| [Applying plug-in state](../SCOPE.json)<a id="scope-restore-host"></a> | **Host responsibility** | Host work | Host work | — | The host loads the plug-in, applies state and checks readback or playback. Preflight alone cannot confirm success. |
| [PCM audit](../typescript/FEATURES.tsv)<a id="scope-pcm"></a> | **Stable contract** | Component | Unknown | — | TypeScript, JavaScript and Python verify the saved report, complete resource identities and package or external resource origins. |
| [PCM audit · perceived quality](../SCOPE.json)<a id="scope-pcm-quality"></a> | **Out of scope** | — | — | — | The saved evidence check does not rate the sound or recompute the PCM. |
| [External MIDI input](maturity.md#daw)<a id="scope-midi-device"></a> | **Unverified** | Host work | Unknown | Unknown | File exchange and injected note events do not verify MIDI ports, device timestamps or live capture. |

<a id="area-notation"></a>
## Notation and editing

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Score layout](../score-layout/FEATURES.tsv)<a id="scope-layout"></a> | **Preview** | Component | Unknown | Unknown | Coordinates for one staff and measure. No full engraving guarantee. |
| [Single-voice notation](../../examples/sdk/notation-melody/stable.md#melody)<a id="scope-melody"></a> | **Stable contract** | Component | Unknown | — | TypeScript and Python, 4/4, PPQ 480, eighth grid, 1–64 bars. Create, replace and reopen including rests and ties. 159 Windows x64 cases. |
| [Extended notation](../../examples/sdk/notation-melody/voices.md#voices)<a id="scope-notation-options"></a> | **Stable contract** | Component | Unknown | — | One staff, up to two voices and eight notes per chord. Meter changes, pickups, dotted rhythm, triplets and quintuplets. TypeScript and Python, Windows x64, 72 cases. |
| [Piano staff and beam editing](../../examples/sdk/notation-melody/staff.md#staff)<a id="scope-piano-staff"></a> | **Reference example** | Example only | Unknown | — | Python CLI. TypeScript verified cross-staff 6/8 hooks, ties, graces and OSTFP. No DAW or renderer. Windows x64 · SDK 1.1.27 + develop |
| [Grouped meter](../grouped-meter/FEATURES.tsv)<a id="scope-meter"></a> | **Preview** | Component | Unknown | — | Python and JavaScript calculate group spans. Tested in Windows command-line clients. |
| [Multi-measure rests](../multi-rests/FEATURES.tsv)<a id="scope-notation"></a> | **Preview** | Component | Unknown | — | Grouped display and editing. Reveal or split by Performance Tick with fixed visits in one part. |
| [Rest grouping suggestions](../typescript/FEATURES.tsv)<a id="scope-rest-hints"></a> | **Preview** | Component | Unknown | — | Optional v1 flag in TypeScript and Python. Suggestions leave the score unchanged. |
| [Note and chord editing](../FEATURES.tsv)<a id="scope-chords"></a> | **Reference example** | Example only | Unknown | — | Python examples edit individual notes and chord voicings in supported Core scores. |
| [Phrase editing](notation.md#delete)<a id="scope-phrase"></a> | **Reference example** | Example only | Unknown | — | Python examples for a selected voice. A published example ZIP does not extend SDK guarantees. |
| [Rhythm quantization](notation.md#swing-quantize)<a id="scope-quantize"></a> | **Reference example** | Example only | Unknown | — | One voice, with strength and swing. Swing positions must fit the notation grid. |
| [Score playback tracking](notation.md#playhead)<a id="scope-playback"></a> | **Reference example** | Example only | Unknown | — | Map repeated passages to sounding notes in one voice. |
| [DAW playhead display](notation.md#playhead)<a id="scope-playback-verification"></a> | **Unverified** | Unknown | Unknown | — | No DAW display test for the reference note mapping. |
| [Score recognition](notation.md#recognition)<a id="scope-recognition"></a> | **Experimental** | Component | Unknown | Unknown | PDF and PNG fixtures produce candidate scores. Unread items are held for review. [PDF / PNG](../../examples/sdk/score-recognition/README.md#printed-spacing) |
| [Scanner and DAW integration](notation.md#recognition)<a id="scope-recognition-verification"></a> | **Unverified** | Unknown | Unknown | Unknown | Tests used supplied files and simulated scans. Physical scanners and DAW integration remain unverified. |

<a id="area-arrangement"></a>
## Arrangement

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Generation candidate diagnostics](../../examples/sdk/generation-validation/README.md#validation)<a id="scope-validation"></a> | **Stable contract** | Component | Unknown | — | Python and TypeScript preserve the order, severity and evidence references of seven diagnostics on inspected candidates. |
| [Candidate adoption](../../examples/sdk/generation-validation/README.md#validation)<a id="scope-adoption"></a> | **Host responsibility** | Host work | Host work | — | The host decides whether to apply a candidate after reviewing diagnostics. |
| [Arrangement generation](score.md#arrangement)<a id="scope-arrangement"></a> | **Experimental** | Example only | Unknown | — | Reference hosts compare candidates and support batch apply and undo. |
| [Live AI and DAW connection](score.md#arrangement)<a id="scope-arrangement-verification"></a> | **Unverified** | Unknown | Unknown | — | Local tests do not establish live provider or DAW behavior. |
| [Rhythm accompaniment](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove"></a> | **Experimental** | Example only | Unknown | — | Both reference hosts checked drum timing and undo, including a 6/8 bar. |
| [Accompaniment in a DAW](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove-verification"></a> | **Unverified** | Unknown | Unknown | — | No DAW playback or listening evaluation for the generated groove. |

<a id="area-sound"></a>
## Instruments and DSP

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Keys · block synthesis](effects.md#keys)<a id="scope-keys"></a> | **Stable contract** | Component | Component | [OS output](effects.md#keys) | Keys 0.27.0 on Windows x64 covers C ABI 1, block rendering and KeysState 1 restore. |
| [OSTF Synth · CLAP instrument](../instrument-dsp/plugin/CLAP.md)<a id="scope-instrument-clap"></a> | **Preview** | Unknown | [Test host](../instrument-dsp/FEATURES.tsv) | Unknown | Windows x64, MIDI 1.0, 16 channels and 96 controls. A reference host checked automation and state recall. DAW use and hardware input remain unverified. |
| [Keys · real-time deadlines](effects.md#keys)<a id="scope-keys-deadline"></a> | **No guarantee** | Unknown | Unknown | [OS output](effects.md#keys) | Silent WASAPI trials saw two empty queues. A separate MMCSS Audio run saw none in 7,182 refills. Results depend on the host. |
| [Sine synthesizer](../portable-dsp/FEATURES.tsv)<a id="scope-sine"></a> | **Preview** | [Tested](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | [Tested](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | Unknown | C++17 single voices and voice pools. Windows tests cover software synthesis. |
| [Offline serial DSP](../../examples/sdk/serial-dsp/stable.md#serial)<a id="scope-serial"></a> | **Stable contract** | [Dev build](../../docs/STUDIO_INTEGRATION.md#dsp) | Unknown | — | TypeScript and Python process Portable DSP 1.0.0 mono or stereo from reset. 50 cases each on SDK 1.1.27 and development builds, Windows x64. |
| [Portable DSP · C ABI](../portable-dsp/FEATURES.tsv)<a id="scope-native-dsp"></a> | **Preview** | Component | Component | [OS output](../../examples/sdk/effects-host/FEATURES.tsv) | Optional C ABI 1 build. Query individual effect capabilities in the installed library. |
| [DSP · real-time playback](../../examples/sdk/effects-host/FEATURES.tsv)<a id="scope-dsp-realtime"></a> | **No guarantee** | Unknown | Unknown | [OS output](../../examples/sdk/effects-host/FEATURES.tsv) | Windows WASAPI reference runs observed an empty output queue. Measure the target device and buffer size. |
| [Portable DSP block processing](effects.md#dsp-status)<a id="scope-dsp"></a> | **Preview** | [Tested](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [Tested](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [OS output](../../examples/sdk/effects-host/FEATURES.tsv) | Query the installed library. Stereo C ABI examples cover planar packet splitting and stopped replay using retained PCM and events. DAW evidence covers the CLAP gain chain. |
| [Filters and EQ](compatibility.md#dsp)<a id="scope-filters"></a> | **Preview** | [Tested](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [Tested](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | Unknown | Prepare filter coefficients before processing audio blocks. DAW evidence covers the filter in the CLAP gain chain. |
| [Dynamics](compatibility.md#dsp)<a id="scope-dynamics"></a> | **Preview** | [Tested](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [Tested](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [OS output](../../examples/sdk/effects-host/FEATURES.tsv) | Linked compression supports mono or stereo sidechain input. Check channel limits per effect. DAW and plug-in results cover the compressor sidechain only. |
| [Stereo delay](effects.md#delay)<a id="scope-delay"></a> | **Preview** | Component | Component | [OS output](../../examples/sdk/effects-host/FEATURES.tsv) | Ping-pong delay with mix and feedback changes. Offline checks at 44.1 and 48 kHz. |
| [Offline reverb](../portable-dsp/FEATURES.tsv)<a id="scope-reverb"></a> | **Preview** | Component | Component | — | Hall, Room, Plate and reverse reverb. C ABI plans for the first three use 48 kHz. |
| [Loudness and spectrum](../portable-dsp/FEATURES.tsv)<a id="scope-meters"></a> | **Preview** | Component | Component | [OS output](../../examples/sdk/effects-host/FEATURES.tsv) | C++17 meters include stereo analysis. Playback and offline coverage differ. |
| [Multichannel audio input](maturity.md#daw)<a id="scope-audio-device"></a> | **Unverified** | Host work | Unknown | Unknown | Output and loopback observations do not establish microphone or audio interface recording. The host must manage input and monitoring. |

<a id="area-pitch"></a>
## Pitch and audio editing

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Offline pitch processing](../portable-dsp/FEATURES.tsv)<a id="scope-pitch"></a> | **Preview** | Component | Component | — | Mono PCM16 rendering through C ABI. Audition and editing prototypes are separate. |
| [Audio range editing](pitch.md#audio-editing)<a id="scope-audio-editing"></a> | **Experimental** | Example only | Unknown | — | Python prototype checks analysis windows and boundaries. 156 WAVs matched over 52 ranges. |
| [Audio warp rendering](pitch.md#audio-editing)<a id="scope-warp-render"></a> | **Planned** | Unavailable | Unavailable | — | Time-warp rendering is planned. Window selection does not change the duration of a recording. |
| [Pitch curve trim and extension](pitch.md#audio-editing)<a id="scope-curve"></a> | **Experimental** | Example only | Unknown | — | Python and Node matched 12 excerpt WAVs with explicit endpoint rounding and 48 mono extension WAVs. |
| [Pitch audition](pitch.md#audition)<a id="scope-audition"></a> | **Experimental** | Example only | Unknown | — | Muted browser playback and simulated responses tested. |
| [Pitch listening assessment](pitch.md#audition)<a id="scope-audition-verification"></a> | **Unverified** | — | — | — | No human listener ratings are recorded. |

<a id="area-voice"></a>
## Singing

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [IPA to WAV preview](singing.md#ipa)<a id="scope-singing"></a> | **Preview** | Example only | Unknown | — | WAV preview using a limited IPA inventory, constant tempo and up to 60 seconds. |
| [Internal Python singing engine](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-singing-internal"></a> | **Experimental** | Example only | Unknown | Unknown | Internal offline PCM implementation on Windows. No public Python API. |
| [External singing engines](singing.md#singing)<a id="scope-singing-host"></a> | **Experimental** | Example only | Unknown | — | The host chooses singers and an offline engine per voice. CPython runs the example synthesis. The host can also play verified stored audio. |
| [Voice casting and external voice fonts](singing.md#voice-binding)<a id="scope-voice-binding"></a> | **Reference example** | Example only | Unknown | — | Windows x64 · Node + CPython, ipa-formants/1. Two fonts, manual IPA in five languages. Changing the lower voice affected only its PCM. Unsupported phonemes are reported. |
| [Vocal playback from OSTFP](singing.md#voice-archive)<a id="scope-voice-archive"></a> | **Reference example** | Example only | Unknown | — | Windows x64 · Two voices. Stored playback uses Node and the built TypeScript SDK without Python or fonts. C# samples matched across all three modes. Identity mismatches rejected. |
| [Selective vocal resynthesis](singing.md#refresh-host)<a id="scope-refresh-host"></a> | **Reference example** | Example only | Unknown | — | Windows x64 · Node, CPython and C#. Two voices. Reopening unchanged input took zero render calls, a lower note edit one, shared lyrics two. A tempo change required a full render. |
| [Incremental stem delivery](singing.md#stem-session)<a id="scope-stem-session"></a> | **Reference example** | Example only | Unknown | — | Windows x64 · singing-stem-edit/1. Node to C# patches reproduced both complete stems exactly. Python to Node still transfers full PCM. Offline only. |
| [Vocal synthesis verification limits](singing.md#singing)<a id="scope-singing-host-verification"></a> | **Unverified** | Unknown | Unknown | Unknown | Two synthetic fonts and manually supplied IPA do not establish automatic pronunciation, real-time performance, DAW compatibility or listening quality. |
| [Hybrid vocal playback](singing.md#hybrid)<a id="scope-hybrid"></a> | **Experimental** | Example only | Unknown | — | Windows C++17 and CPython switch each voice between saved audio and offline synthesis. |
| [Vocal stem exchange](../../examples/sdk/offline-singing/native-stems.md)<a id="scope-vocals"></a> | **Reference example** | Example only | Unknown | — | Node and C# exchange two synthesized voices on Windows. Offline block checks only. |
| [Vocal MIDI exchange](singing.md#midi)<a id="scope-vocal-midi"></a> | **Reference example** | File only | Unknown | — | Python SMF 1 example for monophonic parts. Phonetics and timbre are excluded. |

<a id="area-analysis"></a>
## Analysis and separation

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Harmonic and percussive separation](analysis.md#separation)<a id="scope-hpss"></a> | **Preview** | Component | Component | — | HPSS produces two offline estimates. They do not identify instruments. |
| [Pitch-guided extraction](analysis.md#attacks)<a id="scope-guided"></a> | **Preview** | Component | Component | — | pitch-comb needs note spans and frequencies. Other sounds can share harmonics. |
| [Planar clip separation](../source-separation/FEATURES.tsv)<a id="scope-planar"></a> | **Preview** | Component | Component | — | Native offline processing uses separate channel buffers and stages the entire result. |
| [Block separation and session recall](analysis.md#separation-blocks)<a id="scope-separation-host"></a> | **Reference example** | Example only | Unknown | — | Python host tested 8 kHz blocks and 48 kHz mono/stereo relocation and reopening with exact WAV resave for both methods. One source pair per folder. |
| [Onset analysis](analysis.md#analysis)<a id="scope-onsets"></a> | **Experimental** | Example only | Unknown | — | Offline mono onset analysis, spectral ranks and synthetic pitch tests under noise. No automatic edits. [audio-analysis](../../examples/sdk/audio-analysis/README.md) |
| [Instrument stems](../source-separation/README.md)<a id="scope-stems"></a> | **Unsupported** | Unavailable | Unavailable | — | No qualified method is registered for instrument-stems. |

<a id="area-tools"></a>
## Tools and hosts

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Tools negotiation · TypeScript / JS](../typescript/FEATURES.tsv)<a id="scope-negotiation"></a> | **Stable contract** | Component | Unknown | — | Highest common revision, eligible operations in tool order or null. [API](../typescript/README.md#tools-negotiation) |
| [Tools negotiation · Python](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-python-tools"></a> | **Stable contract** | Component | Unknown | — | Highest common revision, eligible operations in tool order or None. [API](../python/README.md#tools-negotiation) |
| [Tools discovery and execution](hosts.md#tools-status)<a id="scope-tools-runtime"></a> | **Experimental** | [Wired](../../docs/STUDIO_INTEGRATION.md#tools) | [Test host](compatibility.md#hosts) | — | Windows and macOS reference hosts verified VST3/CLAP replacement and missing effect recovery. Windows also verified discovery with authorized workers. The DAW connection covers VST3 proposals. |
| [Tool edit approval](../../examples/sdk/tools-editing/README.md)<a id="scope-tools-approval"></a> | **Host responsibility** | Host work | Host work | — | The host reviews and authorizes edits after negotiation. |
| [VST3 host](hosts.md#mac-playback)<a id="scope-hosts"></a> | **Experimental** | [Wired](../../docs/STUDIO_INTEGRATION.md#tools) | [Test host](compatibility.md#hosts) | — | Windows/macOS probes tested two instances and recovery. Windows rediscovery. DAW path covers VST3 discovery and proposals. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-discovery) |
| [CLAP host](compatibility.md#hosts)<a id="scope-clap"></a> | **Experimental** | Unknown | [Test host](compatibility.md#hosts) | — | Windows/macOS reference tests cover stereo isolation, Undo, OSTFP recovery and VST3 pairing. Windows tested rediscovery. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-discovery) |
| [AUv3 host](compatibility.md#hosts)<a id="scope-au"></a> | **Experimental** | Unknown | [Test host](compatibility.md#hosts) | — | The macOS reference host tested AUv3 alongside CLAP. |
| [AUv2 host](compatibility.md#hosts)<a id="scope-auv2"></a> | **Unverified** | Unknown | Unknown | — | No recorded AUv2 loading or state recall test. AUv3 results cover only AUv3. |
| [AAX adapter](../../docs/DEVELOPMENT_PLAN.ja.md)<a id="scope-aax"></a> | **Out of scope** | Unavailable | Unavailable | — | Outside the Tools adapter scope. A saved format identifier can still be present. |

<a id="area-network"></a>
## Network collaboration

| Feature or scope | Status | DAW | Plug-in | External device | Current support and evidence |
|---|---|---|---|---|---|
| [Project range transfer](network.md#exchange-ranges)<a id="scope-exchange-ranges"></a> | **Limited support** | Component | Unknown | — | Efficient Exchange 1.0.0. Windows loopback HTTP example replaces a 60 s synthetic WAV in 46 ranges including Score and Manifest. SQLite stores ranges. Final checks load the whole project. |
| [Edit proposals and conflicts](network.md#exchange-review)<a id="scope-exchange-review"></a> | **Limited support** | Component | Unknown | — | Closed 5.4 musical snapshots only. The host approves each scope and commits the project and receipt together. |
| [Recover an edit after disconnect](network.md#network-recovery)<a id="scope-network-recovery"></a> | **Reference example** | Example only | Unknown | — | Windows loopback HTTP. Python resumes after SQLite fills during upload or commit. A retry produces one revision. Python and Node.js also recover short edits. No DAW. |
| [Distributed Session 0.7 history](network.md#session-history)<a id="scope-session-history"></a> | **Limited support** | Component | Unknown | — | Replay verified events, track assignments and position from a trusted snapshot. SQLite storage revisions are separate from performance state. |
| [Distributed Session 0.8 reading](network.md#session-read)<a id="scope-session-read"></a> | **Limited support** | Component | Unknown | — | Core 6.0.0 reader checks document roles and bindings for snapshots and events. Full event application remains open. |
| [Participant access](../../examples/sdk/network/README.md)<a id="scope-network-access"></a> | **Host responsibility** | Host work | Unknown | Unknown | Enrollment, certificate issuance, live revocation and cross-device trust policy remain host responsibilities. |
| [Two-device collaboration](../../examples/sdk/network/README.md)<a id="scope-network-devices"></a> | **Planned** | Unknown | Unknown | Planned | Next test the same receipt over authenticated HTTPS with delay, loss and retries. |
| [Synchronized remote playback](../../examples/sdk/network/README.md)<a id="scope-network-playback"></a> | **Planned** | Unknown | Unknown | Planned | Measure clock drift and Visit alignment across devices. No live ensemble latency guarantee. |
| [Resume an edit with mutual TLS](network.md#network-mtls)<a id="scope-network-mtls"></a> | **Reference example** | Example only | Unknown | — | Windows loopback HTTPS, TLS 1.3. Python and Node.js resume a 200 ms WAV after certificate rotation and recover a lost receipt. Old certificates and grants are rejected on restart. |
| [Automatic HTTPS recovery](network.md#network-delivery)<a id="scope-network-delivery"></a> | **Reference example** | Example only | Unknown | — | Python, Windows loopback mTLS. A 200 ms WAV needed one range retry after delay, loss and replay. A 60 s WAV used 46 ranges sent once and one revision. No two-device packet test. |
