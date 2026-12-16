# OSTF Source Separation

[![English](../../docs/images/nav/lang-en.svg)](../../docs/read/en/sdk/source-separation/README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](../../docs/read/ja/sdk/source-separation/README.md) [![Español](../../docs/images/nav/lang-es.svg)](../../docs/read/es/sdk/source-separation/README.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](../../docs/read/zh/sdk/source-separation/README.md)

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

## Install for an external C project

Build and install the preview into a prefix, then configure the separate C example against that prefix. A static consumer must enable C++ for linking. On Windows the shared example copies the DLL alongside the executable.

```sh
cmake --install build --config Release --prefix install
cmake -S examples/installed-c -B build-client -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-client --config Release
ctest --test-dir build-client -C Release --output-on-failure
```

Link to the imported CMake target OSTFSeparation::ostf_separation and call ostf_hpss_v1 on a PCM buffer. The install includes the C header and the MIT license. [External C example](examples/installed-c/CMakeLists.txt)

[C](tests/hpss.c) · [Python](examples/separate.py) · [ostf_hpss.h](include/ostf_hpss.h)
