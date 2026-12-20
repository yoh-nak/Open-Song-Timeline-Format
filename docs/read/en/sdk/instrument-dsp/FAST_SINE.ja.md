<a id="keys-0250-rc1--2-パートの連続再生"></a>
# Keys 0.25.0-rc.1 · Two-part playback

[![English](../../../../images/nav/lang-en.svg)](FAST_SINE.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/FAST_SINE.ja.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/sdk/instrument-dsp/FAST_SINE.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/instrument-dsp/FAST_SINE.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../sdk/instrument-dsp/FAST_SINE.ja.md)


2026-12-20 · Windows 11 x64 22621.4317 · Intel Core i5-6600 · Visual Studio 2022 x64 /O2. Elapsed time includes scheduling delays. CPU occupancy and DAW support were not tested.

<a id="windows-共有出力での結果"></a>
## Windows shared output results

[wasapi_host.cpp](../../../../../sdk/instrument-dsp/wasapi_host.cpp) used 48 kHz stereo, 480 frames, capacity 1440, 300 blocks. Muted after verification. Event generation, rendering and interleaving were timed. Empty queues and 10 ms misses are separate.

|Voices|Computation|Median µs|p99 µs|Max µs|Overruns|Empty queue|Extra refills|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|Default|653.60|8507.20|10409.10|1|0|1|
|8|Fast|305.75|11021.30|12942.70|4|0|1|
|32|Default|1568.05|12771.10|19567.40|8|0|2|
|32|Fast|636.25|7949.40|12192.20|3|2|10|

Median time fell about 59% at 32 voices. At eight voices the fast path increased p99 and misses. No real-time guarantee.

Five empty queues on the first fast 32-voice run led to refilling all available full blocks. The table shows the rerun. Extra refills count additional blocks per event. Empty queues do not measure audible glitches.

<a id="同じイベント列を使った波形照合"></a>
## Waveform comparison with identical events

[compare_render.cpp](../../../../../sdk/instrument-dsp/compare_render.cpp) tests 32 voices, retriggers, pedal, stop and restart in [continuous performance](../../../../../sdk/instrument-dsp/host_score.hpp) runs 600 blocks per case. Columns show **Median / p99 / max (µs) / deadline misses**. p99 is rank 594. No waits or file I/O timed. Deadline = frames / sample rate.

|kHz|Frames|Default|Fast|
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

Both channels had zero maximum absolute difference against a 1e-6 limit. Five rates and 30 WAVs matched.

<a id="再現手順"></a>
## Reproduction steps

Run in order in a clean copy with the same toolchain. The default build overwrites reference.bin. Only the last two lines test the device.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 compare_render.cpp && compare_render.exe reference.bin
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:fast.exe compare_render.cpp && fast.exe reference.bin
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:fast_audio.exe wasapi_host.cpp && fast_audio.exe
```
