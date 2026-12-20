<a id="keys-0240-dev-の連続再生とホスト組み込み"></a>
# Reproducción continua e integración de Keys 0.24.0-dev

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/instrument-dsp/HOST_REALTIME.ja.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/instrument-dsp/HOST_REALTIME.ja.md) [![Español](../../../../images/nav/lang-es.svg)](HOST_REALTIME.ja.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/instrument-dsp/HOST_REALTIME.ja.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/instrument-dsp/HOST_REALTIME.ja.md)


2026-12-18 · DSP 0ccdf7d. Mediciones anteriores. Véanse los resultados de recarga actuales en [0.25.0-rc.1](FAST_SINE.ja.md) . Windows 11 x64 10.0.22621.4317, Intel Core i5-6600 3.30 GHz, Visual Studio 2022 x64 /O2. Solo configuraciones probadas.

**Resultado**　El host C++ y la salida compartida funcionaron con retrasos. Sin pruebas de DAW, ASIO, otros sistemas, uso prolongado ni escucha. Sin sonidos GM/GM2.

<a id="windows-の音声エンジンを使った連続再生"></a>
## Reproducción continua en Windows

[wasapi_host.cpp](../../../../../sdk/instrument-dsp/wasapi_host.cpp) usó la salida compartida estéreo float de 1440 muestras por canal en bloques de 480 a 10 ms. Se precargó silencio y se verificó en memoria con AUDCLNT_BUFFERFLAGS_SILENT, sin escucha ni grabación.

| Compilación del sistema | kHz | Muestras por canal | Voces normales | Mediana µs | p99 µs | Máximo µs |300|300|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|22621.4317|48|480|8|837.60|6835.20|16036.50|1|0|
|22621.4317|48|480|32|1568.75|10662.40|12566.80|5|1|

300 bloques en tres segundos. Ambas pruebas sin eventos omitidos. Solo se cronometraron eventos, síntesis e intercalado. Cola vacía indica GetCurrentPadding cero antes de escribir. No mide cortes audibles.

<a id="cpu-実行時間とスケジューリングの切り分け"></a>
## Tiempo de CPU y planificación

[GetThreadTimes](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-getthreadtimes) sumó tiempos de núcleo y usuario. El paso de 15 625 µs supera 10 ms. ETW denegado (5). Permisos intactos.**Faltan distribuciones por bloque de CPU y espera.**. Los retrasos no se atribuyen solo a la CPU.

Se midieron 100 ventanas de 150 bloques sin espera. El residuo incluye espera y error del reloj. Las medias superiores a 10 ms no se comparan con retrasos individuales WASAPI.

| Windows 22621.4317 · 48 kHz · 480 muestras por canal | Métrica | Mediana µs | p99 µs | Máximo µs |100|
|---|---|---:|---:|---:|---:|
|8 voces|CPU|416.67|937.50|937.50|0|
|8 voces|Residuo|283.60|845.65|894.86|0|
|8 voces|Transcurrido|683.77|1158.15|1233.95|0|
|32 voces|CPU|416.67|1250.00|1354.17|0|
|32 voces|Residuo|977.82|1356.39|1634.93|0|
|32 voces|Transcurrido|1373.29|2030.24|2137.31|0|

<a id="独立した定周期ホスト"></a>
## Host periódico independiente

[continuous_host.cpp](../../../../../sdk/instrument-dsp/continuous_host.cpp) usa un temporizador de alta resolución sin descartar bloques ni usar dispositivo. 300 repeticiones por condición. Columnas **Mediana / p99 / máximo (µs) / excesos**. p99 ocupa el puesto 297. Presupuesto = muestras por canal / frecuencia, con bloques de silencio.

- Incluye transporte, DSP y copia estéreo. Excluye preparación y validación.
- El retraso inicial incluye activación del sistema y demoras anteriores. Difiere de la espera dentro de la llamada.
- La finalización incluye retrasos acumulados desde el inicio previsto. No sumar los excesos de procesamiento.

