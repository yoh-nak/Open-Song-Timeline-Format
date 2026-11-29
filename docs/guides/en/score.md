# Exchange a chord chart or a vocal part

[![English](../../images/nav/lang-en.svg)](score.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/score.md) [![Español](../../images/nav/lang-es.svg)](../es/score.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/score.md)

Use a four-bar Lite chart for a keyboard app, or a Score with explicit phoneme and note links for a vocal editor. Each recipe stands on its own.

[![Sessions & AI](../../images/nav/sessions-en.svg)](sessions.md) [![Audio editing](../../images/nav/audio-en.svg)](audio.md)

## Choose a task

- [Pass around a four-bar chord chart](#lite)
- [Share the harmony between guitar and piano](#harmony)
- [Send lyrics and notes to a vocal editor](#handoff)

<a name="setup"></a>

### Set up the examples

Download the package for your language into your checkout and run its command there. Use Node.js 22 or later, or a virtual environment with Python 3.11 or later. [Release downloads](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

Run examples from the checkout root. Save JavaScript examples as a Node.js ES module (`.mjs`). The Python installation provides the `ostf-validate` command used in these guides.

<a name="lite"></a>

## Pass around a four-bar chord chart

For rehearsal, a bandmate only needs the four bars. A Lite file can carry their chord symbols, meter and order without any recorded tracks.

![Am, F, C and G become Core events at ticks 0, 3840, 7680 and 11520.](../../images/workflows/lite.svg)

*Am, F, C and G become Core events at ticks 0, 3840, 7680 and 11520.*

**Implementation**　Read `sections[0].chords` directly, or call `expandLite` / `expand_lite` with an event budget for timed events. Lite 1.0.0 expands to Core 5.4.0. Migrate explicitly if a consumer requires 6.0. On the way back to Lite, inspect the conversion loss report.

### Try it · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl.json");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl.json").read_bytes()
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

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [lite-expansion.md](../../../examples/sdk/lite-expansion.md)

<a name="harmony"></a>

## Share the harmony between guitar and piano

A guitarist can read Am while a piano app voices the same chord under a melody. Both can agree on exactly where it changes.

![The four chord labels travel together. The receiving player chooses a voicing.](../../images/workflows/harmony.svg)

*The four chord labels travel together. The receiving player chooses a voicing.*

**Implementation**　Read `id`, `start`, `duration` and `label` from `harmony.chords`, together with `ppq`, meter and tempo. Keep authored keys, scales and section boundaries. To exchange a particular inversion or comping rhythm, include its notes on a track. A chord label leaves those choices open.

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json)

<a name="handoff"></a>

## Send lyrics and notes to a vocal editor

In the example, the singer enters in bar two on three vowels. A vocal editor can import the words, IPA tokens and intended pitches together.

![An explicit alignment joins lyric unit u1 to note n1. A note starts relative to its clip.](../../images/workflows/handoff.svg)

*An explicit alignment joins lyric unit u1 to note n1. A note starts relative to its clip.*

**Implementation**　Open the Score with `openProject` / `open_project`. Resolve both `unitIds` and `noteIds` in each `lyrics.alignments` entry. Where `voiceId` is present, check the voice's track and lyric document. Send the target app its text, phonetic alphabet, pitch, duration and song-relative time. Preserve many-to-many links for melismas.

### Try it · Python

```python
import json
from pathlib import Path
from ostf_sdk import inspect_native_core_candidate

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
handle = inspect_native_core_candidate(source, 65536)
score = json.loads(handle.original.copy_bytes())
units = {u["id"]: u for u in score["lyrics"]["units"]}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for track in score["tracks"] for clip in track["clips"] for n in clip["notes"]}
for link in score["lyrics"]["alignments"]:
    print([units[u]["phonetics"][0]["symbols"] for u in link["unitIds"]],
          [notes[n] for n in link["noteIds"]])
```

The first row gives vowel `a`, song tick 3840, duration 960 ticks and MIDI pitch 60. These are inputs to a vocal editor.

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## Further reading

[![API reference](../../images/nav/api-en.svg)](../../../sdk/API_REFERENCE.md) [![Download](../../images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
