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
    I4["B · Formant Singer"] --> S4["SDK render"] --> R4["VST3 → Master"]
    I5["B · SDK pitch"] --> S5["render_offline_pitch"] --> R5["WAV"]
```

[File conversion](#studio-files) · [B · SDK voice and pitch correction](#studio-voice) · [↓ B · Timeline and project copies](#studio-b)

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

<a id="studio-files"></a>
## File conversion

These checks supplement the 34 operations. Studio means a separate implementation. ? means no verified route. The last column explains the observed boundary. No technical impossibility is inferred.

| Format | main | A | B | SDK boundary and evidence |
|---|---|---|---|---|
| SVP | Studio export | Studio export | Studio export | Lead, chorus or both. Import unverified. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MainComponent.cpp#L1587) · [SDK](../sdk/features/conversion.md#svp) |
| VSQX | ? | Studio export | ? | A exports via SynthVExport.cpp. Import unverified. A · `MainComponent.cpp:1651` · [SDK](../sdk/features/conversion.md#vsqx) |
| USTX | ? | Studio export | ? | A offers the same vocal selection. Import unverified. A · `MainComponent.cpp:1652` · [SDK](../sdk/features/conversion.md#ustx) |
| VPR | ? | ? | ? | SDK conversion exists. No Studio import or export entry identified. [SDK](../sdk/features/conversion.md#vpr) |
| DAWproject | Studio import/export | Studio import/export | Studio import/export | Studio also handles embedded WAV. The SDK CLI checks notes and velocity across 1–8 tracks. Audio preservation through that CLI is unverified. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L803) · [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/DawProject.cpp#L813) · [SDK](../sdk/features/conversion.md#dawproject) |
| PDF → MXL | Local recognition | Local recognition | Local recognition | Studio requires Audiveris and exactly one MXL. The SDK example starts from reviewed recognition results. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MediaImport.cpp#L279) · [SDK](../sdk/features/conversion.md#recognition) |
| → PDF | Studio export | Studio export | Studio export | Studio prints lead sheets and parts. The SDK example covers one treble voice on A4, 3/4 or 4/4, up to 64 bars. [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/ScoreView.cpp#L433) · [SDK](../sdk/features/conversion.md#pdf-export) |

The SDK vocal CLI uses Python and LibreSVIP 2.9.3 to compare pitch, timing and lyrics across four formats. No Studio call to that CLI was found. File exchange does not render a voice.

<a id="studio-voice"></a>
## B · SDK voice and pitch correction

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28 + `codex/studio-singer-128` (`7c2a65a90`)

● SDK connected in B for these offline steps only. Normal MIDI singing, general pitch analysis and AudioPitchWarp remain in Studio.

**Formant Singer VST3 → SDK render → OSTFPCM1 → PreviewTransport → Master**

Select a score with timed phonemes and one voice per instance. Choose extended or compact-wide. Playback follows absolute time. Render again after note or tempo changes.

- Rendering requires Python and the full SDK worker with its assets. The embedded ZIP alone lacks them. `OSTF_SINGING_PYTHON` · `OSTF_SINGING_SDK` · `src/plugins/instruments/SdkSinger.h:94`
- Windows x64, Python 3.12.16. Two voices tested separately matched both reference files byte for byte. After VST3 state restore and seeking, both master channels matched within 1e-7 at 44.1/48/96 kHz. No device or deadline test. `docs/SDK_SINGER.md` · `src/app/Main.cpp:276`

**SDK pitch / Export source note → measure_mono_note → render_offline_pitch → WAV**

Right-click one sustained note to export a shifted copy. The measured contour drives a fixed shift, not automatic tuning of the entire take.

- Requires continuous voicing · mono PCM16 WAV · 16–48 kHz · ≈50 ms–2 s · 80–1000 Hz · ±600 cents · `src/ui/AudioNoteEditing.cpp:5` · `src/ui/SdkPitch.cpp:28–34`
- Windows x64 record at 16/44.1/48 kHz. Exact PCM match and median pitch difference within 1e-8 Hz. No listening or GUI test. `HANDOFF.md` · `tests/sdk_pitch.py`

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

**main / A** · [→ B · Offline voice and single-note export](#studio-voice)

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

**main / A** · [→ B · Offline voice and single-note export](#studio-voice)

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

`codex/sdk-1-1-28` · `4e0a1567f3b46bd71b83e5e7c031542ae91a19b8` · SDK 1.1.28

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
