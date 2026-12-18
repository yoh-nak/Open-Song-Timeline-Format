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

HPSS uses 1024-sample Hann windows every 256 samples at all rates. Nine-point time and frequency medians of channel-summed power give a shared soft mask. The remainder includes attacks and any leakage. Short clips have little context. This does not isolate vocals or individual instruments.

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
python examples/measure_hpss.py install/lib/libostf_separation.so
```

In the Windows x64 synthetic test, leakage was −12.20 dB into percussive and −3.69 dB into harmonic. All eight peak positions were unchanged, but peaks fell by 2.33–2.94 dB and initial energy by 4.88–5.81 dB. These measurements do not characterize recordings.

Future model methods require separate IDs, ordered source roles, licensed references and per-role leakage, distortion and transient measurements. HPSS results do not measure vocal, drum or bass isolation.

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

## Install for an external C project

Build and install the preview into a prefix, then configure the separate C example against that prefix. A static consumer must enable C++ for linking. On Windows the shared example copies the DLL alongside the executable.

```sh
cmake --install build --config Release --prefix install
cmake -S examples/installed-c -B build-client -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-client --config Release
ctest --test-dir build-client -C Release --output-on-failure
```

Link to the imported CMake target OSTFSeparation::ostf_separation and call ostf_hpss_v1 on a PCM buffer. The install includes the C header and the MIT license. [External C example](../../../../../sdk/source-separation/examples/installed-c/CMakeLists.txt)

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
