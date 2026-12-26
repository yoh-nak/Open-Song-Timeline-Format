# OSTF Studio SDK integration report

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK compatibility](../sdk/features/compatibility.md#integration)

2026-12-26 · Application report based on source and existing test records. It defines no OSTF conformance or release requirements. Machine-assisted text.

## Studio actions and SDK results

A and B are separate local branches using SDK 1.1.28. Only main is public here. The 34 operations compare main with A. B overlaps with A and is counted separately. Uncommitted edits excluded.

```mermaid
flowchart LR
    I0["main + A · Open OSTFP"] --> S0["SDK C++"] --> R0["Score and WAV"]
    I1["main + A · VST3 proposal"] --> S1["OSTF Tools"] --> R1["Check selection"]
    I2["A · MusicXML"] --> S2["SDK Python"] --> R2["Tempo and repeats in a copy"]
    I3["B · Audio region"] --> S3["SDK Python"] --> R3["Move or trim a copy"]
```

[↓ B · Timeline and project copies](#studio-b)

## Public main and development A

| Studio | SDK connected | Partial | Studio native | Unconfirmed |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| A · Local development | 21 | 1 | 7 | 5 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- A · Local development · `codex/sdk-1-compatibility` · `7b678ee39ebf838b144fe695a9d52867aa2bd90a` · SDK [1.1.28](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/79bc4952583accfb0d1d65a9db8c9f11f8637ecc)

The columns cover the same 34 operations. Only main has public Studio source links. Local file and line references describe an unpublished snapshot. A difference does not imply a release.

A also shows tempo and meter in OSTFP 2.0 readiness. The Windows x64 record covers 16 CTests, 90.125 BPM and grouped 5/8. This extra check is outside the 34 rows. · DEV `src/ui/sdk_writer.py:1791` · `HANDOFF.md:3`

## How to read the results

- **SDK connected**　The application uses the SDK or shared Tools contract for this operation.
- **Partial**　Only a named step is connected. Check the remaining steps separately.
- **Studio native**　Studio has its own implementation. Similar behavior alone does not establish an SDK call.
- **Unconfirmed**　No direct evidence for this route. This leaves support open.

Windows x64 records cover offline sidechain WAV and MusicXML copies. No new app or hardware tests were run. For a runtime claim, record the app build, SDK revision, OS, input, action and observed output.

[OSTFP](#ostfp) · [MIDI and scores](#score) · [MusicXML](#musicxml) · [Portable DSP](#dsp) · [Pitch editing](#pitch) · [HPSS / pitch-comb](#separation) · [Singing](#singing) · [OSTF Tools](#tools)

<a id="ostfp"></a>
## OSTFP

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Open a score or package · inspect versions and overview | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L8) · DEV `README.md:42` |
| Extract the original score bytes | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L9) · DEV `README.md:43` |
| Extract an embedded WAV by its manifest entry | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L11) · DEV `README.md:46` |
| Check a user-selected local asset without fetching its URI | Unconfirmed | SDK connected | DEV `README.md:5` |
| Inspect rejected manifests without opening the project | Unconfirmed | SDK connected | DEV `HANDOFF.md:19` |
| Save a verified retained WAV alternative | Unconfirmed | SDK connected | DEV `HANDOFF.md:25` |
| Assess device and preset recall · application and playback unverified | Unconfirmed | Partial | DEV `SDK_REPLACEMENT_AUDIT.md:23` |
| Recover a checkpoint of a candidate project | Unconfirmed | SDK connected | DEV `README.md:39` |
| Exchange individual members through files · network delivery excluded | Unconfirmed | SDK connected | DEV `README.md:25` |

<a id="score"></a>
## MIDI and scores

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Inspect clips, notes and frame positions | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L13) · DEV `README.md:56` |
| Expand Lite and review conversion from Core | Unconfirmed | SDK connected | DEV `README.md:29` |
| Inspect MIDI entry state for a Visit · arbitrary seeks unverified | Unconfirmed | SDK connected | DEV `README.md:35` |
| Check saved takes and clip choices | Unconfirmed | SDK connected | DEV `README.md:31` |
| Make a phrase copy from selected clips | Unconfirmed | SDK connected | DEV `HANDOFF.md:77` |

<a id="musicxml"></a>
## MusicXML

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Import notation through the Studio reader | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L291) · DEV `MusicXmlImport.cpp:291` |
| Stage initial tempo in a standalone Core 6.0 copy | Unconfirmed | SDK connected | DEV `sdk_writer.py:703` |
| Stage repeats from a measure map in Core 6.0 or OSTFP 2.0 | Unconfirmed | SDK connected | DEV `HANDOFF.md:89` |

