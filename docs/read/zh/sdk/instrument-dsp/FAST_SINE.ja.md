<a id="keys-0250-rc1--2-パートの連続再生"></a>
# Keys 0.25.0-rc.1 · 双声部播放

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/instrument-dsp/FAST_SINE.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/FAST_SINE.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/instrument-dsp/FAST_SINE.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](FAST_SINE.ja.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../sdk/instrument-dsp/FAST_SINE.ja.md)


2026-12-20 · Windows 11 x64 22621.4317 · Intel Core i5-6600 · Visual Studio 2022 x64 /O2。耗时含等待，不能据此推断 CPU 占用或 DAW 兼容性。

<a id="windows-共有出力での結果"></a>
## Windows 共享输出结果

[wasapi_host.cpp](../../../../../sdk/instrument-dsp/wasapi_host.cpp) 使用 48 kHz 立体声，480 帧，容量 1440，共 300 块。验证后静音。计时含事件生成、渲染及交织。空队列与 10 ms 超时分开统计。

|声数|计算|中位数 µs|p99 µs|最大 µs|超时|空队列|额外补充|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|默认|653.60|8507.20|10409.10|1|0|1|
|8|快速|305.75|11021.30|12942.70|4|0|1|
|32|默认|1568.05|12771.10|19567.40|8|0|2|
|32|快速|636.25|7949.40|12192.20|3|2|10|

32 声时中位耗时降低约 59%。8 声时快速模式的 p99 和超时次数增加。不保证实时性。

首次 32 声快速模式出现五次空队列，改为填充所有可用整块。表为复测结果，额外补充指同一通知后的追加块。空队列不等于可闻中断。

<a id="同じイベント列を使った波形照合"></a>
## 相同事件的波形比较

[compare_render.cpp](../../../../../sdk/instrument-dsp/compare_render.cpp) 以 32 声、重复触发、踏板、停止及重启测试 [连续演奏](../../../../../sdk/instrument-dsp/host_score.hpp) 每项 600 块。表中为 **中位数 / p99 / 最大值（µs）/ 超时数**。p99 为第 594 位。计时不含等待或文件读写。期限为帧数除以采样率。

|kHz|帧|默认|快速|
|---:|---:|---|---|
|48|64|177.4 / 3785.7 / 5124 / 9|78.6 / 321.4 / 3133.1 / 3|
|48|127|321.4 / 4673.2 / 43039.1 / 17|142.3 / 2926.6 / 4870.6 / 7|
|48|480|1189.9 / 7331.1 / 13657.2 / 1|517.8 / 4012.2 / 9640.6 / 0|
|48|512|1287.9 / 7647.8 / 12715.4 / 2|559.5 / 4948.7 / 5570.6 / 0|
|96|64|177.7 / 2873 / 4306.3 / 10|81.4 / 1363.6 / 4841.5 / 10|
|96|127|340.2 / 3698.1 / 5196.3 / 20|156.05 / 4442.1 / 4783.9 / 9|
|96|480|1105.2 / 5595.7 / 10499.5 / 10|537.25 / 4492.4 / 13500.7 / 5|
|96|512|1170.1 / 6172.9 / 10330.1 / 10|566.8 / 3823.6 / 6261.7 / 1|
|192|64|149.65 / 801.9 / 12780.9 / 19|76.4 / 404.9 / 3693.7 / 7|
|192|127|305.45 / 3534.5 / 4109.4 / 27|150.65 / 3099.5 / 3670.2 / 9|
|192|480|1097.65 / 5626 / 21394.9 / 56|531.55 / 3923.7 / 6855.3 / 19|
|192|512|1110.25 / 5998.5 / 10433.2 / 58|563.25 / 3976.3 / 11393.1 / 24|

两声道最大绝对差为零，限值 1e-6。五种采样率和 30 个 WAV 一致。

<a id="再現手順"></a>
## 复现步骤

在空白副本中按顺序使用相同工具链。默认版本覆盖 reference.bin。仅末两行测试设备。

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 compare_render.cpp && compare_render.exe reference.bin
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:fast.exe compare_render.cpp && fast.exe reference.bin
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:fast_audio.exe wasapi_host.cpp && fast_audio.exe
```
