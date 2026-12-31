# OSTF Studio SDK integration report

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK compatibility](../sdk/features/compatibility.md) · [Feature maturity](../sdk/features/maturity.md)

Read main for public Studio and C for the latest local integration. A and B are earlier snapshots merged into C. Feature names link to SDK maturity. ↳ narrows the operation.

**● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope**

● requires a Studio call to the SDK or shared Tools contract. × applies only to the observed path. ? means the call or result lacks evidence, with no known blocker unless stated. No new runtime tests. Machine-assisted text.

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · Local development · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)
- B · `codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)
- **C** · `codex/track-inspector` · `bd9b403132d62eec9b331ce71bb7d23f9d2858bd` · [SDK 1.1.29](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/6cd49f4faa445822ec61a1b247a1bd70b5685dbe)

C uses the retained A/B paths unless noted. References marked A or B identify the original snapshot. C evidence comes from HANDOFF.md and docs/SDK_REPLACEMENT_AUDIT.md (Windows x64).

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

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Open and save OSTFP](../sdk/features/maturity.md#daw) | ◐ | ◐ | ◐ | ◐ | Open a score or package · inspect versions and overview [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Opening does not guarantee editing all fields. |
| [Transport and loops (frame control)](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Multitrack audio recording](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Live MIDI recording](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [MIDI file exchange](../sdk/features/maturity.md#daw) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | PPQ only. Check the loss report. |
| [Tempo and meter maps](../sdk/features/maturity.md#daw) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo and meter → exact BPM and beat groups · B `sdk_writer.py:277` | Saved map only |
| [Audio clip editing (crop and move)](../sdk/features/maturity.md#daw) | ? | ? | ◐ | ◐ | Move region → change start tick in a copy · B `sdk_writer.py:61`<br>Trim region → set first frame and length in a copy · B `sdk_writer.py:63` | Copy only. Unsupported media or device dependencies can block edits. |
| [Take comping (selection per Visit)](../sdk/features/maturity.md#daw) | ? | ? | ◐ | ◐ | One repeat → choose a Comp, silence or restore the default in a copy · B `sdk_writer.py:68`<br>Review saved audio → check repeat overrides and sidechain routing · B `sdk_writer.py:785` | Limited to the stated operation |
| [Time stretching and warp](../sdk/features/maturity.md#daw) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | DAWproject export only. Missing clip_stretch blocks pitch preservation. Live warp unverified. |
| [Offline mono pitch shift](../sdk/features/maturity.md#daw) | ? | ? | ● | ● | B · Single note → separate WAV<br>Windows x64 record at 16/44.1/48 kHz. Exact PCM match and median pitch difference within 1e-8 Hz. No listening or GUI test. `HANDOFF.md` · `tests/sdk_pitch.py` | Requires continuous voicing · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| [Undo and redo](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Keyboard synthesis](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Sampler and drum pads](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Channel mixer](../sdk/features/maturity.md#daw) | × | × | × | × | Process live effects and meters in Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Separate Studio implementation |
| [Buses, sends and sidechains](../sdk/features/maturity.md#daw) | ? | ◐ | ? | ◐ | Compress offline with a separate detector WAV A `HANDOFF.md:59` | Sidechain only |
| [Serial insert effects](../sdk/features/maturity.md#daw) | ? | ◐ | ? | ◐ | Render a saved serial graph to WAV offline with Python A `sdk_writer.py:361` | Offline WAV only |
| [Parameter automation](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Third-party plug-ins](../sdk/features/maturity.md#daw) | ◐ | ◐ | ◐ | ◐ | Discover VST3 tools and request edit proposals [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Proposal path only, not every plug-in operation. |
| [Loudness and spectrum metering](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Track freeze](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Mixdown and WAV export](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Stem export](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Network collaboration](../sdk/features/maturity.md#daw) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Project note exchange](../sdk/features/maturity.md#daw) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | Separate SDK copy. Default writers unchanged. External DAW playback unverified. |
| [Vocal arrangement and recall](../sdk/features/maturity.md#daw) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | One voice per instance. Two voices tested separately. |

<a id="studio-files"></a><a id="musicxml"></a><a id="area-conversion"></a>
## File conversion

**C · Convert → SDK file conversion** · Preview losses, accept and save a new file. Studio saved 78 routes with base Python and 87 with optional codecs. These counts include both directions. GUI and vendor playback unverified. `tests/sdk_conversion.py --all-routes`

**Local integration check · Windows x64** · With the checkout at `9db97165`, a temporary copy of `tools/bundle_sdk_python.py` built the archive from SDK Git objects. The resulting ZIP and an independent wheel with `sdk/theory/ostf_theory.py` both passed 87/87 file-copy routes with optional codecs. A wheel alone lacks the separate theory module. The test supplied JSON through the selection step. The dialog in `src/ui/SdkConversion.cpp` accepts options, but GUI operation and macOS arm64 are unverified. The regular DAWproject and vocal actions in `src/ui/MainComponent.cpp` still use local readers and writers. This local check does not change the pinned versions below.

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [OSTFP score extraction and packaging](../sdk/features/maturity.md#scope-package-conversion) | ? | ? | ? | ● | C · OSTFP ↔ Core | Score-only packaging. No reconstruction of omitted assets. |
| [Score MIDI exchange · SMF 0/1](../sdk/features/maturity.md#scope-score-midi) | ? | ? | ? | ● | C · Core ↔ SMF 0/1 | PPQ only. Check the loss report. 20 native event comparisons matched at b12365a, full song and selected part. Nine temporary host saves. Normal save and drag unchanged. 23 chord labels × 2 layouts matched the b12365a reader. Temporary host recovered chords via MIDI from OSTF and OSTFP. 8 b12365a import matches for retrigger, drums and five controls excluding IDs and release velocity. Temporary host saved both SMF imports. Temporary file host saved four SMF projects. Reader returned two editable tracks for 1.2 and overview only for 2.0. GUI untested. 00ecea0 Core 5.2 reader and writer matched empty SMF 0, SMF 1 and isolated part exports. GUI and macOS untested. One unsaved note matched event channel 1 or track fallback 7 in three layouts. 7fbdaec host script and C++20 matched all six endTick cases for Core 6 and OSTFP 2. GUI drag untested. 7fbdaec script and C++20 matched seven marker conversions with channels 1/7. GUI untested. 7fbdaec script and C++20 matched six rejoined SMF 1 parts via Core 6 and OSTFP 1.2/2.0. GUI untested. [Windows x64, 48 byte matches including derived ends and running status. Python script and C++20 client each matched 10. GUI and macOS untested.](../examples/sdk/conversion-host/README.md#midi-extent) [Windows x64, two comp choices with ordinary and authored tails. No GUI or macOS check.](../examples/sdk/conversion-host/README.md#score-comps) |
| [ChordPro export](../sdk/features/maturity.md#scope-chordpro) | ? | ? | ? | ● | C · Core → ChordPro | 7fbdaec host script in isolation matched live Core 6 and OSTFP 2 exports. Native GUI command remains. |
| [Stereo audio export · 7 formats](../sdk/features/maturity.md#scope-rendered-audio) | ? | ? | ? | ● | C · render_worker · PyAV 16.0.1 | Stereo file, 44.1/48 kHz, ≤16 MiB and ≤4M frames. Opus needs 48 kHz. Installed codecs only. |
| [Audio assets · WAV, AIFF, FLAC](../sdk/features/maturity.md#scope-pcm-exchange) | ? | ? | ? | ● | C · WAV / AIFF / FLAC | Requires SoundFile 0.13.1 |
| [MIDI events · SMF 0/1](../sdk/features/maturity.md#scope-midi-events) | ? | ? | ? | ● | C · SMF 0/1 ↔ MIDI events | Event exchange only. No live recording. C++20 checked temporary notes to SMF 1. Drag export of added tracks remains unconnected. |
| [DAWproject note exchange](../sdk/features/maturity.md#scope-exchange-dawproject) | × | × | × | ● | C · SDK → DAWproject JSON / ZIP · renderClips | File-copy conversion checked for recordings, notes with mixer and mixed sessions. Normal open and save still use native code. [DAWproject integration tests](#dawproject-tests) 00ecea0 native functions checked channel 10 GM drums and mixed 10/3 melodic notes. GUI and macOS unverified. 00ecea0 native read/write matched zero volume and separate mute on two tracks and master with zeroGainAtMinus100Db both ways. 00ecea0 native export matched an unsaved note, gain, pan, mute, solo and MIDI assignment. Temporary host checked Core 5.2/6 and OSTFP 1.2/2.0. Default save unchanged. Pan matched at 3 step and 2 linear points. 00ecea0 matched three notes over 4800 ticks at period 1920, last gate 480. Temporary host and C++20 restored the period via snapshots for Core 6 and both OSTFP versions. App untested. Temporary host and C++20 exchanged three audio windows in both versions. Both versions restored audio and note loops together with snapshots bound to unchanged bytes. Both versions matched shared WAV ranges and nested starts. Temporary host and C++20 restored native WAV hierarchy, shared ID and playStop for both versions with snapshots and unchanged files. Three warp points and WAV matched in both editions, four points in 2.0. Sound at joins unverified. Both versions matched 8 held and 11 linear pan points, 4 gain points across tempo changes and WAV bytes. Clip curves become track envelopes. PCM24 gain print matched 7000 frames in each edition. Gain baked in, pan editable. Three curves routed by ID across two same-named tracks. Verified 7000 loop frames and unchanged second WAV. Both versions linearized one mixed pan curve, retained a separate step curve and reopened tick 4800 at length 4801. [Local −480, song 0 and 120 ticks.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, missing duration and held notes. GUI and macOS unverified.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, two comp choices with ordinary and authored tails. No GUI or macOS check.](../examples/sdk/conversion-host/README.md#score-comps) [One pickup, three attacks, shared WAV unchanged in two passes.](../examples/sdk/conversion-host/README.md#daw-loop-window) [Playback within a held note and both clipped ends.](../examples/sdk/conversion-host/README.md#daw-loop-cursor) [Note stop, silent tail and loop precedence.](../examples/sdk/conversion-host/README.md#daw-note-stop) [Shared notes, independent stops.](../examples/sdk/conversion-host/README.md#shared-note-stops) [1 s across a tempo change spans 1530 ticks at 960 PPQ.](../examples/sdk/conversion-host/README.md#seconds-note-placement) [Shared seconds list routed to another track.](../examples/sdk/conversion-host/README.md#nested-note-seconds) [Three passes of 0.25 s span 480, 415 and 350 ticks.](../examples/sdk/conversion-host/README.md#note-content-seconds) [Lane and reference verified at 415 and 350 ticks.](../examples/sdk/conversion-host/README.md#lane-seconds) [Nested gates verified at 830 and 700 ticks.](../examples/sdk/conversion-host/README.md#nested-second-gates) [18 shared-list round trips.](../examples/sdk/conversion-host/README.md#shared-second-lists) [18 lane clock round trips and WAV fades.](../examples/sdk/conversion-host/README.md#lane-clocks) [8 round trips with pan and dB gain in seconds.](../examples/sdk/conversion-host/README.md#seconds-automation) [8 shared clip automation round trips.](../examples/sdk/conversion-host/README.md#local-seconds-automation) [12 mixed pan round trips.](../examples/sdk/conversion-host/README.md#mixed-clip-pan) [18 shared source clock round trips.](../examples/sdk/conversion-host/README.md#shared-lane-clocks) [36 shared WAV round trips.](../examples/sdk/conversion-host/README.md#shared-audio-clocks) [Nested note references](../examples/sdk/conversion-host/README.md#nested-lane-references) [Shared recording and curves](../examples/sdk/conversion-host/README.md#shared-placement-clocks) [Recording and local curves](../examples/sdk/conversion-host/README.md#mixed-seconds) [Relative warp placement](../examples/sdk/conversion-host/README.md#relative-warp-placement) [Loop playback length](../examples/sdk/conversion-host/README.md#audio-loop-stops) [Nested WAV loops](../examples/sdk/conversion-host/README.md#placed-loops) [Shared WAV layout](../examples/sdk/conversion-host/README.md#shared-wav-layout) [Shared warp maps](../examples/sdk/conversion-host/README.md#shared-warp-layout) [Local automation](../examples/sdk/conversion-host/README.md#shared-automation-layout) [Track and clip automation](../examples/sdk/conversion-host/README.md#track-automation-layout) [Nested envelopes](../examples/sdk/conversion-host/README.md#nested-track-layout) [Note track envelopes](../examples/sdk/conversion-host/README.md#note-envelope-layout) [Mixed note lane](../examples/sdk/conversion-host/README.md#mixed-note-layout) [Multiple note lists](../examples/sdk/conversion-host/README.md#split-note-layout) [Shared note references](../examples/sdk/conversion-host/README.md#linked-note-layout) [Nested placements](../examples/sdk/conversion-host/README.md#placed-note-layout) [Parent playback](../examples/sdk/conversion-host/README.md#parent-note-windows) [Sibling references](../examples/sdk/conversion-host/README.md#branched-note-layout) [Mixed notes](../examples/sdk/conversion-host/README.md#mixed-reference-branches) [Partial visits](../examples/sdk/conversion-host/README.md#partial-note-visits) [Child clip windows](../examples/sdk/conversion-host/README.md#inline-note-windows) [Separate passes](../examples/sdk/conversion-host/README.md#split-branch-windows) [Independent clips](../examples/sdk/conversion-host/README.md#standalone-note-windows) [Later loop visits](../examples/sdk/conversion-host/README.md#later-note-loop-visits) [Looping sources](../examples/sdk/conversion-host/README.md#shared-note-loop-sources) [Nested sources](../examples/sdk/conversion-host/README.md#nested-shared-sources) [Inherited and explicit owner tracks, 48 cases each matched at 960 PPQ](../examples/sdk/conversion-host/README.md#nested-shared-lanes) [Two destinations including empty tracks matched in 96 cases](../examples/sdk/conversion-host/README.md#empty-note-destinations) [Pan matched in 12 cases. SDK preserved eight volume curves omitted by native export.](../examples/sdk/conversion-host/README.md#note-destination-layouts) [Nested lanes matched 48 cases for notes and pan. Only SDK output retained all 48 gain curves.](../examples/sdk/conversion-host/README.md#nested-note-destinations) [Parent and child groups, 96 Windows comparisons, 2272 notes matched. Native rewrite lost 96 volume curves.](../examples/sdk/conversion-host/README.md#mixed-depth-groups) [Without curves, 72 Windows comparisons matched 1032 clips and 1704 notes.](../examples/sdk/conversion-host/README.md#plain-note-groups) [Single group, 48 Windows comparisons matched 688 clips and 1136 notes.](../examples/sdk/conversion-host/README.md#single-note-group) [Inherited seconds, 24 Windows comparisons matched 344 clips and 568 notes.](../examples/sdk/conversion-host/README.md#nested-seconds) [One empty marker restored in 48 Windows comparisons.](../examples/sdk/conversion-host/README.md#routed-tail) [144 empty clips in 48 Windows comparisons matched position and duration.](../examples/sdk/conversion-host/README.md#routed-markers) [144 marker names and enable flags matched in 48 Windows cases.](../examples/sdk/conversion-host/README.md#routed-attributes) [144 long clip names retained in 48 Windows comparisons.](../examples/sdk/conversion-host/README.md#compact-tail) [1152 repeated labels matched across 48 Windows cases.](../examples/sdk/conversion-host/README.md#repeated-tail) [324 local empty clips retained in 24 Windows comparisons.](../examples/sdk/conversion-host/README.md#local-markers) [Two beat lists per track, 24 Windows comparisons.](../examples/sdk/conversion-host/README.md#local-groups) [72 pan points matched in 24 Windows comparisons. Gain tested in SDK only.](../examples/sdk/conversion-host/README.md#local-curves) [24 Windows cases matched 96 pan points with beat or second clocks.](../examples/sdk/conversion-host/README.md#local-clocks) [Seconds clips, 192 notes and 96 pan points matched in 48 Windows cases.](../examples/sdk/conversion-host/README.md#local-clip-clocks) [Windows x64, fbc263ee. With mixed clip clocks, 48 comparisons matched 192 notes and 96 pan points. The unmodified host test stops at midi-notes. In-memory test changes used formatKinds and added 15 fixture routes. The unchanged Python host saved 93 of 102 selected routes. With LibreSVIP and SoundFile, 102/102 saved. MIDI notes JSON tested separately via C++20. GUI and macOS unverified.](../examples/sdk/conversion-host/README.md#format-kinds) [Windows x64, fbc263ee. A temporary host copy added the midi-notes extension mapping, identifyJson and identifiedSha256. With the extra fixtures and optional codecs, all 103 routes saved. A child process wrote the expected 45-byte SMF. The original host still misclassifies notes JSON. Native GUI and macOS remain untested.](../examples/sdk/conversion-host/README.md#identify-json) [Temporary host, Windows x64. notationParts and adoptedPart matched all nine single-part outputs. Editor adoption unverified.](../examples/sdk/conversion-host/README.md#notation-parts) [Windows x64, either track of a two-voice part, 18 matching exports per client (C++20 and Python script). GUI and macOS unverified.](../examples/sdk/conversion-host/README.md#notation-track) [6 MSVC queries, 18 script exports with input digest. Repacked projects rejected before preview.](../examples/sdk/conversion-host/README.md#notation-source) Consecutive routed parents matched in 48 additional cases. Partial and full routing matched clip order in the intermediate score and on reread in 96 cases. Windows x64 native reader matched 844 clips and 1456 notes across 80 cases at 960 PPQ. Native reader matched 296 clips and 496 notes across 48 cases at 960 PPQ on Windows x64. Windows x64 native reader matched 292 clips and 428 notes in 48 cases at 960 PPQ. Windows x64 native comparison matched 248 clips and 360 notes across 56 cases. Windows x64 native reader and SDK agreed on 156 clips and 220 notes in 28 cases at 960 PPQ. GUI unverified. Windows x64, temporary SDK and C++20 client each matched 8 conversions. Normal open/save unverified. [Windows x64 temporary host, Core 5.2 and OSTFP 1.2. With a separate loop, SDK retained 3300 ticks vs 960 on native readback. GUI and macOS untested.](../examples/sdk/conversion-host/README.md#loop-tail) |
| [MusicXML interchange](../sdk/features/maturity.md#scope-musicxml-roundtrip) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | Default import requires tempo. Headless development host injected fallbackBpm=120 for unmarked input and kept 96 BPM when present. Native editing unchanged. Temporary file host matched eight choir transfers. Reader returned two editable tracks for 1.2, overview only for 2.0. GUI untested. a0ea243 native save and first-note edit on four scores. Temporary host and C++20 checked lyrics, pitches and timing on 16 XML/MXL exports. GUI untested. a0ea243 saved 12 edits on four scores. Later starts, shorter notes and combined pitch edits matched lyrics, notes and timelines in 24 XML/MXL transfers via temporary host and C++20. GUI untested. a0ea243 saved four insertions plus deletion and replacement of an unlinked chord tone. Temporary host and C++20 matched notes, lyric targets and timeline on 12 XML/MXL exports. GUI untested. a0ea243 saved three lyric changes and four new sung notes. Temporary host and C++20 matched lyrics, note targets and timeline on 14 XML/MXL transfers. Host rejected direct edits to multi-verse notes. GUI untested. a0ea243 saved six phrase edits and three readings. Temporary host and C++20 matched text, voices, notes and timeline in 30 XML/MXL transfers. GUI untested. a0ea243 readMusicXml matched 24 combinations of opening beat, dot and divisions on notes, tempo and length. Eight transfers via temporary host and C++20. Native check used unpacked XML for MXL. GUI untested. Reader a0ea243 matched all four ticks and rates. Temporary host and C++20 matched eight XML/MXL transfers. GUI and macOS unverified. Reader a0ea243 matched 16 slash chords. SDK checked sections across eight transfers. Studio reader ignores rehearsal marks. GUI and macOS unverified. Reader a0ea243 matched 30 keys and a change at tick 1920. Eight temporary host and C++20 transfers.  GUI and macOS unverified. Reader a0ea243 matched 38 sounding intervals. Eight transfers checked written keys and pitches. Studio reads written keys, SDK song keys are concert pitch. GUI and macOS unverified. Reader a0ea243 keeps chord labels unchanged, so use concert. SDK written mode converts to concert pitch. GUI and macOS unverified. 7fbdaec isolated host and C++20 matched six XML/MXL round trips with playing indications. GUI untested. 7fbdaec isolated script and C++20 matched six percussion round trips. GUI untested. 7fbdaec isolated script and C++20 matched the second adopted part. No GUI wiring verified. Six exact SDK TAB round trips. Tuning and capo in report only. C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) · [TAB 1–2 voices](../examples/sdk/conversion-host/check_adopted_tab_voices.py) Six reformatted XML/MXL imports. [188 values at 960 PPQ, zero capo omitted.](../examples/sdk/conversion-host/README.md#duration-only) [One pitched instrument, shared channel 16.](../examples/sdk/conversion-host/README.md#pitched-instrument) [Assigned and unassigned parts, 8-part round trip.](../examples/sdk/conversion-host/README.md#assigned-parts) [Pitched and percussion parts, both orders.](../examples/sdk/conversion-host/README.md#mixed-percussion) [136 hits, 8 hooks each way.](../examples/sdk/conversion-host/README.md#kit-offbeat) |
| [MusicXML 4.0 · import](../sdk/features/maturity.md#scope-musicxml) | ? | ● | ? | ● | Stage initial tempo in a standalone Core 6.0 copy A `sdk_writer.py:703`<br>Stage repeats from a measure map in Core 6.0 or OSTFP 2.0 A `HANDOFF.md:89` | Playback data only. Full notation import uses Studio. |
| [Compressed MXL interchange](../sdk/features/maturity.md#scope-mxl) | × | × | × | ● | C · SDK ↔ MusicXML / MXL | Default import requires tempo. Headless development host injected fallbackBpm=120 for unmarked input and kept 96 BPM when present. Native editing unchanged. |
| [MusicXML 4.0 · Python CLI export](../sdk/features/maturity.md#scope-xml-export) | × | × | × | ? | Studio → writePartXml · `ScoreView.cpp:434` | C uses the worker. Direct Python CLI call unverified. Plain fingerings and string/fret replayed. |
| [Score recognition · PDF / PNG → OSTF](../sdk/features/maturity.md#scope-recognition) | × | × | × | × | Audiveris → MXL → MusicXML | Studio requires Audiveris and exactly one MXL. The SDK example starts from reviewed recognition results. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.md#recognition) No SDK CLI call found |
| [Score PDF export · OSTF → PDF](../sdk/features/maturity.md#scope-pdf-export) | × | × | × | ● | C · SDK → score-pdf@1 | One part with ReportLab 4.4.9 or 4.4.10. Optical recognition is separate. 7fbdaec isolated script and C++20 matched the second adopted part. No GUI wiring verified. 16 bars, one page with fingerings, strings and frets. Six strings, capo 2, 16 bars on two pages. C4/E4/G4 · TAB · [check_adopted_tab_chords.py](../examples/sdk/conversion-host/check_adopted_tab_chords.py) [Two voices, 16 bars and 62 columns with TAB.](../examples/sdk/score-pdf/README.md#two-voices) Two lyric lines and three bass ties. [9 chord ties, 3 lyrics.](../examples/sdk/score-pdf/README.md#paired-chords) 9 chord fingerings and 9 syllables. [8 bars, 20 cross heads.](../examples/sdk/conversion-host/README.md#percussion-print) [16 displaced heads and 16 double beams.](../examples/sdk/conversion-host/README.md#kit-sixteenths) [32 beamed chords, 8 hooks.](../examples/sdk/conversion-host/README.md#kit-mixed-beams) |
| [Scanner and DAW integration](../sdk/features/maturity.md#scope-recognition-verification) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Vocal project exchange · SVP](../sdk/features/maturity.md#scope-exchange-svp) | × | × | × | ● | C · SVP 113 / 100 · voices-v1 / trackIds | 100 export only. Track export requires LibreSVIP. Vendor editors unverified. Native export at ad382e1 matched two lyric mappings across three part selections. Temporary host test for activeLyrics. Normal save unchanged. Temporary host b12365a saved two comps from Core 6.0 and OSTFP 1.2/2.0. Native lead and all-parts exports matched. Normal save unchanged. Temporary host b12365a verified two visits, 16 notes from Core 6.0 and OSTFP 2.0, four from 1.2 with alternating comps. Normal save unchanged. 00ecea0 native writer matched at 513 and 8192 lanes. Temporary host and C++20 round trips checked. GUI and macOS unverified. Native writer matched 1100 and 8192 lanes with reversed voice order. Core 6 and OSTFP 2.0 exports and all lane IDs matched. Lead and added chorus with Japanese track name reopened. GUI selection untested. [One tick of overlap at 960 PPQ produces two lanes.](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [Two voices share one note, with optional omission of an unassigned note.](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64, Core 5.2 and OSTFP 1.2 through native readers and writers, 16 cases per format including live names. GUI and macOS untested.](../examples/sdk/conversion-host/README.md#vocal-package) [Declared lyric order across disabled clips.](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [Unscoped lyrics across triggers, six Windows x64 native writer comparisons per format including shared lead/chorus. No GUI or macOS test.](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [Local −480, song 0 and 120 ticks.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, missing duration and held notes. GUI and macOS unverified.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, two comp choices with ordinary and authored tails. No GUI or macOS check.](../examples/sdk/conversion-host/README.md#score-comps) |
| [Vocal project exchange · VSQX](../sdk/features/maturity.md#scope-exchange-vsqx) | ? | × | ? | ● | C · VSQX 4 · voices-v1 / trackIds | Track export requires LibreSVIP. Vendor editors unverified. Native export at ad382e1 matched two lyric mappings across three part selections. Temporary host test for activeLyrics. Normal save unchanged. Temporary host b12365a saved two comps from Core 6.0 and OSTFP 1.2/2.0. Native lead and all-parts exports matched. Normal save unchanged. Temporary host b12365a verified two visits, 16 notes from Core 6.0 and OSTFP 2.0, four from 1.2 with alternating comps. Normal save unchanged. 00ecea0 native writer matched at 16 lanes. SDK refused 17. GUI and macOS unverified. Lead and added chorus with Japanese track name reopened. GUI selection untested. [One tick of overlap at 960 PPQ produces two lanes.](../examples/sdk/conversion-host/README.md#vocal-source-overlap) [Two voices share one note, with optional omission of an unassigned note.](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64, Core 5.2 and OSTFP 1.2 through native readers and writers, 16 cases per format including live names. GUI and macOS untested.](../examples/sdk/conversion-host/README.md#vocal-package) [Declared lyric order across disabled clips.](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [Unscoped lyrics across triggers, six Windows x64 native writer comparisons per format including shared lead/chorus. No GUI or macOS test.](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [Local −480, song 0 and 120 ticks.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, missing duration and held notes. GUI and macOS unverified.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, two comp choices with ordinary and authored tails. No GUI or macOS check.](../examples/sdk/conversion-host/README.md#score-comps) |
| [Vocal project exchange · VPR](../sdk/features/maturity.md#scope-exchange-vpr) | ? | ? | ? | ? | SDK CLI · LibreSVIP | Separate CLI only. Worker v1 excludes this format. |
| [Vocal project exchange · USTX](../sdk/features/maturity.md#scope-exchange-ustx) | ? | × | ? | ● | C · USTX 0.6 · voices-v1 / trackIds | Track export requires LibreSVIP. Vendor editors unverified. Native export at ad382e1 matched two lyric mappings across three part selections. Temporary host test for activeLyrics. Normal save unchanged. Temporary host b12365a saved two comps from Core 6.0 and OSTFP 1.2/2.0. Native lead and all-parts exports matched. Normal save unchanged. Temporary host b12365a verified two visits, 16 notes from Core 6.0 and OSTFP 2.0, four from 1.2 with alternating comps. Normal save unchanged. 00ecea0 native writer matched at 513 and 8192 lanes. Temporary host and C++20 round trips checked. GUI and macOS unverified. Native writer matched 1100 and 8192 lanes with reversed voice order. Core 6 and OSTFP 2.0 exports and all lane IDs matched. Lead and added chorus with Japanese track name reopened. GUI selection untested. [One tick of overlap at 960 PPQ produces two lanes.](../examples/sdk/conversion-host/README.md#vocal-source-overlap) USTX spacing verified with compact host JSON. [Two voices share one note, with optional omission of an unassigned note.](../examples/sdk/conversion-host/README.md#shared-vocal-notes) [Windows x64, Core 5.2 and OSTFP 1.2 through native readers and writers, 16 cases per format including live names. GUI and macOS untested.](../examples/sdk/conversion-host/README.md#vocal-package) [Declared lyric order across disabled clips.](../examples/sdk/conversion-host/README.md#disabled-clip-lyrics) [Unscoped lyrics across triggers, six Windows x64 native writer comparisons per format including shared lead/chorus. No GUI or macOS test.](../examples/sdk/conversion-host/README.md#fixed-trigger-lyrics) [Local −480, song 0 and 120 ticks.](../examples/sdk/conversion-host/README.md#clip-preroll) [Windows x64, missing duration and held notes. GUI and macOS unverified.](../examples/sdk/conversion-host/README.md#score-extent) [Windows x64, two comp choices with ordinary and authored tails. No GUI or macOS check.](../examples/sdk/conversion-host/README.md#score-comps) |
| [VSQ / UST](../sdk/features/maturity.md#scope-legacy-vocal-files) | ? | ? | ? | ? | SDK CLI · LibreSVIP | Separate CLI only. Worker v1 excludes this format. |
| [Playback in vocal editors](../sdk/features/maturity.md#scope-vocal-editor-check) | ? | ? | ? | ? | Unverified | No Studio call documented |

Additional test inputs for 15 routes. The diagnostic changed only the test in memory. Use the existing musicxml-playback choir input, the host MXL example and these fixtures.

| # | Input → Output | [SDK](../examples/sdk/conversion-host/README.md#format-kinds) |
|---|---|---|
| 4 | SMF 0/1 → OSTFP 1.2/2.0 | [check_midi_project.py](../examples/sdk/conversion-host/check_midi_project.py) · `fixture(fmt)`, `request(fmt, target)` |
| 4 | MusicXML/MXL → OSTFP 1.2/2.0 | [check_notation_project.py](../examples/sdk/conversion-host/check_notation_project.py) · `projectId` |
| 2 | DAWproject → OSTFP 1.2/2.0 | [check_production_daw.py](../examples/sdk/conversion-host/check_production_daw.py) · `local_clip_clock_fixture(content=("beats","seconds"), inherited=True, inline=True)`, `production-daw-v1`, 960 PPQ, `resolveNotes`, `resolveClipTiming`, `preserveEmptyClips` |
| 2 | OSTFP 1.2 / Core 5.2 → DAWproject | `production-daw-v1` / `score-daw-v1` |
| 2 | OSTFP 1.2 → MusicXML/MXL | `notation-project-v1` |
| 1 | OSTFP 1.2 → PDF | [check_adopted_part.py](../examples/sdk/conversion-host/check_adopted_part.py) · `adoptedPart=choice(embedded)` |


<a id="dawproject-tests"></a>
### DAWproject integration tests

**Windows x64 · d14e19e1 · OSTFP 1.2 → DAWproject 1.0 → OSTFP 2.0**

Edited the first pitch from 60 to 61 in a note-only 1.2 package using native code. After native save and SDK conversion via DAWproject to 2.0, the edit, three other notes, six pan points, levels and mute matched. A recording-only native 1.2 save retained both regions and the shared WAV. GUI, macOS arm64 and external DAW playback unverified.

Separate SDK copy. Default writers unchanged. External DAW playback unverified. Windows x64 · c18a4dd6 headless host with a temporary SDK build. Nested notes and warped loops matched native timing. Empty tail reimported. Six audio regions matched native offsets and fades at 120/90 BPM on both routes. Native reopens matched both tracks, pitches and gates for nested lanes (6 notes) and direct notes (7 total). 9db97165 headless host, temporary SDK. Native resave preserved 8 held and 11 linear pan points via JSON and ZIP. 81ffa203 headless host, temporary SDK ZIP. All samples matched after native resave of 8 PCM24 volume prints. Native import skips editable volume automation. Temporary score-daw-v1 on 81ffa203 matched 960 PPQ, two tracks, four clips, tempo and meter changes, sections, tail and release velocities after native resave. Temporary bundle on 81ffa203. Three tracks and two crops via OSTFP matched after native resave including WAV bytes, fades, levels and pan. Region names changed. A temporary test copy with two extra cases saved 89 routes. Native reader opened 1.2 for editing with three tracks and two regions. 2.0 opened in overview. Temporary bundle on d14e19e1 with three additional save cases covered 90 routes. Native 1.2 edit and resave retained the pitch edit 60→61, six pan points, WAV and two regions through DAWproject. Ordinary file actions still use native code. Temporary bundle on d14e19e1 rechecked 90 routes. SDK retained muted −3 dB bus, −7 dB return and two sends after native 1.2 note edit. Native DAWproject resave dropped buses and sends. Temporary host at d14e19e1 passed 90 routes. Both pitch policies matched native export within one PCM24 unit over 26,400 samples each with a local Stretch build. Normal save unchanged. Muted edited regions printed as silence in native export. SDK mute is reversible. Do not auto-switch for redaction. `silenceMutedPrints` Opt-in silence matched native export for 26,400 samples per pitch mode. Shared WAV and unprinted clips can remain. No redaction guarantee. Audio-only: 1 track, 2 regions, no notes. Native DAWproject resave preserved WAV, pan, clock and tail through tick 7680. Editable 1.2 opened. Temporary host, 90 routes. Normal save unchanged. With allowNoteOnly, native DAWproject resave retained 4 notes, 2 pan curves, levels and mute. Editable 1.2 opened. Temporary host d14e19e1, 90 routes. Normal save unchanged.

<a id="ostfp"></a><a id="area-files"></a>
## Scores and projects

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Score and project I/O](../sdk/features/maturity.md#scope-score-io) | ● | ● | ● | ● | Open a score or package · inspect versions and overview [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · A `README.md:42` · B README.md:30–31 | Opening does not guarantee editing all fields. |
| ↳ Local asset | ? | ● | ● | ● | Check a user-selected local asset without fetching its URI A `README.md:5`<br>Check local file → compare selected bytes. No identity confirmation without a hash. · B `SdkScoreOverview.cpp:659` | Limited to the stated operation |
| ↳ Retained WAV | ? | ● | ? | ● | Save a verified retained WAV alternative A `HANDOFF.md:25` | Limited to the stated operation |
| ↳ Checkpoint | ? | ● | ● | ● | Recover a checkpoint of a candidate project A `README.md:39` · B README.md:28 | Limited to the stated operation |
| ↳ Interchange | ? | ? | ● | ● | Retained original → recover verified Interchange bytes from OSTFP 1.4 without opening a URI · B `sdk_writer.py:661` | Limited to the stated operation |
| ↳ OSTFP 1.4 | ? | ? | ● | ● | OSTFP 1.4 → validation findings, no automatic repair · B `sdk_writer.py:231` | Limited to the stated operation |
| ↳ OSTFP 2.0 | ? | ? | ● | ● | OSTFP 2.0 → six separate readiness checks, advisory only · B `sdk_writer.py:293` | Limited to the stated operation |
| [Duplicate Manifest binding diagnostic](../sdk/features/maturity.md#scope-manifest-duplicate-diagnostic) | ? | ? | ? | ? | Inspect rejected manifests without opening the project A `HANDOFF.md:19` | Manifest diagnostics only. Duplicate-specific UI unverified. |
| [Package C · preflight](../sdk/features/maturity.md#scope-native-package) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Package C · extended report](../sdk/features/maturity.md#scope-package-report) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [OSTFP reader · C++](../sdk/features/maturity.md#scope-native-package-languages) | ● | ● | ● | ● | Extract the original score bytes [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · A `README.md:43`<br>Extract an embedded WAV by its manifest entry [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · A `README.md:46` · B README.md:32,35 | C++ · ZIP32 |
| [Rust · OSTFP reader](../sdk/features/maturity.md#scope-rust) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Rust · binary compatibility via Package C](../sdk/features/maturity.md#scope-rust-package-c-binary) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Rust crate · compiler ABI](../sdk/features/maturity.md#scope-rust-abi) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Rust-built library · replaceable Score reader](../sdk/features/maturity.md#scope-rust-score-c-abi) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [OSTF Lite](../sdk/features/maturity.md#scope-lite) | ? | ● | ● | ● | Expand Lite and review conversion from Core A `README.md:29`<br>Core or OSTFP → review losses or refusal before saving a Lite copy · B `sdk_writer.py:454` | Review losses before saving |
| [Lite note windows](../sdk/features/maturity.md#scope-lite-window) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Plug-in state in OSTFP](../sdk/features/maturity.md#scope-plugin-state) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Restore preflight](../sdk/features/maturity.md#scope-restore) | ? | ◐ | ? | ◐ | Assess device and preset recall · application and playback unverified A `SDK_REPLACEMENT_AUDIT.md:23` | Device application and playback unverified |
| [Applying plug-in state](../sdk/features/maturity.md#scope-restore-host) | — | — | — | — | Studio handles this step | Responsibility of the host |
| [PCM audit](../sdk/features/maturity.md#scope-pcm) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [PCM audit · perceived quality](../sdk/features/maturity.md#scope-pcm-quality) | — | — | — | — | SDK | Outside the SDK contract |
| [External MIDI input](../sdk/features/maturity.md#scope-midi-device) | ? | ? | ? | ? | Unverified | No Studio call documented |

<a id="score"></a><a id="area-midi-editing"></a>
## Piano roll and MIDI editing

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Note velocity editing](../sdk/features/maturity.md#scope-tool-velocity) | ● | ● | ● | ● | Validate velocity proposals for selected notes [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` · B README.md:46 | VST3 · Limited to the stated operation |
| [Note splitting](../sdk/features/maturity.md#scope-tool-split) | ● | ● | ● | ● | Validate Note Split proposals and use Studio Undo [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` · B README.md:43 | VST3 · Limited to the stated operation |
| [Piano roll note ranges](../sdk/features/maturity.md#scope-piano-roll-note-read) | ◐ | ◐ | ● | ● | Inspect clips, notes and frame positions [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · A `README.md:56`<br>Inspect range → source or performance intervals in Core 5.4 / 6.0. Note, MIDI, lyric and phoneme queries require 6.0. · B `sdk_writer.py:207` | Window query verified in B only |
| [Note placement in an empty clip](../sdk/features/maturity.md#scope-piano-roll-note-place) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Control Change (CC)](../sdk/features/maturity.md#scope-midi-edit-cc) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Program Change (PC)](../sdk/features/maturity.md#scope-midi-edit-pc) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Pitch bend](../sdk/features/maturity.md#scope-midi-edit-bend) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Channel aftertouch](../sdk/features/maturity.md#scope-midi-edit-channel-pressure) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Polyphonic aftertouch](../sdk/features/maturity.md#scope-midi-edit-poly-pressure) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Move, resize and delete notes](../sdk/features/maturity.md#scope-piano-roll-general-edit) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |
| [Piano-roll and MIDI Tools proposals](../sdk/features/maturity.md#scope-midi-tool-value-transport) | ? | ? | ? | ? | To check · Studio → SDK → MIDI | No Studio call documented |

<a id="area-notation"></a>
## Notation and editing

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Chord and scale analysis](../sdk/features/maturity.md#scope-theory) | ? | ? | ? | ● | C · Fit · SDK scale plan · `tests/sdk_conversion.py` | Node 24.24.0. Read-only Core 6 / OSTFP 2 report. Clip Choices excluded. |
| [Score layout](../sdk/features/maturity.md#scope-layout) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Single-voice notation](../sdk/features/maturity.md#scope-melody) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Extended notation](../sdk/features/maturity.md#scope-notation-options) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Piano staff, beam and rest editing](../sdk/features/maturity.md#scope-piano-staff) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Grouped meter](../sdk/features/maturity.md#scope-meter) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Multi-measure rests](../sdk/features/maturity.md#scope-notation) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Rest grouping suggestions](../sdk/features/maturity.md#scope-rest-hints) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Note and chord editing](../sdk/features/maturity.md#scope-chords) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Phrase editing](../sdk/features/maturity.md#scope-phrase) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| ↳ Clip copy | ? | ● | ● | ● | Make a phrase copy from selected clips A `HANDOFF.md:77` · B README.md:21 | Limited to the stated operation |
| [Rhythm quantization](../sdk/features/maturity.md#scope-quantize) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Score playback tracking](../sdk/features/maturity.md#scope-playback) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [DAW playhead display](../sdk/features/maturity.md#scope-playback-verification) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-arrangement"></a>
## Music generation by part

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Four-bar chord progression](../sdk/features/maturity.md#scope-gen-chords) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Cadence and alternatives](../sdk/features/maturity.md#scope-gen-ending) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Single-bar melody](../sdk/features/maturity.md#scope-gen-lead) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Root and fifth bass line](../sdk/features/maturity.md#scope-gen-bass) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Kick, snare and hi-hat](../sdk/features/maturity.md#scope-gen-drums) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Three parts in one bar](../sdk/features/maturity.md#scope-gen-phrase) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-composition"></a>
## Multi-bar arrangements

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Two-bar phrase](../sdk/features/maturity.md#scope-gen-two) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Four-bar trio with chords](../sdk/features/maturity.md#scope-gen-four) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Four bars after an intro](../sdk/features/maturity.md#scope-gen-intro) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Section and track layout](../sdk/features/maturity.md#scope-gen-layout) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Motif repetition and variation](../sdk/features/maturity.md#scope-gen-motif) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Rests, offbeats and note lengths](../sdk/features/maturity.md#scope-gen-gates) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Changing meter and chords within a bar](../sdk/features/maturity.md#scope-gen-groups) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Swing and drum fills](../sdk/features/maturity.md#scope-groove) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-regeneration"></a>
## Selective regeneration

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Fill gaps around a retained note](../sdk/features/maturity.md#scope-gen-infill) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Melody and bass around held notes](../sdk/features/maturity.md#scope-gen-duet) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [Rewrite the bridge melody](../sdk/features/maturity.md#scope-gen-bridge) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |
| [New bass under a saved melody](../sdk/features/maturity.md#scope-gen-retry) | ? | ? | ? | ? | To check · Studio → SDK → Core | No Studio call documented |

<a id="area-generation-review"></a>
## Review, audition and adoption

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Compare and apply two arrangements](../sdk/features/maturity.md#scope-arrangement) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Audition a generated passage](../sdk/features/maturity.md#scope-gen-audition) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Complete song from a text prompt](../sdk/features/maturity.md#scope-gen-full-song) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Compare an earlier take](../sdk/features/maturity.md#scope-gen-recall) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Generation candidate diagnostics](../sdk/features/maturity.md#scope-validation) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Candidate adoption](../sdk/features/maturity.md#scope-adoption) | — | — | — | — | Studio handles this step | Responsibility of the host |
| [Live AI and DAW connection](../sdk/features/maturity.md#scope-arrangement-verification) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |
| [Accompaniment in a DAW](../sdk/features/maturity.md#scope-groove-verification) | ? | ? | ? | ? | To check · Studio → SDK → Apply / Undo | No Studio call documented |

<a id="studio-b"></a><a id="area-transport"></a>
## Playback, tempo and meter

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Play, stop, seek and loop (frame control)](../sdk/features/maturity.md#scope-transport-frame-control) | ? | ? | ? | ? | Unverified | No Studio call documented |
| ↳ MIDI entry | ? | ● | ● | ● | Inspect MIDI entry state for a Visit · arbitrary seeks unverified A `README.md:35` · B README.md:24 | Limited to the stated operation |
| [Device playback and seek restoration](../sdk/features/maturity.md#scope-transport-device-playback) | — | — | — | — | Studio handles this step · B README.md:50 | Inspect MIDI entry state for a Visit · arbitrary seeks unverified A `README.md:35` |
| [Core tempo and meter maps](../sdk/features/maturity.md#scope-core-tempo-meter-map) | ? | ● | ● | ● | A `sdk_writer.py:1791` · 90.125 BPM · 5/8<br>Tempo and meter → exact BPM and beat groups · B `sdk_writer.py:277` | Saved map only |
| ↳ Frame → Tick | ? | ? | ● | ● | Playback frame → exact source tick for the current repeat · B `sdk_writer.py:123` | Limited to the stated operation |
| [Local capability discovery](../sdk/features/maturity.md#scope-external-session) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Global lane audition routing](../sdk/features/maturity.md#scope-global-lane-audition-routes) | ? | ? | ? | ? | Reference example | Studio use unverified |

<a id="dsp"></a><a id="area-sound"></a>
## Instruments and DSP

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Keys · block synthesis](../sdk/features/maturity.md#scope-keys) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [OSTF Synth · CLAP instrument](../sdk/features/maturity.md#scope-instrument-clap) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Keys · real-time deadlines](../sdk/features/maturity.md#scope-keys-deadline) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Sine synthesizer](../sdk/features/maturity.md#scope-sine) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Offline serial DSP](../sdk/features/maturity.md#scope-serial) | ? | ● | ? | ● | Render a saved serial graph to WAV offline with Python A `sdk_writer.py:361` | Offline WAV only |
| [Portable DSP · C ABI](../sdk/features/maturity.md#scope-native-dsp) | ? | ? | ? | ? | Related · A `SDK_REPLACEMENT_AUDIT.md:65` | Process audio blocks through the Portable DSP C ABI |
| [DSP · real-time playback](../sdk/features/maturity.md#scope-dsp-realtime) | × | × | × | × | Process live effects and meters in Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Separate Studio implementation |
| [Portable DSP block processing](../sdk/features/maturity.md#scope-dsp) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Filters and EQ](../sdk/features/maturity.md#scope-filters) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Dynamics](../sdk/features/maturity.md#scope-dynamics) | ? | ◐ | ? | ◐ | Compress offline with a separate detector WAV A `HANDOFF.md:59` | Sidechain only |
| [Stereo delay](../sdk/features/maturity.md#scope-delay) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Offline reverb](../sdk/features/maturity.md#scope-reverb) | × | × | × | × | Live reverb · SDK room and plate plans use a different path [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · A `SDK_REPLACEMENT_AUDIT.md:25` | Separate Studio implementation |
| [Loudness and spectrum](../sdk/features/maturity.md#scope-meters) | × | × | × | × | Process live effects and meters in Studio [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · A `README.md:64` · B README.md:50 | Separate Studio implementation |
| [Multichannel audio input](../sdk/features/maturity.md#scope-audio-device) | ? | ? | ? | ? | Unverified | No Studio call documented |

<a id="pitch"></a><a id="area-pitch"></a>
## Pitch and audio editing

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Offline pitch processing](../sdk/features/maturity.md#scope-pitch) | ? | ? | ● | ● | B · Single note → separate WAV<br>Windows x64 record at 16/44.1/48 kHz. Exact PCM match and median pitch difference within 1e-8 Hz. No listening or GUI test. `HANDOFF.md` · `tests/sdk_pitch.py` | Requires continuous voicing · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34` |
| ↳ AudioPitchWarp | × | × | × | × | Change pitch with AudioPitchWarp · offline-pitch-v1 unconfirmed [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · A `AudioPitchWarp.cpp:8` | Separate Studio implementation |
| [Audio range editing](../sdk/features/maturity.md#scope-audio-editing) | ? | ? | ? | ? | B · SDK pitch | Export does not apply an edit to the original clip. |
| [Audio warp rendering](../sdk/features/maturity.md#scope-warp-render) | × | × | × | ◐ | C · renderClips · `tests/sdk_clip_stretch.py` | DAWproject export only. Missing clip_stretch blocks pitch preservation. Live warp unverified. |
| [Pitch curve trim and extension](../sdk/features/maturity.md#scope-curve) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Pitch audition](../sdk/features/maturity.md#scope-audition) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Pitch listening assessment](../sdk/features/maturity.md#scope-audition-verification) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Audio clip crop and move](../sdk/features/maturity.md#scope-native-audio-region-edit) | ? | ? | ● | ● | Move region → change start tick in a copy · B `sdk_writer.py:61`<br>Trim region → set first frame and length in a copy · B `sdk_writer.py:63` | Copy only. Unsupported media or device dependencies can block edits. |
| ↳ WAV frame | ? | ? | ● | ● | Region ID and tick → source WAV frame (native or fit). A position alone does not prove audibility. · B `sdk_writer.py:143` | Limited to the stated operation |
| [Audio Comp selection for one Visit](../sdk/features/maturity.md#scope-audio-visit-comp-selection) | ? | ? | ● | ● | One repeat → choose a Comp, silence or restore the default in a copy · B `sdk_writer.py:68`<br>Review saved audio → check repeat overrides and sidechain routing · B `sdk_writer.py:785` | Limited to the stated operation |

<a id="singing"></a><a id="studio-voice"></a><a id="area-voice"></a>
## Singing, pronunciation and casting

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [IPA to WAV preview](../sdk/features/maturity.md#scope-singing) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Studio plays prepared PCM. Direct WAV preview unverified. |
| ↳ MIDI Singer | × | × | × | × | Synthesize vocals with Studio’s Singer [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · A `Singer.cpp:17` | Separate Studio implementation · B `docs/SDK_SINGER.md` |
| ↳ SDK render | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 | Timed phonemes and Python required. One voice per instance. |
| [Two-part Japanese phrase](../sdk/features/maturity.md#scope-singing-phrase) | ? | ? | ? | ? | B · mixed.ostf | Two separate voices do not verify this example. |
| [Manual IPA in five languages](../sdk/features/maturity.md#scope-singing-ipa-languages) | ? | ? | ? | ? | B · mixed.ostf | Two separate voices do not verify this example. |
| [Automatic pronunciation from lyrics](../sdk/features/maturity.md#scope-singing-auto-pronunciation) | ? | ? | ? | ? | B · render_voice.py | Timed phonemes required. Automatic pronunciation unverified. |
| [Singer and voice font per part](../sdk/features/maturity.md#scope-voice-binding) | ? | ? | ◐ | ◐ | B · voice.lead / extended · voice.lower / compact-wide · `docs/SDK_SINGER.md` | One voice per instance. Two voices tested separately. |
| [Vocal MIDI exchange](../sdk/features/maturity.md#scope-vocal-midi) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Play IPA syllables in C++](../sdk/features/maturity.md#scope-native-vowels) | ? | ? | ? | ? | Reference example | Studio use unverified |

<a id="area-voice-expression"></a>
## Vocal expression and listening tests

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Pitch transitions between notes](../sdk/features/maturity.md#scope-singing-pitch) | ? | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Vibrato over a sustained vowel](../sdk/features/maturity.md#scope-singing-vibrato) | ? | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Endings before a rest](../sdk/features/maturity.md#scope-singing-release) | ? | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Overlapping sibilants in a duet](../sdk/features/maturity.md#scope-singing-deess) | ? | ? | ? | ? | To check · Studio → render_voice.py | No Studio call documented |
| [Lyric clarity and naturalness](../sdk/features/maturity.md#scope-singing-quality) | ? | ? | ? | ? | B · PCM | Matching samples do not establish intelligibility. |

<a id="area-voice-host"></a>
## Singing hosts, playback and resynthesis

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Internal Python singing engine](../sdk/features/maturity.md#scope-singing-internal) | ? | ? | ◐ | ◐ | B · Formant Singer VST3 → SDK render → OSTFPCM1 · render_voice.py | B invokes the offline worker. Internal API is not called directly. |
| [External singing engines](../sdk/features/maturity.md#scope-singing-host) | ? | ? | ● | ● | B · Formant Singer VST3 → SDK render → OSTFPCM1 · `src/plugins/instruments/SdkSinger.h:94` | Rendering requires Python and the full SDK worker with its assets. The embedded ZIP alone lacks them. `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94` |
| [Vocal playback from OSTFP](../sdk/features/maturity.md#scope-voice-archive) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Play a range of saved vocals](../sdk/features/maturity.md#scope-singing-stored-range) | ? | ? | ◐ | ◐ | B · OSTFPCM1 · `docs/SDK_SINGER.md` | Absolute playback and seek tested. Range API unverified. |
| [Hybrid vocal playback](../sdk/features/maturity.md#scope-hybrid) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Selective vocal resynthesis](../sdk/features/maturity.md#scope-refresh-host) | ? | ? | ? | ? | B · SDK render · `docs/SDK_SINGER.md` | Notes or tempo changes require another render. Partial refresh unverified. |
| [Incremental stem delivery](../sdk/features/maturity.md#scope-stem-session) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Vocal stem exchange](../sdk/features/maturity.md#scope-vocals) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [DAW, plug-in and real-time playback](../sdk/features/maturity.md#scope-singing-host-verification) | ? | ? | ◐ | ◐ | B · VST3 → PreviewTransport → Master<br>Windows x64, Python 3.12.16. Two voices tested separately matched both reference files byte for byte. After VST3 state restore and seeking, both master channels matched within 1e-7 at 44.1/48/96 kHz. No device or deadline test. `docs/SDK_SINGER.md` · `src/app/Main.cpp:276` | Offline verification only. Physical output and deadlines unverified. |

<a id="area-analysis"></a>
## Audio analysis, speech and lyrics

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Attack markers from level changes](../sdk/features/maturity.md#scope-onset-level) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Onset timing by instrument](../sdk/features/maturity.md#scope-onsets) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Repeated notes and lingering sound](../sdk/features/maturity.md#scope-onset-repeat) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Tempo from attack spacing](../sdk/features/maturity.md#scope-analysis-tempo) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Single-note pitch and periodicity](../sdk/features/maturity.md#scope-analysis-tone) | × | × | ◐ | ◐ | Analyse pitch with the Studio detector [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · A `AudioPitchAnalysis.h:10` · B `SdkPitch.cpp:28` | B measures one sustained note for export only. |
| [Review layer for edit candidates](../sdk/features/maturity.md#scope-analysis-guide) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Continuous analysis across blocks](../sdk/features/maturity.md#scope-analysis-blocks) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Speech to text from WAV](../sdk/features/maturity.md#scope-speech-text) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Find words in the recording](../sdk/features/maturity.md#scope-speech-words) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Extract lyrics from singing](../sdk/features/maturity.md#scope-singing-transcription) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Align supplied lyrics to audio](../sdk/features/maturity.md#scope-lyrics-align) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Export timed text to LRC](../sdk/features/maturity.md#scope-lyrics-lrc) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [External analysis requests](../sdk/features/maturity.md#scope-analysis-external) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |

<a id="area-noise"></a>
## Noise checks and reduction

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Frequency peaks and hum checks](../sdk/features/maturity.md#scope-spectrum-check) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Band power vs room tone](../sdk/features/maturity.md#scope-noise-profile) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Loudness before and after cleanup](../sdk/features/maturity.md#scope-loudness-check) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Stereo balance and mono compatibility](../sdk/features/maturity.md#scope-stereo-check) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Pitch errors in white noise](../sdk/features/maturity.md#scope-white-noise-pitch) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Pitch correction for correlated noise](../sdk/features/maturity.md#scope-correlated-noise-pitch) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |
| [Automatic noise reduction to audio](../sdk/features/maturity.md#scope-noise-reduction) | ? | ? | ? | ? | To check · Studio → SDK → PCM | No Studio call documented |

<a id="separation"></a><a id="area-separation"></a>
## Source separation and WAV export

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Sustained sounds and attacks (HPSS)](../sdk/features/maturity.md#scope-hpss) | ? | ? | ? | ? | Related · A `SDK_REPLACEMENT_AUDIT.md:28` | Separate harmonic and percussive components with HPSS |
| [Pitch-guided extraction and residual](../sdk/features/maturity.md#scope-guided) | ? | ? | ? | ? | Related · A `LocalStemAnalysis.h:8` | Extract a guided pitch with pitch-comb |
| [Refining an extraction guide](../sdk/features/maturity.md#scope-guide-refine) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Exporting estimates to WAV](../sdk/features/maturity.md#scope-separation-wav) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Planar clip separation](../sdk/features/maturity.md#scope-planar) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Block separation and session recall](../sdk/features/maturity.md#scope-separation-host) | ? | ? | ? | ? | To check · Studio → SDK | No Studio call documented |
| [Instrument stems](../sdk/features/maturity.md#scope-stems) | × | × | × | × | Instrument stems through Studio’s StemSeparator [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · A `StemSeparator.cpp:6` | SDK HPSS separates components, not instruments. |

<a id="tools"></a><a id="area-tools"></a>
## Tools discovery and negotiation

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Tools negotiation · TypeScript / JS](../sdk/features/maturity.md#scope-negotiation) | ● | ● | ● | ● | main README.md:18 · A README.md:61 · B README.md:47 · negotiateDraftTool | VST3 · Limited to the stated operation |
| [Tools negotiation · Python](../sdk/features/maturity.md#scope-python-tools) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [Plug-in discovery and loading](../sdk/features/maturity.md#scope-tools-runtime) | ● | ● | ● | ● | Discover VST3 tools and request edit proposals [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | VST3 · Limited to the stated operation |
| [Tool edit approval](../sdk/features/maturity.md#scope-tools-approval) | — | — | — | — | Studio handles this step | Validate velocity proposals for selected notes [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · A `README.md:60` |
| [Tool discovery and launch](../sdk/features/maturity.md#scope-tool-start) | ? | ? | ? | ? | Unverified | No Studio call documented |

<a id="area-score-tools"></a>
## Tools score edits and saving

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Scale additions](../sdk/features/maturity.md#scope-tool-scale) | ● | ● | ● | ● | Propose a scale addition for a bar · Studio handles replacement and deletion [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · A `README.md:63` · B README.md:49 | VST3 · Limited to the stated operation |
| [Apply, save and undo score changes](../sdk/features/maturity.md#scope-tool-save) | ◐ | ◐ | ◐ | ◐ | Validate Note Split proposals and use Studio Undo [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · A `README.md:57` | Undo for Note Split only. General save unverified. |
| [MIDI audition and take adoption](../sdk/features/maturity.md#scope-tool-take) | ? | ? | ? | ? | Unverified | No Studio call documented |
| ↳ Saved takes | ? | ● | ● | ● | Check saved takes and clip choices A `README.md:31` · B README.md:20 | Limited to the stated operation |

<a id="area-project-sync"></a>
## Tools project sync

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Project Sync · change notifications](../sdk/features/maturity.md#scope-sync-view) | ? | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Read permissions and background refresh](../sdk/features/maturity.md#scope-sync-grants) | ? | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Undo and delayed notifications](../sdk/features/maturity.md#scope-sync-undo) | ? | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Reopen and resolve conflicting saves](../sdk/features/maturity.md#scope-sync-save) | ? | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |
| [Independent DAW integration](../sdk/features/maturity.md#scope-sync-daw) | ? | ? | ? | ? | To check · Studio → Project Sync | No Studio call documented |

<a id="area-plugin-control"></a>
## Plug-in control from Tools

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Read plug-in parameters](../sdk/features/maturity.md#scope-param-list) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Live parameter changes](../sdk/features/maturity.md#scope-param-write) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Parameter change notifications](../sdk/features/maturity.md#scope-param-notify) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Block automation](../sdk/features/maturity.md#scope-param-block) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Saved automation points](../sdk/features/maturity.md#scope-param-points) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Independent plug-in instances](../sdk/features/maturity.md#scope-param-pair) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Save and restore plug-in state](../sdk/features/maturity.md#scope-param-state) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Global Mix batch edits](../sdk/features/maturity.md#scope-param-mix) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Inspect and reorder effects](../sdk/features/maturity.md#scope-chain-order) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Insert an effect](../sdk/features/maturity.md#scope-chain-add) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Remove an effect](../sdk/features/maturity.md#scope-chain-remove) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [Replace and recover effects](../sdk/features/maturity.md#scope-chain-replace) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |
| [External app control](../sdk/features/maturity.md#scope-tools-client) | ? | ? | ? | ? | To check · Studio → OSTF Tools → plug-in | No Studio call documented |

<a id="area-plugin-formats"></a>
## Host support by plug-in format

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [VST3 host](../sdk/features/maturity.md#scope-hosts) | ◐ | ◐ | ◐ | ◐ | Discover VST3 tools and request edit proposals [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · A `README.md:62` · B README.md:48 | Proposal path only, not every plug-in operation. |
| [CLAP host](../sdk/features/maturity.md#scope-clap) | ? | ? | ? | ? | Related · A `SdkToolProposals.cpp:23` | Receive proposals through CLAP or AUv3 |
| [AUv3 host](../sdk/features/maturity.md#scope-au) | ? | ? | ? | ? | Related · A `SdkToolProposals.cpp:23` | Receive proposals through CLAP or AUv3 |
| [AUv2 host](../sdk/features/maturity.md#scope-auv2) | ? | ? | ? | ? | Unverified | No Studio call documented |
| [AAX adapter](../sdk/features/maturity.md#scope-aax) | — | — | — | — | SDK | Outside the SDK contract |

<a id="area-network"></a>
## Network collaboration

● SDK connected · ◐ partial · × no SDK on this path · ? unverified · — outside SDK scope

| Feature | main | A | B | C | Studio path and evidence | Gap or constraint |
|---|:---:|:---:|:---:|:---:|---|---|
| [Project range transfer](../sdk/features/maturity.md#scope-exchange-ranges) | ? | ● | ● | ● | Exchange individual members through files · network delivery excluded A `README.md:25`<br>Project exchange → match responses to a checked request, recover a member from ranges · B `sdk_writer.py:605` | File exchange only. Network delivery unverified. |
| [Edit proposals and conflicts](../sdk/features/maturity.md#scope-exchange-review) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Recover an edit after disconnect](../sdk/features/maturity.md#scope-network-recovery) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Distributed Session 0.7 history](../sdk/features/maturity.md#scope-session-history) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Distributed Session 0.8 reading](../sdk/features/maturity.md#scope-session-read) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Participant access](../sdk/features/maturity.md#scope-network-access) | — | — | — | — | Studio handles this step | Responsibility of the host |
| [Two-device collaboration](../sdk/features/maturity.md#scope-network-devices) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Synchronized remote playback](../sdk/features/maturity.md#scope-network-playback) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Resume an edit with mutual TLS](../sdk/features/maturity.md#scope-network-mtls) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Automatic HTTPS recovery](../sdk/features/maturity.md#scope-network-delivery) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Standalone review host and sender](../sdk/features/maturity.md#scope-network-standalone) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Check review progress](../sdk/features/maturity.md#scope-network-status) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
| [Pause participant access](../sdk/features/maturity.md#scope-network-suspend) | ? | ? | ? | ? | To check · Studio → Distributed Session | No Studio call documented |
