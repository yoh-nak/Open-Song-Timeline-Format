# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/source-separation/README.md)



<a id="planar"></a>

## Offline clip integration · 2026.12.21-rc.4

Run [ostf_separation_planar_v1](../../../../../sdk/source-separation/include/ostf_separation.h) on a host worker for a selected clip. Pass the clip's first timeline frame, one or two contiguous float planes and two sets of destination planes. Select HPSS with a null guide or pitch-comb with clip-relative notes. The method descriptor supplies the two roles. Instrument stems remain unavailable.

The progress callback runs at zero and after each staged block. Return nonzero to cancel, including at the last block. Publish both tracks only after status 0. Keep the buffers private and valid throughout. This offline route stages both full outputs in memory. For long sessions use the existing block callbacks. Older binaries lack this symbol.

~~~c
ostf_separation_planes_v1 pcm = {
    {left, right}, {{harmonicL, harmonicR}, {percussiveL, percussiveR}}, frames
};
ostf_separation_result_v1 result;
int status = ostf_separation_planar_v1(
    OSTF_SEPARATION_COMPONENTS, "hpss", NULL, 0, origin, frames, 2, rate,
    4096, &pcm, NULL, NULL, &result);
~~~

[planar_host](../../../../../sdk/source-separation/examples/installed-c/planar.c) → [clip_worker](../../../../../sdk/source-separation/examples/installed-c/worker.c) → [C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) → outputs[role][channel]

Capture a stable selection and its edit revision. Keep the module loaded until the worker returns and you have copied any borrowed role strings. On the editor thread, reject stale results if the source changed. Insert both tracks together at result.input_start. The example loads a native module, with no DAW or plug-in format dependency.

Use disjoint output planes with capacity ≥ frames. Provide 1–65536 frames per block and finite input in [−1, 1]. Status 1 means invalid input, 2 allocation failure, 3 cancellation, 4 I/O failure and 5 unsupported method. On failure accepted_frames counts discarded work, even when it equals the clip length.

## Whole-clip HPSS

Use this C++17 preview in an editor or a plug-in worker to turn down attacks during practice. Call the C function once per clip outside the audio callback. No OSTF file or model is required.

```c
#include "ostf_hpss.h"
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

Pass three disjoint buffers of frames × channels interleaved floats. Use positive frames and Hz, one or two channels and finite input in [-1, 1]. Both outputs keep the input clock and length. Peaks can exceed unity. Return codes are 0 for success, 1 for invalid arguments and 2 for allocation failure. Errors leave both outputs unchanged.

A 1024-sample Hann window advances by 256 samples. Both channels share a mask. Across nine frames, the lower quartile replaces the median power only with full context and a median above eight times that quartile. Power exceeding four times the sustained estimate strengthens the attack. Short clips have limited context. The C ABI and output order are unchanged, but estimates change. Keep previous renders for exact recall.

```text
PCM ──┬── HPSS ────────── H ──────┬── H + P ≈ PCM
      └── PCM − H ─────── P ──────┘
                                    H + 0.3 × P
