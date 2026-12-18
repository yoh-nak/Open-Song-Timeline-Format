# Keys 0.24.0 · 演奏双声部键盘编曲

[English](START.en.md) · [日本語](START.ja.md) · [Español](START.es.md) · [简体中文](START.zh.md)

Machine-assisted · [日本語 API](README.md) · [C++17](demo.cpp) · [MIT](LICENSE)

请在此目录的新副本中使用 Visual Studio 2022 x64 开发人员命令提示符运行。示例会覆盖 WAV 和生成的设置文件。对比 keys.wav 与 sustain.wav，聆听延音踏板带来的变化。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 demo.cpp && demo.exe
```

Cmaj7 → Am7 → Fmaj7 → G7 · 48 kHz · PCM16 · 10 s

三条轨道分配给两个声部，每个声部最多同时发出16个音。恢复设置后需重新发送演奏事件。暂不支持 GM 或 GM2，无法保证实时处理时限。