<a id="dsp"></a>
## Portable DSP

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Render a saved serial graph to WAV offline with Python | Unconfirmed | SDK connected | DEV `sdk_writer.py:361` |
| Compress offline with a separate detector WAV | Unconfirmed | SDK connected | DEV `HANDOFF.md:59` |
| Process live effects and meters in Studio | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| Live reverb · SDK room and plate plans use a different path | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:25` |
| Process audio blocks through the Portable DSP C ABI | Unconfirmed | Unconfirmed | Related · DEV `SDK_REPLACEMENT_AUDIT.md:65` |

<a id="pitch"></a>
## Pitch editing

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Change pitch with AudioPitchWarp · offline-pitch-v1 unconfirmed | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` |
| Analyse pitch with the Studio detector | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` |

<a id="separation"></a>
## HPSS / pitch-comb

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Instrument stems through Studio’s StemSeparator | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| Separate harmonic and percussive components with HPSS | Unconfirmed | Unconfirmed | Related · DEV `SDK_REPLACEMENT_AUDIT.md:28` |
| Extract a guided pitch with pitch-comb | Unconfirmed | Unconfirmed | Related · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## Singing

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Synthesize vocals with Studio’s Singer | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| Call the SDK IPA example or external singing worker | Unconfirmed | Unconfirmed | Related · DEV `SDK_REPLACEMENT_AUDIT.md:38` |

<a id="tools"></a>
## OSTF Tools

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Discover VST3 tools and request edit proposals | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L19) · DEV `README.md:62` |
| Validate velocity proposals for selected notes | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L17) · DEV `README.md:60` |
| Validate Note Split proposals and use Studio Undo | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L14) · DEV `README.md:57` |
| Propose a scale addition for a bar · Studio handles replacement and deletion | SDK connected | SDK connected | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L20) · DEV `README.md:63` |
| Receive proposals through CLAP or AUv3 | Unconfirmed | Unconfirmed | Related · DEV `SdkToolProposals.cpp:23` |

DEV · `third_party/ostf-sdk/README.md` · `docs/SDK_REPLACEMENT_AUDIT.md` · `HANDOFF.md` · `src/ui/sdk_writer.py`

<a id="studio-b"></a>
## B · Timeline and project copies

`codex/sdk-1-1-28` · `08e4e861fac542abd7e2e53a923ad72479aad7a6` · SDK 1.1.28

Each row shows a call in B. Live playback, recording and Undo stay in Studio. Edits can be refused for unsupported media or device dependencies.

| Action → result | Call site | SDK / Studio |
|---|---|---|
| Tempo and meter → exact BPM and beat groups | `sdk_writer.py:277` | `read_core_tempo_meter_map` |
| Inspect range → source or performance intervals in Core 5.4 / 6.0. Note, MIDI, lyric and phoneme queries require 6.0. | `sdk_writer.py:207` | `read_core_note_window` |
| Playback frame → exact source tick for the current repeat | `sdk_writer.py:123` | `inspect_plan_source_ticks` |
| Region ID and tick → source WAV frame (native or fit). A position alone does not prove audibility. | `sdk_writer.py:143` | `inspect_native_audio_region_frames` |
| Check local file → compare selected bytes. No identity confirmation without a hash. | `SdkScoreOverview.cpp:659` | `inspectSuppliedCoreResource` |
| Retained original → recover verified Interchange bytes from OSTFP 1.4 without opening a URI | `sdk_writer.py:661` | `extract_ostfp_interchange_original` |
| OSTFP 1.4 → validation findings, no automatic repair | `sdk_writer.py:231` | `validate_ostfp` |
| OSTFP 2.0 → six separate readiness checks, advisory only | `sdk_writer.py:293` | `preflight_edition_ostfp` |
| Project exchange → match responses to a checked request, recover a member from ranges | `sdk_writer.py:605` | `inspect_efficient_blob_request` |
| Core or OSTFP → review losses or refusal before saving a Lite copy | `sdk_writer.py:454` | `convert_core_to_lite_result` |
| Review saved audio → check repeat overrides and sidechain routing | `sdk_writer.py:785` | `inspect_audio_visit_override_diagnostics` |
| One repeat → choose a Comp, silence or restore the default in a copy | `sdk_writer.py:68` | `stage_ostfp_audio_visit_comp_selection` |
| Move region → change start tick in a copy | `sdk_writer.py:61` | `stage_ostfp_native_audio_region_move` |
| Trim region → set first frame and length in a copy | `sdk_writer.py:63` | `stage_ostfp_native_audio_region_crop` |

Evidence in B under src/ui. HANDOFF.md records 11 focused Windows x64 CTests and separate writer, MIDI and Lite checks. These do not cover every dialog or physical playback. No Studio rebuild or runtime retest in this review.

`tests/sdk_midi_entry.py` · `tests/sdk_project_history.py` · `tests/sdk_exchange.py` · `tests/sdk_lite.py`