```

Build from this directory. The Python example writes three PCM16 WAV files at a shared gain in a new folder. Omit the input to synthesize four seconds. Adjust the library path for your build and use --dll-dir for Windows runtime dependencies.

```sh
cmake -S . -B build -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release -V
python examples/separate.py build/libostf_separation.so demo
python examples/separate.py build/libostf_separation.so stems input.wav
```

<a id="pitch-guided"></a>

## pitch-guided

### 2026.12.21-rc.3

In the Python --refine-harmonics example, false changes fell from 16 to zero across 64 synthetic mixtures lasting 80–200 ms. All 16 solo decay controls corrected ±25 cent offsets.

partial-consensus/3 checks harmonic amplitude and phase in five windows inside each note. It keeps the guide if variation relative to the candidate exceeds 2% of the measured energy and the guide explains over half that variation. At 44.1 and 48 kHz both outputs for six adjacent notes matched concatenated single-note renders. No continuous tracking. Defaults and C ABI are unchanged. Replay an earlier result with the saved guide array via --guide without refinement.

```text
220 Hz + (216.8 or 223.2 Hz)    × 4 phases
ms                   80  100  120  150  159  160  175  200
rc.2 changes / 8      2    2    4    4    2    2    0    0
rc.3 changes / 8      0    0    0    0    0    0    0    0
```

`python tests/check_short.py LIBRARY`

[Python](../../../../../sdk/source-separation/tests/check_short.py) · [rc.2 JSON](../../../../../sdk/source-separation/tests/short-rc2.json) · [rc.3 JSON](../../../../../sdk/source-separation/tests/short.json)

### 2026.12.21-rc.2

The Python --refine-harmonics example reduced false guide changes from 16 to 0 in 32 synthetic mixtures. Across four takes by another singer, target error fell in 7 of 8 detuned cases compared with the uncorrected guide.

partial-consensus/2 keeps the guide when two or more requested harmonics remain at least two frequency bins from the candidate peaks with at least 1/16 of their power. Unresolved or weak competitors can escape detection. Defaults and C ABI are unchanged. Replay an old result with its saved guide array via --guide and no refinement.

Arithmetic means in dB for eight ±25 cent cases with 277 Hz backing. All four reference guides stayed unchanged. Backing leakage increased by up to 0.54 dB. Pass the folder containing the listed WAVs to --takes.

```text
dB (8)                 guide    partial-consensus/2
target error           -7.35         -13.85
target → residual      -7.35         -14.14
backing → target      -27.27         -27.23
```

`python tests/check_competing.py LIBRARY --takes takes`

[Python](../../../../../sdk/source-separation/tests/check_competing.py) · [rc.1 JSON](../../../../../sdk/source-separation/tests/competing-rc1.json) · [rc.2 JSON](../../../../../sdk/source-separation/tests/competing.json) · [Human Voice Dataset WAV / MIT](../../../../../sdk/source-separation/tests/other-voices.json)

### 2026.12.21-rc.1

The Python example adds --refine-harmonics. Target error fell in all 24 detuned cases across four VocalSet vowels. Backing leakage increased by up to 2.49 dB.

Try this on sustained notes with a weak fundamental. Requires --guide and excludes --refine-guide. Over at most 200 ms at the note center, check harmonics 2–8. Require at least three estimates within an 8 cent range and harmonic indices with greatest common divisor 1. Apply the median offset only for magnitudes of 6–50 cents. Keep the input for fewer than 16 periods or insufficient evidence. In result.json, requested_guide is the input, guide the applied value and guide_refinement is partial-consensus/1. Defaults and C ABI are unchanged. No continuous tracking or instrument identification.

Arithmetic means of dB values for ±25 cents with 277 Hz backing and 0, 9 or 18 dB/s fades. Twelve reference guides stayed unchanged. These conditions reuse four short excerpts.

```text
dB (24)               steady-phase/3    partial-consensus/1
target error               -2.82              -10.84
target → residual          -2.92              -11.02
backing → target          -25.91              -26.10
```

```sh
python examples/result.py LIBRARY out input.wav --guide notes.json --refine-harmonics
python tests/check_partials.py LIBRARY --voices voices
```

[Python](../../../../../sdk/source-separation/tests/check_partials.py) · [JSON](../../../../../sdk/source-separation/tests/partials.json) · [VocalSet CC BY 4.0](../../../../../sdk/source-separation/tests/voice-sources.json)

### 2026.12.20-rc.6

The Python example steady-phase/3 accepts stable pitches with exponential decay. Corrections of a +25 cent offset on a synthetic 220 Hz tone rose from 6 to 12 of 12 cases. No false corrections occurred in 96 neighbor tests.

With --refine-guide, a rejected constant tone gets a second check at nine positions. Both channels must fit a shared exponential decay with at least 25% amplitude remaining and at most 4% relative complex amplitude error at each position. The example mixes a 9 dB/s decay with 277 Hz for one second. No continuous tracking or instrument identification. To replay an earlier result, supply the saved guide array via --guide without --refine-guide.

```text
220 Hz + 277 Hz      guide (Hz)    target error (dB)
steady-phase/2         223.20          -10.94
steady-phase/3         220.00          -25.51
```

`python tests/check_decay.py LIBRARY` · [Python](../../../../../sdk/source-separation/tests/check_decay.py) · [JSON](../../../../../sdk/source-separation/tests/decay.json)

### 2026.12.20-rc.5

The Python example uses steady-phase/2 to reduce false corrections. With a 220 Hz target and a 218 or 222 Hz neighbor, changes to the correct guide fell from 30 to 0 across 48 cases.

Nine windows spaced over up to half a second check the amplitude and phase of the proposed tone. More than 2% varying energy keeps the input guide. We tested three amplitude ratios and eight phases. Both ±6 Hz/s sweeps kept the supplied pitch. This does not track pitch continuously and can skip level-changing notes. To replay rc.4, pass the saved guide array to --guide without --refine-guide.

```text
220 Hz + 222 Hz   (2:1, 0°)
steady-phase/1    +12.9892 cent
steady-phase/2      0.0000 cent
```

[Python](../../../../../sdk/source-separation/tests/check_nearby.py) · [JSON](../../../../../sdk/source-separation/tests/nearby.json)

### --refine-guide

Use --refine-guide with --guide for sustained notes. steady-phase/3 compares phase across four overlapping windows near each note center. It adjusts at most 50 cents and keeps one pitch per note. Short, weak or unstable evidence leaves the guide unchanged. Both channels share the correction. result.json keeps requested_guide and the effective guide. Omitting the flag preserves the previous behavior. A nearby stronger tone can mislead the estimate.

Optional guide refinement in the Python example. For a 220 Hz tone with 277 Hz accompaniment, target error fell at ±25 and ±50 cents. The residual strike stayed at frame 72000 with 95.83% peak amplitude. Four VocalSet vowels at +25 cents were unchanged. No continuous tracking or instrument identification.

```sh
python examples/result.py LIBRARY corrected --guide examples/pitch.json --refine-guide
python tests/check_nearby.py
python tests/check_refinement.py LIBRARY --voices voices
```

```text
220 Hz + 277 Hz     target error (dB)
guide (cent)       -50      -25       0      +25      +50
pitch-comb/1      -2.89   -11.55   -27.16   -11.10    -2.70
steady-phase/3   -27.16   -27.16   -27.16   -27.16   -27.16
```

[Python](../../../../../sdk/source-separation/tests/check_refinement.py) · [JSON](../../../../../sdk/source-separation/tests/refinement.json)

2026.12.20-rc.3 adds optional pitch-guided extraction. The standalone C++17 library and Python standard library example require no OSTF SDK package. Windows x64 only tested. No DAW or listening panel.

To rehearse a known melody, supply one fundamental per note. The offline CPU method pitch-comb/1 averages samples at matching phases, independently in each channel. It needs no learned model. Other sources at the same pitch or its harmonics also pass. Unpitched consonants may stay in the residual.

```text
0                    96000                  192000 frames @ 48000 Hz
|------ 220 Hz -------|------- 330 Hz -------|
PCM → pitched-target + residual ≈ PCM
```

Query OSTF_SEPARATION_PITCH at index 0. If absent, disable guided extraction. Call the function below with a nonempty, sorted array of nonoverlapping clip-relative spans. The older unguided call returns 5 for pitch-comb. The HPSS entry points and instrument-stems availability are unchanged.

```c
#include <ostf_separation.h>
typedef struct {
    uint64_t start_frame;
    uint64_t frames;
    double frequency_hz;
} ostf_pitch_span_v1;

