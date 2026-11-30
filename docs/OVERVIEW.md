# How OSTF fits together

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

To send four bars of chords to a bandmate, start with **Lite**. To exchange the exact position of each note and lyric, use a **Core** score. A standalone **Core (.ostf)** file can travel with a recording folder. The score records the relative path. An **OSTFP** project can bundle the score, production documents and media into one file. **OSTF Tools** lets a compatible host discover an editor and negotiate changes to a selection.

![Map of song documents, production layers and application contracts](images/ostf-overview-en.svg)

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

[four-bars.ostfl.json](../examples/sdk/four-bars.ostfl.json) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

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

**Start with the feature you want and the language of the app you will change.** For a song picker, use the C++ preview in a C++ app or the Rust preview in a Rust app. Either can do the job on its own. Running the app on a desktop or a server is a separate choice.

![Choose an SDK for the app you are building](images/structure/sdk-operations.svg)

| Feature to build | SDK and first step |
|---|---|
| Show the notes in selected bars in an editor | **TypeScript / JavaScript**. On Node.js 22 or later, read the notes in the selected range and use their positions and pitches to draw a piano roll. The current package declares support for Node.js. Browser-only deployment has yet to be verified. |
| Give an arranger a list of notes from selected bars | **Python**. On Python 3.11 or later, read the same notes and print the fields you need from a script on your computer or server. |
| Preview a project before opening it in a C++ DAW | **C++ preview**. Read an `.ostfp` from the song picker and display the title and tracks. If your host also needs to discover external OSTF Tools components, the C++ preview includes the draft VST3 discovery interface. |
| Make the songs in a Rust catalog searchable | **Rust preview**. Read the title and track names from an `.ostf`, then add them to your app’s search index. The SDK supplies the score data. |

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

Bind input material, the editable range and returned candidates. Adoption records which candidate became part of the project. [Guide](read/en/sdk/reference/python/generation.md)

<a id="tools"></a>

### OSTF Tools

This optional draft covers discovery, capability negotiation and edit proposals. Committed edits remain ordinary score data. Plugin Context and VST3 discovery have distinct contracts. [Guide](read/en/sdk/reference/python/tools.md#negotiate_draft_tool)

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
