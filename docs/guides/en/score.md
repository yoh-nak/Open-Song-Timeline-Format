# Exchange a chord chart or a vocal part

[![English](../../images/nav/lang-en.svg)](score.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/score.md) [![Español](../../images/nav/lang-es.svg)](../es/score.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/score.md)

[![Install SDK](../../images/nav/install-en.svg)](start.md) [![Build with AI](../../images/nav/build-en.svg)](build.md)

Use a four-bar Lite chart for a keyboard app, or a Score with explicit phoneme and note links for a vocal editor. Each recipe stands on its own.

A chord viewer can stop at the Lite chord labels. A pronunciation editor can stop after resolving notes and syllables. Both can work without recorded audio.

[![Sessions & AI](../../images/nav/sessions-en.svg)](sessions.md) [![Audio editing](../../images/nav/audio-en.svg)](audio.md) [![Listening lab](../../images/nav/lab-en.svg)](workshop.md#song)

## Choose a task

- [Pass around a four-bar chord chart](#lite)
- [Share the harmony between guitar and piano](#harmony)
- [Send lyrics and notes to a vocal editor](#handoff)
- [Read the lyrics for a selected vocal passage](#lyric-window)
- [Read the consonant before a note](#phoneme-window)
- [Read the MIDI messages under a held note](#midi-messages)

<a name="setup"></a>

### Set up the examples

The illustrated installation exercise shows the download, virtual environment and successful output in a standalone `ostf-lab` folder. For the examples in this chapter that use paths under `examples/sdk/`, use the checkout instructions below. [Illustrated installation](start.md#download)

Download the package for your language into your checkout and run its command there. Use Node.js 22 or later, or a virtual environment with Python 3.11 or later. [Release downloads](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.6.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

Run examples from the checkout root. Save JavaScript examples as a Node.js ES module (`.mjs`). The Python installation provides the `ostf-validate` command used in these guides.

<a name="note-window"></a>

### Read the notes under a piano-roll selection

Select a window across the bar line of this two-bar melody. The green notes have MIDI pitches 60, 67 and 64. Pitch 55 ends exactly at the left edge; pitch 72 starts at the right edge. Both fall outside the window. Run these snippets at the checkout root. Both return the three pitches in authored order, with full note gates measured from the start of the song.

![Three green notes overlap ticks 3600–4320. The two gray notes only touch a selection boundary.](../../images/workshop/lite-note-window.svg)

```js
import { readFileSync } from 'node:fs';
import { readLiteNoteWindow } from 'ostf-sdk-development';
const data = readFileSync('examples/sdk/note-window/phrase.ostfl');
const notes = readLiteNoteWindow(data, 3600, 4320, 65536, 128);
console.log(notes.map(n => n.pitch));
```

```python
from pathlib import Path
from ostf_sdk import read_lite_note_window
data = Path('examples/sdk/note-window/phrase.ostfl').read_bytes()
notes = read_lite_note_window(data, 3600, 4320, 65536, 128)
print([n.pitch for n in notes])
```

[Lite JSON](../../../examples/sdk/note-window/phrase.ostfl) · [SVG / Python](../../../examples/sdk/note-window/draw.py) · [API](../../read/en/sdk/API_REFERENCE.md#read-a-lite-note-window)

<a name="first-chart"></a>

### Optional exercise: read a four-bar chord chart

After installing the SDK, try reading a chord progression. Save the chart and the reader for your chosen language in `ostf-lab` using the links below. On GitHub file pages, choose **Download raw file**.

[Four-bar Lite chart](../../../examples/sdk/four-bars.ostfl) · [JavaScript example](../../../examples/sdk/first-chart/chart.mjs) · [Python example](../../../examples/sdk/first-chart/chart.py)

**Node.js**

```sh
node chart.mjs four-bars.ostfl
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe chart.py four-bars.ostfl
```

**Python · macOS / Linux**

```sh
.venv/bin/python chart.py four-bars.ostfl
```

The last row should be `11520 G`. If the chart is elsewhere, replace `four-bars.ostfl` with the path to that file.

<a name="lite"></a>

## Pass around a four-bar chord chart

For rehearsal, a bandmate only needs the four bars. A Lite file can carry their chord symbols, meter and order without any recorded tracks.

![Am, F, C and G become Core events at ticks 0, 3840, 7680 and 11520.](../../images/workflows/lite.svg)

*Am, F, C and G become Core events at ticks 0, 3840, 7680 and 11520.*

**Implementation**　Read `sections[0].chords` directly, or call `expandLite` / `expand_lite` with an event budget for timed events. Lite 1.0.0 expands to Core 5.4.0. Migrate explicitly if a consumer requires 6.0. On the way back to Lite, inspect the conversion loss report.

![Four-bar Lite chart → sections\[\].chords → Show the labels in a chart reader / Expand to timed Core events with the SDK](../../images/implementation/en/lite.svg)

[Open the six-bar Lite chart and its expanded Score](workshop.md#song)

### Try it · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl").read_bytes()
core = expand_lite_bytes(data, 65536, 128).core
print([(c["start"], c["label"]) for c in core["harmony"]["chords"]])
```

Both bindings return the same four positions and labels.

```text
0  Am
3840  F
7680  C
11520  G
```

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [lite-expansion.md](../../read/en/examples/sdk/lite-expansion.md)

### Integrate just Lite conversion

A chord viewer can read the labels in `sections[].chords` directly. An app that needs timed notes or chords can inspect the installed SDK's Lite conversion offer first.

```python
import json
from ostf_sdk import describe_capabilities

profile = json.loads(describe_capabilities())
offer = next(o for o in profile["offers"] if o["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["module"], claim["moduleVersion"], claim["featureIds"])
```

SDK 0.6.0 prints `lite 1.0.0 ['lite.expand', 'lite.collapse']`. This claim covers standalone Lite and Core. The example loads no OSTFP assets or singing engine.

[Try a two-bar song in 3/4](../../read/en/examples/sdk/lite-expansion.md) · [practice.ostfl](../../../examples/sdk/practice.ostfl)

<a name="lite-projection"></a>

### Keep the original song when a Lite export is refused

The four chords Am, F, C and G fit in Lite. The rehearsal score also has a subtitle and a song-level list of languages. Suppose the musician authorizes dropping only the subtitle. The SDK stops at /song/languages and identifies the original Core file by its URI, length and SHA-256. The report has policy allow-loss, status rejected and no output artifact. Keep using the original until the musician decides which information may be omitted.

[rehearsal.ostf](../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../examples/sdk/lite-projection/inspect.py)

### Export four chords from a score-only project

The band needs the four chords stored in the project. Open the example and authorize omission of the song subtitle and language list. The SDK returns the Lite chart and records both omissions inside the score member. The source fingerprint identifies the whole project. If a recording or production document is present, keep the project and review the refusal report.

![The project keeps the rehearsal subtitle and languages. The four chord symbols appear in both files.](../../images/workflows/lite-projection.svg)

[rehearsal.ostfp](../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../examples/sdk/lite-projection/list-omissions.mts) · [JavaScript](../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../examples/sdk/lite-projection/project.py)

Before showing an export action, read the local SDK capability profile. Choose the Core offer for a standalone score and the OSTFP offer for a project. Both offers are bounded. Inspect the selected input and the converter report before treating a chart as shareable.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

In a JavaScript editor the musician can open another song while a Lite conversion is running. Its report keeps the input and output URIs supplied when that export started, including when the host exposes them through getters. Match the completed chart to the source fingerprint in that report.

### Show the duration of a selection in a Rust editor

The example file has 960 ticks per quarter note. The first beat at 62.5 BPM lasts 0.96 seconds. The next beat at 125 BPM lasts 0.48 seconds. The Rust preview reports 1.44 seconds when you select both beats. The calculation follows source score ticks. A repeated passage in a performance plan has its own playback positions.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

![Each beat spans 960 ticks. At 62.5 BPM the first lasts twice as long as the second beat at 125 BPM.](../../images/workflows/selection-time.svg)

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs) · [Core](../../../examples/sdk/decimal-clocks.candidate.ostf)

#### Place a selection on the audio sample grid

At 44,100 Hz the first beat in this file spans 42,336 frames and the second spans 21,168. Together they occupy 63,504 frames. Selecting only the first tick yields 441/10 frames (44.1). A host can keep the fraction until it needs an integer boundary for a waveform or buffer.

```

When aligning a waveform with the saved score, pass the original Core bytes to ostfElapsedSourceSampleFrames. At 480 ticks per quarter note, 120.1 BPM and 44,100 Hz, the first tick lasts exactly 55125/1201 sample frames. Rust returns the same fraction from elapsed_sample_frames. If your C++ editor has already changed the tempo in memory, use ostfElapsedSampleFrames on that overview to measure the edited value.

```sh
selection_frames examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

[selection_frames.cpp](../../../examples/sdk/selection_frames.cpp)sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```


<a name="harmony"></a>

## Share the harmony between guitar and piano

A guitarist can read Am while a piano app voices the same chord under a melody. Both can agree on exactly where it changes.

![The four chord labels travel together. The receiving player chooses a voicing.](../../images/workflows/harmony.svg)

*The four chord labels travel together. The receiving player chooses a voicing.*

**Implementation**　Read `id`, `start`, `duration` and `label` from `harmony.chords`, together with `ppq`, meter and tempo. Keep authored keys, scales and section boundaries. To exchange a particular inversion or comping rhythm, include its notes on a track. A chord label leaves those choices open.

![Core harmony and sections → Read bar positions and chord IDs → Guitar chooses its own fingering / Send notes for an exact inversion](../../images/implementation/en/harmony.svg)

[Hear piano and bass share a progression](workshop.md#song)

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl)

<a name="handoff"></a>

## Send lyrics and notes to a vocal editor

In the example, the singer enters in bar two on three vowels. A vocal editor can import the words, IPA tokens and intended pitches together.

![An explicit alignment joins lyric unit u1 to note n1. A note starts relative to its clip.](../../images/workflows/handoff.svg)

*An explicit alignment joins lyric unit u1 to note n1. A note starts relative to its clip.*

**Implementation**　Open the Score with `openProject` / `open_project`. Resolve both `unitIds` and `noteIds` in each `lyrics.alignments` entry. Where `voiceId` is present, check the voice's track and lyric document. Send the target app its text, phonetic alphabet, pitch, duration and song-relative time. Preserve many-to-many links for melismas.

![Lyric unit u1 and IPA a + Note n1 and clip start tick → alignment1 joins the two IDs → Pass phoneme, pitch and onset to the vocal editor](../../images/implementation/en/handoff.svg)

[Compare the sung syllables with their source Score](workshop.md#voice)

### Try it · Python

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_members=10, max_expanded_bytes=65536)
score = json.loads(open_project(source, limits).original.copy_bytes())
tempo = score["timeline"]["tempoChanges"]
if len(tempo) != 1 or tempo[0]["at"] != 0:
    raise ValueError("This example requires a constant tempo from tick zero.")
ms_per_tick = 60000 / (tempo[0]["bpm"] * score["ppq"])

lyrics = score["lyrics"]
voice = next(v for v in lyrics["voices"] if v["id"] == "voice1")
track = next(t for t in score["tracks"] if t["id"] == voice["trackId"])
phrases = {p["id"] for p in lyrics["phrases"] if p["documentId"] == voice["documentId"]}
units = {u["id"]: u for u in lyrics["units"] if u["phraseId"] in phrases}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for clip in track["clips"] for n in clip["notes"]}
for link in lyrics["alignments"]:
    if link.get("voiceId") == voice["id"]:
        words = [(units[u]["text"], units[u]["phonetics"]) for u in link["unitIds"]]
        events = [(pitch, round(start * ms_per_tick), round(length * ms_per_tick))
                  for start, length, pitch in (notes[n] for n in link["noteIds"])]
        print(words, events)
```

This fixture has a constant tempo. Its first row gives あ, IPA `a`, MIDI 60, onset 2500 ms and duration 625 ms. The lyric units and notes remain grouped, retaining the original alignment even across several notes. For a tempo map, integrate each interval using its own tempo.

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## Further reading

[![API reference](../../images/nav/api-en.svg)](../../read/en/sdk/API_REFERENCE.md) [![Download](../../images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/en/spec/6.0/SPECIFICATION.md) · [SDK](../../../sdk/SCOPE.json)

## Read a Core selection

Select source ticks 360–600 in this two-track Core 6.0.0 song. The saved melody Comp spans ticks 240–720. The query also returns two rhythm notes.

![Full gates and selected interval](../../images/workshop/core-note-window.svg)

[JavaScript](../../../examples/sdk/core-note-window/read.mjs) · [Python](../../../examples/sdk/core-note-window/read.py) · [API](../../../sdk/reference/README.md)

<a id="visit-note-window"></a>

## Display the take chosen on each repeat

Both melody notes start at source tick 240. On the first pass MIDI 67 plays from performance tick 240 to 720, sustaining across the section join at 480. The repeat selects MIDI 60 at performance tick 960 and cuts its gate at 1200.

![Two passes of a phrase on a performance-tick piano roll](../../../sdk/reference/music/visit-notes.svg)

[JavaScript](../../../examples/sdk/visit-note-window/read.mjs) · [Python](../../../examples/sdk/visit-note-window/read.py) · [Core](../../../examples/sdk/visit-note-window/repeat.ostf) · [API](../../read/en/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="visit-parts"></a>

## Rest the rhythm track on the repeat

The first pass has one melody gate and two eligible rhythm notes. A `{"trackId":"rhythm","realization":"silent"}` Part on the second Visit rests the rhythm while the alternate melody still starts at tick 960 and ends at 1200. The lighter percussion hit has a probability of 0.5.

![The second pass rests the rhythm and keeps the alternate melody in time](../../../sdk/reference/music/visit-parts.svg)

~~~sh
node examples/sdk/visit-note-window/read.mjs examples/sdk/visit-note-window/rest-on-repeat.ostf
python examples/sdk/visit-note-window/read.py examples/sdk/visit-note-window/rest-on-repeat.ostf
~~~

[Score](../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [API](../../read/en/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="format-exchange"></a>

## Exchanging OSTF with MIDI 2.0, DAWproject and MusicXML

<a id="exchange-midi2"></a>

### OSTF and MIDI 2.0 in both directions

![OSTF and MIDI 2.0 in both directions](../../images/structure/exchange-midi2.svg)

Core describes the song. MIDI 2.0 Channel Voice uses UMP for performance messages. A MIDI Clip File stores timed UMP. The proposed exporter adds clip and note offsets, emits Note On/Off, maps the logical bus to a configured Group and Channel, and scales velocity according to MIDI Association rules. Import pairs messages, converts to a selected PPQ and reports rounding, ambiguous overlaps and attributes that Core cannot express. Preserve the source UMP if needed. The SDK converter is unverified.

[MIDI Association · UMP / MIDI 2.0](https://midi.org/midi-2-0-protocol) · [Bit scaling](https://midi.org/midi-2-0-bit-scaling-and-resolution) · [MIDI Clip File / Profiles](https://midi.org/the-state-of-midi-2-0-high-resolution-performance-and-the-rise-of-profiles-update-feb-2026)

<a id="exchange-expression"></a>

### From performance markings to sound

![From performance markings to sound](../../images/structure/exchange-expression.svg)

Resolve the Visit, voice and note. Map a weak attack to velocity, or an ongoing gesture to a supported controller. Map cents to per-note pitch only with a known receiver and range. Phonemes, breaths and vocal techniques can be handed to a compatible singing engine for WAV rendering. Keep authored values and report approximations by original ID.

<a id="exchange-dawproject"></a>

### OSTFP to DAWproject

![OSTFP to DAWproject](../../images/structure/exchange-dawproject.svg)

Proposed adapter. Map Core tracks to Arrangement lanes, notes and clips. Resolve Production channels, sends, automation, WAV and plugin state through the Manifest. Convert Score ticks to quarter-note units and audio frame offsets using the sample rate. Validate project.xml, reopen it in the receiving DAW and compare routes and clip positions. Report unsupported information.

[DAWproject format](https://github.com/bitwig/dawproject) · [Project.xsd](https://github.com/bitwig/dawproject/blob/main/Project.xsd)

<a id="exchange-musicxml"></a>

### OSTF to MusicXML

![OSTF to MusicXML](../../images/structure/exchange-musicxml.svg)

Existing Notation mappings use parts, voices, measures and written events. Choose divisions that represent rational timing exactly, then map ties, lyrics and directions. Core-only export needs policies for spelling, voice allocation and quantization. On import, preserve the original and report unsupported mappings. SDK conversion remains unverified.

[MusicXML 4.0 · Notation basics](https://www.w3.org/2021/06/musicxml40/tutorial/notation-basics/)

<a id="exchange-notation-control"></a>

### Which marks belong in a global lane?

![Which marks belong in a global lane?](../../images/structure/exchange-notation-control.svg)

Show shared tempo and repeats in a global view. Dynamics and hairpins can be scoped to a part or voice. Preserve the printed sign in Notation and resolve playback separately. Proposed first checks include a local hairpin, dotted quarter = 90 alongside 135 quarter-note BPM, and an ending mapped to a finite Visit sequence. This proposal adds no schema fields.

The three-measure example tests a flute-only crescendo, two numbered endings, and a separate playback tempo. A printed dotted quarter = 90 stays visible even when the file explicitly requests 108 quarter-note BPM for playback. [MusicXML fixture and playback diagram](../../../examples/sdk/musicxml-playback/README.md)

Use the reference reader to see where an initial playback tempo came from and which inputs need further handling. [Initial tempo reader and diagnostics](../../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

Preview a tempo import into an existing Core score to see what can be added or reused and where the values conflict. [Tempo import preview](../../../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

Generate a standalone Core candidate after checking both original files against the preview digests. [Generate and reopen a Core candidate](../../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

See how the reference host preserves another editor's title during tempo import and restores both saved states with Undo and Redo. [Conditional Save and Undo](../../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

For an OSTFP with local assets and static routing, preview which member hashes change when the tempo is imported. [OSTFP candidate and reference diagram](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

The OSTFP reference host can detect a competing Manifest edit and reopen the same WAV and routing after Undo or Redo. [OSTFP Save, Undo and Redo](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

A native recording region can start later in seconds at a slower tempo while keeping the same source frames. [Native Audio Region tempo comparison](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

Use the read-only timing report to review which source frames the region will reach and how much silent tail the proposed tempo leaves. [Review a recording before tempo import](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

Review every recording in the project and record acceptance of the exact timing report and WAVs. [Review and accept multiple recordings](../../../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

Check the saved OSTFP and the DAW's isolated audio after saving and undoing a tempo change. [Check a DAW tempo capture](../../../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

Generate an OSTFP candidate after explicitly accepting the recording's timing changes. The same source ticks and frame window carry over. [Stage the accepted recording tempo](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate) · [Compare Save and Undo across hosts](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

[MusicXML · Wedge](https://www.w3.org/2021/06/musicxml40/musicxml-reference/examples/wedge-element/) · [MusicXML · Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="exchange-plugin-state"></a>

### Restoring third-party plug-in state

![Restoring third-party plug-in state](../../images/structure/exchange-plugin-state.svg)

Production stores ordered devices, plug-in identity, stateAssetId and automation. The OSTFP Manifest binds state to file bytes. Verify the state and compatible plug-in before loading. Preserve state under the declared unavailable policy, and use a declared fallback when applicable. Byte identity and audio reproduction require separate evidence.

<a id="vocal-arrangement"></a>

## How OSTF represents a vocal arrangement

![How OSTF represents a vocal arrangement](../../images/structure/vocal-data-lanes.svg)

The lead sings one “Sa” across D4 and F4. A backing voice has its own notes, words and controls. Core stores display text in `lyrics.units[].text` and connects it to notes and voices with `lyrics.alignments[]`. A Chorus declaration groups Vocal declarations using `memberTrackIds`. Each Vocal declaration points to a `voiceId`. Pronunciation and phonetics describe the reading. `phonemeEvents[]` gives individual sounds their times, including a consonant before a note. Performance events use clip-relative ticks.

<a id="vocal-expression-controls"></a>

## What vocal expression can describe

![What vocal expression can describe](../../images/structure/vocal-expression-controls.svg)

`pitchCurves[]` stores offsets in cents relative to the target note. `expressionCurves[]` describes dynamics, breathiness, tension, brightness and voicing as separate 0–1 curves. `techniques[]` describes gestures such as scoop, fall, vibrato, legato, falsetto and whisper. `breathEvents[]` marks discrete inhales and exhales. A compatible singing engine interprets these instructions. The SDK examples read lyric alignment and timed phonemes.

[lyric-window](#lyric-window) · [phoneme-window](#phoneme-window)

<a id="vocal-editor-exchange"></a>

## Taking a song into Synthesizer V or VOCALOID

![Taking a song into Synthesizer V or VOCALOID](../../images/structure/vocal-editor-exchange.svg)

Proposed adapter design. Native project export and editor round trips remain unverified. Synthesizer V Studio 2 Pro can import MIDI or use its public scripting API for note groups, pitch, onset and duration in blicks, lyrics and supported phonemes. VOCALOID6 and 7 can import MIDI with tempo, meter and lyric encoding options. Review phonemes, pitch, vibrato and expression in the destination editor. Save `.svp` in Synthesizer V, `.vpr` in VOCALOID6, or `.vprx` in VOCALOID7. Supported `.vsqx` files are an existing import option. Preserve syllable continuations, check negative phoneme offsets and compare harmony and timing with the selected voicebank. Report unsupported curves or techniques by source ID and retain the source OSTF.

[Synthesizer V Studio 2 Pro](https://sv2.docs.dreamtonics.com/en/project) · [Dreamtonics Note API](https://resource.dreamtonics.com/scripting/Note.html) · [VOCALOID6](https://rsc-net.vocaloid.com/assets/pdf_files/bb/VOCALOID_Reference_Manual_ENG.pdf#page=15) · [VOCALOID7](https://rsc-net.vocaloid.com/assets/pdf_files/cc/VOCALOID_Reference_Manual_ENG.pdf#page=15)

<a id="lyric-window"></a>

## Read the lyrics for a selected vocal passage

A vocal editor can open the chorus and show which notes share a syllable. In the example, one “Ah” spans D4 and F4. The next E4 has no lyric.

![D4 and F4 share “Ah”. E4 is unassigned.](../../../sdk/reference/music/lyric-window.svg)

Selecting ticks 4800–6720 returns F4 and E4. The alignment still names D4 and F4, so the editor can show that F4 continues “Ah”. Look up each unit by ID. Unit and note lists can have different lengths.

Pass the standalone Core 6.0.0 bytes, track ID, start and end in Source Ticks, input byte limit and traversal budget. The start is inclusive and the end exclusive. Overlapping saved notes keep their original start and end.

```js
const { notes, alignments, unitText } =
  readCoreLyricWindow(score, "lead", 4800, 6720, 65536, 2000);
console.log(notes.map(n => n.id));                  // ["lead.f", "lead.e"]
console.log(unitText[alignments[0].unitIds[0]]);    // "Ah"
```

```python
part = read_core_lyric_window(score, "lead", 4800, 6720, 65536, 2000)
print([n.id for n in part.notes])                  # ['lead.f', 'lead.e']
print(part.unit_text[part.alignments[0].unit_ids[0]])  # Ah
```

This read-only query follows the saved Comp on the source timeline. Clip Choices are unsupported. Invalid bounds, missing references and exhausted limits produce SDK diagnostics. A singing engine supplies pronunciation and audio.

[chorus.ostf](../../../examples/sdk/lyric-window/chorus.ostf) · [JavaScript / TypeScript](../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../examples/sdk/lyric-window/read.py)

<a id="phoneme-window"></a>

## Read the consonant before a note

A singer starts the s of “Sa” before the chorus downbeat. The clip starts at tick 3840. The written s starts 120 ticks earlier, at 3720, and ends at 3880. The vowel a follows from 3880 to 4440.

![Read the consonant before a note](../../../sdk/reference/music/phoneme-window.svg)

Select [3800, 3960) to find both events. Each row keeps the full interval, the signed clip offset, the alphabet and symbol, the lyric unit ID and any written note ID, namespace and order. Add the clip start to the offset to obtain the score start.

```js
const events = readCorePhonemeWindow(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000);
console.log(events.map(e => [e.symbol, e.startTick]));  // [["s", 3720], ["a", 3880]]
```

```python
events = read_core_phoneme_window(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000)
print([(e.symbol, e.start_tick) for e in events])  # [('s', 3720), ('a', 3880)]
```

Events are sorted by score start. At a shared start, explicit orders must be distinct and present on every event. If all omit order, the SDK retains file order for display and the pronunciation order is unresolved. A clip without timed events gives an empty list, even when a lyric has a written pronunciation.

[phrase.ostf](../../../examples/sdk/phoneme-window/phrase.ostf) · [JavaScript](../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../examples/sdk/phoneme-window/read.py)

<a name="midi-messages"></a>

### Read the MIDI messages under a held note

This example requires the SDK 0.7.0 candidate or a newer development build.

Use the development SDK to draw control points for one saved Core clip. CC11 controls expression, channel pressure applies to the channel, and poly pressure carries a key number. A bend of 8192 is centered. The receiver sets the pitch range.

![MIDI messages on a held D4](../../../sdk/reference/music/midi-messages.svg)

In the figure, select source ticks [4800, 6720). The editor shows CC11 at 96, channel pressure at 64, pressure on D4 at 80 and a bend at 10240. The reset to 8192 sits exactly at the right edge and appears in the next window. The note keeps its attack velocity of 80.

[Core](../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../examples/sdk/score-expression/read-midi.py)