int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

Mono or stereo at 8000–192000 Hz. Each span covers at least six periods at 50–1600 Hz. The target fades over 3 ms at each edge. Gaps pass unchanged to residual. Reads may extend by up to 100 ms on either side. Use the block and failure rules below. Invalid guides return 1 before reading.

```sh
python examples/result.py build/libostf_separation.so guided --guide examples/pitch.json
python tests/check_pitch.py build/libostf_separation.so
```

With a 220 Hz guide, leakage of a 277 Hz tone was −38.77 dB. Unison and octave tones leaked at about −0.02 dB. Four VocalSet vowels mixed with a 277 Hz tone had target error of −16.64 to −8.16 dB relative to the isolated vowel, including fades. Each guide used the isolated recording. These probes do not establish instrument separation.

[C](../../../../../sdk/source-separation/examples/installed-c/pitch.c) · [JSON](../../../../../sdk/source-separation/examples/pitch.json) · [Python](../../../../../sdk/source-separation/tests/check_pitch.py) · [VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [JSON](../../../../../sdk/source-separation/tests/pitch-measurements.json)

## HPSS

The original HPSS enumeration lists only hpss and its two roles in order, harmonic and percussive. Use the capability query for other methods.

```c
const char *ostf_separation_method_v1(size_t index);
const char *ostf_separation_role_v1(const char *method, size_t output);
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
    size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
    ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel, uint64_t *written_frames);
```

Use a worker with a stable seekable source. Supply 1–65536 output frames per block and the same PCM layout as above. Offsets start at frame zero. Reads overlap by design and require the exact requested count. The writer accepts both temporary buffers together with zero on success. Keep the accepted frame count separate from user data.

Cancellation is optional. Return nonzero before a read, after a read or before a write to stop with code 3. A short read or rejected write returns 4. The required written_frames counts only accepted pairs. Discard the partial job on failure. A completed job emits exactly the input frame count on both outputs.

```text
read    [context | 65521 frames | context]
write            [H + P aligned] [next ...]
```

The MIT example synthesizes its own chord and eight decaying strikes at 48 kHz. Solo leakage is energy in the wrong output relative to the input. Mixture error compares each estimate with its clean reference. Measure peak change from −5 to +20 ms around each onset and energy change in the first 10 ms.

```sh
python examples/measure_hpss.py build/libostf_separation.so
```

## Install for an external C project

Build and install the preview into a prefix, then configure the separate C example against that prefix. A static consumer must enable C++ for linking. On Windows the shared example copies the DLL alongside the executable.

```sh
cmake --install build --config Release --prefix install
cmake -S examples/installed-c -B build-client -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-client --config Release
ctest --test-dir build-client -C Release --output-on-failure
```

Link to the imported CMake target OSTFSeparation::ostf_separation and call ostf_hpss_v1 on a PCM buffer. The install includes the C header and the MIT license. [External C example](../../../../../sdk/source-separation/examples/installed-c/CMakeLists.txt)

<a id="separation-result"></a>

## separation-result/1

Use the installed C header to list methods for each capability. The zero-based query returns a borrowed descriptor or NULL. Only harmonic-percussive offers hpss. Instrument stems have no qualified method. Unknown pairs return 5 without reading PCM. Keep the original entry points for older libraries.

```c
#include <ostf_separation.h>
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

```text
harmonic-percussive → hpss/2 → [0] harmonic     i → input_start + i
                             → [1] percussive   i → input_start + i
instrument-stems    → NULL
```

Method revision 2 identifies the transient weighting. Model, model version and model license are null. MIT applies to code only. The result separates the offline CPU build target from the tested Windows x64 environment. Both outputs share the input rate, channels and accepted frame count.

Set input_start to the placement of the first PCM frame. Callbacks remain clip-relative. Use the block rules above. Pass a separate result pointer. Missing arguments or an overflowing end return 1. Publish only after status 0. Discard both tracks on any failure, even if accepted_frames is positive.

The Python example holds a clip in memory. It publishes a new directory containing result.json and two PCM16 WAVs after all writes succeed. Divide signed samples by pcm16_scale. Supply a WAV after the directory or omit it for the demo. This JSON is an example exchange format outside OSTF documents.

```sh
python examples/result.py install/lib/libostf_separation.so result --origin 4294967313
python tests/check_result.py install/lib/libostf_separation.so
```

[C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) · [C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/result.py) · [JSON](../../../../../sdk/source-separation/tests/result.json)

On Windows x64 the chord leaked into percussion at −21.03 dB, versus −12.20 dB previously. Strike leakage into sustained sound fell from −3.69 to −10.94 dB. All eight peak times matched. Initial energy loss fell from 4.88–5.81 to 1.47–1.98 dB.

```text
                         2026.12.18-rc.1    2026.12.20-rc.1
H → P (dB)                 −12.20      →       −21.03
P → H (dB)                  −3.69      →       −10.94
```

For the optional voice check, place the four original WAVs listed in voice-sources.json in voices/. Each hash is checked before taking 7728 frames at 44.1 kHz and adding a synthetic broadband strike. Leakage from these sustained vowels into percussion dropped by 2.46–7.60 dB. These are development fixtures, not a blind listening test or vocal isolation. Omit --voices to run only synthetic probes.

```sh
python tests/check_quality.py install/lib/libostf_separation.so --voices voices
python examples/compare_hpss.py old/libostf_separation.so install/lib/libostf_separation.so --voices voices
```

[VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [Python](../../../../../sdk/source-separation/examples/compare_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/comparison.json)

Evaluate instrument stems separately for each method, model revision, role set and runtime. Require licensed, isolated reference tracks, a fixed mix, input alignment and per-role leakage, distortion and attack criteria declared before measurement. A missing reference leaves that combination unevaluated. HPSS cannot qualify it.

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
