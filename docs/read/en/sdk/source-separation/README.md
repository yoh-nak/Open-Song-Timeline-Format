# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/source-separation/README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/source-separation/README.md)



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

HPSS returns exactly two estimates in order: harmonic (sustained sound), then percussive (attacks and residual). Enumerate methods from zero to NULL and query each output the same way. Unknown methods return NULL. Only hpss is available. Older libraries without these symbols still support the original whole-clip call.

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
