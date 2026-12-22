# Keys 0.27.0 · 演奏双声部键盘编曲

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

[Windows x64 稳定范围与迁移](c-api/STABILITY.md#zh) · [C ABI 1 · 构建 DLL 并用 C 处理立体声块](c-api/README.md#zh) · [ostf_keys_process](c-api/ostf_keys.h)

Machine-assisted · [日本語 API](README.md) · [C++17](demo.cpp) · [MIT](LICENSE)

请在此目录的新副本中使用 Visual Studio 2022 x64 开发人员命令提示符运行。示例会覆盖 WAV 和生成的设置文件。对比 keys.wav 与 sustain.wav，聆听延音踏板带来的变化。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

Cmaj7 → Am7 → Fmaj7 → G7 · 48 kHz · PCM16 · 10 s

三条轨道分配给两个声部，每个声部最多同时发出16个音。恢复设置后需重新发送演奏事件。暂不支持 GM 或 GM2，无法保证实时处理时限。

在 0.25.0-rc.1 中，可在所有编译单元中定义 INSTRUMENT_KEYS_FAST_SINE，根据每个发音的正弦和余弦计算前六个谐波。默认仍为每个分音调用 std::sin。可能存在舍入差异，请按实际缓冲区设置测试。尚不保证 DAW 兼容性或实时性能。

[C++17](minimal_host.cpp) · [A/B](compare_render.cpp) · [Windows](HOST_REALTIME.ja.md)

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE minimal_host.cpp && minimal_host.exe
```

## [StateTransfer](state_transfer.hpp) · KeysState 1

格式、命名空间、插件 ID 和版本必须完全一致。适配器处理本地标识符。先在临时实例中恢复并回读核对，再切换。实时性能单独验证。

48 kHz · 512 → 127 frames · max ≤ 1e-6 · RMS ≤ 1e-7

[API / 日本語](STATE_TRANSFER.ja.md) · [Save](save_host.cpp) · [Restore](restore_consumer.cpp) · [Verify](verify_handoff.py) · [KeysState](handoff/keys.state) · [MIDI](handoff/keys.events)
