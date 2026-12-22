# Keys 0.27.0 · Play a two-part keyboard arrangement

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

[Stable Windows x64 C ABI 1](c-api/STABILITY.md#en) · [C ABI 1 · Build the DLL and process stereo blocks from C](c-api/README.md#en) · [ostf_keys_process](c-api/ostf_keys.h)

Machine-assisted · [日本語 API](README.md) · [C++17](demo.cpp) · [MIT](LICENSE)

Build in a fresh copy of this folder using the Visual Studio 2022 x64 developer prompt. The demo overwrites WAV and generated setup files. Compare keys.wav with sustain.wav to hear how the pedal carries notes across a chord.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

Cmaj7 → Am7 → Fmaj7 → G7 · 48 kHz · PCM16 · 10 s

Two parts share three tracks with up to 16 voices per part. The setup stores settings. Replay the events to reproduce the performance. No GM/GM2 support or guaranteed audio deadlines.

For 0.25.0-rc.1, the optional INSTRUMENT_KEYS_FAST_SINE build computes six harmonics from one sine and cosine per voice. Use the same switch in every translation unit. The default still uses std::sin for each partial. Small rounding differences are possible. Test timing with your own buffers. No DAW or real-time guarantee.

[C++17](minimal_host.cpp) · [A/B](compare_render.cpp) · [Windows](HOST_REALTIME.ja.md)

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE minimal_host.cpp && minimal_host.exe
```

## [StateTransfer](state_transfer.hpp) · KeysState 1

Match format, namespace, plug-in ID and version exactly. Adapters resolve local handles. Verify readback on a temporary instance before swapping. Offline agreement does not certify realtime playback.

48 kHz · 512 → 127 frames · max ≤ 1e-6 · RMS ≤ 1e-7

[API / 日本語](STATE_TRANSFER.ja.md) · [Save](save_host.cpp) · [Restore](restore_consumer.cpp) · [Verify](verify_handoff.py) · [KeysState](handoff/keys.state) · [MIDI](handoff/keys.events)
