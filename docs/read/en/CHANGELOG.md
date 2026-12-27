<a id="changelog"></a>
# Change log

[![English](../../images/nav/lang-en.svg)](CHANGELOG.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/CHANGELOG.md) [![Español](../../images/nav/lang-es.svg)](../es/CHANGELOG.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/CHANGELOG.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../CHANGELOG.md)


[SDK 1.1.29](docs/releases/SDK-1.1.29.md) · OSTF 6.0.0

[SDK 1.1.28](docs/releases/SDK-1.1.28.md) · OSTF 6.0.0

[ostf_separation_planar_v1](sdk/source-separation/README.md#planar) · [2026.12.21-rc.4](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.4) · Windows x64, offline C host and dynamically loaded module with shared and static libraries. Mono/stereo HPSS and pitch-comb, progress and cancellation. No DAW or VST3 test.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.3 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.3) · In the Python --refine-harmonics example, false changes fell from 16 to zero across 64 synthetic mixtures lasting 80–200 ms. All 16 solo decay controls corrected ±25 cent offsets.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.2 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.2) · The Python --refine-harmonics example reduced false guide changes from 16 to 0 in 32 synthetic mixtures. Across four takes by another singer, target error fell in 7 of 8 detuned cases compared with the uncorrected guide.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [2026.12.21-rc.1 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.21-rc.1) · The Python example adds --refine-harmonics. Target error fell in all 24 detuned cases across four VocalSet vowels. Backing leakage increased by up to 2.49 dB.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.6 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.6) · The Python example steady-phase/3 accepts stable pitches with exponential decay. Corrections of a +25 cent offset on a synthetic 220 Hz tone rose from 6 to 12 of 12 cases. No false corrections occurred in 96 neighbor tests.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.5 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.5) · The Python example uses steady-phase/2 to reduce false corrections. With a 220 Hz target and a 218 or 222 Hz neighbor, changes to the correct guide fell from 30 to 0 across 48 cases.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [2026.12.20-rc.4 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.4) · Optional guide refinement in the Python example. For a 220 Hz tone with 277 Hz accompaniment, target error fell at ±25 and ±50 cents. The residual strike stayed at frame 72000 with 95.83% peak amplitude. Four VocalSet vowels at +25 cents were unchanged. No continuous tracking or instrument identification.

[Pitch-guided extraction](sdk/source-separation/README.md#pitch-guided) · [Source Separation 2026.12.20-rc.3 pre-release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/source-separation-v2026.12.20-rc.3). Three partitions matched in shared and static Windows x64 C hosts. Measured four VocalSet excerpts. Unison and harmonics pass. No instrument isolation, other OS or DAW qualification.

[Score layout 0.1.0-rc.1 preview](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/score-layout-v0.1.0-rc.1) · Windows 10.0.22621 · Python 3.12.14 · [3 + 5](../../releases/receipts/score-layout-v0.1.0-rc.1.json)

[SDK 1.1.27](docs/releases/SDK-1.1.27.md) · OSTF 6.0.0 · [sdk-v1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27) · [3c0c143b745a](../../releases/receipts/SDK-1.1.27.json) · [CI 28/28](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50569596968)


## SDK 1.1.26

Aligns OSTFP retained-audio and opaque binding diagnostics across SDK implementations. [Release notes](docs/releases/SDK-1.1.26.md)

## SDK 1.1.25

Improves OSTFP opening diagnostics and adds Notation previews and independent CLAP seek evidence. [Release notes](docs/releases/SDK-1.1.25.md)

## SDK 1.1.24

Adds reviewed OSTFP repacking and relocated-audio checks, two-host CLAP callback verification, and expanded Notation editing previews. [Release notes](docs/releases/SDK-1.1.24.md)

## SDK 1.1.23

Adds OSTFP recovery diagnostics and acceptance replay, Notation editing previews, and CLAP sidechain playback evidence. [Release notes](docs/releases/SDK-1.1.23.md)

## SDK 1.1.22

Adds OSTFP external asset verification and saved playback review examples, plus standalone Portable DSP effects and analysis previews. [Release notes](docs/releases/SDK-1.1.22.md)

## SDK 1.1.21

Adds independent OSTFP preset recall evidence, Windows wait diagnostics and standalone Portable DSP effects previews. [Release notes](docs/releases/SDK-1.1.21.md)

## SDK 1.1.20

Adds cross-platform required-preset recovery, real-host CLAP playback evidence and a standalone parametric EQ WAV example. [Release notes](docs/releases/SDK-1.1.20.md)

## SDK 1.1.19

Adds reviewed OSTFP native-state and retained audio delivery examples, ordered CLAP gain and preset checks, and a lower-cost quiet-signal path in the native compressor. [Release notes](docs/releases/SDK-1.1.19.md)

## SDK 1.1.18

Locates invalid external authorization, ID collisions and malformed hashes during OSTFP opening and verifies mixed asset recovery. [Release notes](docs/releases/SDK-1.1.18.md)

## SDK 1.1.17

The opening preview improves saved Comp diagnostics and verifies optional preset recovery across C, Python and JavaScript. [Release notes](docs/releases/SDK-1.1.17.md)

## SDK 1.1.16

Adds saved retained audio identities to the Package C opening preview and improves Converter output diagnostics. It also includes standalone melody editing and offline audio separation previews. [Candidate notes](docs/releases/SDK-1.1.16.md)

## SDK 1.1.15

Adds reviewed OSTFP opening through Package C and consistent opening diagnostics in C, Python and JavaScript. [Release notes](docs/releases/SDK-1.1.15.md)

## SDK 1.1.14

Adds reviewed retained audio and native-state delivery, a revision-guarded playback reference with Undo, and an independent DAW capture for Apply, reopen and Undo. [Release notes](docs/releases/SDK-1.1.14.md)

## SDK 1.1.13

Adds a reproducible two-host playback acceptance fixture for required OSTFP presets, a late-enable control, and scoped callback activity observations. [Release notes](docs/releases/SDK-1.1.13.md)

## SDK 1.1.12

Adds reference checks for OSTFP preset recovery and withdrawal, offline DSP preflight tied to reviewed media, and a detached acceptance bundle for two saved DAW sessions. [Release notes](docs/releases/SDK-1.1.12.md)

## SDK 1.1.11

Adds a reviewed OSTFP archive check, PCM-free offline DSP preflight for the script SDKs, and compressor configuration preflight for Portable DSP C ABI 1. [Release notes](docs/releases/SDK-1.1.11.md)

## SDK 1.1.10

Adds a verified Score overview across Package C, Python and JavaScript, with retained-render and instrument recall diagnostics. [Release notes](docs/releases/SDK-1.1.10.md).


## SDK 1.1.9

Refines OSTFP opening and retained-render diagnostics. Adds cross-host edit, reopen and Undo evidence to the distribution report. [Release notes](docs/releases/SDK-1.1.9.md).

## SDK 1.1.8

OSTFP opening reports carry declared versions and more precise recovery diagnostics. Independent hosts reproduce the saved WAV, and Portable DSP adds prepared stereo chain checks. [Release notes](docs/releases/SDK-1.1.8.md).

## SDK 1.1.7

The Package C preview keeps the verified Score overview available during external asset recovery and diagnoses stale companion Score and Production references. The independent JavaScript reference host verifies the reviewed preset and writes the same saved WAV as the Python host. [Release notes](docs/releases/SDK-1.1.7.md).

## SDK 1.1.6

The Package C opening preview reports OSTFP versions, archive identity, and acceptance by operation. Reference checks cover required and optional preset recovery, stale member hashes, invalid scores, and Production Session channel diagnostics. [Release notes](docs/releases/SDK-1.1.6.md).

## SDK 1.1.5

The JavaScript Tools host applies reviewed OSTFP velocity edits after asset recovery. Cross-host acceptance covers Save, Reopen and Undo. The instrument example checks audio after reopening, and rejected CLAP timing evidence is retained. [Release notes](docs/releases/SDK-1.1.5.md).

## SDK 1.1.4

The Tools preview can stage reviewed velocity edits after OSTFP asset recovery. The Python host demonstrates acceptance, save, reopen and Undo. Gain CLAP restores the host floating-point settings after processing subnormal samples. [Release notes](docs/releases/SDK-1.1.4.md).

## SDK 1.1.3

The Tools edit-scope readers accept authorized external asset snapshots for edition packages and report package and companion reviews after recovery.

The JavaScript and Python Tools reference hosts verify caller-selected files and report any remaining review before requesting a proposal.

## SDK 1.1.2

The retained-audio acceptance tool can replay a required-preset recovery against two recorded DAW sessions and report stale archive or receipt pins. [Release notes](docs/releases/SDK-1.1.2.md).

## SDK 1.1.1

The JavaScript and Python reference hosts can check a selected OSTFP again after a user supplies required external files. The recheck binds to the original archive hash and refreshes the decision for each operation. [Release notes](docs/releases/SDK-1.1.1.md).

## SDK 1.1.0

SDK 1.1.0 carries forward the stable operations and adds host adoption examples for capability checks, draft Tool transactions, saved asset and preset handoff, and Portable DSP comparison. [Release notes](docs/releases/SDK-1.1.0.md).

## SDK 1.0.0

SDK 1.0.0 defines a stable scope of nine operations for TypeScript, JavaScript and Python and adds finite MusicXML repeat import for supported OSTFP projects to TypeScript and JavaScript. See the [release notes](docs/releases/SDK-1.0.0.md).

## SDK 0.15.0

SDK 0.15.0 adds finite MusicXML repeat import to TypeScript and JavaScript and extends the independent Portable DSP WAV examples. See the [release notes](docs/releases/SDK-0.15.0.md).

## SDK 0.14.0

SDK 0.14.0 adds low- and high-shelf filter design and extends the distribution compatibility checks. See the [release notes](docs/releases/SDK-0.14.0.md).

## SDK 0.13.2

SDK 0.13.2 adds checks for TypeScript declarations, Python method defaults, and OSTF Tools transaction journals. See the [release notes](docs/releases/SDK-0.13.2.md).

## SDK 0.13.1

SDK 0.13.1 strengthens distribution and compatibility verification for the existing public interfaces. See the [release notes](docs/releases/SDK-0.13.1.md).

## SDK 0.13.0

The release scope covers functional API groups, scoped MusicXML import, Project Sync and editor transaction recovery, and Portable DSP interoperability checks. See the [SDK 0.13.0 release notes](docs/releases/SDK-0.13.0.md).

## Match an audio boundary to the tempo saved in the score

When aligning a waveform with the saved score, pass the original Core bytes to ostfElapsedSourceSampleFrames. At 480 ticks per quarter note, 120.1 BPM and 44,100 Hz, the first tick lasts exactly 55125/1201 sample frames. Rust returns the same fraction from elapsed_sample_frames. If your C++ editor has already changed the tempo in memory, use ostfElapsedSampleFrames on that overview to measure the edited value.

## Place a selection on the audio sample grid

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

## Save a Lite song as .ostfl

The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

[D6-112](spec/6.0/SPECIFICATION.md#lite-filename)

## Show the duration of a selection in a Rust editor

The example file has 960 ticks per quarter note. The first beat at 62.5 BPM lasts 0.96 seconds. The next beat at 125 BPM lasts 0.48 seconds. The Rust preview reports 1.44 seconds when you select both beats. The calculation follows source score ticks. A repeated passage in a performance plan has its own playback positions.

`elapsed_score_seconds(&score, start_tick, end_tick)`

Pass a parsed ScoreOverview and a start and end tick. A tempo change at the start applies immediately. A change at the end belongs to the following selection. An empty range yields zero. A nonempty range needs an active tempo at its start. Reversed ranges, invalid tempo maps and results outside finite floating-point seconds return diagnostics.

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs)

## Keep the source URI when the musician switches songs

In a JavaScript editor the musician can open another song while a Lite conversion is running. Its report keeps the input and output URIs supplied when that export started, including when the host exposes them through getters. Match the completed chart to the source fingerprint in that report.

## Choose an export by its input file

Before showing an export action, read the local SDK capability profile. Choose the Core offer for a standalone score and the OSTFP offer for a project. Both offers are bounded. Inspect the selected input and the converter report before treating a chart as shareable.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

## Keep the original song when a Lite export is refused

The JavaScript and Python bindings exported the four chords from a score stored under music/rehearsal.ostf, with a loss entry for each authorized omission. Tests rejected an unapproved language list, a different project ID and an extra companion. Each binding uses its own emitted bytes for the output fingerprint. The TypeScript declaration now exposes the completed report to consumers using strict type checking.

`0.12.0-dev.0` · `0.12.0.dev0`

When projection is refused, catch LiteCollapseError and read its report. The source identity covers the complete original Core, including fields the caller allowed the projection to omit. The losses identify remaining nonrepresentable content. No output artifact is declared. Invalid omission requests and byte or event limits retain their own diagnostics.

[Core → Lite](../../guides/en/score.md#lite-projection)

## SDK 0.11.0 release candidate

[SDK 0.11.0](docs/releases/SDK-0.11.0.md)

The result gives the maximum absolute or RMS error in normalized amplitude, the frame and channel counts, and the sample rate. Measurement consistency checks the value, unit and comparison domain of the recorded observation.

[PCM](../../guides/en/audio.md#pcm-depth) · [API](sdk/API_REFERENCE.md)

## SDK 0.10.0 release candidate

[SDK 0.10.0](docs/releases/SDK-0.10.0.md)

TypeScript/JavaScript and Python hosts can select the serial-dsp-tanh offer to process a mono or stereo signal. With drive, ceiling and mix set to one, a stereo frame of +1 and −1 yields approximately +0.761594 and −0.761594. The existing call and Portable DSP document formats are unchanged.

[PCM](../../guides/en/audio.md#soft-saturation) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## SDK 0.9.0 in development

The serial DSP renderer can apply a static hard clip to decoded audio. Existing gain and delay calls keep their signatures. Hosts can check the new offer before choosing this effect.

[SDK 0.9.0](docs/releases/SDK-0.9.0.md) · [PCM](../../guides/en/audio.md#hard-clip) · [API](sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph)

## SDK 0.8.0 in development

The development SDK reads MIDI events in a source-time window, checks a host-selected file against a Core resource ID, and migrates eligible standalone Core 5.4 scores to Core 6.0 with their supplied media. The score size limit applies to the input and final score. The migrated Daybreak score matches the distributed example byte for byte and keeps the original WAV. Existing applications can keep their calls and files.

[SDK 0.8.0](docs/releases/SDK-0.8.0.md) · [Core](sdk/API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [Core 5.4 → 6.0](sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [Efficient Exchange](../../guides/en/workshop.md#exchange)

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [API](sdk/API_REFERENCE.md#read-the-midi-messages-under-a-held-note)

## OSTF SDK 0.7.0

SDK 0.7.0 adds one phoneme query and one event type to both bindings. Existing calls and files need no migration. OSTF 6.0.0 and the C++ and Rust previews retain their published scope.

[Read the consonant before a note](docs/releases/SDK-0.7.0.md)

## OSTF SDK 0.6.0

SDK 0.6.0 adds one read operation and two result types to both bindings. Existing callers can keep their current calls. The published OSTF 6.0.0 fields and the C++ and Rust previews are unchanged.

[Read the lyrics for a selected vocal passage](docs/releases/SDK-0.6.0.md)

## SDK 0.5.0

The existing performance-window query in TypeScript/JavaScript and Python now follows fixed and silent per-track Visit Parts. Earlier callers keep the same six parameters and result type. Callers that treat a silent default as unsupported can now receive a successful empty list. Use the `core-visit-part-note-window` offer to detect this behavior. The public symbol set is unchanged. [Release notes](docs/releases/SDK-0.5.0.md)

## SDK 0.4.0

Added `readCoreVisitNoteWindow` / `read_core_visit_note_window` and the `CoreVisitNote` result type. Read repeated bars and Visit-specific materialized Comp notes on the performance clock. Existing Core and Lite source-window APIs keep their original behavior. Existing callers need no migration. No public API was removed or renamed. OSTF remains 6.0.0. [Release notes](docs/releases/SDK-0.4.0.md)

## SDK 0.3.0

Added bounded source-tick note selection across Core 6.0.0 tracks and active materialized Comps in JavaScript/TypeScript and Python. Added illustrated public API references for all five language views, with native preview scope. [Release notes](docs/releases/SDK-0.3.0.md)

## SDK 0.2.0 · 2026-11-30 (Japan)

- Read standalone Lite 1.0.0 melody notes overlapping a song-tick interval with `readLiteNoteWindow` or `read_lite_note_window`. The example and piano-roll diagram use the same two-bar input.
- OSTF 6.0.0 and all interchange schemas retain their published versions. [SDK release notes](docs/releases/SDK-0.2.0.md)

## OSTF 6.0.0 and SDK 0.1.0 · 2026-11-30 (Japan)

- Core 6.0.0 pairs with OSTFP Manifest 2.0.0. The edition incorporates the pinned 5.4.0 written release, documents 19 families and defines nine active companion combinations across six roles. The offline catalog contains 18 schemas and a field reference.
- The TypeScript and Python packages open standalone Scores and projects, retain original bytes, resolve declared assets, create Score-only projects and implement bounded edits, validation and migration. The operation reference and implementation profiles identify the supported scope. C++ and Rust have separate preview bindings.
- Generative Music 1.2.0 targets a history-free musical snapshot. Reproducibility 1.1.0 and Distributed Session 0.8 retain the inherited report, authority and event structures for new 6.0 data. Older observations and events retain their original subjects.
- Source archives include a pinned baseline, source commit, edition and independent SDK version, member list and checksums. The npm archive and Python wheel are available from the GitHub release. C++ and Rust ship as source previews.

[Download the release](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [Release notes](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)

[Specification](spec/6.0/SPECIFICATION.md) · [Supported SDK operations](sdk/API_REFERENCE.md) · [Migration and loss](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

## Development history

- Prepare and hash-match the local OSTF 5.4.0 reference tree.
- Add bounded Core 5.4.0 metadata/original-byte inspection, OSTFP local-prefix inspection, and Core preservation examples in both SDKs.
- Draft the validation and conversion result boundaries and record M1 implementation gaps.

- Add bounded OSTFP Manifest 1.4.0 inventory, verified member bytes by checksum, and local binding resolution in both SDKs.
- Add scoped Core song-reference validation and Score-only projection with a member omission list.
## Starter 0.1.0 — 2026-11-26

- Preserve the exact OSTF 5.4.0 release archive and record its source/member identities.
- Establish draft OSTF 6.0 scope, inheritance, architecture, migration and versioning decisions.
- Add concise Codex project instructions, Japanese start/resume prompts and a phased implementation plan.
- Add independently versioned TypeScript/Python development scaffolding for bounded byte identity and diagnostics.
- Map all 17 conceptual SDK operations to staged implementation work with explicit unsupported scope.
- Define gradual OSTF Studio integration, documentation maintenance and separate specification/SDK release reporting.
- Supply a local baseline extraction tool and a source-archive packaging tool.
- Record no SDK installation, build, typecheck, schema validation, tests, rendering, AI execution or remote publication during preparation.

This entry describes a development starter, not a completed OSTF 6.0 release.
