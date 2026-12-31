# Maturity by feature

[![English](../../docs/images/nav/lang-en.svg)](maturity.md) [![日本語](../../docs/images/nav/lang-ja.svg)](maturity.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](maturity.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](maturity.zh.md)

[← Catalog](README.md) · [Compatibility tables](compatibility.md)

<!-- Generated from sdk/features/daw.json, integration.json, maturity.json and tools-access.json. Update the existing feature ID. -->
<a id="capabilities"></a>
[Symbol key](#legend) · [Integration readiness](#integration) · [SDK maturity by DAW feature](#daw) · [Feature maturity and evidence](#details)

<a id="status"></a>
## Status overview

◎ covers only a published SDK commitment or a versioned ABI checked against an older consumer or frozen implementation. ◆ records comparison with SDK 1.1.27 on the stated cases. Neither predicts field reliability. R marks a failing regression check.

Each row rates one scope. A stable feature can have an experimental extension. Counts include separate boundaries and are not a completion percentage.

**Implementation**  ◎ Stable contract **6** · ◆ Compared with 1.1.27 **10** · ◐ Limited support **29** · P Preview **50** · △ Experimental **34** · E Reference example **48**

**Plans and gaps**  ◇ Planned **2** ([External analysis requests](#scope-analysis-external) / [Synchronized remote playback](#scope-network-playback)) · × Unsupported **1** ([Instrument stems](#scope-stems))

**Evidence and guarantees**  ? Unverified **16** ([DAW playhead display](#scope-playback-verification) / [Scanner and DAW integration](#scope-recognition-verification) / [Complete song from a text prompt](#scope-gen-full-song) / [Live AI and DAW connection](#scope-arrangement-verification) / [Accompaniment in a DAW](#scope-groove-verification) / [Pitch listening assessment](#scope-audition-verification) / [Automatic pronunciation from lyrics](#scope-singing-auto-pronunciation) / [Lyric clarity and naturalness](#scope-singing-quality) / [External MIDI input](#scope-midi-device) / [Multichannel audio input](#scope-audio-device) / [Automatic noise reduction to audio](#scope-noise-reduction) / [Extract lyrics from singing](#scope-singing-transcription) / [Independent DAW integration](#scope-sync-daw) / [AUv2 host](#scope-auv2) / [Two-device collaboration](#scope-network-devices) / [Playback in vocal editors](#scope-vocal-editor-check)) · ! No guarantee **3** ([Rust crate · compiler ABI](#scope-rust-abi) / [Keys · real-time deadlines](#scope-keys-deadline) / [DSP · real-time playback](#scope-dsp-realtime))

**Responsibility and scope**  H Host responsibility **5** · — Out of scope **2** ([PCM audit · perceived quality](#scope-pcm-quality) / [AAX adapter](#scope-aax))

<a id="integration"></a>
## Integration readiness

[File conversion](#area-conversion) · [Scores and projects](#area-files) · [Piano roll and MIDI editing](#area-midi-editing) · [Notation and editing](#area-notation) · [Music generation by part](#area-arrangement) · [Multi-bar arrangements](#area-composition) · [Selective regeneration](#area-regeneration) · [Review, audition and adoption](#area-generation-review) · [Playback, tempo and meter](#area-transport) · [Instruments and DSP](#area-sound) · [Pitch and audio editing](#area-pitch) · [Singing, pronunciation and casting](#area-voice) · [Vocal expression and listening tests](#area-voice-expression) · [Singing hosts, playback and resynthesis](#area-voice-host) · [Audio analysis, speech and lyrics](#area-analysis) · [Noise checks and reduction](#area-noise) · [Source separation and WAV export](#area-separation) · [Tools discovery and negotiation](#area-tools) · [Tools score edits and saving](#area-score-tools) · [Tools project sync](#area-project-sync) · [Plug-in control from Tools](#area-plugin-control) · [Host support by plug-in format](#area-plugin-formats) · [Network collaboration](#area-network)

- **DAW · D Dev build (24)**　[Chord and scale analysis](#scope-theory) · [OSTF Lite](#scope-lite) · [OSTFP score extraction and packaging](#scope-package-conversion) · [Score MIDI exchange · SMF 0/1](#scope-score-midi) · [ChordPro export](#scope-chordpro) · [Stereo audio export · 7 formats](#scope-rendered-audio) · [Audio assets · WAV, AIFF, FLAC](#scope-pcm-exchange) · [MIDI events · SMF 0/1](#scope-midi-events) · [DAWproject note exchange](#scope-exchange-dawproject) · [MusicXML interchange](#scope-musicxml-roundtrip) · [MusicXML 4.0 · import](#scope-musicxml) · [Compressed MXL interchange](#scope-mxl) · [Score PDF export · OSTF → PDF](#scope-pdf-export) · [Core tempo and meter maps](#scope-core-tempo-meter-map) · [Offline serial DSP](#scope-serial) · [Offline pitch processing](#scope-pitch) · [Audio warp rendering](#scope-warp-render) · [External singing engines](#scope-singing-host) · [DAW, plug-in and real-time playback](#scope-singing-host-verification) · [Vocal project exchange · SVP](#scope-exchange-svp) · [Vocal project exchange · VSQX](#scope-exchange-vsqx) · [Vocal project exchange · USTX](#scope-exchange-ustx) · [Audio clip crop and move](#scope-native-audio-region-edit) · [Audio Comp selection for one Visit](#scope-audio-visit-comp-selection)
- **DAW · ● Wired (6)**　[Score and project I/O](#scope-score-io) · [Plug-in discovery and loading](#scope-tools-runtime) · [Note velocity editing](#scope-tool-velocity) · [Note splitting](#scope-tool-split) · [Scale additions](#scope-tool-scale) · [VST3 host](#scope-hosts)
- **DAW · ✓ Tested (4)**　[Sine synthesizer](#scope-sine) · [Portable DSP block processing](#scope-dsp) · [Filters and EQ](#scope-filters) · [Dynamics](#scope-dynamics)
- **Plug-in · T Test host (21)**　[OSTF Synth · CLAP instrument](#scope-instrument-clap) · [Plug-in discovery and loading](#scope-tools-runtime) · [Note velocity editing](#scope-tool-velocity) · [Note splitting](#scope-tool-split) · [Scale additions](#scope-tool-scale) · [Project Sync · change notifications](#scope-sync-view) · [Read plug-in parameters](#scope-param-list) · [Live parameter changes](#scope-param-write) · [Parameter change notifications](#scope-param-notify) · [Block automation](#scope-param-block) · [Saved automation points](#scope-param-points) · [Independent plug-in instances](#scope-param-pair) · [Save and restore plug-in state](#scope-param-state) · [Inspect and reorder effects](#scope-chain-order) · [Insert an effect](#scope-chain-add) · [Remove an effect](#scope-chain-remove) · [Replace and recover effects](#scope-chain-replace) · [External app control](#scope-tools-client) · [VST3 host](#scope-hosts) · [CLAP host](#scope-clap) · [AUv3 host](#scope-au)
- **Plug-in · ✓ Tested (4)**　[Sine synthesizer](#scope-sine) · [Portable DSP block processing](#scope-dsp) · [Filters and EQ](#scope-filters) · [Dynamics](#scope-dynamics)
- **Plug-in · D Dev build (2)**　[External singing engines](#scope-singing-host) · [DAW, plug-in and real-time playback](#scope-singing-host-verification)
- **External device · ◇ Planned (18)**　[OSTFP score extraction and packaging](#scope-package-conversion) · [Score MIDI exchange · SMF 0/1](#scope-score-midi) · [ChordPro export](#scope-chordpro) · [Stereo audio export · 7 formats](#scope-rendered-audio) · [Audio assets · WAV, AIFF, FLAC](#scope-pcm-exchange) · [MIDI events · SMF 0/1](#scope-midi-events) · [DAWproject note exchange](#scope-exchange-dawproject) · [MusicXML interchange](#scope-musicxml-roundtrip) · [MusicXML 4.0 · import](#scope-musicxml) · [Compressed MXL interchange](#scope-mxl) · [MusicXML 4.0 · Python CLI export](#scope-xml-export) · [Score recognition · PDF / PNG → OSTF](#scope-recognition) · [Score PDF export · OSTF → PDF](#scope-pdf-export) · [Vocal project exchange · SVP](#scope-exchange-svp) · [Vocal project exchange · VSQX](#scope-exchange-vsqx) · [Vocal project exchange · VPR](#scope-exchange-vpr) · [Vocal project exchange · USTX](#scope-exchange-ustx) · [VSQ / UST](#scope-legacy-vocal-files)
- **External device · O OS output (8)**　[Keys · block synthesis](#scope-keys) · [Keys · real-time deadlines](#scope-keys-deadline) · [Portable DSP · C ABI](#scope-native-dsp) · [DSP · real-time playback](#scope-dsp-realtime) · [Portable DSP block processing](#scope-dsp) · [Dynamics](#scope-dynamics) · [Stereo delay](#scope-delay) · [Loudness and spectrum](#scope-meters)

- Compare targets in each feature row. Links identify evidence for the specific path and environment.
- **Tested** means processing in a real DAW. **Wired** identifies an integration in public application code. **Dev build** uses development code or test records. **Test host** covers plug-in loading or processing in a reference host.
- **OS output** covers Windows WASAPI measurements, including muted tests. Device models, microphone input, physical MIDI and deadlines require separate checks.
- **Component** needs integration. **Example only** is a starting point. **File only** covers exchange. **Host work** needs host implementation. **Unknown** lacks evidence. **Unavailable** has no current path. **—** means inapplicable.
- Tests cover VST3 sine voices, CLAP gain and filters, and compressor sidechains. The plug-in column includes hosting. Results apply only to the recorded configurations.

<a id="daw"></a>
## SDK maturity by DAW feature

Ratings cover the SDK contribution in each row. The host supplies the remaining steps. The detailed totals count each underlying scope once.

[Piano roll and MIDI editing](#area-midi-editing) · [Rhythm quantization](#scope-quantize)

[Symbol key](#legend) · **Status**　**◎** Stable contract · **◆** Compared with 1.1.27 · **◐** Limited support · **P** Preview · **△** Experimental · **E** Reference example · **H** Host responsibility

**DAW / PLG / EXT**　**✓** Tested · **●** Wired · **D** Dev build · **T** Test host · **O** OS output · **A** Component · **E** Example only · **H** Host work · **?** Unknown · **◇** Planned · **—** Not applicable

**Tools**　**✓** Edit proposal · **◐** Selected operations · **H** Host action · **?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Open and save OSTFP](#scope-score-io) | **◎** | [●](../../docs/STUDIO_INTEGRATION.md#ostfp) | ? | — | ? | **SDK**　Open supported scores and packages, retain original bytes and package a score.<br>**Host**　File picker and autosave |
| [Transport and loops (frame control)](#scope-transport-frame-control) | **◐** | A | ? | — | ? | **SDK**　Python plans play, stop, seek and loop blocks.<br>**Host**　Audio device clock and instrument/DSP restoration |
| [Multitrack audio recording](../../examples/sdk/effects-host/FEATURES.tsv) | **H** | H | ? | ? | H | **SDK**　The WASAPI example tests output. No multitrack input path verified.<br>**Host**　Device input, arming, monitoring and disk streaming |
| [Live MIDI recording](../reference/python/score.md#read_core_midi_event_window) | **H** | H | ? | ? | H | **SDK**　Reads events already stored in Core. No live capture verified.<br>**Host**　MIDI ports, timestamps and latency compensation |
| [MIDI file exchange](#scope-score-midi) | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | **SDK**　Exchange Core notes and PPQ SMF 0/1 through the SDK worker.<br>**Host**　Track mapping and loss review |
| [Tempo and meter maps](#scope-core-tempo-meter-map) | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#studio-b) | ? | — | ? | **SDK**　Read the full authored Core map and convert Source Tick and audio-frame positions.<br>**Host**　Metronome, external clock and device playback |
| [Audio clip editing (crop and move)](#scope-native-audio-region-edit) | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | ? | — | ? | **SDK**　Stage source crops and timeline moves in device-free OSTFP. Preserve the original WAV.<br>**Host**　Waveform view, crossfade editing, commit and Undo |
| [Take comping (selection per Visit)](#scope-audio-visit-comp-selection) | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | ? | — | ? | **SDK**　Stage an existing Comp, silence or the saved default for one repeat. Preserve other Visits and media.<br>**Host**　Recording lanes, audition and building a new Comp |
| [Time stretching and warp](#scope-warp-render) | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | ? | — | ? | **SDK**　DAWproject clip export with pitch preservation<br>**Host**　Live warp markers and playback |
| [Offline mono pitch shift](#scope-pitch) | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | A | ◇ | ? | **SDK**　Render mono PCM16 through the pitch ABI.<br>**Host**　Select intervals and supply pitch data |
| [Undo and redo](#scope-arrangement) | **E** | E | ? | — | [H](#scope-tool-save) | **SDK**　SQLite example restores arrangement history across restarts.<br>**Host**　Unified history across all editors |
| [Keyboard synthesis](#scope-keys) | **◎** | A | A | [O](effects.md#keys) | ? | **SDK**　Keys ABI 1 renders blocks and restores state on Windows x64.<br>**Host**　Schedule MIDI and meet device deadlines |
| [Sampler and drum pads](#scope-native-package) | **H** | H | ? | — | H | **SDK**　Package assets can be read. No general sampler verified.<br>**Host**　Key zones, velocity layers and voice allocation |
| [Channel mixer](#scope-dsp) | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　Apply gain and smooth changes in audio blocks.<br>**Host**　Track summing, pan law, solo and mute |
| [Buses, sends and sidechains](#scope-dynamics) | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　Serial DSP accepts a separate detector signal for compression.<br>**Host**　Build the bus graph, returns and delay compensation |
| [Serial insert effects](#scope-serial) | **◆** | [D](../../docs/STUDIO_INTEGRATION.md#dsp) | ? | — | ? | **SDK**　Compared offline mono and stereo Portable DSP 1.0.0 chains from reset.<br>**Host**　Choose the chain and supply buffers |
| [Parameter automation](#scope-param-points) | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | [✓](#scope-param-points) | **SDK**　Edit step automation points at source ticks in OSTFP.<br>**Host**　Record gestures, interpolate and schedule playback |
| [Third-party plug-ins](#scope-tools-runtime) | **△** | [●](../../docs/STUDIO_INTEGRATION.md#tools) | [T](compatibility.md#hosts) | — | [◐](#scope-param-list) | **SDK**　Reference hosts cover selected VST3, CLAP and AUv3 configurations.<br>**Host**　Scan, isolate and qualify each plug-in |
| [Loudness and spectrum metering](#scope-meters) | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | **SDK**　C++17 meters analyze the supplied samples.<br>**Host**　Choose tap points and draw meters |
| [Track freeze](../reference/python/archive.md#stage_draft_track_freeze) | **△** | A | ? | — | ? | **SDK**　Draft API packages a verified render and preserves the source.<br>**Host**　Render the track and switch playback sources |
| [Mixdown and WAV export](compatibility.md#formats) | **E** | E | ? | — | ? | **SDK**　Serial DSP produces PCM. WAV writing is shown in offline examples.<br>**Host**　Render all tracks, mix buses, handle tails and encode |
| [Stem export](#scope-vocals) | **E** | E | ? | — | ? | **SDK**　Node and C# example exchanges two synthesized vocal stems.<br>**Host**　Select and batch-render arbitrary tracks or buses |
| [Network collaboration](#scope-network-standalone) | **E** | E | ? | ? | ? | **SDK**　Approve a WAV edit, send it over mutual TLS and export the saved project.<br>**Host**　Enrollment, certificate issuance and revocation, and cross-device trust policy belong to the host. |
| [Project note exchange](#scope-exchange-dawproject) | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | **SDK**　Develop Python CLI preview for DAWproject notes and velocity, plus six vocal formats with lyrics via optional LibreSVIP.<br>**Host**　Review losses and test in the destination editor |
| [Vocal arrangement and recall](#scope-voice-binding) | **E** | E | ? | — | ? | **SDK**　Two-voice IPA example with selective resynthesis and verified stored WAVs.<br>**Host**　Manage cast, fonts and playback policy |

<a id="details"></a>
## Feature maturity and evidence

Follow each feature link for evidence. The rating covers only the stated interface and environment. Machine-assisted text.

[File conversion](#area-conversion) · [Scores and projects](#area-files) · [Piano roll and MIDI editing](#area-midi-editing) · [Notation and editing](#area-notation) · [Music generation by part](#area-arrangement) · [Multi-bar arrangements](#area-composition) · [Selective regeneration](#area-regeneration) · [Review, audition and adoption](#area-generation-review) · [Playback, tempo and meter](#area-transport) · [Instruments and DSP](#area-sound) · [Pitch and audio editing](#area-pitch) · [Singing, pronunciation and casting](#area-voice) · [Vocal expression and listening tests](#area-voice-expression) · [Singing hosts, playback and resynthesis](#area-voice-host) · [Audio analysis, speech and lyrics](#area-analysis) · [Noise checks and reduction](#area-noise) · [Source separation and WAV export](#area-separation) · [Tools discovery and negotiation](#area-tools) · [Tools score edits and saving](#area-score-tools) · [Tools project sync](#area-project-sync) · [Plug-in control from Tools](#area-plugin-control) · [Host support by plug-in format](#area-plugin-formats) · [Network collaboration](#area-network)

<a id="legend"></a>
### Symbol key

**Maturity**

**◎** Stable contract · **◆** Compared with 1.1.27 · **R** Failing check · **◐** Limited support · **P** Preview · **C** Release candidate · **△** Experimental · **E** Reference example · **◇** Planned · **×** Unsupported · **?** Unverified · **!** No guarantee · **H** Host responsibility · **—** Out of scope

**Integration**　DAW · PLG = Plug-in · EXT = External device

**✓** Tested · **●** Wired · **D** Dev build · **T** Test host · **O** OS output · **A** Component · **E** Example only · **F** File only · **H** Host work · **?** Unknown · **◇** Planned · **×** Unavailable · **—** Not applicable

**OSTF Tools**　**✓** Edit proposal · **◐** Selected operations · **E** Reference example · **H** Host action · **?** No confirmed route · **×** Unavailable · **—** Not applicable

Tools shows what an OSTF Tool can request through the host. The host must grant access, negotiate the operation and approve changes. An SDK API alone does not establish a route. Tools infrastructure itself uses —.

Linked symbols open the supporting evidence.

- Stable contracts apply only to the stated interfaces and inputs. Limited support covers implemented extensions. A preview may change. A candidate is packaged for evaluation.
- Experimental means prototype. An example covers the sample workflow. Planned means explicitly documented work. Unsupported means no qualifying implementation.
- Unverified means evidence is missing. No guarantee means a property such as timing is not promised, even when measured. Host responsibilities and explicit exclusions are separate from development work.

<a id="area-conversion"></a>
## File conversion

[◇ Device and LLM conversion requests via a host · planned only](../../examples/sdk/external-conversion.md#plan)

[Symbol key](#legend) · **Status**　**◎** Stable contract · **P** Preview · **△** Experimental · **?** Unverified

**DAW / PLG / EXT**　**D** Dev build · **F** File only · **?** Unknown · **◇** Planned · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [OSTFP score extraction and packaging](../../examples/sdk/conversion-host/README.md#packaged)<a id="scope-package-conversion"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64, C++20. Score-only 1.4/2.0 round trips. Extracted exact scores from 17 legacy 1.1/1.2 files. No session transfer. Studio dev build. 5 MiB tested. |
| [Score MIDI exchange · SMF 0/1](../../examples/sdk/conversion-host/README.md#score-midi)<a id="scope-score-midi"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 C++20. SMF 0/1, OSTFP 1.2/2.0. FIFO 1914 notes, 8 tracks. Bar padding, retrigger, parts, tempo-only, longer ends. Two markers, channels 1/7 split and rejoined. Equal gates required. |
| [ChordPro export](../../examples/sdk/conversion-host/README.md#chordpro)<a id="scope-chordpro"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 C++20. 55 chords, 32 phrases. Core 6 and OSTFP 2 matched for live phrases, saved phrases, 8 units and readings. Initial meter and tempo. No GUI test. |
| [Stereo audio export · 7 formats](../../examples/sdk/conversion-host/README.md#render)<a id="scope-rendered-audio"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 · C++20 · PyAV 16.0.1 · WAV/AIFF/FLAC/Vorbis/Opus/MP3/AAC. 4801 presentation frames. AAC reports 319 extra decoded frames. Host mixes. Studio dev build. |
| [Audio assets · WAV, AIFF, FLAC](../../examples/sdk/conversion-host/README.md#pcm)<a id="scope-pcm-exchange"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64, C++20. SoundFile 0.13.1. PCM16/24 matched in six directions. 4 MiB limit. No mixing. Studio dev build. 16 MiB opt-in. |
| [MIDI events · SMF 0/1](../../examples/sdk/conversion-host/README.md#midi)<a id="scope-midi-events"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 C++20, 960 PPQ. SMF 0/1 ticks, tempo, meter, lyrics and controls. 5 MiB tested. One SMF 1 track, retriggers. JSON notes/events identified. Host pairs notes. No SMPTE. |
| [DAWproject note exchange](conversion.md#dawproject)<a id="scope-exchange-dawproject"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 · OSTFP 1.2/2.0 audio, sends, drums, notes, PCM24 loops. WAV, warp, mixed pan, mixed beat/s clips, curves in s, empty clips. Core 5.2/6 mix. 3 warp points, 256 regions. DAWs untested. |
| [MusicXML interchange](conversion.md#musicxml-io)<a id="scope-musicxml-roundtrip"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 C++20. XML/MXL, OSTFP 1.2/2.0. 38 transpositions, 30 keys, chords, fingering, string/fret, syncopated drums (10, ×), 1–2 voice TAB + report, 960 PPQ. Ch. 1–16. Track ID + file hash. |
| [MusicXML 4.0 · import](conversion.md#musicxml-import)<a id="scope-musicxml"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.md#musicxml) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Uncompressed input. Import initial tempo into Core or one mapped finite repeat into Core or OSTFP. [SDK 1.0 · musicxml-opening-tempo / musicxml-repeat](../../docs/releases/SDK-1.1.27.md) · [Check](../python/tests/test_bytes.py) |
| [Compressed MXL interchange](conversion.md#musicxml-io)<a id="scope-mxl"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Python CLI, one score ≤1 MiB. Five scores round-tripped with manifest, CRC and XML replay checks. Beam replay checked. C++20 · XML/MXL · fallbackBpm |
| [MusicXML 4.0 · Python CLI export](../../examples/sdk/musicxml-playback/export.md#export)<a id="scope-xml-export"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 Python CLI. XSD and Verovio 5.6.0 for 118 tuplet and 46 pickup cases. MXL, fingering and string/fret replay. One percussion staff. No DAW or audio test. TAB triad, 1–2 voices + report. |
| [Score recognition · PDF / PNG → OSTF](conversion.md#recognition)<a id="scope-recognition"></a> | **△** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Reviewed PDF/PNG fixtures only. Reopens the Core candidate to check note IDs, pitches and timing before accepting approval. |
| [Score PDF export · OSTF → PDF](conversion.md#pdf-export)<a id="scope-pdf-export"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 C++20, ReportLab 4.4.10. Core 6, OSTFP 1.2/2.0. Treble 1–2 voices, TAB, chord labels. Kit: adjacent heads, 16ths, mixed beams and hooks. 3/4, 4/4, 1–64 bars. GUI untested. |
| [Scanner and DAW integration](conversion.md#recognition)<a id="scope-recognition-verification"></a> | **?** | ? | ? | ? | ? | Tests used supplied files and simulated scans. Physical scanners and DAW integration remain unverified. |
| [Vocal project exchange · SVP](conversion.md#svp)<a id="scope-exchange-svp"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 · SVP 113. 194+10 notes. 8192 lanes, IDs, pitch, gates, lyrics. Repeats, comps, groups. No tuning. Editors untested. 100 export only. Unassigned, clip/trigger lyrics, preroll, ZIP hash. |
| [Vocal project exchange · VSQX](conversion.md#vsqx)<a id="scope-exchange-vsqx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 · VSQX 4. 194+10 notes. 16 lanes, IDs, pitch, gates, lyrics. Repeats, comps, groups. No tuning. Editors untested. Long Japanese IDs. Unassigned, clip/trigger lyrics, preroll, ZIP hash. |
| [Vocal project exchange · VPR](conversion.md#vpr)<a id="scope-exchange-vpr"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Python CLI preview, LibreSVIP 2.9.3. Rechecked timing, pitch and lyrics on 3 tracks and 24 notes, including direct exchange between four formats. Empty names regenerated. |
| [Vocal project exchange · USTX](conversion.md#ustx)<a id="scope-exchange-ustx"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-conversion) | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Windows x64 · USTX 0.6. 194+10 notes. 8192 lanes, IDs, pitch, gates, lyrics. Repeats, comps, groups. No tuning. Editors untested. Unassigned, clip/trigger lyrics, preroll, ZIP hash. |
| [VSQ / UST](../../examples/sdk/vocal-cli.md#guide)<a id="scope-legacy-vocal-files"></a> | **P** | F | ? | [◇](../../examples/sdk/external-conversion.md#plan) | ? | Python CLI preview, Shift_JIS kana. VSQ 3 tracks/24 notes, UST 1 track/8 notes. Checked all 30 directions between six formats on a solo voice. |
| [Playback in vocal editors](../../examples/sdk/note-exchange.md#guide)<a id="scope-vocal-editor-check"></a> | **?** | ? | ? | — | ? | The conversion checks compare note data. Opening the files and singing in the destination products remain untested. |

<a id="area-files"></a>
## Scores and projects

[Symbol key](#legend) · **Status**　**◎** Stable contract · **◆** Compared with 1.1.27 · **◐** Limited support · **E** Reference example · **?** Unverified · **!** No guarantee · **H** Host responsibility · **—** Out of scope

**DAW / PLG / EXT**　**●** Wired · **D** Dev build · **A** Component · **H** Host work · **?** Unknown · **—** Not applicable

**Tools**　**H** Host action · **?** No confirmed route · **—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Score and project I/O](../SCOPE.json)<a id="scope-score-io"></a> | **◎** | [●](../../docs/STUDIO_INTEGRATION.md#ostfp) | ? | — | ? | TypeScript and Python open supported Core and OSTFP inputs, preserve original bytes and package a score. See the separate duplicate-binding check below. [SDK 1.0 · project-byte-preservation](../../docs/releases/SDK-1.1.27.md) · [Check](../python/tests/test_bytes.py) |
| [Duplicate Manifest binding diagnostic](../PROJECT_BINDING_DIAGNOSTICS.ja.md)<a id="scope-manifest-duplicate-diagnostic"></a> | **◎** | A | ? | — | ? | Windows, Python and JavaScript. Duplicate binding code and pointer match SDK 1.1.27. TypeScript validation also identifies the resource on failure and preserves bytes. [OSTFP · duplicate binding diagnostic](../PROJECT_BINDING_DIAGNOSTICS.ja.md) · [Check](../python/tests/test_bytes.py) |
| [Package C · preflight](../FEATURES.tsv)<a id="scope-native-package"></a> | **◐** | A | ? | — | ? | ABI 1 verifies the archive, checks supplied assets and returns a verified score overview. |
| [Package C · extended report](../SCOPE.json)<a id="scope-package-report"></a> | **◐** | A | ? | — | ? | ABI 1 reports operation gates, verified external assets and saved retained-audio references when resolved. Playback requires its own checks. |
| [OSTFP reader · C++](../cpp/README.md#ostfp-stable-reading)<a id="scope-native-package-languages"></a> | **◐** | A | ? | — | ? | C++17 read-only source contract for supported ZIP32 edition pairs and ASCII paths. |
| [Rust · OSTFP reader](../rust/README.md)<a id="scope-rust"></a> | **◐** | A | ? | — | ? | Read-only source contract for ZIP32 packages with supported version pairs and ASCII paths. |
| [Rust · binary compatibility via Package C](../../examples/sdk/package-c-rust/README.md)<a id="scope-rust-package-c-binary"></a> | **E** | A | ? | — | ? | Windows x64 OSTFP preflight with a compatible Package C ABI 1 DLL. The executable can remain fixed across DLL changes. |
| [Rust crate · compiler ABI](../rust/README.md#package-c-binary-boundary)<a id="scope-rust-abi"></a> | **!** | — | — | — | ? | Rust 1.85.1 and 1.86.0 reject each other's .rlib metadata. Rebuild Rust crates together or use the tested DLL C ABI. |
| [Rust-built library · replaceable Score reader](../rust/score-c-abi/README.md)<a id="scope-rust-score-c-abi"></a> | **◎** | A | ? | — | ? | Stable C ABI v1 for standalone Core score titles. The independent C client verified the frozen producer and Rust 1.85.1 and 1.86.0 builds on Windows x64 / Linux x64 / macOS arm64. [Rust · Score C ABI v1](../rust/score-c-abi/README.md) · [Check](../rust/score-c-abi/check_toolchains.py) |
| [OSTF Lite](../reference/README.md#lite-stable-scope)<a id="scope-lite"></a> | **◎** | [D](../../docs/STUDIO_INTEGRATION.md#area-files) | ? | — | ? | Lite 1.0 conversion to Core and bounded Core/OSTFP export in TypeScript, JavaScript and Python. Review reported omissions before saving. [SDK 1.0 · bounded-lite-conversion](../../docs/releases/SDK-1.1.27.md) · [Check](../typescript/tests/bytes.test.mjs) |
| [Lite note windows](../API_REFERENCE.md#read-a-lite-note-window)<a id="scope-lite-window"></a> | **◆** | A | ? | — | ? | TypeScript, JavaScript and Python return full note gates overlapping a half-open Lite 1.0.0 Source Tick window. |
| [Plug-in state in OSTFP](../typescript/FEATURES.tsv)<a id="scope-plugin-state"></a> | **◆** | A | A | — | ? | Replace and reopen one exclusively bound local VST3, CLAP or AU state. |
| [Restore preflight](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-restore"></a> | **◆** | A | A | — | ? | Checks archive, device, renderer and state. Returns blocked or requires-check with findings. |
| [Applying plug-in state](../SCOPE.json)<a id="scope-restore-host"></a> | **H** | H | H | — | H | The host loads the plug-in, applies state and checks readback or playback. Preflight alone cannot confirm success. |
| [PCM audit](../typescript/FEATURES.tsv)<a id="scope-pcm"></a> | **◆** | A | ? | — | ? | TypeScript, JavaScript and Python verify the saved report, complete resource identities and package or external resource origins. |
| [PCM audit · perceived quality](../SCOPE.json)<a id="scope-pcm-quality"></a> | **—** | — | — | — | — | The saved evidence check does not rate the sound or recompute the PCM. |
| [External MIDI input](maturity.md#daw)<a id="scope-midi-device"></a> | **?** | H | ? | ? | ? | File exchange and injected note events do not verify MIDI ports, device timestamps or live capture. |

<a id="area-midi-editing"></a>
## Piano roll and MIDI editing

[Symbol key](#legend) · **Status**　**◐** Limited support · **P** Preview

**DAW / PLG / EXT**　**●** Wired · **T** Test host · **A** Component · **E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**✓** Edit proposal · **◐** Selected operations · **—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Note velocity editing](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-velocity"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#compare-score-edits) | SDK 1.x Python and TypeScript, revision 1. For direct notes in one clip, check selection and prior values, then apply attack velocities 1–127 together. Preserve unchanged score bytes. |
| [Note splitting](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison)<a id="scope-tool-split"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | [✓](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | SDK 1.x Python and TypeScript, revision 1. Split direct notes in one clip within their original intervals. Keep pitch, enabled state and the first ID. The host assigns later IDs. |
| [Piano roll note ranges](../reference/python/score.md#read_core_note_window)<a id="scope-piano-roll-note-read"></a> | **◐** | A | ? | — | [◐](#scope-midi-tool-value-transport) | Python reads pitches and original gates for overlapping Core 6 notes. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Note placement in an empty clip](../reference/python/score.md#stage_core_note_placements)<a id="scope-piano-roll-note-place"></a> | **◐** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python stages nonoverlapping notes in one empty enabled melodic clip. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Control Change (CC)](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-cc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python reads saved Core events and stages value 0–127 changes. Windows headless save, reopen and Undo replay. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Program Change (PC)](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-pc"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python reads saved Core events and stages program 0–127 changes. Windows headless save, reopen and Undo replay. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Pitch bend](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-bend"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python reads saved Core events and stages value14 0–16383 changes. Windows headless save, reopen and Undo replay. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Channel aftertouch](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-channel-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python reads saved Core events and stages value 0–127 changes. Windows headless save, reopen and Undo replay. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Polyphonic aftertouch](../HEADLESS_DAW.ja.md)<a id="scope-midi-edit-poly-pressure"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python reads saved Core events and stages value 0–127 changes. Windows headless save, reopen and Undo replay. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Move, resize and delete notes](../HEADLESS_DAW.ja.md)<a id="scope-piano-roll-general-edit"></a> | **P** | A | ? | — | [✓](#scope-midi-tool-value-transport) | Python stages move, resize and delete in one standalone Core clip. Dependent score features require separate review. Windows x64: tested the Python Tools protocol with a separate Tool process. |
| [Piano-roll and MIDI Tools proposals](../../examples/sdk/tools-editing/README.md#piano-roll-tools)<a id="scope-midi-tool-value-transport"></a> | **P** | E | ? | — | — | Windows x64, installed Python wheel, separate Tool. Five MIDI lanes, negotiation, save, reopen, exact Undo and 13 refusals. Core 6.0.0 only. No DAW. |

<a id="area-notation"></a>
## Notation and editing

[Symbol key](#legend) · **Status**　**◆** Compared with 1.1.27 · **P** Preview · **E** Reference example · **?** Unverified

**DAW / PLG / EXT**　**D** Dev build · **A** Component · **E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Chord and scale analysis](../theory/README.md)<a id="scope-theory"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-notation) | ? | E | ? | Windows x64 · Studio uses SDK Fit for chord and scale scores. Node 24.24.0 produces matching Core 6 and OSTFP 2 scale reports. Read only, no Clip Choices. |
| [Score layout](../score-layout/FEATURES.tsv)<a id="scope-layout"></a> | **P** | A | ? | ? | ? | Coordinates for one staff and measure. No full engraving guarantee. |
| [Single-voice notation](../../examples/sdk/notation-melody/stable.md#melody)<a id="scope-melody"></a> | **◆** | A | ? | — | ? | TypeScript and Python, 4/4, PPQ 480, eighth grid, 1–64 bars. Create, replace and reopen including rests and ties. 159 Windows x64 cases. |
| [Extended notation](../../examples/sdk/notation-melody/voices.md#voices)<a id="scope-notation-options"></a> | **◆** | A | ? | — | ? | Windows x64 TS/Python, two voices, up to 8 notes per chord. 1.1.27 requires equal releases (72 cases). Develop allows early releases at barlines (117 cases). Grouped tuplets 118/76. No DAW. |
| [Piano staff, beam and rest editing](../../examples/sdk/notation-melody/staff.md#staff)<a id="scope-piano-staff"></a> | **E** | E | ? | — | ? | Develop TS/Python, Windows x64. Fixed bars 5/8, 7/8 beams 64 reversals, 40 conflicts. Pickups 16/4. Courtesy signs 36/16. No DAW. |
| [Grouped meter](../grouped-meter/FEATURES.tsv)<a id="scope-meter"></a> | **P** | A | ? | — | ? | Python and JavaScript calculate group spans. Tested in Windows command-line clients. |
| [Multi-measure rests](../multi-rests/FEATURES.tsv)<a id="scope-notation"></a> | **P** | A | ? | — | ? | Grouped display and editing. Reveal or split by Performance Tick with fixed visits in one part. |
| [Rest grouping suggestions](../typescript/FEATURES.tsv)<a id="scope-rest-hints"></a> | **P** | A | ? | — | ? | Optional v1 flag in TypeScript and Python. Suggestions leave the score unchanged. |
| [Note and chord editing](../FEATURES.tsv)<a id="scope-chords"></a> | **E** | E | ? | — | ? | Python examples edit individual notes and chord voicings in supported Core scores. |
| [Phrase editing](notation.md#delete)<a id="scope-phrase"></a> | **E** | E | ? | — | ? | Python examples for a selected voice. A published example ZIP does not extend SDK guarantees. |
| [Rhythm quantization](notation.md#swing-quantize)<a id="scope-quantize"></a> | **E** | E | ? | — | ? | One voice, with strength and swing. Swing positions must fit the notation grid. |
| [Score playback tracking](notation.md#playhead)<a id="scope-playback"></a> | **E** | E | ? | — | ? | Map repeated passages to sounding notes in one voice. |
| [DAW playhead display](notation.md#playhead)<a id="scope-playback-verification"></a> | **?** | ? | ? | — | ? | No DAW display test for the reference note mapping. |

<a id="area-arrangement"></a>
## Music generation by part

The offline SDK proposes chords and notes for a prepared score. Start with one bar per part or a four-bar progression. The examples below show tested sizes, not a song-length limit.

[Multi-bar arrangements](#area-composition) · [Selective regeneration](#area-regeneration) · [Review, audition and adoption](#area-generation-review)

[SDK tests](../python/tests/test_music_generation.py) · [Four-bar example](#scope-gen-four) · [Full song from text](#scope-gen-full-song)

[Symbol key](#legend) · **Status**　**◐** Limited support

**DAW / PLG / EXT**　**A** Component · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Four-bar chord progression](../reference/python/generation.md#generate_harmony)<a id="scope-gen-chords"></a> | **◐** | A | ? | — | ? | Give the key and four empty bars. The offline generator proposes one chord per bar in major, natural minor or harmonic minor. |
| [Cadence and alternatives](../../examples/sdk/offline-harmony.py)<a id="scope-gen-ending"></a> | **◐** | A | ? | — | ? | End on the tonic, leave the dominant open or use a plagal close. In C major try C–Am–Dm–G for a lead-in. A seed selects among preset patterns. |
| [Single-bar melody](../reference/python/generation.md#generate_melody)<a id="scope-gen-lead"></a> | **◐** | A | ? | — | ? | Fill an empty melody clip from a chord and register. In 4/4 the basic pattern has four quarter notes. In 6/8 it uses two dotted-quarter slots. |
| [Root and fifth bass line](../reference/python/generation.md#generate_bass)<a id="scope-gen-bass"></a> | **◐** | A | ? | — | ? | Choose a root and an empty bass clip. The 4/4 example uses one half note and two quarters. The API also handles 3/4 and 6/8. |
| [Kick, snare and hi-hat](../reference/python/generation.md#generate_rhythm)<a id="scope-gen-drums"></a> | **◐** | A | ? | — | ? | Assign three kit slots to make one bar of drum notes. The 6/8 test has eight hits across two groups. Playback requires a sound source. |
| [Three parts in one bar](../reference/python/generation.md#generate_phrase)<a id="scope-gen-phrase"></a> | **◐** | A | ? | — | ? | Generate melody, bass and drums against the same prepared bar. The 6/8 test has two melody notes, two bass notes and eight drum hits. |

<a id="area-composition"></a>
## Multi-bar arrangements

[Symbol key](#legend) · **Status**　**△** Experimental · **E** Reference example

**DAW / PLG / EXT**　**E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**E** Reference example · **?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Two-bar phrase](../../examples/sdk/offline-phrase-sequence.py)<a id="scope-gen-two"></a> | **E** | E | ? | — | ? | Run the one-bar generator twice and write only after both bars pass validation. Choose a fixed 3/4, 4/4 or 6/8 meter. |
| [Four-bar trio with chords](../../examples/sdk/compose-offline.py)<a id="scope-gen-four"></a> | **E** | E | ? | — | ? | Prepare four bars in Core or OSTFP. Both runs produced 4 chords. Melody notes, bass notes and drum hits totaled 12, 8 and 36 in 3/4 and 8, 8 and 32 in 6/8. |
| [Four bars after an intro](../../examples/sdk/composition-mixed-meter.ostf)<a id="scope-gen-intro"></a> | **E** | E | ? | — | ? | In compose-offline.py start at tick 1920 after the 4/4 intro to arrange four bars of 6/8. Starting at zero crosses the meter change and is rejected. |
| [Section and track layout](../../examples/sdk/scoped-generation/README.md#staged)<a id="scope-gen-layout"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged) | Choose among supplied section layouts and track roles, then compare harmony and parts. The host must supply the allowed layouts and clips. |
| [Motif repetition and variation](../../examples/sdk/scoped-generation/README.md#motif)<a id="scope-gen-motif"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#motif) | In a four-bar example the first two bars repeat C–E–G–E. The ending changes to C–G–E–C. Bass follows the chord change while drums keep time. |
| [Rests, offbeats and note lengths](../../examples/sdk/scoped-generation/README.md#timed-parts)<a id="scope-gen-gates"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#timed-parts) | Delay a note by half a beat and hold it across beat three. In the four-bar trio this timing pattern reduced attacks from 50 to 43. |
| [Changing meter and chords within a bar](../../examples/sdk/scoped-generation/README.md#group-chords)<a id="scope-gen-groups"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#group-chords) | Arrange over an existing F–Dm–B♭ progression across 5/4 and 7/8. Supply beat groups and chord IDs. Chords may change only at group boundaries. |
| [Swing and drum fills](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#groove) | At 480 PPQ the example shifts the offbeat from tick 240 to 288. A drum fill marks only the last pulse of selected sections. |

<a id="area-regeneration"></a>
## Selective regeneration

[Symbol key](#legend) · **Status**　**△** Experimental

**DAW / PLG / EXT**　**E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**E** Reference example

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Fill gaps around a retained note](../../examples/sdk/scoped-generation/README.md#infill)<a id="scope-gen-infill"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#infill) | Keep the original A in a 6/8 bar and compare two phrases in the free space around it. Retained notes must not overlap new notes. |
| [Melody and bass around held notes](../../examples/sdk/scoped-generation/README.md#ensemble-infill)<a id="scope-gen-duet"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#ensemble-infill) | Across 5/4 and 7/8, retain the D in both voices. Compare melody A with bass B against the reverse pairing. |
| [Rewrite the bridge melody](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-gen-bridge"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | Select the note IDs to replace. The bridge comparison changed all nine selected notes while limiting the rewrite to the specified passage. |
| [New bass under a saved melody](../../examples/sdk/scoped-generation/README.md#retry-part)<a id="scope-gen-retry"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#retry-part) | Reopen a saved duet, keep its melody and compare two bass choices. The host applies one and can undo the change. |

<a id="area-generation-review"></a>
## Review, audition and adoption

[Symbol key](#legend) · **Status**　**◆** Compared with 1.1.27 · **△** Experimental · **E** Reference example · **?** Unverified · **H** Host responsibility

**DAW / PLG / EXT**　**A** Component · **E** Example only · **H** Host work · **?** Unknown · **—** Not applicable

**Tools**　**E** Reference example · **H** Host action · **?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Compare and apply two arrangements](../../examples/sdk/scoped-generation/README.md#staged-review)<a id="scope-arrangement"></a> | **△** | E | ? | — | [E](../../examples/sdk/scoped-generation/README.md#staged-review) | Python and JavaScript compare two three-part scores. In one test 17 melody notes differed among 50 events. Apply B and undo to restore the original bytes. |
| [Audition a generated passage](../../examples/sdk/preview-generated-phrase.py)<a id="scope-gen-audition"></a> | **E** | E | ? | — | ? | Turn reviewed notes into a separate DSP program for playback. Rendering and mixing the final audio require additional steps. |
| [Complete song from a text prompt](../../examples/sdk/compose-offline.py)<a id="scope-gen-full-song"></a> | **?** | ? | ? | ? | ? | The four-bar example starts with a prepared score. No verified path turns a genre or mood prompt alone into a complete recording with vocals and a final mix. |
| [Compare an earlier take](../../examples/sdk/scoped-generation/README.md#recall)<a id="scope-gen-recall"></a> | **E** | E | ? | — | ? | Compare a bass-only revision with the later melody and bass revision. The saved session keeps both rounds. Comparison leaves the score untouched. |
| [Generation candidate diagnostics](../../examples/sdk/generation-validation/README.md#validation)<a id="scope-validation"></a> | **◆** | A | ? | — | ? | Python and TypeScript preserve the order, severity and evidence references of seven diagnostics on inspected candidates. |
| [Candidate adoption](../../examples/sdk/generation-validation/README.md#validation)<a id="scope-adoption"></a> | **H** | H | H | — | H | The host decides whether to apply a candidate after reviewing diagnostics. |
| [Live AI and DAW connection](score.md#arrangement)<a id="scope-arrangement-verification"></a> | **?** | ? | ? | — | ? | Local tests do not establish live provider or DAW behavior. |
| [Accompaniment in a DAW](../../examples/sdk/scoped-generation/README.md#groove)<a id="scope-groove-verification"></a> | **?** | ? | ? | — | ? | No DAW playback or listening evaluation for the generated groove. |

<a id="area-transport"></a>
## Playback, tempo and meter

[Symbol key](#legend) · **Status**　**◐** Limited support · **△** Experimental · **E** Reference example · **H** Host responsibility

**DAW / PLG / EXT**　**D** Dev build · **A** Component · **E** Example only · **H** Host work · **?** Unknown · **—** Not applicable

**Tools**　**H** Host action · **?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Play, stop, seek and loop (frame control)](../TRANSPORT.ja.md)<a id="scope-transport-frame-control"></a> | **◐** | A | ? | — | ? | Python plans the playback frame spans, trailing silence and next position. Exact loop wraps give the same frame sequence across block partitions. |
| [Device playback and seek restoration](../TRANSPORT.ja.md)<a id="scope-transport-device-playback"></a> | **H** | H | H | H | H | The host drives the audio device and restores voices, MIDI state and DSP state after a seek. |
| [Core tempo and meter maps](../TEMPO_METER_MAP.ja.md)<a id="scope-core-tempo-meter-map"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#studio-b) | ? | — | ? | Python reads the complete authored Core 5.4.0 and 6.0.0 maps with exact step BPM, meter changes and optional beat groups. |
| [Local capability discovery](hosts.md#external-session)<a id="scope-external-session"></a> | **△** | ? | ? | E | ? | Query the host before creating a project candidate, attenuating audio or simulating notes. |
| [Global lane audition routing](../../examples/sdk/candidate-production-host-extension.md#global-lane-audition)<a id="scope-global-lane-audition-routes"></a> | **E** | E | ? | — | ? | Python reference saves and recalls separate instrument and ordered effect assignments through OSTFP host extensions. Host resolves device IDs. |

<a id="area-sound"></a>
## Instruments and DSP

[Symbol key](#legend) · **Status**　**◎** Stable contract · **◆** Compared with 1.1.27 · **P** Preview · **?** Unverified · **!** No guarantee

**DAW / PLG / EXT**　**✓** Tested · **D** Dev build · **T** Test host · **O** OS output · **A** Component · **H** Host work · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Keys · block synthesis](effects.md#keys)<a id="scope-keys"></a> | **◎** | A | A | [O](effects.md#keys) | ? | Keys 0.27.0 on Windows x64 covers C ABI 1, block rendering and KeysState 1 restore. [Keys 0.27.0 · C ABI 1](../instrument-dsp/c-api/STABILITY.md) · [Check](../instrument-dsp/c-api/verify_abi.py) |
| [OSTF Synth · CLAP instrument](../instrument-dsp/plugin/CLAP.md)<a id="scope-instrument-clap"></a> | **P** | ? | [T](../instrument-dsp/FEATURES.tsv) | ? | ? | Windows x64, MIDI 1.0, 16 channels and 96 controls. A reference host checked automation and state recall. DAW use and hardware input remain unverified. |
| [Keys · real-time deadlines](effects.md#keys)<a id="scope-keys-deadline"></a> | **!** | ? | ? | [O](effects.md#keys) | ? | Silent WASAPI trials saw two empty queues. A separate MMCSS Audio run saw none in 7,182 refills. Results depend on the host. |
| [Sine synthesizer](../portable-dsp/FEATURES.tsv)<a id="scope-sine"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | [✓](../../docs/SDK_ADOPTION.md#translate-vst3-events-to-portable-dsp-voices) | ? | ? | C++17 single voices and voice pools. Windows tests cover software synthesis. |
| [Offline serial DSP](../../examples/sdk/serial-dsp/stable.md#serial)<a id="scope-serial"></a> | **◆** | [D](../../docs/STUDIO_INTEGRATION.md#dsp) | ? | — | ? | TypeScript and Python process Portable DSP 1.0.0 mono or stereo from reset. 50 cases each on SDK 1.1.27 and development builds, Windows x64. |
| [Portable DSP · C ABI](../portable-dsp/FEATURES.tsv)<a id="scope-native-dsp"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Optional C ABI 1 build. Query individual effect capabilities in the installed library. |
| [DSP · real-time playback](../../examples/sdk/effects-host/FEATURES.tsv)<a id="scope-dsp-realtime"></a> | **!** | ? | ? | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Windows WASAPI reference runs observed an empty output queue. Measure the target device and buffer size. |
| [Portable DSP block processing](effects.md#dsp-status)<a id="scope-dsp"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Query the installed library. Stereo C ABI examples cover planar packet splitting and stopped replay using retained PCM and events. DAW evidence covers the CLAP gain chain. |
| [Filters and EQ](compatibility.md#dsp)<a id="scope-filters"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | [✓](../../docs/SDK_ADOPTION.md#replay-the-saved-gain-steps-in-a-clap-callback) | ? | ? | Prepare filter coefficients before processing audio blocks. DAW evidence covers the filter in the CLAP gain chain. |
| [Dynamics](compatibility.md#dsp)<a id="scope-dynamics"></a> | **P** | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [✓](../../docs/SDK_ADOPTION.md#measure-the-projected-clap-route-in-two-daws) | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Linked compression supports mono or stereo sidechain input. Check channel limits per effect. DAW and plug-in results cover the compressor sidechain only. |
| [Stereo delay](effects.md#delay)<a id="scope-delay"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | Ping-pong delay with mix and feedback changes. Offline checks at 44.1 and 48 kHz. |
| [Offline reverb](../portable-dsp/FEATURES.tsv)<a id="scope-reverb"></a> | **P** | A | A | — | ? | Hall, Room, Plate and reverse reverb. C ABI plans for the first three use 48 kHz. |
| [Loudness and spectrum](../portable-dsp/FEATURES.tsv)<a id="scope-meters"></a> | **P** | A | A | [O](../../examples/sdk/effects-host/FEATURES.tsv) | ? | C++17 meters include stereo analysis. Playback and offline coverage differ. |
| [Multichannel audio input](maturity.md#daw)<a id="scope-audio-device"></a> | **?** | H | ? | ? | ? | Output and loopback observations do not establish microphone or audio interface recording. The host must manage input and monitoring. |

<a id="area-pitch"></a>
## Pitch and audio editing

[Symbol key](#legend) · **Status**　**◐** Limited support · **P** Preview · **△** Experimental · **?** Unverified

**DAW / PLG / EXT**　**D** Dev build · **A** Component · **E** Example only · **?** Unknown · **◇** Planned · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Offline pitch processing](../portable-dsp/FEATURES.tsv)<a id="scope-pitch"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | A | ◇ | ? | Mono PCM16 C ABI and C++ single-note measurement example. Studio exports a separate WAV only. |
| [Audio range editing](pitch.md#audio-editing)<a id="scope-audio-editing"></a> | **△** | E | ? | ◇ | ? | Python prototype checks analysis windows and boundaries. 156 WAVs matched over 52 ranges. Device and LLM requests via host planned. |
| [Audio warp rendering](conversion.md#dawproject)<a id="scope-warp-render"></a> | **P** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | ? | — | ? | SDK 1.1.29 · DAWproject renderClips. Windows x64 tested PCM24 stretch with pitch preserved and regional transposition. Requires clip_stretch. Live warp unverified. |
| [Pitch curve trim and extension](pitch.md#audio-editing)<a id="scope-curve"></a> | **△** | E | ? | — | ? | Python and Node matched 12 excerpt WAVs with explicit endpoint rounding and 48 mono extension WAVs. |
| [Pitch audition](pitch.md#audition)<a id="scope-audition"></a> | **△** | E | ? | — | ? | Muted browser playback and simulated responses tested. |
| [Pitch listening assessment](pitch.md#audition)<a id="scope-audition-verification"></a> | **?** | — | — | — | ? | No human listener ratings are recorded. |
| [Audio clip crop and move](../AUDIO_CLIP_EDITING.ja.md)<a id="scope-native-audio-region-edit"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | ? | — | ? | Python, TypeScript and JavaScript stage bound native PCM WAV clips in device-free OSTFP 2.0.0. Windows reference save, reopen, PCM and Undo checks passed. |
| [Audio Comp selection for one Visit](../TAKE_COMP_EDITING.ja.md)<a id="scope-audio-visit-comp-selection"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#area-pitch) | ? | — | ? | Python, TypeScript and JavaScript choose an existing Comp, silence or the saved default for one finite Visit. Check bindings for the chosen output. |

<a id="area-voice"></a>
## Singing, pronunciation and casting

The Windows examples synthesize offline from notes and explicit phonemes. The host chooses a singer and engine per voice. The two-voice tests cover short passages. Matching samples establish repeatability, not vocal quality.

[Vocal expression and listening tests](#area-voice-expression) · [Singing hosts, playback and resynthesis](#area-voice-host)

[Symbol key](#legend) · **Status**　**E** Reference example · **?** Unverified

**DAW / PLG / EXT**　**E** Example only · **F** File only · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [IPA to WAV preview](singing.md#ipa)<a id="scope-singing"></a> | **E** | E | ? | — | ? | The Python example checks note timing and pronunciation with a limited IPA set at constant tempo. Its 60-second limit applies to this example. |
| [Two-part Japanese phrase](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-phrase"></a> | **E** | E | ? | — | ? | A hand-annotated example uses 15 notes per voice and two rests. With the singers swapped, resumed synthesis still matched the full PCM output. |
| [Manual IPA in five languages](../../examples/sdk/offline-singing/voice-binding.md)<a id="scope-singing-ipa-languages"></a> | **E** | E | ? | — | ? | Short Japanese, English, Spanish, Chinese and French examples use explicit IPA. Unsupported symbols are reported by voice and event. |
| [Automatic pronunciation from lyrics](../../examples/sdk/offline-singing/README.md)<a id="scope-singing-auto-pronunciation"></a> | **?** | ? | ? | — | ? | The reference host keeps spelling and pronunciation separate. No verified path infers the required phonemes from lyrics alone. |
| [Singer and voice font per part](singing.md#voice-binding)<a id="scope-voice-binding"></a> | **E** | E | ? | — | ? | Node and CPython tested two ipa-formants/1 fonts. Changing the lower singer altered only that voice. General voice bank loading is unverified. |
| [Vocal MIDI exchange](singing.md#midi)<a id="scope-vocal-midi"></a> | **E** | F | ? | — | ? | Exchange monophonic vocal parts with tempo and meter changes via SMF 1. Restore two clips with a matching export report. Pronunciation and timbre stay outside MIDI. |
| [Play IPA syllables in C++](singing.md#native-vowels)<a id="scope-native-vowels"></a> | **E** | ? | E | E | ? | Independent C++ source preview. Host supplies banks and score mapping. One accent per note. CLAP remains an example. No stable ABI or deadline guarantee. |

<a id="area-voice-expression"></a>
## Vocal expression and listening tests

[Symbol key](#legend) · **Status**　**△** Experimental · **?** Unverified

**DAW / PLG / EXT**　**E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Pitch transitions between notes](../../examples/sdk/offline-singing/morning-pitch.md)<a id="scope-singing-pitch"></a> | **△** | E | ? | — | ? | In the two-voice example, pitch changes across 15 ms on either side decreased at all 34 boundaries. This is an acoustic measurement. |
| [Vibrato over a sustained vowel](../../examples/sdk/offline-singing/nucleus-vibrato.md)<a id="scope-singing-vibrato"></a> | **△** | E | ? | — | ? | The CLI increases vibrato depth over the vowel. Tested on 12 excerpts. Notes with an explicit pitch curve are excluded from this mode. |
| [Endings before a rest](../../examples/sdk/offline-singing/blue-morning.md)<a id="scope-singing-release"></a> | **△** | E | ? | — | ? | For a vowel of at least 300 ms followed by a gap of at least 120 ms, fade the final quarter for up to 120 ms. The test checks the rest and next entrance. |
| [Overlapping sibilants in a duet](../../examples/sdk/offline-singing/local-deess.md)<a id="scope-singing-deess"></a> | **△** | E | ? | — | ? | Measure overlapping s sounds in the synthetic mix. Four casts and 48 spectral windows were checked. This example addresses the duet only. |
| [Lyric clarity and naturalness](../../examples/sdk/offline-singing/blind-phrase.md)<a id="scope-singing-quality"></a> | **?** | ? | ? | — | ? | A blind comparison kit asks listeners to transcribe lyrics and rate naturalness. No completed listening scores were confirmed. |

<a id="area-voice-host"></a>
## Singing hosts, playback and resynthesis

[Symbol key](#legend) · **Status**　**◐** Limited support · **△** Experimental · **E** Reference example

**DAW / PLG / EXT**　**D** Dev build · **E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Internal Python singing engine](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-singing-internal"></a> | **△** | E | ? | ? | ? | Internal offline PCM implementation on Windows. No public Python API. |
| [External singing engines](singing.md#singing)<a id="scope-singing-host"></a> | **△** | [D](../../docs/STUDIO_INTEGRATION.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.md#area-voice-host) | — | ? | Offline JSON and PCM worker. CLAP plays prepared audio. Studio VST3 master matched two voices separately at 44.1/48/96 kHz on Windows x64. No general plug-in ABI. |
| [Vocal playback from OSTFP](singing.md#voice-archive)<a id="scope-voice-archive"></a> | **E** | E | ? | — | ? | Windows x64 · Two voices. Stored playback uses Node and the built TypeScript SDK without Python or fonts. C# samples matched across all three modes. Identity mismatches rejected. |
| [Play a range of saved vocals](../../examples/sdk/offline-singing/stored-ranges.md)<a id="scope-singing-stored-range"></a> | **E** | E | ? | — | ? | Read a selected range from a two-voice OSTFP without resynthesis. The Node example checked 16 selections and eight refusals. |
| [Hybrid vocal playback](singing.md#hybrid)<a id="scope-hybrid"></a> | **△** | E | ? | — | ? | Windows C++17 and CPython switch each voice between saved audio and offline synthesis. |
| [Selective vocal resynthesis](singing.md#refresh-host)<a id="scope-refresh-host"></a> | **E** | E | ? | — | ? | Windows x64 · Node, CPython and C#. Two voices. Reopening unchanged input took zero render calls, a lower note edit one, shared lyrics two. A tempo change required a full render. |
| [Incremental stem delivery](singing.md#stem-session)<a id="scope-stem-session"></a> | **E** | E | ? | — | ? | Windows x64 · singing-stem-edit/1. Node to C# patches reproduced both complete stems exactly. Python to Node still transfers full PCM. Offline only. |
| [Vocal stem exchange](../../examples/sdk/offline-singing/native-stems.md)<a id="scope-vocals"></a> | **E** | E | ? | — | ? | Node and C# exchange two synthesized voices on Windows. Offline block checks only. |
| [DAW, plug-in and real-time playback](singing.md#singing)<a id="scope-singing-host-verification"></a> | **◐** | [D](../../docs/STUDIO_INTEGRATION.md#area-voice-host) | [D](../../docs/STUDIO_INTEGRATION.md#area-voice-host) | ? | ? | Windows x64 · Studio VST3 master matched PCM within 1e-7 at 44.1/48/96 kHz after restore and seek. Offline only. Device playback and real-time deadlines unverified. |

<a id="area-analysis"></a>
## Audio analysis, speech and lyrics

For cut markers, tuning and grid suggestions, start with the offline measurements below. For processed audio, see the next two tables.

[Noise checks and reduction](#area-noise) · [Source separation and WAV export](#area-separation)

[Speech to text](#scope-speech-text) · [Lyrics from singing](#scope-singing-transcription) · [Align existing lyrics](#scope-lyrics-align) · [LRC](#scope-lyrics-lrc)

Speech and lyric examples use one channel of mono or stereo PCM16 WAV, 8–48 kHz, up to 60 seconds. They are Python examples outside the SDK API.

[Symbol key](#legend) · **Status**　**△** Experimental · **E** Reference example · **◇** Planned · **?** Unverified

**DAW / PLG / EXT**　**E** Example only · **F** File only · **?** Unknown · **◇** Planned · **—** Not applicable

**Tools**　**?** No confirmed route · **×** Unavailable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Attack markers from level changes](../../examples/sdk/audio-analysis/README.md)<a id="scope-onset-level"></a> | **E** | E | ? | — | ? | Compare adjacent 10 ms RMS windows to mark possible cuts. The first window is a baseline. No audio is cut. |
| [Onset timing by instrument](analysis.md#analysis)<a id="scope-onsets"></a> | **△** | E | ? | ◇ | ? | Compare estimated and annotated attacks across 16 excerpts from four instruments. Check marker offsets before editing. No automatic alignment. |
| [Repeated notes and lingering sound](../../examples/sdk/audio-analysis/repeat.md)<a id="scope-onset-repeat"></a> | **△** | E | ? | — | ? | Review suspected new attacks during a decay. The offline comparison helps identify duplicate markers and missed repeats. |
| [Tempo from attack spacing](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tempo"></a> | **E** | E | ? | — | ? | Use the spacing of attacks to suggest a grid tempo. One attack per beat is assumed, so check half or double time by ear. |
| [Single-note pitch and periodicity](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-tone"></a> | **E** | E | ? | — | ? | Check tuning or prepare a pitch guide from a sustained note. Periodicity describes repetition in the signal. It cannot identify a singer in a mix. |
| [Review layer for edit candidates](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-guide"></a> | **E** | E | ? | — | ? | Send selected measurements to a review layer. With a score and frame-zero mapping, locate them in Source Ticks. The score and audio stay unchanged. |
| [Continuous analysis across blocks](../../examples/sdk/audio-analysis/README.md)<a id="scope-analysis-blocks"></a> | **E** | E | ? | — | ? | audio-analysis/2 retains pitch windows and attack history across reads within one request. Avoid double counting at block boundaries. New requests reset history. |
| [Speech to text from WAV](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-text"></a> | **E** | F | ? | — | ? | Windows speech recognition needs the matching language installed. The Python example recognized two synthetic Japanese phrases without a transcript. It returns text candidates. |
| [Find words in the recording](../portable-dsp/README.md#locate-spoken-words-in-a-wav)<a id="scope-speech-words"></a> | **E** | F | ? | — | ? | Search the JSON transcript for a cue. Phrase boundaries use source frames. Word times and confidence are estimates. Silence returns no recognition. |
| [Extract lyrics from singing](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-singing-transcription"></a> | **?** | ? | ? | — | ? | Without supplied lyrics the example uses a speech recognizer. Accuracy on sung vocals and songs with backing music remains unverified. |
| [Align supplied lyrics to audio](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-align"></a> | **E** | F | ? | — | ? | Match UTF-8 lines in order to passages detected from 10 ms signal levels. No recognizer is needed. It cannot check the words, and backing music may hide gaps. |
| [Export timed text to LRC](../portable-dsp/README.md#preview-a-timed-lyric-track-from-a-wav)<a id="scope-lyrics-lrc"></a> | **E** | F | ? | — | ? | Export recognized or supplied lines with starts rounded to 0.01 s. Keep JSON for end times and word details. The example leaves the score unchanged. |
| [External analysis requests](../../examples/sdk/audio-analysis/external-analysis.md)<a id="scope-analysis-external"></a> | **◇** | ◇ | ? | ◇ | × | A device or LLM would request DSP analysis via a host and receive measurements. No external execution has been verified. |

<a id="area-noise"></a>
## Noise checks and reduction

To attenuate a band manually, see [filters and EQ](#scope-filters). Automatic cleanup is unverified.

[Symbol key](#legend) · **Status**　**P** Preview · **△** Experimental · **E** Reference example · **?** Unverified

**DAW / PLG / EXT**　**A** Component · **E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**?** No confirmed route

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Frequency peaks and hum checks](../portable-dsp/README.md#compare-a-take-with-background-noise)<a id="scope-spectrum-check"></a> | **P** | A | A | ? | ? | Use SpectrumAnalyzer to look for persistent peaks at low frequencies and decide where to try EQ. A peak can also be a musical note. |
| [Band power vs room tone](../portable-dsp/examples/noise_profile.cpp)<a id="scope-noise-profile"></a> | **E** | E | ? | — | ? | Compare a quiet passage and a take at the same gain and sample rate. The C++ example reports changes in dB per band. This is neither an SNR reading nor a noise remover. |
| [Loudness before and after cleanup](../portable-dsp/README.md)<a id="scope-loudness-check"></a> | **P** | A | A | ? | ? | Measure the same selection in LUFS before and after external processing to level-match an audition. LUFS alone cannot quantify noise removal. |
| [Stereo balance and mono compatibility](../portable-dsp/README.md)<a id="scope-stereo-check"></a> | **P** | A | A | ? | ? | Compare mid and side levels and L/R correlation after processing. Check for cancellation in mono. Centered sound can include several instruments. |
| [Pitch errors in white noise](../../examples/sdk/audio-analysis/noise-grid.md)<a id="scope-white-noise-pitch"></a> | **△** | E | ? | — | ? | 285 synthetic mono windows at 44.1 kHz test when a pitch guide becomes unreliable. No cleaned waveform is produced. |
| [Pitch correction for correlated noise](../../examples/sdk/audio-analysis/noise-covariance.md)<a id="scope-correlated-noise-pitch"></a> | **△** | E | ? | — | ? | 643 centers. All five variants lost one flute match. No recoverable lower candidate in scope. Offline. [Instrument comparison](../../examples/sdk/audio-analysis/period-transfer.md) |
| [Automatic noise reduction to audio](../../examples/sdk/audio-analysis/FEATURES.tsv)<a id="scope-noise-reduction"></a> | **?** | ? | ? | ? | ? | No verified path estimates a noise profile and exports cleaned audio. A filter can attenuate a chosen band, including music in that band. |

<a id="area-separation"></a>
## Source separation and WAV export

HPSS and pitch-comb produce audio estimates. Isolating vocals, bass and drums by instrument remains unsupported.

[Symbol key](#legend) · **Status**　**P** Preview · **E** Reference example · **×** Unsupported

**DAW / PLG / EXT**　**A** Component · **E** Example only · **F** File only · **?** Unknown · **◇** Planned · **×** Unavailable · **—** Not applicable

**Tools**　**?** No confirmed route · **×** Unavailable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Sustained sounds and attacks (HPSS)](analysis.md#separation)<a id="scope-hpss"></a> | **P** | A | A | ◇ | ? | Audition two estimated audio tracks to focus on rhythm or sustained tones. Piano attacks can enter the percussive track. It is not an isolated drum kit. |
| [Pitch-guided extraction and residual](analysis.md#attacks)<a id="scope-guided"></a> | **P** | A | A | ◇ | ? | Supply note intervals and frequencies to pitch-comb. Audition the target and residual to check a melody. Shared harmonics can bring other sounds along. |
| [Refining an extraction guide](../source-separation/README.md#pitch-guided)<a id="scope-guide-refine"></a> | **E** | E | ? | — | ? | Try Python --refine-guide or --refine-harmonics to follow detuning from supplied notes. Check accompaniment leakage by ear. An initial guide is required. |
| [Exporting estimates to WAV](../source-separation/FEATURES.tsv)<a id="scope-separation-wav"></a> | **E** | F | ? | — | ? | The Python example writes WAV files and a separation-result/1 manifest. Import the pair into separate DAW tracks for audition. The example holds the clip in memory. |
| [Planar clip separation](../source-separation/FEATURES.tsv)<a id="scope-planar"></a> | **P** | A | A | — | ? | Native offline processing uses separate channel buffers and stages the entire result. |
| [Block separation and session recall](analysis.md#separation-blocks)<a id="scope-separation-host"></a> | **E** | E | ? | ◇ | ? | Python host tested 8 kHz blocks and 48 kHz mono/stereo relocation and reopening with exact WAV resave for both methods. One source pair per folder. |
| [Instrument stems](../source-separation/README.md)<a id="scope-stems"></a> | **×** | × | × | ◇ | × | No qualified method is registered for instrument-stems. [Device/LLM request plan](../../examples/sdk/separation-host/README.md#external) |

<a id="area-tools"></a>
## Tools discovery and negotiation

Negotiation selects a shared version and available operations. The host grants access and decides which proposals to apply. [Draft](../../spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

[Tools score edits and saving](#area-score-tools) · [Tools project sync](#area-project-sync) · [Plug-in control from Tools](#area-plugin-control) · [Host support by plug-in format](#area-plugin-formats)

[Symbol key](#legend) · **Status**　**◆** Compared with 1.1.27 · **△** Experimental · **E** Reference example · **H** Host responsibility

**DAW / PLG / EXT**　**●** Wired · **T** Test host · **A** Component · **E** Example only · **H** Host work · **?** Unknown · **—** Not applicable

**Tools**　**—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Tools negotiation · TypeScript / JS](../typescript/FEATURES.tsv)<a id="scope-negotiation"></a> | **◆** | A | ? | — | — | Highest common revision, eligible operations in tool order or null. [API](../typescript/README.md#tools-negotiation) |
| [Tools negotiation · Python](../python/src/ostf_sdk/FEATURES.tsv)<a id="scope-python-tools"></a> | **◆** | A | ? | — | — | Highest common revision, eligible operations in tool order or None. [API](../python/README.md#tools-negotiation) |
| [Plug-in discovery and loading](../../examples/sdk/tools-editing/README.md#find-vst3-and-clap-in-selected-folders)<a id="scope-tools-runtime"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.md#tools) | [T](compatibility.md#hosts) | — | — | The host scans selected folders for VST3 and CLAP on Windows and rechecks approved modules before loading. The DAW connection covers VST3 discovery and proposals. |
| [Tool edit approval](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)<a id="scope-tools-approval"></a> | **H** | H | H | — | — | The host reviews and authorizes edits after negotiation. |
| [Tool discovery and launch](../../examples/sdk/tools-editing/README.md#initialize-a-tool-over-draft-framed-stdio)<a id="scope-tool-start"></a> | **E** | E | ? | — | — | Scan descriptors in approved folders, resolve a saved reference and check local approval before starting a stdio session. |

<a id="area-score-tools"></a>
## Tools score edits and saving

Editing Profile r1 lets a Tool propose changes to selected project data. The Core and OSTFP schemas stay unchanged. [Draft](../../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[Symbol key](#legend) · **Status**　**◐** Limited support · **P** Preview

**DAW / PLG / EXT**　**●** Wired · **T** Test host · **A** Component · **F** File only · **?** Unknown · **—** Not applicable

**Tools**　**—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Scale additions](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-scale"></a> | **◐** | [●](../../docs/STUDIO_INTEGRATION.md#tools) | [T](../../examples/sdk/tools-editing/README.md#run-the-windows-vst3-comparison) | — | — | SDK 1.x Python and TypeScript, revision 1. Read intersecting chords and scales in saved order. Add non-overlapping scales with fresh IDs inside one range. Studio receives additions only. |
| [Apply, save and undo score changes](../../examples/sdk/tools-editing/README.md#compare-score-edits)<a id="scope-tool-save"></a> | **P** | F | ? | — | — | Develop Python CLI on Windows x64. Preview velocity, split or scale edits to Core 6.0 or score-only OSTFP, save to SQLite and undo one edit after reopening. No DAW writeback. |
| [MIDI audition and take adoption](../../examples/sdk/tool-session/README.md#installed-midi-session)<a id="scope-tool-take"></a> | **P** | A | ? | — | — | Develop Python SDK on Windows x64. Audition routes to host callbacks without editing. Adopt a new take in a static Core 6.0 group and undo through the host. Speaker output was not tested. |

<a id="area-project-sync"></a>
## Tools project sync

Project Sync r1 tells Tools sharing an open project about committed changes. See [network collaboration](#area-network) for separate machines. [Draft](../../spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)

[Symbol key](#legend) · **Status**　**◐** Limited support · **P** Preview · **?** Unverified

**DAW / PLG / EXT**　**T** Test host · **A** Component · **?** Unknown · **—** Not applicable

**Tools**　**—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Project Sync · change notifications](../../examples/sdk/tools-editing/README.md#refresh-background-harmony-after-a-commit)<a id="scope-sync-view"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#verify-the-native-project-sync-binding) | — | — | SDK 1.x Python and TypeScript in-process hosts let all subscribers poll the latest commit before saving. Windows x64 tests cover 24 delivery orders and competing writes. |
| [Read permissions and background refresh](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-grants"></a> | **P** | A | ? | — | — | Windows Python development wheel. Refresh all authorized views on commit, retain visible selected IDs and retire replaced grants. In memory, no independent DAW. |
| [Undo and delayed notifications](../../examples/sdk/tools-editing/README.md#managed-project-sync)<a id="scope-sync-undo"></a> | **P** | A | ? | — | — | Windows Python development wheel. One in-memory Undo/Redo level with new revisions. Separate JS client rejects late replies. No external DAW or disk recovery. |
| [Reopen and resolve conflicting saves](../../examples/sdk/tools-editing/README.md#stored-project-sync)<a id="scope-sync-save"></a> | **P** | A | ? | — | — | Windows Python development wheel, two SQLite connections. Conflicts retain local edits in memory. Confirm reload and check lost replies by operation ID. No automatic merge or external DAW. |
| [Independent DAW integration](../../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)<a id="scope-sync-daw"></a> | **?** | ? | ? | — | — | A reference host and the VST3 fixture cover the notification path. Independent DAW save, reopen and undo need separate traces. |

<a id="area-plugin-control"></a>
## Plug-in control from Tools

Tool → host → plug-in. The host loads the plug-in, exposes permitted parameters and checks requests. Each row covers only the tested path. [Draft](../../spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)

[Symbol key](#legend) · **Status**　**◐** Limited support · **△** Experimental · **E** Reference example

**DAW / PLG / EXT**　**T** Test host · **A** Component · **E** Example only · **?** Unknown · **—** Not applicable

**Tools**　**—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Read plug-in parameters](../../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)<a id="scope-param-list"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.x reads Parameter Catalog revision 1 per instance. Windows x64 tests cover numbers, booleans, choices and all 16 access combinations in Python and TypeScript. |
| [Live parameter changes](../../examples/sdk/tools-editing/README.md#compare-the-live-vst3-and-clap-gain-controls)<a id="scope-param-write"></a> | **◐** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | Windows x64 reference hosts verify VST3 and CLAP gain, audio and Undo. A missing or mismatched value on success requires reopening. Python and TypeScript check 240 immediate proposals. |
| [Parameter change notifications](../../examples/sdk/tools-editing/README.md#multi-metadata-rescan)<a id="scope-param-notify"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | Refresh only the affected device catalog after CLAP value or metadata changes or a VST3 title change. |
| [Block automation](../../examples/sdk/tools-editing/README.md#check-a-block-automation-proposal)<a id="scope-param-block"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | SDK 1.x checks step and linear ramp proposals for a host-issued block. Windows x64 Python and TypeScript tests cover 900 boundary cases. VST3 and CLAP fixtures render offline steps. |
| [Saved automation points](../../examples/sdk/tools-editing/README.md#sync-saved-automation-after-commit)<a id="scope-param-points"></a> | **◐** | A | [T](../../examples/sdk/tools-editing/README.md#request-a-saved-point-edit-from-vst3) | — | — | SDK 1.x inserts, replaces or removes numeric OSTFP device step points at Source Ticks. Windows x64 Python and TypeScript tests cover identical output, Project Sync and exact Undo. |
| [Independent plug-in instances](../../examples/sdk/tools-editing/README.md#clap-pair)<a id="scope-param-pair"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#clap-pair) | — | — | Target one of two CLAP instances and check that the other retains its values, audio and saved state. |
| [Save and restore plug-in state](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances)<a id="scope-param-state"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#restore-state-in-fresh-instances) | — | — | Save VST3 and CLAP state in an OSTFP checkpoint and restore it in new instances. Preset browsing is a separate capability. |
| [Global Mix batch edits](../../examples/sdk/tools-editing/README.md#apply-and-undo-a-global-mix-batch-in-the-reference-host)<a id="scope-param-mix"></a> | **E** | E | ? | — | — | Preview a batch, confirm, read back and undo as one transaction. The reference host requires adapters with exact state restoration. |
| [Inspect and reorder effects](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp)<a id="scope-chain-order"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-the-new-order-in-ostfp) | — | — | Inspect the chain, preview the new order and save it in OSTFP. The host checks the previous order and project revision. |
| [Insert an effect](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp)<a id="scope-chain-add"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#save-an-inserted-effect-and-undo-in-ostfp) | — | — | Choose an effect offered by the host and a position. The reference workflow checks the saved chain and undo. |
| [Remove an effect](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect)<a id="scope-chain-remove"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#preview-removal-of-an-existing-effect) | — | — | Check dependencies before removing an instance. The Windows reference host tested saved removal, undo and reopening with only the remaining VST3. |
| [Replace and recover effects](../../examples/sdk/tools-editing/README.md#live-replacement)<a id="scope-chain-replace"></a> | **△** | E | [T](../../examples/sdk/tools-editing/README.md#live-replacement) | — | — | Replace a VST3 or CLAP worker, invalidate the previous authorization and recover missing effects in the reference host. |
| [External app control](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)<a id="scope-tools-client"></a> | **E** | E | [T](../../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client) | — | — | A local client can request an authorized parameter change through the host. JSON pipes and MCP examples cover selected actions, not unrestricted plug-in control. |

<a id="area-plugin-formats"></a>
## Host support by plug-in format

↑ [Plug-in control from Tools](#area-plugin-control)

[Symbol key](#legend) · **Status**　**△** Experimental · **?** Unverified · **—** Out of scope

**DAW / PLG / EXT**　**●** Wired · **T** Test host · **?** Unknown · **×** Unavailable · **—** Not applicable

**Tools**　**—** Not applicable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [VST3 host](hosts.md#mac-playback)<a id="scope-hosts"></a> | **△** | [●](../../docs/STUDIO_INTEGRATION.md#tools) | [T](compatibility.md#hosts) | — | — | Windows/macOS probes verified two instances and recovery. Windows folder scan. DAW supports VST3 discovery and proposals. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [CLAP host](compatibility.md#hosts)<a id="scope-clap"></a> | **△** | ? | [T](compatibility.md#hosts) | — | — | Windows/macOS reference tests cover stereo isolation, Undo, OSTFP recovery and VST3 pairing. Windows tested folder scans. [OSTFP](../../examples/sdk/tools-editing/README.md#effect-roots) |
| [AUv3 host](compatibility.md#hosts)<a id="scope-au"></a> | **△** | ? | [T](compatibility.md#hosts) | — | — | The macOS reference host tested AUv3 alongside CLAP. |
| [AUv2 host](compatibility.md#hosts)<a id="scope-auv2"></a> | **?** | ? | ? | — | — | No recorded AUv2 loading or state recall test. AUv3 results cover only AUv3. |
| [AAX adapter](../../docs/DEVELOPMENT_PLAN.ja.md)<a id="scope-aax"></a> | **—** | × | × | — | — | Outside the Tools adapter scope. A saved format identifier can still be present. |

<a id="area-network"></a>
## Network collaboration

[Symbol key](#legend) · **Status**　**◐** Limited support · **E** Reference example · **◇** Planned · **?** Unverified · **H** Host responsibility

**DAW / PLG / EXT**　**A** Component · **E** Example only · **H** Host work · **?** Unknown · **◇** Planned · **—** Not applicable

**Tools**　**H** Host action · **?** No confirmed route · **×** Unavailable

| Feature or scope | Status | DAW | PLG | EXT | Tools | Current support and evidence |
|---|:---:|:---:|:---:|:---:|:---:|---|
| [Project range transfer](network.md#exchange-ranges)<a id="scope-exchange-ranges"></a> | **◐** | A | ? | — | ? | Efficient Exchange 1.0.0. Windows loopback HTTP example replaces a 60 s synthetic WAV in 46 ranges including Score and Manifest. SQLite stores ranges. Final checks load the whole project. |
| [Edit proposals and conflicts](network.md#exchange-review)<a id="scope-exchange-review"></a> | **◐** | A | ? | — | ? | Closed 5.4 musical snapshots only. The host approves each scope and commits the project and receipt together. |
| [Recover an edit after disconnect](network.md#network-recovery)<a id="scope-network-recovery"></a> | **E** | E | ? | — | ? | Windows loopback HTTP. Python resumes after SQLite fills during upload or commit. A retry produces one revision. Python and Node.js also recover short edits. No DAW. |
| [Distributed Session 0.7 history](network.md#session-history)<a id="scope-session-history"></a> | **◐** | A | ? | — | ? | Replay verified events, track assignments and position from a trusted snapshot. SQLite storage revisions are separate from performance state. |
| [Distributed Session 0.8 reading](network.md#session-read)<a id="scope-session-read"></a> | **◐** | A | ? | — | ? | Core 6.0.0 reader checks document roles and bindings for snapshots and events. Full event application remains open. |
| [Participant access](../../examples/sdk/network/README.md)<a id="scope-network-access"></a> | **H** | H | ? | ? | H | Enrollment, certificate issuance and revocation, and cross-device trust policy belong to the host. |
| [Two-device collaboration](../../examples/sdk/network/README.md#standalone)<a id="scope-network-devices"></a> | **?** | ? | ? | ◇ | ? | A private IPv4 endpoint is configurable. Two physical machines, network delay and packet loss need separate measurements. |
| [Synchronized remote playback](../../examples/sdk/network/README.md)<a id="scope-network-playback"></a> | **◇** | ? | ? | ◇ | × | Measure clock drift and Visit alignment across devices. No live ensemble latency guarantee. |
| [Resume an edit with mutual TLS](network.md#network-mtls)<a id="scope-network-mtls"></a> | **E** | E | ? | — | ? | Windows loopback HTTPS, TLS 1.3. Python and Node.js resume a 200 ms WAV after certificate rotation and recover a lost receipt. Old certificates and grants are rejected on restart. |
| [Automatic HTTPS recovery](network.md#network-delivery)<a id="scope-network-delivery"></a> | **E** | E | ? | — | ? | Python, Windows loopback mTLS. A 200 ms WAV needed one range retry after delay, loss and replay. A 60 s WAV used 46 ranges sent once and one revision. No two-device packet test. |
| [Standalone review host and sender](network.md#network-standalone)<a id="scope-network-standalone"></a> | **E** | E | ? | ? | ? | Windows loopback mTLS. Separate Python CLI processes, exact export. --recover-restart resumes once with the same store ID and access generation. No second device. |
| [Check review progress](network.md#network-status)<a id="scope-network-status"></a> | **E** | E | ? | ? | ? | Python CLI, Windows loopback mTLS. Read-only status checks the transaction and reports a host instance, pending bytes and receipt. Elapsed time includes connection setup. |
| [Pause participant access](network.md#network-suspend)<a id="scope-network-suspend"></a> | **E** | E | ? | ? | ? | Windows loopback example. Local SQLite controls persist across restarts. Resuming requires a fresh grant. Certificate revocation is separate. |
