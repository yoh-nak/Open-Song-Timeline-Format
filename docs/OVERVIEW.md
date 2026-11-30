# How OSTF fits together

[![English](images/nav/lang-en.svg)](OVERVIEW.md) [![日本語](images/nav/lang-ja.svg)](OVERVIEW.ja.md) [![Español](images/nav/lang-es.svg)](OVERVIEW.es.md) [![简体中文](images/nav/lang-zh.svg)](OVERVIEW.zh.md)

To send four bars of chords to a bandmate, start with **Lite**. To exchange the exact position of each note and lyric, use a **Core** score. To reopen the song with its recordings and mixer settings in another DAW, send an **OSTFP** project. **OSTF Tools** lets a compatible host discover an editor and negotiate changes to a selection.

![Map of song documents, production layers and application contracts](images/ostf-overview-en.svg)

<a id="一つの曲で選ぶ--follow-one-song"></a>

## One song, five tasks

| Task | What to use |
|---|---|
| [Send Am–F–C–G](guides/en/score.md#lite) | Lite carries the chord names and their positions. Expand Lite 1.0.0 to Core 5.4.0; explicitly migrate if the host needs Core 6.0.0. |
| [Hear a different take on the repeat](guides/en/score.md#visit-note-window) | Core associates each visit to a bar with its playback position and the selected take. |
| [Open a vocal recording in another DAW](read/en/examples/README.md) | OSTFP carries the score, companion documents and declared assets. Look up their locations in the manifest. |
| [Change the accents in a chorus](read/en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) | A tool proposes a change. The host checks the target and current state, commits it and saves the edited score. |
| [Ask AI for a bass fill in one section](guides/en/sessions.md#arrange) | Send the allowed range, compare the returned candidates and adopt one. The selected generation engine produces the music. |

<a id="file-structure"></a>

## Files, runtime and SDKs

### Two JSON documents

![Two JSON documents](images/structure/song-json.svg)

The Lite chart and the Core score are separate JSON roots. In the Lite example, the first bar’s chord is `sections[0].chords[0]` (`"Am"`). In the Core example, `harmony.chords[0]` gives the chord’s position and duration in ticks. `tracks[0].clips[0].notes[0]` contains the first melody note. The SDK expands Lite 1.0.0 to Core 5.4.0. A separate migration produces Core 6.0.0.

[four-bars.ostfl.json](../examples/sdk/four-bars.ostfl.json) · [a-path-into-the-chorus.ostf](../examples/6.0/a-path-into-the-chorus.ostf)

### The project directory inside an OSTFP

![The project directory inside an OSTFP](images/structure/project-members.svg)

In the 6.0 example, `manifest.json` points to `score.ostf` through `score.path` and records its SHA-256. In the larger 5.4 fixture, `documents[]` lists the production and DSP documents, `assets[]` lists the WAV and filter coefficients, and `bindings[]` connects a document’s resource ID to a declared asset. Follow those declarations when opening another project.

[a-path-into-the-chorus.ostfp](../examples/6.0/a-path-into-the-chorus.ostfp) · [04-portable-dsp.ostfp](../examples/5.4/04-portable-dsp.ostfp)

### Follow a note edit and an audio render

![Follow a note edit and an audio render](images/structure/host-and-storage.svg)

Suppose a tool raises a note’s velocity from 80 to 96. Audition changes the playback event. To save the edit, the host checks the project, selection and revision, accepts the proposal in an undoable transaction and writes 96 into the score. Another reader can play the saved note even if the tool is missing.

Reopening the *tool chain* is a different operation. The optional Tools draft reuses Production Session device order, instance IDs, bypass and supported settings. The host preserves a missing device’s state and reports the unavailable stage. Representation of additional pre-instrument note chains is still under discussion. For DSP, the 5.4 example’s `devices[0].portableDspGraphId` selects a graph in `dsp.json`. The graph describes signal processing. A compatible renderer consumes PCM and produces samples that can be saved as an audio asset.

[Tools contract (draft)](read/en/spec/6.0/OSTF_TOOLS_DRAFT.ja.md) · [renderPortableDspSerial](read/en/sdk/reference/typescript/audio.md#renderportabledspserial) · [render_portable_dsp_serial](read/en/sdk/reference/python/audio.md#render_portable_dsp_serial)

### Which language API should I use?

![Which language API should I use?](images/structure/sdk-operations.svg)

TypeScript and JavaScript use the same npm package. Python exposes corresponding music operations through its own package. The C++ and Rust previews cover narrower native use cases. In the Tools row, C++ discovers a VST3 interface while the TypeScript/JavaScript and Python APIs negotiate operations with a known tool. The DSP example renders supported serial graphs.

[TypeScript · expandLite](read/en/sdk/reference/typescript/migrate.md#expandlite) · [JavaScript · openProject](read/en/sdk/reference/javascript/archive.md#openproject) · [Python · negotiate_draft_tool](read/en/sdk/reference/python/tools.md#negotiate_draft_tool) · [C++ · IToolDiscovery](read/en/sdk/reference/cpp/tools.md#itooldiscovery) · [Rust · inspect_score_overview](read/en/sdk/reference/rust/score.md#inspect_score_overview)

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
