# How OSTF fits together

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

To send four bars of chords to a bandmate, start with **Lite**. To exchange the exact position of each note and lyric, use a **Core** score. A standalone **Core (.ostf)** file can travel with a recording folder. The score records the relative path. An **OSTFP** project can bundle the score, production documents and media into one file. **OSTF Tools** lets a compatible host discover an editor and negotiate changes to a selection.

![Map of song documents, production layers and application contracts](images/ostf-overview-en.svg)

[Generate music and edit plug-ins](#generation-and-plugin-control)

[See how DAWs and plug-ins connect to AI](read/en/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md#ai-connection-diagram)

[OSTF plug-ins in a DAW without OSTF integration](#daw-extensions)

[From DAW lanes to the saved tracks](#daw-tracks) · [How track data connects to the mixer](#track-connections) · [How song and DAW data are stored](#song-storage) · [Read the complete JSON parameter diagrams](#schema-trees) · [Exchanging OSTF with MIDI 2.0, DAWproject and MusicXML](guides/en/score.md#format-exchange) · [How OSTF represents a vocal arrangement](guides/en/score.md#vocal-arrangement) · [What Lite and Core save](#lite-or-core) · [Where production and collaboration data live](#storage-owners) · [SDKs for web, desktop and servers](#choose-sdk)

## Current SDK and specification work

The SDK uses the published OSTF 6.0.0 specification. SDK 0.15.0 adds standalone Core repeat import from MusicXML in TypeScript and JavaScript. The Portable DSP examples show how to preview WAV processing and check the input and settings when exporting. [Release notes](read/en/docs/releases/SDK-0.15.0.md) · [MusicXML example](read/en/examples/sdk/musicxml-playback/README.md#repeat-order-core-stage) · [Portable DSP example](read/en/sdk/portable-dsp/README.md#run-the-planar-chain-on-a-wav-file)

<a id="generation-and-plugin-control"></a>

## Generate music and edit plug-ins

![Generate music and edit plug-ins](images/overview-generation-tools-en.svg)

TypeScript and Python can generate musical candidates offline. The requesting app decides whether to adopt a candidate. For example, the fixed 3/4 phrase example writes melody, bass and drum notes to Core and can also be auditioned as WAV. [Music Generation examples](MUSIC_GENERATION_ENGINE.md#first-phrase-generator)

The DAW loads the plug-in through its native format and its adapter exposes the selected live instance through the common catalog. The catalog identifies the instance and its revision and describes each visible control, including its type, available value, range or choices, and permissions. The client can preview a proposed edit. The host checks permissions and freshness before applying it, and owns saving and Undo. [Typed catalog example](../examples/sdk/tools-editing/README.md#read-a-typed-parameter-catalog)

Reference tests cover VST3 and CLAP on Windows, and AUv3 and CLAP on macOS. They exercise scoped parameter reads, Apply, save, reopen and Undo. Support in a DAW depends on its host integration and the capabilities it exposes. [Native host replay](../examples/sdk/tools-editing/README.md#control-vst3-and-clap-from-one-client)

<a id="daw-tracks"></a>

## From DAW lanes to the saved tracks

Several rows on screen can come from one object in the file. In this two-bar illustration, the chord lane shows **Am** and the voicing lane shows **A3, C4, E4**. A pianist who actually plays those three pitches creates three note events. The same distinction applies when the mixer sends a recorded vocal to the master.

![Melody / Backing vocals / Display lyrics / Pronunciation lyrics](images/structure/daw-lanes-and-storage.svg)

The upper diagram uses two illustrative bars. “Global” groups song-wide settings in the DAW, and “Arrangement” groups its MIDI and audio lanes. In Core, `timeline`, `harmony` and `tracks` sit side by side at the root; each performance track contains clips, and each clip can contain notes. The lower diagram follows the actual IDs in the downloadable project.

| DAW view | Lite (.ostfl) | Core (.ostf) | Production Session and the host |
|---|---|---|---|
| Global lanes | Song tempo, meter and key. Each section has a name, bar count and chord labels. | `timeline` holds sections and tempo, meter and key changes. `harmony.chords[]` and `harmony.scales[]` place chords and scales in time. | The host can draw several ruler lanes from these fields. |
| Voicing lane | Chord label only. | Each chord can carry an ordered pitch list in `voicing.pitches` and optional `voicing.velocities`. These describe one chord shape. Playing it requires note events or a host interpretation. | The host can display the chord shape on its own lane. |
| Arrangement · MIDI | One optional melody, written as `sections[].notes[]`. | Multiple parts in `tracks[] → clips[] → notes[]`. A clip can also hold `midiEvents[]` such as CC or pitch bend. | A mixer channel of kind `track` identifies its Core part through `trackId`. |
| Melody | One optional melody in `sections[].notes[]`. | The lead part is a regular Core track. `song.primaryMelodyTrackId` can identify it. | A DAW can highlight the lead track. |
| Backing vocals | — | Each sung part can have its own notes and Voice. A `specialTracks` entry of kind `chorus` groups Vocal track IDs with `memberTrackIds`. | The group can be displayed together. Audio routing is saved separately. |
| Display lyrics | Optional unaligned `lyrics` text. | `lyrics.units[].text` supplies the visible words. `lyrics.alignments[]` links units to notes. | A lyrics lane can follow playback. |
| Pronunciation lyrics | — | `lyrics.units[].pronunciation` or `phonetics` describes how a lyric unit is spoken. Timed consonants and vowels can be stored in `clips[].vocalPerformances[].phonemeEvents[]`. | A singing engine can use these events. |
| Arrangement · audio | No recording field. | `resources[].uri` can point to a WAV beside the score. That reference identifies the media. | `audioRegions[]` places it on an `audioTrack` by `channelId`, selects an asset by `sourceAssetId`, and gives position and source range. An audioTrack has no Core trackId. |
| Output / master | No mixer. | The score can describe MIDI buses and channels. Audio mixer outputs belong in Production Session. | `channels[].outputChannelId` identifies the next logical channel. A mix can pass through a `bus` or go straight to a `master`. The host connects the master to speakers, an interface port or a render target. |

**Song-wide scale.** Core stores a scale in `harmony.scales[]` with a start, duration, tonic and intervals. Omit `targets` for shared context. For example, an A natural minor scale covering the entire song applies throughout that time range. Lite can record the song key (`Am`) and chord names.

**How many tracks?** Lite carries up to one melody. Core supports multiple MIDI or melody tracks, and can identify one as the primary melody. A chorus can group several Vocal tracks. Display lyrics and pronunciation can be shown per voice. The global lane shows shared timeline and harmony, and chord voicings belong to their chords. Production Session supports multiple audio tracks and buses with one logical master.

**Pitch editing for recorded audio.** An audio track places a region that refers to a recording. Audio Model can link an analysis to the same recording asset, store a pitch estimate for an object in a source frame range, and target that object with a `pitch-shift` edit plan. For example, an editor could select a sung note on the audio lane and request a shift of +100 cents. The SDK does not detect that note or render the pitch change. Those steps require a compatible processing engine.

[Audio Model pitch-edit walkthrough](guides/en/audio.md#pitch)

[Display lyrics across notes](guides/en/score.md#lyric-window) · [Read timed phonemes](guides/en/score.md#phoneme-window)

**Does every OSTFP contain an output track?** A conforming Production Session has exactly one channel with `kind: "master"`. It is the logical destination and omits `outputChannelId`. The Manifest identifies which documents are present. In the supplied production example, channel `melody` takes Core track `lite.melody`; the recorded-audio channel `source` and `melody` both route to `master`. The score-only package contains no Production Session and supplies no mixer output. A DAW can still play it using its own mixer.

[Project with a saved master](../examples/5.4/10-generative-portable-project.ostfp) · [Score-only project](../examples/6.0/a-path-into-the-chorus.ostfp) · [OSTF specification](read/en/spec/6.0/SPECIFICATION.md)

<a id="track-connections"></a>

### How track data connects to the mixer

![How track data connects to the mixer](images/structure/track-connections.svg)

The diagram uses `lead` as an illustrative track ID. A Production channel links to it by `trackId`. Core can describe the intended instrument or sound with `instrument` and `soundSource`. Production Session stores the ordered devices used in the mixer, including an instrument plug-in when one is declared. The host chooses how to supply live MIDI or microphone input.

Program Change is a timed MIDI patch selection. CC7 is MIDI channel volume and CC11 is expression at the receiving instrument. Aftertouch can describe pressure for a key or a MIDI channel. Mixer fader gain is saved separately as `gainDb` on the Production channel, alongside `pan`. An automation lane can change either over time.

In the downloadable project the Core track `lite.melody` maps to the mixer channel `melody`. Its main output goes directly to `master`. Its enabled post-fader send goes to the `parallel` bus at −12 dB, and that bus also feeds `master`. The recording channel `source` has a separate send to the same bus, saved as disabled.

[MIDI message example](guides/en/score.md#midi-messages) · [Vocal timing example](guides/en/score.md#phoneme-window) · [Routing example project](../examples/sdk/mixer-sends/two-sends.ostfp)

<a id="song-storage"></a>

### How song and DAW data are stored

![How song and DAW data are stored](images/structure/song-storage.svg)

**Transport and playback order.** Core saves the tick resolution in `ppq` and changes in `timeline.tempoChanges[]` and `timeline.meterChanges[]`. Use `performancePlans[].visits[]` for a saved order that repeats or rearranges sections. While playing, the host can send its current play state, cursor, tempo and loop flag in Plug-in Context `transport`. Play/stop and the live cursor are host state. The loop flag tells the plug-in whether looping is active.

**MIDI and notes.** Core stores each part in `tracks[]`, with `clips[]` containing `notes[]` and optional `midiEvents[]`. The note’s `start` is relative to the clip, and its `duration` is the note gate in ticks. In the figure the clip begins at 30,720 and the note starts 1,920 ticks later, at 32,640. `pitch` gives the MIDI note number for a pitched note. `velocity` optionally records note-on strength. The track can specify a MIDI bus and channel under `midi`.

**Recorded audio.** Production Session stores an audio clip as an entry in `audioRegions[]`. Its `channelId` selects the audio track and `sourceAssetId` selects a Production asset. `startTick` and `durationTicks` place it on the song timeline. `sourceStartFrame` and `sourceFrameCount` select the original recording range. The Manifest binds the Production asset to the WAV file in the package.

**Takes and changes over time.** Core’s MIDI take group and Production Session’s audio take group keep alternatives and the selected comp. Mixer automation is a Production Session document field. The track connection diagram above shows how its target names a mixer channel.

[Open the OSTFP shown](../examples/sdk/mixer-sends/two-sends.ostfp) · [Hear the repeated passage](guides/en/score.md#visit-note-window)

<a id="schema-trees"></a>

### Read the complete JSON parameter diagrams

The Core excerpt follows a track through its clips to the note fields. The full diagrams show each field, JSON Pointer, type, rule and source explanation. Cross-file references name the target diagram and row number.

![Read the complete JSON parameter diagrams](images/schema-diagrams/core-notes-preview.svg)

[Open all JSON diagrams](images/schema-diagrams/README.md) · [See the cross-file map](images/schema-diagrams/schema-map.md) · [See the complete Core diagram](images/schema-diagrams/core.md)

<a id="lite-or-core"></a>

## What can Lite and Core save?

In both examples the intro lasts one bar. In the next bar the singer holds D4 over Dm for four beats on “Ah”. Use Lite to share the structure, chords and melody. Use Core to preserve what happens after the key goes down and how the syllable is sung.

The 6.0 develop branch uses `.ostfl` for new Lite songs. Files from the 5.4 examples (`.ostfl.json`) still open. The extension changes the filename only.

| Musical detail | OSTF Lite (.ostfl) | OSTF Core (.ostf) |
|---|---|---|
| Form and time | Ordered, named sections with a bar count. One tempo and meter for the song | Section positions and lengths, tempo and meter changes, and playback order |
| Harmony | One chord label per bar. One major or minor key such as `Dm`. No field for scale tones or local modes | Place chords inside a bar. In `harmony.scales[]`, store a start, duration, tonic and intervals for D Dorian in the chorus alone |
| Notes | One melody track with pitch, start, duration and optional velocity. Here D4 starts at velocity 80 | Multiple tracks and clips, with independent note velocities and controls during a note |
| MIDI controls | No CC, aftertouch or bend events | Clip `midiEvents[]` stores timed events. The example raises CC11 (expression) from 48 to 96, applies channel pressure and pressure on D4, then bends from center 8192 to 10240 and back. The instrument sets the bend range |
| Vocals | Untimed lyric text and its language | Link a syllable to a note. Clip `vocalPerformances[]` can time a vowel, a final vibrato and an inhalation. A singing engine renders the voice |
| Recordings | No media references | `resources[].uri` stores a relative WAV path. Copy the WAV alongside the score with the same folder layout |

Compare the same phrase in the two files. [Lite](../examples/sdk/score-expression/hold-the-d.ostfl) · [Core](../examples/sdk/score-expression/hold-the-d.ostf)

Hear how a saved 14-bit Pitch Bend changes one note while the tempo changes. [Pitch Bend audition](read/en/sdk/portable-dsp/README.md#score-pitch-bend-audition) · [Core](../examples/sdk/pitch-bend-audition.ostf)

<a id="storage-owners"></a>

### Where do the other parts of the map live?

Core stores the song, companion documents carry production and collaboration data, and OSTFP can bundle these with media. For just a score with a WAV folder, see [standalone score and media folder](#standalone-media).

| Area | What gets stored and where |
|---|---|
| Production Session / Audio Model | Mixer settings, routing, audio takes, clip placement and audio edit plans belong to the Production document. A Core WAV reference alone supplies neither playback placement nor take selection |
| Musical Expression / Portable DSP | Core can carry vocal pitch and breaths on a note. Independent expression lanes and interpretations live in an Expression document. Signal-processing graphs live in a DSP document. Rendered audio is a media asset |
| OSTF Tools (draft) | Discovery and negotiation happen at runtime. Committed note velocities and scales go into Core. Representable tool order, bypass and settings live in Production |
| Session / Exchange | Dedicated documents and messages carry participant and synchronization state. The host commits accepted edits to Core or the affected production document |
| Generation | Requests, candidates and adoption records live in Generative Music. Adopted notes go in Core and adopted audio is an asset. Core also has optional `generation` metadata for processes associated with the score |

An app that handles companion documents separately must also track the score and media they refer to. To send everything as one OSTFP, declare the documents and assets in its manifest.

<a id="一つの曲で選ぶ--follow-one-song"></a>

## One song, five tasks

| Task | What to use |
|---|---|
| [Send Am–F–C–G](guides/en/score.md#lite) | Lite carries the chord names and their positions. |
| [Hear a different take on the repeat](guides/en/score.md#visit-note-window) | Core associates each visit to a bar with its playback position and the selected take. |
| [Share a score and a recording](#standalone-media) | Link the WAV folder from Core by relative path and copy both with the same layout. |
| [Change the accents in a chorus](read/en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | A tool proposes a change. The host checks the target and current state, commits it and saves the edited score. |
| [Ask AI for a bass fill in one section](guides/en/sessions.md#arrange) | Send the allowed range, compare the returned candidates and adopt one. The selected generation engine produces the music. |

[Using older scores and media folders](#edition-and-file-versions)

<a id="file-structure"></a>

## Files, runtime and SDKs

### Two JSON documents

![Two JSON documents](images/structure/song-json.svg)

The Lite chart and the Core score are separate JSON roots. In the Lite example, the first bar’s chord is `sections[0].chords[0]` (`"Am"`). In the Core example, `harmony.chords[0]` gives the chord’s position and duration in ticks. `tracks[0].clips[0].notes[0]` contains the first melody note.

[four-bars.ostfl](../examples/sdk/four-bars.ostfl) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

<a id="standalone-media"></a>

### Share a standalone .ostf with a media folder

Here `resources[0].uri` in the Core file is `"song/base.wav"`. An app can open the Daybreak preview by following that path from the folder containing the score. Copy both items to another computer with this layout.

```text
workshop/
├── daybreak-with-audio.ostf
└── song/
    └── base.wav
```

The WAV stays in its folder. The reference gives its location. Playback timing is specified separately.

[Standalone score](../examples/sdk/workshop/daybreak-with-audio.ostf) · [Referenced WAV](../examples/sdk/workshop/song/base.wav)

**Did you receive the intended recording?**

Both Daybreak recordings are 15 seconds long and occupy 360,044 bytes. Their PCM samples differ between 8.326 and 10.000 seconds. The score identifies the original take by its complete SHA-256. The WAV comparison below uses the audio you select. It never follows a URI automatically.

![The two WAV files have equal lengths and different hashes. The fourth bar contains different audio.](images/workshop/recording-identity.svg)

Copy the workshop folder into a project with the SDK installed. From that folder run either example. To try another take, replace the last argument with `song/variation.wav`.

```sh
node check-recording.mjs daybreak-with-audio.ostf daybreak.preview song/base.wav
python check-recording.py daybreak-with-audio.ostf daybreak.preview song/base.wav
```

The original yields `match`. The alternate yields `mismatch` and exit code 1. If the score omits the optional digest, `unpinned` means the file was read and hashed but its identity cannot be checked against the score. A missing file produces a read error.

[JavaScript](../examples/sdk/workshop/check-recording.mjs) · [Python](../examples/sdk/workshop/check-recording.py) · [C++](read/en/sdk/cpp/README.md) · [Rust](read/en/sdk/rust/README.md)

To change the title and keep using the same recording, write a new Core file beside the original. Both commands below edit only the title. Run either command, then use the recording check above on `night.ostf`. It still returns `match`. The example creates a new file and reports an error if that name already exists.

```sh
node rename-score.mjs daybreak-with-audio.ostf "Night take" night.ostf
python rename-score.py daybreak-with-audio.ostf "Night take" night.ostf
```

[JavaScript](../examples/sdk/workshop/rename-score.mjs) · [Python](../examples/sdk/workshop/rename-score.py)

In the development SDK, select the declaration by resource ID and check the supplied WAV in one call. With the original take these examples print the saved URI, size and match status.

`song/base.wav 360044 match` · [JavaScript](../examples/sdk/workshop/inspect-resource.mjs) · [Python](../examples/sdk/workshop/inspect-resource.py)

### The project directory inside an OSTFP

![The project directory inside an OSTFP](images/structure/project-members.svg)

The two archives contain different material. A standalone .ostf can also reference an external media folder.

In the score-only example, `manifest.json` points to `score.ostf` through `score.path` and records its SHA-256. In the larger legacy example, `documents[]` lists the production and DSP documents, `assets[]` lists the WAV and filter coefficients, and `bindings[]` connects a document’s resource ID to a declared asset. Follow those declarations when opening another project.

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### Follow a note edit and an audio render

![Follow a note edit and an audio render](images/structure/host-and-storage.svg)

Suppose a tool raises a note’s velocity from 80 to 96. Audition changes the playback event. To save the edit, the host checks the project, selection and revision, accepts the proposal in an undoable transaction and writes 96 into the score. Another reader can play the saved note even if the tool is missing.

Reopening the *tool chain* is a different operation. The optional Tools draft reuses Production Session device order, instance IDs, bypass and supported settings. The host preserves a missing device’s state and reports the unavailable stage. Representation of additional pre-instrument note chains is still under discussion. For DSP, the 5.4 example’s `devices[0].portableDspGraphId` selects a graph in `dsp.json`. The graph describes signal processing. A compatible renderer consumes PCM and produces samples that can be saved as an audio asset.

[Tools contract (draft)](read/en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/en/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/en/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="choose-sdk"></a>

### Choose an SDK for the app you are building

**The TypeScript/JavaScript and Python SDKs return the same notes for the same selection.** The app decides whether to draw them, list them or analyze them. Choose the SDK for the process that opens the file and the operation that process needs.

![Choose an SDK for the app you are building](images/structure/sdk-operations.svg)

| Application | Where the code runs and what it calls |
|---|---|
| Web client | Use browser JS or TS to build a piano roll. A “show chorus” button can call your HTTP API and draw each returned pitch, start and duration. The distributed JS SDK targets Node.js. Direct use in a browser requires separate support |
| Web server (Node.js or Python) | Call `readCoreNoteWindow` in a Node.js backend or `read_core_note_window` in a Python backend. Either can return notes to the same UI. The application supplies storage, HTTP routes and authentication |
| Native server or background worker | A C++ service can link the C++ preview and call `ostf::inspectOstfpReadOnly` for an uploaded project. A Rust service can call `inspect_score_overview` for a score. Both can return the song title and track names to a browser, or index them overnight with no UI. HTTP, access control and storage belong to the application. |
| Desktop or local script | A desktop editor with a local Node.js process can call the JS SDK there. A Python program can read a folder of songs and feed note data directly into its analysis. Both can work offline |
| Native DAW, plug-in or tool | Use the C++ preview inside a C++ host, including its draft VST3 tool discovery interface. A Rust CLI, app or service can use the Rust preview via Cargo for score metadata and project member inspection. Both previews can read song titles. Other operations have their own coverage |

For editing and saving chorus notes, check the supported TypeScript/JS or Python editing APIs first. Choose a native preview when it implements the operation you need. The native SDK language listed here is C++.

[Read a note range in JavaScript](../examples/sdk/core-note-window/read.mjs) · [Same operation in Python](../examples/sdk/core-note-window/read.py)

#### Open the same song in C++ and Rust

The demo folder contains a standalone `.ostf` score and an `.ostfp` project containing that score. The two examples get the same title and track name through these different inputs. Both previews also offer APIs to verify packaged files against the Manifest. Run these commands from the root of a current checkout of this repository.

**C++: read the information for a project picker**

Prepare a C++17 compiler, CMake 3.20 or later, zlib and the jsoncons headers. Windows uses the system cryptography provider. macOS and Linux also need OpenSSL 3 Crypto. Replace `PATH_TO_JSONCONS_INCLUDE` with the include directory containing `jsoncons/json.hpp`.

```sh
cmake -S sdk/cpp -B artifacts/cpp-host -DOSTF_CPP_BUILD_READ_ONLY_EXAMPLE=ON -DOSTF_CPP_JSONCONS_INCLUDE_DIR="PATH_TO_JSONCONS_INCLUDE"
cmake --build artifacts/cpp-host --config Release --target inspect_ostfp_read_only
```

Pass the project to the built executable. With a multi-configuration generator such as Visual Studio, its Windows path is `artifacts/cpp-host/Release/inspect_ostfp_read_only.exe`.

```sh
./artifacts/cpp-host/inspect_ostfp_read_only examples/6.0/a-path-into-the-chorus.ostfp
```

In the JSON output, `status` is `read-only-overview`, `title` is `A path into the chorus`, and `tracks[0].name` is `Lead melody`. In your C++ app, get these names from the `overview` returned by `ostf::inspectOstfpReadOnly`. [C++ example](../examples/sdk/inspect_ostfp_read_only.cpp)

**Rust: build one entry for a song catalog**

With Rust and Cargo installed, run the command below. The example calls `inspect_score_overview` on the `.ostf` and prints the song title followed by each track name.

```sh
cargo run --manifest-path sdk/rust/Cargo.toml --example song_summary -- examples/6.0/a-path-into-the-chorus.ostf
```

```text
A path into the chorus
  Lead melody
```

[Rust example](../sdk/rust/examples/song_summary.rs) · [inspect_score_overview](read/en/sdk/reference/rust/score.md#inspect_score_overview)

#### When a feature determines the choice

To change the velocity of chorus notes and save the score, use the supported editing and saving APIs in TypeScript/JavaScript or Python. The two native readers above supply data for display and inspection. For external tools, a C++ host can query a component through the draft VST3 interface for its operation descriptor. The host adopts and saves an edit. [VST3 discovery draft](read/en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)

<details>
<summary>Compare individual operations across Lite, Core, OSTFP, Tools and DSP</summary>

![Example operations by SDK](images/structure/sdk-operations-matrix.svg)

[TypeScript · expandLite](read/en/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/en/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/en/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/en/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/en/sdk/reference/rust/score.md#inspect_score_overview)

</details>

<a id="apiを仕様分野から引く--find-apis-by-area"></a>

## Find APIs by area

The indexes group APIs by the data they handle. An operation may appear in several areas. C++ and Rust have preview coverage. Conformance is declared per format family, version and operation.

[TypeScript](read/en/sdk/reference/typescript/README.md#by-area) · [JavaScript](read/en/sdk/reference/javascript/README.md#by-area) · [Python](read/en/sdk/reference/python/README.md#by-area) · [C++](read/en/sdk/reference/cpp/README.md#by-area) · [Rust](read/en/sdk/reference/rust/README.md#by-area)

<a id="lite"></a>

### Lite

Exchange bars, chords and short melodies in compact JSON. A chord viewer can read Lite directly. [Guide](read/en/sdk/reference/python/migrate.md#read_lite_note_window)

<a id="core"></a>

### Core

Store notes, harmony, tempo, notation, lyrics, vocal and chorus tracks, and playback order in the score. Source ticks locate a note on the page; performance ticks locate it in a particular pass. [Guide](read/en/sdk/reference/python/score.md#read_core_visit_note_window)

<a id="project"></a>

### OSTFP

Open the ZIP and use its manifest to identify the score, companion documents and media. Extracting the score alone omits the other members. [Guide](read/en/sdk/reference/python/archive.md#open_project)

<a id="production"></a>

### Production Session · Audio Model

Describe devices, routing, takes and audio regions. Audio Model links assets to nondestructive edit plans. Check the engine’s supported operations before rendering. [Guide](guides/en/audio.md)

[Track freeze and unfreeze](read/en/spec/6.0/TRACK_FREEZE_DRAFT.md)

<a id="sound"></a>

### Musical Expression · Portable DSP

Sample an expression curve at a score position or run a supported DSP graph on decoded PCM. A saved graph describes the processing; a renderer produces the samples. [Guide](read/en/sdk/reference/python/audio.md#render_portable_dsp_serial)

<a id="session"></a>

### Distributed Session

Identify the shared song, position and state and the operations each participant may perform. Hosts choose the transport for networking and audio. [Guide](guides/en/sessions.md#session)

<a id="exchange"></a>

### Efficient Exchange

Request missing asset ranges or exchange edit proposals and commit results without retransmitting the entire project. [Guide](read/en/sdk/reference/python/exchange.md)

<a id="generation"></a>

### Generation

[AI connection and disconnection draft with diagram](read/en/spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)

Bind input material, the editable range and returned candidates. Adoption records which candidate became part of the project. [Guide](read/en/sdk/reference/python/generation.md)

The TypeScript and Python SDKs can generate harmony and phrase candidates locally. A host reviews the candidates and applies accepted changes through the generation workflow. [Music Generation Engine proposal](MUSIC_GENERATION_ENGINE.md)

The approved first SDK slice implements offline four-bar Harmony on standalone Core 6.0.0 in TypeScript/JavaScript and Python. The same candidate check accepts a caller-supplied Provider and can produce a separate Score to review. A bounded existing OSTFP edit checks both input identities, updates compatible Production Session references and retains attachments. Live AI transport is a separate follow-up. [Offline Harmony API and examples](read/en/sdk/API_REFERENCE.md#generate-four-bars-of-harmony-offline)

<a id="tools"></a>

### OSTF Tools

This optional draft covers discovery, capability negotiation and edit proposals. Committed edits remain ordinary score data. Plugin Context and VST3 discovery have distinct contracts. [Guide](read/en/sdk/reference/python/tools.md#negotiate_draft_tool)

[Editing interoperability profile](read/en/spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)

[How OSTF Tools works](guides/en/tools.md)

<a id="daw-extensions"></a>

### OSTF for DAW extensions

In a DAW without OSTF integration, an **OSTF-aware plug-in** can open and save external Core or OSTFP files in the formats it supports. For example, a singing instrument reads melody and lyrics and returns audio to the DAW mixer. When multiple plug-ins share one OSTF song, they explicitly join the same compatible session manager, which handles edits, Undo and saving the external OSTF. The DAW saves its own project separately.

| How it runs | Who owns the score and applies edits |
| --- | --- |
| OSTF Tools with a compatible host | The host manages the open song, commits the tool’s proposal and handles project Save and Undo. |
| OSTF plug-in in a DAW without OSTF integration | The plug-in owns its imported copy, or a shared session manager owns the common OSTF. The DAW hosts the plug-in and receives audio. |

The draft covers runtime interoperability. The SDK has an in-process session manager. Native connections and transport between independent plug-ins still need verification.

[OSTF interoperability for instruments, effects and other DAW extensions](read/en/spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

[Illustrated guide for DAWs without OSTF integration](guides/en/external-ostf.md)

<a id="assurance"></a>

### Implementation Profile · Reproducibility

Check which document versions and operations an implementation advertises. Evidence records observations for particular inputs. [Guide](read/en/sdk/reference/python/evidence.md)

<a id="sdk"></a>

### SDK

Capture original bytes, compute hashes and inspect diagnostics. Consult each operation for its version, limits and errors. [Guide](read/en/sdk/reference/python/bytes.md)

[OSTF 6.0.0](read/en/spec/6.0/SPECIFICATION.md) · [Format families and migration](read/en/spec/6.0/COMPATIBILITY_AND_MIGRATION.md)

<a id="edition-and-file-versions"></a>

## Compatibility with older files

**OSTF 6.0 names the whole edition.** When sharing music, choose Lite, Core or OSTFP according to what the recipient needs. The individual version fields matter when implementing a reader or writer, or exchanging files with older software.

- **Added or revised in OSTF 6.0** — For example, the project rules specify when two filenames resolve to conflicting paths inside a package (D6-111). Changes adopted in this edition belong here.
- **Inherited from OSTF 5.4** — For example, you can still share a chord progression in Lite. Its earlier meaning carries forward. An older application may support that operation while being unable to open an entire 6.0 project.

Proposals awaiting adoption, including OSTF Tools, carry a draft label.

OSTF 5.4 introduced Lite and 6.0 retains it. Core is the longstanding .ostf format, already documented in 5.3.

Core 5.3, 5.4 and 6.0 all have this resource field. For standalone migration, the Python SDK reports 5.3 as an unsupported source and blocks a 5.4 conversion with unverified external resources. The original score and its media folder remain available.

Checking the WAV and migrating the score are separate operations. For standalone Core 5.4 with a recording, the existing score-only migration reports `standalone-resource-unverified` at `/resources/0` even after the host has matched the WAV. That migration takes only the score bytes. The original score and its folder can still be opened together. A score with no resource declarations can take the supported migration route.

The development SDK can also migrate an older standalone score with its recordings in one call. For Daybreak, give the converter the 5.4 score and the bytes of the chosen WAV under the ID `daybreak.preview`. It returns a Core 6.0 score whose URI still points to `song/base.wav`. Save the new score beside the original, or copy both the score and its recording folder together. The sample keeps its result in memory.

[Daybreak · Core 5.4](../examples/sdk/workshop/daybreak-legacy.ostf) · [JavaScript](../examples/sdk/workshop/upgrade-with-media.mjs) · [Python](../examples/sdk/workshop/upgrade-with-media.py)

<details>
<summary>For reader and writer developers: file identifiers and migration</summary>

| File or task | Values to read from the file | What the reader decides |
|---|---|---|
| Lite chord chart | `format: "OSTF-Lite"`, `version: "1.0.0"` | How to read the chart |
| Standalone Core score | `format: "OSTF"`, `version: "6.0.0"` | Which score structure and semantics apply |
| OSTFP project for 6.0 | `packageVersion: "2.0.0"`, `score.version: "6.0.0"` | How to read the packing list and the score it declares |
| Opening a legacy 5.4 project | `packageVersion: "1.4.0"`, `score.version: "5.4.0"` | How to open an existing package under its original rules |

Separate identifiers let the packing list evolve while the score keeps its own interpretation. To take a Lite 1.0.0 chart into a 6.0 project, expand it to Core 5.4.0, then explicitly migrate the score to Core 6.0.0. Editing a version string alone would label the contents with the wrong reading rules. The SDK release number identifies the software library. [Published specification](read/en/spec/6.0/SPECIFICATION.md) · [Document compatibility table](read/en/spec/6.0/CONFORMANCE_AND_VERSIONING.md)

</details>

<details>
<summary>Versions of these two samples</summary>

`a-path-into-the-chorus.ostfp` uses Core 6.0.0 and Manifest 2.0.0. `04-portable-dsp.ostfp` uses Core 5.4.0 and Manifest 1.4.0.

</details>
