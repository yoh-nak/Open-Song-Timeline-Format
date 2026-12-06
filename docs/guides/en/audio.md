# Integrate a single audio operation

[![English](../../images/nav/lang-en.svg)](audio.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/audio.md) [![Español](../../images/nav/lang-es.svg)](../es/audio.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/audio.md)

[![Install SDK](../../images/nav/install-en.svg)](start.md) [![Build with AI](../../images/nav/build-en.svg)](build.md)

These six designs pair OSTF with external audio engines. The waveforms are schematic. SDK 0.6.0 reads and preserves source assets and checks supported bindings, edit plans and saved renders. Evaluate sound quality and separation with the engine you select.

A practice app that turns down the drums can implement just the stem workflow and its audition step. Vocal synthesis and pitch editing are independent choices. Each musical illustration is followed by a diagram for the developer integrating that operation.

[![Score & vocals](../../images/nav/score-en.svg)](score.md) [![Sessions & AI](../../images/nav/sessions-en.svg)](sessions.md) [![Listening lab](../../images/nav/lab-en.svg)](workshop.md#sound)

## Choose a task

- [Retune one note inside a recorded chord](#pitch)
- [Remove an unwanted sound and reconstruct the gap](#repair)
- [Estimate instrument stems from a mix](#stems)
- [Control pitch, harmonics, formants, consonants and breath](#timbre)
- [Lengthen a sustain while protecting pitch and attack](#warp)
- [Synthesize singing from lyrics, pitch, pronunciation and expression](#singing)

Use the published SDK 0.6.0 for the asset-inspection examples. The soft saturation example requires serial-dsp-tanh (0.10.0 candidate), and the 16/24-bit example requires wave-pcm-comparison (0.11.0 development). Run JavaScript examples as Node.js ES modules. [Install the SDK](score.md#setup)

A single-purpose tool checks the input identity, digest, length and frame range, then submits only the supported operation to its engine. Keep the original and report unresolved targets or unsupported features. Bind output as a new asset and audition before adoption. Audit a saved project with the CLI below.

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../read/en/examples/sdk/ostfp-audio-model.md)

Each JSON fragment below uses Audio Model 1.0. In a project, resolve the illustrative IDs to actual objects, analyses and assets.

<a name="hard-clip"></a>

## Test a hard clip on stereo samples

![Input amplitude, clipped signal and mixed output](../../images/workshop/hard-clip.svg)

The horizontal axis is the input amplitude for one channel. Follow the dashed line to see the effect alone. A sample of 0.75 doubles to 1.5 and is clipped to 0.5. Mixing that signal equally with the original gives 0.625 on the solid line. The other stereo channel follows the same rule independently.

The development SDK now produces the curve shown here. Read the hard-clip offer before selecting this graph. In SDK 0.8.0, asking to render it reports an unsupported graph.

Capability · `serial-dsp-hard-clip`

[Project](../../../examples/sdk/serial-hard-clip.ostfp) · [Graph](../../../examples/sdk/serial-hard-clip.dsp.json) · [Test vectors](../../../sdk/fixtures/serial-hard-clip.json) · [JavaScript](../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../examples/sdk/render-hard-clip.py)

<a name="pcm-depth"></a>

## Compare a 24-bit take with its reference

![The last right-channel sample differs by one quantization step](../../images/workshop/pcm-depth.svg)

Each column is a channel in one stereo frame. The diagram puts the 16-bit reference on the same scale as the 24-bit take. In frame 1 the left channel matches at 256. On the right, −1 in the 16-bit file becomes −256 on this scale, while the take contains −255. The largest difference is one 24-bit step, or 1/8,388,608 in normalized amplitude.

Run either example using the development SDK. It loads both WAV files by resource ID and checks their hashes before comparing the two frames. The output “unmet 2 1” means that the zero-error threshold was exceeded, two frames were compared, and the largest difference was one step on the 24-bit scale. Use the RMS criterion to average the squared differences across all channels and frames.

[JavaScript](../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../examples/sdk/pcm-depth/compare.py) · [report.json](../../../examples/sdk/pcm-depth/report.json)

To check a take against a reference stored in a project, open reference-project.ostfp. Its Manifest binds the reference to audio/reference-16.wav. Supply only the take, under the resource ID subject. Both examples print “subject unmet 2 1”. The first word identifies the recording supplied by the host. The peak difference in the diagram stays the same.

[reference-project.ostfp](../../../examples/sdk/pcm-depth/reference-project.ostfp) · [JavaScript](../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../examples/sdk/pcm-depth/compare-project.py)

![Two samples per stereo frame, one per mono frame](../../images/workshop/pcm-channel-mismatch.svg)

What if the take is stereo and the reference is mono? The two files below use the same clock. The numbers are stored sample values at their respective bit depths. A mono sample describes neither left nor right separately. The SDK reports the channel counts and stops before measuring the peak. Save the diagnostic as an audit if a collaborator needs to check the exact project, report and recordings. The audit records why comparison was unavailable.

Peak error reports the largest sample difference. RMS also includes quiet differences after a loud passage. Both decoders put samples on one signed 24-bit integer scale. For RMS the SDK sums the squared differences exactly, then converts the sum to binary64, divides by the sample count, takes the square root and divides by 8,388,608. Reordering the same pairs of samples gives the same result.

<a name="soft-saturation"></a>

## See how soft saturation rounds a peak

![Output amplitude versus input amplitude for tanh and hard clipping](../../images/workshop/tanh.svg)

Follow the green curve from an input of 1 to an output of about 0.761594. The dashed hard clip reaches its ceiling at 1. The soft curve already bends below that level and approaches the ceiling gradually. A stereo frame with inputs +1 and −1 produces the same curve on each channel with opposite signs.

The example sets drive, ceiling and mix to 1. Select the soft graph and pass decoded samples at 48 kHz. Run either example to print the two output amplitudes to six decimal places. Check the development SDK for the serial-dsp-tanh offer before requesting this render.

```text
0.761594 -0.761594
```

[OSTFP](../../../examples/sdk/serial-tanh.ostfp) · [JSON](../../../examples/sdk/serial-tanh.dsp.json) · [JavaScript](../../../examples/sdk/render-tanh.mjs) · [Python](../../../examples/sdk/render-tanh.py)

To check a port of this effect, sweep the left input from −8 to +8 in steps of 1/128 and reverse the sign on the right. Compare each output sample with tanh of its input. In the Windows test the largest error across all 4,098 samples was about 1.39 × 10⁻¹⁶ in JavaScript and 7.04 × 10⁻¹⁷ in Python. Both satisfied the absolute tolerance of 2⁻⁴⁸. A different PCM hash can therefore be consistent with the same curve.

<a name="biquad"></a>

## Check a biquad with one impulse

![Two input frames and a four-frame tail show the response of one biquad.](../../images/workshop/biquad-impulse.svg)

Feed the mono graph two frames, `1` and `0`, at 48 kHz. With `includeTail`, the SDK processes four additional zero-input frames. Both examples print `[0.25, 0.625, 0.5, 0.09375, -0.078125, -0.0625]`. Each channel starts with its own zeroed history.

The development SDK offers `serial-dsp-biquad`. Its graph takes five finite normalized coefficients, and the denominator must be stable. Check the coefficient and failure contracts before rendering user-supplied graphs.

[OSTFP](../../../examples/sdk/serial-biquad.ostfp) · [Graph JSON](../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../examples/sdk/render-biquad.mjs) · [Python](../../../examples/sdk/render-biquad.py)

A chain of gain `0.5` → biquad → one-frame delay starts the response one frame later. The fixture uses five tail frames to include that delay. For seven mono frames the render needs a frame budget of `7`, a node-sample budget of `21` and a delay budget of `1`. [JSON](../../../sdk/fixtures/serial-biquad.json)

<a name="inline-fir"></a>

## Apply a three-tap impulse response

![One input impulse followed by two zero frames produces the three coefficient values in order.](../../images/workshop/inline-fir-impulse.svg)

Send one 48 kHz mono sample of amplitude `1` to the `fir` graph. The graph stores the coefficients `[0.5, 0.25, -0.125]` in `kernel.coefficients`. With `includeTail`, the two zero-input frames reveal all three coefficients in the output. The example uses work budget `9` and history budget `3`.

[OSTFP](../../../examples/sdk/serial-inline-fir.ostfp) · [Graph JSON](../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../examples/sdk/render-inline-fir.py)

<a name="resource-fir"></a>

## Follow a binary64 coefficient resource

![The kernel names a resource, the Manifest binds it to an asset and the asset points to the binary file.](../../images/workshop/resource-fir-binding.svg)

The same three coefficients can live in a package member. In this sample, `kernel.resourceId` is `response`. The Manifest ties that ID to `response-binary64`, which identifies `dsp/response.f64le` and its digest. Three binary64 coefficients occupy exactly 24 bytes. Run either FIR example with `examples/sdk/serial-resource-fir.ostfp` as the argument to get the same impulse response.

[OSTFP](../../../examples/sdk/serial-resource-fir.ostfp) · [Resource graph JSON](../../../examples/sdk/serial-resource-fir.dsp.json)

<a name="wav-fir"></a>

## Use part of a WAV as the FIR kernel

![Frames 1 and 2 in the bound PCM16 WAV become the FIR coefficients.](../../images/workshop/wav-fir-window.svg)

Both graphs select two frames starting at frame `1`. `mono-shared` uses the same impulse response on both sides. `parallel` takes the left and right responses from the corresponding source channels. The decoder divides the signed PCM16 values by 32768 and preserves the selected samples' levels.

[OSTFP](../../../examples/sdk/serial-wav-fir.ostfp) · [Graph JSON](../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../examples/sdk/render-wav-fir.py)

<a name="wav-fir-projection"></a>

### Compare a candidate with its 5.4 projection

Run these commands from the repository root with an installed SDK. The sample migrates the WAV-backed FIR project, then writes a 5.4-compatible copy. Keep the candidate archive to access the source history reported as omitted by the projection.

```sh
ostf-convert migrate-draft examples/sdk/serial-wav-fir.ostfp fir-draft.ostfp
ostf-convert migrate-candidate fir-draft.ostfp fir-candidate.ostfp
ostf-convert project-candidate fir-candidate.ostfp fir-compatible.ostfp
node examples/sdk/render-wav-fir.mjs --candidate fir-candidate.ostfp
python examples/sdk/render-wav-fir.py --candidate fir-candidate.ostfp
```

Run the same sample on `examples/sdk/serial-wav-fir.ostfp` and on `fir-compatible.ostfp` without `--candidate`. Both bindings should print the same four Float64 samples per graph, including the tail. The sample exercises bounded serial FIR graphs. A project can retain DSP graphs whose processing requires another renderer.

<a name="wav24-fir"></a>

## Compare FIR responses from PCM16 and PCM24

The PCM16 value `16384` and the PCM24 value `4194304` both decode to amplitude `0.5`. The new OSTFP contains `parallel` in PCM16 and `parallel-pcm24` with the equivalent packed PCM24 window. Run both graphs on the same impulse to compare their output.

The `extrema-pcm24` graph uses a full-width extensible WAV. Its largest positive sample is `8388607 / 8388608`, its smallest negative sample is `-1`, and the last tap in each channel is one signed step from zero. The sample exercises sign extension across all three bytes.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav24-fir.ostfp parallel parallel-pcm24 extrema-pcm24
```

[OSTFP](../../../examples/sdk/serial-wav24-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav24-fir.dsp.json)

<a name="wav32-fir"></a>

## Read signed PCM32 as FIR coefficients

The `parallel`, `parallel-pcm24` and `parallel-pcm32` graphs use the same amplitudes at three integer widths. The `extrema-pcm32` window contains the signed endpoints and one-step samples. The decoder divides PCM32 integers by `2147483648`. WAVs with 24 valid bits stored in 32 bits report an unsupported format.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav32-fir.ostfp parallel parallel-pcm24 parallel-pcm32 extrema-pcm32
```

[OSTFP](../../../examples/sdk/serial-wav32-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav32-fir.dsp.json)

<a name="float32-fir"></a>

## Use a Float32 WAV impulse response

The Float32 graphs read the value of each selected sample directly. The classic tag and the extensible float subtype are supported. In the classic example, the first left-channel tap is `1.5`, so the first left output is also `1.5` for an input of `1`. A non-finite sample in either channel of the selected window stops the request before convolution.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav-float-fir.ostfp parallel-f32 extensible-f32
```

[OSTFP](../../../examples/sdk/serial-wav-float-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav-float-fir.dsp.json)

<a name="pcm8-fir"></a>

## Use an unsigned PCM8 WAV response

The example selects bytes `0`, `128` and `255` from a mono WAV, then applies coefficients `-1`, `0` and `127 / 128` to both channels. The RIFF pad at the end of the five-byte data chunk does not enter the coefficient window.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav8-fir.ostfp pcm8-shared
```

[OSTFP](../../../examples/sdk/serial-wav8-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav8-fir.dsp.json)

<a name="sample-peak-limiter"></a>

## Apply one limiter gain to both stereo channels

Set the sample ceiling to 0 dBFS, lookahead to zero and release to one frame. The left sample triggers the first reduction. On the next frame the shared gain recovers toward 1. The right sample then triggers a stronger reduction. Values in the figure are rounded.

![Three stereo input and output pairs show the same gain on both channels in each frame.](../../images/workshop/linked-sample-peak.svg)

```sh
node examples/sdk/render-limiter.mjs
python examples/sdk/render-limiter.py
```

[OSTFP](../../../examples/sdk/serial-limiter.ostfp) · [JSON](../../../examples/sdk/serial-limiter.dsp.json)

### Follow the delayed output of the limiter

With two frames of lookahead, raw frame 2 emits input frame 0. The right-channel peak of 4 at input frame 1 already reduces both channels of frame 0 by 0.25. The first two raw frames are silent. With includeTail enabled, the two declared tail frames use zero input and emit the last two delayed frames. Subtract compensationFrames from the raw frame number to place the result on the timeline.

![The peak at frame 1 attenuates the stereo pair from frame 0, emitted at raw frame 2. The last two pairs are emitted in the tail.](../../images/workshop/limiter-lookahead.svg)

```sh
node examples/sdk/render-limiter.mjs --lookahead
python examples/sdk/render-limiter.py --lookahead
```

<a name="linked-compressor"></a>

## Control stereo dynamics with a linked compressor

At a 0 dBFS threshold and 2:1 ratio, the 4-unit left sample causes both channels to use half gain. On the next frame the right sample determines the common gain. Applying the same gain preserves the relative channel level within each frame. The example has zero attack, release, knee and makeup. A soft knee gives a gradual transition around the threshold. Longer attack and release settings smooth the detected amplitude over time.

![The larger stereo sample determines one compressor gain per frame. An input of (4, −2) becomes (2, −1).](../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

```sh
node examples/sdk/render-compressor.mjs
python examples/sdk/render-compressor.py
```

[OSTFP](../../../examples/sdk/serial-compressor.ostfp) · [JSON](../../../examples/sdk/serial-compressor.dsp.json)

<a name="pitch"></a>

## Retune one note inside a recorded chord

Correcting the middle note of a recorded chord depends on how well an engine can isolate it and preserve its timbre.

![An estimated E4 moves up 100 cents to F4 between C4 and G4.](../../images/workflows/pitch.svg)

*An estimated E4 moves up 100 cents to F4 between C4 and G4.*

**Implementation**　Analyze the source interval with a polyphonic engine. Retain the note hypothesis, isolation status and usable waveform or mask. Target its `targetObjectId` with a `pitch-shift` of `cents: 100`. Render externally and compare with the original at equal level. Check leakage into neighboring notes and the attack before adopting.

![Select the estimated E4 in the chord → Shift the isolated waveform or masked component by 100 cents → At equal level compare C4, G4 and the attack / Keep the source when isolation is inadequate](../../images/implementation/en/pitch.svg)

[Hear the chord before and after retuning](workshop.md#sound)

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

![Mark the unwanted click + Listen to consonant and ambience on both sides → Repair engine estimates the selected interval → Bind the patch and audition its edges and the vocal](../../images/implementation/en/repair.svg)

[Hear the dropout and its repair](workshop.md#sound)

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

![Source mix and starting frame → Separator returns aligned estimates → Audition the estimated drum stem alone / Recombine stems and listen for bleed](../../images/implementation/en/stems.svg)

[Solo the estimated middle tone and the residual](workshop.md#sound)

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

![Voice analysis and consonant, vowel and breath regions → Choose controls supported by the engine for each region → Adjust vowel F0, harmonics and formants / Adjust consonant or breath level and compare diction](../../images/implementation/en/timbre.svg)

[Try each of the five voice controls](workshop.md#voice)

| Control | Input to the engine | Listen for this when changing only that control |
|---|---|---|
| Pitch | Fundamental frequency (F0) curve in voiced intervals | Vowel colour and consonant timing stay steady |
| Harmonics | Level of each harmonic in a voiced interval | Timbre changes with F0 held steady |
| Formants | Vowel resonance peaks and the requested shift | Vowels remain distinct at the same pitch |
| Consonants | Consonant interval and component gain | Definition of /s/ and onset of the following vowel |
| Breath | Estimated breath component and gain | The vowel ending and room decay remain audible |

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

![Pin the source start and attack + Map the endpoint from frame 24000 to 36000 → Send anchors and pitch policy to a stretch engine → Compare duration, pitch and transient with the source](../../images/implementation/en/warp.svg)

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

### Listen to the same note at two lengths

Play these WAVs in sequence. You hear the same 440 Hz A, with an extra quarter-second between the attack and release. The figure shows levels measured from the downloadable PCM in 5 ms windows.

[Original (0.50 s)](../../../examples/sdk/anchored-sustain/source.wav) · [Extended (0.75 s)](../../../examples/sdk/anchored-sustain/extended.wav) · [Python example to recreate the WAVs](../../../examples/sdk/anchored_sustain.py)

![Both RMS envelopes have the same onset. The release moves from near 500 ms to near 750 ms.](../../images/workflows/sustain-envelope.svg)

For this synthetic note, two copies of a phase-aligned 55-cycle interval extend the steady tone. The first and last 12000 frames match the original PCM exactly. Apply a suitable stretch engine to real voices or chords and check their pitch and attack separately.

<a name="singing"></a>

## Synthesize singing from lyrics, pitch, pronunciation and expression

Keep the melody and try different phrasing or voices without re-entering the lyrics.

![Three aligned vowels and notes go into a voice engine, which produces an audio asset.](../../images/workflows/singing.svg)

*Three aligned vowels and notes go into a voice engine, which produces an audio asset.*

**Implementation**　Resolve the voice, notes and lyric alignments. Convert ticks using the tempo map, map phonemes to the engine's dictionary, and pass supported dynamics and expression. Bind the generated audio to its source Score and retain voice and configuration provenance. Audition diction, timing and breaths. Naturalness depends on the external singing engine.

![Linked lyrics, phonemes and notes + Tempo, supported dynamics and expression → Map the dictionary and synthesize in the singing engine → Bind voice audio to the Score and audition diction and breaths](../../images/implementation/en/singing.svg)

[Listen to three syllables rendered from their Score](workshop.md#voice)

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../read/en/examples/sdk/ostfp-audio-model.md)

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

[![API reference](../../images/nav/api-en.svg)](../../read/en/sdk/API_REFERENCE.md) [![Download](../../images/nav/download-en.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/en/spec/6.0/SPECIFICATION.md) · [SDK coverage in this checkout](../../../sdk/SCOPE.json)
