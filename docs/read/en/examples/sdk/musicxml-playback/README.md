# MusicXML notation and playback fixture

[![English](../../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/musicxml-playback/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/musicxml-playback/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/musicxml-playback/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../examples/sdk/musicxml-playback/README.md)


[MusicXML ↔ OSTF · Interactive · Intercambio · Multiple](roundtrip.md)

[Export a melody](export.md)

[Import compatibility · Import compatibility · Compatibilidad de importación](stable-import.md)


[MusicXML notation and playback guide](../../../../../guides/en/score.md#exchange-notation-control)

[Two endings](../../../../../../examples/sdk/musicxml-playback/two-endings.musicxml) is a three-measure MusicXML 4.0 score for flute and cello. [Expected results](../../../../../../examples/sdk/musicxml-playback/expected.json) records the distinctions that an importer will need to preserve. Read it alongside the source score.

```mermaid
flowchart LR
    T["Dotted quarter = 90"] --> M["Notation mark: quarter, one dot, 90"]
    T --> Q["Calculated: 90 × 3/2 = 135"]
    S["MusicXML sound tempo = 135"] --> B["Core playback: 135 quarter-note BPM"]
    H["Flute wedge: first beat only"] --> N["Notation span: flute, staff 1, voice 1"]
    N --> A["Playback intensity pending a mapping"]
    R["Written measures: common bar, 1st ending, 2nd ending"] --> V["Core Visits: 1 → 2 → 1 → 3"]
```

| MusicXML input | OSTF mapping to verify |
| --- | --- |
| `metronome` and `sound tempo` | Preserve the displayed beat in `notation.marks[].tempo`. Use the explicit sound tempo in `timeline.tempoChanges[].bpm`. Quarter-note conversion is recorded separately. |
| Flute `wedge` start and stop | Preserve `notation.spans[]` with voice and staff anchors. The cello remains outside the scope. Leave the playback intensity unresolved until a mapping supplies endpoints and a target. |
| `repeat` and numbered `ending` | Preserve written barlines in `notation.navigation[]`, including the open second bracket. Use `performancePlans[].visits[]` for the unfolded order, keeping each Visit's source position. |

The checker also runs two in-memory variants. All three preserve the printed dotted quarter = 90, which converts to 135 quarter-note BPM. The proposed mapping uses a positive explicit `sound tempo` when present and the printed tempo conversion otherwise.

| MusicXML playback instruction | Selected quarter-note BPM | First measure at 2/4 |
| --- | ---: | ---: |
| `sound tempo="135"` | 135 | 8/9 s |
| `sound tempo="108"` | 108 | 10/9 s |
| No `sound` element | 135 | 8/9 s |

Run after installing the repository's Python SDK.

```sh
python examples/sdk/musicxml-playback/check.py
```

The check reads this fixture's XML and compares it with the authored expectations. It also compares representative note gates from a Core plan built from the derived playback order. The [Python export command](export.md) writes single-staff SDK scores and piano grand staves. General score conversion and playback rendering remain future work. [W3C MusicXML 4.0 reference](https://www.w3.org/2021/06/musicxml40/musicxml-reference/)

<a id="notation-app-export"></a>

## Replay a notation application export

The [authoring input](../../../../../../examples/sdk/musicxml-playback/notation-app-input.musicxml) contains seven quarter notes and two endings. The [captured MusicXML](../../../../../../examples/sdk/musicxml-playback/notation-app-export.musicxml) is the unchanged output of MuseScore Studio 4.7.8 on Windows x64, generated with its `-o` conversion option. The export includes the standard Partwise declaration. Its SHA-256 is `f544ad5ce1b39a031d796ab3488cb49f577bc423708d9ceeee69f552dd7b500e`.

The Python and Node.js conversion checks use this file to verify 108 quarter-note BPM and the measure order 0, 1, 2, 3, 1, 4, 5, 6. Strict staging stops when conversion would omit the metronome layout or the formatting of endings in measures 2 and 4. After explicit approval of the omissions, the bounded conversion writes the opening tempo or the finite repeat plan. The conversion report records the hash of the unchanged export.

The application's [MIDI export](../../../../../../examples/sdk/musicxml-playback/notation-app-playback.mid) after reopening the captured MusicXML provides a separate playback check. At 480 PPQ it contains eight note onsets, one per quarter note, with pitches 60, 62, 64, 65, 62, 67, 69, 71. Its opening tempo is 555,556 microseconds per quarter note, the rounded MIDI value for 108 BPM.

```sh
python -m unittest discover -s examples/sdk/musicxml-playback -p "test_*.py" -k notation_app_export
```

<a id="notation-multipart-export"></a>

### Compare repeats across two parts

MuseScore Studio 4.7.8 exported a piano and cello score with the same repeat and ending instructions in both parts. After import into a copy of the prepared Core score, both SDKs match the pitches and onset ticks of all 16 notes in the application's MIDI export. The repeat conversion preserves the tempo already saved in Core. The tests separately remove the cello's markers and move its forward repeat to an earlier measure. Both controls report `navigation-conflict` and identify P2. [Authoring input](../../../../../../examples/sdk/musicxml-playback/notation-multipart/input.musicxml) · [Captured MusicXML](../../../../../../examples/sdk/musicxml-playback/notation-multipart/export.musicxml) · [Captured MIDI](../../../../../../examples/sdk/musicxml-playback/notation-multipart/playback.mid) · [Prepared Core score](../../../../../../examples/sdk/musicxml-playback/notation-multipart/score.ostf) · [Measured note onsets and hashes](../../../../../../examples/sdk/musicxml-playback/notation-multipart/expected.json)

```sh
python -m unittest discover -s examples/sdk/musicxml-playback -p test_stage_repeat_plan.py -k multipart_notation_export
```

<a id="notation-dawproject-handoff"></a>

### Hand off expanded Visit notes in DAWproject

The reference exporter takes a score-only OSTFP with a fixed finite plan, a single opening tempo and a single opening meter. It proposes one beat-timed MIDI clip per named track. The preview identifies the original archive, resolves the note gates, records any default velocities and lists the omitted score structure. Approve that preview before writing a new DAWproject file. Keep the source OSTFP to edit the repeat instructions and the written score.

```sh
python examples/sdk/export-visit-dawproject.py two-part-repeat.ostfp --plan-id from-musicxml > visit-preview.json
python examples/sdk/export-visit-dawproject.py two-part-repeat.ostfp --plan-id from-musicxml --accept visit-preview.json --output two-part-repeat.dawproject
```

Before saving, inspect the structured refusal on standard output for unsupported MIDI events and note fields. It gives the event or note ID and the JSON Pointer in the original Score. A successful preview reports same-pitch overlaps by track and performed tick. The DAWproject retains both gates. The receiver must still demonstrate that it plays them independently.

Pass the isolate-overlaps option to both preview and export to separate same-pitch overlaps into additional editable tracks. The preview lists the added tracks. Assign a separate instrument instance with the same sound to each lane. In the Windows Transit control, one track retained both note lengths in the project but released the first note at frame 6667. With the split, its release reached the instrument at frame 26667 and the second note released at frame 20000. Both event schedules and each stereo WAV were reproduced after reopening.

The same overlap-isolated DAWproject was imported, saved and reopened by two independent Windows x64 hosts. Both preserved all 17 note gates across three tracks at 108 BPM and 1/4. At PPQ 480, the overlapping C4 notes run from tick 0 to 480 and tick 120 to 360 on separate tracks. The replay rejects a one-tick change to the second release. This comparison covers saved musical data. Instrument delivery and audio were measured separately in one host.

Use the note-delivery verifier after the two-host save and reopen check. It compares events from the selected overlapping pitch with the reviewed score after converting ticks to frames at each host’s sample rate. The capture associates each trace slot with a score track and checks the saved project hashes before comparing note IDs, gate positions and velocity. CLAP was verified with recorded instrument events. VST3 was checked with synthetic input. The verifier reports event delivery only.

Place capture.json in the delivery directory. Include dawprojectSha256, sourceTrackId, pitch and a hosts object keyed by primary or peer. Each host lists protocol, sampleRate, instrumentSha256, tracks in reviewed order and nativeSha256 keyed by before and after. In the host subdirectory, put one trace per track and phase, for example before-0.json and after-0.json for the first track.

```sh
python examples/sdk/check-dawproject-note-delivery.py REOPEN_CAPTURE DELIVERY_CAPTURE
```

A VST3 delivery manifest can require a process mode with requiredProcessMode. Use 0 for realtime, 1 for prefetch or 2 for offline. Each trace reports its observed modes. The captured host’s export used mode 0 and released both C4 notes at the expected frames. It sent the opening Note On one frame late before and after reopen, and the rendered pulse landed on that same frame. The exact delivery check reported the timing difference independently of the requested processing mode.

The delivery verifier can also check a CLAP host that omits note IDs. Set addressing to isolated-instance only when each track uses its own instrument instance. The verifier requires one Note On and one matching Note Off per gate, with the expected port, channel and pitch. Note IDs and per-note expression remain separate capabilities.

For the optional PCM comparison, use the same CLAP binary and sample rate in both hosts. Put the primary stereo Float32 mixes in primary/before.wav and primary/after.wav. Put each peer instance’s Float32 callback output next to its JSON trace with a .f32 extension. The verifier aligns the callbacks to the project clock and sums them. Keep unrelated tracks silent. An offline mix and summed callback output matched exactly across 30000 frames at 48 kHz, both before and after reopening. The peer used a DAWproject import bridge. A control with an extra instrument in the mix failed.

```sh
python examples/sdk/check-dawproject-note-delivery.py REOPEN_CAPTURE DELIVERY_CAPTURE --compare-pcm
```

A DAWproject note acceptance bundle can ship with the same SDK packages used for replay. It checks the retained CLAP gate and PCM match and the expected VST3 timing and processing-mode refusal. The replay installs the bundled SDK packages offline and reads the captures without starting the original hosts. The result includes dawprojectNoteReplay alongside the other SDK adoption checks.

```sh
python tools/package_adoption_acceptance.py SDK_ADOPTION_RUN OUTPUT.zip --dawproject-note-evidence MATRIX
python -B examples/sdk/replay-adoption-bundle.py
```

For a separate audio check, connect the two routed tracks to the left and right test-pulse instruments. Leave other tracks silent and export the full performance as stereo Float32 or PCM24 WAV at the session rate with normalization disabled. Export it again after reopening. In the second Windows x64 host, the two C4 onsets landed at frames 0 and 6125 at 44.1 kHz. All nine pulses and all 196000 PCM frames matched after reopening. Pulse instruments measure onsets. Use an instrument trace to verify releases and velocity.

```sh
python examples/sdk/check-dawproject-pulse-render.py REOPEN_CAPTURE BEFORE.wav AFTER.wav --sample-rate 44100 --left-track piano --right-track piano.overlap.2
```

Use the reviewed-score mode to compare two native save and reopen captures of an isolated export. Replay regenerates the DAWproject and checks every track against the reviewed Score, including pitch, velocity and gate endpoints. It also rejoins the split tracks to check that every source note is still represented. This check covers saved gates. Record the receiver’s delivered events separately to check playback.

```sh
python examples/sdk/check-dawproject-reopen.py CAPTURE --reviewed-score
```

The exporter refuses unsupported note fields, companion media and inexact beat positions. Transit 0.7.6 imported the two-track file and reopened its saved project in a new process. All 16 pitches, onset and release positions, 108 BPM and the 1/4 meter matched after reopening. This check covers editable MIDI clips and project timing. [DAWproject format and schemas](https://github.com/bitwig/dawproject#format-specification)

On Windows x64, Fender Studio Pro 8.0.0.110141 opened the exact same DAWproject. Saving, closing, reopening in the same process and saving a second copy preserved both named clips. The two DAWs agreed on all 16 note gates, including velocities on a 7-bit scale, and on the project clock. The independently exported notation MIDI also agreed on onset positions and pitches. The project initially opened with both instruments unassigned.

In Transit, we assigned reference CLAP pulse instruments to the two imported tracks. Piano produced pulses on the left and Cello on the right. The native save and the project reopened in a fresh process yielded identical stereo PCM24 across 213,333 frames at 48 kHz. All 16 onsets matched the notation MIDI, and the playback checker rejected a WAV delayed by one frame. This is an offline render with explicitly assigned test instruments. The DAWproject export contains the editable notes and timing.

#### Measure onsets with a VST3 test instrument

The optional Windows VST3 build produces OSTF Test Pulse Left and OSTF Test Pulse Right. For the test score, assign the left instrument to Piano and the right instrument to Cello with unity gain and centered stereo balance. Each Note On produces one sample at its block offset with amplitude equal to pitch divided by 128. The fixture is intended for the example's single note per track at each onset. Save, reopen and export a stereo PCM24 WAV with normalization and dithering disabled. The existing playback checker compares the pulses with the notation MIDI.

Supply the VST3 SDK include root and the CMake package directory of an installed Portable DSP build.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CMAKE -DVST3_SDK_ROOT=VST3_SDK -DPORTABLE_DSP_VST3_TEST_PULSES=ON
cmake --build BUILD --config Release
ctest --test-dir BUILD -C Release --output-on-failure
```

The reference host verified block offsets 0 and 3 at 44.1 and 48 kHz. When Transit 0.7.6 rendered the directly imported project with the VST3 instruments, both channels' initial pulses landed at frame 1. In its CLAP render they landed at frame 0. The other 14 onsets and all samples from frame 2 matched. The result persisted after native reopen and failed exact onset verification. The VST3 input trace showed that the host delivered the opening Note On at block offset 1 with project block frame 0 on both tracks. All delivered note onsets matched the measured output.

Fender Studio Pro rendered its directly imported project through the same VST3 pulse instruments at 44.1 kHz. Both initial pulses landed at frame 0, and all 16 pitches and onset frames matched the notation MIDI. The initial save and the same-process reopen yielded identical stereo Float32 PCM across 196,000 frames. Values matched the existing 44.1 kHz Transit CLAP render through the MIDI bridge after exact conversion to PCM24. The Transit direct-import VST3 result above was measured at 48 kHz.

The playback checker accepts stereo IEEE Float32 or PCM24 WAVE for this fixture. It compares pulse positions in frames and amplitudes as exact PCM24 values. It rejects Float32 samples that require rounding or clipping, requires the requested WAV rate, and records the original WAV identity separately. Use the same native session and export rate for both captures when comparing host scheduling. The Studio Pro test copy offered only 44.1 kHz in session settings, so the two direct-import VST3 routes still lack a common native-rate observation.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py SCORE.ostfp CAPTURE --sample-rate 44100 --peer-capture PEER
```

Enable input tracing for the diagnostic build with the CMake option and point the host process to an existing writable capture directory with the environment variable below. The fixture buffers the events during processing and writes separate left and right JSON files on deactivation. Use a separate capture directory per host run.

```text
PORTABLE_DSP_VST3_NOTE_TRACE=ON
OSTF_VST3_NOTE_TRACE_DIR=CAPTURE_DIR
```

#### Replay saved observations

Use the following directory layout. Keep the original OSTFP, the exported DAWproject and the export command's JSON output at the root. The native projects are used for hash comparison. The host or capture tool records musical observations in JSON.

```text
CAPTURE/
  source.ostfp
  handoff.dawproject
  review.json
  primary/
    before.project
    after.project
    observation.json
  peer/
    before.project
    after.project
    observation.json
```

```json
{
  "implementation": "Host Name and version, OS and architecture",
  "dawprojectSha256": "<imported file SHA-256>",
  "ppq": 960,
  "phases": {
    "before": {
      "nativeSha256": "<before.project SHA-256>",
      "tempoBpm": 108,
      "meter": [1, 4],
      "noteGates": { "Piano": [[0, 960, 60, 80]], "Cello": [[0, 960, 48, 80]] }
    }
  }
}
```

This excerpt shows the initial save and one note per track. Include all notes in both phases, before for the initial save and after for the resave following reopen. Each note row contains onset tick, release tick, MIDI pitch and 7-bit velocity. Use the capture's own PPQ and the same track names as the export. Use the same SDK version as the original export for byte regeneration.

```sh
python examples/sdk/check-dawproject-reopen.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dawproject-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Replay checks the reviewed export bytes, the native file hashes and all normalized observations against the SDK preview and the notation MIDI onsets. To test refusal, change a release tick in a copy of the peer observation. Replay can be run without either DAW. It verifies the recorded observations and file identities. A new capture requires each host or its capture tool.

<a id="notation-daw-playback"></a>

### Check DAW playback after reopening a project

Package the prepared Core score, then stage the finite repeat using the captured MusicXML and the [measure mapping](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json). In the DAW, import the resolved Visit notes as two named MIDI tracks at 108 BPM. Save and reopen the DAW project in a fresh process. Before and after reopening, export gate rows as CSV in ticks at 480 PPQ with the fields `track,pitch,start,end`.

Use a test instrument that emits one sample of amplitude `pitch / 128` at each note onset. Route piano to the left channel and cello to the right. Export eight beats as stereo PCM24 at 48 kHz. Place the captures in one directory with the names `before.csv`, `after.csv`, `before.wav` and `after.wav`.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py two-part-repeat.ostfp capture
```

The verifier checks the saved note gates, compares 16 rendered onsets with the notation application's MIDI, and reports separate hashes for the WAV files and their PCM. A Windows x64 reference run produced identical PCM across all 213,333 frames before and after reopening. Changing the last cello note in a separate DAW project caused both the gate and audio checks to reject that capture.

`--peer-capture` takes the second DAW's capture directory. The verifier checks each project reload separately and compares the PCM across both DAWs. The Windows x64 tests matched all 16 note gates and all 213,333 stereo frames in REAPER 7.86 and Transit 0.7.6, before and after reopening each native project. The capture used the same OSTFP-to-MIDI bridge and a test pulse instrument in each DAW. The combined report retains each WAV identity separately.

For 44.1 kHz captures, use `--sample-rate 44100`. The same 16 note gates produced identical PCM across both hosts and both save stages at this rate, with 196,000 stereo frames. The verifier rejects a capture at the wrong sample rate and compares PCM only within the selected rate.

To retain both rates, place the archive at `two-part-repeat.ostfp` in the suite root. Store the first and second DAW captures in `44100/primary`, `44100/peer`, `48000/primary` and `48000/peer`. Each capture directory holds the two CSVs, two WAVs and the native project bytes named `before.project` and `after.project`. The adoption matrix can retain this suite and replay it without opening the DAWs.

```sh
python examples/sdk/musicxml-playback/check_notation_daw_playback.py --suite CAPTURE_SET
python examples/sdk/check-sdk-adoption.py OUTPUT --notation-repeat-evidence CAPTURE_SET --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="repeat-order-reader"></a>

## Inspect the playback order of written measures

Run the repeat reader on a MusicXML 4.0 score. The example contains a lead-in, one common measure, two two-measure endings and a closing measure.

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml
```

The result keeps the written labels and returns playback order 0, 1, 2, 3, 1, 4, 5, 6. Only the common measure is revisited. The reader recognizes linear scores, one explicit forward and backward repeat, and successive first and second endings. For a plain repeat it defaults to two passes, or reads a count from 1 to 16 on the backward repeat. Output is bounded to 4,096 measure visits. All parts must agree on measure labels and navigation.

The reader rejects nested or implicit repeats, jumps, conflicting parts and endings outside the supported pattern. It uses ending numbers to choose passes. The released two-endings.musicxml has a times attribute on the backward repeat inside the first ending. The fixture check removes that attribute from an in-memory copy before deriving the order. It then uses that order to exercise the existing Core Visit playback API. [MusicXML repeat](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [MusicXML ending](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-core-visits"></a>

### Derive Core Visit source ranges

```sh
python examples/sdk/musicxml-playback/read_repeat_order.py examples/sdk/musicxml-playback/repeat-order.musicxml --ppq 480
```

With PPQ 480, the second visit to measure 1 points to the same source range starting at tick 480 with a duration of 480 ticks. In this example it starts at playback tick 1920. The result adds each measure's source range, both total durations and a Core orderedFinite Performance Plan candidate. Use the candidate with a Core score on the same source clock.

The reader uses MusicXML divisions and duration values for exact arithmetic. Notes, rests and forward elements advance the cursor. Backup moves it back, and the furthest position determines measure length. Additional chord notes and grace notes add no written duration. Divisions may change between measures. All parts must agree on measure ranges, and each range must fit the selected PPQ exactly. Independent barlines, changes of divisions inside a measure and durations off the tick grid produce diagnostics. [MusicXML duration](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/duration/) · [MusicXML divisions](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/divisions/)

<a id="repeat-order-core-stage"></a>

### Preview and stage a repeat in an existing Core score

Use the written MusicXML order to map each measure to its stable Notation measure ID and Core timeline section ID. The preview compares all three durations and checks the section starts on the Core tick clock. In this example the destination span begins after a 480-tick introduction. Each visit uses the absolute source range in Core.

```sh
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-preview.json
python examples/sdk/musicxml-playback/stage_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml examples/sdk/musicxml-playback/repeat-target.ostf examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-preview.json > repeat-candidate.ostf
```

Review the measure ranges, visits and action before staging. Staging verifies the three input digests and recomputes the preview. It appends the approved Performance Plan or reuses the identical plan, reopens the candidate, and checks that the SDK can read the Visit route. The candidate is written to standard output. Use a separate output path to keep the input score intact. [Measure mapping](../../../../../../examples/sdk/musicxml-playback/repeat-measure-map.json) · [Core target](../../../../../../examples/sdk/musicxml-playback/repeat-target.ostf)

The commands call the installed Python Conversion API for standalone Core. It returns a preview and a ConversionResult that an application can use without invoking the reference command. [Python API contract](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

The TypeScript and JavaScript Conversion entry point can also preview and stage the standalone Core repeat. In the example directory, load the three files as bytes and pass the reviewed preview back when staging. The candidate stays in memory for the caller to save. [TypeScript repeat reference](../../../sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

```javascript
import { readFile } from "node:fs/promises";
import { previewMusicXmlRepeat, stageMusicXmlRepeat } from "ostf-sdk-development/conversion";

const [xml, score, mapping] = await Promise.all(
  ["repeat-order.musicxml", "repeat-target.ostf", "repeat-measure-map.json"].map(path => readFile(path)),
);
const planId = "from-musicxml";
const accepted = await previewMusicXmlRepeat(xml, score, mapping, { planId });
const result = await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted });
console.log(result.status, accepted.performanceDurationTicks);
```

For example, a winged repeat or custom text on a first ending adds a diagnostic at its part, measure, and barline position. The staged Performance Plan retains the playback sequence. Both the Core and OSTFP staging APIs reject the conversion by default when these diagnostics exist. Review them and pass `allow_omissions=True` to receive a partial candidate with the same diagnostics in its loss report. [MusicXML repeat](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/repeat/) · [MusicXML ending](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/ending/)

<a id="repeat-order-ostfp-stage"></a>

### Stage a repeat in an OSTFP project

[API contract](../../../sdk/API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

Use the same measure map with the Core score inside the OSTFP. The package preview lists changed members and the archive digest. In a project with routing-only Production, the candidate updates the Score digest in both the Manifest and Production and retains bound audio bytes. Other companion types or time-dependent Production require separate review.

For static routing, the TypeScript and JavaScript Conversion API returns the same preview and candidate ZIP as Python. Load the three inputs as bytes and save the candidate only after reviewing the affected members.

```js
import { readFile } from "node:fs/promises";
import { previewMusicXmlOstfpRepeat, stageMusicXmlOstfpRepeat } from "ostf-sdk-development/conversion";

const xml = await readFile("repeat-order.musicxml");
const project = await readFile("your-project.ostfp");
const map = await readFile("repeat-measure-map.json");
const planId = "from-musicxml";
const accepted = await previewMusicXmlOstfpRepeat(xml, project, map, { planId });
console.log(accepted.changedMembers, accepted.plan.visits);
// In an app, confirm the preview before staging.
const result = await stageMusicXmlOstfpRepeat(xml, project, map, { planId, accepted });
```

```sh
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml > repeat-package-preview.json
python examples/sdk/musicxml-playback/stage_ostfp_repeat_plan.py examples/sdk/musicxml-playback/repeat-order.musicxml your-project.ostfp examples/sdk/musicxml-playback/repeat-measure-map.json --plan-id from-musicxml --accept-preview repeat-package-preview.json > repeat-candidate.ostfp
```

If the XML or measure map changes after preview, staging reports which input changed and returns no candidate. The distribution check stages a Core score and a project with the Python wheel. The installed JavaScript SDK reopens both candidates and checks the repeated note order, the unchanged WAV bytes and the updated package digests.

Staging also checks the original archive digest before opening the project. A changed archive or a preview containing non-JSON values produces a diagnostic and no candidate. If the accepted plan already exists, staging returns the original archive bytes.

For a project with native PCM WAVE recordings, pass `reviewRecordings: true` in both JavaScript calls or `--review-recordings` in both Python commands. The preview includes the source-frame window, ideal frame positions and when a Visit reaches the end of that window. Staging recomputes the recording review and requires the exact accepted preview. Fit playback, fades, pitch policy, Comp and automation remain outside this review.

In the recording fixture, two Visits use the same source segment and the same WAV frames. The performance positions show when each pass plays.

| Visit | Source ticks | Performance ticks | Ideal WAV frames |
| --- | --- | --- | --- |
| First pass | 960–1440 | 480–960 | 4000–8000 |
| Repeated pass | 960–1440 | 1920–2400 | 4000–8000 |

<a id="initial-tempo-reader"></a>

## Inspect the initial tempo before importing

The Python reference reader extracts the tempo at source tick 0 and explains which MusicXML instruction supplied the result. Run it with Python 3.11 or later and the OSTF Python SDK installed.

```sh
python examples/sdk/musicxml-playback/read_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml
python examples/sdk/musicxml-playback/test_initial_tempo.py
```

The JSON result identifies the part, measure number and one-based child position within that measure. `printedMark` keeps the beat unit, dots and decimal text. `soundQuarterBpm` keeps the explicit playback value when present. `quarterBpmFromPrintedMark` and `selectedQuarterBpm` are exact rational strings, such as `"135"` or `"865/8"`. `selectedFrom` records whether the selected value came from `sound` or the metronome calculation. A caller can retain the original XML and later map these values to Notation and Core.

The example accepts an uncompressed, unnamespaced MusicXML 4.0 `score-partwise` document in UTF-8, up to 1 MiB. It supports a single tempo direction in the first measure of the first part, before the first note, backup or forward. That direction can contain a single `sound tempo`, a single visible `metronome` mark, or both. The metronome beat may be a whole, half, quarter, eighth or sixteenth note with zero to three dots. Tempo values are positive decimal tokens of at most 32 characters. Words such as “Allegro” remain part of the supplied XML. Layout, the remaining score, and a complete MusicXML schema validation are outside this extraction.

The current development SDK accepts the optional MusicXML 4.0 Partwise `PUBLIC` declaration before the root, immediately after the optional XML declaration and whitespace. Tempo and repeat previews hash the full original XML. The parser skips the recognized declaration and performs no DTD lookups. Other declarations, internal subsets and custom entity definitions produce `unsupported-document`. SDK 1.0.0 accepts declaration-free input for these operations. [MusicXML 4.0 example](https://www.w3.org/2021/06/musicxml40/tutorial/hello-world/)

| Diagnostic | When it applies |
| --- | --- |
| `input-limit`, `input-read` | Input is over the reference limit or the command cannot read the file. |
| `unsupported-document`, `invalid-xml` | The encoding, root, version or declaration is outside scope, or XML parsing fails. |
| `tempo-absent` | No metronome mark or explicit playback tempo is present. |
| `tempo-outside-scope` | A tempo is declared elsewhere, or the direction specifies an offset, voice, staff or pass. Standalone measure-level `sound` is also outside this scope. |
| `tempo-multiple` | Competing start directions or multiple declarations of the same kind share the initial direction. |
| `invalid-location` | The tempo source lacks a part ID or a measure number. |
| `unsupported-metronome`, `unsupported-sound-tempo` | The reader cannot apply the tempo. Examples include a metronome range, a metric modulation, and `sound tempo="0"` requesting a pause. |

On failure the command exits with status 2 and writes a JSON diagnostic to standard error. The reader emits advisory data for one tempo and leaves project writing to a later adapter. [MusicXML direction](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/direction/) · [Metronome](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="tempo-placement"></a>

## See where the two values live in Core

[Tempo placement score](../../../../../../examples/sdk/musicxml-playback/tempo-placement.ostf) is an authored Core example for the variant with explicit 108.125 BPM. The checker compares it with the reader's report and opens it with the Python SDK.

| Purpose | Where to look in the score | Value |
| --- | --- | --- |
| Playback tempo at the source origin | `timeline.tempoChanges[0]` | `at: 0`, `bpm: 108.125` (865/8 exactly) |
| Printed beat and speed | `notation.marks[0].tempo` | Quarter, one dot, 90 per minute |
| Written position | `notation.marks[0].anchor` | Start of `opening-measure`, with quarter-note offset 0/1 |

```sh
python examples/sdk/musicxml-playback/check_tempo_placement.py
```

The reference report carries the MusicXML location and the reason for choosing 108.125 BPM. The authored example shows the two destination fields.

<a id="tempo-import-preview"></a>

## Preview an import into an existing score

The preview lists `direction-element-not-imported` diagnostics for other `direction-type` elements in the selected opening tempo direction, such as `words` or `dynamics`. Each diagnostic identifies the part, measure and one-based XML child positions. The tempo candidate leaves those elements in the original MusicXML. The same source SHA-256 is required at staging so an application can display the diagnostics against the exact input. The list covers the selected direction.

The preview reports `sound-content-not-imported` when a `sound` element in the selected direction carries other instructions, such as playback dynamics or a damper pedal command. Its location points to the `sound` element itself with `typeChild: 0`. Strict staging refuses a candidate. With omissions allowed, staging returns the tempo candidate with partial status and the same diagnostic.

The preview reports `metronome-content-not-imported` at the selected mark when it includes details such as parentheses or a font override on `per-minute`. Strict staging refuses the conversion. Allowing omissions produces the numeric tempo and basic mark with partial status. Explicit default values `parentheses="no"` and `print-object="yes"` preserve the basic mark and produce no loss by themselves. [MusicXML metronome attributes](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/metronome/) · [MusicXML per-minute attributes](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/per-minute/)

Run the Python preview with a MusicXML source and a Core 6.0.0 destination. When the source has a printed tempo, pass the ID of its mapped opening measure in Notation. When inserting a new mark, supply an unused Notation ID.

```sh
python examples/sdk/musicxml-playback/plan_initial_tempo.py examples/sdk/musicxml-playback/two-endings.musicxml examples/sdk/musicxml-playback/tempo-placement.ostf --measure-id opening-measure --mark-id imported-tempo
python examples/sdk/musicxml-playback/test_tempo_plan.py
```

The first command demonstrates a conflict. The source requests 135 BPM and the destination already has 108.125 BPM at tick 0. It exits with status 2 and prints `playback-conflict` as JSON to standard error. The tests also exercise successful reuse and insertion with matching source tempo.

```mermaid
flowchart LR
    X["MusicXML: playback value and printed mark"] --> P["Preview reads the two values"]
    C["Existing Core: tick 0 and mapped measure ID"] --> P
    P --> N["Missing → propose insertion"]
    P --> S["Equivalent → reuse"]
    P --> F["Different or ambiguous → diagnose"]
```

| Destination | Proposed outcome |
| --- | --- |
| Core at tick 0 | Reuse one exactly equal BPM. Insert when absent. Diagnose a different BPM or multiple tick-0 events. Later tempo events stay outside the edit. |
| Notation at the mapped opening measure | Reuse one equivalent, visible, unscoped metronome mark with the same measure-offset anchor. Diagnose a different, scoped or event-anchored opening mark. Insert with the supplied unused ID when no tempo mark occupies the opening. |
| MusicXML carrying only a playback tempo | Plan the Core tempo and skip Notation. |

The caller supplies the measure binding. The preview checks its ID and that it is the first measure in its part. Part names, measure labels and array order are never used to infer identity. The preview keeps source provenance, records SHA-256 of both input files, and emits exact decimal strings for the proposed numbers. The JSON describes a plan. Opening the score and simulating insertions are separate verification steps. The command never writes either input or a replacement Core file.

<a id="tempo-import-staging"></a>

## Generate and reopen a Core candidate

Run the staging example from the repository checkout with its Python SDK available. Pass the `sourceSha256` and `baseSha256` from a successful preview, along with the same measure and mark IDs. The command emits the candidate's UTF-8 bytes to standard output.

```sh
python examples/sdk/musicxml-playback/stage_initial_tempo.py SOURCE.musicxml BASE.ostf \
  --source-sha256 SOURCE_SHA256 --base-sha256 BASE_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_tempo_stage.py
```

Staging checks both original byte sequences, repeats conflict detection, and inserts only the missing items. It writes the BPM and printed tempo as exact JSON decimal tokens. The existing tempo events, notation content and unrelated JSON bytes remain intact. When both values can be reused, the output is the original Core byte sequence.

The command reopens the candidate through the Python SDK before emitting it. A changed source or base produces `source-changed` or `base-changed`, exits with status 2, and leaves standard output empty. The candidate is for a standalone Core score.

The Python reference function `stage_initial_tempo_result` pairs the candidate with a `ConversionResult` report. Strict mode rejects a candidate with reported omissions. Pass `allow_omissions=True` to receive a partial candidate with the same loss locations. Complete status covers the opening tempo operation. The report identifies the source XML, base Core and any output Core by SHA-256 and byte length. Freshness and tempo conflicts still raise errors. The example calls an internal implementation from the installed Python package.

The SDK distribution check uses the installed Python package to produce five opening-tempo outcomes. JavaScript parses the same original XML bytes and stages the same inputs through the Conversion API. The check compares the previews, omission locations, result reports and exact candidate bytes. One case starts with a valid Core score at 108.125 BPM, reuses that playback tempo and adds a dotted-quarter mark at 90. When a schema bundle is supplied, the check validates that input and all produced Core candidates. It also checks decimal tokens that would lose precision if rewritten as floating-point values. A NodeNext consumer checks the installed Conversion declarations. [Opening tempo API](../../../sdk/API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

The TypeScript reader uses saxes 6.0.0 with the resolved xmlchars 2.2.0 dependency. The package lock records both versions and the npm SDK includes their license notices. The offline distribution check packs the dependencies from a lockfile installation. [Dependency notices](../../../../../../sdk/typescript/THIRD-PARTY-NOTICES)

```sh
python examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py > outcomes.json
node examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs sdk/typescript/dist/index.js outcomes.json
```

<a id="tempo-import-save"></a>

## Follow a competing Save, then Undo and Redo

The Python reference host uses two connections to a temporary SQLite database. It stages both the initial playback tempo and the printed mark as one edit. A second connection saves a title change between the first connection's preflight read and its conditional update.

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py
```

```mermaid
sequenceDiagram
    participant A as Tempo editor
    participant S as SQLite checkpoint
    participant B as Second editor
    A->>A: Stage the tempo and mark against the current Core
    A->>S: Read saved revision 1
    B->>S: Save the title at revision 2
    A->>S: Check revision 1 and attempt Save
    S-->>A: Reject the outdated Save
    A->>S: Reload revision 2 and stage a fresh candidate
    A->>S: Save tempo and mark together at revision 3
    A->>S: Undo and save exact title-only bytes at revision 4
    A->>S: Redo and save exact imported bytes at revision 5
```

The check verifies that the losing Save creates no receipt, and that the old proposal is refused after reload even if submitted with the new project revision. Undo restores the exact bytes from the second editor's Save. Even when those bytes match the import's base again, a proposal carrying the old project revision is stale. Redo restores the imported bytes, including the second editor's title and the later tempo change. A new SQLite connection reopens the final checkpoint. This reference example covers standalone Core and uses a temporary database.

After building the TypeScript SDK, run the same sequence in the JavaScript reference host with a Node.js version that provides `node:sqlite`. Python supplies the staged candidate bytes. The JavaScript host independently performs the title edit, Save conflict, reload, Undo and Redo. The runner compares the traces and uses Python to reopen the JavaScript database and verify its Save receipts.

```sh
python examples/sdk/musicxml-playback/check_tempo_save.py --compare-javascript
```

<a id="tempo-import-ostfp"></a>

## Stage the import inside an OSTFP

The Python reference command accepts OSTFP 2.0 with an embedded Core 6.0 score. Use `--preview` to get the complete ZIP, embedded Core and MusicXML SHA-256 values together with the member paths that would change. Supply those three digests and the same measure and mark IDs to emit a new OSTFP candidate.

```sh
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp --preview \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/stage_ostfp_initial_tempo.py SOURCE.musicxml BASE.ostfp \
  --package-sha256 PACKAGE_SHA256 --base-sha256 CORE_SHA256 --source-sha256 MUSICXML_SHA256 \
  --measure-id MEASURE_ID --mark-id NEW_MARK_ID
python examples/sdk/musicxml-playback/test_ostfp_tempo_stage.py
```

```mermaid
flowchart LR
    C["Core: initial tempo and Notation mark"] --> H["New Score SHA-256"]
    H --> M["Manifest score.sha256"]
    H --> P["Routing-only Production score.sha256"]
    P --> D["Manifest documents[].sha256"]
    A["Local WAV and its resource binding"] --> K["Same member bytes and binding"]
```

| Package contents | Outcome |
| --- | --- |
| Core, local assets, and optionally one Production Session containing only static routing | Stage Core changes, rebind the supported hashes, preserve local assets and resource bindings, and reopen the new ZIP. |
| Existing values can all be reused | Return the original ZIP bytes. |
| Audio arrangements, automation, plug-in state used by Production, any other companion document, a versioned Core identity, Manifest history, undeclared members or external assets | Stop and diagnose the dependency that requires review when changes are requested. |

The ZIP output uses stored members. Unchanged member contents remain byte-identical even when ZIP packaging changes. The command emits the candidate on standard output and leaves the inputs intact.

<a id="tempo-import-ostfp-save"></a>

## Save the OSTFP candidate and restore it with Undo

Run the Python reference host with its temporary SQLite database and two independent connections.

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py
```

```mermaid
flowchart LR
    A["Stage tempo against the original ZIP"] --> B["Peer saves a new Manifest title"]
    B --> C["Reject the old ZIP candidate"]
    C --> D["Reload and stage against the peer's ZIP"]
    D --> E["Save tempo and mark together"]
    E --> F["Undo restores the peer's exact ZIP"]
    F --> G["Redo restores the imported ZIP"]
```

The competing edit changes the Manifest and leaves the embedded Core bytes intact. The reference host still refuses the old proposal because it is bound to the old ZIP identity. After import, Undo and Redo, the checker opens the saved package and resolves the same WAV bytes and the same flute-to-master route. It also checks the Core and Production hashes against the Manifest and the Production score pin. The exercise uses temporary storage and static routing. DAW integration and packages with timing-dependent companions remain separate.

After building the TypeScript SDK, run both hosts with a Node.js version that provides `node:sqlite`.

```sh
python examples/sdk/musicxml-playback/check_ostfp_tempo_save.py --compare-javascript
```

The JavaScript host independently edits the Manifest title and saves the Python-staged candidates in a separate database. The runner compares revisions, ZIP, Core, Production and WAV digests, and the output route. Python also reads the JavaScript database and checks all four successful Save receipts and the absence of a receipt for the rejected Save.

<a id="native-region-tempo"></a>

## Compare tempo changes with a native Audio Region

The authored OSTFP examples place the same 8,000 Hz WAV region at source ticks `[480, 1440)`, with 480 ticks per quarter note. They select source frames `[2000, 10400)` and play at the WAV's native sample rate. Tempo controls when the region opens and closes on the arrangement clock. The source window controls which part of the WAV is available.

```mermaid
flowchart LR
    T["Saved region: ticks 480–1440"] --> S["120 BPM: 0.500–1.500 s"]
    T --> R["108.125 BPM: 0.555–1.665 s"]
    W["Same WAV: frames 2000–10399"] --> S
    W --> R
    R --> E["Source window runs out before the region ends"]
```

| Saved tempo | Arrangement start | Arrangement end | Ideal source frame at region end | Source window |
| --- | ---: | ---: | ---: | --- |
| 120 BPM | 1/2 s | 3/2 s | 10,000 | Playback ends with frames still available. |
| 108.125 BPM | 96/173 s | 288/173 s | 1,882,000/173 | The selected window ends at frame 10,400. The remaining 207/3460 s are silent under the native playback rule. |
| 120.1 BPM | 600/1201 s | 1800/1201 s | 12,002,000/1201 | Playback ends with frames still available. |

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

The check reads ideal frame coordinates through the SDK and computes arrangement seconds separately with exact arithmetic. Native Visit phase and Comp crop checks use the decimal tempo in the original Core JSON. A separate 9,608 Hz example at 120.1 BPM advances exactly ten frames per tick, so the crop from tick 720 to 840 maps to source frames `[4400, 5600)`. The JavaScript comparison uses a built TypeScript SDK. The check also verifies that the tempo importer defers an OSTFP with an authored Audio Region in both preview and staging. It uses temporary fixtures and describes expected native playback without rendering audio.

<a id="native-region-tempo-review"></a>

## Review timing before changing a project with a recording

Use the read-only review to compare the saved initial tempo with the one selected from MusicXML. It assumes that the region stays at its authored ticks and keeps the same source-frame window. Later saved tempo changes stay in the timeline, including changes inside the region.

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp
python examples/sdk/musicxml-playback/test_native_region_tempo_review.py
```

The report identifies the original OSTFP, embedded Core, MusicXML and WAV by SHA-256. It gives the old and proposed BPM, the region's ticks and declared source window, and two sets of exact rational values for start and end seconds, the last source-frame boundary reached, source-backed duration and silent tail. These values describe the region's ideal timing before mixing.

| What to review | Example with 120 → 108.125 BPM |
| --- | --- |
| Arrangement placement | The first sample moves from 1/2 s to 96/173 s. |
| Available source window | The declared range stays `[2000, 10400)`. The old timing reaches frame 10,000 at the region end. The new timing runs out at frame 10,400 and leaves a 207/3460 s tail. |

This review applies to one unmuted native region, one locally bound PCM WAVE asset, static routing and a usable saved tempo at tick 0. Fades, pitch policies, automation, Takes/Comps, additional companion documents and unresolved source claims require separate review. The tool checks the WAVE rate, channels and available frames against the asset declaration. Proceeding with this timing would require an explicit decision to keep the tick and frame anchors and accept the calculated placement and tail. The report does not stage a project or replace its inputs.

<a id="native-region-tempo-acceptance"></a>

## Record acceptance of the reviewed timing

After reviewing the placement and silent tail, pass the displayed `reviewSha256` to record the decision. Use the same source files to verify that record before a later operation.

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --accept-review-sha256 REVIEW_SHA256 > acceptance.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py SOURCE.musicxml BASE.ostfp \
  --verify-acceptance acceptance.json
```

The record pins the full review and the OSTFP, embedded Core, MusicXML and WAV bytes. Verification recomputes the report from the current files. A Manifest-only edit or MusicXML reserialization requires a fresh review even if the proposed BPM is unchanged. This record binds the decision to reviewed content. The application owns user identity and authorization. The reference tool verifies acceptance without writing an OSTFP or publishing a candidate.

<a id="native-region-tempo-candidate"></a>

## Stage the accepted recording tempo

Use the separate staging command with the original files and the acceptance record. It emits the candidate OSTFP bytes on standard output.

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py SOURCE.musicxml BASE.ostfp acceptance.json
python examples/sdk/musicxml-playback/test_reviewed_native_region_tempo_stage.py
```

```mermaid
flowchart LR
    R["Current files and accepted timing"] --> V["Verify the review and input digests"]
    V --> T["Replace playback BPM at tick 0"]
    T --> P["Update the Score and Production hashes"]
    P --> C["Reopen the OSTFP and recheck timing"]
    W["Same WAV, region ticks and source frames"] --> C
```

The candidate changes Core playback BPM at tick 0 and updates the affected Manifest and Production hashes. Later tempo events, written tempo marks, the recording's tick and frame anchors, resource bindings and WAV bytes are preserved. After reopening the candidate, the reference command checks that the timing at the new saved tempo matches the accepted comparison. With the same BPM it returns the original ZIP bytes. A stale or invalid acceptance produces a diagnostic and no candidate bytes. Saving the candidate over a project and integrating it with a real DAW are separate steps.

<a id="native-region-tempo-save"></a>

## Save accepted recording timing and undo it

The Python reference host exercises a competing Save using two connections to a temporary SQLite database.

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py
```

The second connection saves a Manifest title change while the first connection holds a candidate. The conditional write fails and the old acceptance also fails against the new ZIP. The example models explicitly accepting a fresh review before generating the new candidate. Undo restores the exact ZIP with the peer's title and the old recording timing. Redo restores the exact imported ZIP and the accepted timing. The check reopens each saved OSTFP and compares the WAV, region anchors, timing and written tempo mark. The original inputs are left intact.

After building the TypeScript SDK, use a Node.js version with `node:sqlite` to compare the reference hosts.

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --compare-javascript
```

```mermaid
flowchart LR
    A["Two accepted reviews and Python-staged ZIPs"] --> P["Python host and SQLite"]
    A --> J["JavaScript host and separate SQLite"]
    P --> R["ZIP identity, Save receipts, Undo and Redo"]
    J --> R
    J --> T["Native Visit frame phase and silent tail"]
    T --> C["Compare with accepted timing"]
```

JavaScript checks that each acceptance identifies the exact input archive, Core, MusicXML and WAV. It also recomputes the recording timing from the SDK's native Visit phase. The hosts independently perform the competing Save and compare the saved ZIP hashes and timing. Each language reopens the other's database and verifies the successful Save receipts and the absence of a receipt for the refused Save.

Use the same check with a later tempo change inside the recording.

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --inside-region --compare-javascript
```

```mermaid
flowchart LR
    A["Tick 480 · recording starts"] -->|"108.125 BPM · 96/173 s"| B["Tick 960 · later tempo change"]
    B -->|"144 BPM · 5/12 s"| C["Tick 1440 · recording ends"]
```

After Save, the region starts at `96/173` s and ends at `3169/2076` s. Both spans fit within the saved WAV source window, leaving zero silent tail. Undo restores the original 120 BPM at the start of the song and moves the recording end back to `17/12` s. Save, Undo and Redo preserve the 144 BPM event, source anchors and WAV bytes. This check measures the saved project and SDK frame positions. Audio output in a DAW remains unverified.

The recording region spans ticks 480 to 1440. After Save, timing uses 108.125 BPM up to tick 960 and 144 BPM afterward. The recording ends at `3169/2076` seconds after Save and `17/12` seconds after Undo. Both hosts compare Save and restore while preserving the later tempo, source frame window and WAV contents.

<a id="multiple-recordings"></a>

## Preview the effect on several recordings

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings
```

The `recordings` array follows the Production Session's region order. Each entry identifies its audio channel, tick and source-frame windows, WAV digest and before/after timing. The example uses local bound PCM WAVs in unmuted native regions without fades or pitch policies.

```mermaid
flowchart LR
    A["Initial BPM changes at tick 0"] --> B["Recording · ticks 480–1440"]
    A --> C["Overdub · ticks 1440–1920"]
    B --> D["Crosses the 144 BPM boundary at tick 960"]
    C --> E["Both ends move on the time axis"]
    E --> F["Still 5/12 s · same source end frame"]
```

Multiple recordings can be compared without editing the project. The review shows each region's channel, position in seconds, WAV and source-frame window. In the diagram the second region is already under 144 BPM, so changing the opening tempo does not change the frames it reads.

After building the TypeScript SDK, run the comparison against JavaScript's native Visit inspection.

```sh
python examples/sdk/musicxml-playback/check_native_region_tempo.py --compare-javascript
```

The example binds a different WAV to each channel. Both SDKs agree on each asset's digest and timing before and after the tempo change. The overdub at 11,025 Hz still plays source frames `[1000,5000)` followed by `95/1764` s of silence. The recording at 8,000 Hz has no silent tail. The comparison inspects frame positions and WAV headers.

The command resolves a different WAV for each channel in both SDKs and checks playback positions and silence. The 11,025 Hz recording exhausts its window at frame 5000, leaving `95/1764` seconds of silence. The 8,000 Hz recording has no silent tail.

<a id="multiple-recordings-acceptance"></a>

## Accept and recheck all reviewed recordings

After reviewing every recording, replace `REVIEW_SHA256` with the digest from the report and save the resulting receipt.

```sh
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --accept-review-sha256 REVIEW_SHA256 > accepted.json
python examples/sdk/musicxml-playback/review_native_region_tempo.py tempo.musicxml song.ostfp --all-recordings --verify-acceptance accepted.json
```

```mermaid
flowchart LR
    A["OSTFP + MusicXML"] --> B["Review every region and bound WAV"]
    B --> C["User accepts the exact report"]
    C --> D["Recompute against current inputs"]
    D -->|Same report and WAVs| E["Return verified report"]
    D -->|Any input changed| F["Review again"]
```

The version-1 record uses the kind `OSTF-Native-Recordings-Tempo-Review-Acceptance`. Its `recordingWavSha256` array follows the report's region order, including repetitions when several regions share a WAV. The verifier compares the input and report SHA-256 values as well as the ordered list. Changing just one WAV sample or the Manifest title requires a new review.

After checking all regions, pass the report's `reviewSha256` to create an acceptance record. Reverification requires a fresh review if just the second WAV or just the Manifest title has changed.

<a id="multiple-recordings-stage"></a>

## Stage a candidate for all reviewed recordings

```sh
python examples/sdk/musicxml-playback/stage_reviewed_native_region_tempo.py tempo.musicxml song.ostfp accepted.json --all-recordings > candidate.ostfp
```

Redirect the binary output to a separate file using a shell that preserves native command bytes. The staging command checks the receipt, updates the initial playback BPM and required digests, then reopens the candidate to check the accepted timing for every region. The fixture preserves both WAVs and the written tempo mark byte for byte.

Write the candidate to a separate file using the acceptance record for multiple recordings. Reopen it and compare the timing and WAV for every reviewed region.

<a id="multiple-recordings-save"></a>

## Save the tempo change and restore both recordings

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --all-recordings --compare-javascript
```

```mermaid
sequenceDiagram
    participant Editor
    participant Peer
    participant SQLite
    Peer->>SQLite: Save the new Manifest title
    Editor->>SQLite: Try to save the older candidate
    SQLite-->>Editor: Reject the older package revision
    Editor->>Editor: Review both recordings and accept again
    Editor->>SQLite: Save the candidate from the new revision
    Editor->>SQLite: Undo to the peer's exact OSTFP
    Editor->>SQLite: Redo to the accepted OSTFP
```

The Python and JavaScript hosts keep the same two WAVs and the later tempo event. The 11,025 Hz overdub starts at `3169/2076` s after Save, returns to `17/12` s on Undo and moves forward again on Redo. Its source endpoint remains frame 5000 and its silent tail remains `95/1764` s. The hosts compare the complete ZIP at each saved revision and both sets of successful Save receipts. They confirm that the refused Save creates no receipt.

If another editor saves the title first, review both recordings again before saving the tempo change. Undo restores the peer's title and previous playback positions, and Redo restores the reviewed positions. DAW audio output remains unverified.

<a id="multiple-recordings-replacement"></a>

### Keep a WAV replaced by the other editor

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --replace-overdub --compare-javascript
```

The other editor changes one PCM sample at frame 1200 in the overdub's source window and updates its Production and Manifest digests. Core and the first WAV remain byte-identical. The second WAV's digest changes even though both recordings have the same timing as before the competing Save. A new acceptance covers the changed WAV. Import, Undo and Redo all preserve the peer's replacement WAV.

A one-sample edit to the second WAV invalidates the old review even if its playback positions stay the same. After a fresh review, Save and Undo preserve the replacement WAV.

<a id="multiple-recordings-move"></a>

### Keep the other editor's placement when undoing tempo

```sh
python examples/sdk/musicxml-playback/check_reviewed_native_region_tempo_save.py --move-overdub --compare-javascript
```

The other editor moves the overdub from tick 1440 to 720, so it now crosses the change to 144 BPM at tick 960. The same WAV and source-frame window are still used. The fresh review changes the overdub's start and silent tail. After saving the initial 108.125 BPM, the overdub starts at `144/173` s. Undo restores 120 BPM at the start of the song, and the overdub starts at `3/4` s while keeping the peer's tick 720 placement. Redo restores the accepted timing. The two SDKs compare the entire ZIP and both SQLite receipt sets.

Moving the second recording to tick 720 makes it cross a later tempo change, so the positions in seconds and silent tail need review. Undoing the tempo change preserves the peer's tick 720 and WAV.

<a id="daw-tempo-capture"></a>

## Check a DAW's saved OSTFPs and isolated audio

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --compare-javascript
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --compare-javascript
```

`prepare` writes the input OSTFP, the MusicXML for a 100 BPM opening tempo and a capture request. `verify` reads a separate folder of DAW outputs and uses Python's native Visit inspection. Add `--compare-javascript` after building the TypeScript SDK to check both bindings on the same submitted ZIP bytes. The optional check compares window boundaries and archive hashes. `self-check` uses synthetic channel audio and ZIPs read from the reference host's SQLite storage. Its `referenceStorageTrace` records the rejected competing Save and the subsequent Save, Undo and Redo.

```mermaid
flowchart LR
    A["seed · open the original OSTFP"] --> B["peer · move the overdub to tick 720"]
    B --> C["saved · confirm 100 BPM and save"]
    C --> D["undo · restore 120 BPM and keep tick 720"]
    D --> E["redo · restore 100 BPM"]
    B --> F["Each stage · OSTFP + 2 isolated WAVs"]
    E --> F
```

For each stage shown, save `<stage>.ostfp` and export `<stage>-recording.wav` and `<stage>-overdub.wav`. Export each channel before the fader from tick 0, at the source rate of 12,000 Hz, mono PCM16, for exactly 28,800 frames (2.4 seconds). Preserve leading and trailing silence, use unity gain, and disable normalization and dither. When testing the tempo edit, re-review the MusicXML against the peer's OSTFP and accept the new timing. Transport, mix playback and application UI are outside this capture.

In the output folder, add `capture.json` with `"profile": "OSTF-Native-Tempo-DAW-Capture-1"`, `"source": "daw-export"` and a `"producer"` string with the DAW name and version. The verifier checks the stored musical state, both original WAVs, source-frame offset, placement and silence. The result reports digests and peak PCM error. If a sample exceeds the tolerance, the error identifies the first mismatched frame, playback segment and both sample values. Frame numbering begins at zero. The source and producer fields describe the submitted files. An independent DAW capture is pending.

For each stage, supply the saved OSTFP and two separate prefader WAVs. Use 12,000 Hz mono PCM16 and 28,800 frames from the start. Undo restores 120 BPM and preserves the peer's tick 720 and source audio. Automated checks use synthetic audio; DAW output remains unverified.

### Capture at 48 kHz

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py prepare tempo-input-48k --sample-rate 48000
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check --sample-rate 48000 --compare-javascript
```

Use the 48 kHz seed and write 115,200 mono PCM16 frames per channel. Set `capture.json`'s profile to `OSTF-Native-Tempo-DAW-Capture-2`, as shown in the exported `request.json`. The capture duration stays at 2.4 seconds. The two source WAVs are authored at 48 kHz, so the checker can compare samples directly. In the saved overdub the audible range is `[43200,59200)` in the capture.

For 48 kHz DAWs, open the matching OSTFP and export 115,200 frames from the song start. Match the `capture.json` profile to `request.json`. The verifier still checks the first 2.4 seconds.

In one cross-implementation test, the SDK SQLite reference host produced the five archives and an offline clip engine from a separate DAW rendered the ten isolated stems. The verifier measured zero PCM error for each stem. A submitted capture from the DAW's own project-editing and export commands remains pending.

The self-check uses SDK-staged OSTFPs for Save and Redo. A DAW can compress the ZIP differently while preserving the project content and OSTFP member ordering. It must keep `mimetype` first and uncompressed, with `manifest.json` second. The result records the submitted ZIP SHA-256, original WAV SHA-256 by channel, and rendered WAV SHA-256 separately. A project with replaced source audio is refused even when its updated digest declarations are valid.

After refusing the stale candidate, self-check reviews again and reads the saved OSTFP from SQLite. Undo and Redo also use SQLite exports. Recompression may preserve the required initial members and content. The report includes separate ZIP, source WAV and rendered WAV SHA-256s.

<a id="submitted-save-trace"></a>

### Compare a submitted save trace

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --save-trace daw-capture/save-trace.json --compare-javascript
```

Use a JSON object with `kind: "OSTF-Tempo-Capture-Save-Trace"`, `version: 1` and a `steps` array. The table shows the fields for a capture starting at storage revision 11. In the two SHA-256 columns, substitute the hash of the named captured OSTFP. Use JSON `null` where shown.

| `step` | `outcome` | `expectedStorageRevision` | `storageRevision` | `baseSha256` | `ostfpSha256` |
| --- | --- | ---: | ---: | --- | --- |
| `seed` | `saved` | `null` | 11 | `null` | `seed.ostfp` |
| `peer` | `saved` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `conflict` | `rejected` | 11 | 12 | `seed.ostfp` | `peer.ostfp` |
| `saved` | `saved` | 12 | 13 | `peer.ostfp` | `saved.ostfp` |
| `undo` | `saved` | 13 | 14 | `saved.ostfp` | `undo.ostfp` |
| `redo` | `saved` | 14 | 15 | `undo.ostfp` | `redo.ostfp` |

The submitted trace appears as `reportedSaveTrace`; the synthetic harness reports `referenceStorageTrace` separately. The capture can start at any nonnegative integer revision. In this controlled sequence each successful write advances it once. The rejected write leaves the peer's revision and ZIP current. If a checkpoint was recompressed, use the SHA-256 of the actual output file.

Record operations in table order. A rejected conflict leaves the peer's revision and OSTFP current. Undo names the saved revision and ZIP. For recompressed checkpoints record the SHA-256 of the submitted file.

<a id="submitted-review-proof"></a>

### Verify the review receipts from before and after the conflict

Put the MusicXML used for both reviews in the capture directory as `tempo.musicxml`. In `review-proof.json`, set `kind` to `OSTF-Tempo-Capture-Review-Proof`, `version` to 1, and include the complete all-recordings acceptance objects as `beforeConflict` and `afterConflict`. The first receipt must belong to the submitted `seed.ostfp`, and the second to `peer.ostfp`. The verifier recomputes both reviews and compares the accepted placement and source ranges with Save and Redo.

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture \
  --save-trace daw-capture/save-trace.json --review-proof daw-capture/review-proof.json --compare-javascript
```

The verifier matches acceptance before the conflict and after rereview against the corresponding OSTFP and import MusicXML. Any later change to an original requires a fresh review. Acceptance and save trace are optional and can be checked by the same command.

<a id="export-the-reference-capture"></a>

### Export the reference capture

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py self-check \
  --sample-rate 48000 --compare-javascript --output reference-capture
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify reference-capture \
  --save-trace reference-capture/save-trace.json --review-proof reference-capture/review-proof.json --compare-javascript
```

The new output directory contains 19 files. The five OSTFPs come from SQLite. The ten WAVs are synthetic. The remaining files are `capture.json`, `tempo.musicxml`, `save-trace.json` and `review-proof.json`. The export keeps the `reference` source label. Choose a new directory for each run.

Export the reference host's OSTFPs, synthetic WAVs, MusicXML, save trace and acceptance receipts together. Use the same command as for a submitted capture to verify them. Choose a new output directory.

<a id="capture-adapter-request"></a>

### Read the capture request in a DAW adapter

`prepare` generates `request.json` with kind `OSTF-Tempo-Capture-Request` and version 1. The paths in `inputs` are relative to this request. Check each input SHA-256 before opening it. Output paths in `captureMetadata` and `operations[].capture` are relative to the adapter's capture directory.

| Operation | Expected result |
| --- | --- |
| `open-input-and-stage-tempo` | Capture the input and hold a candidate based on its saved revision. |
| `move-audio-region` | Have the peer save the overdub at tick 720 and capture the peer's state. |
| `save-stale-candidate` | Reject the older candidate. The peer's state stays saved. This step has `capture: null`. |
| `review-and-save-tempo` | Review the peer's saved state, accept 100 BPM at tick 0, then save and capture it. |
| `undo-tempo` | Capture the peer's placement and the original opening tempo. |
| `redo-tempo` | Capture the accepted tempo and peer placement again. |

Each captured step gives the OSTFP filename and the WAV filename for each channel ID. Use the request's PCM settings. The optional trace and review proof describe which saved states their records refer to.

`request.json` gives the operation order and output filenames. The conflict alone expects no output and retains the peer's last save. Input SHA-256s are recorded separately from output paths.

<a id="run-a-local-capture-adapter"></a>

### Run a local capture adapter

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py run-adapter tempo-input-48k daw-capture \
  --adapter ./my-daw-adapter.py --compare-javascript
```

The command runs the supplied Python script or local executable with two positional arguments. The first is the path to a verified copy of `request.json`, with its input files next to it. The second is the new output directory. Retain the exact input bytes as `seed.ostfp`. If the adapter writes `review-proof.json`, also include the unchanged MusicXML as `tempo.musicxml`. If it writes `save-trace.json`, the verifier checks the trace automatically.

The default timeout is 900 seconds. Use `--timeout SECONDS` to change it. The report includes the adapter and request SHA-256s. The source label comes from `capture.json`. The runner has been exercised with synthetic output.

The adapter receives a verified request and a new output directory. The runner checks OSTFP, WAV and any supplied trace or acceptance record. A successful exit with stale acceptance still fails verification.

If an adapter exits successfully with an incomplete set, the error lists all missing files. For a timeout or a nonzero exit status, the runner reports the failure and keeps any files written to the output directory.

[Require save and timing evidence from the adapter](DAW_DIAGNOSTICS.md#require-adapter-evidence)

Incomplete output lists all missing files. Files already written remain available after timeout or abnormal exit.

<a id="capture-mismatch-diagnostics"></a>

### Identify a mismatched channel or stage

For a changed source WAV inside the OSTFP, the verifier reports its member path, channel and the expected and observed SHA-256s. It names another channel when the bytes match that channel's source. For a mismatched stem, it reports the first differing PCM frame and lists any other reference stems that match all frames within the tolerance. Several matches can occur when operations produce the same sound, such as the peer save and Undo.

A source WAV mismatch gives the path, channel and both digests. A stem mismatch gives the first differing frame and other outputs that match end to end. Equal-sounding stages such as peer Save and Undo are all listed.

A valid OSTFP placed at the wrong stage reports which reference states it matches, including when the submitted ZIP was recompressed. A region that points at the wrong source asset reports both asset IDs, even if both original source WAVs remain intact.

An OSTFP from the wrong stage reports matching reference stages even after recompression. If WAVs are unchanged and only the region's source differs, the report identifies the region and both expected and observed asset IDs.

<a id="capture-json-diagnostics"></a>

### Read a JSON diagnostic

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify daw-capture --diagnostics-json
```

With this option, `verify` and `run-adapter` return exit status 2 and one JSON object on stderr when verification fails. The object always includes `code` and `message`. The JSON mode keeps the adapter's own stderr out of the result.

| Code | Details |
| --- | --- |
| `archive-state-mismatch` | `stage` and the mismatched `part` |
| `source-wav-mismatch` | `stage`, `channelId`, `memberPath` and the expected and observed SHA-256s |
| `region-source-mismatch` | `stage`, `regionId`, `channelId` and both asset IDs |
| `stem-pcm-mismatch` | `stage`, `channelId`, `stemPath`, first mismatched `frame`, sample values and error limits |
| `wav-format-mismatch` | `wavPath`, `expected`, `observed` and `mismatchedFields` for rate, channel count, bit depth and frame count |
| `wav-invalid` / `wav-truncated` | `wavPath`; truncated PCM reports expected and observed byte counts |
| `capture-files-missing` | `missingFiles` |
| `adapter-exit` / `adapter-timeout` | `exitStatus` or `timeoutSeconds` |
| `save-trace-invalid` / `review-proof-invalid` | Invalid evidence shape, kind or version |
| `save-trace-mismatch` | `step`, `field`, `expected` and `observed` revision, hash or outcome |
| `review-acceptance-failed` | Receipt `step`, capture `stage`, `reason`, and expected and observed OSTFP and MusicXML hashes |
| `review-timing-mismatch` | `stage` and the accepted and observed tempo and recording timing |
| `capture-json-invalid` | `file` and, for syntax errors, `line`, `column` and `characterOffset` |
| `capture-json-encoding` | `file`, `encoding` and `byteOffset` |
| `capture-file-too-large` | `file`, `limitBytes` and `observedAtLeastBytes` |
| `capture-verification-failed` | Other verification errors |

`referenceMatches` is present when the mismatched output matches another reference. It contains filenames for OSTFP and PCM mismatches and channel IDs for source WAV mismatches.

Use the JSON error code to identify export issues. PCM mismatch gives the first differing frame; other matching outputs appear in `referenceMatches`.

If WAV settings differ, `expected` and `observed` contain all four settings, while `mismatchedFields` lists only the differences. An unreadable header and truncated PCM have different codes.

A save-trace mismatch names the failed operation and field. For stale Undo, `step` is `undo` and `field` is `expectedStorageRevision`, with the required and supplied revisions.

JSON lines and columns start at 1; character and byte offsets start at 0. Reading stops once oversize is detected, so `observedAtLeastBytes` is a lower bound on file size.

<a id="diagnostic-fixture"></a>

### Try the diagnostics without a DAW

[DAW capture diagnostics in four languages](DAW_DIAGNOSTICS.md)

```sh
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics
python examples/sdk/musicxml-playback/check_daw_tempo_diagnostics.py tempo-diagnostics --check
python examples/sdk/musicxml-playback/check_daw_tempo_capture.py verify tempo-diagnostics/stale-undo \
  --save-trace tempo-diagnostics/stale-undo/save-trace.json --diagnostics-json
```

The version-1 fixture exports six synthetic 12 kHz captures. Each directory contains one intentional defect, covering a missing stem, a wrong sample rate, a wrong OSTFP checkpoint, a stale Undo revision, reused acceptance and malformed JSON. The exported `expectations.json` gives the expected exit status and required diagnostic fields for each case. Set the matching `--save-trace` or `--review-proof` option when its flag is present. Expected object fields are a subset of the returned diagnostic.

Synthetic files let you exercise diagnostics without starting a DAW. Each folder has one defect. Use `expectations.json` to compare the exit status and required fields with the adapter's JSON.

`--check` runs the capture verifier for every exported case. It checks that each returns the expected exit status, leaves stdout empty and writes one JSON diagnostic with the required fields on stderr. The fixture checker returns one report on stdout. It exits with status 1 when a case differs, including when a defect has been repaired and the verifier now succeeds.

`--check` returns one JSON report for all cases. The exit status is 1 if any case misses its expected error.

The independent Ubuntu diagnostic jobs in the develop SDK conformance workflow run both sample rates using synthetic reference captures. They retain `ostf-tempo-diagnostic-report` at 12 kHz and `ostf-tempo-diagnostic-report-48k` at 48 kHz.
