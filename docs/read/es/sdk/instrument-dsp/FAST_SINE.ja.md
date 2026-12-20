<a id="keys-0250-rc1--2-パートの連続再生"></a>
# Keys 0.25.0-rc.1 · Reproducción a dos partes

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/instrument-dsp/FAST_SINE.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/FAST_SINE.ja.md) [![Español](../../../../images/nav/lang-es.svg)](FAST_SINE.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/instrument-dsp/FAST_SINE.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/instrument-dsp/FAST_SINE.ja.md)


2026-12-20 · Windows 11 x64 22621.4317 · Intel Core i5-6600 · Visual Studio 2022 x64 /O2. El tiempo incluye esperas. No se midió la ocupación de CPU ni la compatibilidad con DAW.

<a id="windows-共有出力での結果"></a>
## Resultados de salida compartida en Windows

[wasapi_host.cpp](../../../../../sdk/instrument-dsp/wasapi_host.cpp) usó estéreo a 48 kHz, 480 muestras por canal, capacidad 1440, 300 bloques. Salida silenciada. Se midieron eventos, síntesis e intercalado. Se separan colas vacías y retrasos superiores a 10 ms.

|Voces|Cálculo|Mediana µs|p99 µs|Máximo µs|Excesos|Cola vacía|Recargas extra|
|---:|---|---:|---:|---:|---:|---:|---:|
|8|Normal|653.60|8507.20|10409.10|1|0|1|
|8|Rápido|305.75|11021.30|12942.70|4|0|1|
|32|Normal|1568.05|12771.10|19567.40|8|0|2|
|32|Rápido|636.25|7949.40|12192.20|3|2|10|

Con 32 voces la mediana bajó un 59 %. Con ocho subieron el p99 y los retrasos. Sin garantía de tiempo real.

Tras cinco colas vacías con 32 voces rápidas se rellenaron todos los bloques disponibles. La tabla muestra la repetición y bloques extra por evento. No mide cortes audibles.

<a id="同じイベント列を使った波形照合"></a>
## Comparación con eventos idénticos

[compare_render.cpp](../../../../../sdk/instrument-dsp/compare_render.cpp) prueba 32 voces, repetición, pedal, parada y reinicio en [interpretación continua](../../../../../sdk/instrument-dsp/host_score.hpp) ejecuta 600 bloques por caso. Columnas **Mediana / p99 / máximo (µs) / retrasos**. p99 ocupa la posición 594. Sin esperas ni E/S de archivos. Plazo = muestras por canal / frecuencia.

|kHz|Muestras por canal|Normal|Rápido|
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

Diferencia máxima cero en ambos canales con límite 1e-6. Coincidencia en cinco frecuencias y 30 WAV.

<a id="再現手順"></a>
## Pasos para reproducir

Ejecuta en una copia limpia con las mismas herramientas. La versión normal sobrescribe reference.bin. Solo las últimas dos líneas prueban el dispositivo.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 compare_render.cpp && compare_render.exe reference.bin
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:fast.exe compare_render.cpp && fast.exe reference.bin
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE tests.cpp && tests.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 /DINSTRUMENT_KEYS_FAST_SINE /Fe:fast_audio.exe wasapi_host.cpp && fast_audio.exe
```