|kHz|Muestras por canal|Voces|Presupuesto µs|Procesamiento|Retraso inicial|Finalización|
|---:|---:|---:|---:|---|---|---|
|48|64|8|1333.33|165.00 / 1152.70 / 4173.60 / 2|768.95 / 12664.50 / 14907.40 / 124|1003.30 / 12828.10 / 15093.40 / 132|
|48|64|32|1333.33|191.05 / 6549.10 / 13673.40 / 16|5363.25 / 42550.20 / 45773.30 / 256|5892.15 / 42813.70 / 46160.30 / 266|
|48|127|8|2645.83|227.85 / 4260.60 / 12710.10 / 10|4923.00 / 38885.30 / 44044.40 / 207|5558.65 / 39062.70 / 44152.10 / 214|
|48|127|32|2645.83|365.65 / 6187.50 / 34408.60 / 15|4171.40 / 28422.40 / 33002.00 / 193|4950.35 / 29595.40 / 35647.30 / 211|
|48|512|8|10666.67|559.00 / 12508.10 / 58660.40 / 6|5364.85 / 131601.30 / 153429.00 / 106|6368.30 / 142267.30 / 164094.60 / 113|
|48|512|32|10666.67|1406.00 / 23153.70 / 78725.40 / 18|15988.55 / 82341.90 / 91765.50 / 194|19454.75 / 93007.60 / 102431.10 / 205|
|96|64|8|666.67|117.80 / 6549.40 / 26724.90 / 8|55481.95 / 103410.30 / 105243.90 / 297|55935.00 / 103460.60 / 105303.40 / 298|
|96|64|32|666.67|181.40 / 2345.60 / 5362.40 / 11|1166.85 / 8337.00 / 9247.30 / 178|1419.75 / 8521.80 / 9460.00 / 197|
|96|127|8|1322.92|311.80 / 4528.80 / 10517.90 / 14|1730.05 / 14196.30 / 15495.50 / 169|2188.45 / 15466.00 / 16817.70 / 183|
|96|127|32|1322.92|448.35 / 5245.10 / 8130.90 / 20|3072.95 / 30323.80 / 31294.40 / 199|4076.25 / 31333.10 / 32222.70 / 223|
|96|512|8|5333.33|641.45 / 8070.40 / 45972.70 / 7|3655.15 / 99469.10 / 113914.60 / 127|4512.75 / 99941.60 / 114497.10 / 139|
|96|512|32|5333.33|1597.55 / 13115.70 / 14569.80 / 22|578.75 / 16055.10 / 19337.10 / 42|2933.35 / 21386.50 / 24668.90 / 93|
|192|64|8|333.33|144.40 / 1593.50 / 3258.20 / 24|1086.30 / 7450.30 / 7468.10 / 217|1279.80 / 7783.30 / 7800.80 / 244|
|192|64|32|333.33|159.40 / 2231.90 / 4631.50 / 21|655.30 / 4559.80 / 4922.00 / 216|943.00 / 4892.90 / 5255.00 / 252|
|192|127|8|661.46|248.40 / 5808.80 / 8225.80 / 21|7981.70 / 21774.60 / 23412.10 / 285|8358.55 / 21869.80 / 23553.70 / 288|
|192|127|32|661.46|344.95 / 15953.80 / 54044.10 / 28|104088.85 / 128553.50 / 128802.50 / 299|104750.00 / 129214.80 / 129463.50 / 299|
|192|512|8|2666.67|1085.55 / 8837.40 / 13961.70 / 32|1844.45 / 52262.00 / 58882.70 / 130|3846.30 / 54918.10 / 59364.10 / 174|
|192|512|32|2666.67|1218.10 / 6818.20 / 16948.10 / 26|466.75 / 18615.00 / 20626.50 / 65|1919.20 / 21280.60 / 23292.10 / 122|

<a id="同じ-18-条件の待機なし区間"></a>
### Los mismos 18 casos sin espera

Series de 300 bloques durante al menos un segundo. Las medias sin espera no corresponden a llamadas individuales.

|kHz|Muestras por canal|Voces|Cantidad|CPU µs/llamada|Residuo µs/llamada|Tiempo µs/llamada|
|---:|---:|---:|---:|---:|---:|---:|
|48|64|8|3600|138.89|154.40|293.29|
|48|64|32|3300|213.07|93.31|306.37|
|48|127|8|3300|175.19|151.01|326.20|
|48|127|32|2100|245.54|292.99|538.53|
|48|512|8|1200|546.88|427.48|974.36|
|48|512|32|900|659.72|997.91|1657.63|
|96|64|8|3000|88.54|286.22|374.76|
|96|64|32|2700|127.31|265.00|392.32|
|96|127|8|2100|215.77|304.01|519.78|
|96|127|32|2400|136.72|287.59|424.31|
|96|512|8|600|390.62|1415.04|1805.67|
|96|512|32|600|755.21|1189.84|1945.05|
|192|64|8|9300|18.48|89.13|107.61|
|192|64|32|3900|76.12|181.78|257.91|
|192|127|8|2400|149.74|318.69|468.43|
|192|127|32|1200|260.42|631.23|891.65|
|192|512|8|1500|135.42|692.99|828.40|
|192|512|32|900|381.94|1066.11|1448.06|

<a id="演奏と検査方法"></a>
## Interpretación y pruebas

[host_score.hpp](../../../../../sdk/instrument-dsp/host_score.hpp) asigna cuatro pistas a dos partes de 4 o 16 voces. Las voces altas se repiten con hasta ocho fundidos. El pedal atraviesa bloques. Los últimos ocho de 150 se detienen y reinician el estado.

En 18 casos y dos pruebas WASAPI ambos canales coincidieron con otra instancia dividida en eventos y cada 37 muestras como máximo. Además, [host_controls.cpp](../../../../../sdk/instrument-dsp/host_controls.cpp) probó 48 / 96 / 192 kHz × 64 / 127 / 480 / 512 muestras por canal.

- El pedal coincidió con teclas sostenidas y difirió de la liberación temprana. Silencio inicial verificado.
- Ambas cargas se detuvieron en silencio y reiniciaron igual. Con 32 voces fue necesario reutilizar voces para repetir notas.
- tests.cpp y demo.cpp pasaron en cinco frecuencias con 30 hashes WAV iguales. El host no usa WAV.

<a id="再現"></a>
## Reproducir

Usa la consola de Visual Studio 2022 x64. Solo el último comando abre la salida compartida predeterminada.

```bat
cl /nologo /EHsc /std:c++17 /W4 /O2 host_controls.cpp && host_controls.exe
cl /nologo /EHsc /std:c++17 /W4 /O2 continuous_host.cpp && continuous_host.exe
continuous_host.exe 48000 64 32
continuous_host.exe --windows
cl /nologo /EHsc /std:c++17 /W4 /O2 wasapi_host.cpp && wasapi_host.exe
```

Sin argumentos se ejecutan 18 casos. Indica frecuencia, muestras y voces para uno. --windows agrupa 150 bloques. WASAPI exige float32, dos canales como mínimo y períodos de hasta 512 muestras. El código 0 solo valida proceso y muestras.
