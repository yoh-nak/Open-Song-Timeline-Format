# OSTF Studio SDK integration report

[![English](images/nav/lang-en.svg)](STUDIO_INTEGRATION.md) [![日本語](images/nav/lang-ja.svg)](STUDIO_INTEGRATION.ja.md) [![Español](images/nav/lang-es.svg)](STUDIO_INTEGRATION.es.md) [![简体中文](images/nav/lang-zh.svg)](STUDIO_INTEGRATION.zh.md)

[SDK feature reference](../sdk/features/README.md#integration)

2026-12-21 · Application report based on source and existing test records. It defines no OSTF conformance or release requirements. Machine-assisted text.

| Studio | SDK connected | Partial | Studio native | Unconfirmed |
|---|---:|---:|---:|---:|
| main | 8 | 0 | 7 | 19 |
| Local development | 22 | 3 | 5 | 4 |

- [main · ae6476f](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md) · SDK [a577b5a](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/a577b5ae469e72ad587ad8d5c6058dfb273d3d08)
- Local development · `codex/sdk-1-compatibility` · `87b637c83ce4f78d70f940496534361d1e202200` · SDK [1.1.27](https://github.com/yoh-nak/Open-Song-Timeline-Format/commit/3c0c143b745afa5e3158a67bd0100c90a3409611)
- 2026-12-26 · [Studio / Pitch](#pitch) · `codex/sdk-1-1-28` · SDK 1.1.28 + `codex/studio-singer-128`

The columns cover the same 34 operations. Only main has public Studio source links. Local file and line references describe an unpublished snapshot. A difference does not imply a release.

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
| Inspect rejected manifests without opening the project | Unconfirmed | SDK connected | DEV `HANDOFF.md:13` |
| Save a verified retained WAV alternative | Unconfirmed | SDK connected | DEV `HANDOFF.md:19` |
| Assess device and preset recall · application and playback unverified | Unconfirmed | Partial | DEV `SDK_REPLACEMENT_AUDIT.md:10` |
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
| Make a phrase copy from selected clips | Unconfirmed | SDK connected | DEV `HANDOFF.md:71` |

<a id="musicxml"></a>
## MusicXML

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Import notation through the Studio reader | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/MusicXmlImport.cpp#L13) · DEV `MusicXmlImport.cpp:13` |
| Stage initial tempo in a standalone Core 6.0 copy | Unconfirmed | SDK connected | DEV `sdk_writer.py:703` |
| Stage repeats from a measure map in Core 6.0 or OSTFP 2.0 | Unconfirmed | SDK connected | DEV `HANDOFF.md:83` |

<a id="dsp"></a>
## Portable DSP

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Render a saved serial graph to WAV offline with Python | Unconfirmed | SDK connected | DEV `sdk_writer.py:361` |
| Compress offline with a separate detector WAV | Unconfirmed | SDK connected | DEV `HANDOFF.md:53` |
| Process live effects and meters in Studio | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/third_party/ostf-sdk/README.md?plain=1#L21) · DEV `README.md:64` |
| Live reverb · SDK room and plate plans use a different path | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/knobber/Reverb.cpp#L44) · DEV `SDK_REPLACEMENT_AUDIT.md:12` |
| Process audio blocks through the Portable DSP C ABI | Unconfirmed | Unconfirmed | Related · DEV `SDK_REPLACEMENT_AUDIT.md:52` |

<a id="pitch"></a>
## Pitch editing

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Pitch change via AudioPitchWarp for playback and SDK for single-note export | Studio native | Partial | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/core/AudioPitchWarp.cpp#L8) · DEV `AudioPitchWarp.cpp:8` · `SdkPitch.cpp` |
| Studio guide analysis and SDK C++ measurement example on single-note export | Studio native | Partial | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/ui/AudioPitchAnalysis.h#L10) · DEV `AudioPitchAnalysis.h:10` · `SdkPitch.cpp` |

2026-12-26 · `codex/sdk-1-1-28` · Right-click one pitch note to export the source range separately. Mono PCM16 WAV, 16–48 kHz, about 50 ms to 2 s, continuous voicing at 80–1000 Hz, ±600 cents. Windows adapter tests matched median pitch and exact PCM in three cases. GUI, listening and macOS unverified.

`ostf_pitch_probe --sdk-note` · [C++](../sdk/portable-dsp/examples/mono_pitch.hpp) · [Python / PCM](../sdk/portable-dsp/examples/check_studio_pitch.py)

<a id="separation"></a>
## HPSS / pitch-comb

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Instrument stems through Studio’s StemSeparator | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/effects/StemSeparator.cpp#L6) · DEV `StemSeparator.cpp:6` |
| Separate harmonic and percussive components with HPSS | Unconfirmed | Unconfirmed | Related · DEV `SDK_REPLACEMENT_AUDIT.md:15` |
| Extract a guided pitch with pitch-comb | Unconfirmed | Unconfirmed | Related · DEV `LocalStemAnalysis.h:8` |

<a id="singing"></a>
## Singing

| Operation | main | Local development | Evidence |
|---|---|---|---|
| Synthesize vocals with Studio’s Singer | Studio native | Studio native | [main](https://github.com/yoh-nak/OSTF-Studio/blob/ae6476f2a04c92701912068b6607ea4a75af04df/src/plugins/instruments/Singer.cpp#L13) · DEV `Singer.cpp:17` |
| Call the SDK offline IPA worker from Formant Singer | Unconfirmed | SDK connected | DEV `SdkSinger.h` · `singing_tests.cpp --sdk-voice` · [check_studio.py](../examples/sdk/offline-singing/clap/check_studio.py) |

2026-12-26 · DEV · Windows x64, CPython 3.12.16. Studio generated two voices identical to the SDK references. Studio loaded Formant Singer VST3, restored state, sought and played each voice separately. Both master channels matched within 1e-7 at 44.1/48/96 kHz. No UI, physical device or live synthesis check. Original MIDI singing stays independent.

- Studio `codex/sdk-1-1-28` · `918f4211ac23f4d252060d13301989319d54a456` · SDK 1.1.28 `79bc4952583accfb0d1d65a9db8c9f11f8637ecc` + `codex/studio-singer-128`
- `python -I -B -X utf8 examples/sdk/offline-singing/clap/check_studio.py --processor <ostf_singing_tests> --studio <Studio> --singer <Singer.vst3>`
- [launch_studio.py](../examples/sdk/offline-singing/clap/launch_studio.py) · `python -I -B -X utf8 examples/sdk/offline-singing/clap/launch_studio.py --studio <Studio>` · **SDK render...** → **SDK voice ready** → **Play**
- `mixed.ostf` · `voice.lead / extended` + `voice.lower / compact-wide` · `OSTFPCM1` · 48 kHz · start 21000 · 231480 frames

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
