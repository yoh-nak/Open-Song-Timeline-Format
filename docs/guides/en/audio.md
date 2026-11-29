# Integrate a single audio operation

[![English](../../images/nav/lang-en.svg)](audio.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/audio.md) [![Español](../../images/nav/lang-es.svg)](../es/audio.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/audio.md)

These six designs pair OSTF with external audio engines. The waveforms are schematic. SDK 0.1.0 reads and preserves source assets and checks supported bindings, edit plans and saved renders. Evaluate sound quality and separation with the engine you select.

[![Score & vocals](../../images/nav/score-en.svg)](score.md) [![Sessions & AI](../../images/nav/sessions-en.svg)](sessions.md)

## Choose a task

- [Retune one note inside a recorded chord](#pitch)
- [Remove an unwanted sound and reconstruct the gap](#repair)
- [Estimate instrument stems from a mix](#stems)
- [Control pitch, harmonics, formants, consonants and breath](#timbre)
- [Lengthen a sustain while protecting pitch and attack](#warp)
- [Synthesize singing from lyrics, pitch, pronunciation and expression](#singing)

Install the SDK 0.1.0 npm archive or wheel, then run the examples from the root of this repository checkout. Run JavaScript as a Node.js ES module. [Install the SDK](score.md#setup)

A single-purpose tool checks the input identity, digest, length and frame range, then submits only the supported operation to its engine. Keep the original and report unresolved targets or unsupported features. Bind output as a new asset and audition before adoption. Audit a saved project with the CLI below.

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../../examples/sdk/ostfp-audio-model.md)

Each JSON fragment below uses Audio Model 1.0. In a project, resolve the illustrative IDs to actual objects, analyses and assets.

<a name="pitch"></a>

## Retune one note inside a recorded chord

Correcting the middle note of a recorded chord depends on how well an engine can isolate it and preserve its timbre.

![An estimated E4 moves up 100 cents to F4 between C4 and G4.](../../images/workflows/pitch.svg)

*An estimated E4 moves up 100 cents to F4 between C4 and G4.*

**Implementation**　Analyze the source interval with a polyphonic engine. Retain the note hypothesis, isolation status and usable waveform or mask. Target its `targetObjectId` with a `pitch-shift` of `cents: 100`. Render externally and compare with the original at equal level. Check leakage into neighboring notes and the attack before adopting.

`$defs/Operation`

```json
{
  "id": "retune-e",
  "kind": "pitch-shift",
  "targetObjectId": "estimated-e4",
  "coordinateSpace": "original-source-frames",
  "cents": 100
}
```

<a name="repair"></a>

## Remove an unwanted sound and reconstruct the gap

A click behind a singer can overlap a consonant you want to keep. Audition the target and surrounding material first.

![The repair fills one source-frame interval using sound on both sides.](../../images/workflows/repair.svg)

*The repair fills one source-frame interval using sound on both sides.*

**Implementation**　Select the noise object and source-frame interval or time-frequency mask. Let an external repair engine estimate the missing content from surrounding context. Bind the new waveform as a separate asset. Record `replace` with its `replacementRepresentationId`. Listen for edge clicks and interrupted ambience.

`$defs/Operation`

```json
{
  "id": "patch-click",
  "kind": "replace",
  "targetObjectId": "click",
  "coordinateSpace": "original-source-frames",
  "replacementRepresentationId": "patch-wave"
}
```

<a name="stems"></a>

## Estimate instrument stems from a mix

A practice app can offer a quieter drum part by exposing stems for audition.

![A mixed waveform gives rise to separate percussive and sustained estimates.](../../images/workflows/stems.svg)

*A mixed waveform gives rise to separate percussive and sustained estimates.*

**Implementation**　Send the mix to a separation engine and record the `source-separation` analysis. Give each output a `kind: stem` object, estimated provenance, hypothesis and bound waveform. Align the source frames, inspect bleed and audition the recombined stems. Recorded isolation requires its own recording evidence.

`$defs/Object`

```json
{
  "id": "drums",
  "kind": "stem",
  "sourceRange": {
    "sourceId": "mix",
    "startFrame": 0,
    "frameCount": 48000
  },
  "provenance": "estimated",
  "isolation": "estimated",
  "analysisId": "separate-1",
  "hypothesisId": "drums-h1"
}
```

<a name="timbre"></a>

## Control pitch, harmonics, formants, consonants and breath

A vocal editor can brighten a vowel while preserving the leading consonant and the breath at its end.

![Fundamental pitch, resonances and air occupy different controls and time regions.](../../images/workflows/timbre.svg)

*Fundamental pitch, resonances and air occupy different controls and time regions.*

**Implementation**　An analysis engine estimates voiced and unvoiced regions, harmonic envelopes and breath. Use `pitch-curve` for pitch and `formant-shift` for formants when supported. Carry specialized harmonic and breath controls as an `engine-operation` with its namespaced feature and parameters. Supply an accepted render to consumers lacking the feature.

`$defs/Operation`

```json
{
  "id": "breath-level",
  "kind": "engine-operation",
  "targetObjectId": "breath",
  "coordinateSpace": "original-source-frames",
  "feature": "org.example.voice.breath-gain",
  "parametersAssetId": "breath-parameters",
  "engine": {
    "id": "org.example.voice",
    "version": "1.0.0"
  }
}
```

<a name="warp"></a>

## Lengthen a sustain while protecting pitch and attack

Stretch the tail of a phrase while keeping its initial hit on the beat.

![The attack stays anchored. The endpoint moves from 24000 to 36000 frames.](../../images/workflows/warp.svg)

*The attack stays anchored. The endpoint moves from 24000 to 36000 frames.*

**Implementation**　Author monotonic source-frame to output-offset anchors. Pin the start and attack, move the endpoint, and set `pitchPolicy: preserve` on `time-warp`. An external stretcher renders the result. Check duration, pitch, transient position and smearing against the retained original.

`$defs/Operation`

```json
{
  "id": "extend-tail",
  "kind": "time-warp",
  "targetObjectId": "sustain",
  "coordinateSpace": "original-source-frames",
  "anchors": [
    {
      "sourceFrame": 0,
      "outputOffsetFrame": 0
    },
    {
      "sourceFrame": 12000,
      "outputOffsetFrame": 12000
    },
    {
      "sourceFrame": 24000,
      "outputOffsetFrame": 36000
    }
  ],
  "pitchPolicy": "preserve"
}
```

<a name="singing"></a>

## Synthesize singing from lyrics, pitch, pronunciation and expression

Keep the melody and try different phrasing or voices without re-entering the lyrics.

![Three aligned vowels and notes go into a voice engine, which produces an audio asset.](../../images/workflows/singing.svg)

*Three aligned vowels and notes go into a voice engine, which produces an audio asset.*

**Implementation**　Resolve the voice, notes and lyric alignments. Convert ticks using the tempo map, map phonemes to the engine's dictionary, and pass supported dynamics and expression. Bind the generated audio to its source Score and retain voice and configuration provenance. Audition diction, timing and breaths. Naturalness depends on the external singing engine.

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../../examples/sdk/ostfp-audio-model.md)

## Try a processor shipped in the SDK

Pass one stereo frame at 48 kHz through the included graph. It doubles the level, inverts polarity and delays by two frames.

```python
import struct
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project, render_portable_dsp_serial

limits = OstfpLimits(max_archive_bytes=1_000_000, max_members=25,
                     max_expanded_bytes=1_000_000)
project = open_project(Path("examples/sdk/serial-delay.ostfp").read_bytes(), limits)
result = render_portable_dsp_serial(
    project, "delayed-inversion", struct.pack("<2d", 1.0, -0.5),
    dict(sampleRateHz=48000, channels=2, includeTail=True,
         maxFrames=3, maxNodeSamples=12, maxDelaySamples=4))
print(result["status"], struct.unpack("<6d", result["output"].copy_bytes()))
```

`complete (0.0, 0.0, 0.0, 0.0, -2.0, 1.0)`

[serial-delay.ostfp](../../../examples/sdk/serial-delay.ostfp) · [Graph JSON](../../../examples/sdk/serial-delay.dsp.json)

## Further reading

[![API reference](../../images/nav/api-en.svg)](../../../sdk/API_REFERENCE.md) [![Download](../../images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
