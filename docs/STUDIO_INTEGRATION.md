# OSTF Studio SDK integration report

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK compatibility](../sdk/features/compatibility.md) · [Feature maturity](../sdk/features/maturity.md)

Read the three columns separately. main is public. A and B are independent local branches. Follow each feature name to its SDK scope. ↳ gives a narrower operation.

**● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope**

● requires a Studio call to the SDK or shared Tools contract. × applies only to the observed path. ? means the call or result lacks evidence, with no known blocker unless stated. No new runtime tests. Machine-assisted text.

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · Local development · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)
- B · `codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)

`README.md` = `third_party/ostf-sdk/README.md` · `sdk_writer.py` = `src/ui/sdk_writer.py` · `SDK_REPLACEMENT_AUDIT.md` = `docs/SDK_REPLACEMENT_AUDIT.md`

[SDK maturity by DAW feature](#daw) · [File conversion](#area-conversion) · [Scores and projects](#area-files) · [Piano roll and MIDI editing](#area-midi-editing)

[Notation and editing](#area-notation) · [Music generation by part](#area-arrangement) · [Multi-bar arrangements](#area-composition) · [Selective regeneration](#area-regeneration)

[Review, audition and adoption](#area-generation-review) · [Playback, tempo and meter](#area-transport) · [Instruments and DSP](#area-sound) · [Pitch and audio editing](#area-pitch)

[Singing, pronunciation and casting](#area-voice) · [Vocal expression and listening tests](#area-voice-expression) · [Singing hosts, playback and resynthesis](#area-voice-host) · [Audio analysis, speech and lyrics](#area-analysis)

[Noise checks and reduction](#area-noise) · [Source separation and WAV export](#area-separation) · [Tools discovery and negotiation](#area-tools) · [Tools score edits and saving](#area-score-tools)

[Tools project sync](#area-project-sync) · [Plug-in control from Tools](#area-plugin-control) · [Host support by plug-in format](#area-plugin-formats) · [Network collaboration](#area-network)

<a id="daw"></a>
## SDK maturity by DAW feature

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Open and save OSTFP](../sdk/features/maturity.md#daw) | ◐ | ◐ | ◐ | Open a score or package · inspect versions and overview [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Opening does not guarantee editing all fields. |
| [Transport and loops (frame control)](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Multitrack audio recording](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Live MIDI recording](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [MIDI file exchange](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Tempo and meter maps](../sdk/features/maturity.md#daw) | ? | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo and meter → exact BPM and beat groups · B `sdk_writer.py:277` | Saved map only |
| [Audio clip editing (crop and move)](../sdk/features/maturity.md#daw) | ? | ? | ◐ | Move region → change start tick in a copy · B `sdk_writer.py:61`<br>Trim region → set first frame and length in a copy · B `sdk_writer.py:63` | Copy only. Unsupported media or device dependencies can block edits. |
| [Take comping (selection per Visit)](../sdk/features/maturity.md#daw) | ? | ? | ◐ | One repeat → choose a Comp, silence or restore the default in a copy · B `sdk_writer.py:68`<br>Review saved audio → check repeat overrides and sidechain routing · B `sdk_writer.py:785` | Limited to the stated operation |
| [Time stretching and warp](../sdk/features/maturity.md#daw) | × | × | × | Change pitch with AudioPitchWarp · offline-pitch-v1 unconfirmed [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` · B AudioPitchWarp | SDK warp is planned. Single-note export is separate. |
| [Offline mono pitch shift](../sdk/features/maturity.md#daw) | ? | ? | ● | B · Single note → separate WAV<br>Windows x64 record at 16/44.1/48 kHz. Exact PCM match and median pitch difference within 1e-8 Hz. No listening or GUI test. `HANDOFF.md` · `tests/sdk_pitch.py` | Requires continuous voicing · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| [Undo and redo](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Keyboard synthesis](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Sampler and drum pads](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Channel mixer](../sdk/features/maturity.md#daw) | × | × | × | Process live effects and meters in Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Separate Studio implementation |
| [Buses, sends and sidechains](../sdk/features/maturity.md#daw) | ? | ◐ | ? | Compress offline with a separate detector WAV A `HANDOFF.md:59` | Sidechain only |
| [Serial insert effects](../sdk/features/maturity.md#daw) | ? | ◐ | ? | Render a saved serial graph to WAV offline with Python A `sdk_writer.py:361` | Offline WAV only |
| [Parameter automation](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Third-party plug-ins](../sdk/features/maturity.md#daw) | ◐ | ◐ | ◐ | Discover VST3 tools and request edit proposals [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Proposal path only, not every plug-in operation. |
| [Loudness and spectrum metering](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Track freeze](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Mixdown and WAV export](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Stem export](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Network collaboration](../sdk/features/maturity.md#daw) | ? | ? | ? | Unverified | No Studio call documented |
| [Project note exchange](../sdk/features/maturity.md#daw) | × | × | × | Studio · readDawProject / writeDawProject | Studio also handles embedded WAV. The SDK CLI checks notes and velocity across 1–8 tracks. Audio preservation through that CLI is unverified. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.md#dawproject) No SDK CLI call found |
| [Vocal arrangement and recall](../sdk/features/maturity.md#daw) | ? | ? | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | One voice per instance. Two voices tested separately. |

<a id="studio-files"></a><a id="musicxml"></a><a id="area-conversion"></a>
## File conversion

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [OSTFP score extraction and packaging](../sdk/features/maturity.md#scope-package-conversion) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#packaged) · Independent worker only. |
| [Score MIDI exchange · SMF 0/1](../sdk/features/maturity.md#scope-score-midi) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#score-midi) · Independent worker only. |
| [ChordPro export](../sdk/features/maturity.md#scope-chordpro) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#chordpro) · Independent worker only. |
| [Stereo audio export · 7 formats](../sdk/features/maturity.md#scope-rendered-audio) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#render) · Standalone client only. |
| [Audio assets · WAV, AIFF, FLAC](../sdk/features/maturity.md#scope-pcm-exchange) | ? | ? | ? | SDK | [C++20](../examples/sdk/conversion-host/README.md#pcm) · Independent worker only. |
| [MIDI events · SMF 0/1](../sdk/features/maturity.md#scope-midi-events) | ? | ? | ? | MIDI | [Worker v1](../examples/sdk/conversion-host/README.md#midi) · Standalone C++20 only. No Studio test. |
| [DAWproject note exchange](../sdk/features/maturity.md#scope-exchange-dawproject) | × | × | × | Studio · readDawProject / writeDawProject | On Windows x64 the standalone Studio test resaved SDK output with 2 and 2049 notes and one matching WAV. App invocation unverified. [Resave matched levels, pan and 3 loop intervals.](../examples/sdk/conversion-host/README.md#mix-loop) [Printed WAV · PCM24 · 9000](../examples/sdk/conversion-host/README.md#clip-render) [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.md#dawproject) No SDK CLI call found [Worker v1](../examples/sdk/conversion-host/README.md#en) [Core comparison, pitch shift within 0.125 LSB and stretch identical](../examples/sdk/conversion-host/README.md#clip-warp) [Shared warp prints within 1 LSB, 3 note loops matched](../examples/sdk/conversion-host/README.md#clip-timing) |
| [MusicXML interchange](../sdk/features/maturity.md#scope-musicxml-roundtrip) | × | × | × | Separate Studio implementation · MusicXmlImport.cpp / ScoreView.cpp [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L291) · A `MusicXmlImport.cpp:291` | Studio uses its own notation I/O. SDK round trip unverified. |
| [MusicXML 4.0 · import](../sdk/features/maturity.md#scope-musicxml) | ? | ● | ? | Stage initial tempo in a standalone Core 6.0 copy A `sdk_writer.py:703`<br>Stage repeats from a measure map in Core 6.0 or OSTFP 2.0 A `HANDOFF.md:89` | Playback data only. Full notation import uses Studio. |
| [Compressed MXL interchange](../sdk/features/maturity.md#scope-mxl) | × | × | × | MXL → Studio · `MediaImport.cpp:285–287` | Studio reads MXL. Compressed export and SDK calls unverified. |
| [MusicXML 4.0 · Python CLI export](../sdk/features/maturity.md#scope-xml-export) | × | × | × | Studio → writePartXml · `ScoreView.cpp:434` | Uses the Studio writer. No SDK CLI call verified. |
| [Score recognition · PDF / PNG → OSTF](../sdk/features/maturity.md#scope-recognition) | × | × | × | Audiveris → MXL → MusicXML | Studio requires Audiveris and exactly one MXL. The SDK example starts from reviewed recognition results. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.md#recognition) No SDK CLI call found |
| [Score PDF export · OSTF → PDF](../sdk/features/maturity.md#scope-pdf-export) | × | × | × | Studio · writeSheetPdf | Studio prints lead sheets and parts. The SDK example covers one treble voice on A4, 3/4 or 4/4, up to 64 bars. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/ScoreView.cpp#L433) · [SDK](../sdk/features/conversion.md#pdf-export) No SDK CLI call found |
| [Scanner and DAW integration](../sdk/features/maturity.md#scope-recognition-verification) | ? | ? | ? | Unverified | No Studio call documented |
| [Vocal project exchange · SVP](../sdk/features/maturity.md#scope-exchange-svp) | × | × | × | Studio · Studio export (SynthVExport) | Lead, chorus or both. Import unverified. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MainComponent.cpp#L1587) · [SDK](../sdk/features/conversion.md#svp) No SDK CLI call found [Worker v1](../examples/sdk/conversion-host/README.md#en) · Independent C++20 sample only. Studio integration has not been verified. [194 lead and 10 backing notes matched separate SVPs](../examples/sdk/conversion-host/README.md#voice-parts) |
| [Vocal project exchange · VSQX](../sdk/features/maturity.md#scope-exchange-vsqx) | ? | × | ? | Studio · Studio export (SynthVExport) | A exports via SynthVExport.cpp. Import unverified. A · `MainComponent.cpp:1651` · [SDK](../sdk/features/conversion.md#vsqx) No SDK CLI call found [Worker v1](../examples/sdk/conversion-host/README.md#en) · Independent C++20 sample only. Studio integration has not been verified. [194 lead and 10 backing notes checked against combined export](../examples/sdk/conversion-host/README.md#voice-parts) |
| [Vocal project exchange · VPR](../sdk/features/maturity.md#scope-exchange-vpr) | ? | ? | ? | Unverified | SDK conversion exists. No Studio import or export entry identified. [SDK](../sdk/features/conversion.md#vpr) No SDK CLI call found |
| [Vocal project exchange · USTX](../sdk/features/maturity.md#scope-exchange-ustx) | ? | × | ? | Studio · Studio export (SynthVExport) | A offers the same vocal selection. Import unverified. A · `MainComponent.cpp:1652` · [SDK](../sdk/features/conversion.md#ustx) No SDK CLI call found [Worker v1](../examples/sdk/conversion-host/README.md#en) · Independent C++20 sample only. Studio integration has not been verified. [194 lead and 10 backing notes checked against combined export](../examples/sdk/conversion-host/README.md#voice-parts) |
| [VSQ / UST](../sdk/features/maturity.md#scope-legacy-vocal-files) | ? | ? | ? | Unverified | No Studio call documented |
| [Playback in vocal editors](../sdk/features/maturity.md#scope-vocal-editor-check) | ? | ? | ? | Unverified | No Studio call documented |

<a id="ostfp"></a><a id="area-files"></a>
## Scores and projects

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Score and project I/O](../sdk/features/maturity.md#scope-score-io) | ● | ● | ● | Open a score or package · inspect versions and overview [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Opening does not guarantee editing all fields. |
| ↳ Local asset | ? | ● | ● | Check a user-selected local asset without fetching its URI A `README.md:5`<br>Check local file → compare selected bytes. No identity confirmation without a hash. · B `SdkScoreOverview.cpp:659` | Limited to the stated operation |
| ↳ Retained WAV | ? | ● | ? | Save a verified retained WAV alternative A `HANDOFF.md:25` | Limited to the stated operation |
| ↳ Checkpoint | ? | ● | ● | Recover a checkpoint of a candidate project A `README.md:39` · B README.md:28 | Limited to the stated operation |
| ↳ Interchange | ? | ? | ● | Retained original → recover verified Interchange bytes from OSTFP 1.4 without opening a URI · B `sdk_writer.py:661` | Limited to the stated operation |
| ↳ OSTFP 1.4 | ? | ? | ● | OSTFP 1.4 → validation findings, no automatic repair · B `sdk_writer.py:231` | Limited to the stated operation |
| ↳ OSTFP 2.0 | ? | ? | ● | OSTFP 2.0 → six separate readiness checks, advisory only · B `sdk_writer.py:293` | Limited to the stated operation |
| [Duplicate Manifest binding diagnostic](../sdk/features/maturity.md#scope-manifest-duplicate-diagnostic) | ? | ? | ? | Inspect rejected manifests without opening the project A `HANDOFF.md:19` | Manifest diagnostics only. Duplicate-specific UI unverified. |
| [Package C · preflight](../sdk/features/maturity.md#scope-native-package) | ? | ? | ? | Unverified | No Studio call documented |
| [Package C · extended report](../sdk/features/maturity.md#scope-package-report) | ? | ? | ? | Unverified | No Studio call documented |
| [OSTFP reader · C++](../sdk/features/maturity.md#scope-native-package-languages) | ● | ● | ● | Extract the original score bytes [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · A `README.md:43`<br>Extract an embedded WAV by its manifest entry [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · A `README.md:46` · B README.md:32,35 | C++ · ZIP32 |
| [Rust · OSTFP reader](../sdk/features/maturity.md#scope-rust) | ? | ? | ? | Unverified | No Studio call documented |
| [Rust · binary compatibility via Package C](../sdk/features/maturity.md#scope-rust-package-c-binary) | ? | ? | ? | Unverified | No Studio call documented |
| [Rust crate · compiler ABI](../sdk/features/maturity.md#scope-rust-abi) | ? | ? | ? | Unverified | No Studio call documented |
| [Rust-built library · replaceable Score reader](../sdk/features/maturity.md#scope-rust-score-c-abi) | ? | ? | ? | Unverified | No Studio call documented |
| [OSTF Lite](../sdk/features/maturity.md#scope-lite) | ? | ● | ● | Expand Lite and review conversion from Core A `README.md:29`<br>Core or OSTFP → review losses or refusal before saving a Lite copy · B `sdk_writer.py:454` | Review losses before saving |
| [Lite note windows](../sdk/features/maturity.md#scope-lite-window) | ? | ? | ? | Unverified | No Studio call documented |
| [Plug-in state in OSTFP](../sdk/features/maturity.md#scope-plugin-state) | ? | ? | ? | Unverified | No Studio call documented |
| [Restore preflight](../sdk/features/maturity.md#scope-restore) | ? | ◐ | ? | Assess device and preset recall · application and playback unverified A `SDK_REPLACEMENT_AUDIT.md:23` | Device application and playback unverified |
| [Applying plug-in state](../sdk/features/maturity.md#scope-restore-host) | — | — | — | Studio handles this step | Responsibility of the host |
| [PCM audit](../sdk/features/maturity.md#scope-pcm) | ? | ? | ? | Unverified | No Studio call documented |
| [PCM audit · perceived quality](../sdk/features/maturity.md#scope-pcm-quality) | — | — | — | SDK | Outside the SDK contract |
| [External MIDI input](../sdk/features/maturity.md#scope-midi-device) | ? | ? | ? | Unverified | No Studio call documented |

<a id="score"></a><a id="area-midi-editing"></a>
## Piano roll and MIDI editing

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Note velocity editing](../sdk/features/maturity.md#scope-tool-velocity) | ● | ● | ● | Validate velocity proposals for selected notes [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` · B README.md:46 | VST3 · Limited to the stated operation |
| [Note splitting](../sdk/features/maturity.md#scope-tool-split) | ● | ● | ● | Validate Note Split proposals and use Studio Undo [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` · B README.md:43 | VST3 · Limited to the stated operation |
| [Piano roll note ranges](../sdk/features/maturity.md#scope-piano-roll-note-read) | ◐ | ◐ | ● | Inspect clips, notes and frame positions [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · A `README.md:56`<br>Inspect range → source or performance intervals in Core 5.4 / 6.0. Note, MIDI, lyric and phoneme queries require 6.0. · B `sdk_writer.py:207` | Window query verified in B only |
| [Note placement in an empty clip](../sdk/features/maturity.md#scope-piano-roll-note-place) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Control Change (CC)](../sdk/features/maturity.md#scope-midi-edit-cc) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Program Change (PC)](../sdk/features/maturity.md#scope-midi-edit-pc) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Pitch bend](../sdk/features/maturity.md#scope-midi-edit-bend) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Channel aftertouch](../sdk/features/maturity.md#scope-midi-edit-channel-pressure) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Polyphonic aftertouch](../sdk/features/maturity.md#scope-midi-edit-poly-pressure) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Move, resize and delete notes](../sdk/features/maturity.md#scope-piano-roll-general-edit) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Piano-roll and MIDI Tools proposals](../sdk/features/maturity.md#scope-midi-tool-value-transport) | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |

<a id="area-notation"></a>
## Notation and editing

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Chord and scale analysis](../sdk/features/maturity.md#scope-theory) | ? | ? | ? | Independent source preview | Studio use unverified |
| [Score layout](../sdk/features/maturity.md#scope-layout) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Single-voice notation](../sdk/features/maturity.md#scope-melody) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Extended notation](../sdk/features/maturity.md#scope-notation-options) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Piano staff, beam and rest editing](../sdk/features/maturity.md#scope-piano-staff) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Grouped meter](../sdk/features/maturity.md#scope-meter) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Multi-measure rests](../sdk/features/maturity.md#scope-notation) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Rest grouping suggestions](../sdk/features/maturity.md#scope-rest-hints) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Note and chord editing](../sdk/features/maturity.md#scope-chords) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Phrase editing](../sdk/features/maturity.md#scope-phrase) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| ↳ Clip copy | ? | ● | ● | Make a phrase copy from selected clips A `HANDOFF.md:77` · B README.md:21 | Limited to the stated operation |
| [Rhythm quantization](../sdk/features/maturity.md#scope-quantize) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Score playback tracking](../sdk/features/maturity.md#scope-playback) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [DAW playhead display](../sdk/features/maturity.md#scope-playback-verification) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-arrangement"></a>
## Music generation by part

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Four-bar chord progression](../sdk/features/maturity.md#scope-gen-chords) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Cadence and alternatives](../sdk/features/maturity.md#scope-gen-ending) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Single-bar melody](../sdk/features/maturity.md#scope-gen-lead) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Root and fifth bass line](../sdk/features/maturity.md#scope-gen-bass) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Kick, snare and hi-hat](../sdk/features/maturity.md#scope-gen-drums) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Three parts in one bar](../sdk/features/maturity.md#scope-gen-phrase) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-composition"></a>
## Multi-bar arrangements

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Two-bar phrase](../sdk/features/maturity.md#scope-gen-two) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Four-bar trio with chords](../sdk/features/maturity.md#scope-gen-four) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Four bars after an intro](../sdk/features/maturity.md#scope-gen-intro) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Section and track layout](../sdk/features/maturity.md#scope-gen-layout) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Motif repetition and variation](../sdk/features/maturity.md#scope-gen-motif) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Rests, offbeats and note lengths](../sdk/features/maturity.md#scope-gen-gates) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Changing meter and chords within a bar](../sdk/features/maturity.md#scope-gen-groups) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Swing and drum fills](../sdk/features/maturity.md#scope-groove) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-regeneration"></a>
## Selective regeneration

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Fill gaps around a retained note](../sdk/features/maturity.md#scope-gen-infill) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Melody and bass around held notes](../sdk/features/maturity.md#scope-gen-duet) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Rewrite the bridge melody](../sdk/features/maturity.md#scope-gen-bridge) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [New bass under a saved melody](../sdk/features/maturity.md#scope-gen-retry) | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-generation-review"></a>
## Review, audition and adoption

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Compare and apply two arrangements](../sdk/features/maturity.md#scope-arrangement) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Audition a generated passage](../sdk/features/maturity.md#scope-gen-audition) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Complete song from a text prompt](../sdk/features/maturity.md#scope-gen-full-song) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Compare an earlier take](../sdk/features/maturity.md#scope-gen-recall) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Generation candidate diagnostics](../sdk/features/maturity.md#scope-validation) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Candidate adoption](../sdk/features/maturity.md#scope-adoption) | — | — | — | Studio handles this step | Responsibility of the host |
| [Live AI and DAW connection](../sdk/features/maturity.md#scope-arrangement-verification) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Accompaniment in a DAW](../sdk/features/maturity.md#scope-groove-verification) | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |

<a id="studio-b"></a><a id="area-transport"></a>
## Playback, tempo and meter

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Play, stop, seek and loop (frame control)](../sdk/features/maturity.md#scope-transport-frame-control) | ? | ? | ? | Unverified | No Studio call documented |
| ↳ MIDI entry | ? | ● | ● | Inspect MIDI entry state for a Visit · arbitrary seeks unverified A `README.md:35` · B README.md:24 | Limited to the stated operation |
| [Device playback and seek restoration](../sdk/features/maturity.md#scope-transport-device-playback) | — | — | — | Studio handles this step · B README.md:50 | Inspect MIDI entry state for a Visit · arbitrary seeks unverified A `README.md:35` |
| [Core tempo and meter maps](../sdk/features/maturity.md#scope-core-tempo-meter-map) | ? | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo and meter → exact BPM and beat groups · B `sdk_writer.py:277` | Saved map only |
| ↳ Frame → Tick | ? | ? | ● | Playback frame → exact source tick for the current repeat · B `sdk_writer.py:123` | Limited to the stated operation |
| [Local capability discovery](../sdk/features/maturity.md#scope-external-session) | ? | ? | ? | Unverified | No Studio call documented |
| [Global lane audition routing](../sdk/features/maturity.md#scope-global-lane-audition-routes) | ? | ? | ? | Reference example | Studio use unverified |

<a id="dsp"></a><a id="area-sound"></a>
## Instruments and DSP

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Keys · block synthesis](../sdk/features/maturity.md#scope-keys) | ? | ? | ? | Unverified | No Studio call documented |
| [OSTF Synth · CLAP instrument](../sdk/features/maturity.md#scope-instrument-clap) | ? | ? | ? | Unverified | No Studio call documented |
| [Keys · real-time deadlines](../sdk/features/maturity.md#scope-keys-deadline) | ? | ? | ? | Unverified | No Studio call documented |
| [Sine synthesizer](../sdk/features/maturity.md#scope-sine) | ? | ? | ? | Unverified | No Studio call documented |
| [Offline serial DSP](../sdk/features/maturity.md#scope-serial) | ? | ● | ? | Render a saved serial graph to WAV offline with Python A `sdk_writer.py:361` | Offline WAV only |
| [Portable DSP · C ABI](../sdk/features/maturity.md#scope-native-dsp) | ? | ? | ? | Related · A `SDK_REPLACEMENT_AUDIT.md:65` | Process audio blocks through the Portable DSP C ABI |
| [DSP · real-time playback](../sdk/features/maturity.md#scope-dsp-realtime) | × | × | × | Process live effects and meters in Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Separate Studio implementation |
| [Portable DSP block processing](../sdk/features/maturity.md#scope-dsp) | ? | ? | ? | Unverified | No Studio call documented |
| [Filters and EQ](../sdk/features/maturity.md#scope-filters) | ? | ? | ? | Unverified | No Studio call documented |
| [Dynamics](../sdk/features/maturity.md#scope-dynamics) | ? | ◐ | ? | Compress offline with a separate detector WAV A `HANDOFF.md:59` | Sidechain only |
| [Stereo delay](../sdk/features/maturity.md#scope-delay) | ? | ? | ? | Unverified | No Studio call documented |
| [Offline reverb](../sdk/features/maturity.md#scope-reverb) | × | × | × | Live reverb · SDK room and plate plans use a different path [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · A `SDK_REPLACEMENT_AUDIT.md:25` | Separate Studio implementation |
| [Loudness and spectrum](../sdk/features/maturity.md#scope-meters) | × | × | × | Process live effects and meters in Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Separate Studio implementation |
| [Multichannel audio input](../sdk/features/maturity.md#scope-audio-device) | ? | ? | ? | Unverified | No Studio call documented |

<a id="pitch"></a><a id="area-pitch"></a>
## Pitch and audio editing

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Offline pitch processing](../sdk/features/maturity.md#scope-pitch) | ? | ? | ● | B · Single note → separate WAV<br>Windows x64 record at 16/44.1/48 kHz. Exact PCM match and median pitch difference within 1e-8 Hz. No listening or GUI test. `HANDOFF.md` · `tests/sdk_pitch.py` | Requires continuous voicing · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| ↳ AudioPitchWarp | × | × | × | Change pitch with AudioPitchWarp · offline-pitch-v1 unconfirmed [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` | Separate Studio implementation |
| [Audio range editing](../sdk/features/maturity.md#scope-audio-editing) | ? | ? | ? | B · SDK pitch | Export does not apply an edit to the original clip. |
| [Audio warp rendering](../sdk/features/maturity.md#scope-warp-render) | × | × | × | Change pitch with AudioPitchWarp · offline-pitch-v1 unconfirmed [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` · B AudioPitchWarp | SDK warp is planned. Single-note export is separate. |
| [Pitch curve trim and extension](../sdk/features/maturity.md#scope-curve) | ? | ? | ? | Unverified | No Studio call documented |
| [Pitch audition](../sdk/features/maturity.md#scope-audition) | ? | ? | ? | Unverified | No Studio call documented |
| [Pitch listening assessment](../sdk/features/maturity.md#scope-audition-verification) | ? | ? | ? | Unverified | No Studio call documented |
| [Audio clip crop and move](../sdk/features/maturity.md#scope-native-audio-region-edit) | ? | ? | ● | Move region → change start tick in a copy · B `sdk_writer.py:61`<br>Trim region → set first frame and length in a copy · B `sdk_writer.py:63` | Copy only. Unsupported media or device dependencies can block edits. |
| ↳ WAV frame | ? | ? | ● | Region ID and tick → source WAV frame (native or fit). A position alone does not prove audibility. · B `sdk_writer.py:143` | Limited to the stated operation |
| [Audio Comp selection for one Visit](../sdk/features/maturity.md#scope-audio-visit-comp-selection) | ? | ? | ● | One repeat → choose a Comp, silence or restore the default in a copy · B `sdk_writer.py:68`<br>Review saved audio → check repeat overrides and sidechain routing · B `sdk_writer.py:785` | Limited to the stated operation |

<a id="singing"></a><a id="studio-voice"></a><a id="area-voice"></a>
## Singing, pronunciation and casting

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [IPA to WAV preview](../sdk/features/maturity.md#scope-singing) | ? | ? | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Studio plays prepared PCM. Direct WAV preview unverified. |
| ↳ MIDI Singer | × | × | × | Synthesize vocals with Studio’s Singer [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · A `Singer.cpp:17` | Separate Studio implementation · B `docs/SDK_SINGER.md` |
| ↳ SDK render | ? | ? | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Timed phonemes and Python required. One voice per instance. |
| [Two-part Japanese phrase](../sdk/features/maturity.md#scope-singing-phrase) | ? | ? | ? | B · mixed.ostf | Two separate voices do not verify this example. |
| [Manual IPA in five languages](../sdk/features/maturity.md#scope-singing-ipa-languages) | ? | ? | ? | B · mixed.ostf | Two separate voices do not verify this example. |
| [Automatic pronunciation from lyrics](../sdk/features/maturity.md#scope-singing-auto-pronunciation) | ? | ? | ? | B · render_voice.py | Timed phonemes required. Automatic pronunciation unverified. |
| [Singer and voice font per part](../sdk/features/maturity.md#scope-voice-binding) | ? | ? | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | One voice per instance. Two voices tested separately. |
| [Vocal MIDI exchange](../sdk/features/maturity.md#scope-vocal-midi) | ? | ? | ? | Unverified | No Studio call documented |
| [Play IPA syllables in C++](../sdk/features/maturity.md#scope-native-vowels) | ? | ? | ? | Reference example | Studio use unverified |

<a id="area-voice-expression"></a>
## Vocal expression and listening tests

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Pitch transitions between notes](../sdk/features/maturity.md#scope-singing-pitch) | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Vibrato over a sustained vowel](../sdk/features/maturity.md#scope-singing-vibrato) | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Endings before a rest](../sdk/features/maturity.md#scope-singing-release) | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Overlapping sibilants in a duet](../sdk/features/maturity.md#scope-singing-deess) | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Lyric clarity and naturalness](../sdk/features/maturity.md#scope-singing-quality) | ? | ? | ? | B · PCM | Matching samples do not establish intelligibility. |

<a id="area-voice-host"></a>
## Singing hosts, playback and resynthesis

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Internal Python singing engine](../sdk/features/maturity.md#scope-singing-internal) | ? | ? | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 · render_voice.py | B invokes the offline worker. Internal API is not called directly. |
| [External singing engines](../sdk/features/maturity.md#scope-singing-host) | ? | ? | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 · `src/plugins/instruments/SdkSinger.h:94` | Rendering requires Python and the full SDK worker with its assets. The embedded ZIP alone lacks them. `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94` |
| [Vocal playback from OSTFP](../sdk/features/maturity.md#scope-voice-archive) | ? | ? | ? | Unverified | No Studio call documented |
| [Play a range of saved vocals](../sdk/features/maturity.md#scope-singing-stored-range) | ? | ? | ◐ | B · OSTFPCM1 · `docs/SDK_SINGER.md` | Absolute playback and seek tested. Range API unverified. |
| [Hybrid vocal playback](../sdk/features/maturity.md#scope-hybrid) | ? | ? | ? | Unverified | No Studio call documented |
| [Selective vocal resynthesis](../sdk/features/maturity.md#scope-refresh-host) | ? | ? | ? | B · SDK render · `docs/SDK_SINGER.md` | Notes or tempo changes require another render. Partial refresh unverified. |
| [Incremental stem delivery](../sdk/features/maturity.md#scope-stem-session) | ? | ? | ? | Unverified | No Studio call documented |
| [Vocal stem exchange](../sdk/features/maturity.md#scope-vocals) | ? | ? | ? | Unverified | No Studio call documented |
| [DAW, plug-in and real-time playback](../sdk/features/maturity.md#scope-singing-host-verification) | ? | ? | ◐ | B · VST3 → PreviewTransport → Master<br>Windows x64, Python 3.12.16. Two voices tested separately matched both reference files byte for byte. After VST3 state restore and seeking, both master channels matched within 1e-7 at 44.1/48/96 kHz. No device or deadline test. `docs/SDK_SINGER.md` · `src/app/Main.cpp:276` | Offline verification only. Physical output and deadlines unverified. |

<a id="area-analysis"></a>
## Audio analysis, speech and lyrics

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Attack markers from level changes](../sdk/features/maturity.md#scope-onset-level) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Onset timing by instrument](../sdk/features/maturity.md#scope-onsets) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Repeated notes and lingering sound](../sdk/features/maturity.md#scope-onset-repeat) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Tempo from attack spacing](../sdk/features/maturity.md#scope-analysis-tempo) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Single-note pitch and periodicity](../sdk/features/maturity.md#scope-analysis-tone) | × | × | ◐ | Analyse pitch with the Studio detector [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · A `AudioPitchAnalysis.h:10` · B `SdkPitch.cpp:28` | B measures one sustained note for export only. |
| [Review layer for edit candidates](../sdk/features/maturity.md#scope-analysis-guide) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Continuous analysis across blocks](../sdk/features/maturity.md#scope-analysis-blocks) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Speech to text from WAV](../sdk/features/maturity.md#scope-speech-text) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Find words in the recording](../sdk/features/maturity.md#scope-speech-words) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Extract lyrics from singing](../sdk/features/maturity.md#scope-singing-transcription) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Align supplied lyrics to audio](../sdk/features/maturity.md#scope-lyrics-align) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Export timed text to LRC](../sdk/features/maturity.md#scope-lyrics-lrc) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [External analysis requests](../sdk/features/maturity.md#scope-analysis-external) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |

<a id="area-noise"></a>
## Noise checks and reduction

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Frequency peaks and hum checks](../sdk/features/maturity.md#scope-spectrum-check) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Band power vs room tone](../sdk/features/maturity.md#scope-noise-profile) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Loudness before and after cleanup](../sdk/features/maturity.md#scope-loudness-check) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Stereo balance and mono compatibility](../sdk/features/maturity.md#scope-stereo-check) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Pitch errors in white noise](../sdk/features/maturity.md#scope-white-noise-pitch) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Pitch correction for correlated noise](../sdk/features/maturity.md#scope-correlated-noise-pitch) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Automatic noise reduction to audio](../sdk/features/maturity.md#scope-noise-reduction) | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |

<a id="separation"></a><a id="area-separation"></a>
## Source separation and WAV export

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Sustained sounds and attacks (HPSS)](../sdk/features/maturity.md#scope-hpss) | ? | ? | ? | Related · A `SDK_REPLACEMENT_AUDIT.md:28` | Separate harmonic and percussive components with HPSS |
| [Pitch-guided extraction and residual](../sdk/features/maturity.md#scope-guided) | ? | ? | ? | Related · A `LocalStemAnalysis.h:8` | Extract a guided pitch with pitch-comb |
| [Refining an extraction guide](../sdk/features/maturity.md#scope-guide-refine) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Exporting estimates to WAV](../sdk/features/maturity.md#scope-separation-wav) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Planar clip separation](../sdk/features/maturity.md#scope-planar) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Block separation and session recall](../sdk/features/maturity.md#scope-separation-host) | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Instrument stems](../sdk/features/maturity.md#scope-stems) | × | × | × | Instrument stems through Studio’s StemSeparator [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · A `StemSeparator.cpp:6` | SDK HPSS separates components, not instruments. |

<a id="tools"></a><a id="area-tools"></a>
## Tools discovery and negotiation

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Tools negotiation · TypeScript / JS](../sdk/features/maturity.md#scope-negotiation) | ● | ● | ● | main README.md:18 · A README.md:61 · B README.md:47 · negotiateDraftTool | VST3 · Limited to the stated operation |
| [Tools negotiation · Python](../sdk/features/maturity.md#scope-python-tools) | ? | ? | ? | Unverified | No Studio call documented |
| [Plug-in discovery and loading](../sdk/features/maturity.md#scope-tools-runtime) | ● | ● | ● | Discover VST3 tools and request edit proposals [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | VST3 · Limited to the stated operation |
| [Tool edit approval](../sdk/features/maturity.md#scope-tools-approval) | — | — | — | Studio handles this step | Validate velocity proposals for selected notes [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` |
| [Tool discovery and launch](../sdk/features/maturity.md#scope-tool-start) | ? | ? | ? | Unverified | No Studio call documented |

<a id="area-score-tools"></a>
## Tools score edits and saving

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Scale additions](../sdk/features/maturity.md#scope-tool-scale) | ● | ● | ● | Propose a scale addition for a bar · Studio handles replacement and deletion [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · A `README.md:63` · B README.md:49 | VST3 · Limited to the stated operation |
| [Apply, save and undo score changes](../sdk/features/maturity.md#scope-tool-save) | ◐ | ◐ | ◐ | Validate Note Split proposals and use Studio Undo [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` | Undo for Note Split only. General save unverified. |
| [MIDI audition and take adoption](../sdk/features/maturity.md#scope-tool-take) | ? | ? | ? | Unverified | No Studio call documented |
| ↳ Saved takes | ? | ● | ● | Check saved takes and clip choices A `README.md:31` · B README.md:20 | Limited to the stated operation |

<a id="area-project-sync"></a>
## Tools project sync

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Project Sync · change notifications](../sdk/features/maturity.md#scope-sync-view) | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Read permissions and background refresh](../sdk/features/maturity.md#scope-sync-grants) | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Undo and delayed notifications](../sdk/features/maturity.md#scope-sync-undo) | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Reopen and resolve conflicting saves](../sdk/features/maturity.md#scope-sync-save) | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Independent DAW integration](../sdk/features/maturity.md#scope-sync-daw) | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |

<a id="area-plugin-control"></a>
## Plug-in control from Tools

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Read plug-in parameters](../sdk/features/maturity.md#scope-param-list) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Live parameter changes](../sdk/features/maturity.md#scope-param-write) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Parameter change notifications](../sdk/features/maturity.md#scope-param-notify) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Block automation](../sdk/features/maturity.md#scope-param-block) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Saved automation points](../sdk/features/maturity.md#scope-param-points) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Independent plug-in instances](../sdk/features/maturity.md#scope-param-pair) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Save and restore plug-in state](../sdk/features/maturity.md#scope-param-state) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Global Mix batch edits](../sdk/features/maturity.md#scope-param-mix) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Inspect and reorder effects](../sdk/features/maturity.md#scope-chain-order) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Insert an effect](../sdk/features/maturity.md#scope-chain-add) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Remove an effect](../sdk/features/maturity.md#scope-chain-remove) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Replace and recover effects](../sdk/features/maturity.md#scope-chain-replace) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [External app control](../sdk/features/maturity.md#scope-tools-client) | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |

<a id="area-plugin-formats"></a>
## Host support by plug-in format

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [VST3 host](../sdk/features/maturity.md#scope-hosts) | ◐ | ◐ | ◐ | Discover VST3 tools and request edit proposals [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Proposal path only, not every plug-in operation. |
| [CLAP host](../sdk/features/maturity.md#scope-clap) | ? | ? | ? | Related · A `SdkToolProposals.cpp:23` | Receive proposals through CLAP or AUv3 |
| [AUv3 host](../sdk/features/maturity.md#scope-au) | ? | ? | ? | Related · A `SdkToolProposals.cpp:23` | Receive proposals through CLAP or AUv3 |
| [AUv2 host](../sdk/features/maturity.md#scope-auv2) | ? | ? | ? | Unverified | No Studio call documented |
| [AAX adapter](../sdk/features/maturity.md#scope-aax) | — | — | — | SDK | Outside the SDK contract |

<a id="area-network"></a>
## Network collaboration

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|---|---|
| [Project range transfer](../sdk/features/maturity.md#scope-exchange-ranges) | ? | ● | ● | Exchange individual members through files · network delivery excluded A `README.md:25`<br>Project exchange → match responses to a checked request, recover a member from ranges · B `sdk_writer.py:605` | File exchange only. Network delivery unverified. |
| [Edit proposals and conflicts](../sdk/features/maturity.md#scope-exchange-review) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Recover an edit after disconnect](../sdk/features/maturity.md#scope-network-recovery) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Distributed Session 0.7 history](../sdk/features/maturity.md#scope-session-history) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Distributed Session 0.8 reading](../sdk/features/maturity.md#scope-session-read) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Participant access](../sdk/features/maturity.md#scope-network-access) | — | — | — | Studio handles this step | Responsibility of the host |
| [Two-device collaboration](../sdk/features/maturity.md#scope-network-devices) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Synchronized remote playback](../sdk/features/maturity.md#scope-network-playback) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Resume an edit with mutual TLS](../sdk/features/maturity.md#scope-network-mtls) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Automatic HTTPS recovery](../sdk/features/maturity.md#scope-network-delivery) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Standalone review host and sender](../sdk/features/maturity.md#scope-network-standalone) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Check review progress](../sdk/features/maturity.md#scope-network-status) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Pause participant access](../sdk/features/maturity.md#scope-network-suspend) | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
