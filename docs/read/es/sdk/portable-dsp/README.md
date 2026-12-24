<a id="portable-dsp-for-c"></a>
# Portable DSP para C++

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/portable-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/portable-dsp/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/portable-dsp/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/portable-dsp/README.md)


Usa Portable DSP como biblioteca independiente de procesamiento de sonido e instrumentos sinusoidales en una aplicación de C++. Compílala con CMake 3.20 o posterior y un compilador C++17. La instalación proporciona `PortableDSP::portable_dsp`. Los ejemplos de C ABI y CLAP son opcionales.

Desde el repositorio OSTF, `python tools/package_source.py --portable-dsp` prepara un ZIP independiente con el código confirmado. Extrae el ZIP y sigue las instrucciones desde su carpeta raíz. `SOURCE.json` identifica el commit y `SHA256SUMS.txt` registra las sumas de los archivos.

<a id="reverb-c"></a>
**Planes sin conexión con la ABI C 1**

Extraiga el ZIP y use Ninja y un prefijo nuevo. El cliente C99 solo enlaza la biblioteca C compartida instalada. Consulte offline-reverb-v1 antes de resolver símbolos dinámicos. Las bibliotecas anteriores no lo ofrecen. Los seis planes v1 no requieren migración. REVERB_WINDOWS_GOLDEN=ON compara bytes de Windows x64 Clang 23.1.6 Release (641dae018).

[c_api.h](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [main.c](../../../../../sdk/portable-dsp/examples/reverb-c/main.c)

```sh
cmake -G Ninja -S . -B build-c -DCMAKE_BUILD_TYPE=Release -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build build-c --target portable_dsp_c portable_dsp_prepared_heap_tests portable_dsp_loudness_tests
cmake --install build-c --prefix "$PWD/install-c"
cmake -G Ninja -S examples/reverb-c -B replay -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install-c"
cmake --build replay
ctest --test-dir replay -V
```

Pase bytes ASCII sin terminador. Consulte parámetros y longitud con inspect. Reserve 2 × output_frames valores float para render. La fuente y la señal lateral indican muestras totales, canales y frecuencia. El diagrama muestra el intercalado a 48 kHz. Use la señal lateral solo con duck_wet. El destino se conserva si falla. Datos o capacidad incorrectos devuelven INVALID_ARGUMENT, tamaño excesivo RESOURCE_LIMIT y falta de memoria OUT_OF_MEMORY. Solo sin conexión.

```text
int32_t portable_dsp_c_reverb_inspect(const char*, size_t, portable_dsp_c_reverb_info*)
int32_t portable_dsp_c_reverb_render(const char*, size_t, const portable_dsp_c_reverb_input*, const portable_dsp_c_reverb_input*, float*, size_t)
M0 M1 ... / L0 R0 L1 R1 ... -> wet <- key M / L R
dry + wet -> L0 R0 L1 R1 ...
```

<a id="playback-probes"></a>
**Pruebas de reproducción y sonoridad**

Prepare y reinicie fuera del callback. Tras un salto reinicie y reaplique eventos. GainSmoother intercalado prueba pasos, rampas y rechazo de cambios con bloques 1/0/3/3/5/17/3. El medidor usa 1/7/64/127/512/3/257. Se observan new/delete de C++. En Windows x64 LLVM-MinGW el análisis rechaza llamadas externas desconocidas y saltos indirectos. No excluye esperas internas ni pausas del sistema. Sin garantía de plazos o de DAW.

Ambos usan portable-dsp.loudness/1 a 44100 y 48000 Hz en mono y estéreo. La selección fija reinicia en el inicio de [start,end). read recorre el historial para el valor integrado y read_range reserva y ordena para LRA. En vivo push y read_live cubren el prefijo aceptado desde el reinicio con picos y máximos cada 10 ms. Las ventanas de 400 ms y 3 s avanzan cada 100 ms. No se ofrecen valor integrado ni LRA en vivo. Superar la capacidad rechaza el bloque completo. El reinicio borra el historial.

Tras un golpe pueden quedar residuos muy pequeños en los filtros de ponderación K. Si la entrada del filtro vale cero y ambos estados tienen magnitud inferior a 1e−200, solo se borra ese filtro. Se conservan el modo de coma flotante, las ventanas, la API y los planes. Recompile los clientes C++.

Windows x64 Clang 23.1.6, 44100/48000 Hz, mono y estéreo, 64/256 fotogramas. Tras al menos cuatro segundos se midieron 2048 llamadas a push y read_live por caso. La mediana de ciclos del hilo tras el golpe bajó un 74–81% en ocho casos. Las 24 sumas coincidieron con rc.3. Se superó el intervalo 92 y 46 veces en 49152 llamadas por ejecución. Los ciclos incluyen el coste de medir y no indican el tiempo de espera. Sin garantía de plazos en DAW.

[probe_meter_cost.cpp](../../../../../sdk/portable-dsp/examples/probe_meter_cost.cpp) · [rc.3 CSV](../../../../../sdk/portable-dsp/examples/meter-tail-before.csv) · [CSV](../../../../../sdk/portable-dsp/examples/meter-tail-after.csv)

```text
48 kHz L/R 256     median thread cycles after hit
rc.3               ###################### 340316
updated            ####                    63040
```

```sh
clang++ -std=c++17 -O2 -Iinclude examples/probe_meter_cost.cpp -o probe.exe
./probe.exe > meter.csv
```

[loudness-v1.json](../../../../../sdk/portable-dsp/loudness-v1.json) · [playback_callbacks.cpp](../../../../../sdk/portable-dsp/tests/playback_callbacks.cpp)

```sh
ctest --test-dir build-c -R "contract_|prepared_heap|^portable_dsp_loudness$" -V
# Windows x64 LLVM-MinGW
python tests/check_callback_objects.py build-c
```

<a id="offline-reverb"></a>
<a id="reproduce-hall-and-reverse-reverb-offline"></a>
## Reproducir Hall y Reverse Reverb sin conexión

Para reflejos cercanos en batería use plan.space = ReverbSpace::room. Para difusión estéreo elija ReverbSpace::plate. El valor inicial sigue siendo ReverbSpace::hall. Recompile los clientes C++ por el cambio de tamaño de ReverbPlan. Hall conserva los mismos bytes. Room y Plate usan portable-dsp.offline-room/1 y portable-dsp.offline-plate/1 con los mismos campos. Los lectores antiguos rechazan estos identificadores. Los espacios desconocidos dejan intacta la salida y devuelven error. Los tres funcionan sin conexión en ambos sentidos.

El ejemplo también genera room.wav, plate.wav, reverse-room.wav y reverse-plate.wav. La figura mide fotogramas desde el primer sonido procesado hacia la cola o hacia el inicio en sentido inverso. Room produce un segundo reflejo y Plate difunde el ataque en tiempos distintos por canal.

```text
48 kHz       0       17    19                          146
Room L/R     |------------------------------------------|
Plate L      |--------|
Plate R      |----------|
```

Desde el ZIP de desarrollo extraído, use Ninja y un destino nuevo. El ejemplo enlaza solo Core instalado. La última orden opcional usa Python 3 para crear dry.wav, hall.wav y reverse.wav en una carpeta nueva. En Windows añada .exe a reverb_check.

[offline_reverb.hpp](../../../../../sdk/portable-dsp/include/portable_dsp/offline_reverb.hpp) · [main.cpp](../../../../../sdk/portable-dsp/examples/reverb-consumer/main.cpp) · [listen.py](../../../../../sdk/portable-dsp/examples/reverb-consumer/listen.py)

```sh
cmake -G Ninja -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build
cmake --install build --prefix "$PWD/install"
cmake -G Ninja -S examples/reverb-consumer -B check -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build check
ctest --test-dir check -V
python examples/reverb-consumer/listen.py check/reverb_check listen
```

```cpp
#include <portable_dsp/offline_reverb.hpp>
// namespace portable_dsp
bool render_offline_reverb(const ReverbPlan&, ReverbInput, ReverbOutput&, ReverbInput key = {});
bool save_reverb_plan(const ReverbPlan&, std::string&);
bool restore_reverb_plan(std::string_view, ReverbPlan&);
```

<a id="input-and-output"></a>
### Entrada y salida

Pase audio completo mono o estéreo intercalado en float a 48 kHz en [−1,1]. Solo interviene el intervalo precargado [first, first+count). El mono se duplica. La salida estéreo no se satura. Una selección vacía o inválida, muestras incorrectas o conexiones incompatibles devuelven false sin modificar el destino. Las excepciones de memoria se propagan.

<a id="sidechain"></a>
### Cadena lateral

Solo con duck_wet aporte una señal mono o estéreo de igual frecuencia y longitud total. Sigue el reloj original en ambas direcciones. Se comprime solo la reverberación seleccionada (−24 dBFS, 4:1, ataque y relajación nulos). A plena escala baja 18 dB y el sonido directo se mantiene en 0.0875.

<a id="latency-and-dry-placement"></a>
### Latencia y posición del sonido directo

Precargue todo el intervalo. Solo se invierte la ruta del efecto. Sitúe la salida en first − dry_offset_frames con signo. Permita inicios negativos o recorte con keep_length. La latencia alineada es cero. El reflejo queda a 25 ms. Se midió [97,9698) con impulso en 4897.

```text
48 kHz        dry_offset_frames   dry    nearest wet   tail_frames
Hall                          0    4800         6000         78030
Reverse                   78030   82830        81630             0
Reverse keep_length           0    4800         3600             0
```

<a id="tail-length"></a>
### Duración

B = decay_cs × 480 + pre_ms × 48 + 4830 fotogramas al final para Hall o al principio en sentido inverso. Con keep_length o mezcla cero, B vale cero. Con 150/25/650 salen 87631 fotogramas. El RMS izquierdo del efecto en ventanas de 100 ms pasa de 0.00354002 a 0.000000505 en el extremo. El límite de exportación no garantiza silencio ni RT60 exacto.

<a id="save-and-restore"></a>
### Guardar y restaurar

El formato ASCII portable-dsp.offline-hall/1 guarda first, count, reverse, keep, duck, decay_cs (20–600), pre_ms (0–200) y mix_permille (0–1000) como enteros separados por espacios. Vuelva a aportar audio y señal lateral. No se guarda el estado en curso. Dos procesos de la misma compilación reprodujeron 701048 bytes idénticos por dirección.

**Solo sin conexión. Para declarar tiempo real faltan pruebas en un anfitrión real de partición en bloques, automatización, reinicio, salto temporal y plazos de procesamiento.**

<a id="shift-a-steady-note-in-a-wav"></a>
## Transportar una nota sostenida en un WAV

El ejemplo de Python sin conexión transpone hasta ±600 cents una selección mono PCM16 a 16–48 kHz. Selecciona entre 50 ms y un segundo con una fundamental estable de 80–1000 Hz. Rechaza ventanas poco fiables y desviaciones de la mediana superiores a 15 cents. Conserva la duración en fotogramas y las muestras externas. No copia bloques auxiliares, conserva formantes ni ejecuta planes de Audio Model.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_shift_wav.py examples/sdk/anchored-sustain/source.wav shifted.wav --start-frame 4800 --frame-count 14400 --cents 300
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py shifted.wav --start-frame 10000 --frame-count 4096
```

En el ejemplo de 48 kHz los 300 ms centrales pasaron de 440,02 a 523,28 Hz. Los primeros y últimos 100 ms conservaron cada muestra. El objetivo JSON es una predicción. Mide la salida por separado.

<a id="pitch-shift-v1--preview-and-apply-a-vocal-range"></a>
<a id="pitch-range-v1"></a>
### pitch-shift v1 — Previsualizar y aplicar un cambio de tono

Ejecuta `pitch_range.py` sin conexión con la ruta WAV y un objeto JSON UTF-8 por entrada estándar (4096 bytes, claves únicas). Para aplicar añade una ruta de salida nueva, cambia `action` a `apply` y añade el `previewId` recibido. Conserva los demás campos. `sourceSha256` es el SHA-256 hexadecimal en minúsculas del archivo entero. Cada llamada procesa la misma copia privada que verifica. Comprueba el vínculo del clip antes de adoptar el resultado. El ID vincula mediciones, edición y PCM sin otorgar permisos.

Los enteros `[startFrame, startFrame + frameCount)` cuentan desde cero. PCM16 mono, R de 16000 a 48000 Hz. Selecciona de W = 4 × ceil(R/80) a R fotogramas dentro del archivo. `cents` admite números finitos entre −600 y 600 con razón 2^(cents/1200). Cero también requiere análisis. Se conservan frecuencia de muestreo, duración, PCM exterior y las dos muestras extremas. La mezcla procesada es min(1, distancia al extremo más cercano / (2P)), con P el período mediano en muestras. No se conservan formantes ni bloques auxiliares.

`analyze_pcm_window` mide el canal 0 con ventanas W repartidas de inicio a fin a intervalos ≤ W/2. Se rechazan RMS centrado < 0,001, falta de período, F0 fuera de 80–1000 Hz, periodicidad < 0,95 o desvío > 15 cents respecto a R/P. `windows` contiene las mediciones originales. `targetPitchHz` es una predicción. La vista previa devuelve metadatos y `pcm16leBase64` de la selección por salida estándar. Al aplicar se recalcula el audio y se comprueba el ID antes de crear el WAV completo. Los errores devuelven código 2 y JSON por stderr con `stale-source`, `stale-preview`, `destination-exists` o la causa y `window`.

```python
import hashlib, json, pathlib, subprocess, sys
source = pathlib.Path("examples/sdk/anchored-sustain/source.wav")
command = [sys.executable, "sdk/portable-dsp/examples/c-api/pitch_range.py", str(source)]
request = dict(operation="pitch-shift", version=1, action="preview",
               sourceSha256=hashlib.sha256(source.read_bytes()).hexdigest(),
               startFrame=4800, frameCount=14400, cents=300)
preview = json.loads(subprocess.check_output(command, input=json.dumps(request).encode()))
print(preview["sourcePitchHz"], preview["targetPitchHz"])
if input("Apply? [y/N] ") == "y":
    request.update(action="apply", previewId=preview["previewId"])
    subprocess.run(command + ["reviewed.wav"], input=json.dumps(request).encode(), check=True)
```

Cuatro tomas de un cantante, 7728 muestras cada selección a 44,1 kHz y ±200 cents. Error absoluto medio de 0,792 cents y máximo de 3,489 en 16 ventanas interiores. Los ocho saltos de unión no cambiaron. Razón máxima entre picos de diferencias adyacentes de los fundidos de 1,08. Sin evaluación auditiva. Usa los cuatro archivos de `sourceDirectory` del JSON para repetir la prueba.

[PCM / JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_range_voice.json) · [Human Voice Dataset](https://github.com/vocobox/human-voice-dataset/tree/77248fc69fd93c40a69d49c0cade4144c5d7a9f4)

```sh
python sdk/portable-dsp/examples/c-api/measure_pitch_range.py artifacts/pitch-voice-v1
```

<a id="pitch-listen"></a>

Prepara ocho pares aleatorios con cuatro cantantes de VocalSet. Descarga los cuatro WAV del JSON de mediciones desde `sourceDirectory`. Solo se usaron pasajes estables. En 32 ventanas el error absoluto medio fue de 0,713 cents y el máximo de 2,767. Los 16 saltos de unión y las muestras externas no cambiaron. Comparte solo `listen/`. En `index.html` evalúa los clics a 250 y 425 ms y guarda el CSV antes de consultar `key.json`. El tono puede revelar la edición. No hay resultados auditivos todavía.

[VocalSet](https://zenodo.org/records/1442513) · [JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_listen.json)

```sh
python sdk/portable-dsp/examples/c-api/pitch_listen.py artifacts/pitch-listen-v1 artifacts/pitch-listen-v1/review
```

<a id="pitch-session-v1"></a>

**Guardar un análisis y renderizar varias curvas**

Ejemplo sin conexión para Python 3.12. WAV mono PCM16 a 16–48 kHz. Hasta 64 intervalos contiguos `[inicio,fin,tipo]` de dos segundos en total, desde el fotograma cero y sin incluir el final. `mono` usa `analyze_pcm_window` con W = 4 × ceil(frecuencia/80), paso W/4 y ventana final. `unvoiced` conserva la región indicada por el host. Sin F0, con periodicidad inferior a 0,95 o con menos de W fotogramas se conserva como `undetected`. Se rechazan huecos, solapamientos y polifonía declarada. No se garantiza detectar mezclas.

`analysis.json` registra SHA-256 del WAV completo, frecuencia y longitud. Cada `pitch-curve-v1` enlaza los bytes del análisis mediante `analysisSha256`. Define de 2 a 256 puntos crecientes `[fotograma,cents enteros]` entre ambos límites, interpolados linealmente en ±600 cents. Cambia una copia y vuelve al original. La fase se reinicia por tramo sonoro. Nunca se lee fuera del tramo. Un período seco y dos de mezcla en cada borde. Sin tramo sonoro no hay salida. Duración y frecuencia se mantienen, sin desfase ni cola. Sin preservar metadatos auxiliares ni formantes.

Otro host Node usa el mismo motor Python. Comprueba original, análisis, curva, intervalo, PCM y WAV completo con el recibo de confianza. Rechaza sin salida. Junto a `pitch_session.html` coloca las dos carpetas para escuchar transposición, vibrato, ruido y uniones. Una prueba silenciada no acredita calidad.

`examples/c-api/` · [VocalSet WAV](https://raw.githubusercontent.com/mblackman/vocalset-vowel-voicebanks/c48ab544e94e9788fec11be52b365026bb4a017c/source/vocalset/f1_long_straight_a.wav) · [JSON](../../../../../sdk/portable-dsp/examples/c-api/pitch_session_results.json)

```sh
python pitch_session_demo.py controlled
python verify_pitch_reopen.py controlled
python pitch_session_demo.py vocal --vocal f1_long_straight_a.wav
python verify_pitch_reopen.py vocal
python pitch_session.py render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json changed.wav
python pitch_session.py analyze controlled/source.wav repeated.json '[[1600,17600,"mono"],[17600,20800,"unvoiced"],[20800,24000,"mono"],[24000,30400,"mono"]]'
python pitch_session.py render controlled/source.wav repeated.json controlled/up.curve.json repeated.wav
```

`controlled/ramp.curve.json` · `analysisSha256` = SHA-256(`controlled/analysis.json`)

```json
{"format":"pitch-curve-v1","analysisSha256":"260ba7604480208e6c013d51682df941ef85c5ab27ed504b4455ad1778ea7ab3","points":[[1600,-100],[16000,100],[30400,0]]}
```

<a id="pitch-node"></a>

**2026.12.20-rc.6 · Renderizador independiente en Node**

Node 24 abre una edición guardada en Python sin ejecutar Python ni instalar un SDK. Usa la sesión anterior desde `examples/c-api/`. `reopen` comprueba todos los campos del recibo de confianza, incluidos el original, los intervalos y las huellas del PCM y WAV, antes de crear el archivo. `render` acepta otra curva y devuelve el recibo JSON por la salida estándar. Guárdalo aparte. No se sobrescriben archivos. Los fallos devuelven JSON por stderr y código 2. Python sigue disponible.

WAV mono PCM16 de 16–48 kHz con cabecera RIFF canónica de 44 bytes y un bloque de datos, sin bloques adicionales. Límite de 64 MiB por WAV y 1 MiB por JSON. Se necesitan enlaces duros. Se mantienen el reloj, los tramos originales y los límites de v1. El verificador opcional de Python prueba las sesiones y un tramo sin detección a 48 kHz. La igualdad de bytes solo se comprobó en esas muestras. Sin detección propia de tono ni pruebas de DAW, tiempo real o escucha.

```sh
node pitch_render.cjs reopen controlled/source.wav controlled/analysis.json controlled/up.curve.json recalled.wav controlled/up.receipt.json
node pitch_render.cjs render controlled/source.wav controlled/analysis.json controlled/ramp.curve.json new.wav
python verify_pitch_node.py controlled vocal
```

Ejemplo en desarrollo para Node 24. Abra pitch-history/1 con el WAV original y el resumen del historial guardado aparte. El índice empieza en cero. Si se omite, se usa la versión actual. Solo se renderiza y verifica la elegida. El historial queda intacto.

```sh
node pitch_render.cjs history source.wav history.json HISTORY_SHA256 preview.wav 0
```

Para renderizar con C++, coloque --native y la ruta absoluta de un pitch_pcm de confianza antes de history. El anfitrión elige el ejecutable. Si falla, se detiene la operación.

<a id="pitch-cpp"></a>

**2026.12.20-rc.7 · Edición de tono sin conexión en C++17**

Para transportar la voz conservando consonantes, incluye `portable_dsp/offline_pitch.hpp` y pasa la selección mono PCM16 desde el fotograma absoluto `first`, a `rate_hz` de 16000–48000 Hz, hasta dos segundos. `curve` contiene 2–256 puntos crecientes en cents enteros (±600), desde el inicio hasta el final exclusivo. `voiced` enumera tramos ordenados sin solapamiento, de al menos 4 × ceil(rate_hz/80) fotogramas, con posiciones absolutas crecientes y medidas de 80–1000 Hz. Se interpola linealmente y se mantiene el valor más próximo en los extremos. El host verifica la fuente y excluye sonidos sordos, no detectados o superpuestos. Las zonas omitidas se copian. Cada tramo reinicia la fase, conserva un período y mezcla durante dos más en cada borde. Se mantiene la longitud sin retardo ni cola. Un plan inválido devuelve false sin cambiar la salida. La asignación puede lanzar excepciones. Sin garantía de formantes.

Ejecuta desde la raíz de Portable DSP con la sesión anterior. Usa solo la ruta absoluta de un ejecutable de confianza en `--native`. C++ procesa PCM y Node verifica el recibo y escribe el WAV. Sin la opción sigue JavaScript. El flujo interno no es una ABI pública. No requiere paquetes SDK ni extensiones. Solo se verificaron muestras en Windows, sin DAW, tiempo real ni pruebas de escucha.

[portable_dsp::render_offline_pitch](../../../../../sdk/portable-dsp/include/portable_dsp/offline_pitch.hpp) · [C++17](../../../../../sdk/portable-dsp/tests/offline_pitch.cpp)

```cpp
#include <portable_dsp/offline_pitch.hpp>

// bool portable_dsp::render_offline_pitch(const OfflinePitchPlan& plan,
//     const std::vector<std::int16_t>& input, std::vector<std::int16_t>& output);
bool transpose(const std::vector<std::int16_t>& selection, std::vector<std::int16_t>& edited) {
    // [4800,14400) at 48 kHz. Keep [8400,10800) dry.
    portable_dsp::OfflinePitchPlan plan{48000, 4800, {{4800, 200}, {14400, 200}},
        {{4800, 8400, {{6000, 220.0}}}, {10800, 14400, {{12000, 330.0}}}}};
    return portable_dsp::render_offline_pitch(plan, selection, edited);
}
```

```sh
clang++ -std=c++17 -O2 -ffp-contract=off -fno-fast-math -Iinclude examples/pitch_pcm.cpp -o pitch_pcm.exe
node examples/c-api/pitch_render.cjs --native "$PWD/pitch_pcm.exe" reopen examples/c-api/controlled/source.wav examples/c-api/controlled/analysis.json examples/c-api/controlled/up.curve.json native.wav examples/c-api/controlled/up.receipt.json
python examples/c-api/verify_pitch_node.py --native ./pitch_pcm.exe examples/c-api/controlled examples/c-api/vocal
```

<a id="pitch-c-abi"></a>

### C99 · offline-pitch-v1 · 2026.12.20-rc.8

Preescuche la edición en otro búfer y vuelva a verificar el resumen del original antes de aplicarla. ABI 1 añade `offline-pitch-v1` y conserva las funciones anteriores. En carga dinámica compruebe el identificador y el símbolo. El ejemplo C99 enlaza directamente la biblioteca nueva. Se aplican los límites y el diagrama de C++ anteriores con 1–40 tramos sonoros. Parta siempre del original. Puede sobrescribir una copia de trabajo. La capacidad se mide en muestras. El éxito (0) escribe `frames` muestras. Argumentos inválidos (1), falta de memoria (2), error interno (3) y exceso de recursos (5) dejan intacta la salida. Solo se verificó sin conexión en Windows x64. Sin pruebas en DAW ni evaluación auditiva.

[portable_dsp_c_pitch_render](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C99](../../../../../sdk/portable-dsp/examples/c-api/pitch_worker.c) · [CTest](../../../../../sdk/portable-dsp/examples/c-api/test_pitch_c.c)

```c
#include <portable_dsp/c_api.h>

// int32_t portable_dsp_c_pitch_render(const portable_dsp_c_pitch_plan* plan,
//     const int16_t* source, size_t frames, int16_t* destination, size_t capacity);
int32_t preview(const int16_t source[9600], int16_t output[9600]) {
    const portable_dsp_c_pitch_cent curve[] = {{4800, 200}, {14400, 200}};
    const portable_dsp_c_pitch_hz hz[] = {{6000, 220.0}, {12000, 330.0}};
    const portable_dsp_c_pitch_span spans[] = {{4800, 8400, hz, 1}, {10800, 14400, hz+1, 1}};
    const portable_dsp_c_pitch_plan plan = {48000, 4800, curve, 2, spans, 2};
    return portable_dsp_c_pitch_render(&plan, source, 9600, output, 9600);
}
```

```sh
cmake -S . -B pitch-build -G Ninja -DPORTABLE_DSP_BUILD_C_API=ON -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build pitch-build --target pitch_worker test_pitch_c
ctest --test-dir pitch-build -R "^portable_dsp_c_pitch$" --no-tests=error
python examples/c-api/verify_pitch_node.py --native ./pitch-build/examples/c-api/pitch_worker.exe examples/c-api/controlled examples/c-api/vocal
```

<a id="build-and-run"></a>
## Compilar y ejecutar

Use este directorio como directorio de trabajo. Compile, ejecute la prueba unitaria e instale en un prefijo local.

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

Con MSVC, use un prefijo de instalación distinto para cada configuración y configure el proyecto consumidor con el prefijo de su propia configuración. Debug y Release usan por defecto los mismos nombres de archivo para las bibliotecas. Al instalar ambas configuraciones en el mismo prefijo, quedan los binarios de la última instalación.

Ejecuta `ctest --test-dir build -C Release -R portable_dsp_prepared_heap --output-on-failure` para detectar asignaciones y liberaciones de C++ durante el procesamiento preparado. La prueba observa primero la sustitución del historial del retardo y después verifica rampas de ganancia, retardo, filtrado biquad y FIR, compresión con señal de control, limitación anticipada con cola y un conjunto de voces sinusoidales. Mide el hilo actual en una prueba enlazada estáticamente con bloques intercalados y planares. Los tiempos del host y los límites de bibliotecas compartidas o complementos requieren mediciones distintas.

El ejemplo independiente encuentra el paquete instalado y comprueba dos tramas estéreo entrelazadas. Los valores esperados son `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

Las aplicaciones pueden declarar qué partes de la instalación requieren. `Core` proporciona `PortableDSP::portable_dsp`. `C` añade `PortableDSP::portable_dsp_c` cuando la biblioteca se compila con `PORTABLE_DSP_BUILD_C_API=ON`. Si falta un componente obligatorio, CMake detiene la configuración.

```cmake
find_package(PortableDSP CONFIG REQUIRED COMPONENTS Core OPTIONAL_COMPONENTS C)
```

Usa `find_package(PortableDSP CONFIG REQUIRED COMPONENTS C)` si tu aplicación necesita la ABI compartida de C. La forma existente `find_package(PortableDSP CONFIG REQUIRED)` también carga los objetivos instalados.

Para una instalación personalizada, asigna a `PortableDSP_DIR` el directorio que contiene `PortableDSPConfig.cmake`. La prueba de `tests/cmake-package` verifica que las cabeceras y los binarios se resuelven dentro de la instalación trasladada. Pasa su raíz como `EXPECTED_INSTALL_PREFIX`.

<a id="call-fixed-gain-through-the-c-abi-preview"></a>
## Llamar a la ganancia fija mediante la vista previa de la ABI C

Compila la biblioteca compartida opcional para llamar a Portable DSP desde C o un lenguaje que pueda cargar bibliotecas C. El ejemplo usa un compilador C99 y enlaza el objetivo instalado PortableDSP::portable_dsp_c. Ejecuta estos comandos desde este directorio.

```sh
cmake -S . -B c-abi-build -DPORTABLE_DSP_BUILD_C_API=ON -DCMAKE_BUILD_TYPE=Release
cmake --build c-abi-build --config Release
cmake --install c-abi-build --config Release --prefix ./c-abi-install
cmake -S examples/c-api -B c-example-build -DCMAKE_PREFIX_PATH="$PWD/c-abi-install" -DCMAKE_BUILD_TYPE=Release
cmake --build c-example-build --config Release
ctest --test-dir c-example-build -C Release --output-on-failure
```

La instalación de la ABI de C incluye un módulo pkg-config llamado `portable-dsp-c`. Si el prefijo está fuera de la ruta de búsqueda, apunta `PKG_CONFIG_PATH` al subdirectorio `pkgconfig` del directorio de bibliotecas instalado. Usa `pkg-config --cflags --libs portable-dsp-c` para obtener las opciones de cabecera y enlace. `--modversion` informa la versión de la ABI de C. Si los directorios son relativos al prefijo, los metadatos siguen funcionando tras mover la instalación. Para pkg-config, usa una ruta de instalación sin espacios. Si la ruta contiene espacios, usa el paquete de CMake.

Antes de procesar, compare la versión ABI cargada con PORTABLE_DSP_C_ABI_VERSION. La versión ABI corresponde a esta interfaz nativa y se gestiona por separado de la edición del SDK.

Pase a `check_abi_replacement.py` un ejecutable C enlazado con una biblioteca ABI 1 anterior, esa biblioteca y su sustituta. Configure la búsqueda junto al ejecutable con `$ORIGIN` en Linux o `@loader_path` en macOS. La prueba exige que el ejecutable aislado falle sin la biblioteca compartida, compara la salida del mismo binario con ambas bibliotecas y registra sus hashes SHA-256. La CI de distribución compara el SDK publicado fijado en el flujo e instantáneas anteriores de desarrollo. Con la versión publicada, `--allow-identical-library` conserva las comprobaciones cuando las bibliotecas tienen los mismos bytes y registra `sameLibraryBytes: true`.

En Windows, usa `--stage-replacement-as-imported` para comparar DLL de MSVC y MinGW con nombres distintos. La prueba copia la DLL sustituta con el nombre importado original solo en su directorio temporal y registra ambos nombres.

En las plataformas de Apple, CMake obtiene las exportaciones de la biblioteca compartida de las declaraciones públicas de `c_api.h` durante la configuración.

```c
#include <portable_dsp/c_api.h>

uint32_t portable_dsp_c_abi_version(void);
int32_t portable_dsp_c_process_gain(float* samples, size_t sample_count, float linear_gain);
```

Pasa un búfer escribible de muestras IEEE 754 Float32 nativas. sample_count cuenta muestras individuales, así que dos tramas estéreo intercaladas tienen cuatro muestras. Por ejemplo, una ganancia de 0.5 transforma [0.5, −0.5, 1, −0.25] en [0.25, −0.25, 0.5, −0.125] en el mismo búfer.

PORTABLE_DSP_C_OK vale 0. PORTABLE_DSP_C_INVALID_ARGUMENT vale 1 y deja el búfer de entrada intacto. Este último caso cubre un puntero nulo con recuento distinto de cero o una ganancia no finita. Un puntero nulo con recuento cero es válido si la ganancia es finita. Proporciona muestras finitas y una ganancia que mantenga finito el resultado. La llamada no asigna memoria, no recorta muestras ni realiza E/S de archivos.

La biblioteca es una vista previa. Compila y prueba juntos la cabecera y la biblioteca para tu arquitectura de destino. Carga los puntos de entrada C de la biblioteca compartida con la convención de llamada C y el size_t nativo. El objetivo C++ sigue disponible en la compilación predeterminada.

Un host puede procesar manejadores C distintos en hilos separados con búferes de escritura independientes. Termina el trabajo en cada manejador antes de reiniciarlo, cambiar su configuración o destruirlo. La prueba de retardo de la biblioteca instalada alterna bloques intercalados y planares en tres hilos y comprueba las muestras retardadas de cada flujo.

En Windows con LLVM-MinGW, añade al PATH las DLL del entorno de ejecución del compilador cuando ejecutes las pruebas de compilación. La biblioteca C compartida instalada enlaza estáticamente el entorno C++ del compilador.

Para comprobar las llamadas preparadas a través de la DLL de Windows instalada, compila la DLL y el ejemplo C en Debug con el CRT dinámico de depuración de MSVC. Instala la DLL, añade `-DPORTABLE_DSP_CHECK_DEBUG_HEAP=ON` al configurar el ejemplo y ejecuta `ctest --test-dir c-example-build -C Debug -R portable_dsp_c_prepared_heap --output-on-failure`. La prueba comprueba que observa la asignación y liberación del almacenamiento del retardo. Luego mide las llamadas al montón del CRT durante el retardo, la rampa de ganancia, el FIR planar, la compresión con cadena lateral automatizada y el procesamiento y vaciado del limitador con anticipación. La medición se realiza en el hilo de prueba. La duración de las llamadas de audio y el entorno de ejecución Release requieren mediciones separadas.

La prueba también renderiza un banco de voces sinusoidales preparado en búferes planares y entrelazados. En el bloque entrelazado comprueba la reutilización de una voz tras su silenciamiento inmediato y los cambios de ganancia y frecuencia en voces activas.

La prueba de la DLL instalada también conecta en serie ganancia, biquad y retardo ya preparados. Compara la salida estéreo con una referencia calculada de forma independiente a 48 y 96 kHz con particiones de cuatro y siete fotogramas. La rampa de ganancia cruza un límite de bloque, y los últimos bloques incluyen la cola del filtro retrasada y una última llamada corta. La prueba calibra la detección de lecturas síncronas y comprueba los contadores de E/S del proceso de Windows alrededor de cada llamada, junto con las operaciones de memoria del hilo de procesamiento. Las esperas de hilos y los plazos del dispositivo de audio exigen mediciones aparte.

El mismo consumidor Debug registra una prueba separada de cadenas de espera. Otro hilo observa al trabajador durante el procesamiento continuo de bloques de 128 tramas a 48 kHz. Primero comprueba que Windows identifica el mutex de control y a su propietario. Se muestrean las cadenas compatibles con Windows. Las esperas breves entre observaciones, las no compatibles y los plazos del dispositivo de audio necesitan pruebas separadas.

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wait_chain --verbose
```

<a id="run-the-planar-chain-in-wasapi"></a>

#### Ejecutar la cadena planar con WASAPI

El host de referencia WASAPI de Windows ejecuta la misma cadena estéreo de ganancia, filtro de paso bajo de un polo y retardo mediante la ABI planar de C instalada. Repite la entrada y los eventos de ganancia y conserva el estado entre callbacks. Compara el PCM calculado antes de enviar silencio. Las tres frecuencias de cliente se midieron en un único dispositivo compartido con mezcla a 48 kHz. La salida física, otros hosts y las esperas fuera de la instrumentación requieren pruebas separadas.

Activa la compilación de WASAPI en el ejemplo C Debug instalado. Ejecuta primero la prueba sin dispositivo y luego el script de observación con una salida estéreo Float32 en modo compartido. Sustituye PROBE y DLL por los archivos de la compilación y usa un informe distinto por frecuencia.

```sh
ctest --test-dir c-example-build -C Debug -R portable_dsp_c_wasapi_planar_chain_samples --output-on-failure
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --fixture planar-gain-filter-delay --sample-rate 48000 --blocks 64 --observe-heap --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL report-48000.json --verify
```

Para medir el procesamiento con la biblioteca Release instalada, configura el ejemplo C con `-DPORTABLE_DSP_BUILD_TIMING_EXAMPLE=ON` y ejecuta `ctest --test-dir c-example-build -C Release -R portable_dsp_c_timing -V`. Mide una cadena estéreo planar a 48 kHz con FIR, compresor automatizado con detector mono separado y limitador con anticipación. Para bloques de 64, 256 y 1024 tramas, realiza 128 bloques de calentamiento y mide 20 000. Informa de la mediana, p95, p99, el máximo y el número de bloques que superaron el período de bloque. La medición incluye la planificación del hilo que llama. La preparación, el llenado de búferes y la E/S del dispositivo quedan fuera de la medición.

Si distribuyes la biblioteca compartida, incluye el aviso MIT de Portable DSP y los avisos que requieran las bibliotecas de ejecución del compilador incorporadas en tu binario.

<a id="carry-a-gain-ramp-across-c-audio-blocks"></a>
<a id="discover-processing-in-the-loaded-c-library"></a>

### Descubrir el procesamiento de la biblioteca C cargada

Un editor sin conexión puede ofrecer el limitador con anticipación si encuentra `sample-peak-limiter-lookahead`. Comprueba primero la versión de la ABI. `portable_dsp_c_capability_id(size_t index)` devuelve el ID en un índice que empieza en cero o `NULL` si queda fuera del rango. La cadena ASCII pertenece a la biblioteca y es válida hasta descargarla. Compara o guarda el texto del ID. El orden puede cambiar.

Las bibliotecas antiguas de la ABI 1 pueden carecer de la función de enumeración. Búscala primero al cargar la biblioteca dinámicamente. Si falta, comprueba los símbolos de las funciones que necesites. Para tipos de evento añadidos a una función existente, omite los controles si se desconoce la compatibilidad.

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    if (portable_dsp_c_abi_version() != PORTABLE_DSP_C_ABI_VERSION) {
        return 1;
    }
    for (size_t index = 0; ; ++index) {
        const char* id = portable_dsp_c_capability_id(index);
        if (id == NULL) {
            return 0;
        }
        puts(id);
    }
}
```

La [cabecera C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) enumera los ID actuales con sus declaraciones. La [comprobación de la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_exports.py) verifica los símbolos exportados y enumera los ID.

<a id="preflight-a-native-sidechain-compressor"></a>

### Comprobar un compresor de cadena lateral antes de crearlo

Si la biblioteca declara compressor-preflight, el host puede comprobar el reloj, el tamaño de bloque, los canales de programa y del detector, la capacidad de eventos y el espacio auxiliar antes de crear el compresor. El diagnóstico indica el campo rechazado y el espacio requerido si el presupuesto es insuficiente. La reserva de memoria y la validez de las muestras se comprueban durante sus llamadas respectivas.

[Declaración de la ABI C y campos de diagnóstico](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Ejemplo de procesamiento C99](../../../../../sdk/portable-dsp/examples/c-api/compressor_preflight.c)

El ejemplo instalado comprueba un programa estéreo con detección mono y una detección estéreo con eventos de curva. Comprueba el límite de memoria auxiliar y los campos rechazados y después procesa un bloque planar.

```sh
ctest --test-dir c-example-build -C Release -R portable_dsp_c_compressor_preflight -V
```

### Mantener una rampa de ganancia entre bloques en C

Cree un `portable_dsp_c_gain_smoother` por flujo. El tamaño máximo de bloque y el número de eventos determinan los límites y la memoria de trabajo. `portable_dsp_c_gain_smoother_process` aplica eventos a muestras Float32 entrelazadas. La rampa avanza en el cuadro del evento y alcanza el objetivo en el último.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_gain_smoother* gain = NULL;
    if (portable_dsp_c_gain_smoother_create(3, 2, 1, .75f, &gain) != PORTABLE_DSP_C_OK) return 1;
    float first[] = {1, -1, 1, -1};
    float next[] = {1, -1, 1, -1, 1, -1};
    const portable_dsp_c_gain_event ramp = {1, .25f, 4};
    int32_t status = portable_dsp_c_gain_smoother_process(gain, first, 2, 4, &ramp, 1);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_gain_smoother_process(gain, next, 3, 6, NULL, 0);
    }
    portable_dsp_c_gain_smoother_destroy(gain);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

El primer bloque usa 0.75 y 0.625. El siguiente continúa en 0.5, 0.375 y 0.25 sin reenviar el evento. Una solicitud inválida conserva las muestras y la rampa. `portable_dsp_c_gain_smoother_reset` cancela la rampa y fija la ganancia del siguiente cuadro. Cree, reinicie y destruya el objeto fuera de la función de audio. Compruebe los cuatro símbolos tras verificar ABI 1. [Declaraciones C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Use `portable_dsp_c_gain_smoother_process_planar` con un puntero de entrada y otro de salida por canal. Cada canal puede escribir en su propia entrada o en un búfer separado. Se rechazan los solapamientos parciales o entre canales antes de modificar el audio o la rampa. El mismo objeto admite llamadas entrelazadas y planares. Puede empezar una rampa de cuatro cuadros en un bloque entrelazado y terminarla en dos búferes separados. El símbolo planar es opcional en ABI 1. [Ejemplo C](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="carry-a-gain-ramp-across-python-audio-blocks"></a>
### Mantener una rampa de ganancia entre bloques en Python

El ejemplo autónomo de ctypes carga una biblioteca compartida ABI 1. Use `supports_gain_smoother` para detectar los símbolos opcionales en distribuciones anteriores. Use `GainSmoother` como gestor de contexto con muestras Float32 entrelazadas y eventos `GainEvent` ordenados. [Ejemplo Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gain_smoother.py)

```python
from array import array
from portable_dsp_gain_smoother import GainEvent, GainSmoother

with GainSmoother(library_path, max_block_frames=3, channels=2, max_events=1, initial_gain=.75) as gain:
    first = array("f", [1, -1] * 2)
    next_block = array("f", [1, -1] * 3)
    gain.process(first, [GainEvent(1, .25, 4)])
    gain.process(next_block)
    assert list(next_block) == [.5, -.5, .375, -.375, .25, -.25]
```

Ejecute el ejemplo desde el directorio de los módulos ctypes y asigne a `library_path` la biblioteca instalada. El wrapper y el procesador nativo verifican los tamaños y eventos antes de cambiar el audio. Serialice las llamadas de cada objeto y ejecute el wrapper fuera de la función de audio en tiempo real.

Para audio separado por canal en Python, compruebe `gain.supports_planar` y llame a `gain.process_planar(inputs, outputs, events=events)`. Pase un búfer Float32 nativo, contiguo por canal, todos con el mismo número de cuadros. Omita `outputs` para escribir en las entradas. Python toma prestados los búferes escribibles y el procesador C comprueba los solapamientos. Las llamadas entrelazadas y planares pueden compartir el objeto y el estado de la rampa. [Pruebas planares](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_gain_smoother.py)

Los adaptadores planares de Python aceptan entradas Float32 nativas de solo lectura cuando se proporcionan salidas escribibles. Cada entrada de solo lectura se copia tras comprobar el máximo de fotogramas preparado. Los búferes escribibles se toman prestados. El procesamiento in situ requiere entradas escribibles. La copia se hace en Python.

<a id="process-a-fixed-delay-across-c-audio-blocks"></a>
### Procesar un retardo fijo entre bloques de audio en C

Crea un identificador de retardo por flujo. Los argumentos de preparación son la frecuencia de muestreo en hercios, el máximo de tramas por bloque, el número de canales y la longitud del retardo en tramas. La preparación reserva el historial inicializado a cero. Crea, reinicia y destruye fuera de la devolución de llamada de audio, y serializa las llamadas al mismo identificador.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_delay* delay = NULL;
    int32_t status = portable_dsp_c_delay_create(48000, 3, 2, 2, &delay);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }

    float first[] = {1, -1};
    float next[] = {2, -2, 3, -3, 4, -4};
    status = portable_dsp_c_delay_process(delay, first, 1, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_delay_process(delay, next, 3, 6);
    }
    portable_dsp_c_delay_destroy(delay);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

El primer bloque devuelve [0, 0]. El siguiente devuelve [0, 0, 1, −1, 2, −2] porque usa el mismo historial. El procesamiento recibe un búfer Float32 escribible con canales intercalados, el número de tramas y el número de muestras, que debe ser el producto de tramas y canales.

La llamada de procesamiento no asigna memoria. Los argumentos no válidos devuelven PORTABLE_DSP_C_INVALID_ARGUMENT antes de modificar las muestras o el historial. Reiniciar borra el historial y mantiene la configuración, y destruir libera el identificador. La creación también devuelve PORTABLE_DSP_C_OUT_OF_MEMORY (2) por un error de asignación o PORTABLE_DSP_C_INTERNAL_ERROR (3) por otra excepción. Si falla la creación, el puntero de resultado queda intacto.

<a id="process-a-one-pole-low-pass-through-the-c-abi"></a>
<a id="use-separate-c-delay-input-and-output-channels"></a>

#### Procesar el retardo en C con canales de entrada y salida separados

Usa `portable_dsp_c_delay_process_planar` cuando el anfitrión de C recibe un búfer Float32 por canal. Pasa el número de canales preparado y un búfer de entrada y otro de salida por canal. Cada uno debe tener al menos `frames` muestras. Una salida puede compartir exactamente el búfer de su propia entrada. Los solapamientos parciales o entre canales devuelven `PORTABLE_DSP_C_INVALID_ARGUMENT` y conservan el audio y el historial.

```c
#include <portable_dsp/c_api.h>

int32_t delay_stereo(portable_dsp_c_delay* delay, const float* left, const float* right,
                     float* delayed_left, float* delayed_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {delayed_left, delayed_right};
    return portable_dsp_c_delay_process_planar(delay, inputs, outputs, frames, 2);
}
```

Un retardo estéreo de dos fotogramas puede procesar primero audio entrelazado, pasar a canales separados y volver al formato entrelazado con el mismo identificador. Los cargadores dinámicos pueden buscar `delay-planar` o resolver la función opcional. Con una biblioteca ABI 1 anterior, el anfitrión puede usar el procesamiento entrelazado con un búfer auxiliar. [Ejemplo en C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

### Procesar un filtro paso bajo de un polo mediante la ABI C

Crea un identificador de filtro paso bajo con la frecuencia de muestreo en hercios, el máximo de tramas por bloque, el número de canales y la frecuencia de corte en hercios. Úsalo en bloques Float32 intercalados sucesivos para conservar el historial de cada canal.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    portable_dsp_c_low_pass* filter = NULL;
    int32_t status = portable_dsp_c_low_pass_create(48000, 2, 2, 12000, &filter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    status = portable_dsp_c_low_pass_process(filter, first, 1, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_low_pass_process(filter, next, 2, 4);
    }
    portable_dsp_c_low_pass_destroy(filter);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

La creación sigue las mismas reglas de estado y propiedad del retardo C. Pasa los recuentos de tramas y muestras al procesar. Reiniciar borra el historial y destruir libera el identificador. En el ejemplo, la salida izquierda a lo largo de los dos bloques es aproximadamente [0.732051, 0.196152, 0.052559]. La salida derecha es cero.

<a id="process-a-normalized-biquad-through-the-c-abi"></a>
### Procesar un biquad normalizado mediante la ABI C

Pasa un registro de coeficientes normalizados a portable_dsp_c_biquad_create. La función lo copia a un identificador preparado. Usa el mismo identificador para bloques Float32 intercalados sucesivos y libéralo al terminar el flujo.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    const portable_dsp_c_biquad_coefficients coefficients = {0.25, 0.5, 0.25, -0.5, 0.25};
    portable_dsp_c_biquad* filter = NULL;
    int32_t status = portable_dsp_c_biquad_create(48000, 4, 1, &coefficients, &filter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float first[] = {1, 0};
    float next[] = {0, 0, 0, 0};
    status = portable_dsp_c_biquad_process(filter, first, 2, 2);
    if (status == PORTABLE_DSP_C_OK) {
        status = portable_dsp_c_biquad_process(filter, next, 4, 4);
    }
    portable_dsp_c_biquad_destroy(filter);
    return status == PORTABLE_DSP_C_OK ? 0 : 1;
}
```

En el ejemplo los bloques de salida son [0.25, 0.625] y [0.5, 0.09375, −0.078125, −0.0625]. Una entrada no finita o un resultado fuera del rango finito de Float32 devuelve PORTABLE_DSP_C_NUMERIC_ERROR (4). Una dimensión de bloque inválida devuelve PORTABLE_DSP_C_INVALID_ARGUMENT (1). Ambos errores conservan el bloque y el historial del filtro. El reinicio limpia el historial.

<a id="shape-the-low-end-with-a-shelf"></a>
### Ajustar los graves con un filtro de estantería

Para reforzar los graves, diseña el filtro a 48 kHz con frecuencia central de 1200 Hz y ganancia de 6 dB. La respuesta es de 6 dB en continua, 3 dB a 1200 Hz y ganancia unitaria en Nyquist. Prepara el biquad existente a la misma frecuencia de muestreo. La capacidad C ABI es biquad-design-low-shelf. Los ajustes inválidos conservan la estructura de salida de C.

[Declaraciones de diseño](../../../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [C ABI](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

`portable_dsp::design_low_shelf(48000, 1200, 6)` · `portable_dsp_c_design_low_shelf(48000, 1200, 6, &coefficients)` · `portable_dsp_biquad.design_low_shelf(library_path, sample_rate_hz=48000, center_hz=1200, gain_db=6)`

Para filtrar un WAV, ejecuta el comando desde el directorio de Portable DSP. Omite la ruta de salida y añade `--preview` para medir picos y RMS sin escribir un archivo. Las herramientas MCP locales `portable_dsp_wav_low_shelf` y `portable_dsp_wav_preview_low_shelf` aparecen con una biblioteca compatible.

```sh
python examples/c-api/portable_dsp_low_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

<a id="shape-the-high-end-with-a-shelf"></a>
### Ajustar los agudos con un filtro de estantería

Usa `portable_dsp::design_high_shelf(48000, 1200, 6)` para reforzar los agudos. La ganancia es unitaria en continua, +3 dB a 1200 Hz y +6 dB en Nyquist. Pasa los coeficientes al biquad existente. En C usa `portable_dsp_c_design_high_shelf` y consulta la capacidad `biquad-design-high-shelf`. Python ofrece `portable_dsp_biquad.design_high_shelf`. Las herramientas MCP son `portable_dsp_wav_high_shelf` y `portable_dsp_wav_preview_high_shelf`.

```sh
python examples/c-api/portable_dsp_high_shelf_wav.py SHARED_LIBRARY input.wav output.wav --center-hz 1200 --gain-db 6
```

<a id="isolate-a-frequency-band"></a>
### Aislar una banda de frecuencias

Usa `portable_dsp::design_band_pass(sample_rate_hz, center_hz, quality_factor)` para escuchar o medir una banda. La ganancia en el centro es unitaria y la respuesta es cero en continua y Nyquist. Al subir Q se estrecha la banda. Conserva el mismo `Biquad` entre bloques a la frecuencia de diseño. La ABI de C escribe los coeficientes con `portable_dsp_c_design_band_pass` y conserva el registro si los argumentos son inválidos. Python devuelve `ValueError` por argumentos inválidos y `RuntimeError` si falta la función en la biblioteca.

```python
from portable_dsp_biquad import Biquad, design_band_pass

coefficients = design_band_pass(library_path, sample_rate_hz=48000, center_hz=1200, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as band:
    band.process(block)
```

<a id="apply-the-band-pass-to-a-wav-or-over-local-mcp"></a>
#### Aplicar un paso de banda a un WAV o por MCP local

Ejecuta el comando desde el directorio de Portable DSP.

```console
python examples/c-api/portable_dsp_band_pass_wav.py SHARED_LIBRARY voice.wav voice-band.wav --center-hz 1200 --quality-factor 5
```

`--describe` muestra los esquemas de entrada y resultado. En el [servidor MCP local](#apply-high-pass-over-local-mcp), usa `portable_dsp_wav_band_pass`.

```json
{"source":"voice.wav","destination":"voice-band.wav","centerHz":1200,"qualityFactor":5}
```

La herramienta aparece si la biblioteca incluye el diseñador y el Biquad. La CLI y MCP admiten PCM16 y PCM24 empaquetado, mono o estéreo, y conservan profundidad, frecuencia de muestreo y número de fotogramas. Para PCM24, el resultado incluye `sampleBits: 24`.

El filtro pasabanda, el de rechazo de banda y el ecualizador de campana también pueden exportar un intervalo de la fuente. En la CLI usa `--start-frame` y `--frame-count`. En Python usa `start_frame` y `frame_count`, y en MCP usa `startFrame` y `frameCount`. El filtro procesa los fotogramas anteriores para que el fragmento coincida con el renderizado completo. Usa `--include-clipping` para contar el recorte o `--reject-clipping` para detener la exportación. En Python son `include_clipping` y `reject_clipping`, y en MCP son `includeClipping` y `rejectClipping`.

Para medir sin escribir un archivo, usa `--preview` en lugar del destino. `--frames-per-window` define las ventanas y `--describe-preview` muestra el contrato JSON. En Python usa `preview_band_pass_wav`, `preview_notch_wav` y `preview_peaking_eq_wav`. En MCP local usa `portable_dsp_wav_preview_band_pass`, `portable_dsp_wav_preview_notch` y `portable_dsp_wav_preview_peaking_eq`. Devuelven el pico y RMS de la entrada y salida, y opcionalmente el número de muestras que se recortarían al exportar.

Añade `--include-input-identities` a la vista previa para incluir el resumen del WAV, el filtro, la frecuencia central, Q, la ganancia cuando corresponda y el intervalo. Guarda `inputIdentities` como JSON y pásalo con `--expected-input-identities` al exportar. En Python se usan `include_input_identities` y `expected_input_identities`. En MCP local se usan `includeInputIdentities` y `expectedInputIdentities`. La exportación rechaza las discrepancias y vuelve a comprobar que no haya cambiado el archivo de entrada antes de publicar la salida.

<a id="filter-24-bit-recordings-stored-in-a-32-bit-wav"></a>
#### Filtrar grabaciones de 24 bits en un WAV de 32 bits

Con Python 3.12 o posterior, los filtros de paso de banda, rechazo, campana, paso alto y paso bajo admiten WAVE_FORMAT_EXTENSIBLE PCM con 24 bits válidos en 32 bits. La salida es PCM24 empaquetado y conserva canales, frecuencia y fotogramas. El resultado incluye `sampleBits: 24` y `sourceContainerBits: 32`. Los ocho bits inferiores de cada muestra de entrada deben valer cero.

<a id="discover-input-and-output-wav-formats"></a>
#### Descubrir los formatos WAV de entrada y salida

Con `--describe`, la CLI enumera formatos de entrada en `audio` y de salida en `outputAudio`. MCP publica los mismos identificadores en `_meta["io.github.yoh-nak/portable-dsp-audio"]` de `tools/list`.

| Campo | Información |
|---|---|
| `input.container` e `input.channels` | Contenedor y número de canales. |
| `input.encodings` | Codificaciones como `pcm-s16le` y `pcm-s24le`. Con una sola codificación se puede usar `input.encoding`. |
| `input.inputOnlyEncodings` | Formatos solo de entrada como `pcm-s24-in-s32le`. |
| `output` | Formato de salida. Las herramientas de inspección solo publican la entrada. |

<a id="remove-a-narrow-tone-with-a-notch-filter"></a>
### Suprimir un tono estrecho con un filtro de rechazo

Usa `portable_dsp::design_notch(sample_rate_hz, center_hz, quality_factor)` para suprimir un zumbido conocido. El centro se sitúa entre continua y Nyquist. Al subir Q se estrecha el rechazo. Prepara `Biquad` a la misma frecuencia. `portable_dsp_c_design_notch` escribe los cinco coeficientes, y `PORTABLE_DSP_C_INVALID_ARGUMENT` mantiene el registro si el ajuste es inválido.

```python
from portable_dsp_biquad import Biquad, design_notch

coefficients = design_notch(library_path, sample_rate_hz=48000, center_hz=60, quality_factor=5)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=2,
            coefficients=coefficients) as notch:
    notch.process(block)
```

La prueba usa canales separados para 60 y 120 Hz y compara el último décimo de segundo y distintos tamaños de bloque.

<a id="apply-the-notch-to-a-wav-or-over-local-mcp"></a>
#### Aplicar un filtro de rechazo a un WAV o por MCP local

Este ejemplo atenúa un zumbido de 60 Hz. PCM16 y PCM24 empaquetado conservan profundidad, frecuencia, canales y fotogramas.

```console
python examples/c-api/portable_dsp_notch_wav.py SHARED_LIBRARY voice.wav voice-notch.wav --center-hz 60 --quality-factor 5
```

Consulta los esquemas con `--describe`. En [MCP local](#apply-high-pass-over-local-mcp), envía esos ajustes a `portable_dsp_wav_notch`.

```json
{"source":"voice.wav","destination":"voice-notch.wav","centerHz":60,"qualityFactor":5}
```

<a id="boost-or-cut-one-frequency-band"></a>
### Aumentar o reducir una banda

`portable_dsp::design_peaking_eq(sample_rate_hz, center_hz, quality_factor, gain_db)` diseña un ecualizador de campana. El centro debe estar entre continua y Nyquist y un Q mayor estrecha la banda. Una ganancia positiva aumenta, una negativa reduce y 0 dB deja pasar la señal. Diseña y prepara a la misma frecuencia fuera de la función de audio.

```cpp
const auto coefficients = portable_dsp::design_peaking_eq(48000, 1200, 1, 6);
portable_dsp::Biquad filter;
if (!coefficients || !filter.prepare({48000, 1024, 1}, *coefficients)) return 1;
```

Pasa los coeficientes de `portable_dsp_c_design_peaking_eq` a `portable_dsp_c_biquad_create`. Un ajuste inválido conserva el registro.

```python
from portable_dsp_biquad import Biquad, design_peaking_eq

coefficients = design_peaking_eq(library_path, sample_rate_hz=48000, center_hz=1200,
                                 quality_factor=1, gain_db=6)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024, channels=1,
            coefficients=coefficients) as eq:
    eq.process(block)
```

La prueba obtiene una amplitud aproximadamente 1,995 veces mayor a 1.200 Hz y compara los bytes Float32 con dos tamaños de bloque.

<a id="apply-a-bell-eq-to-a-pcm16-wav"></a>
<a id="apply-a-bell-eq-to-a-pcm16-or-pcm24-wav"></a>
### Aplicar un ecualizador de campana a WAV PCM16 o PCM24

Los coeficientes se diseñan a la frecuencia de muestreo de entrada. La salida conserva la profundidad y la duración. Este ejemplo reduce 6 dB alrededor de 1.200 Hz.

```console
python examples/c-api/portable_dsp_peaking_eq_wav.py SHARED_LIBRARY voice.wav voice-eq.wav --center-hz 1200 --quality-factor 2 --gain-db -6
```

`--describe` muestra los esquemas. Con [MCP local](#apply-high-pass-over-local-mcp), usa `portable_dsp_wav_peaking_eq` con nombres del directorio configurado. Una frecuencia central inválida no crea un archivo. Los archivos existentes se conservan.

```json
{"source":"voice.wav","destination":"voice-eq.wav","centerHz":1200,"qualityFactor":2,"gainDb":-6}
```

<a name="c-abi-fir"></a>
<a id="apply-a-fixed-impulse-response-through-the-c-abi"></a>
### Aplica una respuesta al impulso fija a través de la ABI C

Crea un identificador FIR con el número de canales, la longitud máxima del bloque y un array finito de coeficientes en orden ascendente de retardo. El identificador copia los coeficientes. El llamador aporta muestras Float32 entrelazadas, incluido el silencio final.

```c
#include <portable_dsp/c_api.h>

int main(void) {
    const double kernel[] = {0.5, 0.25, -0.125};
    portable_dsp_c_fir* filter = 0;
    if (portable_dsp_c_fir_create(48000, 3, 1, kernel, 3, &filter) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float impulse[] = {1, 0, 0};
    int32_t status = portable_dsp_c_fir_process(filter, impulse, 3, 3);
    portable_dsp_c_fir_destroy(filter);
    return status == PORTABLE_DSP_C_OK &&
           impulse[0] == 0.5f && impulse[1] == 0.25f && impulse[2] == -0.125f ? 0 : 1;
}
```

Un tamaño inválido devuelve INVALID_ARGUMENT. Una entrada no finita o un resultado fuera del rango finito Float32 devuelve NUMERIC_ERROR. Ambos fallos conservan el búfer y el historial. Reinicia para volver al historial en cero. Los símbolos FIR son una extensión aditiva de la versión 1 de la ABI.

<a id="filter-separate-channels-through-the-c-abi"></a>

#### Filtrar canales separados mediante la ABI C

Usa `portable_dsp_c_low_pass_process_planar`, `portable_dsp_c_biquad_process_planar` o `portable_dsp_c_fir_process_planar` con un búfer de entrada y otro de salida por canal preparado. Cada uno debe alojar `frames` muestras Float32. Un canal puede escribir en su propia entrada. Los demás solapamientos de salida se rechazan. Los tres filtros conservan el historial de cada canal al cambiar de disposición.

```c
#include <portable_dsp/c_api.h>

int32_t filter_stereo(portable_dsp_c_fir* filter, const float* left, const float* right,
                      float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_fir_process_planar(filter, inputs, outputs, frames, 2);
}
```

Los cargadores dinámicos pueden consultar `low-pass-planar`, `biquad-planar` o `fir-planar`. Pasa muestras finitas al filtro paso bajo. El biquad y el FIR devuelven `PORTABLE_DSP_C_NUMERIC_ERROR` con entradas no finitas o resultados fuera del rango y conservan la salida y el historial. El ejemplo C comprueba la respuesta al impulso de ambos canales al alternar disposiciones. [Ejemplo en C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-compressor"></a>

<a id="compress-a-stereo-block-through-the-c-abi"></a>
### Comprimir un bloque estéreo con la ABI de C

Prepara un compresor opaco con la frecuencia de muestreo, el tamaño máximo de bloque, el número de canales y los ajustes fijos. La biblioteca copia los ajustes. Cada fotograma Float32 usa la misma ganancia en ambos canales. El detector sigue la entrada de audio y conserva la envolvente entre llamadas.

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    const portable_dsp_c_compressor_settings settings = {0, 2, 0, 0, 0, 0};
    portable_dsp_c_compressor* compressor = 0;
    if (portable_dsp_c_compressor_create(48000, 1, 2, &settings, &compressor) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float stereo[] = {4, -2};
    int32_t status = portable_dsp_c_compressor_process(compressor, stereo, 1, 2);
    portable_dsp_c_compressor_destroy(compressor);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    printf("%g %g\n", stereo[0], stereo[1]);
    return 0;
}
```

El ejemplo imprime 2 y −1. Indica el número de fotogramas y el total exacto de muestras intercaladas. Las dimensiones inválidas devuelven INVALID_ARGUMENT. Las entradas no finitas o salidas fuera del rango Float32 finito devuelven NUMERIC_ERROR. Ambos errores conservan el búfer y la envolvente. reset borra la envolvente. Serializa las llamadas al mismo identificador y libéralo al terminar.

Las funciones del compresor amplían la versión 1 de la ABI. Comprueba los cuatro símbolos si cargas dinámicamente una biblioteca anterior. [Ajustes y diagrama](#stereo-compression) · [Ejemplo de C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="compress-separate-stereo-channels-through-the-c-abi"></a>

#### Comprimir canales estéreo separados mediante la ABI C

Llama a `portable_dsp_c_compressor_process_planar` con un búfer de entrada y otro de salida por canal preparado. Cada uno debe contener al menos `frames` muestras Float32. Una salida puede compartir exactamente su entrada. Solapamientos parciales o entre canales devuelven `PORTABLE_DSP_C_INVALID_ARGUMENT`. Una entrada no finita o una salida fuera del rango finito Float32 devuelve `PORTABLE_DSP_C_NUMERIC_ERROR`. Ambos errores conservan la salida y la envolvente.

```c
#include <portable_dsp/c_api.h>

int32_t compress_stereo(portable_dsp_c_compressor* compressor,
                        const float* left, const float* right,
                        float* output_left, float* output_right, size_t frames) {
    const float* inputs[] = {left, right};
    float* outputs[] = {output_left, output_right};
    return portable_dsp_c_compressor_process_planar(compressor, inputs, outputs, frames, 2);
}
```

El detector y el estado de liberación se conservan al alternar entre canales separados y muestras entrelazadas. Con umbral de 0 dBFS, relación 2:1 y ataque inmediato, el fotograma `4, −2` se convierte en `2, −1`. Los cargadores dinámicos pueden consultar `compressor-planar` o buscar el símbolo opcional. [Ejemplo en C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="c-abi-compressor-sidechain"></a>

<a id="use-a-separate-detector-through-the-c-abi"></a>
#### Usar un detector externo desde la ABI de C

Usa el mismo identificador del compresor configurado para el número de canales del programa. La llamada intercalada recibe las cantidades exactas de muestras Float32 del programa y del detector. La llamada planar recibe un puntero por canal. El detector mono o estéreo comparte el reloj del programa y se mantiene separado de sus áreas de escritura.

```c
int32_t portable_dsp_c_compressor_process_sidechain(
    portable_dsp_c_compressor* compressor, float* interleaved, size_t frames, size_t sample_count,
    const float* detector, size_t detector_channels, size_t detector_sample_count);
int32_t portable_dsp_c_compressor_process_sidechain_planar(
    portable_dsp_c_compressor* compressor, const float* const* inputs, float* const* outputs,
    size_t frames, size_t channel_count, const float* const* detector, size_t detector_channels);
```

Un cargador dinámico puede consultar `compressor-sidechain` o `compressor-sidechain-planar` y resolver el símbolo correspondiente. Las dos llamadas amplían la ABI 1. Puedes cambiar de disposición en el mismo identificador conservando la envolvente. Los recuentos o rutas inválidos devuelven `PORTABLE_DSP_C_INVALID_ARGUMENT` y las muestras o resultados inválidos devuelven `PORTABLE_DSP_C_NUMERIC_ERROR`. Ambos errores conservan la salida y la envolvente.

Con un umbral de 0 dBFS y relación 2:1, una muestra de detector mono de −4 produce una ganancia de 0,5 y transforma un cuadro estéreo (0,5, −0,25) en (0,25, −0,125). [C](../../../../../sdk/portable-dsp/examples/c-api/main.c) · [API](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Para cambiar el umbral y la relación en posiciones de muestreo concretas, prepara un objeto con `portable_dsp_c_compressor_create_with_curve` y una capacidad de eventos. Pasa los eventos `portable_dsp_c_compressor_curve_event` ordenados a `portable_dsp_c_compressor_process_sidechain_curve_planar`. Las posiciones son relativas al bloque y la última curva aplicada se mantiene en la siguiente llamada. La memoria se reserva al crear el objeto. Una aplicación con carga dinámica puede consultar `compressor-sidechain-curve-planar` y resolver ambos símbolos. [Ejemplo en C](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-sample-peak-limiter"></a>

<a id="limit-sample-peaks-through-the-c-abi"></a>
### Limitar el pico de muestra mediante la ABI de C

Crea un identificador con el techo en dBFS y la recuperación en fotogramas. Usa el mismo identificador con los bloques sucesivos para mantener la recuperación de la ganancia. Las cuatro funciones amplían la ABI versión 1. Al cargar una biblioteca anterior, comprueba que exporta estos símbolos.

```c
#include <portable_dsp/c_api.h>
#include <stdio.h>

int main(void) {
    portable_dsp_c_sample_peak_limiter* limiter = 0;
    if (portable_dsp_c_sample_peak_limiter_create(48000, 1, 2, 0, 2, &limiter) != PORTABLE_DSP_C_OK) {
        return 1;
    }
    float stereo[] = {2, -4};
    int32_t status = portable_dsp_c_sample_peak_limiter_process(limiter, stereo, 1, 2);
    portable_dsp_c_sample_peak_limiter_destroy(limiter);
    if (status != PORTABLE_DSP_C_OK) {
        return 1;
    }
    printf("%g %g\n", stereo[0], stereo[1]);
    return 0;
}
```

El ejemplo imprime 0.5 y −1. Indica el número de fotogramas y el total de muestras Float32 intercaladas. Un error de disposición devuelve `PORTABLE_DSP_C_INVALID_ARGUMENT` y una entrada no finita devuelve `PORTABLE_DSP_C_NUMERIC_ERROR`. Ambos preservan las muestras y la ganancia. `reset` restablece la ganancia a uno. Serializa las llamadas para cada identificador. [Ejemplo de C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="query-the-lookahead-budget-from-c"></a>

#### Consultar desde C el límite de anticipación

Una aplicación puede consultar la anticipación máxima permitida para su flujo y presupuesto con `portable_dsp_c_sample_peak_limiter_max_lookahead_frames`. La consulta no crea un limitador. `PORTABLE_DSP_C_OK` con resultado cero indica que el flujo o el presupuesto no permite anticipación positiva. Un puntero de resultado nulo devuelve `PORTABLE_DSP_C_INVALID_ARGUMENT`.

```c
size_t maximum = 0;
int32_t status = portable_dsp_c_sample_peak_limiter_max_lookahead_frames(
    48000, 64, 2, 1024, &maximum);
```

Los anfitriones con carga dinámica pueden comprobar `sample-peak-limiter-lookahead-budget` antes de resolver el símbolo. Esta consulta se añade a la ABI 1.

<a name="c-abi-limiter-lookahead"></a>

<a id="use-a-c-lookahead-limiter"></a>
#### Usar un limitador con anticipación desde C

Crea el limitador con `portable_dsp_c_sample_peak_limiter_create_lookahead` y un presupuesto en bytes. Consulta la latencia inicial con `portable_dsp_c_sample_peak_limiter_latency_frames`. Después del último bloque, llama a `portable_dsp_c_sample_peak_limiter_drain` con una capacidad positiva y exactamente `capacity_frames * channels` muestras hasta que `written` sea cero. Solo cambian los cuadros escritos. Reinicia el objeto antes de procesar otro flujo tras iniciar el vaciado. Los cargadores dinámicos pueden comprobar los tres símbolos nuevos. Se mantiene la versión 1 de la ABI. [Ejemplo en C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="drain-a-c-lookahead-limiter-into-separate-channels"></a>

##### Extraer la cola del limitador anticipado en canales separados desde C

Usa `portable_dsp_c_sample_peak_limiter_process_planar` para entradas y salidas Float32 por canal. Tras la última entrada, llama a `portable_dsp_c_sample_peak_limiter_drain_planar`. Cada salida debe alojar `capacity_frames` muestras y los búferes deben ser disjuntos. Puedes extraer parte de la cola como audio entrelazado y continuar por canales.

```c
#include <portable_dsp/c_api.h>

int32_t read_stereo_tail(portable_dsp_c_sample_peak_limiter* limiter,
                         float* left, float* right, size_t capacity, size_t* written) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sample_peak_limiter_drain_planar(limiter, outputs, capacity, 2, written);
}
```

Solo cambian las primeras `written` muestras de cada salida. Llama con capacidad positiva hasta que `written` sea cero. Reinicia el identificador antes de enviar más entradas si ya se extrajo algún fotograma. Consulta `sample-peak-limiter-planar` para el procesamiento por canal y `sample-peak-limiter-lookahead-planar` para la cola por canal. En C++, usa `SamplePeakLimiter::drain_planar`. [Ejemplo en C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="c-abi-sine-voice"></a>

<a id="render-an-instrument-voice-from-c"></a>
#### Renderizar una voz instrumental desde C

Llama a `portable_dsp_c_sine_voice_create` con frecuencia de muestreo, cuadros máximos, canales, ataque, liberación y capacidad de eventos. Los tiempos son cuadros enteros. Se reservan entre 0 y 65.536 eventos al crear la voz. Pasa los eventos en orden y exactamente `frames * channels` muestras Float32 modificables a `portable_dsp_c_sine_voice_render`. Un evento inválido deja toda la salida intacta.

Usa `portable_dsp_c_sine_voice_reset` para limpiar la nota y `portable_dsp_c_sine_voice_destroy` para liberar la voz. Las aplicaciones pueden comprobar los cuatro símbolos nuevos al cargar ABI 1. [Ejemplo en C con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a id="call-the-installed-c-library-from-python"></a>
### Llamar a la biblioteca C instalada desde Python

El ejemplo de Python carga con ctypes la biblioteca de la ruta indicada y verifica la versión de ABI antes de procesar. Usa la biblioteca estándar. En Linux o macOS, pasa la biblioteca compartida del directorio lib de la instalación. En Windows, pasa la DLL de bin.

```sh
python examples/c-api/portable_dsp_gain.py ./c-abi-install/lib/libportable_dsp_c.so
```

```text
[0.25, -0.25, 0.5, -0.125]
```

Para reutilizar el ejemplo, añade examples/c-api a la ruta de búsqueda de módulos de tu programa e importa FixedGain. Mantén el acceso exclusivo al búfer durante la llamada.

```python
from array import array
from portable_dsp_gain import FixedGain

gain = FixedGain("./c-abi-install/lib/libportable_dsp_c.so")
samples = array("f", [0.5, -0.5, 1.0, -0.25])
gain.apply(samples, 0.5)
```

FixedGain.apply modifica in situ un búfer Float32 nativo, escribible, contiguo y alineado, y devuelve None. El recuento de muestras se obtiene del búfer. Un diseño incompatible produce TypeError. Una ganancia rechazada por la función C produce ValueError y una versión ABI incompatible produce RuntimeError al cargar la biblioteca.

<a id="keep-delay-state-across-python-blocks"></a>
#### Conservar el estado del retardo entre bloques de Python

Usa FixedDelay cuando los bloques consecutivos pertenecen al mismo flujo. Utiliza la interfaz de retardo C instalada y el mismo formato de búfer Float32 nativo y escribible que FixedGain. El gestor de contexto libera el identificador cuando termina el bloque de código Python, incluso si se produce una excepción.

```python
from array import array
from portable_dsp_delay import FixedDelay

with FixedDelay("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
                max_block_frames=3, channels=2, delay_frames=2) as delay:
    first = array("f", [1, -1])
    next_block = array("f", [2, -2, 3, -3, 4, -4])
    delay.process(first)
    delay.process(next_block)
    print(list(first), list(next_block))
```

```text
[0.0, 0.0] [0.0, 0.0, 1.0, -1.0, 2.0, -2.0]
```

FixedDelay.process actualiza el bloque in situ y devuelve None. Calcula las tramas a partir del número de muestras y los canales configurados. Una trama incompleta o un bloque demasiado grande produce ValueError y conserva las muestras y el historial. Usa reset para borrar el historial y close para liberar un identificador creado sin el gestor de contexto.

<a id="filter-consecutive-float32-blocks-from-python"></a>
<a id="use-separate-delay-channels-from-python"></a>

##### Procesar el retardo por canales desde Python

Consulta `delay.supports_planar` en la biblioteca cargada. `delay.process_planar(inputs, outputs=None)` recibe un búfer Float32 nativo, contiguo por canal. Todos deben tener el mismo número de fotogramas. Omite `outputs` para actualizar la entrada. Devuelve `None`, comparte el historial con `process` y produce `ValueError` si la asignación de búferes es inválida. Las bibliotecas ABI 1 anteriores admiten `process` con audio entrelazado.

```python
from array import array
from portable_dsp_delay import FixedDelay

with FixedDelay("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, delay_frames=2) as delay:
    if delay.supports_planar:
        delay.process(array("f", [1, -1, 2, -2]))
        left, right = array("f", [3, 4]), array("f", [-3, -4])
        delay.process_planar((left, right))
        print(list(left), list(right))  # [1.0, 2.0] [-1.0, -2.0]
```

#### Filtrar bloques Float32 consecutivos desde Python

El ejemplo OnePoleLowPass carga la biblioteca compartida instalada y prepara el mismo filtro que el ejemplo C. El corte se mide en hercios. Usa un gestor de contexto por flujo para conservar el historial entre bloques consecutivos y liberar el identificador al final.

```python
from array import array
from portable_dsp_low_pass import OnePoleLowPass

with OnePoleLowPass("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
                    max_block_frames=2, channels=2, cutoff_hz=12000) as low_pass:
    for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
        low_pass.process(block)
        print([round(value, 6) for value in block])
```

```text
[0.732051, 0.0]
[0.196152, 0.0, 0.052559, 0.0]
```

El filtro usa las mismas reglas para búferes Float32 intercalados y escribibles y los mismos métodos process, reset y close que FixedDelay. Una frecuencia de corte o un tamaño de bloque inválido produce ValueError.

<a id="process-normalized-biquad-coefficients-from-python"></a>
#### Procesar coeficientes biquad normalizados desde Python

El ejemplo Biquad acepta cinco coeficientes normalizados en orden b0, b1, b2, a1 y a2. Usa el biquad C instalado y las mismas reglas de propiedad del flujo que los ejemplos de retardo y paso bajo.

```python
from array import array
from portable_dsp_biquad import Biquad

with Biquad("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
            max_block_frames=4, channels=1,
            coefficients=(0.25, 0.5, 0.25, -0.5, 0.25)) as biquad:
    for block in (array("f", [1, 0]), array("f", [0, 0, 0, 0])):
        biquad.process(block)
        print(list(block))
```

```text
[0.25, 0.625]
[0.5, 0.09375, -0.078125, -0.0625]
```

Un bloque con una muestra no finita o con un resultado fuera del rango finito de Float32 produce ArithmeticError. Un tamaño de bloque inválido produce ValueError. Ambos conservan el audio suministrado y el historial del filtro.

<a name="python-fir"></a>

<a id="filter-separate-channels-from-python"></a>

#### Filtrar canales separados desde Python

Las clases autónomas `OnePoleLowPass`, `Biquad` y `Fir` incorporan `supports_planar` y `process_planar(inputs, outputs=None)`. Pasa un búfer Float32 nativo, contiguo por canal, con el mismo número de fotogramas en todos. Omite `outputs` para actualizar la entrada. Cada canal conserva su historial al alternar con `process`.

```python
from array import array
from portable_dsp_fir import Fir

with Fir("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
         channels=2, coefficients=(.5, .25, -.125)) as fir:
    if fir.supports_planar:
        impulse = array("f", [1, -2])
        fir.process(impulse)
        left, right = array("f", [0, 0]), array("f", [0, 0])
        fir.process_planar((left, right))
        print(list(left), list(right))  # [0.25, -0.125] [-0.5, 0.25]
```

Con una biblioteca ABI 1 anterior, usa `process` con audio entrelazado si `supports_planar` es falso. En el biquad y el FIR, un enrutamiento inválido produce `ValueError` y un error numérico produce `ArithmeticError`. El paso bajo espera muestras finitas. [Pruebas con bibliotecas actuales y anteriores](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_planar_filters.py)

<a name="python-compressor"></a>

<a id="compress-a-stereo-buffer-from-python"></a>
#### Comprimir un búfer estéreo desde Python

El gestor de contexto Compressor usa la ABI de C instalada. Procesa in situ un búfer Float32 nativo intercalado y escribible, y libera el identificador al salir del contexto. Un fallo de bloque conserva el búfer y la envolvente.

```sh
python examples/c-api/portable_dsp_compressor.py ./c-abi-install/lib/libportable_dsp_c.so
```

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("./c-abi-install/lib/libportable_dsp_c.so",
                sample_rate_hz=48000, max_block_frames=2, channels=2, ratio=2) as compressor:
    frames = array("f", [4, -2, 0.5, -2])
    compressor.process(frames)
    print(list(frames))
```

El primer par pasa a (2, −1). El segundo pasa a aproximadamente (0.3535534, −1.4142135). Los ajustes o tamaños inválidos lanzan ValueError. Un búfer incompatible o de solo lectura lanza TypeError. Un fallo numérico lanza ArithmeticError. Si una biblioteca anterior de versión 1 carece de los símbolos, el cargador indica que falta la API del compresor.

[Cliente en Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_compressor.py) · [API de C y ajustes](#c-abi-compressor)

<a id="compress-separate-channels-from-python"></a>

##### Comprimir canales separados desde Python

Consulta `compressor.supports_planar` en la biblioteca cargada. `compressor.process_planar(inputs, outputs=None)` recibe un búfer Float32 nativo, contiguo por canal. Todos deben tener el mismo número de fotogramas. Omite `outputs` para actualizar la entrada. Al cambiar a `process` se conservan el detector y la envolvente de liberación.

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, ratio=2, release_frames=3) as compressor:
    if compressor.supports_planar:
        left, right = array("f", [4]), array("f", [-2])
        compressor.process_planar((left, right))
        print(list(left), list(right))  # [2.0] [-1.0]
```

El enrutamiento inválido produce `ValueError`. Una entrada no finita o una salida fuera del rango finito Float32 produce `ArithmeticError`. Ambos fallos conservan la salida y la envolvente. Las bibliotecas antiguas de la ABI 1 con compresor admiten `process` con audio entrelazado.

<a id="python-compressor-sidechain"></a>

<a id="duck-audio-with-a-separate-detector-from-python"></a>
##### Atenuar audio con un detector separado desde Python

Consulta `supports_sidechain` para `process_sidechain(samples, detector, detector_channels=1)` y `supports_sidechain_planar` para `process_sidechain_planar(inputs, detector, outputs=None)`. El detector mono o estéreo debe tener tantos cuadros como el programa.

```python
from array import array
from portable_dsp_compressor import Compressor

with Compressor("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=2,
                channels=2, ratio=2) as compressor:
    music = array("f", [0.5, -0.25, 0.5, -0.25])
    if compressor.supports_sidechain:
        compressor.process_sidechain(music, array("f", [0, -4]))
    else:
        compressor.process(music)
```

Usa búferes contiguos con formato Float32 nativo. Los búferes de detector escribibles se toman prestados sin modificar las muestras. Los de solo lectura se copian durante la llamada. Las salidas del programa deben ser escribibles y quedar separadas de la memoria prestada del detector. Ambas disposiciones comparten la envolvente del identificador. En bibliotecas anteriores, consulta las propiedades de disponibilidad para elegir la compresión ordinaria.

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --sidechain
```

Configura `max_events` al crear `Compressor` para reservar memoria de eventos. Pasa `CompressorCurveEvent(frame_offset, threshold_db, ratio)` a `process_sidechain_planar(..., events=...)`. Cada posición es relativa al bloque actual. `supports_sidechain_curve` indica si el objeto se preparó para recibir eventos. Si omites `max_events`, puedes usar el procesamiento planar de cadena lateral de una biblioteca anterior.

```sh
python examples/c-api/portable_dsp_compressor.py SHARED_LIBRARY --curve
```

<a name="python-sample-peak-limiter"></a>

<a id="limit-sample-peaks-from-standalone-python"></a>
#### Limitar picos de muestra desde Python independiente

Carga la biblioteca C de Portable DSP instalada y pasa muestras Float32 intercaladas y editables. Mantén la misma instancia entre bloques para conservar la recuperación y ciérrala con el gestor de contexto.

```python
from array import array
from portable_dsp_sample_peak_limiter import SamplePeakLimiter

with SamplePeakLimiter("./c-abi-install/lib/libportable_dsp_c.so",
                       sample_rate_hz=48000, max_block_frames=2, channels=2, release_frames=2) as limiter:
    stereo = array("f", [2, -4, 0.25, -0.5])
    limiter.process(stereo)
    print(list(stereo))
```

El primer par estéreo pasa a (0.5, −1). El segundo pasa aproximadamente a (0.136276, −0.272551). Un ajuste o una disposición inválida produce `ValueError`, un búfer incompatible produce `TypeError` y una entrada no finita produce `ArithmeticError` y conserva el bloque y la ganancia. Una biblioteca ABI 1 sin los símbolos del limitador produce `RuntimeError`. [Ejemplo Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter.py) · [SamplePeakLimiter](#sample-peak-limiter)

<a name="python-limiter-lookahead"></a>

<a id="use-lookahead-from-standalone-python"></a>
#### Usar anticipación desde Python autónomo

Ejecuta `python portable_dsp_sample_peak_limiter.py SHARED_LIBRARY --lookahead` en el directorio del ejemplo en C. Especifica un `lookahead_frames` positivo y un `max_history_bytes` explícito en `LookaheadSamplePeakLimiter`. Consulta `latency_frames`, pasa la entrada a `process(samples)` y recupera la cola con `drain(samples)` en búferes Float32 entrelazados y modificables. El retorno indica cuántos cuadros se escribieron. Una vez obtenida la cola, reinicia el limitador antes de procesar más entrada. El ejemplo informa dos cuadros de latencia y dos de cola. Las bibliotecas ABI 1 anteriores con los símbolos sin anticipación siguen admitiendo `SamplePeakLimiter`. [Código Python autónomo](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter.py)

<a id="process-and-drain-separate-limiter-channels-from-python"></a>

##### Procesar y extraer la cola del limitador por canales desde Python

Ambas clases de limitador en Python ofrecen `supports_planar` y `process_planar(inputs, outputs=None)`. Pasa un búfer Float32 nativo, contiguo por canal, todos con el mismo número de fotogramas. Omite `outputs` para actualizar los búferes de entrada. Los formatos por canal y entrelazado comparten la latencia y el estado de liberación.

```python
from array import array
from portable_dsp_sample_peak_limiter import LookaheadSamplePeakLimiter

with LookaheadSamplePeakLimiter("SHARED_LIBRARY", sample_rate_hz=48000, max_block_frames=3,
                                channels=2, lookahead_frames=2, max_history_bytes=1024) as limiter:
    if limiter.supports_planar and limiter.supports_planar_drain:
        left, right = array("f", [.5, .5, 4]), array("f", [.25, -.25, 2])
        limiter.process_planar((left, right))
        tail_left, tail_right = array("f", [0, 0]), array("f", [0, 0])
        written = limiter.drain_planar((tail_left, tail_right))
        print(list(tail_left[:written]), list(tail_right[:written]))
```

Con `LookaheadSamplePeakLimiter`, consulta `supports_planar_drain` antes de usar `drain_planar(outputs)`. Devuelve los fotogramas escritos y solo modifica esa cantidad de muestras por canal. Mantén separados los búferes de salida y sigue hasta que devuelva cero. `drain` y `drain_planar` continúan la misma cola. Reinicia el limitador antes de enviar entradas nuevas tras extraer algún fotograma. Las bibliotecas ABI 1 antiguas admiten `process` y, si ofrecen anticipación, `drain`.

<a id="run-a-standalone-stereo-filter-and-limiter-chain"></a>

##### Ejecutar una cadena estéreo de filtro y limitador en Python

El ejemplo aplica un paso bajo de un polo a 12 kHz y un limitador con dos fotogramas de anticipación a un clip estéreo de 48 kHz. Ambas etapas toman prestadas las mismas vistas de izquierda y derecha. Al terminar la entrada, recoge la cola pendiente y retira la latencia inicial. El resultado tiene el mismo número de fotogramas que la entrada, aunque sea más corta que la anticipación.

```sh
python examples/c-api/portable_dsp_planar_chain.py SHARED_LIBRARY --block-frames 3
```

El comando devuelve siete fotogramas por canal y un pico lineal de 1.0. Los bloques de 1, 2, 3, 5 y 8 fotogramas producen la misma salida Float32 con la biblioteca probada. La prueba compara ambos canales con un único render entrelazado usando los mismos ajustes. [Ejemplo autónomo de Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_planar_chain.py) · [Pruebas](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_planar_chain.py)

<a name="query-the-limiters-memory-budget-from-python"></a>

##### Consultar desde Python el presupuesto de anticipación

Llama a `max_lookahead_frames` antes de seleccionar los cuadros para `LookaheadSamplePeakLimiter`. Un resultado positivo es el máximo nativo en cuadros. Cero indica que el flujo o el presupuesto no permite anticipación. `None` indica que la biblioteca ABI 1 cargada carece de la consulta. La aplicación puede mantener sus ajustes de anticipación existentes en ese caso. Los enteros negativos o mayores que el `size_t` nativo provocan `ValueError`.

```python
from portable_dsp_sample_peak_limiter import max_lookahead_frames

maximum = max_lookahead_frames(
    "./c-abi-install/lib/libportable_dsp_c.so",
    sample_rate_hz=48000, max_block_frames=64, channels=2, max_history_bytes=256,
)
```

<a name="run-the-planar-chain-on-a-wav-file"></a>

##### Procesar un WAV con la cadena por canales

```bash
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --block-frames 1024
```

Usa `--low-shelf HZ DB` y `--high-shelf HZ DB` por separado o juntos. El orden es paso bajo → estantería de graves → estantería de agudos → limitador. La frecuencia central debe estar entre cero y la frecuencia de Nyquist del WAV de entrada, sin incluir los extremos. Python acepta diccionarios `low_shelf` y `high_shelf` con `centerHz` y `gainDb`. MCP admite los mismos objetos como `lowShelf` y `highShelf` según el procesamiento planar disponible en la biblioteca cargada. El informe registra los ajustes solicitados.

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

Añade `--preview` y omite el destino para medir la salida antes de escribir. La vista previa usa la misma compensación, redondeo y límite PCM que la escritura. Devuelve `outputPeakLinear` por canal, el número de fotogramas de salida y los ajustes. En Python se puede llamar a `preview_planar_chain_wav(library_path, source, **settings)`. La herramienta MCP de solo lectura `portable_dsp_wav_preview_planar_chain` acepta los mismos ajustes y devuelve el informe directamente. Usa `--describe-preview` para consultar su esquema.

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9
```

Para vincular la exportación a la vista previa, añade `--include-input-identities` a la vista previa y pasa el JSON guardado a `--expected-input-identities` al exportar. Se comprueban los bytes WAV, los ajustes de los filtros, el límite de pico, la anticipación y el presupuesto del historial. Se puede cambiar el tamaño de bloque. En Python, usa `include_input_identities=True` y `expected_input_identities`. Con MCP, solicita `includeInputIdentities: true` y pasa el objeto `inputIdentities` devuelto como `expectedInputIdentities` a la herramienta de exportación.

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --preview --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --include-input-identities > preview.json
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --low-shelf 450 6 --high-shelf 6000 -4 --ceiling-db -9 --expected-input-identities preview.json
```

El ejemplo lee PCM16 y PCM24 empaquetado en mono o estéreo. La frecuencia de corte es un cuarto de la frecuencia de muestreo. Define un techo de −120 a 0 dBFS con `--ceiling-db` o con el argumento de Python `ceiling_db`. El valor predeterminado es −6 dBFS. Al escribir se redondea el techo hacia abajo a una magnitud PCM entera para respetar el límite solicitado. Configura `--lookahead-frames` y `--max-history-bytes` en la CLI, `lookahead_frames` y `max_history_bytes` en Python, o `lookaheadFrames` y `maxHistoryBytes` mediante MCP. Los valores predeterminados son dos cuadros y 1.024 bytes. La compensación conserva la frecuencia de muestreo, los canales y el número de cuadros. El informe incluye `latencyFrames` si la anticipación es distinta del valor predeterminado. Si la consulta nativa está disponible, los errores de CLI y Python incluyen el máximo. El adaptador MCP devuelve `invalid_input`. Las bibliotecas antiguas comprueban el presupuesto al crear el limitador. Python 3.12 o posterior también lee PCM extensible de 24 bits en un contenedor de 32 con bits de relleno a cero y lo escribe como PCM24 empaquetado. El comando imprime un informe JSON y requiere una ruta de salida nueva.

El informe JSON incluye `outputPeakLinear` en el orden de los canales guardados. Cada valor es la mayor magnitud de las muestras escritas tras redondear y limitar, dividida por la escala completa del PCM. Un archivo vacío devuelve cero en cada canal.

El escritor WAV de Python prepara la salida en el directorio de destino y comprueba el número exacto de bytes PCM antes de añadir el relleno RIFF. Solo publica el WAV si la comprobación se supera. Si otro proceso ya ha creado el destino, conserva ese archivo.

Ejecuta `python examples/c-api/portable_dsp_planar_chain_wav.py --describe` para consultar los esquemas de entrada y resultado sin cargar una biblioteca. El [adaptador MCP local para WAV](#run-the-wav-delay-as-a-local-mcp-tool) enumera la cadena si la biblioteca permite el paso bajo por canales y la limitación anticipada con vaciado por canales. Usa nombres WAV del directorio configurado. La respuesta incluye el nuevo nombre y `audioResult.outputPeakLinear`.

```json
{"name":"portable_dsp_wav_planar_chain","arguments":{"source":"input.wav","destination":"filtered.wav","ceilingDb":-12}}
```

Para comparar el WAV antes y después del proceso, el cliente de ejemplo se conecta a un segundo servidor MCP local para inspeccionar los archivos. Mide la salida por ventanas y coteja el máximo de cada canal con el informe del procesador. `comparison` incluye el pico y el RMS de cada ventana antes y después. `inspectionPeakLinear` contiene los picos de salida medidos de forma independiente. El cliente informa de un error si los valores difieren.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio input.wav inspected.wav --planar-chain-ceiling-db -12 --lookahead-frames 6 --max-history-bytes 256 --frames-per-window 1024
```

El cliente consulta el límite de ventanas anunciado por el inspector y solicita rangos consecutivos para los WAV más largos. El resultado combinado `comparison.windows` conserva el tamaño solicitado y las posiciones absolutas de los cuadros, incluida la última ventana si es más corta.

Añade `--summary-only` para obtener `comparisonSummary` con el pico, el RMS y sus diferencias de todo el archivo antes y después del procesamiento. El cliente utiliza la herramienta de resumen si el inspector la anuncia. Los inspectores anteriores calculan los mismos totales en una sola ventana. Un archivo vacío devuelve cero por canal.

Pasa `--lookahead-frames` y `--max-history-bytes` junto con `--planar-chain-ceiling-db` para comparar el WAV generado con una anticipación concreta. La comparación permite ventanas y el modo `--summary-only`. Si la anticipación difiere del valor predeterminado, `audioResult.latencyFrames` indica los cuadros iniciales compensados.

Si se indica alguna de estas opciones, el cliente consulta el presupuesto del WAV antes de pedir al procesador que escriba un archivo. Si la anticipación supera el límite, la CLI informa del máximo. Si la biblioteca no puede consultar el límite, el procesador comprueba si puede preparar el limitador.

La comparación planar coteja la identidad, el tamaño y las marcas de tiempo del WAV de entrada antes y después de procesar e inspeccionar. Si cambian esos datos, el cliente termina sin devolver mediciones comparativas. Si detecta el cambio después de exportar, el WAV de salida ya está guardado.

<a name="check-the-wavs-lookahead-budget-before-rendering"></a>

##### Consultar el límite de anticipación antes de exportar el WAV

```sh
python examples/c-api/portable_dsp_planar_chain_wav.py /path/to/libportable_dsp_c.so input.wav --inspect-budget --max-history-bytes 256 --block-frames 1024
```

Usa el tamaño de bloque y el presupuesto de memoria que emplearás al exportar. El comando valida el WAV de entrada en bloques de tamaño acotado y devuelve en JSON el formato, el número de cuadros y `maxLookaheadFrames`. `0` indica que el presupuesto no admite ninguna anticipación positiva. `null` indica que la biblioteca cargada no ofrece la consulta nativa. El comando no recibe una ruta de salida ni crea archivos. En Python se puede usar `inspect_planar_chain_wav_budget(library_path, source, *, block_frames=4096, max_history_bytes=1024) -> dict` del módulo de ejemplo. La comprobación previa lee PCM sin procesar en bloques de tamaño acotado. Verifica que el contenido alcance el número de cuadros declarado y que los bits de relleno de PCM de 24 en 32 sean cero.

Para la misma comprobación por MCP local, llama a `portable_dsp_inspect_planar_wav_budget` con el nombre del WAV en el directorio de audio del servidor. La respuesta estructurada contiene los mismos campos que la CLI. El catálogo anuncia esta herramienta como de solo lectura junto al procesador planar.

```json
{"name":"portable_dsp_inspect_planar_wav_budget","arguments":{"source":"input.wav","maxHistoryBytes":256,"blockFrames":1024}}
```

<a name="python-sine-voice"></a>

<a id="render-the-instrument-from-standalone-python"></a>
#### Renderizar el instrumento desde Python autónomo

Ejecuta `python portable_dsp_sine_voice.py SHARED_LIBRARY` en el directorio de los ejemplos en C. `SineVoice` recibe un búfer intercalado Float32 modificable y una secuencia de `SineEvent`. Un `note-on` indica la posición, el ID sin signo, la frecuencia en Hz y la ganancia. Un `note-off` usa el mismo ID con frecuencia y ganancia cero. El gestor de contexto libera el identificador nativo.

El ejemplo configura dos canales y cuatro cuadros de ataque y liberación. Muestra ocho muestras del canal izquierdo. Las bibliotecas ABI 1 anteriores indican que el instrumento no está disponible si faltan sus símbolos. [Código Python autónomo](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice.py)

Pasa `SineEvent(frame, "note-choke", note_id)` para cortar el sonido en ese fotograma, incluso durante la liberación. El conjunto de voces puede reutilizar la voz en un evento posterior del mismo fotograma. Una biblioteca anterior a este evento produce `ValueError` al renderizar y conserva las muestras y el estado del instrumento.

Pasa `SineEvent(frame, "note-gain", note_id, linear_gain=.25)` para cambiar solo esa nota sostenida en el fotograma indicado, tanto en una voz como en un grupo. Las bibliotecas anteriores generan `ValueError` y conservan las muestras.

Pasa `SineEvent(frame, "note-frequency", note_id, frequency_hz=6000)` para cambiar la frecuencia de la nota sostenida, conservando fase y envolvente. Las bibliotecas anteriores generan `ValueError` y conservan las muestras.

<a name="c-abi-sine-voice-pool"></a>

<a id="use-the-voice-pool-from-c"></a>
#### Usar el conjunto de voces desde C

La biblioteca opcional C ABI 1 añade `portable_dsp_c_sine_voice_pool_create`, `render`, `reset` y `destroy`. Usa `portable_dsp_c_sine_voice_pool_settings` y los mismos eventos `portable_dsp_c_sine_event` que para una sola voz. El presupuesto incluye la conversión de eventos de C. Un bloque rechazado conserva tanto la salida intercalada como las notas activas. El ejemplo verifica dos notas simultáneas y una tercera tras finalizar una liberación. [Declaración de C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Asigna `PORTABLE_DSP_C_SINE_NOTE_CHOKE` a `portable_dsp_c_sine_event.kind` para cortar en ese fotograma la nota que coincide con su ID. Usa frecuencia y ganancia cero. El ejemplo de C también comprueba que se pueda reutilizar la voz en el mismo fotograma. Las bibliotecas ABI 1 anteriores devuelven `PORTABLE_DSP_C_INVALID_ARGUMENT` y conservan la salida.

Usa `PORTABLE_DSP_C_SINE_NOTE_GAIN` con frecuencia cero y `linear_gain` entre 0 y 1 para cambiar la amplitud de una nota sostenida en ese fotograma. El ejemplo C instalado comprueba 0.250 en el fotograma 1 y 0.125 en el 5 durante la fase de liberación. Las bibliotecas ABI 1 anteriores rechazan el evento y conservan la salida.

Usa `PORTABLE_DSP_C_SINE_NOTE_FREQUENCY` con ganancia cero y una frecuencia superior a cero e inferior a Nyquist. El ejemplo C cambia la frecuencia en el fotograma 1 y comprueba 0.5303301 en el 2. Las bibliotecas ABI 1 anteriores rechazan el evento y conservan la salida.

<a id="render-directly-into-separate-c-audio-channels"></a>
#### Renderizar en búferes de canal separados desde C

Un anfitrión con búferes Float32 separados para izquierda y derecha puede renderizar directamente en ellos. Pasa un búfer escribible de al menos `frames` muestras por canal preparado. Mantén separados los búferes, la tabla de punteros y los eventos. El instrumento conserva el estado de las notas entre bloques al cambiar entre salida entrelazada y salida por canales.

Usa `portable_dsp_c_sine_voice_render_planar` para una voz y la función de abajo para el conjunto. Los cargadores dinámicos pueden buscar `sine-voice-planar` o `sine-voice-pool-planar` en la lista de capacidades y usar un búfer auxiliar con el render entrelazado en las bibliotecas ABI 1 anteriores.

```c
#include <portable_dsp/c_api.h>

int32_t render_pool_stereo(portable_dsp_c_sine_voice_pool* pool,
                          float* left, float* right, size_t frames,
                          const portable_dsp_c_sine_event* events, size_t event_count) {
    float* outputs[] = {left, right};
    return portable_dsp_c_sine_voice_pool_render_planar(pool, outputs, frames, 2, events, event_count);
}
```

El consumidor en C comprueba dos notas que siguen sonando durante el cambio de disposición. También comprueba que el rechazo de un solapamiento o de un evento desconocido conserva la salida y el estado de las notas. [Consumidor en C](../../../../../sdk/portable-dsp/examples/c-api/main.c)

<a name="python-sine-voice-pool"></a>

<a id="use-multiple-voices-from-standalone-python"></a>
#### Usar varias voces desde Python independiente

`SineVoicePool` recibe audio Float32 intercalado y escribible y los mismos `SineEvent` que `SineVoice`. Define `max_voices`, `max_events` y `max_storage_bytes` al preparar el instrumento. Las bibliotecas ABI 1 anteriores que solo ofrecen voz única notifican que la API del conjunto de voces no está disponible.

```python
from array import array
from portable_dsp_sine_voice import SineEvent, SineVoicePool

samples = array("f", [0]) * 16
with SineVoicePool("libportable_dsp_c.so", sample_rate_hz=48000, max_block_frames=8,
                   channels=2, max_voices=2, max_events=2, max_storage_bytes=4096) as instrument:
    instrument.render(samples, (
        SineEvent(0, "note-on", 1, 440, .25),
        SineEvent(0, "note-on", 2, 660, .25),
    ))
```

<a name="sine-voice-program-wav"></a>

<a id="render-a-json-note-program-to-pcm16-wav"></a>
#### Renderizar un programa de notas JSON a WAV PCM16

Usa fotogramas de muestra enteros desde cero. `programVersion` identifica el contrato de ejemplo. Indica la frecuencia, canales, duración total, ataque, liberación y eventos en orden. Cada note-on contiene ID, frecuencia y ganancia lineal. El note-off usa el mismo ID. Incluye en la duración el espacio para la liberación.

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice.wav
```

El programa incluido genera 48.000 fotogramas estéreo a 48 kHz con cuatro eventos. Los dos tamaños de bloque probados produjeron el mismo WAV. El comando devuelve las dimensiones y la cantidad de eventos y publica el archivo después de completar el render. [Ejemplo de programa](../../../../../sdk/portable-dsp/examples/c-api/sine_voice_program.json)

Pasa la biblioteca instalada a `--describe` para descubrir si el programa JSON admite `{"frame": 3, "kind": "note-choke", "noteId": 7}`. El comando lee los ID de instrumento y evento de la ABI de C sin renderizar audio. Con una biblioteca ABI 1 anterior sin lista, ejecuta una prueba breve y aislada de audio. Usa la misma biblioteca al renderizar. `--describe-voice-pool LIBRARY` comprueba el conjunto de voces y `--describe-delay-send LIBRARY` comprueba la voz usada por el envío. Sin una biblioteca, los descriptores enumeran los eventos comunes de inicio y fin de nota.

Si la biblioteca admite ganancia por nota, el descriptor también muestra `{"frame": 1, "kind": "note-gain", "noteId": 7, "linearGain": 0.25}`. Insértalo entre el inicio y el final de la nota. El ejemplo produce valores PCM16 de 8192 en el fotograma 1 y de 4096 en el 5 durante la liberación.

Si la biblioteca admite afinación por nota, se muestra `{"frame": 1, "kind": "note-frequency", "noteId": 7, "frequencyHz": 6000}`. El evento ajusta la nota sostenida a una frecuencia absoluta inferior a Nyquist. El ejemplo produce 17378 en PCM16 en el fotograma 2.

PCM16 es el formato predeterminado para la voz individual, el envío a retardo y el conjunto polifónico. Usa `--sample-bits 24` en la CLI o `"sampleBits": 24` en MCP para escribir PCM24 empaquetado. El ajuste afecta al archivo de salida y conserva el programa de notas y los recuentos de fotogramas. El resultado incluye `sampleBits: 24`. A 48 kHz, una nota de 12 kHz con ganancia lineal 2⁻¹⁸ alcanza un pico de 32 pasos en PCM24. El WAV puede pasar directamente al retardo, FIR u otros procesadores PCM24.

<a name="render-sine-voice-pool-wav"></a>

<a id="render-overlapping-notes-to-pcm16-wav"></a>
#### Renderizar notas simultáneas en WAV PCM16

Usa `--voice-pool` para indicar el máximo de voces y el presupuesto de memoria nativa. El programa conserva las posiciones absolutas y los identificadores de nota. Cada nota tiene su propia liberación. Si falta capacidad incluso en un bloque posterior, el renderizado se rechaza. Solo se publica el WAV al terminar con éxito. [Programa de tres notas](../../../../../sdk/portable-dsp/examples/c-api/sine_chord_program.json)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-voice-pool
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_chord_program.json chord.wav --voice-pool 3 4096
```

La memoria nativa para eventos se dimensiona según el bloque con más eventos de nota. El límite de eventos del JSON completo sigue vigente. Un valor menor de `--block-frames` puede permitir procesar eventos dispersos con el mismo presupuesto de memoria. Los eventos del mismo fotograma permanecen juntos.

<a name="render-sine-delay-send-wav"></a>

<a id="write-the-voice-and-its-delayed-send-to-wav"></a>
#### Guardar la voz y el envío retardado en un WAV

Usa `--delay-send` con un retardo en cuadros completos y dos ganancias lineales de 0 a 1. El comando suma ambas rutas antes de convertir a PCM16. La duración coincide con `frames`, que debe incluir la liberación y la señal retardada que quieras conservar.

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py --describe-delay-send
python examples/c-api/portable_dsp_sine_voice_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  examples/c-api/sine_voice_program.json voice-send.wav --delay-send 1920 0.5 0.25
```

<a name="sine-voice-program-over-mcp"></a>

<a id="render-the-note-program-through-local-mcp"></a>
#### Renderizar el programa de notas mediante MCP local

En `portable_dsp_wav_sine_voice`, usa `destination` para indicar un nombre WAV sin usar en la carpeta de audio configurada y pasa el objeto JSON del ejemplo como `program`. El campo opcional `blockFrames` indica el tamaño de procesamiento. La herramienta aparece cuando la biblioteca C exporta la API del oscilador. El resultado incluye el nombre del archivo, `audioResult.outputFrames` y `audioResult.eventCount`. La prueba en Windows confirmó que la salida y la del comando directo eran idénticas byte a byte con distintos tamaños de bloque. [Ejemplo de programa](../../../../../sdk/portable-dsp/examples/c-api/sine_voice_program.json)

Al iniciarse, el adaptador lee la lista de capacidades de la ABI de C instalada. Con una biblioteca antigua sin lista, realiza las mismas pruebas aisladas de audio que la CLI. Los esquemas de voz, envío retardado y conjunto de voces anuncian `note-choke` si el instrumento correspondiente lo admite. Consulta `tools/list` antes de usar el evento. Con una biblioteca sin esta función, el servidor devuelve `invalid_request` y no crea un WAV.

Las tres herramientas de seno anuncian `note-gain` cuando sus instrumentos admiten ganancia por nota. Envía el fotograma, el ID y `linearGain` para obtener el archivo WAV y sus metadatos. Una biblioteca anterior devuelve `invalid_request` y deja el destino libre.

Las mismas herramientas anuncian `note-frequency` cuando sus instrumentos admiten afinación por nota. Envía ID, fotograma y `frequencyHz` absoluta. La prueba ajusta la frecuencia a 6 kHz en el fotograma 3 y comprueba −11585 en PCM16 en el 4.

<a name="render-sine-voice-pool-over-mcp"></a>

<a id="render-a-chord-through-local-mcp"></a>
#### Renderizar un acorde mediante MCP local

La herramienta `portable_dsp_wav_sine_voice_pool` recibe `program` como objeto, un nombre WAV sin usar en `destination`, `maxVoices` y `maxStorageBytes`. Aparece en la lista cuando la biblioteca C ofrece las funciones de varias voces. En Windows, el acorde de un segundo coincidió con el WAV del comando directo byte a byte.

<a name="mix-sine-delay-send-over-mcp"></a>

<a id="mix-a-delayed-send-through-local-mcp"></a>
#### Mezclar un envío retardado mediante MCP local

Selecciona `portable_dsp_wav_sine_delay_send` para generar y mezclar en una sola llamada. Indica el mismo objeto `program`, un nombre WAV sin usar en `destination`, `delayFrames`, `dryGain` y `sendGain`. El resultado devuelve el nombre, el número de cuadros y los tres ajustes de mezcla. En Windows, el WAV coincidió byte a byte con el del comando directo.

<a name="inspect-sine-voice-over-mcp"></a>

<a id="measure-the-rendered-note-program"></a>
#### Medir el programa renderizado

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  ./example-build/portable_dsp_wav_gain ./audio examples/c-api/sine_voice_program.json \
  measured-voice.wav --sine-program --frames-per-window 2400
```

El cliente pasa el nombre del WAV devuelto por el renderizador a un servidor local de inspección independiente. El informe JSON contiene picos, posiciones de pico y RMS por canal y ventana. En el ejemplo, el pico y el RMS son cero entre los fotogramas 21 600 y 23 999 y entre 45 600 y 47 999. Los dos tonos alcanzan un pico de 0,25.

![Pico y RMS medidos en el canal izquierdo en ventanas de 50 ms](../../../../../sdk/portable-dsp/examples/c-api/sine-mcp-measurement.svg)

Añade `--sample-bits 24` a `--sine-program` para renderizar e inspeccionar PCM24 empaquetado. Tanto `audioResult` como `inspection` devuelven `sampleBits: 24`. El inspector independiente midió una nota suave a 48 kHz con un pico de 32 pasos PCM24 y devolvió las posiciones de los picos y los valores RMS de las muestras PCM.

<a name="compress-pcm16-wav"></a>

<a id="write-a-compressed-pcm16-wav"></a>
#### Escribir un WAV PCM16 comprimido

Indica la biblioteca instalada y un destino sin usar. La herramienta lee PCM16 mono o estéreo por bloques y mantiene la envolvente entre bloques. Conserva la frecuencia de muestreo y el número de fotogramas. La salida se redondea al entero más cercano y se limita a los extremos de PCM16. El archivo aparece cuando todo el procesamiento termina correctamente.

```sh
python examples/c-api/portable_dsp_compressor_wav.py --describe
python examples/c-api/portable_dsp_compressor_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav compressed.wav --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3
```

El descriptor expone umbral, relación, codo, ataque, recuperación y ganancia de compensación en campos legibles por máquina. El resultado informa ajustes, canales, frecuencia y número de fotogramas. El ejemplo usa un detector de pico interno y no añade cola.

![Tres fotogramas PCM16 estéreo muestran la reducción durante la recuperación.](../../../../../sdk/portable-dsp/examples/c-api/compressor-wav.svg)

Con los ajustes del ejemplo, el primer par (16384, −8192) pasa a (11585, −5793). El siguiente par (4096, 2048) pasa a (3264, 1632) durante la recuperación de la envolvente. Los bloques de uno o varios fotogramas producen el mismo PCM. [Código del comando](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_compressor_wav.py)

La CLI y MCP aceptan también PCM24 empaquetado. Con Python 3.12 o posterior leen WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits y relleno inferior de ceros. Ambas entradas producen PCM24 empaquetado y conservan la frecuencia de muestreo y el número de fotogramas. El resultado incluye `sampleBits: 24` y añade `sourceContainerBits: 32` para la entrada extensible.

<a id="compress-wav-with-sidechain"></a>

<a id="duck-one-wav-with-another-wav-as-the-detector"></a>
#### Atenuar un WAV usando otro WAV como detector

Pasa un WAV detector mono o estéreo alineado con `--sidechain`. Los dos archivos deben tener la misma frecuencia de muestreo y el mismo número de cuadros. El compresor lee ambos por bloques coincidentes y usa el pico enlazado del detector. Se escribe el audio procesado del programa.

En un detector estéreo, cada trama usa la muestra de mayor valor absoluto entre los dos canales. La misma ganancia se aplica a ambos canales del programa. La prueba WAV cambia un pulso a escala completa del canal derecho al izquierdo y comprueba que la salida coincide con la de un detector mono con esos picos.

La prueba automatizada cambia el umbral y la relación en la misma trama en que cambia el canal del pico. Ambos detectores producen las mismas cuatro tramas y coinciden al repetir con bloques de una, dos y tres tramas.

Usa `--detector-gain-db=-6.020599913279624` con `--sidechain` para reducir a la mitad la amplitud antes de detectar el pico. En MCP se usa `detectorGainDb` en ambas herramientas de cadena lateral. El intervalo es de −120 a +24 dB, con 0 dB por defecto. La ganancia se aplica a muestras Float32 sin recorte PCM y conserva ambos WAV de entrada. El valor distinto de cero se guarda en `audioResult.detectorGainDb` para volver a renderizar. Omitir la ganancia inicial o elegir 0 dB aplica ganancia unitaria.

Cada evento de `curvePlan.events` requiere una `frame` absoluta y al menos uno de `thresholdDb`, `ratio` o `detectorGainDb`. Los valores indicados se aplican antes de procesar la trama. Los campos omitidos conservan su valor anterior o inicial. Por ejemplo, `{"frame":12000,"detectorGainDb":0}` restablece la ganancia unitaria del detector y conserva el umbral y la relación.

La captura de distribución conserva los WAV de ambos detectores, los informes con ajustes fijos y automatizados, y los registros de repetición nativa. Usa `portable_dsp_compare_sidechain_measurements.py --require-detector-handoff CAPTURA` para verificar las cuatro tramas y los archivos guardados.

Añade `--replay-handoff-library BIBLIOTECA` para volver a renderizar las cuatro combinaciones con los ajustes guardados en bloques de 1, 2 y 3 tramas. El resumen identifica por separado la biblioteca usada para repetir la prueba y la que generó cada captura.

Usa `--replay-library BIBLIOTECA` para renderizar todos los informes guardados. Se usan bloques de 1 y 2 tramas para los casos PCM16 cortos y de 257 y 4.096 para el caso PCM24 de 8.201 tramas. `--require-detector-gain` exige la atenuación y amplificación con bloques de 1 y 3 tramas. `--require-detector-gain-curve` exige la captura de cinco tramas que cambia, mantiene y vuelve a ganancia unitaria, comprobada con bloques de 1, 2 y 5 tramas. Añade `--require-sparse-detector-curve` para comprobar que la curva parcial genera el mismo WAV que la explícita. El informe parcial se vuelve a renderizar con bloques de 1 y 5 tramas. Añade `--require-split-detector-curve` para verificar el informe que conserva entradas separadas en una misma trama. Debe reproducir el WAV explícito con ambos tamaños de bloque. Una captura completa se vuelve a renderizar 29 veces. Consulta `freshReplayBlocks` para ver los tamaños de bloque usados por informe.

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --threshold-db=-18 --ratio 4 --release-frames 2400
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain
```

Las entradas pueden combinar PCM16, PCM24 empaquetado y, desde Python 3.12, PCM con 24 bits válidos en un contenedor de 32 bits. La salida conserva la frecuencia, los canales y los cuadros del programa y escribe PCM24 en tres bytes. El resultado indica los canales y la profundidad del detector. Se requiere la capacidad `compressor-sidechain`. Una discrepancia de reloj, una biblioteca incompatible o una entrada malformada impiden publicar la salida.

<a id="compress-wav-with-sidechain-curve"></a>
<a id="apply-a-sidechain-curve-to-a-wav"></a>

#### Aplicar una curva de cadena lateral a un WAV

Pasa `--curve-plan` con números de trama absolutos en orden ascendente. Distintos eventos pueden compartir una trama si actualizan controles diferentes. Por ejemplo, `{"frame":2,"thresholdDb":-18}` y `{"frame":2,"detectorGainDb":-6}` se aplican juntos antes de la trama 2. Se rechazan asignaciones repetidas al mismo control dentro de una trama. El descriptor indica la capacidad C ABI necesaria. `eventCount` cuenta las entradas antes de agruparlas.

Antes de renderizar, comprueba las entradas y la curva con `python portable_dsp_compressor_wav.py --check-sidechain-curve program.wav key.wav plan.json`. El comando funciona sin biblioteca DSP ni ruta de salida. La herramienta MCP `portable_dsp_wav_check_sidechain_curve` recibe `source`, `sidechain` y `curvePlan` y devuelve el mismo JSON. Ambas comprueban el PCM, la frecuencia y longitud sincronizadas, y los límites de la curva. El resultado incluye `eventCount`, `changeFrameCount` y las tramas del primer y último cambio.

Usa `--include-merged-events` en la CLI o `includeMergedEvents: true` en MCP para obtener `mergedCurvePlan`. Contiene un evento por trama modificada, conserva los valores en dB y deja sin rellenar los controles omitidos. Pásalo a `curvePlan` o guárdalo como JSON para `--curve-plan`.

Usa `--include-input-identities` en la CLI o `includeInputIdentities: true` en MCP para obtener el nombre, tamaño en bytes y SHA-256 de cada WAV. `curvePlanSha256` se calcula sobre los eventos originales en JSON UTF-8 compacto con claves ordenadas. El formato visual conserva el hash. Cambiar un WAV o el valor de un evento cambia el hash correspondiente.

Para renderizar las entradas comprobadas, guarda el objeto `inputIdentities` como JSON y pásalo con `--expected-input-identities`. En MCP, pásalo como `expectedInputIdentities` a `portable_dsp_wav_sidechain_curve`. Se rechaza una curva o un WAV diferente antes de renderizar. El escritor comprueba de nuevo las entradas antes de publicar el resultado. Si usas `mergedCurvePlan`, compruébalo primero para obtener su propia identidad.

Para la compresión de cadena lateral fija, ejecuta con Python `portable_dsp_compressor_wav.py --check-sidechain PROGRAM.wav DETECTOR.wav` o llama a `portable_dsp_wav_check_sidechain` en MCP con `source` y `sidechain`. Ambas operaciones comprueban el PCM, la frecuencia de muestreo y el número de fotogramas sin generar un WAV. Guarda `inputIdentities` para `--expected-input-identities` o pásalo como `expectedInputIdentities` a `portable_dsp_wav_sidechain_compressor`. Contiene solo `program` y `detector`, que también pueden venir de un informe de medición.

```json
{"events":[{"frame":2,"thresholdDb":-24,"ratio":6}]}
```

```sh
python examples/c-api/portable_dsp_compressor_wav.py SHARED_LIBRARY music.wav ducked.wav --sidechain key.wav --curve-plan plan.json --threshold-db=-18 --ratio 4
python examples/c-api/portable_dsp_compressor_wav.py --describe-sidechain-curve
```

<a name="compress-wav-over-mcp"></a>

<a id="compress-pcm16-wav-over-local-mcp"></a>
#### Comprimir WAV PCM16 mediante MCP local

El servidor PCM16 opcional enumera `portable_dsp_wav_compressor` cuando la biblioteca C instalada exporta la API del compresor. Inícialo con la biblioteca y un directorio de audio de confianza. El servidor usa el mismo procesador WAV que el ejemplo de línea de comandos.

```sh
python -B examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

Llama a `tools/list` para consultar unidades, límites y valores predeterminados. Con `dry.wav` en el directorio de audio, envía esta solicitud `tools/call`.

```json
{
  "name": "portable_dsp_wav_compressor",
  "arguments": {
    "source": "dry.wav",
    "destination": "compressed.wav",
    "thresholdDb": -12.041199826559248,
    "ratio": 2,
    "releaseFrames": 3
  }
}
```

`artifact.name` indica el nombre de salida. `audioResult` devuelve los ajustes aplicados, la frecuencia, los canales y la cantidad de fotogramas. La prueba compara todo el WAV con el resultado directo del CLI usando bloques de otro tamaño. Un nombre ocupado devuelve `output_open`. Una solicitud rechazada conserva los archivos existentes. [Prueba MCP](../../../../../sdk/portable-dsp/examples/c-api/test_portable_dsp_delay_wav_mcp.py)

Si la biblioteca admite detección externa, `tools/list` incluye `portable_dsp_wav_sidechain_compressor`. Con automatización también incluye `portable_dsp_wav_sidechain_curve`. Indica los nombres de los WAV de entrada y detección en la carpeta de audio configurada. Pasa los cambios directamente en `curvePlan` con fotogramas contados desde el inicio del WAV de entrada.

```json
{
  "name": "portable_dsp_wav_sidechain_curve",
  "arguments": {
    "source": "dry.wav",
    "sidechain": "key.wav",
    "destination": "ducked.wav",
    "thresholdDb": -18,
    "ratio": 4,
    "curvePlan": {"events": [{"frame": 2, "thresholdDb": -24, "ratio": 6}]}
  }
}
```

<a name="measure-wav-compression"></a>

<a id="measure-compression-with-a-second-mcp-connection"></a>
#### Medir la compresión con una segunda conexión MCP

El flujo ejecuta el compresor y pasa el nombre de origen y el nombre de salida al inspector WAV. El informe JSON incluye el pico y RMS de cada canal en ventanas alineadas. Ambas sesiones usan el mismo directorio de audio.

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio dry.wav compressed.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --release-frames 3 --frames-per-window 2
```

El informe de cadena lateral incluye `fileIdentities` para la entrada, el detector y la salida. Cada entrada contiene el nombre del WAV, el tamaño en bytes y el SHA-256 de todo el archivo. El cliente pasa las identidades de entrada al motor y vuelve a comprobar los tres archivos después de medir. El motor comprueba las sumas antes de procesar y comprueba los cambios antes de publicar el WAV. Si detecta un cambio, no se devuelve el informe.

Los informes automatizados también incluyen `curvePlanSha256`. La suma abarca los eventos ordenados de `sidechain.curvePlan` con claves JSON ordenadas y codificación UTF-8 compacta. Cambiar el formato del informe conserva la suma. El verificador la comprueba antes de repetir el renderizado. Los informes anteriores todavía se pueden verificar con sus WAV.

Usa `--require-curve-digest` con `portable_dsp_compare_sidechain_measurements.py` para exigir este campo en todos los informes automatizados de una captura. Las pruebas de distribución lo usan con las capturas nuevas.

Verifica un informe guardado y los tres WAV con la biblioteca estándar de Python. Pasa el directorio de los WAV como segundo argumento. La comprobación evalúa la identidad de los archivos byte por byte.

```sh
python examples/c-api/portable_dsp_wav_identity.py report.json ./audio
```

Añade `--verify-levels` para recalcular el pico, RMS y sus diferencias por ventana a partir de los WAV de entrada y salida. Admite PCM16, PCM24 empaquetado y PCM de 24 bits en 32 si el lector WAV de Python lo admite.

La misma comprobación verifica que la frecuencia de muestreo y el número de tramas del detector coincidan con los de la entrada, que la salida use la profundidad PCM esperada y que los metadatos del informe coincidan con los archivos.

Usa `--replay-library` para volver a renderizar con los ajustes y la curva guardados mediante una biblioteca Portable DSP instalada. Primero verifica los niveles y después compara byte por byte el WAV recreado en un directorio temporal.

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY
```

Repite `--replay-block-frames` para comprobar la misma salida guardada con varias longitudes de bloque. Un cambio en el límite del bloque debe aplicarse en la misma muestra.

```sh
python -S examples/c-api/portable_dsp_wav_identity.py report.json ./audio --replay-library LIBRARY \
  --replay-block-frames 257 --replay-block-frames 4096
```

La prueba de distribución WAV reproduce 8.201 tramas mono en ambos contenedores PCM24, en dos ventanas de 4.100 tramas y una trama final. El PCM24 empaquetado de salida debe coincidir byte por byte. El verificador debe rechazar un RMS modificado o la omisión de la última trama.

Para reproducir la medición, crea un directorio con una entrada estéreo de tres tramas y un detector mono. En la segunda trama, de índice 1, el pico y el RMS del canal izquierdo bajan de 0.5 a 0.0625.

```sh
python -S examples/c-api/portable_dsp_sidechain_fixture.py ./sidechain-fixture
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./sidechain-fixture program.wav ducked.wav \
  --threshold-db=-12.041199826559248 --ratio 2 --frames-per-window 1 \
  --sidechain detector.wav --curve-plan ./sidechain-fixture/curve.json > ./sidechain-fixture/report.json
python -S examples/c-api/portable_dsp_wav_identity.py ./sidechain-fixture/report.json ./sidechain-fixture
```

El CI de distribución del SDK vuelve a verificar los WAV y los guarda junto a `curve.json`, `fixed.json` y `automated.json` en los artefactos `portable-dsp-sidechain-measurement-*` de Linux, Windows y macOS.

El trabajo `portable-dsp-sidechain-comparison` lee los artefactos de las tres plataformas, recalcula el pico y RMS de cada trama directamente desde PCM16 y compara las muestras renderizadas entre plataformas. El mismo verificador funciona sin conexión con los directorios extraídos.

```sh
python -S examples/c-api/portable_dsp_compare_sidechain_measurements.py ./linux ./windows ./macos
```

Los artefactos actuales de CI también contienen `pcm24-automation/`. Usa `--require-pcm24-automation` para comparar los WAV de entrada, detección y salida de 8.201 tramas, la curva de seis eventos y las repeticiones con bloques de 257 y 4.096 tramas.

El registro `producer.json` incluye el commit de Git, la plataforma, la arquitectura y el SHA-256 de la biblioteca DSP instalada y del inspector WAV. La comparación de CI verifica que cada captura declare el commit del trabajo y que estén representados Linux, Windows y macOS.

Añade `--require-producer-library` con la ruta a `producer.json` para comprobar el tamaño y SHA-256 de la biblioteca antes de cargarla. La biblioteca se puede renombrar o mover.

El artefacto de CI incluye los tres resultados de repetición en `library-replays/`. La comparación coteja el hash de la biblioteca, las longitudes de bloque y la identidad del WAV de cada resultado con el registro de origen y la medición guardada.

```sh
python -S examples/c-api/portable_dsp_wav_identity.py ./capture/fixed.json ./capture \
  --replay-library LIBRARY --require-producer-library ./capture/producer.json
```

Para medir la cadena lateral, añade `--sidechain key.wav`. Añade `--curve-plan plan.json` para medir una curva definida por fotogramas. Usa `--frames-per-window 1` para ver la muestra exacta donde cambian el umbral y la relación. El informe incluye el nombre del detector, el plan enviado y los picos y el RMS antes y después del procesamiento.

La comparación cubre el mismo intervalo de fotogramas en ambos archivos. La exportación termina antes de la medición. Si falla la medición, el WAV exportado sigue disponible con el nombre indicado.

En el WAV de prueba, el pico de los dos primeros fotogramas del canal izquierdo baja de 1 a 0,5.

![Pico y RMS del canal izquierdo antes y después de comprimir](../../../../../sdk/portable-dsp/examples/c-api/compressor-mcp-measurement.svg)

<a name="limit-peak-in-pcm16-wav"></a>

<a id="limit-peaks-in-a-pcm16-wav"></a>
#### Limitar picos en un WAV PCM16

Pasa un WAV PCM16 mono o estéreo y un destino sin usar. El resultado conserva la frecuencia de muestreo y el número de fotogramas. `ceilingPcm16` devuelve el límite entero aplicado.

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --release-frames 3
```

A −1 dBFS el límite entero es 29 204. Un par a escala completa (32767, −32768) se convierte en (29204, −29204). El límite se aplica también tras redondear. A 0 dBFS se conservan los extremos de PCM16 y a −120 dBFS las muestras salen a cero. El archivo aparece tras procesarlo correctamente. [Código del limitador WAV](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

Ambos modos del limitador aceptan PCM24 empaquetado en CLI y MCP. Con Python 3.12 o posterior también admiten WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits y relleno inferior de ceros. Ambas entradas producen PCM24 empaquetado con la frecuencia de muestreo y el número de fotogramas originales. Para PCM24, el resultado indica `sampleBits: 24` y el techo entero en `ceilingPcm24`. La entrada extensible también indica `sourceContainerBits: 32`. A media escala el techo es 4.194.304. Si el techo cae entre dos valores enteros, su magnitud se redondea hacia abajo para que ninguna muestra lo supere.

<a name="limit-wav-lookahead"></a>

<a id="compensate-lookahead-in-a-pcm16-wav"></a>
#### Compensar la anticipación en un WAV PCM16

Con dos cuadros de anticipación, el procesador emite dos cuadros de silencio al principio. El comando los omite e incorpora los dos cuadros vaciados al final del archivo. Entrada y salida mantienen la frecuencia y el número de cuadros. `latencyFrames` indica el retraso compensado y `tailFrames` vale 0 porque la salida conserva su duración.

```sh
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py --describe-lookahead
python examples/c-api/portable_dsp_sample_peak_limiter_wav.py ./c-abi-install/lib/libportable_dsp_c.so \
  input.wav limited.wav --ceiling-db=-1 --lookahead-frames 2 --max-history-bytes 1024
```

Con un máximo de media escala y tres cuadros estéreo, todos los tamaños de bloque probados produjeron `(4096, −2048)`, `(2048, −2048)` y `(-16384, 8192)`. [Código del limitador WAV](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_sample_peak_limiter_wav.py)

<a name="limit-wav-over-mcp"></a>

<a id="limit-pcm16-sample-peaks-over-local-mcp"></a>
#### Limitar picos de muestra PCM16 mediante MCP local

Inicia el servidor PCM16 estándar con la biblioteca compartida instalada y el directorio de audio. Cuando exporta las funciones del limitador, `tools/list` devuelve `portable_dsp_wav_sample_peak_limiter`. Pasa nombres de archivo del directorio configurado.

```json
{
  "name": "portable_dsp_wav_sample_peak_limiter",
  "arguments": {
    "source": "dry.wav",
    "destination": "limited.wav",
    "ceilingDb": -1,
    "releaseFrames": 3
  }
}
```

El resultado incluye `artifact.name` y un `audioResult` con `ceilingPcm16`, los recuentos de fotogramas y los ajustes. Usa el mismo procesamiento que el CLI y conserva los archivos existentes.

<a name="limit-wav-lookahead-over-mcp"></a>

<a id="limit-a-wav-with-lookahead-over-local-mcp"></a>
#### Limitar un WAV con anticipación mediante MCP local

El servidor local PCM16 ofrece `portable_dsp_wav_sample_peak_limiter_lookahead` cuando la biblioteca admite la creación con anticipación, la consulta de latencia y el vaciado. La operación sin anticipación sigue disponible en las bibliotecas compatibles.

```json
{
  "name": "portable_dsp_wav_sample_peak_limiter_lookahead",
  "arguments": {
    "source": "dry.wav",
    "destination": "limited.wav",
    "ceilingDb": -1,
    "lookaheadFrames": 2,
    "maxHistoryBytes": 1024
  }
}
```

El resultado identifica el WAV en la carpeta de audio configurada. En `audioResult`, `latencyFrames` indica el retraso compensado, `sourceFrames` coincide con `outputFrames` y `tailFrames` vale 0. La prueba obtuvo el mismo WAV byte por byte desde MCP y la CLI. [Servidor MCP](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py)

<a id="apply-a-fixed-impulse-response-from-python"></a>
#### Aplica una respuesta al impulso fija desde Python

Fir carga la biblioteca compartida instalada, copia los coeficientes a un procesador preparado y aplica el kernel a búferes Float32 nativos y escribibles. El ejemplo usa el mismo procesador para ambos bloques.

```python
from array import array
from portable_dsp_fir import Fir

with Fir("./c-abi-install/lib/libportable_dsp_c.so", sample_rate_hz=48000,
         max_block_frames=2, channels=1, coefficients=(0.5, 0.25, -0.125)) as fir:
    impulse = array("f", [1])
    tail = array("f", [0, 0])
    fir.process(impulse)
    fir.process(tail)
    print([*impulse, *tail])
```

```text
[0.5, 0.25, -0.125]
```

Una biblioteca anterior con ABI versión 1 puede carecer de los símbolos FIR. En ese caso la construcción lanza RuntimeError. Un tamaño de bloque inválido lanza ValueError. Las entradas no finitas y las salidas fuera del rango finito Float32 producen ArithmeticError. Ambos fallos del bloque conservan las muestras y el historial.

<a name="fir-wav"></a>

<a id="apply-a-fixed-impulse-response-to-a-pcm16-wav"></a>
#### Aplica una respuesta al impulso fija a un WAV PCM16

Pasa un array JSON de coeficientes finitos en orden ascendente. La CLI lee WAV PCM16 mono o estéreo y escribe un archivo nuevo a la misma frecuencia. Usa la opción de cola para obtener la última respuesta. Una entrada no vacía gana una trama menos que el número de coeficientes. Una entrada vacía sigue vacía.

```sh
python -B examples/c-api/portable_dsp_fir_wav.py --describe
python -B examples/c-api/portable_dsp_fir_wav.py c-abi-install/lib/libportable_dsp_c.so \
  input.wav filtered.wav --coefficients-json '[0.5, 0.25, -0.125]' --include-tail
```

El descriptor expone los coeficientes, la opción de cola y los campos de resultado sin abrir un archivo ni cargar la biblioteca. Para una muestra mono PCM16 de 16384, la salida es 8192, 4096 y −2048. El JSON informa una trama de entrada, tres de salida, dos de cola y tres coeficientes.

La herramienta rechaza destinos ocupados. Si falla la decodificación o hay un error numérico, elimina la salida temporal y conserva la entrada.

La CLI y MCP también aceptan PCM24 empaquetado. Con Python 3.12 o posterior admiten WAVE_FORMAT_EXTENSIBLE con 24 bits válidos y relleno inferior de ceros en un contenedor de 32 bits. Ambas entradas producen PCM24 empaquetado con la cola FIR cuando se solicita. El resultado añade `sampleBits: 24` y, para la entrada extensible, `sourceContainerBits: 32`.

<a id="discover-and-apply-wav-fir-over-mcp"></a>
#### Descubre y aplica FIR a WAV mediante MCP

El adaptador PCM16 por stdio ofrece portable_dsp_wav_fir si la biblioteca instalada exporta las funciones FIR. El cliente consulta tools/list para obtener el esquema de coeficientes y cola y pasa nombres de archivos WAV del directorio de audio configurado.

```json
{
  "name": "portable_dsp_wav_fir",
  "arguments": {
    "source": "input.wav",
    "destination": "filtered.wav",
    "coefficients": [0.5, 0.25, -0.125],
    "includeTail": true
  }
}
```

La respuesta contiene el nombre del artefacto y los recuentos de tramas y coeficientes. Un error numérico devuelve processing_failed y no deja archivo de salida. Si falta FIR, la operación se omite de la lista.

<a name="fir-mcp-analysis"></a>

<a id="measure-the-original-range-and-the-fir-tail"></a>
#### Mide el intervalo original y la cola FIR

El cliente usa dos sesiones MCP. El procesador devuelve el nombre del nuevo WAV. La sesión de inspección compara pico y RMS en el intervalo original y mide aparte la cola añadida. Si no hay cola, tailInspection es null.

```sh
python -B examples/c-api/portable_dsp_delay_inspect_mcp.py \
  c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py \
  example-build/portable_dsp_wav_gain ./audio input.wav filtered.wav \
  --coefficients-json '[0.5, 0.25, -0.125]' --frames-per-window 2
```

Para una entrada mono PCM16 de 16384 seguido de cero, el WAV contiene 8192, 4096, −2048 y cero. Las medidas lineales están redondeadas a seis decimales.

```text
                 Frames    Peak       RMS
Input prefix       0–1     0.500000   0.353553
Output prefix      0–1     0.250000   0.197642
Output tail        2–3     0.062500   0.044194
```

<a id="delay-a-pcm16-wav-from-python"></a>
#### Aplicar un retardo a un WAV PCM16 desde Python

El ejemplo fuera de línea lee en bloques un WAV PCM16 mono o estéreo, aplica el retardo C instalado y escribe un nuevo WAV con la misma frecuencia de muestreo y el mismo número de canales. De forma predeterminada conserva el número de tramas. Usa --include-tail para añadir la cola de retardo a una fuente que contenga muestras.

```python
import struct
import wave

with open("delay-input.wav", "xb") as file, wave.open(file, "wb") as audio:
    audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    audio.writeframes(struct.pack("=6h", -32768, 32767, 16384, -1200, 1, -1))
```

```sh
python examples/c-api/portable_dsp_delay_wav.py ./c-abi-install/lib/libportable_dsp_c.so delay-input.wav delayed.wav --delay-frames 2 --block-frames 2
python examples/c-api/portable_dsp_delay_wav.py ./c-abi-install/lib/libportable_dsp_c.so delay-input.wav delayed-with-tail.wav --delay-frames 2 --block-frames 2 --include-tail
```

```text
Input              (-32768, 32767)  (16384, -1200)    (1, -1)
Same length        (0, 0)           (0, 0)            (-32768, 32767)
Tail included      (0, 0)           (0, 0)            (-32768, 32767)  (16384, -1200)  (1, -1)
```

El comando devuelve un informe JSON con recuentos de tramas después de crear la salida. Conserva los bytes de entrada y publica la salida una vez escrito el WAV completo. Rechaza un destino existente. La salida tiene una cabecera PCM estándar y omite los metadatos auxiliares.

La misma operación de CLI y MCP también acepta PCM24 empaquetado. Con Python 3.12 o posterior admite WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits y relleno inferior a cero. Ambas entradas de 24 bits producen PCM24 empaquetado e incluyen la cola cuando se solicita. El resultado añade `sampleBits: 24` y, para la entrada extensible, `sourceContainerBits: 32`. El PCM de 32 bits válidos queda fuera del perfil admitido.

<a id="discover-the-wav-delay-parameters"></a>
#### Consultar los parámetros del retardo WAV

Ejecuta --describe para consultar el descriptor JSON antes de seleccionar una biblioteca o abrir un WAV. El descriptor identifica la operación, la ABI requerida y el formato de audio aceptado. Incluye inputSchema para los parámetros y outputSchema para el informe de tramas tras una ejecución correcta.

```sh
python examples/c-api/portable_dsp_delay_wav.py --describe
```

delayFrames es un número entero positivo de tramas. Los valores predeterminados son 4096 para blockFrames y false para includeTail. La ruta de la biblioteca compartida se indica al iniciar el procesamiento y queda fuera del esquema de solicitud. Al cargar la biblioteca se comprueban la versión de ABI y las funciones de retardo.

<a id="run-the-wav-delay-as-a-local-mcp-tool"></a>
#### Ejecutar el retardo WAV como herramienta MCP local

El adaptador stdio opcional expone el mismo descriptor y procesamiento del retardo WAV. Instala las dependencias MCP fijadas en un entorno Python 3.12 y configura el cliente para iniciar el adaptador con la biblioteca compartida instalada y un directorio de audio existente que controles.

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
python examples/c-api/portable_dsp_delay_wav_mcp.py ./c-abi-install/lib/libportable_dsp_c.so ./audio
```

Coloca delay-input.wav en ese directorio. Solicita la herramienta con nombres de archivo relativos al directorio configurado. Usa nombres WAV simples y elige un destino nuevo.

```json
{"name":"portable_dsp_wav_delay","arguments":{"source":"delay-input.wav","destination":"delayed-with-tail.wav","delayFrames":2,"blockFrames":2,"includeTail":true}}
```

```json
{"artifact":{"name":"delayed-with-tail.wav","mediaType":"audio/wav"},"audioResult":{"sampleRateHz":48000,"channels":2,"sourceFrames":3,"outputFrames":5,"delayFrames":2,"tailFrames":2}}
```

Usa artifact.name para encontrar el WAV nuevo en el directorio configurado. El adaptador devuelve un error estructurado si el destino existe, el nombre es inválido o la entrada no se puede leer.

<a id="measure-the-peak-shift-after-a-delay"></a>
#### Medir el desplazamiento del pico tras un retardo

El ejemplo de cliente abre dos sesiones MCP locales. Renderiza el retardo con su cola y pasa artifact.name y audioResult.outputFrames a la herramienta de inspección WAV. Compila el ejecutable WAV independiente y coloca el anterior delay-input.wav en el directorio de audio compartido.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio delay-input.wav inspected-delay.wav --delay-frames 2
```

El informe incluye el recuento de tramas y la primera trama del pico en cada canal de ambos archivos. En el ejemplo, los picos originales están en la trama 0 y los retardados en la trama 2. Un archivo vacío o un canal silencioso tiene pico y diferencia null.

```json
{"sourcePeakFrames":[0,0],"outputPeakFrames":[2,2],"peakFrameDelta":[2,2]}
```

<a id="filter-a-float32-stream-with-a-one-pole-low-pass"></a>
## Filtrar un flujo Float32 con un filtro paso bajo de un polo

Usa OnePoleLowPass si la aplicación necesita un filtro paso bajo sencillo para un flujo de audio. Prepara una instancia con la frecuencia de muestreo, el máximo de tramas del bloque, el número de canales y la frecuencia de corte en hercios. Un corte mayor que cero y menor que la mitad de la frecuencia de muestreo fija la frecuencia cuyo nivel es aproximadamente −3 dB. La ganancia en continua es uno.

```cpp
#include <portable_dsp/one_pole_low_pass.hpp>

int main() {
    portable_dsp::OnePoleLowPass low_pass;
    if (!low_pass.prepare({48000, 2, 2}, 12000)) {
        return 1;
    }

    float block_a[]{1, 0};
    float block_b[]{0, 0, 0, 0};
    return low_pass.process(block_a, 1) && low_pass.process(block_b, 2) ? 0 : 1;
}
```

El ejemplo envía un impulso al canal izquierdo y silencio al derecho. El izquierdo decae en ambos bloques y el derecho independiente permanece en cero.

```text
Frame              0           1           2
Left output        0.732051    0.196152    0.052559
Right output       0           0           0
```

Conserva la instancia para bloques Float32 consecutivos. Usa process para muestras intercaladas o process_planar para búferes por canal. Con entradas y salidas planares separadas, una salida puede reutilizar exactamente su búfer de entrada. Otros solapamientos entre entrada y salida, o entre salidas, no son válidos.

Prepara y reinicia fuera de la devolución de llamada de audio. El procesamiento no asigna memoria y devuelve false si los argumentos del bloque no son válidos, antes de actualizar las muestras o el historial. Pasa muestras finitas y serializa las llamadas a una misma instancia.

<a id="change-the-low-pass-cutoff-while-processing-a-stream"></a>

### Cambiar el corte del filtro paso bajo durante el procesamiento

En un instrumento o efecto C++, divide el bloque en el punto del cambio. Entre llamadas de procesamiento, usa `OnePoleLowPass::set_cutoff(double cutoff_hz) noexcept` en la instancia preparada. Devuelve un booleano. El corte cambia en la siguiente trama y cada canal conserva su historial. La llamada no asigna memoria. El host elige el desplazamiento y serializa las llamadas.

El corte debe ser mayor que cero y menor que la mitad de la frecuencia de muestreo preparada. Una instancia sin preparar o un valor no válido devuelve `false` y conserva el estado. `reset()` borra el historial y conserva el corte. Usa `prepare()` para cambiar la configuración del flujo. El método pertenece a la API C++.

```sh
portable_dsp_planar_effect_chain --retune
```

El ejemplo procesa un impulso a 48 kHz. Usa un corte de 12 kHz en la primera trama y de 6 kHz desde la segunda, con decaimiento continuo. [Ejemplo C++](../../../../../sdk/portable-dsp/examples/standalone/filter_and_limit_stereo.cpp)

<a id="change-the-cutoff-through-c-and-python"></a>

#### Cambiar el corte desde C y Python

La capacidad opcional `low-pass-retune` amplía la ABI 1 de C. Un host dinámico puede consultar la capacidad y resolver `portable_dsp_c_low_pass_set_cutoff`. Llama a la función entre bloques. El nuevo corte se aplica en la siguiente trama y el filtro conserva el historial en ambos formatos. Un corte no válido o un manejador nulo devuelve `PORTABLE_DSP_C_INVALID_ARGUMENT`.

```c
int32_t portable_dsp_c_low_pass_set_cutoff(portable_dsp_c_low_pass* filter, double cutoff_hz);
```

En Python, comprueba `low_pass.supports_retune` antes de llamar a `low_pass.set_cutoff(6000)` entre bloques. Con una biblioteca anterior se usa el corte fijo de preparación. El ejemplo cambia de 12 kHz a 6 kHz tras la primera muestra y la siguiente muestra izquierda vale aproximadamente 0,346551.

```sh
python examples/c-api/portable_dsp_low_pass.py SHARED_LIBRARY --retune
```

[`portable_dsp_low_pass.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_low_pass.py)

<a id="change-the-low-pass-cutoff-at-a-wav-frame"></a>

#### Cambiar el corte del filtro paso bajo en una trama WAV

El ejemplo usa el corte inicial hasta la trama anterior a `--change-frame`. Desde la trama indicada, contada a partir de cero, usa `--target-cutoff-hz` y mantiene el historial del filtro. La trama del cambio debe estar dentro del WAV de origen. Si la entrada no es válida, no se publica el archivo de destino.

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --change-frame 24000 --target-cutoff-hz 6000
```

Usa `--describe-retune` para consultar los esquemas de solicitud y de resultado. El servidor MCP local anuncia `portable_dsp_wav_low_pass_retune` si la biblioteca ofrece `low-pass-retune`. La herramienta recibe `cutoffHz`, `changeFrame` y `targetCutoffHz`, y devuelve los valores utilizados junto a los metadatos WAV.

<a id="schedule-cutoff-changes-in-a-wav"></a>

#### Programar cambios de corte en un WAV

Pasa una matriz JSON de cambios con `--cutoff-plan`. Cada entrada indica una trama de origen numerada desde cero y un corte en hercios. Las tramas deben estar dentro de la entrada y en orden estrictamente creciente. El corte se aplica en su trama y conserva el historial del filtro. El ejemplo necesita un WAV de 48 kHz con al menos 48 001 tramas.

```json
[
  {"frame": 24000, "cutoffHz": 6000},
  {"frame": 48000, "cutoffHz": 3000}
]
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav output.wav --cutoff-hz 12000 --cutoff-plan changes.json
```

La herramienta MCP local `portable_dsp_wav_low_pass_plan` acepta la misma matriz en `changes`. Consulta el esquema con `--describe-plan`. Ambas interfaces devuelven los cambios aplicados con los metadatos del WAV.

Para guardar una selección, añade `--start-frame` y `--frame-count` al comando con `--cutoff-plan` o pasa `startFrame` y `frameCount` en MCP. Los cambios de frecuencia conservan sus posiciones de origen. El filtro procesa el audio anterior para que el extracto coincida con el renderizado completo en esos fotogramas. `sourceFrames` es la longitud de la entrada y `outputFrames` la del extracto.

La herramienta MCP de solo lectura `portable_dsp_wav_preview_low_pass_plan` mide el pico y el RMS lineales de cada canal antes y después del filtro. Acepta el mismo plan de corte y el mismo rango de fotogramas que la exportación. Usa `framesPerWindow` para medir hasta 256 ventanas e `includeClipping` para contar las muestras de salida recortadas. Aplica el mismo redondeo PCM que la exportación WAV y no crea archivos.

Ejecuta la CLI sin destino. Usa `--describe-preview` para consultar el esquema.

```sh
python examples/c-api/portable_dsp_low_pass_wav.py SHARED_LIBRARY input.wav --preview --cutoff-hz 12000 --cutoff-plan changes.json --start-frame 2400 --frame-count 2400 --frames-per-window 1200
```

Para comprobar una exportación, solicita `includeInputIdentities` en MCP o `--include-input-identities` en la CLI. Pasa el objeto `inputIdentities` a `expectedInputIdentities` en MCP, o guarda el objeto en JSON y pasa su ruta a `--expected-input-identities`. Se comparan el nombre y los bytes del WAV, el corte inicial y los cambios normalizados, y el rango efectivo de origen. Si hay diferencias, no se crea el archivo de destino.

Las vistas previas de los planes de corte y ganancia devuelven `sampleBits: 24` tanto para PCM24 empaquetado como para 24 bits válidos en un contenedor WAV de 32 bits. Este último añade `sourceContainerBits: 32`. En ambos casos, los niveles usan la escala de muestras de 24 bits.

Para verificar un extracto, ejecuta la comparación siguiente. Comprueba el PCM contra las mismas tramas de una exportación completa y vuelve a calcular los niveles de la vista previa a partir de las muestras WAV. El informe JSON incluye las medidas y los hashes de ambas exportaciones. Los WAV temporales se eliminan al terminar. Usa `--reference-library PATH` para generar el WAV completo con otra compilación de la biblioteca C ABI.

```sh
python examples/c-api/verify_low_pass_excerpt.py SHARED_LIBRARY input.wav changes.json --cutoff-hz 12000 --start-frame 2400 --frame-count 2400 --frames-per-window 1200 > comparison.json
```

Las comprobaciones de distribución del SDK guardan `source.wav`, `plan.json` y `comparison.json` para Linux, Windows y macOS. Puedes reproducir una carpeta descargada `portable-dsp-low-pass-excerpt-*` con una biblioteca instalada. Se verifican los hashes de ambos WAV y los valores de pico y RMS de cada ventana.

```sh
python examples/c-api/low_pass_excerpt_evidence.py replay SHARED_LIBRARY portable-dsp-low-pass-excerpt-linux
```

<a id="measure-a-cutoff-plan-and-plot-the-result"></a>

### Medir y dibujar el efecto del plan de cortes

Usa un WAV, el mismo plan JSON, la biblioteca compartida instalada y el ejecutable `portable_dsp_wav_gain` compilado. Las barras muestran el pico medido y las líneas horizontales el valor RMS de cada ventana. Los marcadores naranjas muestran los cortes en el panel procesado. El ejemplo admite WAV PCM16 y conserva el archivo de entrada.

[Ejemplo estéreo medido](../../../../../sdk/portable-dsp/examples/c-api/low-pass-plan-preview.svg). A 48 kHz, el tono de 200 Hz del canal 1 se mantiene cerca del nivel original. El tono de 8 kHz del canal 2 baja al cambiar el corte de 16 kHz a 3 kHz y luego a 1 kHz.

```sh
python examples/c-api/preview_low_pass_plan.py SHARED_LIBRARY WAV_INSPECTOR input.wav changes.json levels.svg --cutoff-hz 12000 --window-frames 1200
```

<a id="apply-a-frame-gain-plan-to-a-wav"></a>

### Aplicar un plan de ganancia por tramas a un WAV

Usa un objeto JSON con `initialGain` y `events` en orden estricto. Cada evento indica la trama de entrada `frame` desde cero, el objetivo `linearGain` y la duración `rampFrames`. Una rampa de duración cero aplica el valor en la trama del evento. Una rampa positiva avanza desde esa trama y alcanza el objetivo en su última trama. Un evento posterior puede interrumpirla.

```json
{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}
```

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY input.wav output.wav --gain-plan gain.json
```

En MCP, llama a `portable_dsp_wav_gain_plan` y pasa el mismo objeto JSON en `gainPlan`. La herramienta aparece si la biblioteca C instalada admite `gain-ramp`. Usa `--describe` en la CLI para consultar el esquema sin cargar la biblioteca.

```json
{"source":"input.wav","destination":"output.wav","gainPlan":{"initialGain":0.25,"events":[{"frame":2,"linearGain":0.5,"rampFrames":0},{"frame":3,"linearGain":1,"rampFrames":4}]}}
```

Antes de renderizar, llama a `portable_dsp_wav_check_gain_plan` con `source` y `gainPlan`, o ejecuta el comando indicado. Lee el PCM, valida el plan contra el WAV y devuelve sus dimensiones y `lastEventEndFrameExclusive`. Ese valor señala el fotograma siguiente al último cambio instantáneo o al final de la última rampa; vale cero si no hay eventos.

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --check input.wav --gain-plan gain.json
```

Para medir el efecto antes de guardar, llama a `portable_dsp_wav_preview_gain_plan` con `source` y `gainPlan`, o usa el comando siguiente. Ejecuta el plan nativo y devuelve el pico de muestra y el RMS por canal antes y después. Los valores de salida reflejan el mismo redondeo y recorte PCM que el escritor de WAV. No crea un archivo de salida.

```sh
python examples/c-api/portable_dsp_gain_plan_wav.py --preview SHARED_LIBRARY input.wav --gain-plan gain.json
```

Para un desglose temporal, añade `--frames-per-window 2400` o configura `framesPerWindow` en `2400` en MCP. A 48 kHz son ventanas de 50 ms. `windows` devuelve hasta 256 intervalos consecutivos desde el primer fotograma medido y el último puede ser más corto. El resultado también incluye los niveles de todo el archivo.

Para medir parte del WAV, pasa `--start-frame 48000 --frame-count 24000` o usa `startFrame: 48000` y `frameCount: 24000` en MCP. El informe abarca este intervalo y conserva la línea de tiempo original, de modo que una rampa anterior continúa dentro del intervalo. Las posiciones son fotogramas absolutos del WAV. Omite el recuento para medir hasta el final.

Para guardar el audio seleccionado, pasa el mismo intervalo al comando de renderizado o a `portable_dsp_wav_gain_plan`. El resultado indica la longitud completa de entrada en `sourceFrames` y la del extracto en `outputFrames`. `rejectClipping` se aplica a los fotogramas escritos en el WAV.

Añade `--include-input-identities` a la vista previa o activa `includeInputIdentities` en MCP. Guarda el objeto `inputIdentities` devuelto y pásalo al renderizado con `--expected-input-identities` o `expectedInputIdentities`. Se comprueban el SHA-256 del WAV y del plan, el inicio y la cantidad de fotogramas antes de procesar, y el archivo de entrada antes de publicar.

Añade `--include-clipping` o establece `includeClipping` en `true` en MCP para obtener `clippedSamples` por canal de salida, tanto para el archivo entero como para cada ventana. Se cuenta cada muestra cuyo valor redondeado se limita al intervalo PCM con signo. Una muestra cuyo valor ya está en uno de los extremos queda fuera del recuento.

Para exigirlo al guardar, añade `--reject-clipping` al renderizado de la CLI o establece `rejectClipping` en `true` en `portable_dsp_wav_gain_plan`. Una muestra que deba limitarse interrumpe el renderizado antes de publicar la salida. MCP devuelve `clipping_detected`.

La herramienta independiente conserva la longitud y la profundidad PCM16 o PCM24. Si el plan incluye `sampleRateHz`, `channels` o `frames`, deben coincidir con la entrada. Un evento o una rampa final que salgan del intervalo impiden crear el WAV. Los datos de procedencia de un plan derivado de la partitura pueden acompañar los ajustes de DSP.

<a id="listen-to-and-measure-a-gain-plan"></a>

#### Escuchar y medir un plan de ganancia

En este acorde estéreo de un segundo la ganancia empieza en 0,25, cambia a 0,75 en la trama 7200 y desciende desde la trama 19200 hasta alcanzar 0,125 en la 33599. En la trama 34200 cambia a 0,5. Los dos WAV contienen 48 000 tramas a 48 kHz. Las barras muestran el pico medido y las líneas horizontales el valor RMS de cada ventana de 2400 tramas.

[Escuchar antes](../../../../../sdk/portable-dsp/examples/c-api/gain-before.wav) · [Escuchar después](../../../../../sdk/portable-dsp/examples/c-api/gain-after.wav) · [Abrir el plan de ganancia](../../../../../sdk/portable-dsp/examples/c-api/gain_preview_plan.json)

![Mediciones de pico y RMS antes y después del plan de ganancia](../../../../../sdk/portable-dsp/examples/c-api/gain-plan-preview.svg)

```sh
python examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY examples/c-api/sine_chord_program.json gain-before.wav --voice-pool 3 4096
python examples/c-api/portable_dsp_gain_plan_wav.py SHARED_LIBRARY gain-before.wav gain-after.wav --gain-plan examples/c-api/gain_preview_plan.json
python examples/c-api/preview_gain_plan.py SHARED_LIBRARY WAV_INSPECTOR gain-before.wav examples/c-api/gain_preview_plan.json gain-levels.svg --window-frames 2400
```

<a id="apply-a-low-pass-to-a-pcm16-wav"></a>
<a id="apply-a-low-pass-to-a-pcm16-or-pcm24-wav"></a>
#### Aplicar un paso bajo a un WAV PCM16 o PCM24

Los filtros pasabajos y pasaaltos aceptan PCM16 y PCM24 empaquetado, en mono o estéreo. Por defecto se exportan todos los fotogramas.

```python
import struct
import wave

with open("filter-input.wav", "xb") as file, wave.open(file, "wb") as audio:
    audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    audio.writeframes(struct.pack("=6h", 32767, 0, 0, 0, -32768, 0))
```

```sh
python examples/c-api/portable_dsp_low_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so filter-input.wav filtered.wav --cutoff-hz 12000 --block-frames 2
```

```text
Frame              0           1          2
Left input         32767           0     -32768
Left output        23987        6427     -22266
Right output           0           0          0
```

Los valores se redondean al entero más próximo en la profundidad original y los empates se alejan de cero. El resultado PCM24 incluye `sampleBits: 24`. Elige un destino sin usar.

Para exportar un intervalo con una frecuencia de corte fija, usa `--start-frame` y `--frame-count` con cualquiera de los dos filtros. En Python, usa `start_frame` y `frame_count`. En MCP local, usa `startFrame` y `frameCount`. El filtro procesa el audio anterior al intervalo para que coincida con el recorte del renderizado completo. Un intervalo fuera de los límites no genera un archivo. Las pruebas en Windows cubren PCM24 empaquetado y PCM24 en un contenedor de 32 bits.

<a id="measure-a-fixed-filter-before-export"></a>
##### Medir un filtro fijo antes de exportar

Usa la fuente, el corte y el intervalo previstos. En lugar de indicar un archivo de salida, añade `--preview`. Las ventanas de medición usan posiciones de la fuente. `--include-clipping` informa de cuántas muestras por canal se recortarían al escribir el PCM.

```sh
python examples/c-api/portable_dsp_high_pass_wav.py ./c-abi-install/lib/libportable_dsp_c.so vocals.wav --cutoff-hz 80 --preview --start-frame 48000 --frame-count 48000 --frames-per-window 12000 --include-clipping
```

`--describe-fixed-preview` muestra el contrato JSON. En Python, usa `preview_low_pass_wav` o `preview_high_pass_wav`. En MCP local, usa `portable_dsp_wav_preview_low_pass` o `portable_dsp_wav_preview_high_pass`. Devuelven el pico y RMS por canal del PCM de entrada y de la salida cuantizada. Si el corte cambia durante el filtrado pasabajos, usa `--cutoff-plan` con `--preview` y consulta el contrato con `--describe-preview`.

Para rechazar una exportación que recortaría muestras, usa `--reject-clipping`. En Python se usa `reject_clipping=True` y en MCP local, `rejectClipping: true`. Se aplica a los filtros pasabajos y pasaaltos, incluido el plan de corte del filtro pasabajos. La comprobación abarca las muestras que se escriben. Las muestras fuera del intervalo aún contribuyen al estado del filtro. Por defecto, el escritor limita las muestras al intervalo representable en PCM.

Usa `--include-clipping` al exportar para añadir `clippedSamples` al resultado JSON. En Python se usa `include_clipping=True` y en MCP local, `includeClipping: true`. Cada valor cuenta las muestras de un canal de salida limitadas al rango PCM después del redondeo. Si se activan ambas opciones y la exportación termina correctamente, todos los recuentos son cero.

Añade `--include-input-identities` a la vista previa para recibir el nombre y SHA-256 del WAV, el filtro, la frecuencia de corte y el intervalo resuelto. Guarda el objeto `inputIdentities` en un archivo JSON y pásalo con `--expected-input-identities` al exportar. En Python se usan `include_input_identities` y `expected_input_identities`. En MCP local se usan `includeInputIdentities` y `expectedInputIdentities`. Si los valores difieren o cambia el WAV durante el procesamiento, la salida no se publica. La identidad comprende el archivo de entrada y los ajustes del filtro. La compilación de la biblioteca nativa queda fuera de la comprobación.

Guarda el JSON completo de la vista previa, incluido `inputIdentities`, para comprobar el resultado en otro proceso. `verify_fixed_filter_preview.py` vuelve a calcular el pico y RMS de ambos WAV para el intervalo medido y cada ventana. `--replay-library` vuelve a renderizar con la biblioteca C de Portable DSP indicada y comprueba los bytes exactos del WAV. La repetición distingue audios con el mismo pico y RMS, como una inversión de polaridad.

```sh
python examples/c-api/verify_fixed_filter_preview.py vocals.wav filtered.wav preview.json
```

Los ejemplos WAV de Python que usan la ABI de C rechazan entradas cuya longitud de audio declarada termina dentro de una trama. PCM16 estéreo requiere cuatro bytes por trama, por lo que se rechaza un bloque de datos que declara seis bytes antes de procesarlo. Se conserva la entrada y no se publica ninguna salida. La cabecera también debe declarar la tasa de bytes y el tamaño de trama correctos. En PCM16 extensible y PCM24 empaquetado todos los bits del contenedor deben ser válidos. La entrada 24-in-32 admite 24 bits válidos en un contenedor de 32 bits.

<a id="discover-and-apply-the-wav-low-pass-over-mcp"></a>
#### Descubrir y aplicar el filtro paso bajo por MCP

Usa `--describe` para leer los esquemas sin abrir un WAV. `cutoffHz` es obligatorio y debe ser menor que la mitad de la frecuencia de muestreo.

```sh
python examples/c-api/portable_dsp_low_pass_wav.py --describe
```

Usa el mismo servidor MCP local que en el ejemplo de retardo. Enumera portable_dsp_wav_low_pass cuando la biblioteca configurada incluye las funciones C del filtro. Una biblioteca con retardo sigue ofreciendo portable_dsp_wav_delay.

```json
{"name":"portable_dsp_wav_low_pass","arguments":{"source":"filter-input.wav","destination":"filtered.wav","cutoffHz":12000,"blockFrames":2}}
```

Coloca el WAV del ejemplo en el directorio de audio del servidor. El resultado indica el nombre del archivo de salida y sus recuentos de tramas.

<a id="measure-peak-and-rms-changes-after-a-low-pass"></a>
#### Medir los cambios de pico y RMS tras el filtro paso bajo

Usa el cliente MCP de dos sesiones con --cutoff-hz para filtrar y comparar el mismo intervalo de tramas en ambos archivos. Pasa el nombre del WAV generado a la herramienta existente de picos y RMS y aplica el tamaño de ventana solicitado.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py ./c-abi-install/lib/libportable_dsp_c.so examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio filter-input.wav measured-filter.wav --cutoff-hz 12000 --frames-per-window 2
```

El ejemplo devuelve el artefacto renderizado y un objeto de comparación. Las siguientes mediciones del canal izquierdo están redondeadas a seis decimales. El canal derecho permanece en silencio.

```text
File frames    Peak before    Peak after    RMS before    RMS after
0–1            0.999969       0.732025      0.707085      0.535878
2              1.000000       0.679504      1.000000      0.679504
```

<a id="apply-a-normalized-biquad-to-a-float32-stream"></a>
## Aplicar un biquad normalizado a un flujo Float32

Usa Biquad cuando tu aplicación tiene cinco coeficientes normalizados y necesita un filtro de segundo orden. Pasa b0, b1, b2, a1 y a2 en ese orden y considera a0 igual a uno. El filtro resta los dos términos de realimentación e inicia cada canal con el historial a cero.

Los polos del denominador deben estar estrictamente dentro del círculo unitario. Por ejemplo, a1 = 1 y a2 = 1e-16 son válidos. Con a1 = 1 y a2 = 0, el polo en −1 hace fallar la preparación.

```cpp
#include <portable_dsp/biquad.hpp>

int main() {
    portable_dsp::Biquad filter;
    if (!filter.prepare({48000, 4, 1}, {0.25, 0.5, 0.25, -0.5, 0.25})) {
        return 1;
    }
    float first[]{1, 0};
    float next[]{0, 0, 0, 0};
    return filter.process(first, 2) && filter.process(next, 4) ? 0 : 1;
}
```

```text
Frame            0       1       2       3         4          5
Input            1       0       0       0         0          0
Output           0.25    0.625   0.5     0.09375  -0.078125  -0.0625
```

La preparación comprueba que todos los coeficientes sean finitos y que el denominador sea estable. Asigna el historial y el búfer de trabajo fuera de la devolución de llamada de audio. La recurrencia conserva el historial en binary64 y escribe las muestras Float32 tras validar un bloque completo. Una entrada no finita o un resultado fuera del rango finito de Float32 rechaza el bloque y conserva las muestras y el historial guardado.

La misma instancia admite búferes de audio intercalados y planares. Consérvala para los bloques consecutivos y llama a reset fuera de la devolución de llamada de audio para reiniciar el historial a cero.

<a name="standalone-fir"></a>

<a id="apply-a-fixed-impulse-response-in-a-c-application"></a>
## Aplica una respuesta fija al impulso desde C++

Usa Fir para aplicar una respuesta al impulso medida o diseñada a audio Float32. Pasa un kernel finito en orden ascendente de retardo. La preparación copia el kernel y reserva el historial y los búferes temporales de cada canal. El kernel es común y los historiales son independientes.

![Un impulso unitario produce 0.5, 0.25 y −0.125 en tramas consecutivas.](../../../../images/workshop/es/inline-fir-impulse.svg)

```cpp
#include <portable_dsp/fir.hpp>
#include <array>

int main() {
    const std::array<double, 3> kernel{0.5, 0.25, -0.125};
    std::array<float, 3> impulse{1, 0, 0};
    portable_dsp::Fir fir;
    if (!fir.prepare({48000, impulse.size(), 1}, kernel.data(), kernel.size()) ||
        !fir.process(impulse.data(), impulse.size())) {
        return 1;
    }
    return impulse == std::array<float, 3>{0.5f, 0.25f, -0.125f} ? 0 : 1;
}
```

La aplicación añade silencio para reproducir la respuesta después de la última muestra. Puede pasar bloques entrelazados o planares al mismo flujo. Un bloque rechazado conserva sus muestras y el historial. La acumulación se realiza en binary64 en orden ascendente. El tiempo de cálculo crece con el número de coeficientes y canales.

[Ejemplo con la biblioteca instalada](../../../../../sdk/portable-dsp/examples/standalone/main.cpp)

<a name="stereo-compression"></a>

<a id="compress-stereo-audio-in-a-standalone-c-application"></a>
## Comprimir audio estéreo en una aplicación C++ independiente

Enlaza PortableDSP::portable_dsp e incluye portable_dsp/compressor.hpp. El ejemplo estéreo independiente usa dos fotogramas Float32 y detecta picos en la propia entrada de audio. Con un umbral de 0 dBFS y una relación 2:1, la entrada (4, −2) pasa a (2, −1).

![La mayor amplitud de entrada determina una ganancia común para ambos canales.](../../../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

CompressorSettings usa threshold_db y makeup_db entre −120 y 24 dB, ratio entre 1 y 1000, knee_db entre 0 y 48 dB, y attack_frames y release_frames entre 0 y 16777216. Los tiempos se cuentan en fotogramas a la frecuencia indicada en prepare. Un tiempo de cero actualiza la envolvente de inmediato.

Ejecuta prepare fuera de la función de audio. El procesamiento admite búferes Float32 intercalados o separados por canal sin asignar memoria. La envolvente se conserva entre llamadas. reset limpia la envolvente. Si falla un bloque, se conservan la salida y la envolvente. El ejemplo de C++ usa ajustes fijos y su propia entrada como detector.

Ejecuta portable_dsp_stereo_compressor desde la compilación del ejemplo que usa la biblioteca instalada. [Código del ejemplo](../../../../../sdk/portable-dsp/examples/standalone/compress_stereo.cpp) · [Cabecera pública](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

<a id="standalone-sidechain"></a>

<a id="duck-program-audio-from-a-separate-sidechain"></a>
### Atenuar el programa con una entrada de cadena lateral

La voz o el bombo pueden atenuar la música sin mezclarse con ella. Entrega un detector Float32 mono o estéreo a la frecuencia del programa. Su pico absoluto por cuadro controla una ganancia común a todos los canales.

```mermaid
flowchart LR
    Program["Música"] --> Apply["Aplicar ganancia a la música"]
    Key["Voz o bombo"] --> Detector["Pico enlazado y ganancia"] --> Apply
    Apply --> Out["Música atenuada"]
```

```cpp
bool process_sidechain(float* interleaved, std::size_t frames,
                       const float* detector, std::size_t detector_channels) noexcept;
```

Prepara el compresor para el número de canales del programa y el tamaño máximo de bloque. Usa búferes separados con el mismo número de cuadros, cada uno intercalado con su número de canales. El detector es de solo lectura. El estado de ataque y relajación se conserva entre bloques y al alternar entre el detector interno y el externo. Un bloque inválido conserva el audio y la envolvente. El procesamiento no reserva memoria después de la preparación.

Compila y ejecuta el ejemplo `portable_dsp_sidechain` con la biblioteca instalada. Con relación 2:1 y umbral cercano a −12,04 dBFS, el pulso mono reduce un cuadro estéreo de (0,5, −0,25) a (0,25, −0,125). Esta vista previa ofrece la cadena lateral desde C++ independiente. [C++](../../../../../sdk/portable-dsp/examples/standalone/duck_stereo.cpp) · [API](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

<a id="standalone-planar-sidechain"></a>

<a id="use-channel-separated-sidechain-buffers"></a>
#### Usar búferes de cadena lateral por canal

Si el host entrega un búfer por canal, pasa los planos de entrada y salida del programa y los planos del detector mono o estéreo. Usa el mismo número de cuadros en todos los planos.

```cpp
bool process_sidechain_planar(const float* const* inputs, float* const* outputs,
                              std::size_t frames, std::size_t channels,
                              const float* const* detector, std::size_t detector_channels) noexcept;
```

Cada salida del programa puede reutilizar la entrada de su canal o usar un búfer separado. Mantén los planos del detector separados de todas las salidas, también en el procesamiento in situ. El detector puede compartir una entrada de solo lectura si las salidas son independientes. Las llamadas intercaladas y planares pueden compartir el mismo compresor preparado y su envolvente.

Ejecuta el ejemplo instalado con `portable_dsp_sidechain --planar`. La salida izquierda usa un búfer propio y la derecha modifica su entrada. La atenuación coincide con la del ejemplo intercalado.

<a name="standalone-hard-clip"></a>

<a id="hard-clip-a-wet-signal"></a>
### Recortar la señal procesada

`process_hard_clip` multiplica la señal procesada por `drive`, la limita a ±`ceiling` y la mezcla con las muestras originales según `mix`. Los intervalos son 0–64 para drive, mayor que 0 hasta 16 para ceiling y 0–1 para mix. Al mezclar la señal original, la salida puede superar el límite de la señal procesada. El ejemplo C++ instalado usa drive 2, ceiling 0,5 y mix 0,5. Una entrada de ±1 da ±0,75 y ±0,25 da ±0,375. Las API intercalada y planar rechazan las muestras no finitas antes de modificar el bloque. [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/hard_clip.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/clip_stereo.cpp)

En C, llama a `portable_dsp_c_process_hard_clip` con el número de muestras Float32, drive, ceiling y mix. `PORTABLE_DSP_C_INVALID_ARGUMENT` indica parámetros no válidos o muestras no finitas. La función es una incorporación al ABI 1. Vincula los nuevos clientes con una biblioteca construida con esta declaración. [C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

En Python, pasa un búfer Float32 contiguo y escribible a `HardClip(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)`. Una biblioteca anterior a la función opcional de C genera `RuntimeError` al crear el efecto. El ejemplo imprime los mismos tres pares estéreo que el ejemplo C++ instalado. [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_hard_clip.py)

<a name="standalone-hard-clip-wav"></a>

La CLI lee un WAV PCM16 mono o estéreo, ejecuta el efecto C instalado y escribe un nuevo WAV de la misma duración. `--describe` muestra los esquemas de entrada y salida. Con un techo de 0,5 y mezcla a la mitad, una entrada estéreo a escala completa da valores PCM de ±24 576. [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_hard_clip_wav.py)

```sh
python examples/c-api/portable_dsp_hard_clip_wav.py --describe
python examples/c-api/portable_dsp_hard_clip_wav.py /path/to/libportable_dsp_c.so input.wav clipped.wav --drive 2 --ceiling 0.5 --mix 0.5
```

Ambos efectos de saturación aceptan PCM24 empaquetado mono o estéreo en la CLI y MCP. Con Python 3.12 o posterior admiten WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits y relleno inferior de ceros. Ambas entradas producen PCM24 empaquetado con el número de fotogramas original. El resultado incluye `sampleBits: 24` y añade `sourceContainerBits: 32` para la entrada extensible.

<a name="standalone-hard-clip-over-mcp"></a>

El adaptador MCP local anuncia `portable_dsp_wav_hard_clip` cuando la biblioteca instalada exporta el efecto. Usa nombres de archivo del directorio de audio configurado. La herramienta devuelve el nuevo nombre, las duraciones en fotogramas de entrada y salida y los valores aplicados de drive, ceiling y mix.

```json
{"name":"portable_dsp_wav_hard_clip","arguments":{"source":"input.wav","destination":"clipped.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-hard-clip"></a>

La aplicación puede enviar el resultado al inspector WAV independiente para comparar pico y RMS en ventanas alineadas. En los dos primeros fotogramas de la prueba estéreo, el pico izquierdo bajó de 1,0 a 0,75 y el RMS de aproximadamente 0,79057 a 0,63738. Una entrada de tres fotogramas da una ventana completa y una final de un fotograma.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav clipped.wav --hard-clip 2 0.5 0.5 --frames-per-window 2
```

<a name="standalone-tanh-saturation"></a>

<a id="apply-tanh-saturation"></a>
### Aplicar saturación tanh

`process_tanh_saturation` multiplica la entrada por `drive`, calcula `ceiling * tanh(driven / ceiling)` y mezcla la salida con la señal original según `mix`. Los controles usan los mismos intervalos que el recorte duro. Con drive 2, ceiling 0,5 y mix 0,5, una entrada de ±0,25 dio aproximadamente ±0,3153985 en el ejemplo C++ instalado. La función planar usa la misma curva y valida todas las muestras antes de escribir. [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/tanh_saturator.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/saturate_stereo.cpp)

Usa `portable_dsp_c_process_tanh_saturation` con un búfer Float32 en C. La función comparte con el recorte duro los controles y el rechazo de argumentos inválidos. Es un nuevo punto de entrada de ABI 1 y está incluido en el ejemplo C instalado. [C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Desde Python independiente, usa `TanhSaturator(library_path).apply(samples, drive=2, ceiling=0.5, mix=0.5)`. El búfer Float32 sigue el mismo contrato que `HardClip`. Las bibliotecas ABI 1 con recorte duro de una revisión anterior informan de que falta la función tanh opcional al crear el efecto. [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_tanh_saturator.py)

<a name="standalone-tanh-saturation-wav"></a>

La CLI tanh aplica el efecto a WAV PCM16 mono o estéreo. El descriptor indica `tanh-saturation` como requisito del motor nativo. Con drive 2, ceiling 0,5 y mix 0,5, las muestras PCM16 ±8192 pasan a ±10 335. [WAV CLI](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_tanh_wav.py)

```sh
python examples/c-api/portable_dsp_tanh_wav.py --describe
python examples/c-api/portable_dsp_tanh_wav.py /path/to/libportable_dsp_c.so input.wav saturated.wav --drive 2 --ceiling 0.5 --mix 0.5
```

<a name="standalone-tanh-saturation-over-mcp"></a>

El adaptador MCP local anuncia `portable_dsp_wav_tanh_saturation` cuando la biblioteca instalada exporta tanh. La herramienta devuelve el nombre del WAV generado, los controles aplicados y los recuentos de fotogramas.

```json
{"name":"portable_dsp_wav_tanh_saturation","arguments":{"source":"input.wav","destination":"saturated.wav","drive":2,"ceiling":0.5,"mix":0.5}}
```

<a name="compare-standalone-tanh-saturation"></a>


Usa `--tanh-saturation 2 0.5 0.5 --frames-per-window 2` con el puente de inspección independiente para medir pico y RMS tras el efecto. Con la misma entrada estéreo de tres fotogramas que en la prueba de recorte duro, los dos primeros fotogramas de salida tanh dieron un pico izquierdo de 0,74985 y un RMS izquierdo de 0,63378.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py LIBRARY examples/standalone/wav_gain_mcp.py \
  WAV_TOOL audio-directory input.wav saturated.wav --tanh-saturation 2 0.5 0.5 --frames-per-window 2
```

<a name="measured-saturation-curves"></a>

<a id="measured-transfer-curves"></a>
#### Curvas medidas

Mide 257 muestras de −1 a +1 con la biblioteca Float32 instalada. Para una entrada de 0,25, el recorte duro produjo 0,375 y tanh aproximadamente 0,3153985. La línea discontinua indica el nivel original.

![Curvas medidas de entrada y salida del recorte duro, tanh y la señal original](../../../../../sdk/portable-dsp/examples/c-api/figures/saturation-curves.svg)

```sh
python examples/c-api/measure_saturation_curves.py /path/to/libportable_dsp_c.so saturation-curves.svg
```

<a name="sample-peak-limiter"></a>

<a id="limit-sample-peaks-in-a-standalone-c-application"></a>
## Limitar el pico de muestra en una aplicación C++ independiente

`SamplePeakLimiter` usa la muestra de mayor valor absoluto de cada fotograma para aplicar una ganancia común a todos los canales. La atenuación comienza en ese fotograma. Cuando baja el pico de entrada, la ganancia vuelve gradualmente a uno. El techo se aplica a las muestras Float32 de salida.

Configura `ceiling_db` entre −120 y 0 dBFS y `release_frames` entre 0 y 16 777 216 fotogramas. Con una recuperación de cero, la ganancia vuelve en cuanto el techo del siguiente fotograma lo permite. `prepare` fija los canales y el bloque máximo. `reset` restablece la ganancia a uno. El procesamiento intercalado y por planos evita asignaciones y conserva los búferes y la ganancia si rechaza un bloque.

Ejecuta `portable_dsp_stereo_limiter` desde la compilación de ejemplo que usa la biblioteca instalada. Con un techo de 0 dBFS y dos fotogramas de recuperación, (2, −4) pasa a (0.5, −1). El siguiente par (0.25, −0.5) pasa aproximadamente a (0.136276, −0.272551). [Código del ejemplo](../../../../../sdk/portable-dsp/examples/standalone/limit_stereo.cpp) · [Encabezado público](../../../../../sdk/portable-dsp/include/portable_dsp/sample_peak_limiter.hpp)

<a name="standalone-limiter-lookahead"></a>

<a id="limit-sample-peaks-with-lookahead"></a>
### Limitar picos de muestra con anticipación

Durante la preparación, llama a `prepare_lookahead(spec, settings, lookahead_frames, max_history_bytes)`. La anticipación abarca de 1 a 16 777 216 cuadros. El presupuesto en bytes cubre las muestras retenidas y la cola de picos. El procesador aplica a todos los canales una ganancia basada en el cuadro de salida y en los siguientes. Cada bloque devuelve tantos cuadros como recibe. La salida comienza con `latency_frames()` cuadros silenciosos.

Al terminar la entrada, llama a `drain(interleaved, capacity_frames, written)` hasta que escriba cero cuadros. El búfer debe cubrir la capacidad indicada y todos los canales. Si hubo entrada, se recupera un total de cuadros igual a la latencia. Al quitar el silencio inicial se conserva la duración de entrada. Llama a `reset()` antes de abrir otro flujo. El procesamiento y el vaciado no asignan memoria. La API con anticipación está disponible en C++.

Ejecuta `portable_dsp_stereo_limiter --lookahead` en el ejemplo compilado con la biblioteca instalada. Con dos cuadros de anticipación, la salida estéreo es la siguiente.

```text
process  (0, 0)  (0, 0)  (0.125, 0.0625)
drain    (0.125, -0.0625)  (1, 0.5)
```

[Código del ejemplo](../../../../../sdk/portable-dsp/examples/standalone/limit_stereo.cpp)

<a name="chain-planar-effects-in-standalone-c"></a>

### Encadenar efectos por canales en C++ independiente

El ejemplo C++ usa la biblioteca instalada y pasa los búferes Float32 izquierdo y derecho del anfitrión por `OnePoleLowPass` y `SamplePeakLimiter`. Prepara los procesadores una vez a 48 kHz y procesa los mismos planos en el sitio. Al terminar, vacía las muestras filtradas que quedan en el limitador y retira dos fotogramas iniciales para conservar la duración de entrada.

```sh
ctest --test-dir example-build -C Release -R '^portable_dsp_planar_effect_chain$' -V
```

La prueba compara las muestras Float32 con una renderización intercalada en un bloque y usa tamaños de 1, 2, 3, 5 y 8 fotogramas. También cubre entradas vacías y de un fotograma. El pico lineal del clip de siete fotogramas es 1.0. [Código del ejemplo](../../../../../sdk/portable-dsp/examples/standalone/filter_and_limit_stereo.cpp)

<a name="inspect-c-preparation-parameters"></a>

### Consultar los parámetros de preparación en C++

Consulta los descriptores antes de preparar el flujo para etiquetar los controles y aplicar sus límites numéricos. Cada descriptor expone un ID, una unidad y extremos tipados e indica si cada extremo se admite. El procesador aplica esos mismos límites al prepararse.

```cpp
const auto cutoff = portable_dsp::OnePoleLowPass::cutoff_parameter(48000.0);
const auto ceiling = portable_dsp::SamplePeakLimiter::ceiling_parameter();
const auto release = portable_dsp::SamplePeakLimiter::release_parameter();
const auto lookahead = portable_dsp::SamplePeakLimiter::lookahead_parameter();
const bool supported_cutoff = cutoff && cutoff->contains(12000.0);
```

La consulta del corte devuelve `std::nullopt` si la mitad de la frecuencia de muestreo no es positiva y finita. A 48 kHz, el corte debe ser mayor que cero y menor que 24 kHz. Los límites inclusivos del limitador son de −120 a 0 dBFS para el techo, de 0 a 16.777.216 cuadros para la recuperación y de 1 a 16.777.216 cuadros para la anticipación. `prepare` y `prepare_lookahead` también validan la configuración del flujo y el presupuesto de memoria del historial cuando se usa. [Cabecera de descriptores](../../../../../sdk/portable-dsp/include/portable_dsp/parameter_descriptor.hpp)

El ejemplo independiente también muestra los rangos de control del anfitrión antes de preparar el flujo. A 44,1 kHz, el corte es mayor que 0 y menor que 22.050 Hz. Los paréntesis excluyen los extremos y los corchetes los incluyen. Otra frecuencia de muestreo cambia el rango de corte.

```text
portable_dsp_planar_effect_chain --parameters 44100
cutoffHz (0, 22050) Hz
ceilingDb [-120, 0] dBFS
releaseFrames [0, 16777216] frames
lookaheadFrames [1, 16777216] frames
```

El anfitrión puede usar `SamplePeakLimiter::max_lookahead_frames(spec, max_history_bytes)` para limitar el control de anticipación según el flujo y el presupuesto de historial. La consulta devuelve el mayor valor positivo permitido en fotogramas, o cero si el flujo o el presupuesto no permite anticipación. No reserva memoria. `prepare_lookahead` usa el mismo límite y reserva el historial al preparar el ajuste.

```cpp
const portable_dsp::ProcessSpec spec{48000, 64, 2};
const auto maximum = portable_dsp::SamplePeakLimiter::max_lookahead_frames(spec, 1024);
```

<a name="standalone-sine-voice"></a>

<a id="render-a-standalone-sine-instrument-voice"></a>
### Renderizar una voz sinusoidal autónoma

`SineVoice` escribe audio Float32 entrelazado a partir de eventos de nota. `prepare` establece la frecuencia de muestreo, el tamaño máximo de bloque, los canales, el ataque y la liberación en cuadros. Al activar una nota indica la posición, el ID, la frecuencia en Hz y la ganancia lineal. La liberación usa el mismo ID y frecuencia y ganancia a cero.

Los eventos en el mismo cuadro se procesan en el orden dado. Una nota nueva durante un sonido cambia la frecuencia y conserva la fase y la ganancia. Tras llegar a cero, el siguiente ataque empieza con fase cero. El procesamiento no asigna memoria. Un evento inválido rechaza todo el bloque. `reset` detiene la nota y borra el estado.

El ejemplo con la biblioteca instalada genera ocho cuadros a 48 kHz con una sinusoide de 12 kHz y un ataque y una liberación de cuatro cuadros. La frecuencia permite inspeccionar las muestras de ambos canales.

```text
portable_dsp_sine_voice
[0, 0.5, 0, -1, 0, 0.5, 0, 0]
```

[Código del instrumento](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-note-gain"></a>

<a id="change-a-held-notes-gain-at-a-sample-frame"></a>
### Cambiar la ganancia en una nota sostenida

Usa `SineVoiceEventKind::note_gain` con el ID de la nota, frecuencia cero y ganancia lineal entre 0 y 1. La ganancia se aplica en ese cuadro, termina el ataque y conserva la fase. La relajación parte del nuevo nivel. El ejemplo `portable_dsp_sine_voice --note-gain` mide 0,25 en el cuadro 1 y 0,125 en el 5. [C++](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

```cpp
{1, portable_dsp::SineVoiceEventKind::note_gain, 1, 0, 0.25f}
```


<a name="standalone-sine-note-frequency"></a>

<a id="retune-a-held-note"></a>
### Afinar una nota sostenida

Usa `SineVoiceEventKind::note_frequency` con el ID, una frecuencia mayor que cero e inferior a Nyquist y `linear_gain` igual a cero. La fase y la envolvente siguen su curso. En el grupo solo cambia la voz sostenida que coincide con el ID.

```cpp
{1, portable_dsp::SineVoiceEventKind::note_frequency, 1, 6000, 0}
```

Ejecuta `portable_dsp_sine_voice --note-frequency` en el ejemplo de C++ instalado. A 48 kHz pasa de 12000 Hz a 6000 Hz en el fotograma 1. Los fotogramas 1, 2 y 5 dan 0.500, 0.530 y −0.500 en los dos canales. [C++](../../../../../sdk/portable-dsp/examples/standalone/play_sine_voice.cpp)

<a name="standalone-sine-planar"></a>

<a id="render-an-instrument-to-separate-channels"></a>
#### Renderizar el instrumento en canales separados

Usa `process_planar(outputs, frames, channels, events, event_count)` para escribir un búfer Float32 por canal. Cada búfer debe contener `frames` muestras y ser independiente. `process` y `process_planar` comparten fase, nota y envolvente. El ejemplo `portable_dsp_sine_voice --planar` muestra los mismos ocho cuadros.

<a id="apply-gain-to-a-wav-file"></a>
<a name="mix-a-voice-with-delay"></a>

<a id="mix-the-direct-sound-with-a-delayed-send"></a>
#### Mezclar la señal directa con un envío retardado

El anfitrión renderiza `SineVoice` en un búfer estéreo y divide la señal en dos rutas. La ruta directa tiene ganancia 0,5. La otra pasa por un `Delay` de dos cuadros y una ganancia de 0,25. El anfitrión suma las dos rutas. Procesar ocho cuadros de una vez o en bloques de 3, 3 y 2 produce las mismas muestras. En el cuadro 7, la ruta retardada aún aporta 0,125 por canal.

```mermaid
flowchart LR
    Voice[SineVoice] --> Dry["× 0.5"]
    Voice --> Delay["2-frame delay"] --> Wet["× 0.25"]
    Dry --> Mix["Stereo sum"]
    Wet --> Mix
```

`./example-build/portable_dsp_voice_delay` [Código C++ independiente](../../../../../sdk/portable-dsp/examples/standalone/mix_voice_delay.cpp)

<a name="mix-three-instrument-voices"></a>

<a id="mix-three-voices-and-release-each-note-separately"></a>
#### Mezclar tres voces y liberar cada nota por separado

El ejemplo prepara una instancia de `SineVoice` para cada nota C, E y G, asigna identificadores distintos y dirige cada note-off a su voz. El anfitrión suma las tres señales estéreo. E termina primero y C y G siguen sonando. Procesar 128 cuadros en un bloque o en bloques de 17 produce las mismas muestras y coincide con las tres señales y sus envolventes.

El mismo ejemplo entrega los eventos ordenados a `SineVoicePool` en un bloque de 128 cuadros, en bloques de 8 y en bloques de 17. El anfitrión resta el inicio del bloque a la posición de cada evento. Un evento al final de un bloque pertenece al siguiente, con desplazamiento cero. Las tres salidas coinciden muestra a muestra con la mezcla de voces individuales.

![Tres voces con inicios y liberaciones independientes en 128 cuadros](../../../../../sdk/portable-dsp/examples/standalone/three-voice-timeline.svg)

`./example-build/portable_dsp_chord` [Código C++ independiente](../../../../../sdk/portable-dsp/examples/standalone/play_chord.cpp)

Para escuchar el ejemplo, ejecuta `./example-build/portable_dsp_chord --output chord.wav` con una ruta sin usar. El programa C++ renderiza C, E y G en un WAV PCM16 estéreo de 48 kHz con un breve tramo final de silencio. Conserva los archivos existentes.

Añade `--sample-bits 24` después de la ruta de salida para escribir PCM24 empaquetado. Ambas profundidades usan los mismos eventos de nota, envolvente y 49 152 cuadros estéreo. `--sample-bits 16` produce la salida predeterminada.

Para comparar ambas profundidades con la ABI de C instalada, pasa el ejecutable del acorde, el renderizador de Python y la biblioteca compartida a `test_chord_wav.py`. La comparación comprueba que todos los cuadros estéreo difieran como máximo un paso de cuantización. El renderizador de la ABI de C usa bloques de 257 cuadros.

```sh
python examples/standalone/test_chord_wav.py "$chord" --c-abi examples/c-api/portable_dsp_sine_voice_wav.py "$library"
```

Para escuchar la expresión por nota, ejecuta `portable_dsp_chord --expression --output expression.wav --sample-bits 24`. Mientras siguen sonando C4 y G4, E4 baja de 0,25 a 0,125 de ganancia lineal en el cuadro 8192 y sube a F4 en el 8224 sin reiniciar su fase ni su envolvente. Los eventos coinciden con límites de bloque distintos en C++ y en la ABI de C.

<a name="sine-voice-pool"></a>

<a id="allocate-voices-by-note-id"></a>
#### Asignar voces por identificador de nota

`SineVoicePool` prepara una capacidad de voces y eventos con un presupuesto de memoria. Un nuevo ID toma la primera voz libre. Un ID repetido reactiva la misma voz. El note-off mantiene reservada esa voz hasta que termine su liberación. De forma predeterminada, cuando se necesita una voz sin capacidad disponible, se rechaza todo el bloque y se conservan el estado y la salida. Las llamadas intercaladas y planares comparten estado.

Para que las voces existentes sigan sonando, usa `SineVoiceLimitBehavior::drop_note_on`. Omite únicamente los note-on de IDs nuevos sin una voz libre y comunica su número mediante `dropped_note_ons()`. La ABI de C mantiene el rechazo del bloque completo.

Usa `SineVoiceEventKind::note_choke` para cortar una nota sostenida o en fase de liberación en un fotograma concreto. Indica el ID y deja la frecuencia y la ganancia a cero. En el conjunto de voces, un evento posterior de la lista puede reutilizar esa voz en el mismo fotograma. Este evento está disponible en la API C++ independiente.

```cpp
portable_dsp::SineVoicePool pool;
if (!pool.prepare({48000, 128, 2}, {{8, 16}, 3, 6, 4096})) return 1;
```

[API de C++](../../../../../sdk/portable-dsp/include/portable_dsp/sine_voice_pool.hpp)

## Aplicar ganancia a un archivo WAV

La compilación del ejemplo independiente también genera `portable_dsp_wav_gain`. Indica el WAV de origen, una ruta de salida nueva y una ganancia lineal. Una ganancia de `0.5` reduce a la mitad la amplitud de cada muestra.

```sh
./example-build/portable_dsp_wav_gain input.wav output.wav 0.5
```

El programa admite RIFF WAVE mono y estéreo en PCM16 o PCM24 empaquetado, y conserva la profundidad, la frecuencia de muestreo y el número de canales. El resultado de PCM24 incluye `sampleBits: 24`. Crea otro WAV con el audio procesado y una cabecera PCM estándar. Se omiten los bloques auxiliares, como marcadores y metadatos. La ruta de salida debe estar libre.

Todas las operaciones WAV independientes aceptan PCM clásico y PCM entero `WAVE_FORMAT_EXTENSIBLE` con el mismo número de bits válidos y de almacenamiento, 16 o 24. La máscara debe indicar mono frontal central (`0x4`) o estéreo frontal izquierdo/derecho (`0x3`). La salida usa una cabecera PCM clásica. Las demás configuraciones de canales devuelven `unsupported_wave`. [WAVEFORMATEXTENSIBLE en Microsoft](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ksmedia/ns-ksmedia-waveformatextensible)

Para WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits, `--inspect` mide las muestras válidas y `--extract` copia las tramas seleccionadas a PCM24 empaquetado. El comando de ganancia y la herramienta MCP `portable_dsp_wav_gain` aceptan esta entrada directamente y escriben PCM24 empaquetado con la frecuencia, el número de canales y la cantidad de tramas originales. Estas operaciones devuelven `sampleBits: 24` y `sourceContainerBits: 32`. El byte bajo de cada muestra leída debe ser cero.

Cada herramienta WAV independiente acepta estos 24 bits válidos en un contenedor de 32 bits con su configuración de canales admitida. Las salidas PCM24 usan formato empaquetado. En MCP, consulta `_meta["io.github.yoh-nak/portable-dsp-audio"].input.inputOnlyEncodings` para los formatos exclusivos de entrada y `output` para los de salida. Para encadenar el audio, ejecuta `--trim input.wav trimmed.wav 0`, coloca el resultado en el directorio de audio del servidor MCP y llama a `portable_dsp_wav_remove_dc_offset`, `portable_dsp_wav_gain` y `portable_dsp_wav_inspect`. Usa el `artifact.name` anterior como `source` de la siguiente operación.

Si la operación se completa, el programa escribe un objeto JSON en la salida estándar. En este ejemplo, un fotograma estéreo a 48 kHz pasa de (8192, -4096) a (4096, -2048).

```json
{"operation":"gain","resultVersion":1,"linearGain":0.5,"sampleRateHz":48000,"channels":2,"frames":1,"clippedSamples":0}
```

`linearGain` es un valor float32 finito y no negativo. Tras multiplicar en float32, cada muestra se redondea al entero más próximo, alejándose de cero en los empates. Los valores que exceden el intervalo de la profundidad original se limitan y se cuentan en `clippedSamples`. Para PCM24, los límites son −8 388 608 y +8 388 607. Los errores se escriben en la salida de error estándar y devuelven un código distinto de cero. Si hay Python 3, CTest comprueba los bytes y el JSON mediante una implementación WAV independiente.

Ejecuta este comando para consultar la operación antes de proporcionar un archivo. El descriptor JSON indica su propia versión, la versión del resultado, el formato de audio y los números de canales admitidos, así como la unidad, la representación numérica y los límites de la ganancia.

```sh
./example-build/portable_dsp_wav_gain --describe
```

<a id="call-the-wav-tool-from-python"></a>
### Llamar a la herramienta WAV desde Python

El cliente de ejemplo usa la biblioteca estándar de Python para consultar las capacidades del ejecutable y lanzarlo como subproceso. Usa la misma ruta del ejecutable al consultar las capacidades y al procesar audio.

```sh
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain describe
python examples/standalone/wav_gain_client.py ./example-build/portable_dsp_wav_gain render input.wav output.wav 0.5
```

El comando nativo admite un modo de error opcional antes de los argumentos posicionales. En ese modo, los fallos escriben un objeto JSON en la salida de error estándar y dejan vacía la salida estándar. El descriptor publica la versión del formato de error. Las llamadas directas sin este modo siguen mostrando errores legibles. El cliente Python usa el modo JSON al procesar el audio y transmite la versión y el código.

```sh
./example-build/portable_dsp_wav_gain --json-errors input.wav output.wav 0.5
```

| Código de error | Significado |
| --- | --- |
| `usage`, `invalid_gain` | Falta un argumento obligatorio o la ganancia no es válida. |
| `input_open`, `invalid_wave`, `unsupported_wave` | No se pudo abrir la entrada, el archivo está mal formado o la codificación o el número de canales no se admiten. |
| `output_open`, `output_write` | No se pudo crear el archivo nuevo o falló la escritura. |
| `processing_failed`, `internal_error` | Falló el procesamiento o el ejecutable encontró un error inesperado. |
| `backend_unavailable`, `backend_failed`, `incompatible_descriptor`, `invalid_backend_response` | El cliente Python no pudo iniciar el ejecutable, recibió un error sin estructura o no pudo usar su descriptor o resultado. |

<a id="use-the-local-json-tool"></a>
### Usar la herramienta JSON local

Inicia el adaptador con el ejecutable WAV y un directorio de audio existente. El adaptador lee una solicitud JSON en UTF-8 de la entrada estándar y escribe una respuesta JSON en la salida estándar. El directorio se elige al iniciar el adaptador. Las solicitudes usan nombres de archivos WAV dentro de ese directorio.

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio < request.json
```

```powershell
Get-Content -Raw request.json | python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain.exe ./audio
```

Usa `compare` con dos nombres de WAV para comparar ventanas alineadas desde la línea de comandos. Especifica `--start-frame` y `--frame-count` juntos para acotar la medición. `--include-rms` añade el RMS del rango y `--include-window-rms` añade el RMS por ventana. El comando devuelve el mismo JSON que la solicitud `compare`. Usa `describe-comparison` en la misma posición para consultar las opciones disponibles.

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --frames-per-window 1024 --include-rms
```

Para rangos largos, `compare` divide la medición según el límite de ventanas y devuelve un solo resultado con las posiciones originales y la última ventana más corta si corresponde. El RMS del rango se mide sobre la selección completa. Las solicitudes JSON enviadas por entrada estándar usan el límite de ventanas anunciado por solicitud.

En una comparación por lotes, la CLI coteja la identidad, el tamaño y las marcas de tiempo de las entradas tras medir el rango completo y después de cada lote. Si detecta un cambio, devuelve `input_changed` en lugar de las mediciones.

Usa `--summary-only` para obtener el pico, el RMS y sus diferencias por canal en el rango seleccionado. El comando devuelve un resultado `comparePeaksSummary` sin lista de ventanas. Omite los límites de cuadros para comparar los archivos completos.

```sh
python examples/standalone/wav_gain_local_tool.py ./example-build/portable_dsp_wav_gain ./audio compare before.wav after.wav --summary-only
```

El cliente JSON local consulta el resumen con `describe_comparison_summary` y lo ejecuta con `compare_summary`. En un cliente MCP local, descubre e invoca `portable_dsp_wav_compare_summary`. Ambos reciben nombres de archivos `before` y `after` y, opcionalmente, el par `startFrame` y `frameCount`.

```json
{"method":"compare_summary","arguments":{"before":"before.wav","after":"after.wav"}}
```

Usa esta solicitud para consultar el nombre de la herramienta, el esquema de entrada, el formato de audio admitido y las versiones de los resultados y errores.

```json
{"method":"describe"}
```

Usa esta solicitud para leer un WAV existente y crear uno nuevo en el mismo directorio.

```json
{"method":"render","arguments":{"source":"input.wav","destination":"output.wav","linearGain":0.5}}
```

Si la operación se completa, la respuesta contiene el nombre del archivo, su tipo de medio y el resultado. Si falla, incluye la versión y el código de error, y el proceso termina con estado 1. Se rechazan las rutas absolutas, las rutas al directorio superior, los nombres de dispositivo y los enlaces simbólicos. Usa un directorio de audio bajo el control de la aplicación que realiza la llamada.

<a id="connect-a-local-mcp-client"></a>
### Conectar un cliente MCP local

El adaptador opcional expone la misma herramienta de ganancia WAV mediante Model Context Protocol (MCP) sobre stdio. Instala la versión fijada del SDK de Python de MCP y sus dependencias en un entorno Python 3.12 separado.

```sh
python -m pip install --only-binary=:all: -r examples/standalone/requirements-mcp.txt
```

Usa este comando y sus argumentos para iniciar el servidor desde un cliente MCP. Proporciona el ejecutable WAV y un directorio de audio existente. Las rutas relativas se resuelven desde el directorio de lanzamiento del cliente.

```sh
python examples/standalone/wav_gain_mcp.py ./example-build/portable_dsp_wav_gain ./audio
```

El cliente descubre la herramienta de ganancia WAV y su esquema de entrada en la lista de herramientas de MCP. Una llamada devuelve el nombre del WAV de salida, su tipo de medio y el resultado del procesamiento. Los fallos devuelven los mismos códigos de error versionados y activan el indicador de error de MCP. Los archivos de audio permanecen en el directorio local seleccionado.

Ambas herramientas WAV publican en la lista de MCP un esquema para las respuestas correctas. Los clientes pueden verificar con él la versión del resultado, los campos de audio y los niveles medidos o la información del archivo de salida.

Ejecuta esta prueba con el ejecutable compilado para verificar la inicialización, el descubrimiento, el procesamiento y los errores desde un cliente stdio independiente.

```sh
python -B examples/standalone/test_wav_gain_mcp.py ./example-build/portable_dsp_wav_gain
```

<a id="measure-peak-and-rms-in-a-wav-file"></a>
### Medir el pico y el RMS de un WAV

El análisis acepta RIFF WAVE mono o estéreo con PCM entero. Devuelve la frecuencia de muestreo, el número de tramas, el pico y el RMS en el orden de los canales. Las muestras se dividen entre 32 768 para PCM16 y entre 8 388 608 para PCM24 empaquetado. En un archivo vacío, el pico y el RMS son cero.

Con PCM24 empaquetado, `--inspect` y `portable_dsp_wav_inspect` devuelven `sampleBits: 24`. La magnitud lineal de −8 388 608 es 1 y la de +8 388 607 es 1 − 2⁻²³. Los intervalos y ventanas usan la misma escala. Las comparaciones alineadas admiten PCM16 y PCM24 juntos. La ganancia, la normalización de picos, los fundidos, el recorte de extremos, la extracción, la inversión temporal, el silencio, la concatenación, la selección de canal, la mezcla a mono, la combinación estéreo la inversión de polaridad y la corrección de desplazamiento de CC también admiten PCM24. El recuento de extremos PCM16 requiere una entrada PCM16.

```sh
./example-build/portable_dsp_wav_gain --inspect recording24.wav --frames-per-window 2400 --include-window-rms
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav
```

El archivo estéreo de referencia, con cuatro fotogramas a 48 kHz, devuelve este resultado. El comando lee el archivo de entrada y escribe las medidas en la salida estándar.

```json
{"operation":"inspect","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4,"levels":[{"peakLinear":0.5,"rmsLinear":0.3535533905932738},{"peakLinear":1,"rmsLinear":0.5}]}
```

Desde la herramienta JSON local, envía una solicitud de análisis dentro del directorio de audio configurado. La herramienta MCP `portable_dsp_wav_inspect` acepta los mismos argumentos.

```json
{"method":"inspect","arguments":{"source":"input.wav"}}
```

Para medir una parte del WAV, indica el fotograma inicial con índice desde cero y la cantidad de fotogramas. El ejemplo mide del fotograma 4095 al 4097. Si omites ambos valores, se mide todo el archivo con el formato de respuesta existente.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 3
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":3}}
```

En MCP, pasa los mismos tres argumentos a la herramienta de análisis. Para un intervalo explícito, la respuesta incluye el fotograma inicial, el número total de fotogramas del archivo y el número medido. Se permite un intervalo de longitud cero hasta el final del archivo inclusive. Si el intervalo excede el archivo, se devuelve el siguiente código de error.

```json
{"errorVersion":1,"code":"invalid_frame_range"}
```

<a id="get-peaks-for-a-waveform-preview"></a>
### Obtener picos para una vista previa de la forma de onda

Indica el tamaño de ventana en fotogramas para obtener una lista adicional de picos por ventana. Los picos siguen el orden de los canales del archivo. El ejemplo divide cinco fotogramas en ventanas de dos, dos y uno. Si la última ventana es más corta, se devuelve su longitud real.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2
```

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

La herramienta de análisis de MCP acepta los mismos argumentos. Esta es la sección de ventanas del resultado para el WAV estéreo de referencia.

```json
{
  "framesPerWindow": 2,
  "windows": [
    {"startFrame": 4095, "frames": 2, "peakLinear": [0.5, 1]},
    {"startFrame": 4097, "frames": 2, "peakLinear": [0.5, 0]},
    {"startFrame": 4099, "frames": 1, "peakLinear": [0, 0]}
  ]
}
```

Un intervalo vacío devuelve una lista vacía. La respuesta admite un máximo de 4096 ventanas. Si la solicitud supera ese límite, usa una ventana más amplia o un intervalo más corto. Omitir el tamaño de ventana conserva el formato de resultado anterior.

<a id="draw-the-waveform-preview"></a>
### Dibujar la vista previa de la forma de onda

El ejemplo en Python lee el resultado del análisis y crea un SVG. Cada barra muestra el pico absoluto de su intervalo de fotogramas. En este ejemplo, el último intervalo ocupa la mitad del ancho de cada uno de los anteriores. Abre el SVG en un navegador para ver ambos canales.

![Envolvente de picos de dos canales entre los fotogramas 4095 y 4099](../../../../../sdk/portable-dsp/examples/standalone/wav-preview-example.svg)

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4095 5 --frames-per-window 2 > inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

```powershell
./example-build/portable_dsp_wav_gain.exe --inspect input.wav 4095 5 --frames-per-window 2 | Set-Content -Encoding utf8 inspection.json
python examples/standalone/wav_preview.py inspection.json preview.svg
```

Usa el propio resultado del análisis como JSON de entrada. Si la respuesta viene de MCP, guarda su contenido estructurado. Elige una ruta de salida nueva para cada SVG.

<a id="compare-original-and-processed-waveforms"></a>
### Comparar las formas de onda original y procesada

Analiza el WAV original y el procesado con el mismo intervalo de fotogramas y el mismo tamaño de ventana. Pasa primero el JSON del análisis original y usa la opción de comparación para el JSON procesado. Los dos paneles comparten el eje de fotogramas y la escala de amplitud lineal. La frecuencia de muestreo y el número de canales también deben coincidir.

```sh
python examples/standalone/wav_preview.py before.json comparison.svg --compare after.json
```

El ejemplo muestra los mismos cinco fotogramas antes y después de aplicar una ganancia lineal de 0,5. Las barras de pico del resultado tienen la mitad de altura en las mismas posiciones.

![Envolventes de picos de dos canales antes y después de aplicar media ganancia](../../../../../sdk/portable-dsp/examples/standalone/wav-preview-comparison.svg)

<a id="export-the-peak-differences-as-json"></a>
### Exportar las diferencias de picos como JSON

Usa los mismos dos resultados de análisis para generar una comparación legible por programas. El resultado indica la frecuencia de muestreo, el número de canales, el intervalo de fotogramas y el tamaño de ventana. Cada ventana contiene los picos lineales originales y procesados en orden de canales, y la diferencia con signo calculada como el pico procesado menos el original.

```sh
python examples/standalone/wav_preview.py before.json comparison.json --compare after.json --format json
```

Esta es la primera ventana del ejemplo con ganancia de 0,5. Una diferencia negativa indica una disminución, y una positiva indica un aumento. Cuando ambos picos corresponden al silencio, la diferencia es cero.

```json
{"startFrame":4095,"frames":2,"beforePeakLinear":[0.5,1],"afterPeakLinear":[0.25,0.5],"peakDeltaLinear":[-0.25,-0.5]}
```

Los adaptadores JSON local y MCP también pueden comparar directamente dos archivos WAV. Ambos nombres se refieren a archivos del directorio de audio configurado. Indica el tamaño de ventana y usa el mismo intervalo opcional de fotogramas para ambos archivos. La comparación lee el audio y devuelve el resultado en JSON.

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2}}
```

Para MCP, pasa esos argumentos a la herramienta indicada abajo. Su esquema de salida describe las posiciones de los fotogramas, los picos por canal y las diferencias con signo.

```text
portable_dsp_wav_compare_peaks
```

Si alguna entrada tiene 24 bits válidos, la comparación devuelve `beforeSampleBits` y `afterSampleBits`. Para el PCM de 24 bits en contenedor de 32, indica `beforeSourceContainerBits: 32` o `afterSourceContainerBits: 32` en el lado correspondiente. Esto permite identificar el archivo que usó el contenedor de 32 bits cuando el procesador escribió PCM24 empaquetado. El pico y el RMS usan la escala completa de cada archivo y las mismas ventanas de fotogramas.

<a id="include-the-change-in-rms-for-the-selected-range"></a>
### Incluir el cambio de RMS del intervalo seleccionado

Solicita RMS para añadir listas, en orden de canales, con los valores originales, los procesados y sus diferencias con signo. El RMS se calcula sobre todo el intervalo seleccionado y la diferencia usa la misma unidad de amplitud lineal que los picos. Las ventanas y el resultado predeterminado se conservan.

```sh
python examples/standalone/wav_preview.py before.json comparison-rms.json --compare after.json --format json --include-rms
```

En los adaptadores JSON local y MCP, activa la opción de RMS en la misma solicitud de comparación.

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":4095,"frameCount":5,"framesPerWindow":2,"includeRms":true}}
```

El ejemplo con ganancia de 0,5 devuelve estos valores de todo el intervalo para los canales izquierdo y derecho.

```json
{
  "beforeRmsLinear": [0.31622776601683794, 0.4472135954999579],
  "afterRmsLinear": [0.15811388300841897, 0.22360679774997896],
  "rmsDeltaLinear": [-0.15811388300841897, -0.22360679774997896]
}
```

<a id="compare-the-change-in-rms-across-successive-windows"></a>
### Comparar el cambio del RMS en ventanas sucesivas

Usa el RMS por ventana para comparar cómo cambia el nivel de la señal a lo largo de la grabación. Los dos WAV deben tener la misma frecuencia de muestreo, el mismo número de canales y el mismo intervalo inspeccionado. Cada ventana devuelve el RMS original, el procesado y la diferencia con signo, en el orden de los canales del archivo.

```text
Frames   Before PCM16     After PCM16     Before RMS      After RMS
0–1      8192, 0           8192, 8192     0.25 / sqrt(2)   0.25
2–3      16384, 0          8192, 8192     0.5 / sqrt(2)    0.25
4        0                    0           0                0
```

Para el script independiente de vista previa, inspecciona ambos archivos con el mismo intervalo y ancho de ventana y activa el RMS por ventana en ambas inspecciones. El script escribe la comparación en JSON.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav --frames-per-window 2 --include-window-rms > after.json
python examples/standalone/wav_preview.py before.json delta.json --compare after.json --format json --include-window-rms
```

Con JSON local o MCP, activa includeWindowRms. Puedes combinarlo con includeRms para obtener también los valores de todo el intervalo seleccionado.

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","framesPerWindow":2,"includeWindowRms":true}}
```

```json
{"beforeRmsLinear":[0.1767766952966369],"afterRmsLinear":[0.25],"rmsDeltaLinear":[0.0732233047033631]}
```

<a id="compare-a-selected-range-after-applying-gain"></a>
#### Comparar un intervalo seleccionado tras aplicar ganancia

Crea un WAV estéreo en la carpeta de audio de MCP local. El ejemplo compara sus últimas cinco tramas tras reducir la ganancia a la mitad. Las primeras cinco quedan fuera de la comparación.

```python
import struct
import wave

with wave.open("gain-rms-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<2h", 1, -1) * 5
                       + struct.pack("<10h", 8192, -16384, -8192, 0, 16384, 0, 0, 8192, 1024, -1024))
```

Aplica la ganancia por MCP y usa el nombre de WAV devuelto para la comparación. Selecciona las mismas tramas de origen en el WAV original y en el procesado.

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-rms-stereo.wav","destination":"gain-rms-half.wav","linearGain":0.5}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-rms-stereo.wav","after":"gain-rms-half.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

```text
Source frames    Before RMS (Left, Right)   After RMS (Left, Right)
5–6              0.25, 0.353553             0.125, 0.176777
7–8              0.353553, 0.176777         0.176777, 0.088388
9                0.03125, 0.03125           0.015625, 0.015625
```

La última ventana contiene una sola trama. El cambio de RMS de ambos canales en esa ventana es −0,015625.

<a id="compare-midside-rms-across-aligned-windows"></a>
### Comparar el RMS de Mid y Side en ventanas alineadas

Compara cuánto de cada ventana estéreo queda en la suma mono y cuánto está en la diferencia entre canales. Mid es (L + R) / 2 y Side es (L − R) / 2. La medición usa la amplitud lineal antes de redondear los componentes de nuevo a PCM16.

```python
import struct
import wave

before = [(8192, 8192), (-8192, -8192), (8192, 0), (0, 8192), (0, 0)]
after = [(8192, -8192), (-8192, 8192), (16384, 0), (0, 0), (32767, -32768)]
for name, frames in (("mid-side-before.wav", before), ("mid-side-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

Activa includeMidSideWindowRms en la solicitud de comparación mediante JSON local o MCP. Para informes guardados, activa la opción Mid/Side por ventana tanto al inspeccionar los WAV como al comparar los informes JSON.

```json
{"method":"compare","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowRms":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowRms":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect mid-side-before.wav 2 5 --frames-per-window 2 --include-mid-side-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect mid-side-after.wav 2 5 --frames-per-window 2 --include-mid-side-window-rms > after.json
python examples/standalone/wav_preview.py before.json mid-side-rms-delta.json --compare after.json --format json --include-mid-side-window-rms
```

| Tramas del archivo | beforeMidSideRms | afterMidSideRms | midSideRmsDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.176777, 0.176777)` | `(0.051777, 0.051777)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

La tabla muestra pares Mid y Side, con la segunda fila redondeada a seis decimales. JSON identifica los valores como midLinear y sideLinear. Cada diferencia con signo resta el RMS anterior del posterior. Una ventana estéreo en silencio tiene RMS cero en ambos componentes, y los tres campos son null para una ventana mono.

<a id="compare-midside-peaks-and-rms-together"></a>
#### Comparar juntos los picos y el RMS de Mid y Side

Usa los mismos WAV para comparar las mayores amplitudes absolutas y el RMS de cada ventana. En las tramas 4–5, la señal procesada tiene picos Mid y Side de 0.25 en una sola trama. El RMS es aproximadamente 0.176777 en ambos componentes porque la otra trama está en silencio.

```json
{"method":"compare","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"mid-side-before.wav","after":"mid-side-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect mid-side-before.wav 2 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms > before.json
./example-build/portable_dsp_wav_gain --inspect mid-side-after.wav 2 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms > after.json
python examples/standalone/wav_preview.py before.json mid-side-level-delta.json --compare after.json --format json --include-mid-side-window-peaks --include-mid-side-window-rms
```

| Tramas del archivo | beforeMidSidePeak | afterMidSidePeak | midSidePeakDelta |
| --- | --- | --- | --- |
| 2–3 | `(0.25, 0)` | `(0, 0.25)` | `(-0.25, 0.25)` |
| 4–5 | `(0.125, 0.125)` | `(0.25, 0.25)` | `(0.125, 0.125)` |
| 6 | `(0, 0)` | `(1/65536, 65535/65536)` | `(1/65536, 65535/65536)` |

Los picos y las diferencias del valor posterior menos el anterior se expresan en amplitud lineal, en orden Mid y Side. Para una ventana mono, el pico anterior, el posterior y la diferencia son null.

<a id="compare-stereo-similarity-across-aligned-windows"></a>
### Comparar la similitud estéreo en ventanas alineadas

Compara el producto escalar normalizado de los canales izquierdo y derecho en las mismas tramas de dos WAV. Un valor de 1 indica formas de onda proporcionales con la misma polaridad. −1 indica polaridad opuesta y 0 indica un producto escalar nulo.

```python
import struct
import wave

before = [(4096, 4096), (4096, 4096), (4096, 0), (0, 4096), (4096, 0)]
after = [(4096, -4096), (4096, -4096), (4096, 4096), (4096, 4096), (4096, 4096)]
for name, frames in (("stereo-before.wav", before), ("stereo-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(8) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

Activa includeStereoWindowSimilarity en la solicitud de comparación mediante JSON local o MCP. Para informes guardados, activa la opción de similitud estéreo por ventana tanto al inspeccionar los WAV como al comparar los informes JSON.

```json
{"method":"compare","arguments":{"before":"stereo-before.wav","after":"stereo-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeStereoWindowSimilarity":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"stereo-before.wav","after":"stereo-after.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeStereoWindowSimilarity":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect stereo-before.wav 2 5 --frames-per-window 2 --include-stereo-window-similarity > before.json
./example-build/portable_dsp_wav_gain --inspect stereo-after.wav 2 5 --frames-per-window 2 --include-stereo-window-similarity > after.json
python examples/standalone/wav_preview.py before.json stereo-delta.json --compare after.json --format json --include-stereo-window-similarity
```

| Tramas del archivo | beforeStereoSimilarity | afterStereoSimilarity | stereoSimilarityDelta |
| --- | --- | --- | --- |
| 2–3 | 1 | −1 | −2 |
| 4–5 | 0 | 1 | 1 |
| 6 | `null` | 1 | `null` |

La diferencia es el valor posterior menos el anterior y va de −2 a 2. En una ventana mono o estéreo con un canal silencioso, la similitud es null. Si algún valor es null, la diferencia también es null.

<a id="compare-peak-frame-positions-across-aligned-windows"></a>
### Comparar las posiciones de los picos en ventanas alineadas

Usa el mismo intervalo de tramas y tamaño de ventana en ambos WAV para ver si se movió la muestra de mayor amplitud de un canal. En caso de empate, se elige la primera muestra con la mayor amplitud absoluta. Las posiciones se cuentan desde la trama cero de cada WAV.

```python
import struct
import wave

before = [(500, -500), (-500, 100), (0, 0), (0, 0), (100, 100)]
after = [(0, 500), (500, -500), (0, 700), (0, 0), (100, 0)]
for name, frames in (("peak-before.wav", before), ("peak-after.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(12) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

Activa includeWindowPeakFrames en una solicitud de comparación mediante JSON local o MCP. Si guardas los informes de inspección, activa la opción de posición del pico al inspeccionar ambos WAV y al comparar los informes JSON.

```json
{"method":"compare","arguments":{"before":"peak-before.wav","after":"peak-after.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"peak-before.wav","after":"peak-after.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

```sh
./example-build/portable_dsp_wav_gain --inspect peak-before.wav 3 5 --frames-per-window 2 --include-window-peak-frames > before.json
./example-build/portable_dsp_wav_gain --inspect peak-after.wav 3 5 --frames-per-window 2 --include-window-peak-frames > after.json
python examples/standalone/wav_preview.py before.json peak-frame-delta.json --compare after.json --format json --include-window-peak-frames
```

| Tramas del archivo | beforePeakFrames | afterPeakFrames | peakFrameDelta |
| --- | --- | --- | --- |
| 3–4 | `[3, 3]` | `[4, 3]` | `[1, 0]` |
| 5–6 | `[null, null]` | `[null, 5]` | `[null, null]` |
| 7 | `[7, 7]` | `[7, null]` | `[0, null]` |

Cada par sigue el orden izquierda, derecha. La diferencia es la posición posterior menos la anterior. Un canal silencioso tiene una posición null y la diferencia es null cuando alguna de las dos posiciones es null.

<a id="extract-excerpts-centered-on-both-peaks"></a>
#### Extraer fragmentos centrados en ambos picos

Usa los dos WAV y la comparación MCP anteriores. Los picos del canal izquierdo de la primera ventana están en las tramas 3 y 4. Empieza cada fragmento una trama antes de su pico y extrae tres tramas. La segunda trama de cada WAV nuevo contiene el pico detectado, de modo que puedes comparar los fragmentos con los picos alineados.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-before.wav","destination":"peak-excerpt-before.wav","startFrame":2,"frameCount":3}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"peak-after.wav","destination":"peak-excerpt-after.wav","startFrame":3,"frameCount":3}}
```

```text
Excerpt         First stereo frame    Peak frame (L, R)    Last stereo frame
Before          (0, 0)                (500, -500)         (-500, 100)
After           (0, 500)              (500, -500)         (0, 700)
```

La comparación usa el canal izquierdo para elegir la posición. La extracción conserva ambos canales y puede incluir tramas fuera de la ventana comparada. Para otros WAV, comprueba que existan ambos picos y que cada fragmento completo de tres tramas quepa en su archivo de origen antes de solicitar los mismos fragmentos centrados.

<a id="compare-pcm16-limit-counts-across-aligned-windows"></a>
### Comparar los recuentos de los límites de PCM16 en ventanas alineadas

Usa esta comparación para encontrar en qué ventanas un cambio de ganancia aumenta o reduce las muestras en los límites de PCM16. Los recuentos de −32768 y 32767 se presentan por separado y siguen el orden de canales del archivo. La diferencia con signo es el recuento procesado menos el original.

Inspecciona ambos WAV con el mismo intervalo de tramas y tamaño de ventana y compara los informes guardados en modo JSON. JSON local y MCP pueden medir y comparar ambos WAV en una sola solicitud.

```python
import struct
import wave

before = [(-32768, 32767), (0, -32768), (32767, 0), (32766, -32767), (0, 32767)]
after = [(0, 32767), (32767, -32768), (32767, 32767), (32767, -32768), (0, 32766)]
for name, frames in (("input.wav", before), ("output.wav", after)):
    with open(name, "xb") as file, wave.open(file, "wb") as audio:
        audio.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
        audio.writeframes(bytes(3 * 4) + b"".join(struct.pack("<hh", *frame) for frame in frames))
```

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 3 5 --frames-per-window 2 --include-window-pcm16-limits > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav 3 5 --frames-per-window 2 --include-window-pcm16-limits > after.json
python examples/standalone/wav_preview.py before.json limits-delta.json --compare after.json --format json --include-window-pcm16-limits
```

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

En este ejemplo estéreo medido, la última ventana tiene una sola trama. Cada par muestra el cambio en los recuentos negativo y positivo, en ese orden.

| Tramas del archivo | Canal izquierdo | Canal derecho |
| --- | --- | --- |
| 3–4 | −1, +1 | 0, 0 |
| 5–6 | 0, +1 | +1, +1 |
| 7 | 0, 0 | 0, −1 |

Cada ventana añade beforePcm16Limits, afterPcm16Limits y pcm16LimitsDelta. Estos recuentos describen las muestras de los archivos guardados. Consulta los recuentos de saturación del informe de procesamiento para saber cuántas muestras se saturaron al aplicar la ganancia.

<a id="compare-dc-offset-across-aligned-windows"></a>
### Comparar la componente continua en ventanas alineadas

Compara la amplitud media con signo de cada canal antes y después del procesamiento en las mismas tramas. Los WAV deben tener la misma frecuencia de muestreo y el mismo número de canales. Los valores siguen el orden de los canales del archivo.

```text
File frames   Before stereo means   After stereo means   DC offset change
3–4           -1, 32767/32768       32767/32768, -1       65535/32768, -65535/32768
5–6            0.25, -0.125         0, 0                 -0.25, 0.125
7              1/32768, -1/32768    0, 0                 -1/32768, 1/32768
```

La diferencia es el desplazamiento procesado menos el original. Un cambio de −32768 a 32767 da una diferencia lineal de 65535/32768. Si la última ventana es corta, se usa su número real de tramas.

Para comparar informes guardados, activa el desplazamiento por ventana en ambas inspecciones y usa el script de vista previa en modo JSON. En JSON local o MCP, activa includeWindowDcOffset en la solicitud de comparación.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 3 5 --frames-per-window 2 --include-window-dc-offset > before.json
./example-build/portable_dsp_wav_gain --inspect output.wav 3 5 --frames-per-window 2 --include-window-dc-offset > after.json
python examples/standalone/wav_preview.py before.json dc-delta.json --compare after.json --format json --include-window-dc-offset
```

```json
{"method":"compare","arguments":{"before":"input.wav","after":"output.wav","startFrame":3,"frameCount":5,"framesPerWindow":2,"includeWindowDcOffset":true}}
```

```json
{"beforeDcOffsetLinear":[0.25,-0.125],"afterDcOffsetLinear":[0,0],"dcOffsetDeltaLinear":[-0.25,0.125]}
```

<a id="check-local-bias-after-removing-the-whole-file-offset"></a>
#### Comprobar el sesgo local tras eliminar el desplazamiento de todo el archivo

Crea este WAV estéreo de cinco tramas en la carpeta de audio de MCP local. Las dos primeras ventanas tienen desplazamientos de continua diferentes. Elimina el desplazamiento de todo el WAV y compara el original y el WAV devuelto en ventanas alineadas.

```python
import struct
import wave

with wave.open("changing-offset.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, 17408, -7168, 15360, -9216, 12288, -6144))
```

```json
{"name":"portable_dsp_wav_remove_dc_offset","arguments":{"source":"changing-offset.wav","destination":"centered.wav"}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"changing-offset.wav","after":"centered.wav","framesPerWindow":2,"includeWindowDcOffset":true}}
```

```text
File frames    Before DC (Left, Right)    After DC (Left, Right)
0–1              0.25,  -0.125             -0.125,  0.0625
2–3              0.5,   -0.25               0.125, -0.0625
4                0.375, -0.1875             0,      0
Whole WAV        0.375, -0.1875             0,      0
```

La media de todo el archivo llega a cero en ambos canales. En las dos primeras ventanas quedan desplazamientos de signo opuesto. La última ventana contiene una trama y queda centrada exactamente.

<a id="extract-a-pcm-frame-range-to-a-new-wav"></a>
### Extraer un intervalo PCM a un WAV nuevo

El comando exporta el intervalo de un WAV mono o estéreo en PCM16 o PCM24 empaquetado. Conserva los bytes de las muestras, su profundidad, la frecuencia de muestreo y el orden de canales. Escribe una cabecera PCM estándar y omite los bloques auxiliares. Si los datos ocupan un número impar de bytes, añade un byte de relleno fuera de los datos de audio. CLI, JSON local y MCP devuelven `sampleBits: 24` para un fragmento PCM24.

```sh
./example-build/portable_dsp_wav_gain --extract input.wav excerpt.wav 4095 3
```

El comando recibe el fotograma inicial, numerado desde cero, y el número de fotogramas. Este ejemplo incluye del 4095 al 4097. Un intervalo de longitud cero puede empezar al final del archivo. Las solicitudes fuera de rango y los destinos existentes se rechazan.

```json
{"operation":"extract","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":3,"startFrame":4095,"sourceFrames":4100}
```

Usa el comando de descripción para consultar el formato admitido y los parámetros de fotogramas.

```sh
./example-build/portable_dsp_wav_gain --describe-extraction
```

Para extraer con el adaptador JSON local, indica los nombres de origen y destino dentro del directorio de audio configurado. En MCP, pasa los mismos argumentos a la herramienta indicada debajo de la solicitud. Ambos adaptadores devuelven el nombre del WAV nuevo y el resultado de la extracción.

```json
{"method":"extract","arguments":{"source":"input.wav","destination":"excerpt.wav","startFrame":4095,"frameCount":3}}
```

```text
portable_dsp_wav_extract
```

<a id="normalize-a-wav-to-a-target-peak"></a>
### Normalizar un WAV a un pico objetivo

El comando y MCP también aceptan WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits si el byte bajo de cada muestra es cero. El pico se mide con los 24 bits válidos. La salida es PCM24 empaquetado con la frecuencia de muestreo, el número de canales y la cantidad de tramas originales. El resultado incluye `sampleBits: 24` y `sourceContainerBits: 32`.

El comando independiente mide el valor absoluto máximo de las muestras PCM de todos los canales y aplica una sola ganancia lineal al archivo completo. Indica un objetivo de 0 a 1. La misma ganancia en cada canal conserva sus niveles relativos, salvo por el redondeo y el recorte de PCM.

```sh
./example-build/portable_dsp_wav_gain --normalize input.wav normalized.wav 0.75
./example-build/portable_dsp_wav_gain --describe-normalization
```

El resultado indica el pico solicitado, los picos medidos de entrada y salida, la ganancia y el número de muestras recortadas. Las entradas vacías o silenciosas usan ganancia unitaria y tienen un pico de salida de cero. La salida conserva la profundidad de bits en PCM16 y PCM24 empaquetado, en mono o estéreo. Con un objetivo de 1, los extremos son −32 768 y +32 767 para PCM16, y −8 388 608 y +8 388 607 para PCM24. Un archivo PCM24 con solo muestras positivas tiene un pico de salida máximo de 1 − 2⁻²³. El resultado de PCM24 incluye `sampleBits: 24`.

```json
{"operation":"normalize","resultVersion":1,"sampleRateHz":48000,"channels":2,"frames":4100,"targetPeakLinear":0.75,"sourcePeakLinear":0.5,"outputPeakLinear":0.75,"linearGain":1.5,"clippedSamples":0}
```

En el adaptador JSON local, envía `describe_normalization` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"normalize","arguments":{"source":"input.wav","destination":"normalized.wav","targetPeakLinear":0.75}}
```

El servidor MCP local publica `portable_dsp_wav_normalize` si el ejecutable admite esta operación. Ambos adaptadores aceptan nombres de archivos WAV del directorio de audio configurado y devuelven el nombre del archivo nuevo en `artifact` y los niveles medidos en `audioResult`. Si el objetivo no es válido, se devuelve `invalid_target_peak`. Si el destino ya existe, se devuelve `output_open` y se conserva el contenido original.

<a id="compare-levels-after-normalization"></a>
### Comparar los niveles tras la normalización

Para reproducir el ejemplo de MCP, crea este WAV estéreo de cuatro fotogramas en el directorio de audio configurado. Usa un nombre de destino que todavía no exista.

```python
import struct
import wave

with wave.open("normalize-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<8h", 16384, -32768, -16384, 0, 0, 0, 0, 0))
```

Después de inicializar la conexión MCP local, envía estos parámetros en la primera llamada a la herramienta.

```json
{"name":"portable_dsp_wav_normalize","arguments":{"source":"normalize-source.wav","destination":"normalized.wav","targetPeakLinear":0.5}}
```

Si la llamada tiene éxito, toma el nombre del archivo del resultado estructurado y úsalo como segunda entrada de la comparación. En este ejemplo, la segunda llamada usa dos fotogramas por ventana y solicita los niveles RMS del archivo completo.

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"normalize-source.wav","after":"normalized.wav","framesPerWindow":2,"includeRms":true}}
```

En la primera ventana, el pico izquierdo baja de 0.5 a 0.25 y el derecho de 1 a 0.5. La segunda ventana sigue en silencio. Los niveles RMS del archivo completo se reducen a la mitad en ambos canales.

<a id="fade-the-beginning-and-end-of-a-wav"></a>
### Aplicar fundidos al inicio y al final de un WAV

El comando y MCP aceptan WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits cuando el byte bajo de cada muestra es cero. El fundido mantiene la frecuencia de muestreo, los canales y las posiciones de las tramas, y escribe PCM24 empaquetado. El resultado incluye `sampleBits: 24` y `sourceContainerBits: 32`. Con las mismas duraciones, ambas codificaciones PCM24 de entrada producen las mismas muestras.

Aplica fundidos lineales a un WAV mono o estéreo en PCM16 o PCM24 empaquetado. Ambos canales usan la misma ganancia en cada trama. La salida conserva la profundidad de bits. Un resultado PCM24 incluye `sampleBits: 24` y el pico medido de las muestras escritas.

```sh
./example-build/portable_dsp_wav_gain --fade input.wav faded.wav 5 9
./example-build/portable_dsp_wav_gain --describe-fade
```

Cada cantidad incluye ambos extremos del fundido. Cero omite ese fundido. Cada fundido activo necesita al menos dos fotogramas y la suma debe caber en la entrada. El esquema muestra las ganancias de los fotogramas iniciales y finales de un WAV de 4 100 fotogramas.

```text
frame   0     1     2     3     4   …   4091  4092  …  4095  4096  …  4099
gain    0     0.25  0.50  0.75  1   …   1     0.875 …  0.50  0.375 …  0
```

El comando crea un WAV nuevo y devuelve los recuentos de fotogramas y el pico de salida medido. Si un recuento no es válido, se devuelve `invalid_fade_frames`. Si el destino ya existe, se devuelve `output_open` y se conserva el contenido original.

En el adaptador JSON local, envía `describe_fade` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"fade","arguments":{"source":"input.wav","destination":"faded.wav","fadeInFrames":5,"fadeOutFrames":9}}
```

El servidor MCP local ofrece `portable_dsp_wav_fade` si el ejecutable lo admite. La respuesta devuelve el nombre del archivo generado en `artifact.name` y el pico medido en `audioResult.outputPeakLinear`. Usa el nombre devuelto para inspeccionar la salida o compararla con el original.

<a id="extract-a-clip-and-fade-its-edges"></a>
### Extraer un fragmento y aplicar fundidos a sus extremos

Crea este WAV PCM16 estéreo de ocho fotogramas en el directorio de audio configurado. Usa nombres que todavía no existan para el fragmento y el resultado con fundidos.

```python
import struct
import wave

samples = (30000, -30000, 16000, -8000, 12000, -4000, 8000, -12000,
           4000, -16000, -8000, 12000, -12000, 8000, -30000, 30000)
with wave.open("excerpt-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<16h", *samples))
```

Después de inicializar la conexión MCP local, extrae con esta llamada los fotogramas 1 a 6 del archivo de origen. Los índices empiezan en cero.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"excerpt-source.wav","destination":"excerpt.wav","startFrame":1,"frameCount":6}}
```

Si la llamada tiene éxito, toma el nombre del fragmento de `structuredContent.artifact.name` y pásalo como entrada para los fundidos. Las longitudes se aplican al fragmento de seis fotogramas.

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"excerpt.wav","destination":"faded-excerpt.wav","fadeInFrames":3,"fadeOutFrames":3}}
```

El primer y el último fotograma del fragmento quedan en silencio. Ambos canales siguen la misma secuencia de ganancias: 0, 0.5, 1, 1, 0.5, 0. El original y el fragmento se conservan como archivos separados.

<a id="convert-a-stereo-wav-to-mono"></a>
### Convertir un WAV estéreo a mono

El comando y MCP aceptan también WAV estéreo WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits si el byte bajo de cada muestra es cero. Promedian las muestras de 24 bits y escriben PCM24 mono empaquetado. El resultado incluye `sampleBits: 24` y `sourceContainerBits: 32`.

La mezcla a mono admite WAV estéreo PCM16 o PCM24 empaquetado. La salida conserva la profundidad de bits, la frecuencia de muestreo y el número de tramas. El resultado PCM24 incluye `sampleBits: 24`.

```sh
./example-build/portable_dsp_wav_gain --downmix input.wav mono.wav
./example-build/portable_dsp_wav_gain --describe-downmix
```

Cada muestra de salida es la media aritmética de las muestras izquierda y derecha. Los valores a medio camino se redondean alejándose de cero. Las señales iguales conservan su nivel y las señales de igual magnitud y signo opuesto se cancelan.

```text
 L      R       (L + R) / 2  →  PCM16
 8192    8192       8192        8192
 8192       0       4096        4096
 8192   -8192          0           0
 2000    2001       2000.5      2001
-2000   -2001      -2000.5     -2001
```

El comando crea un WAV nuevo y devuelve los números de canales y el pico medido de salida. Si la entrada es mono, se devuelve `unsupported_wave`. Si el destino ya existe, se devuelve `output_open` y se conserva el contenido original.

En el adaptador JSON local, envía `describe_downmix` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"downmix","arguments":{"source":"input.wav","destination":"mono.wav"}}
```

El servidor MCP local ofrece `portable_dsp_wav_downmix` si el ejecutable lo admite. El resultado indica dos canales de entrada y uno de salida, además del nombre del archivo generado y el pico medido de salida.

<a id="export-one-channel-of-a-stereo-wav"></a>
### Exportar un canal de un WAV estéreo

La selección de canal también acepta 24 bits válidos en un contenedor de 32 bits si el byte bajo de cada muestra es cero en ambos canales. Copia el canal seleccionado a PCM24 empaquetado y devuelve `sourceContainerBits: 32`.

Selecciona el canal izquierdo o derecho de un WAV estéreo PCM16 o PCM24 empaquetado. La salida mono conserva las muestras elegidas, su profundidad de bits, la frecuencia de muestreo y el número de tramas. El resultado PCM24 incluye `sampleBits: 24`.

```sh
./example-build/portable_dsp_wav_gain --select-channel stereo.wav left.wav left
./example-build/portable_dsp_wav_gain --select-channel stereo.wav right.wav right
./example-build/portable_dsp_wav_gain --describe-channel-selection
```

```text
stereo PCM16   (8192, -4096)    (-8192, 1024)
left.wav        8192           -8192
right.wav      -4096            1024
```

El resultado indica el canal seleccionado y su pico medido. Un nombre de canal desconocido devuelve `invalid_channel`. Una entrada mono devuelve `unsupported_wave`.

En el adaptador JSON local, envía `describe_channel_selection` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"selectChannel","arguments":{"source":"stereo.wav","destination":"left.wav","sourceChannel":"left"}}
```

Pasa los mismos argumentos a `portable_dsp_wav_select_channel` por MCP. La respuesta contiene el nombre del WAV generado y el canal seleccionado en `audioResult.sourceChannel`.

<a id="join-two-mono-wav-files-as-stereo"></a>
### Combinar dos WAV mono en un archivo estéreo

Combina dos WAV mono PCM16 o dos WAV mono PCM24 con la misma frecuencia de muestreo y el mismo número de tramas. Cada PCM24 puede estar empaquetado o usar un contenedor de 32 bits con 24 bits válidos y el byte bajo en cero. La primera entrada va a la izquierda y la segunda a la derecha. La salida PCM24 empaquetada conserva las muestras y sus posiciones, devuelve `sampleBits: 24` e indica `leftSourceContainerBits: 32` o `rightSourceContainerBits: 32` según la entrada.

```sh
./example-build/portable_dsp_wav_gain --join-stereo left.wav right.wav stereo.wav
./example-build/portable_dsp_wav_gain --describe-stereo-join
```

```text
left.wav       8192   -8192
right.wav     -4096    1024
stereo.wav    (8192, -4096)   (-8192, 1024)
```

El comando devuelve la frecuencia de muestreo, el número de canales y el número de fotogramas. Si las entradas difieren en frecuencia de muestreo, número de tramas o profundidad de bits, devuelve `incompatible_waves`. Una entrada estéreo devuelve `unsupported_wave`. El comando usa un destino nuevo y devuelve `output_limit` si el resultado estéreo excede un límite del encabezado RIFF.

En el adaptador JSON local, envía `describe_stereo_join` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar dos archivos.

```json
{"method":"joinStereo","arguments":{"left":"left.wav","right":"right.wav","destination":"stereo.wav"}}
```

Pasa los mismos argumentos a `portable_dsp_wav_join_stereo` por MCP. Los nombres de ambas entradas y de la salida deben corresponder a archivos del directorio de audio configurado.

<a id="split-and-rejoin-a-stereo-wav-with-mcp"></a>
### Separar y volver a unir un WAV estéreo con MCP

Crea el WAV estéreo de cuatro fotogramas del [ejemplo de normalización](#compare-levels-after-normalization). Inicializa la conexión MCP local y elige nombres nuevos para los tres archivos de salida.

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-left.wav","sourceChannel":"left"}}
```

```json
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"normalize-source.wav","destination":"split-right.wav","sourceChannel":"right"}}
```

Si cada llamada tiene éxito, lee el lado en `structuredContent.audioResult.sourceChannel` y el nombre del archivo en `structuredContent.artifact.name`. Usa esos datos para completar los argumentos izquierdo y derecho de la unión.

```json
{"name":"portable_dsp_wav_join_stereo","arguments":{"left":"split-left.wav","right":"split-right.wav","destination":"rejoined.wav"}}
```

Una vez terminada la unión, comprueba el número de canales, el ancho de muestra, la frecuencia de muestreo, el número de fotogramas y las muestras PCM.

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("rejoined.wav", "rb") as rejoined:
    assert source.getparams()[:4] == rejoined.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == rejoined.readframes(rejoined.getnframes())
```

<a id="append-one-wav-after-another"></a>
### Añadir un WAV detrás de otro

Concatena dos WAV PCM16 o dos PCM24 con la misma frecuencia de muestreo y número de canales. Cada entrada PCM24 puede estar empaquetada o usar un contenedor de 32 bits con 24 bits válidos y el byte bajo en cero. La salida conserva los valores PCM24 en formato empaquetado y devuelve `sampleBits: 24` y `firstSourceContainerBits: 32` o `secondSourceContainerBits: 32` para cada entrada aplicable. `firstFrames` indica dónde comienza el segundo archivo.

```sh
./example-build/portable_dsp_wav_gain --concatenate first.wav second.wav combined.wav
./example-build/portable_dsp_wav_gain --describe-concatenation
```

```text
first.wav      [0  …  4096]
second.wav                  [0  …  5]
combined.wav   [0  …  4096][4097 … 4102]
```

La respuesta indica el número de fotogramas de cada entrada y el total. En este ejemplo, el segundo archivo empieza en el fotograma 4097 de la salida. Si difieren la frecuencia de muestreo, el número de canales o la profundidad de bits, se devuelve `incompatible_waves`.

En el adaptador JSON local, envía `describe_concatenation` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar dos archivos.

```json
{"method":"concatenate","arguments":{"first":"first.wav","second":"second.wav","destination":"combined.wav"}}
```

Pasa los mismos argumentos a `portable_dsp_wav_concatenate` por MCP. El nombre del archivo de salida está en `artifact.name`. El valor de `audioResult.firstFrames` indica el fotograma de salida, contado desde cero, en el que empieza el segundo archivo. Una entrada de cero fotogramas no añade muestras.

<a id="reverse-a-wav-in-time"></a>
### Invertir un WAV en el tiempo

Invierte el orden de las tramas de un WAV mono o estéreo en PCM16 o PCM24. Conserva los valores de las muestras, el orden de canales, la frecuencia de muestreo y el número de tramas. PCM24 puede llegar empaquetado o en un contenedor de 32 bits con el byte bajo de cada muestra en cero. La salida PCM24 empaquetada devuelve `sampleBits: 24` y, para la entrada de 32 bits, `sourceContainerBits: 32`. Si los datos ocupan un número impar de bytes, se añade relleno RIFF fuera de los datos de audio.

```sh
./example-build/portable_dsp_wav_gain --reverse input.wav reversed.wav
./example-build/portable_dsp_wav_gain --describe-reverse
```

```text
input.wav      (8192, -4096)  (-8192, 1024)  (0, 0)
reversed.wav   (0, 0)         (-8192, 1024)  (8192, -4096)
```

Invertir de nuevo el resultado recupera las muestras PCM originales. También se admite un WAV de cero fotogramas.

En el adaptador JSON local, envía `describe_reverse` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"reverse","arguments":{"source":"input.wav","destination":"reversed.wav"}}
```

Pasa los mismos argumentos a `portable_dsp_wav_reverse` por MCP. Usa el nombre del WAV generado como entrada de una segunda inversión para recuperar el orden original de las muestras.

<a id="add-silence-to-the-ends-of-a-wav"></a>
### Añadir silencio a los extremos de un WAV

Añade tramas de silencio antes y después de un WAV mono o estéreo PCM16 o PCM24. Cero omite ese extremo. El resultado conserva los valores de las muestras, la frecuencia de muestreo y el orden de canales. PCM24 puede llegar empaquetado o en un contenedor de 32 bits con el byte bajo de cada muestra en cero. Ambos casos producen PCM24 empaquetado y devuelven `sampleBits: 24`, con `sourceContainerBits: 32` para la entrada de 32 bits. Extrae `sourceFrames` desde `prefixFrames` para recuperar las muestras originales.

```sh
./example-build/portable_dsp_wav_gain --pad-silence input.wav padded.wav 7 4100
./example-build/portable_dsp_wav_gain --describe-padding
```

```text
input.wav         [source PCM]
padded.wav   [7 silent][source PCM][4100 silent]
```

El resultado indica el número de fotogramas de origen, ambas longitudes de relleno y el total. El relleno inicial indica la posición de salida, contada desde cero, del primer fotograma de origen. Una entrada vacía permite crear un WAV que contiene solo silencio.

En el adaptador JSON local, envía `describe_padding` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"padSilence","arguments":{"source":"input.wav","destination":"padded.wav","prefixFrames":7,"suffixFrames":4100}}
```

Pasa los mismos argumentos a `portable_dsp_wav_pad_silence` por MCP. El resultado indica el nombre del archivo nuevo, el fotograma en el que empieza el audio original dentro de él y el número original de fotogramas.

<a id="recover-the-original-frames-after-adding-silence"></a>
### Recuperar los fotogramas originales tras añadir silencio

Crea el WAV estéreo de cuatro fotogramas del [ejemplo de normalización](#compare-levels-after-normalization). Inicializa la conexión MCP local y añade dos fotogramas de silencio antes del fragmento y uno después.

```json
{"name":"portable_dsp_wav_pad_silence","arguments":{"source":"normalize-source.wav","destination":"padded.wav","prefixFrames":2,"suffixFrames":1}}
```

Lee el nombre del archivo en `structuredContent.artifact.name`. Configura el inicio de la extracción con `audioResult.prefixFrames` y el número de fotogramas con `audioResult.sourceFrames`. Así se conservan los fotogramas silenciosos que ya formaban parte del archivo de origen.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"padded.wav","destination":"restored.wav","startFrame":2,"frameCount":4}}
```

La extracción devuelve cuatro fotogramas a partir del fotograma 2 del WAV de siete fotogramas. Compara el PCM decodificado y el formato de audio con el original.

```python
import wave

with wave.open("normalize-source.wav", "rb") as source, wave.open("restored.wav", "rb") as restored:
    assert source.getparams()[:4] == restored.getparams()[:4] == (2, 2, 48000, 4)
    assert source.readframes(source.getnframes()) == restored.readframes(restored.getnframes())
```

<a id="invert-the-polarity-of-a-wav"></a>
### Invertir la polaridad de un WAV

Invierte el signo de las muestras PCM16 o PCM24 en los canales seleccionados. Usa `all` para todos los canales, o `left` y `right` para un canal estéreo. Conserva la frecuencia de muestreo, el número de tramas y el orden de canales. PCM24 puede llegar empaquetado o en un contenedor de 32 bits con el byte bajo de cada muestra en cero. La salida PCM24 empaquetada devuelve `sampleBits: 24` y, para la entrada de 32 bits, `sourceContainerBits: 32`.

```sh
./example-build/portable_dsp_wav_gain --invert-polarity input.wav inverted.wav right
./example-build/portable_dsp_wav_gain --describe-polarity
```

```text
input.wav      (8192, -32768)   (-8192, 1024)
inverted.wav   (8192,  32767)   (-8192, -1024)
```

PCM16 tiene un intervalo asimétrico. Al invertir −32768, el resultado se limita a 32767 y se cuenta esa muestra saturada. Una segunda inversión la convierte en −32767. Para PCM24, la secuencia correspondiente es −8 388 608 → +8 388 607 → −8 388 607.

En el adaptador JSON local, `describe_polarity` devuelve el esquema de entrada. La siguiente solicitud invierte el canal derecho.

```json
{"method":"invertPolarity","arguments":{"source":"input.wav","destination":"inverted.wav","sourceChannel":"right"}}
```

En MCP, `portable_dsp_wav_invert_polarity` acepta los mismos argumentos y devuelve el nombre del nuevo WAV. `audioResult.saturatedSamples` indica el número de muestras saturadas.

<a id="check-cancellation-after-a-polarity-inversion"></a>
#### Comprobar la cancelación tras invertir la polaridad

Crea un WAV PCM16 estéreo de 48 kHz llamado equal-channels.wav con las tres tramas de abajo. Invierte el canal derecho y usa el nombre devuelto por la primera herramienta como entrada de la segunda.

```text
equal-channels.wav   (8192, 8192)   (-32768, -32768)   (-1024, -1024)
opposite.wav         (8192,-8192)   (-32768,  32767)   (-1024,  1024)
residual.wav          0             -1                 0
```

```json
{"name":"portable_dsp_wav_invert_polarity","arguments":{"source":"equal-channels.wav","destination":"opposite.wav","sourceChannel":"right"}}
```

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"opposite.wav","destination":"residual.wav"}}
```

La primera y la tercera trama se cancelan. En la trama que alcanza el límite de PCM16, la suma de ambos canales es −1. El promedio mono es −0,5 y se redondea a −1.

<a id="measure-dc-offset-in-a-wav"></a>
### Medir el desplazamiento de CC de un WAV

El desplazamiento de CC es la amplitud media con signo de cada canal. Sirve para comprobar cuánto se aleja del cero el centro de la señal. En PCM16, la inspección divide la suma de las muestras entre el número de fotogramas y entre 32768.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --include-dc-offset
./example-build/portable_dsp_wav_gain --inspect input.wav 4094 5 --frames-per-window 2 --include-dc-offset
```

La opción añade `dcOffsetLinear` a cada canal en `levels`. Mide el intervalo seleccionado o todo el archivo si se omite el intervalo. Una selección de cero fotogramas devuelve cero. Las ventanas del ejemplo siguen indicando picos.

```text
PCM16       -4096      0     8192    16384
linear     -0.125      0    0.250    0.500
mean         0.15625
```

En JSON local, configura `includeDcOffset` en los argumentos de inspección.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4094,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true}}
```

Pasa los mismos argumentos a `portable_dsp_wav_inspect` por MCP. La opción aparece en el esquema de entrada cuando el ejecutable admite la medición del desplazamiento de CC. Usa true para obtener la media con signo de cada canal.

<a id="measure-dc-offset-across-successive-windows"></a>
#### Medir la componente continua en ventanas sucesivas

Un desplazamiento positivo en una parte de una grabación puede cancelar otro negativo en la media de todo el intervalo. Mide cada ventana para ver dónde cambia el desplazamiento.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-dc-offset --include-window-dc-offset
```

```text
File frames   Left samples     Right samples     dcOffsetLinear (Left, Right)
4–5            8192, 8192      -4096, -4096                [0.25, -0.125]
6–7           -8192, -8192      4096, 4096                [-0.25, 0.125]
8                 0                0                      [0, 0]
4–8 (whole range)                                         [0, 0]
```

Cada ventana devuelve amplitudes lineales medias con signo en el orden de los canales del archivo. La última ventana corta usa su número real de tramas. Un intervalo vacío no devuelve ventanas.

En JSON local o MCP, indica un framesPerWindow positivo y activa includeWindowDcOffset. La opción includeDcOffset también devuelve la media de todo el intervalo seleccionado.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
```

<a id="center-an-excerpt-with-a-local-dc-offset"></a>
#### Centrar un fragmento con un desplazamiento de continua local

Crea este WAV estéreo en la carpeta de audio del servidor MCP local. Las dos primeras ventanas tienen desplazamientos de continua opuestos y sus medias se cancelan en la medición de todo el archivo.

```python
import struct
import wave

with wave.open("varying-bias.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 9216, -3072, 7168, -5120, -7168, 5120, -9216, 3072, 0, 0))
```

Inspecciona las ventanas y elige la que tiene desplazamiento positivo en el canal izquierdo. Usa su inicio y longitud para extraerla. Pasa el nombre devuelto a la herramienta de eliminación de continua y después inspecciona el archivo corregido.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"varying-bias.wav","framesPerWindow":2,"includeDcOffset":true,"includeWindowDcOffset":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"varying-bias.wav","destination":"biased-clip.wav","startFrame":0,"frameCount":2}}
{"name":"portable_dsp_wav_remove_dc_offset","arguments":{"source":"biased-clip.wav","destination":"centered-clip.wav"}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"centered-clip.wav","includeDcOffset":true}}
```

```text
Whole-file DC    [0, 0]
Selected DC      [0.25, -0.125]
Corrected DC     [0, 0]
Corrected PCM16  (1024, 1024), (-1024, -1024)
```

En el fragmento corregido, la señal sigue variando alrededor de cero y no se recorta ninguna muestra. El archivo original y el fragmento sin corregir quedan disponibles como WAV separados.

<a id="count-pcm16-limit-samples-in-a-wav"></a>
### Contar las muestras en los límites de PCM16 en un WAV

Usa esta inspección para saber cuántas veces una grabación alcanza cada límite de PCM16. Las muestras en los límites pueden ser válidas. Estos recuentos por sí solos no permiten determinar si un proceso anterior recortó la grabación.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-pcm16-limits
```

```text
Frame        0        1        2         -32768 count    32767 count
Left    -32768    32767    32766              1              1
Right        0   -32768   -32767              1              0
```

Se mide el intervalo seleccionado o todo el archivo si no se especifica un intervalo. Los canales se devuelven en el orden del archivo. Un intervalo vacío da recuentos de cero. Los datos por ventana siguen indicando los picos.

```json
[{"negativeSamples":1,"positiveSamples":1},{"negativeSamples":1,"positiveSamples":0}]
```

Cada entrada anterior corresponde al campo `levels[].pcm16Limits` del canal en cuestión. El adaptador JSON local acepta la siguiente solicitud.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includePcm16Limits":true}}
```

Usa los mismos argumentos con la herramienta de inspección MCP. Consulta el esquema de entrada para comprobar si la opción está disponible al usar un ejecutable anterior con cualquiera de los adaptadores.

<a id="count-pcm16-endpoint-samples-across-successive-windows"></a>
#### Contar muestras en los límites de PCM16 en ventanas sucesivas

Inspecciona las ventanas para localizar concentraciones de muestras en cualquiera de los límites numéricos. Los recuentos describen las muestras almacenadas. Una grabación puede tener muestras válidas en los límites. Para saber si una operación produjo recorte, consulta su resultado.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 5 --frames-per-window 2 --include-window-pcm16-limits
```

```text
Frames   Left samples       Right samples       Left (−,+)   Right (−,+)
0–1      -32768, 32767      32766, -32768          (1, 1)       (1, 0)
2–3           0, -32767         0, 32767           (0, 0)       (0, 1)
4        -32768             32767                  (1, 0)       (0, 1)
```

El array opcional pcm16Limits de cada ventana sigue el orden de los canales del archivo. Para cada canal, negativeSamples cuenta −32768 y positiveSamples cuenta 32767. Si la última ventana es más corta, solo cuenta las tramas restantes.

Indica un framesPerWindow positivo y activa includeWindowPcm16Limits en JSON local o MCP. Activa también includePcm16Limits para obtener los totales del intervalo seleccionado.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":5,"framesPerWindow":2,"includeWindowPcm16Limits":true}}
```

<a id="compare-pcm16-endpoints-by-window-after-applying-gain"></a>
#### Comparar los límites de PCM16 por ventana tras aplicar ganancia

Crea este WAV mono en la carpeta de audio de MCP local. Aplica la ganancia y compara el WAV original y el procesado en dos ventanas de tres tramas.

```python
import struct
import wave

with open("gain-windows.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 16384, 0, 0, 20000, -32768, 0))
```

Pasa artifact.name de la respuesta de ganancia como after en la solicitud de comparación. La comparación devuelve los recuentos de muestras en los límites antes y después del procesamiento y sus diferencias con signo.

```json
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-windows.wav","destination":"gain-windows-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"gain-windows.wav","after":"gain-windows-output.wav","framesPerWindow":3,"includeWindowPcm16Limits":true}}
```

```text
Frames   Input PCM16          Output PCM16          Endpoints (−,+) before → after   Delta
0–2      16384,     0, 0      32767,     0, 0             (0,0) → (0,1)               (0,+1)
3–5      20000, -32768, 0     32767, -32768, 0            (1,0) → (1,1)               (0,+1)
```

El informe de ganancia cuenta 2 muestras recortadas en todo el archivo. El WAV guardado contiene 3 muestras en los límites de PCM16. En la primera ventana, la ganancia lleva 16384 exactamente a 32767. En la segunda, lleva 20000 y −32768 más allá de los límites y las recorta.

<a id="inspect-before-and-after-applying-gain"></a>
#### Inspeccionar antes y después de aplicar ganancia

Para comparar los dos recuentos, crea un WAV PCM16 mono de tres tramas e inicializa la conexión MCP local.

```python
import struct
import wave

with wave.open("gain-limits.wav", "wb") as output:
    output.setparams((1, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<3h", -32768, 16384, 20000))
```

Inspecciona el WAV, aplica la ganancia y después inspecciona el WAV generado. Usa el nombre de archivo devuelto por la herramienta de ganancia como entrada de la última llamada.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"gain-limits.wav","includePcm16Limits":true}}
{"name":"portable_dsp_wav_gain","arguments":{"source":"gain-limits.wav","destination":"gain-limits-output.wav","linearGain":1.99993896484375}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"gain-limits-output.wav","includePcm16Limits":true}}
```

```text
Input sample     After gain and PCM16 conversion    Clipped by gain
     -32768                  -32768                       yes
      16384                   32767                       no
      20000                   32767                       yes
```

La entrada tiene una muestra en un límite y la salida tiene tres. La operación indica dos muestras recortadas, porque con esta ganancia 16384 llega exactamente a 32767.

<a id="compare-the-left-and-right-channels-of-a-wav"></a>
### Comparar los canales izquierdo y derecho de un WAV

Comprueba las muestras PCM16 estéreo alineadas antes de convertir una mezcla a mono. La medición abarca todo el intervalo seleccionado o el archivo entero por defecto. Cada ventana informa de su propio pico.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-stereo-similarity
```

```text
Left samples       Right samples      stereoSimilarity
 8192, -8192         8192, -8192             1
 8192, -8192        -8192,  8192            -1
 8192, -8192         8192,  8192             0
 8192, -8192            0,     0          null
```

El valor es la suma de los productos de cada par de muestras dividida por la raíz cuadrada del producto de las energías de ambos canales. La energía de cada canal es la suma de los cuadrados de sus muestras. El cálculo conserva cualquier componente continua y compara muestras de la misma trama.

Un valor cercano a −1 indica polaridad opuesta entre formas de onda similares y advierte de una posible cancelación al mezclar en mono. Cero indica que los productos suman cero en el intervalo. Una entrada mono, un intervalo vacío o un canal en silencio devuelven null.

Envía la siguiente solicitud al adaptador JSON local. Usa los mismos argumentos con la herramienta de inspección MCP. Ambos publican esta opción si el ejecutable la admite.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeStereoSimilarity":true}}
```

<a id="compare-stereo-similarity-across-successive-windows"></a>
#### Comparar la similitud estéreo en ventanas sucesivas

Comprueba si la polaridad de los canales cambia de alineada a opuesta durante una grabación. Cada ventana compara muestras de la misma trama con el mismo producto escalar normalizado que la medición de todo el intervalo.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-stereo-similarity --include-stereo-window-similarity
```

```text
File frames    Left samples     Right samples    stereoSimilarity
5–6            8192, -8192      8192, -8192               1
7–8            8192, -8192     -8192,  8192              -1
9              8192                 0                   null
5–9 (whole range)                                         0
```

El campo opcional stereoSimilarity de cada ventana va de −1 a 1. Un canal silencioso o una entrada mono devuelve null. Un intervalo vacío no tiene ventanas. La última ventana usa solo sus tramas reales.

La solicitud siguiente devuelve tanto el valor de todo el intervalo como los valores por ventana. Usa los mismos argumentos con JSON local o MCP.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
```

<a id="preview-an-opposite-polarity-window-in-mono"></a>
#### Previsualizar en mono una ventana de polaridad opuesta

Crea el siguiente WAV estéreo de cinco tramas en la carpeta de audio del servidor MCP local. Las primeras dos tramas coinciden, las siguientes dos tienen polaridad opuesta y la última solo tiene señal en el canal izquierdo.

```python
import struct
import wave

with wave.open("polarity-change.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<10h", 8192, 8192, -8192, -8192, 8192, -8192, -8192, 8192, 8192, 0))
```

Inspecciona el archivo entero y encuentra la ventana con similitud negativa. Usa su inicio y longitud para extraerla. Después, pasa el nombre del extracto estéreo devuelto a la mezcla mono.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"polarity-change.wav","framesPerWindow":2,"includeStereoSimilarity":true,"includeStereoWindowSimilarity":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"polarity-change.wav","destination":"negative-window.wav","startFrame":2,"frameCount":2}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"negative-window.wav","destination":"mono-preview.wav"}}
```

```text
Similarity, whole file       0
Similarity, by window        [1, -1, null]
Stereo excerpt, PCM16        (8192, -8192), (-8192, 8192)
Mono preview, PCM16          [0, 0]
```

El resultado de todo el archivo combina ambas polaridades. La previsualización aísla las dos tramas cuyas muestras se cancelan al promediarse. El extracto y la previsualización se guardan en archivos distintos.

<a id="verify-a-polarity-correction-before-mixing-to-mono"></a>
#### Verificar una corrección de polaridad antes de mezclar en mono

El ejemplo copia la misma señal en ambos canales e invierte deliberadamente el derecho. En otro material, usa la configuración de grabación y una escucha de prueba para decidir qué canal invertir.

```python
import struct
import wave

with open("opposed-pair.wav", "xb") as file, wave.open(file, "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 8192, -8192, -4096, 4096, 0, 0))
```

Invierte explícitamente el canal derecho mediante MCP y compara los WAV original y corregido en ventanas de dos tramas. Usa artifact.name, devuelto por la inversión, como after de la comparación y como fuente de la mezcla mono corregida.

```json
{"name":"portable_dsp_wav_invert_polarity","arguments":{"source":"opposed-pair.wav","destination":"aligned-pair.wav","sourceChannel":"right"}}
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"opposed-pair.wav","after":"aligned-pair.wav","framesPerWindow":2,"includeStereoWindowSimilarity":true}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"opposed-pair.wav","destination":"opposed-mono.wav"}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"aligned-pair.wav","destination":"aligned-mono.wav"}}
```

```text
File frames    Similarity before    Similarity after    Delta
0–1                    -1                    1             2
2                     null                 null          null

Source WAV          Mono WAV            PCM16 samples
opposed-pair.wav    opposed-mono.wav    [0, 0, 0]
aligned-pair.wav    aligned-mono.wav    [8192, -4096, 0]
```

<a id="measure-mid-and-side-rms-in-a-wav"></a>
### Medir el RMS de Mid y Side en un WAV

Usa estos niveles para ver cuánto de una señal estéreo permanece al promediarla a mono y cuánto está en la diferencia entre canales.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 2 --include-mid-side-rms
```

```text
Left samples       Right samples      midLinear    sideLinear
 8192, -8192          8192, -8192          0.25          0
 8192, -8192         -8192,  8192          0             0.25
    1                    0                 1/65536       1/65536
```

En cada trama, Mid es la mitad de la suma de los canales izquierdo y derecho. Side es la mitad de la diferencia entre el izquierdo y el derecho. La herramienta divide entre 32768 y calcula el RMS antes de redondear a PCM16. Los valores abarcan todo el intervalo solicitado.

Los intervalos estéreo silenciosos o vacíos dan dos ceros. Una entrada mono devuelve null. El resultado opcional se llama midSideRms.

Envía la siguiente solicitud al adaptador JSON local o usa los mismos argumentos con la herramienta de inspección MCP. La opción aparece cuando el ejecutable la admite.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":2,"includeMidSideRms":true}}
```

<a id="compare-mid-with-the-written-mono-wav"></a>
#### Comparar Mid con el WAV mono exportado

Este ejemplo de tres tramas muestra qué ocurre cuando el promedio exacto de ambos canales queda a medio camino entre dos valores de muestra PCM16.

```python
import struct
import wave

with wave.open("half-step-stereo.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<6h", 1, 0, -1, 0, -32768, 32767))
```

Inspecciona el original mediante la conexión MCP local, mézclalo a mono y usa el nombre devuelto para inspeccionar el WAV escrito.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"half-step-stereo.wav","includeMidSideRms":true}}
{"name":"portable_dsp_wav_downmix","arguments":{"source":"half-step-stereo.wav","destination":"half-step-mono.wav"}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"half-step-mono.wav","includeMidSideRms":true}}
```

```text
Left       Right      Exact average     Written mono sample
    1          0            0.5                  1
   -1          0           -0.5                 -1
-32768      32767           -0.5                 -1
```

El RMS de Mid es 1/65536 en amplitud lineal. El RMS del WAV mono es 1/32768 porque la mezcla redondea los empates alejándose de cero. Usa el RMS del canal mono para medir el archivo escrito.

<a id="find-each-channels-peak-frame-within-a-window"></a>
### Localizar la trama de pico de cada canal en una ventana

Usa peakFrames para localizar los picos de peakLinear. El array sigue el orden de los canales del archivo. La trama cero es el inicio del WAV aunque el intervalo seleccionado comience más adelante.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-window-peak-frames
```

```text
File frames   Left samples   Right samples    peakFrames (Left, Right)
5–6            8192,-8192       0, 8192               [5, 6]
7–8               0,    0       0,-4096               [null, 8]
9                 0             0                     [null, null]
```

Cuando hay picos no nulos de igual magnitud en un canal, el resultado indica la primera trama, con independencia del signo. Un canal silencioso tiene posición null. Una selección vacía no contiene ventanas.

Para inspeccionar con JSON local o MCP, indica un framesPerWindow positivo y activa includeWindowPeakFrames.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeWindowPeakFrames":true}}
```

<a id="export-the-audio-around-one-channels-peak"></a>
#### Exportar el audio alrededor del pico de un canal

Crea un WAV estéreo con cinco tramas silenciosas seguidas de otras cinco con picos diferentes a izquierda y derecha. Inspecciona solo las tramas 5 a 8.

```python
import struct
import wave

with wave.open("right-peak-source.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 0, -8192, 0, 4096, -16384, 2048, 0, 0, 0))
```

El canal derecho es el segundo elemento de peakFrames. Usa esa trama del archivo para extraer el pico y sus vecinas respetando los límites del original. Pasa luego el extracto estéreo a la herramienta de selección de canal.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"right-peak-source.wav","startFrame":5,"frameCount":4,"framesPerWindow":4,"includeWindowPeakFrames":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"right-peak-source.wav","destination":"right-peak-stereo.wav","startFrame":6,"frameCount":3}}
{"name":"portable_dsp_wav_select_channel","arguments":{"source":"right-peak-stereo.wav","destination":"right-peak-mono.wav","sourceChannel":"right"}}
```

```text
Peak positions     [5, 7]
Stereo excerpt     (-8192, 0), (4096, -16384), (2048, 0)
Right channel      [0, -16384, 0]
```

El WAV final contiene las muestras del canal derecho en su orden original. El fragmento estéreo se conserva en otro archivo.

<a id="measure-per-channel-rms-across-successive-windows"></a>
### Medir el RMS por canal en ventanas sucesivas

Usa el RMS de cada canal para medir los cambios de nivel a lo largo de la grabación. Los valores son amplitudes lineales en el orden de los canales del archivo. Cada ventana usa su número real de tramas, incluso la última si es más corta.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 2 5 --frames-per-window 2 --include-window-rms
```

```text
File frames   Left samples      Right samples       rmsLinear (Left, Right)
2–3           8192, -8192            0, 0                 [0.25, 0]
4–5              0, 0            16384, 0                 [0, 0.5 / sqrt(2)]
6               -1                  1                     [1/32768, 1/32768]
```

Esta opción funciona con WAV PCM16 mono y estéreo. El resultado también incluye los niveles de todo el archivo o del intervalo seleccionado. Un intervalo vacío no devuelve ventanas.

Indica un framesPerWindow positivo y activa includeWindowRms en JSON local o MCP.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":2,"frameCount":5,"framesPerWindow":2,"includeWindowRms":true}}
```

<a id="extract-the-window-with-the-highest-channel-rms"></a>
#### Extraer la ventana con el RMS de canal más alto

Crea este WAV estéreo en la carpeta de audio de MCP local. La primera ventana contiene un impulso breve. La siguiente mantiene un pico más bajo durante las tres tramas.

```python
import struct
import wave

with wave.open("impulse-and-sustain.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 16384, 0, 0, 0, 0, 0, 12288, 2048, -12288, -2048, 12288, 2048))
```

Inspecciona el archivo por MCP y compara el RMS izquierdo de cada ventana. Para seleccionar por el canal izquierdo, usa el primer elemento de cada array de canales. Pasa a la extracción el inicio y el número real de tramas de la ventana elegida.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"impulse-and-sustain.wav","framesPerWindow":3,"includeWindowRms":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"impulse-and-sustain.wav","destination":"sustained.wav","startFrame":3,"frameCount":3}}
```

```text
Source frames    Left peak    Left RMS
0–2                0.5         0.5 / sqrt(3)
3–5                0.375       0.375
```

La segunda ventana tiene el RMS más alto y se escribe en sustained.wav. Se copian ambos canales estéreo para esas tres tramas.

<a id="measure-mid-and-side-peaks-in-a-wav"></a>
<a id="measure-per-channel-crest-factor"></a>
### Medir el factor de cresta por canal

El factor de cresta es el pico de muestra dividido por el RMS del mismo intervalo. El silencio y los intervalos vacíos devuelven `null`. `includeCrestFactor` añade `crestFactorLinear` a cada canal en `levels`. `includeWindowCrestFactor` devuelve una matriz por ventana en el orden de los canales del archivo.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"input.wav","includeCrestFactor":true,"framesPerWindow":2,"includeWindowCrestFactor":true}}
```

<a id="compare-crest-factor-before-and-after-processing"></a>
### Comparar el factor de cresta antes y después del procesamiento

Usa el mismo intervalo de cuadros y ancho de ventana en ambos archivos. La diferencia es el factor posterior menos el anterior. Si uno de los canales comparados está en silencio, la diferencia es `null`. Con las muestras 24576, 8192, 0 y 0, reducir la ganancia a la mitad conserva el factor en 1,8974. Duplicar la ganancia recorta la primera muestra a 32767 y reduce el factor a 1,7888.

```sh
./example-build/portable_dsp_wav_gain --inspect before.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > before.json
./example-build/portable_dsp_wav_gain --inspect after.wav --frames-per-window 2 --include-crest-factor --include-window-crest-factor > after.json
python examples/standalone/wav_preview.py before.json crest-delta.json --compare after.json --format json --include-crest-factor --include-window-crest-factor
```

```json
{"name":"portable_dsp_wav_compare_peaks","arguments":{"before":"before.wav","after":"after.wav","framesPerWindow":2,"includeCrestFactor":true,"includeWindowCrestFactor":true}}
```

### Medir los picos de Mid y Side en un WAV

Usa los picos para detectar amplitudes breves y altas en el promedio de los canales o en su diferencia. Un impulso breve puede tener un pico alto y un RMS bajo en el mismo intervalo.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 0 3 --include-mid-side-peak --include-mid-side-rms
```

```text
Frame    Left     Right       Mid amplitude    Side amplitude
  0      8192      8192           0.25               0
  1      4096     -4096           0                  0.125
  2         0         0           0                  0
Peak                              0.25               0.125
```

El resultado opcional midSidePeak devuelve la mayor amplitud lineal absoluta de cada componente en el intervalo solicitado, antes del redondeo a PCM16. Los dos picos pueden ocurrir en tramas distintas. Un intervalo estéreo silencioso o vacío devuelve dos ceros. Una entrada mono devuelve null.

La siguiente solicitud JSON local pide los picos y el RMS. Usa los mismos argumentos con la herramienta de inspección MCP si su esquema de entrada incluye la opción.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":0,"frameCount":3,"includeMidSidePeak":true,"includeMidSideRms":true}}
```

<a id="measure-mid-and-side-peaks-across-successive-windows"></a>
#### Medir los picos de Mid y Side en ventanas sucesivas

Solicita los picos de Mid y Side de cada ventana para ver cómo cambia el contenido estéreo con el tiempo. Las ventanas comienzan en la primera trama seleccionada. Si quedan menos tramas que el ancho solicitado, la última ventana indica su longitud real.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 5 5 --frames-per-window 2 --include-mid-side-window-peaks
```

```text
Frames in the file   Left samples   Right samples    Mid peak    Side peak
5–6                  8192, 0         8192, 0           0.25        0
7–8                  4096, 0        -4096, 0           0           0.125
9                       1                0             1/65536     1/65536
```

El campo opcional midSidePeak de cada ventana indica las mayores amplitudes absolutas de Mid y Side antes del redondeo a PCM16. En una ventana mono devuelve null. Un intervalo vacío devuelve un array windows vacío.

Para la inspección por JSON local o MCP, activa includeMidSideWindowPeaks y asigna un entero positivo a framesPerWindow.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":5,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true}}
```

<a id="measure-mid-and-side-rms-across-successive-windows"></a>
#### Medir el RMS de Mid y Side en ventanas sucesivas

Compara un pico con el RMS de la misma ventana para distinguir un impulso breve de una señal sostenida. El RMS usa el número real de tramas de la ventana, incluso si la última es más corta.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 4 5 --frames-per-window 2 --include-mid-side-window-peaks --include-mid-side-window-rms
```

```text
Frames   Left samples   Right samples    Side samples      Side peak    Side RMS
4–5      8192, 8192     -8192, -8192      0.25, 0.25        0.25         0.25
6–7      8192, 0        -8192, 0          0.25, 0           0.25         0.25 / sqrt(2)
8          -1               0           -1/65536           1/65536      1/65536
```

El campo opcional midSideRms de cada ventana devuelve amplitudes lineales antes del redondeo a PCM16. Una ventana mono devuelve null. Un intervalo vacío no contiene ventanas.

Puedes solicitar ambas mediciones en una sola inspección por JSON local o MCP. Asigna un entero positivo a framesPerWindow.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":4,"frameCount":5,"framesPerWindow":2,"includeMidSideWindowPeaks":true,"includeMidSideWindowRms":true}}
```

<a id="open-an-excerpt-around-the-strongest-side-peak"></a>
#### Abrir un fragmento alrededor del pico Side más alto

Crea un archivo estéreo de diez tramas. Las primeras cinco son silenciosas. El ejemplo analiza las tramas restantes en dos ventanas de tres y dos tramas.

```python
import struct
import wave

with wave.open("window-to-clip.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(bytes(5 * 4) + struct.pack("<10h", 8192, 8192, 0, 0, 4096, -4096, 2048, 2048, 16384, -16384))
```

Con MCP local, inspecciona el intervalo y elige la ventana con el pico Side más alto. Inspecciona esa ventana para obtener la trama exacta y extrae el pico y sus vecinas dentro del archivo. Omite un análisis vacío o una posición de pico null.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"window-to-clip.wav","startFrame":5,"frameCount":5,"framesPerWindow":3,"includeMidSideWindowPeaks":true}}
{"name":"portable_dsp_wav_inspect","arguments":{"source":"window-to-clip.wav","startFrame":8,"frameCount":2,"includeMidSidePeakFrames":true}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"window-to-clip.wav","destination":"loud-side.wav","startFrame":8,"frameCount":2}}
```

```text
Scan             [5, 8) Side peak 0.125  |  [8, 10) Side peak 0.5
Inspect [8, 10)                             sideFrame = 9
Extract [8, 10)                             (2048, 2048), (16384, -16384)
```

La segunda ventana comienza en la trama 8 y el pico está en la trama 9. La salida incluye la trama anterior. El archivo termina justo después del pico.

<a id="find-the-first-frame-of-each-mid-and-side-peak"></a>
#### Encontrar la primera trama de cada pico de Mid y Side

Consulta las posiciones para abrir un fragmento breve alrededor de un pico. La trama cero es la primera del archivo, incluso si la inspección comienza más adelante. Si varios picos no nulos tienen la misma magnitud, se devuelve la primera trama, con independencia del signo.

```sh
./example-build/portable_dsp_wav_gain --inspect input.wav 480 3 --include-mid-side-peak-frames
```

```text
File frame      Left      Right      Mid amplitude    Side amplitude
   480          8192       8192          0.25              0
   481         -8192      -8192         -0.25              0
   482          4096      -4096          0                 0.125
```

```json
{"midSidePeakFrames":{"midFrame":480,"sideFrame":482}}
```

La opción que devuelve las posiciones se puede solicitar por sí sola. La posición de un componente silencioso es null. Un intervalo estéreo vacío devuelve dos posiciones null. Para una entrada mono, el resultado completo es null.

Envía esta solicitud al adaptador JSON local o usa sus argumentos con la herramienta de inspección MCP.

```json
{"method":"inspect","arguments":{"source":"input.wav","startFrame":480,"frameCount":3,"includeMidSidePeakFrames":true}}
```

<a id="extract-audio-around-a-mid-or-side-peak"></a>
#### Extraer audio alrededor de un pico de Mid o Side

Crea un WAV estéreo de seis tramas con un pico de Mid en la primera y uno de Side en la última. Usa la carpeta de audio configurada para el servidor MCP local.

```python
import struct
import wave

with wave.open("edge-peaks.wav", "wb") as output:
    output.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<12h", 8192, 8192, 0, 0, 1024, 1024, -256, 256, 0, 0, 16384, -16384))
```

Inspecciona el archivo entero. El resultado indica los picos en las tramas 0 y 5 y un total de 6 tramas.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"edge-peaks.wav","includeMidSidePeakFrames":true}}
```

Para incluir una trama vecina a cada lado, calcula el inicio y el fin exclusivo como se indica abajo. Usa el número de tramas del archivo entero. Al inspeccionar un intervalo, usa el total de tramas de origen que devuelve el resultado. Omite la extracción si la posición solicitada es null.

```python
start = max(0, peak_frame - 1)
end = min(source_frames, peak_frame + 2)
frame_count = end - start
```

Las dos solicitudes siguientes crean extractos estéreo separados. Cada uno contiene dos tramas porque la otra trama vecina queda fuera del archivo.

```json
{"name":"portable_dsp_wav_extract","arguments":{"source":"edge-peaks.wav","destination":"mid-peak.wav","startFrame":0,"frameCount":2}}
{"name":"portable_dsp_wav_extract","arguments":{"source":"edge-peaks.wav","destination":"side-peak.wav","startFrame":4,"frameCount":2}}
```

```text
File frame       0       1       2       3       4       5
Mid peak         ^
Side peak                                                ^
mid-peak.wav     [-------]
side-peak.wav                                    [-------]
```

<a id="center-a-wav-around-zero"></a>
### Centrar un WAV en cero

Resta la media de cada canal de un WAV mono o estéreo en PCM16 o PCM24. PCM24 puede usar muestras empaquetadas o un contenedor de 32 bits con 24 bits válidos y el byte bajo en cero. La corrección usa los valores de 24 bits y escribe PCM24 empaquetado con la frecuencia y el número de tramas originales. El resultado incluye `sampleBits: 24` y, para el contenedor de entrada de 32 bits, `sourceContainerBits: 32`.

```sh
./example-build/portable_dsp_wav_gain --remove-dc-offset input.wav centered.wav
./example-build/portable_dsp_wav_gain --describe-dc-removal
```

Las muestras corregidas se redondean a enteros. Los valores a medio camino se redondean alejándose de cero. Por ejemplo, las muestras de abajo tienen una media de 2.5 antes de corregirlas.

```text
PCM16          1     2     3     4
− mean      -1.5  -0.5   0.5   1.5
output        -2    -1     1     2
```

Si una muestra redondeada supera el intervalo de la profundidad de origen, la salida usa el extremo más cercano y cuenta la muestra como recortada. El resultado incluye el desplazamiento medido de cada canal antes y después de corregirlo. El redondeo y el recorte pueden dejar un desplazamiento residual.

En el adaptador JSON local, envía `describe_dc_removal` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"removeDcOffset","arguments":{"source":"input.wav","destination":"centered.wav"}}
```

El servidor MCP local ofrece `portable_dsp_wav_remove_dc_offset` si el ejecutable lo admite. La respuesta devuelve el nombre del archivo generado en `artifact.name`. El `audioResult` registra `sourceDcOffsetLinear` y `outputDcOffsetLinear` en orden de canal, además de `clippedSamples` de todos los canales. Pasa el nombre del archivo a la herramienta de inspección WAV para volver a medir la salida.

<a id="trim-quiet-audio-from-the-ends-of-a-wav"></a>
### Recortar las partes de bajo volumen de los extremos de un WAV

El comando y MCP aceptan WAVE_FORMAT_EXTENSIBLE con 24 bits válidos en un contenedor de 32 bits si el byte bajo de cada muestra es cero. El umbral se compara con las muestras de 24 bits. El intervalo conservado se escribe como PCM24 empaquetado. El resultado incluye `sampleBits: 24` y `sourceContainerBits: 32`, y `startFrame` conserva la posición en el WAV original.

Especifica un umbral de amplitud lineal entre 0 y 1. El comando conserva el intervalo desde el primer fotograma hasta el último en que algún canal rebasa ese umbral en amplitud absoluta. Copia las muestras PCM16 o PCM24 empaquetado a un WAV nuevo con la profundidad original y conserva las tramas de bajo volumen dentro del intervalo. Un resultado PCM24 incluye `sampleBits: 24`. El campo `startFrame`, que empieza a contar en cero, indica dónde situar el fragmento en la línea temporal de origen.

```sh
./example-build/portable_dsp_wav_gain --trim input.wav trimmed.wav 0.125
./example-build/portable_dsp_wav_gain --describe-trim
```

```text
frame        4094   4095   4096   4097   4098
linear peak  .125   .250   .125   .500   .125
             trim   keep   keep   keep   trim
```

En este ejemplo, el resultado indica un fotograma inicial de 4095 y una longitud de tres fotogramas. Se conservan la frecuencia de muestreo y el número de canales. Si todos los fotogramas están en el umbral o por debajo, la salida tiene cero fotogramas y su inicio coincide con el total de fotogramas del archivo original.

En el adaptador JSON local, envía `describe_trim` para consultar el esquema de entrada, o envía la siguiente solicitud para procesar un archivo.

```json
{"method":"trim","arguments":{"source":"input.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

Pasa los mismos argumentos a `portable_dsp_wav_trim` por MCP. El resultado incluye el nombre del WAV de salida, el fotograma de inicio en el archivo original con índice desde cero y ambos números de fotogramas. Un resultado de cero fotogramas es un WAV válido que se puede enviar a la herramienta de inspección.

<a id="fade-a-trimmed-clip-and-keep-its-source-position"></a>
### Aplicar fundidos a un fragmento recortado y conservar su posición original

Crea este WAV PCM16 estéreo de nueve fotogramas en el directorio de audio configurado. Elige nombres que todavía no existan para ambos archivos de salida.

```python
import struct
import wave

samples = (0, 0, -4096, 4096, 8192, -8192, -8192, 4096, 0, 0,
           16384, 4096, 0, -8192, 4096, 0, 0, 0)
with wave.open("trim-fade-source.wav", "wb") as output:
    output.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
    output.writeframes(struct.pack("<18h", *samples))
```

Tras inicializar la conexión MCP local, recorta los dos fotogramas de bajo volumen de cada extremo.

```json
{"name":"portable_dsp_wav_trim","arguments":{"source":"trim-fade-source.wav","destination":"trimmed.wav","thresholdLinear":0.125}}
```

Guarda en tu aplicación el fotograma inicial y el número de fotogramas devueltos si quieres colocar el fragmento final en la línea de tiempo original. En este caso, el fotograma 0 de salida corresponde al fotograma 2 de origen y el fragmento termina antes del fotograma 7 de origen.

Usa el nombre del WAV devuelto como entrada para aplicar los fundidos. Comprueba que sus longitudes quepan en los cinco fotogramas conservados. Tres fotogramas en cada extremo se solaparían y producirían un error.

```json
{"name":"portable_dsp_wav_fade","arguments":{"source":"trimmed.wav","destination":"faded-trim.wav","fadeInFrames":3,"fadeOutFrames":2}}
```

El fundido escribe cinco fotogramas con ganancias de 0, 0.5, 1, 1 y 0. La correspondencia con el origen se aplica a todos los fotogramas de la salida.

<a id="measure-the-mono-wav-after-conversion"></a>
### Medir el WAV mono tras la conversión

Usa el WAV estéreo de cuatro fotogramas del [ejemplo de normalización](#compare-levels-after-normalization). Tras inicializar la conexión MCP local, conviértelo en un archivo mono nuevo con esta llamada.

```json
{"name":"portable_dsp_wav_downmix","arguments":{"source":"normalize-source.wav","destination":"mono.wav"}}
```

Lee el nombre del archivo generado en `structuredContent.artifact.name` y úsalo como entrada de la inspección. Esta llamada solicita picos en ventanas de dos fotogramas y devuelve el RMS del archivo completo.

```json
{"name":"portable_dsp_wav_inspect","arguments":{"source":"mono.wav","framesPerWindow":2}}
```

El resultado tiene un solo canal. Sus dos primeros fotogramas tienen un pico de 0.25 y los dos últimos están en silencio. El RMS del archivo completo es de aproximadamente 0.1768. La inspección no crea otro archivo.

<a id="apply-gain-to-a-block"></a>
## Aplicar ganancia a un bloque

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

La función multiplica cada muestra por el mismo factor lineal de amplitud en el mismo búfer. La longitud se expresa en muestras. Para búferes por canal, llame a la función una vez por canal. Una ganancia no finita o un búfer nulo con longitud positiva devuelve false antes de escribir. Proporcione muestras finitas y una ganancia que mantenga finito el resultado. La llamada no mantiene estado, reserva memoria, recorta muestras ni suaviza cambios de ganancia.

<a id="change-gain-at-a-frame-within-a-block"></a>
## Cambiar la ganancia en una trama del bloque

```cpp
#include <portable_dsp/gain.hpp>

float gain = 1.0f;
float stereo[] = {1.0f, -1.0f, 0.5f, -0.5f};
const portable_dsp::GainEvent change{1, 0.5f};
if (!portable_dsp::process_gain_events(stereo, 2, 2, &change, 1, gain)) {
    return 1;
}
// stereo: (1, -1) | (0.25, -0.25). Next block starts with gain 0.5.
```

```mermaid
flowchart LR
    A["(1, −1) | (0.5, −0.5)"] --> B["×1.0 | ×0.5"] --> C["(1, −1) | (0.25, −0.25)"]
```

Los desplazamientos son posiciones de trama dentro del bloque y empiezan en cero. El cambio se aplica a todos los canales a partir de esa trama. Ordene los eventos por desplazamiento estrictamente creciente. Coloque un cambio en el límite como desplazamiento cero del siguiente bloque y conserve el estado de ganancia actualizado por la llamada anterior.

La función valida todos los eventos antes de escribir. Un desplazamiento duplicado o fuera de rango, o una ganancia no finita, deja intactos el búfer y el estado de ganancia. Los bloques vacíos no admiten eventos. Use memoria separada para los eventos, el estado de ganancia y el búfer de audio. La ganancia cambia de forma inmediata, sin suavizado ni asignaciones. Proporcione muestras finitas y ganancias que mantengan finita la salida.

<a id="ramp-gain-across-block-boundaries"></a>
## Hacer una rampa de ganancia entre bloques

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
float stereo[] = {1.0f, -1.0f, 1.0f, -1.0f};
const portable_dsp::GainRampEvent fade{0, 0.0f, 4};
if (!smoother.process(stereo, 2, 2, &fade, 1)) {
    return 1;
}
// The gain applied to these two frames is 0.75, then 0.5.
// The same instance applies 0.25 and 0 to the next two frames.
```

```mermaid
flowchart LR
    A["1.0"] --> B["0.75 | 0.5"] --> C["0.25 | 0.0"]
```

Una rampa cambia linealmente la amplitud desde la ganancia de la trama anterior hasta el valor objetivo. La trama del evento da el primer paso y la última trama de la rampa aplica el objetivo. Si llega otro evento durante una rampa, la nueva parte de la ganancia aplicada en la trama anterior. Una duración de cero tramas aplica el objetivo de inmediato.

Use una instancia por flujo y consérvela entre bloques. Entregue los eventos en orden estrictamente creciente de desplazamiento de trama, empezando en cero. Un evento en el límite va al desplazamiento cero del siguiente bloque. Los bloques vacíos no avanzan la rampa. El reinicio cancela la rampa y fija la ganancia de la siguiente trama. El procesamiento no asigna memoria y valida todos los eventos antes de escribir.

<a id="map-scheduled-gain-to-audio-blocks"></a>
## Asignar la ganancia programada a bloques de audio

```cpp
#include <portable_dsp/gain_timeline.hpp>

portable_dsp::GainTimeline timeline;
const portable_dsp::GainPoint points[] = {{100, 0.5f, 0}, {102, 1.0f, 2}};
if (!timeline.set_points(points, 2)) {
    return 1;
}
portable_dsp::GainRampEvent events[2]{};
const auto block = timeline.events_for_block(102, 2, events, 2);
if (block.status != portable_dsp::GainBlockStatus::ok) {
    return 2;
}
// One event at offset zero, with a target of 1.0 and a two-frame ramp.
```

```mermaid
flowchart LR
    A["100 → 0.5 | 102 → 1.0"] --> B["[100, 102) → offset 0 · gain 0.5"]
    A --> C["[102, 104) → offset 0 · gain 1.0"]
```

Cargue puntos estrictamente crecientes fuera de la función de audio. Las posiciones son tramas absolutas de 64 bits sin signo en un único reloj del anfitrión. Cada consulta asigna los puntos dentro del bloque, incluida la primera trama. Un punto en el límite final pertenece al siguiente bloque.

Pase los eventos escritos al suavizador. La consulta no asigna memoria. Si falta capacidad, devuelve el número necesario de eventos y deja intacto el búfer de salida. Vuelva a consultar el mismo bloque con más espacio. Un puntero nulo con capacidad cero permite consultar el número de eventos.

Sincronice los cambios de programación con las consultas de bloques. Las consultas pueden repetirse o hacerse en otro orden. Si la última trama del bloque excede el rango de 64 bits, se devuelve un estado de argumento inválido.

<a id="restore-gain-after-a-seek"></a>
## Restaurar la ganancia tras un salto de reproducción

```cpp
portable_dsp::GainTimeline timeline;
portable_dsp::GainSmoother smoother;
const portable_dsp::GainPoint fade{100, 0.0f, 4};
if (!timeline.set_points(&fade, 1) || !timeline.restore_before(102, 1.0f, smoother)) {
    return 1;
}
float block[] = {1.0f, 1.0f};
portable_dsp::GainRampEvent events[1]{};
const auto query = timeline.events_for_block(102, 2, events, 1);
if (query.status != portable_dsp::GainBlockStatus::ok ||
    !smoother.process(block, 2, 1, events, query.event_count)) {
    return 2;
}
// block: 0.25, 0.0, as in continuous playback.
```

```mermaid
flowchart LR
    A["100: 0.75"] --> B["101: 0.5"] --> C["102: 0.25"] --> D["103: 0.0"]
    Seek["restore_before(102)"] --> C
```

Restaure el estado justo antes de la primera trama que vaya a reproducir, usando la ganancia vigente antes de la trama cero. Los eventos que coinciden con la posición de salto se entregan en la consulta normal del bloque. La restauración procesa los puntos de ganancia anteriores, salta los intervalos completos y evita volver a procesar el audio. Ejecútela fuera de la función de audio. Sincronice los cambios de la programación y los accesos al suavizador con la reproducción. Se restaura el estado del suavizador de ganancia.

<a id="delay-a-stream-across-blocks"></a>
## Retardar un flujo a través de varios bloques

```cpp
#include <portable_dsp/delay.hpp>

portable_dsp::Delay delay;
if (!delay.prepare({48000.0, 256, 2}, 1)) {
    return 1;
}
float block[] = {0.5f, -0.5f, 1.0f, -1.0f};
if (!delay.process(block, 2)) {
    return 2;
}
// The two output frames are (0, 0) and (0.5, -0.5).
delay.reset();
```

```mermaid
flowchart LR
    A["(0.5, −0.5) | (1, −1)"] --> B["Delay · 1 frame"] --> C["(0, 0) | (0.5, −0.5)"]
```

Prepare una instancia por flujo fuera de la función de audio. Indique la frecuencia de muestreo en Hz, la longitud máxima del bloque en tramas y el número de canales. El último argumento es el retardo en tramas enteras. La preparación reserva memoria e inicializa el historial con silencio. Una configuración inválida devuelve false. Si falla la reserva se propaga la excepción. Ambas situaciones preservan la configuración y el historial anteriores.

Procese tramas Float32 entrelazadas en el mismo búfer. El retardo conserva el historial entre llamadas y produce la misma salida con distintas divisiones del mismo flujo. Las primeras tramas son silenciosas. El procesamiento no reserva memoria. Una instancia sin preparar, un bloque demasiado grande o un búfer nulo no vacío devuelve false sin alterar el búfer ni el historial. Una instancia preparada acepta un bloque vacío con puntero nulo.

El reinicio borra el historial y mantiene la configuración. Reinicie fuera de la función de audio y serialice el acceso a la instancia. El anfitrión suministra ceros para leer la cola y decide adónde enviar la señal retardada.

<a id="process-separate-channel-buffers"></a>
## Procesar búferes separados por canal

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
float left[] = {1.0f, 1.0f};
float right[] = {-1.0f, -1.0f};
float* channels[] = {left, right};
const portable_dsp::GainRampEvent fade{0, 0.0f, 2};
if (!smoother.process_planar(channels, 2, 2, &fade, 1)) {
    return 1;
}
// left: {0.5, 0.0}; right: {-0.5, 0.0}
```

```mermaid
flowchart LR
    L["L · 1 | 1"] --> G["process_planar"] --> LO["L · 0.5 | 0"]
    R["R · −1 | −1"] --> G --> RO["R · −0.5 | 0"]
```

Pase un búfer Float32 de escritura por canal. Todos deben contener la misma cantidad de tramas y sus regiones de memoria deben ser disjuntas. Un puntero de canal nulo con un bloque no vacío se rechaza antes de modificar el audio o el estado. Un bloque vacío admite un puntero nulo para el arreglo de canales.

Las llamadas de Gain Smoother y Delay que escriben en el mismo búfer también rechazan los búferes duplicados o parcialmente solapados antes de cambiar el audio, el estado de la rampa o el historial del retardo.

El suavizador de ganancia y el retardo conservan su estado al cambiar la disposición de los búferes. Mantenga el orden de canales si cambia entre bloques. El retardo también requiere el número de canales usado al prepararlo. Las llamadas actúan sobre los búferes originales sin asignar memoria ni reorganizar el audio.

<a id="write-to-separate-output-buffers"></a>
## Escribir en búferes de salida separados

```cpp
#include <portable_dsp/gain.hpp>

portable_dsp::GainSmoother smoother;
const float dry[] = {1.0f, -1.0f};
float wet[2]{};
const float* inputs[] = {dry};
float* outputs[] = {wet};
const portable_dsp::GainRampEvent fade{0, 0.0f, 2};
if (!smoother.process_planar(inputs, outputs, 2, 1, &fade, 1)) {
    return 1;
}
// dry: {1.0, -1.0}; wet: {0.5, 0.0}
```

```mermaid
flowchart LR
    A["dry · 1 | −1"] --> B["process_planar"] --> C["wet · 0.5 | 0"]
```

El suavizador de ganancia y el retardo aceptan un arreglo de punteros de entrada por canal y otro de salida. Cada puntero se refiere a un búfer con la cantidad de tramas indicada. Una salida puede coincidir exactamente con su entrada del mismo canal, de modo que un bloque puede combinar procesamiento en el mismo búfer y salidas separadas. Se rechazan otros solapamientos, incluidas las regiones parcialmente compartidas y las coincidencias entre canales. Las salidas deben ser disjuntas.

Mantenga los arreglos de punteros y la lista de eventos separados de la memoria de audio. La validación se realiza antes de escribir o actualizar el estado. Las muestras de entradas separadas se conservan y la llamada no reserva memoria. Un bloque vacío admite arreglos de punteros nulos.

<a id="build-the-optional-clap-gain-effect"></a>
## Compilar el efecto de ganancia CLAP opcional

Compile e instale primero el núcleo con los comandos anteriores. El ejemplo CLAP es un proyecto CMake separado. Usa las cabeceras oficiales de CLAP y el objetivo instalado de Portable DSP. La etiqueta de cabeceras probada es [CLAP 1.2.7](https://github.com/free-audio/clap/tree/1.2.7).

Si copias el ejemplo CLAP a otro espacio de trabajo, conserva también el directorio hermano `examples/common` para las pruebas del anfitrión de referencia.

```sh
git clone --depth 1 --branch 1.2.7 https://github.com/free-audio/clap.git clap-sdk
cmake -S examples/clap -B clap-build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_PREFIX_PATH="$PWD/install" -DCLAP_INCLUDE_DIR="$PWD/clap-sdk/include"
cmake --build clap-build --config Release
ctest --test-dir clap-build -C Release --output-on-failure
```

El host de referencia CLAP reproduce la cadena estéreo compartida. Obtiene el ID del parámetro Gain del módulo y envía la automatización con posiciones en muestras. El host procesa la salida del complemento con el filtro de paso bajo y el retardo de Portable DSP instalado. Compara la forma de onda calculada y el silencio tras el reinicio a 44,1, 48 y 96 kHz con bloques de 1, 3, 7 y 16 fotogramas. Las pruebas en un DAW independiente y la temporización del dispositivo se verifican por separado.

```sh
ctest --test-dir clap-build -C Release -R "^portable_dsp_clap_planar_chain_host$" --output-on-failure
```

<a id="check-a-traced-planar-chain-in-a-host"></a>

### Comprobar la cadena planar grabada en un host

Con la traza activada, el módulo CLAP ejecuta el mismo filtro de paso bajo estéreo y el mismo retardo. La comprobación compara 96 000 fotogramas a 48 kHz desde el fotograma cero del host. Informa por separado del tiempo de callback y de la tolerancia PCM. En un DAW, coloca el WAV al inicio, inserta el módulo y reproduce al menos dos segundos sin saltos. Cierra o desactiva el complemento para guardar la traza.

Compila con `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`, añade `sdk/python/src` a `PYTHONPATH` y prepara un directorio de captura vacío. Usa las mismas variables al iniciar el host de referencia o el DAW.

```sh
python examples/sdk/check-planar-chain-callback.py --prepare FIXTURE
export OSTF_CLAP_PREPARED_GAIN_STEPS=FIXTURE/gain-steps.txt
export OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE
export OSTF_CLAP_CALLBACK_TIMING=1 OSTF_CLAP_CALLBACK_PCM=1
CLAP_BUILD/portable_dsp_clap_test CLAP_BUILD/portable_dsp_planar_chain_clap_fixture.clap --planar-chain-transport
python examples/sdk/check-planar-chain-callback.py --capture TRACE.json PCM.f32
```

Al compilar desde el repositorio completo del SDK, CTest puede generar la entrada, capturar el callback y comparar la forma de onda. Define `CLAP_VALIDATOR_EXECUTABLE` para registrar también las comprobaciones independientes.

```sh
ctest --test-dir clap-build -C Debug -R "portable_dsp_clap_planar_chain_(transport|validator)" --output-on-failure
```

En Windows, las compilaciones con MinGW enlazan estáticamente el entorno de ejecución del compilador en los módulos CLAP. El anfitrión puede cargarlos sin tener las DLL del compilador en su `PATH`. Al distribuir los binarios, incluye los avisos aplicables del entorno de ejecución.

El anfitrión de referencia compilado con MinGW también enlaza estáticamente el entorno de ejecución del compilador. CTest limita `PATH` a los directorios de sistema de Windows para las pruebas del anfitrión y el validador independiente. Configura el validador con una ruta absoluta.

El anfitrión de prueba carga el módulo y comprueba el procesamiento estéreo Float32 con búferes de entrada y salida separados y compartidos. El parámetro Gain usa amplitud lineal. La automatización se aplica en su trama. Si coinciden varios cambios en la misma trama, se aplica el último.

Esta versión preliminar incluye un parámetro de ganancia y puertos de audio estéreo. Las pruebas en una DAW y la interfaz propia siguen pendientes. Si distribuye el módulo, conserve los avisos MIT de Portable DSP y del SDK de CLAP.

<a id="save-and-restore-the-clap-gain"></a>
## Guardar y restaurar la ganancia CLAP

La extensión de estado de CLAP guarda la ganancia actual y la restaura cuando el anfitrión vuelve a abrir un proyecto o duplica una instancia. Una carga correcta actualiza la ganancia que muestra el anfitrión y se aplica al inicio del siguiente bloque de audio. La automatización puede establecer nuevos valores dentro de ese bloque.

La versión preliminar usa un registro de 12 bytes. Contiene el identificador y la versión, seguidos de la amplitud lineal en IEEE Float32 little-endian. El anfitrión de prueba utiliza lecturas y escrituras parciales. Se rechazan las versiones incompatibles, la ganancia no válida, los registros incompletos y los bytes sobrantes antes de cambiar la ganancia actual.

El host de pruebas también pausa un bloque de audio, vuelve a cargar la ganancia guardada en el hilo principal y reanuda el bloque. La automatización que ya estaba en curso se aplica a ese bloque. La ganancia restaurada empieza a aplicarse en el bloque siguiente.

```text
0..3   PDSG
4      1
5..7   00 00 00
8..11  gain as Float32 LE
```

<a name="clap-lookahead-limiter"></a>

<a id="report-lookahead-latency-to-a-clap-host"></a>
## Notificar la latencia de anticipación a un host CLAP

La misma compilación crea `portable_dsp_limiter_clap.clap`, un efecto estéreo Float32 independiente. Usa un límite de muestra de 0 dBFS, una anticipación de 1 ms redondeada al cuadro siguiente y una recuperación de 10 ms. Los ajustes son fijos durante la activación.

| Frecuencia | Anticipación |
| ---: | ---: |
| 48 kHz | 48 cuadros |
| 44.1 kHz | 45 cuadros |

Al activarse, el módulo prepara Portable DSP, informa el retraso mediante `clap.latency.get` y llama a `changed` en el host si cambia el valor. El host puede alinear otras pistas con el retraso. El host de prueba en Windows verificó la notificación, la posición de salida y el reinicio. clap-validator 0.4.1 aprobó 18 casos, omitió 26 y no produjo fallos ni advertencias. Quedan pendientes las pruebas en un DAW de producción y el rendimiento en tiempo real. [Código del módulo](../../../../../sdk/portable-dsp/examples/clap/limiter_plugin.cpp)

El anfitrión de referencia también prueba los mismos picos estéreo a 48 kHz y 44,1 kHz en tres bloques de 64 cuadros y en nueve bloques de tamaños desiguales. Con la anticipación activa, verifica la igualdad exacta de la salida con búferes separados y con procesamiento en el mismo búfer.

El adaptador CLAP para x86-64 trata los valores Float32 subnormales como cero durante el procesamiento. Restaura el estado de coma flotante del hilo del anfitrión al terminar o al rechazar el bloque. La prueba de Windows verificó el silencio tras el retardo con muestras subnormales positivas y negativas, y la restauración del estado al rechazar una entrada infinita.

<a id="clap-sidechain-compressor"></a>

<a id="try-the-optional-clap-sidechain-compressor"></a>
## Probar el compresor de cadena lateral opcional para CLAP

Envía la música a la entrada estéreo principal y la voz o el disparo de percusión a la entrada mono Sidechain. Una sola ganancia controla ambos canales de salida. Con el detector en silencio, la ganancia se recupera.

```mermaid
flowchart LR
    Music["Música estéreo"] --> Compressor["Compresor enlazado"]
    Sidechain["Detector mono"] --> Compressor --> Output["Salida estéreo"]
```

El ejemplo usa Float32, un umbral predeterminado de −18 dBFS, una relación 4:1, ataque inmediato y relajación de 50 ms. La entrada y salida estéreo principales admiten procesamiento in situ. El detector usa un búfer independiente y de solo lectura. El módulo prepara el compresor al activarse y lo llama directamente desde el procesamiento de audio.

Compila con el proyecto CMake de CLAP descrito arriba. El host de referencia comprueba el puerto detector y coteja los bloques completos y divididos con el compresor en C++. [C++](../../../../../sdk/portable-dsp/examples/clap/sidechain_plugin.cpp)

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sidechain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain --output-on-failure
```

Ejecuta `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark -V` para ver los tiempos. El host de referencia compara el Float32 estéreo con la llamada directa a C++ con una señal de control mono, a 48 kHz y 256 fotogramas por bloque. Tras el calentamiento mide 20 000 bloques por ruta y muestra la mediana, p95, p99, el máximo y el número que supera el periodo de 5,33 ms. Los resultados corresponden al host de referencia en la máquina de prueba.

Para 44,1 kHz y 64 fotogramas, ejecuta `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_benchmark_44100 -V`. Para elegir otra configuración, pasa `--sidechain-benchmark RATE_HZ BLOCK_FRAMES` al host de referencia después de la ruta del módulo. Ambas rutas usan la misma frecuencia y tamaño de bloque.

Ejecuta `ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_sidechain_automation_benchmark -V` para medir con automatización. La prueba de 64 fotogramas empieza con −18 dBFS y 4:1, y aplica −24 dBFS y 6:1 juntos en el fotograma 16. Verifica la ganancia inmediatamente antes y en ese fotograma y compara ambos canales con la curva equivalente de C++ directo. Para otra configuración de al menos cuatro fotogramas, usa `--sidechain-automation-benchmark RATE_HZ BLOCK_FRAMES` en el host de referencia.

La prueba funcional del host envía ambos parámetros en cada uno de los ocho fotogramas de un bloque preparado. Vuelve a ejecutar los cambios en bloques de 3, 1 y 4 fotogramas y comprueba cada muestra Float32 contra la curva directa de C++. También comprueba si cambian los búferes de entrada principal y de control.

Ejecuta `python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --saved-automation` para reproducir las curvas de umbral y relación guardadas. La prueba a 48 kHz vuelve a abrir los dos WAV y convierte los Source Ticks teniendo en cuenta un cambio de tempo. El tick 5 corresponde al fotograma exacto 3,5 y se redondea al 4. El bloque de ocho fotogramas y la división en 3, 1 y 4 coinciden con el Float32 de C++ directo. Tras la reproducción se cotejan los bytes del OSTFP.

Compila el SDK de TypeScript con `npm --prefix sdk/typescript run build` y añade `--compare-js` al comando de automatización guardada. Python y TypeScript resuelven los mismos desplazamientos de fotograma y valores nativos. Cada uno abre un proceso CLAP distinto y la prueba coteja byte por byte el PCM Float32 estéreo.

El mismo comando comprueba la colocación nativa a 44,1 kHz. El detector mono empieza en la posición exacta 2,5 y usa su primera muestra interpolada en el fotograma 3. Ambos SDK resuelven el recorte WAV y la curva del dispositivo guardados y comparan byte por byte el detector y el PCM de salida.

Usa `--export-automation DIRECTORY` para guardar las pruebas de reproducción. Las dos carpetas por frecuencia contienen `source.ostfp`, `curve.json` y `output.f32le`. Con `--verify-automation DIRECTORY`, el mismo script usa un host y módulo CLAP para reabrir cada paquete en un proceso nuevo y comparar sus eventos y su PCM. La sonda debe confirmar la restauración del estado antes de recibir una solicitud de renderizado.

Para verificar los SDK instalados, asigna a `OSTF_TEST_INSTALLED_PYTHON` el directorio aislado del wheel y a `OSTF_TEST_INSTALLED_NPM` el del paquete npm. Si no se definen estas variables, se usan los archivos fuente de Python y la compilación de TypeScript del árbol de trabajo.

La comparación de distribución exige ambas frecuencias. Compara los fotogramas de cambio, el umbral y la relación, y comprueba el PCM con la tolerancia entre plataformas.

<a id="clap-sidechain-controls"></a>

<a id="automate-and-save-the-sidechain-settings"></a>
### Automatizar y guardar los ajustes de cadena lateral

| ID | Parámetro | Rango | Resolución |
| --- | --- | --- | --- |
| 0 | Umbral | −120 a 24 dBFS | 1/256 dB |
| 1 | Relación | 1:1 a 1000:1 | 1/64 |

El host envía cada cambio con su posición de muestreo. Para una misma posición se combinan los cambios en el orden de los eventos y se aplica la nueva curva en ese cuadro. La envolvente del detector continúa. Al guardar el estado se conservan ambos ajustes. Al cargarlo se recuperan para el bloque siguiente. Un estado mal formado o un bloque de audio fallido conserva los valores vigentes.

El host de referencia guarda un umbral de −12 dBFS y una relación de 2:1 y los carga en una instancia nueva antes de activarla. Con la misma entrada estéreo y señal de detección mono, ambas instancias coinciden muestra a muestra con el compresor C++, incluso al dividir los bloques.

Si se carga el estado durante el procesamiento, el bloque en curso puede terminar con su propia automatización. El siguiente bloque comienza con los ajustes recuperados. Con el detector a 0 dBFS, el host de referencia comprueba una reducción de 3 dB en el bloque automatizado y de 6 dB en el siguiente.

El ejemplo de OSTF Tools lee el umbral en dBFS y la relación como valor `:1` del catálogo del host. La vista previa conserva los ajustes y las muestras. Aplicar y deshacer cambian el parámetro seleccionado y el PCM con el detector activo. Con el detector en silencio, las muestras estéreo principales permanecen intactas. [Ejercicio de referencia](../../../../../examples/sdk/tools-editing/check_clap_sidechain_parameter.py)

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_parameter.py CLAP_HOST SIDECHAIN_MODULE --checkpoint
```

Con `--checkpoint`, el host guarda el estado CLAP editado en OSTFP y restaura dos instancias del mismo canal de mezcla por ID de dispositivo en procesos nuevos. Sigue la conexión de cadena lateral de Production Session hasta un WAV mono vinculado y coteja el ID de puerto guardado con la entrada CLAP. El detector de la otra instancia recibe silencio. Deshacer restaura el ZIP original.

La prueba reabre seis configuraciones guardadas del detector. Con el fader de origen a media ganancia, la muestra anterior al fader es −0,5 y la posterior es −0,25. Una ganancia de ruta de unos +6,02 dB recupera −0,5. El seguimiento del silencio y el estado de la conexión determinan cuándo el detector recibe silencio.

La prueba de recuperación restaura desde OSTFP regiones WAV separadas para la entrada principal estéreo y el detector mono. Lee 4.500 cuadros de cada archivo con distintos desplazamientos de origen. La salida en un bloque coincide muestra a muestra con la división en el primer cuadro silencioso seguida de bloques de 127 cuadros. Tras la recuperación, la salida coincide con la entrada estéreo restaurada.

Para comparar el mismo proyecto con el SDK de JavaScript, compílalo con `npm --prefix sdk/typescript run build` y añade `--compare-js` al comando. Los dos SDK resuelven el mismo canal, dispositivo, puerto y recortes WAV. Procesos CLAP separados producen una salida estéreo Float32 idéntica.

Si el complemento CLAP guardado no está disponible, el host de referencia informa de su ausencia. La vista previa sigue la política guardada. `preserveAndBypass` reproduce la entrada sin procesar, `preserveAndSilence` reproduce silencio y `reportAndPreserve` deja la vista previa sin activar. La selección exige que coincidan el formato y el ID. En los tres casos, el host cambia el título, guarda el proyecto y reproduce el audio procesado original cuando vuelve a estar disponible el complemento correspondiente.

Añade `--export-replay NEW_DIR` para guardar `release.ostfp`, `reference.f32le` y `receipt.json`. El comprobador sin conexión verifica la ruta, el estado, los recortes WAV y las muestras guardadas. Para comprobar otro host, pasa a `--host-pcm` su salida de 4.500 cuadros en PCM estéreo Float32 de orden little-endian, con canales intercalados y sin cabecera. La ejecución de GitHub publica los archivos de referencia como `portable-dsp-clap-sidechain-replay`.

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_evidence.py NEW_DIR --host-pcm HOST_OUTPUT.f32le
```

Usa `--write-host-receipt` con `--opened-archive`, `--host-name` y `--host-build` para guardar la comparación en un archivo JSON nuevo. `--verify-host-receipt` vuelve a comprobar el recibo contra el PCM y el OSTFP de entrada suministrado. El host declara su nombre, compilación y archivo de entrada. El recibo marca la restauración del enrutamiento del DAW como no verificada.

El host también puede entregar su observación de enrutamiento con `--host-routing-observation`. El verificador compara el puerto activo del detector, el canal de origen, el estado del dispositivo y los dos recortes WAV con el proyecto guardado. Vincula el informe con el PCM capturado. El recibo registra la coincidencia con la prueba. La restauración dentro de un DAW requiere una verificación aparte.

El conjunto de reproducción incluye una captura `after-save`. El host de referencia guarda un umbral de −12 dBFS y una relación de 2:1 mediante OSTF Tools en el OSTFP y lo abre en un proceso nuevo. Usa `--verify-saved-reopen` para comparar ambas capturas, el cambio de estado y la conservación del enrutamiento y los recursos de audio.

Para comprobar otro host, abre `release.ostfp`, aplica los mismos dos valores, guarda un OSTFP nuevo y vuelve a abrirlo antes de exportar el PCM. Al crear el recibo, indica el original con `--opened-archive`, el archivo reabierto con `--host-saved-archive` y la captura con `--host-pcm`. El orden de los archivos ZIP puede variar. El verificador compara el estado, la ruta, ambas entradas, los archivos ajenos a la edición y el PCM obtenido después de reabrir.

Para automatizar la prueba, pasa el ejecutable y los argumentos del adaptador a `run_clap_sidechain_host.py` con `--host-adapter` al final. El ejecutor llama a `save INPUT SAVED CHANNEL DEVICE` y a `reopen SAVED PCM ROUTING CHANNEL DEVICE` en procesos separados. El adaptador escribe el OSTFP editado en la primera llamada y el PCM Float32 y el registro de ruta en la segunda. El adaptador de referencia JavaScript recibe las rutas de la sonda CLAP y del módulo antes de la operación.

```sh
python -B examples/sdk/tools-editing/run_clap_sidechain_host.py REPLAY_DIR NEW_DIR \
  --host-name "JavaScript CLAP reference adapter" --host-build BUILD \
  --host-adapter node examples/sdk/tools-editing/clap-sidechain-reference-adapter.mjs CLAP_HOST SIDECHAIN_MODULE
```

La comprobación compartida usa el mismo guardado, reapertura y verificación en Linux, macOS y Windows. Los artefactos de macOS y Windows incluyen los archivos de referencia y el resultado guardado por el adaptador. `macos-clap-sidechain-evidence` · `windows-clap-sidechain-evidence`

La tarea multiplataforma vuelve a verificar cada resultado y compara el contenido guardado y el PCM estéreo antes de editar, tras guardar y tras reabrir mediante el adaptador. El informe `clap-sidechain-cross-platform-comparison` conserva las identidades de los binarios de cada plataforma y registra la diferencia máxima entre muestras de cada captura.

La prueba también guarda una edición de Production que reduce unos 6,02 dB la ganancia de la conexión del detector. Al reabrir, el detector recibe la mitad de la amplitud previa y el compresor reduce menos la entrada estéreo. La prueba comprueba byte a byte el estado, la partitura y los archivos WAV.

Desde C++ independiente se puede pasar una secuencia ordenada de `CompressorCurveEvent` a la sobrecarga planar. La última curva se conserva para la siguiente llamada válida. El reinicio limpia la envolvente y conserva la curva. [C++](../../../../../sdk/portable-dsp/include/portable_dsp/compressor.hpp)

Ejecuta `portable_dsp_sidechain --curve` para comparar las muestras de dos bloques. La señal de detección mono se mantiene en 1,0. Un evento cambia el umbral y la relación justo antes de la segunda muestra del primer bloque. La salida izquierda baja de 0,25 a 0,0625 y conserva ese valor en el bloque siguiente sin otro evento. [Ejemplo de C++ independiente](../../../../../sdk/portable-dsp/examples/standalone/duck_stereo.cpp)

<a name="clap-sine-instrument"></a>

<a id="build-a-standalone-clap-sine-instrument"></a>
## Compilar un instrumento sinusoidal CLAP autónomo

La misma compilación opcional genera `portable_dsp_sine_clap.clap`. El módulo tiene una entrada de notas MIDI 1.0 y una salida estéreo Float32. Usa directamente `SineVoice` de Portable DSP instalado.

La tecla MIDI 69 equivale a 440 Hz y las demás teclas se separan por semitonos. La velocidad escala la amplitud hasta 0,25. La nota más reciente reemplaza a la anterior. La liberación requiere el mismo canal y tecla. Un note-on MIDI con velocidad cero equivale a note-off. El ataque de 1 ms y la liberación de 10 ms se redondean al cuadro siguiente.

El anfitrión ofrece un parámetro automatizable, `Output Gain`, con ID 0 y rango lineal de 0 a 1. El valor inicial 1 conserva el nivel determinado por la velocidad. Cada valor global se aplica a ambos canales en su posición de muestra. Si coinciden varias posiciones, se usa el último valor. Se admiten hasta 256 posiciones distintas por bloque. `flush` fija el valor para el siguiente bloque fuera del procesamiento. El flujo de estado CLAP guarda la ganancia actual y puede cargarla en una instancia nueva antes de activarla. Las notas MIDI, la fase y la envolvente duran solo durante el procesamiento. Tras la carga se solicita al anfitrión que actualice los parámetros. Una automatización en curso no puede sobrescribir la ganancia restaurada.

```text
0..3   PDSS
4      1
5..7   00 00 00
8..11  Output Gain · Float32 LE
```

La versión preliminar acepta de 1 Hz a 768 kHz y procesa hasta 256 mensajes de nota MIDI 1.0 por bloque. Omite notas a partir de la frecuencia de Nyquist para evitar el aliasing. El host de prueba verificó la posición y la salida estéreo a 48 kHz y la exclusión de notas fuera de rango a 8 kHz. Quedan pendientes las pruebas en un DAW de producción y el rendimiento en tiempo real. [Código del instrumento CLAP](../../../../../sdk/portable-dsp/examples/clap/sine_plugin.cpp)

<a name="clap-polyphonic-sine-instrument"></a>

<a id="build-the-eight-voice-clap-instrument"></a>
## Compilar el instrumento CLAP de ocho voces

La misma compilación opcional crea `portable_dsp_sine_poly_clap.clap` con el ID independiente `org.ostf.portable-dsp.sine-poly-preview`. Cada par de canal y tecla MIDI identifica una nota. Durante la liberación la voz sigue ocupada. Cuando las ocho están en uso se omite la siguiente nota. Cada voz alcanza como máximo 0,125 antes de `Output Gain`. El estado usa `PDSP` en los primeros cuatro bytes y conserva el resto de la disposición anterior. En Windows se comprobaron las notas simultáneas, la liberación individual, el límite y la recuperación de ganancia.

<a name="clap-sine-pitch-bend"></a>

<a id="send-midi-pitch-bend-to-the-standalone-clap-instruments"></a>
### Enviar MIDI Pitch Bend a los instrumentos CLAP

Los dos módulos aceptan Pitch Bend de MIDI 1.0 por su puerto actual. Cada canal conserva su propia posición de rueda y ambos extremos aplican dos semitonos. Las notas sostenidas cambian de frecuencia en el fotograma indicado con fase y envolvente continuas. Reset centra todas las ruedas.

En la prueba, el canal modulado pasa por 493.88, 440 y 392.00 Hz aproximadamente. En la versión polifónica, el segundo canal conserva 440 Hz. La salida CLAP se coteja muestra por muestra con el motor independiente. [C++](../../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

<a id="clap-sine-note-volume"></a>
<a id="change-the-volume-of-one-held-midi-note"></a>
### Cambiar el volumen de una nota MIDI sostenida

Los dos módulos aplican el volumen CLAP a una nota MIDI activa del puerto 0 con canal y tecla explícitos y `note_id: -1`. El multiplicador es mayor que 0 y puede llegar a 4; se aplica a la ganancia original derivada de la velocidad. Los comodines de canal, tecla o puerto y los ID de nota del host quedan fuera de esta prueba MIDI.

Un bloque de 128 cuadros coincide con dos de 64 y con el DSP de referencia. El otro canal conserva su ganancia.

<a id="clap-sine-note-tuning"></a>

<a id="retune-one-held-midi-note"></a>
### Cambiar la afinación de una nota MIDI sostenida

Envía `CLAP_NOTE_EXPRESSION_TUNING` con la misma dirección MIDI explícita. Cada evento sustituye el desplazamiento con respecto a la tecla, entre −120 y +120 semitonos. Se combina con la inflexión del canal, de modo que un A4 con +2 semitonos de inflexión y +0,5 de afinación suma +2,5 semitonos. `note_frequency` cambia la frecuencia en el cuadro del evento y conserva la fase y la envolvente. Cada inicio de nota restablece el desplazamiento de esa nota. El bloque se rechaza si la frecuencia solicitada para una nota sostenida alcanza la de Nyquist. [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L180-L183)

<a id="clap-native-note-id"></a>

<a id="address-stacked-notes-by-clap-note-id"></a>
### Distinguir notas superpuestas mediante el ID de CLAP

Compila `portable_dsp_sine_native_clap` para usar el instrumento de referencia de ocho voces con eventos de nota nativos de CLAP. Envía dos eventos `NOTE_ON` por el puerto 0 con el mismo canal y tecla, y con IDs distintos. Envía un ajuste de +1 semitono al primer ID y una ganancia de 0,5 al segundo. El host compara la mezcla con dos voces DSP independientes. La afinación y el volumen en el cuadro de inicio fijan el tono inicial y el nivel del ataque, independientemente del orden de envío. Si hay varios valores para un mismo parámetro, se aplica el último valor válido que coincida con la nota.

El instrumento devuelve `NOTE_END` con la dirección original al terminar la liberación, al cortar una voz o al superar el límite de ocho voces. Si la cola del host está llena, se reintenta en el cuadro cero de una llamada posterior. Las expresiones fuera de rango y las frecuencias iguales o superiores a Nyquist conservan el sonido actual de la voz. [CLAP](https://github.com/free-audio/clap/blob/1.2.7/include/clap/events.h#L47-L83)

Para reproducir los casos en los límites de bloque, ejecuta `ctest --test-dir clap-build -C Release -R portable_dsp_clap_sine_native_host --output-on-failure`. El host compara 640 cuadros estéreo con cinco voces renderizadas independientemente. Cambia los cortes de bloque alrededor de la liberación y el corte de voz y comprueba los cinco mensajes `NOTE_END`. Si el host rechaza temporalmente una de dos notificaciones simultáneas, solo esa notificación se reenvía en la siguiente llamada.

Para comparar la salida CLAP real con el renderizador independiente de la ABI de C, compila los ejemplos CLAP e instala Portable DSP con `PORTABLE_DSP_BUILD_C_API=ON`. Desde el directorio de código fuente de Portable DSP, pasa el host compilado, el módulo de notas nativas y la biblioteca compartida instalada al script. Añade `--output comparison` para guardar los WAV PCM16 y PCM24 empaquetado de ambos renderizadores y el programa de notas de la ABI de C en un directorio nuevo.

```sh
python examples/clap/compare_native_wav.py "$host" "$module" "$library" --output comparison
```

Añade `--audition` para renderizar una versión de 1,408 segundos. Esta opción alarga los tiempos de las notas y conserva el ataque y la liberación del instrumento. Se puede oír el cambio de afinación durante la nota, la breve pausa después del acorde y la última nota sostenida antes del corte. Para guardar estos WAV, sustituye `--output comparison` por `--audition --output audition`.

El directorio de salida también contiene `notes.svg`, generado a partir del programa de notas de la ABI de C. Cada fila sigue un ID de nota. El tono y la ganancia se marcan en el cuadro indicado. El segmento claro muestra la liberación tras el apagado y la marca roja indica un corte inmediato.

La fila inferior muestra la muestra de mayor valor absoluto de cada ventana del WAV PCM24 de CLAP, considerando ambos canales. La escucha usa ventanas de 384 cuadros (8 ms). `peaks.json` conserva los códigos PCM exactos y la figura redondea las fracciones lineales de la escala completa.

![Cinco notas de la escucha y picos PCM24 medidos en el mismo eje](../../../../../sdk/portable-dsp/examples/clap/audition-note-timeline.svg)

<a id="clap-audition-effects"></a>

<a id="apply-an-effect-chain-to-the-audition"></a>
### Aplicar una cadena de efectos a la escucha

Después de exportar la escucha, pasa su `clap-24.wav` a este ejemplo. El ejemplo aplica un filtro paso alto de 880 Hz mediante la ABI de C y una ganancia lineal de 0,5 con la herramienta WAV independiente. Mide la entrada y la salida en las mismas ventanas de 384 cuadros y escribe `before-after.svg` junto a los WAV intermedio y final.

```sh
python examples/clap/process_audition_wav.py "$library" "$wavTool" audition/clap-24.wav effects
```

Se comprueba que el filtro produzca las mismas muestras con distintos tamaños de bloque y que la segunda etapa reduzca las amplitudes a la mitad con redondeo PCM. En el A4 final, el RMS de salida medido es el 22,28 % del original frente al 22,35 % calculado a partir del filtro y de la ganancia.

![Picos PCM24 medidos antes y después del filtro paso alto y la ganancia de 0,5](../../../../../sdk/portable-dsp/examples/clap/audition-effect-peaks.svg)

<a name="measure-polyphonic-clap"></a>

<a id="measure-the-eight-voice-callback"></a>
### Medir el procesamiento de ocho voces

El modo de medición usa 48 kHz, bloques de 256 cuadros y un hilo ordinario del anfitrión de referencia. Mide 20 000 llamadas por caso después de 128 bloques de calentamiento. El temporizador mide el tiempo transcurrido por llamada y compara las muestras de la ejecución directa y CLAP.

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-benchmark
```

En tres ejecuciones de Windows con Core i5-6600, la mediana con ocho voces activas fue de 24,1 a 24,3 µs directamente y de 23,8 a 24,0 µs mediante CLAP. El percentil 99 de CLAP fue de 62,2 a 148,3 µs. De 29 a 34 llamadas de 20 000 por ejecución superaron el periodo de 5,333 ms. La medición en un DAW de producción sigue pendiente.

<a id="run-independent-clap-validation"></a>
## Ejecutar la validación independiente de CLAP

Para añadir la validación independiente a CTest, indique la ruta del ejecutable verificado de la [versión 0.4.1 de clap-validator](https://github.com/free-audio/clap-validator/releases/tag/0.4.1). Reutilice el directorio de compilación CLAP ya configurado.

```sh
cmake -S examples/clap -B clap-build -DCLAP_VALIDATOR_EXECUTABLE="/path/to/clap-validator"
ctest --test-dir clap-build -C Release -R portable_dsp_clap_validator --verbose
```

En Windows se ejecutó la batería completa. Pasaron 32 pruebas, se omitieron 12 y no hubo fallos. Las pruebas aplicables incluyen la automatización de parámetros, la entrada de estado no válida y la reproducibilidad tras guardar y cargar el estado. La validación en una DAW de producción es un paso aparte.

<a id="compatibility-and-distribution"></a>
## Compatibilidad y distribución

La API se ofrece como versión preliminar del código fuente. Compile la biblioteca con el compilador y el entorno de ejecución del consumidor. La versión preliminar no garantiza la ABI de C++ ni resultados de coma flotante idénticos entre herramientas. Recompile los consumidores cuando cambie la API y conserve el identificador del commit con cada compilación distribuida.

Copie este directorio completo para compilar desde el código fuente en otro proyecto. La compilación y el paquete instalado del núcleo funcionan sin archivos OSTF ni SDK de plugins. La versión preliminar incluye ganancia, un retardo fijo con estado y un ejemplo independiente en C++. Compile por separado el ejemplo opcional de CLAP. Los adaptadores VST3 y AU siguen en la hoja de ruta.

El código y el ejemplo usan la licencia MIT. Incluya el aviso de licencia al distribuir la biblioteca o su código fuente. [License](../../../../../sdk/portable-dsp/LICENSE)

<a name="streaming-dc-block"></a>

<a id="remove-dc-from-a-live-stream"></a>
## Quitar la componente continua en una señal en directo

Obtén los coeficientes con `design_first_order_high_pass`. El corte está a −3 dB y la ganancia en continua es cero. Prepara un `Biquad` a la misma frecuencia de muestreo y reutilízalo entre bloques. El corte debe estar por encima de 0 y por debajo de Nyquist. Si el diseño es inválido o inestable tras el redondeo, el resultado es un `optional` vacío. El ejemplo usa una entrada estéreo constante a 48 kHz con corte a 20 Hz. La herramienta WAV también permite estimar una media para todo el archivo. [C++ API](../../../../../sdk/portable-dsp/include/portable_dsp/biquad.hpp) · [C++ example](../../../../../sdk/portable-dsp/examples/standalone/remove_dc.cpp)

Tras 100 ms se midieron aproximadamente +8,73 × 10⁻⁷ y −4,36 × 10⁻⁷. Los bloques de 257 y 1024 cuadros produjeron muestras idénticas.

La función opcional ABI 1 `portable_dsp_c_design_first_order_high_pass` completa un registro de coeficientes para el Biquad de C. Si el diseño es inválido, devuelve `PORTABLE_DSP_C_INVALID_ARGUMENT` y conserva el registro. [C API](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h) · [C example](../../../../../sdk/portable-dsp/examples/c-api/main.c)

```c
portable_dsp_c_biquad_coefficients coefficients;
portable_dsp_c_biquad* filter = NULL;
int32_t status = portable_dsp_c_design_first_order_high_pass(48000, 20, &coefficients);
if (status == PORTABLE_DSP_C_OK) {
    status = portable_dsp_c_biquad_create(48000, 1024, 2, &coefficients, &filter);
}
```

En una aplicación Python independiente, llama a `design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)` y pasa el resultado a `Biquad` en `coefficients` con la misma frecuencia de muestreo. [Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_biquad.py)

```python
from array import array
from portable_dsp_biquad import Biquad, design_first_order_high_pass

coefficients = design_first_order_high_pass(library_path, sample_rate_hz=48000, cutoff_hz=20)
with Biquad(library_path, sample_rate_hz=48000, max_block_frames=1024,
            channels=2, coefficients=coefficients) as biquad:
    block = array("f", [0.25, -0.125]) * 1024
    biquad.process(block)
```

<a name="standalone-high-pass-wav"></a>

<a id="filter-a-pcm16-wav"></a>
<a id="apply-a-high-pass-to-a-pcm16-or-pcm24-wav"></a>
### Aplicar un paso alto a WAV PCM16 o PCM24

Acepta PCM16 y PCM24 empaquetado, mono o estéreo. El filtro conserva su estado entre bloques y mantiene la profundidad y el número de fotogramas. En la salida PCM24 se incluye `sampleBits: 24`. Usa `--describe` para leer el descriptor JSON. [CLI para WAV](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_high_pass_wav.py)

```sh
python examples/c-api/portable_dsp_high_pass_wav.py --describe
python examples/c-api/portable_dsp_high_pass_wav.py /path/to/libportable_dsp_c.so input.wav filtered.wav --cutoff-hz 20
```

<a name="standalone-high-pass-over-mcp"></a>

<a id="apply-high-pass-over-local-mcp"></a>
### Aplicar el filtro desde MCP local

El MCP local muestra `portable_dsp_wav_high_pass` cuando la biblioteca ofrece el diseño pasaaltos y Biquad. Pasa `source`, `destination` y `cutoffHz`. La respuesta incluye el nombre del nuevo WAV y el informe. [MCP](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_wav_mcp.py)

La frecuencia de corte debe estar por debajo de la mitad de la frecuencia de muestreo de entrada. Indica los nombres de entrada y salida con rutas relativas al directorio de audio del servidor.

```json
{"name":"portable_dsp_wav_high_pass","arguments":{"source":"input.wav","destination":"filtered.wav","cutoffHz":20}}
```

<a name="standalone-high-pass-measurement"></a>

<a id="measure-the-before-and-after-wavs"></a>
### Medir los WAV antes y después del filtro

Usa el cliente de dos servidores con `--high-pass-hz 20 --frames-per-window 1200`. Con PCM16 a 48 kHz y entrada izquierda constante de 0,25, los picos de salida a partir de 25 ms y 75 ms fueron 0,010803 y 0,000031. La última ventana de un cuadro midió cero. [WAV comparison](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_delay_inspect_mcp.py)

Para reproducir la medición, crea `constant.wav` en PCM16 estéreo a 48 kHz con 4801 cuadros. Usa `8192` en todas las muestras izquierdas y `-4096` en las derechas.

```sh
python examples/c-api/portable_dsp_delay_inspect_mcp.py \
  SHARED_LIBRARY examples/standalone/wav_gain_mcp.py WAV_TOOL \
  AUDIO_DIR constant.wav filtered.wav --high-pass-hz 20 --frames-per-window 1200
```

| Inicio de ventana (ms) | Pico de entrada izquierdo | Pico de salida izquierdo | RMS de salida izquierdo |
| ---: | ---: | ---: | ---: |
| 0 | 0.25 | 0.249664 | 0.099642 |
| 25 | 0.25 | 0.010803 | 0.004306 |
| 50 | 0.25 | 0.000458 | 0.000186 |
| 75 | 0.25 | 0.000031 | 0.000009 |
| 100 | 0.25 | 0 | 0 |

Las cuatro primeras ventanas contienen 1200 cuadros cada una. La última contiene un cuadro. La cuantización PCM16 puede redondear a cero una salida pequeña del filtro.

<a name="peaking-eq-biquad-project"></a>

<a id="reuse-a-peaking-eq-in-an-ostf-project"></a>
### Reutiliza el ecualizador de campana en un proyecto OSTF

La comparación con `--peaking-eq` guarda los cinco coeficientes del diseñador nativo en el nodo `biquad` de un proyecto 6.0. El grafo usa 48 kHz. Se procesan tonos de 1.200 Hz y 6.000 Hz y se comparan ambos SDK con el motor nativo independiente.

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --peaking-eq --output-directory peaking-eq-check
node examples/sdk/compare-high-pass-biquad.mjs peaking-eq-check
```

Usa `--notch` y un directorio de salida nuevo para comparar un filtro de rechazo a 60 Hz con Q 1. Ambos SDK procesan tonos de 60 y 120 Hz con los mismos coeficientes guardados en OSTFP.

<a name="band-pass-biquad-project"></a>
<a id="reuse-a-band-pass-in-an-ostf-project"></a>

### Reutilizar un paso de banda en un proyecto OSTF

`--band-pass` guarda un diseño de 1.200 Hz y Q 5 en el Serial Biquad existente. Las señales de 1.200 Hz y 6.000 Hz se procesan en canales separados.

```console
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --band-pass --output-directory band-pass-check
node examples/sdk/compare-high-pass-biquad.mjs band-pass-check
```

En Windows, ambos SDK generaron los mismos 4.800 fotogramas estéreo Float64. Redondeados a Float32, coincidieron con el motor independiente. Los dos validadores no emitieron diagnósticos.

<a name="high-pass-biquad-project"></a>

<a id="reuse-a-designed-high-pass-in-an-ostf-project"></a>
### Reutilizar el filtro en un proyecto OSTF

El ejemplo Python guarda los coeficientes en un nodo OSTF `biquad` y mide 4800 cuadros estéreo a 48 kHz. El ejemplo JavaScript lee el mismo proyecto y entrada. Los bytes Float64 coinciden, y al redondear a Float32 se obtiene la salida del Biquad nativo. [Python](../../../../../examples/sdk/compare-high-pass-biquad.py) · [JavaScript](../../../../../examples/sdk/compare-high-pass-biquad.mjs)

```mermaid
flowchart LR
    Design["Portable DSP · 20 Hz at 48 kHz"] --> Coefficients["Five coefficients"]
    Coefficients --> Native["Independent Biquad · Float32 output"]
    Coefficients --> Project["OSTFP · biquad node"]
    Project --> Serial["JavaScript / Python · Float64 output"]
    Serial --> Compare["Round to Float32 and compare bytes"]
    Native --> Compare
```

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --output-directory high-pass-check
node examples/sdk/compare-high-pass-biquad.mjs high-pass-check
```

<a id="clap-audition-ostfp"></a>

<a id="reopen-the-audition-and-its-effect-chain-from-ostfp"></a>
### Reabrir la audición y sus efectos desde OSTFP

El ejemplo recibe el WAV original `clap-24.wav` y el WAV procesado por separado `high-pass-half-gain.wav`. Guarda el original en `assets/audition.wav`, lo vincula a un recurso de Core y guarda el filtro pasaaltos de 880 Hz y la ganancia lineal de 0,5 en el documento Portable DSP.

```sh
python examples/sdk/compare-high-pass-biquad.py SHARED_LIBRARY --audition clap-24.wav high-pass-half-gain.wav --output-directory audition-project
node examples/sdk/compare-high-pass-biquad.mjs audition-project --audition
```

Ejecuta los comandos desde la raíz del repositorio con ambos SDK disponibles. Python reabre `filter.ostfp`, decodifica el WAV archivado y entrega PCM Float64 a la entrada `main`. JavaScript coteja el WAV archivado y los archivos de comparación con `receipt.json` y compara las salidas. En Windows, los 67 584 cuadros estéreo Float64 coincidieron byte a byte. Tras redondear a PCM24, la diferencia con el WAV procesado por separado fue de un código como máximo. El proceso por archivos cuantiza entre etapas y el grafo conserva Float64 en ambas.

JavaScript también decodifica el WAV PCM24 vinculado antes de procesarlo y coteja su entrada Float64 con la de Python. El ejemplo rechaza el PCM de comparación alterado aunque se haya actualizado su huella. También rechaza un WAV PCM16 vinculado o la ausencia del vínculo con el recurso de Core.

Escucha `output.wav` en el directorio de comparación. Contiene la salida del grafo guardado en PCM24 estéreo a 48 kHz. El registro incluye su SHA-256 y JavaScript coteja las muestras del WAV con las de su propia salida Float64 redondeada. Cuando la verificación de Linux pasa, el artefacto `portable-dsp-ostfp-audition` contiene el WAV, el OSTFP y el registro.

<a id="clap-audition-ostfp-levels"></a>

<a id="compare-the-archived-source-and-the-rendered-wav"></a>
### Comparar el WAV archivado con el WAV renderizado

Mide ambos WAV con el inspector independiente. La vista previa resuelve la grabación original mediante el vínculo de Core y coteja los dos WAV con el registro de renderizado.

```sh
python examples/sdk/preview-ostfp-audition.py audition-project WAV_TOOL audition-levels
```

El WAV archivado se guarda como `source.wav`. Las barras de `levels.svg` indican picos y las líneas indican RMS, con escalas comunes de tiempo y amplitud. `levels.json` registra ambos valores por canal y ventana de 384 cuadros, junto con las huellas del proyecto y los WAV. En Windows, el RMS de cada canal para el archivo completo fue de 0,08593 antes del procesamiento y 0,02150 después, en una escala lineal normalizada.

<a name="measure-polyphonic-clap-bends"></a>

<a id="find-active-regions-and-attacks"></a>
## Localizar regiones activas y ataques

Analiza un canal WAV PCM16 mono o estéreo de 8 a 48 kHz durante un máximo de 60 segundos. Las regiones usan ventanas RMS de 10 ms. Baja release para conservar finales suaves. Las pausas menores que gap_ms se unen pero no cuentan para min_active_ms. Las letras suministradas admiten los mismos ajustes y conservan los límites anteriores por defecto.

```sh
cd sdk/portable-dsp/examples/c-api
python -c "from pathlib import Path; from itertools import chain, repeat; from transient_demo import drums, write; write(Path('eight-hits.wav'), chain(repeat(0, 4800), drums()))"
python portable_dsp_activity.py eight-hits.wav --gap-ms 100
python -m unittest test_portable_dsp_activity
```

```text
analyze_activity_wav(source, *, channel=0, start_frame=0, frame_count=None,
    threshold=0.01, release=None, gap_ms=300, min_active_ms=0,
    rise_db=9.0, spacing_ms=30) -> dict
lyric_candidates_wav(..., lines=lines, release=None, min_active_ms=0) -> dict
ValueError outside: 0 < release <= threshold <= 1 (linear RMS, None = threshold)
                    0 < rise_db <= 120
                    gap_ms 10..60000, min_active_ms 0..60000, spacing_ms 5..60000
regions / attacks: [startFrame, endFrameExclusive) on the source clock
attacks: peakFrame, peak, rms, referenceRms, riseDb (null after silence)
48 kHz    0.10  0.60  1.10  1.60  2.10  2.60  3.10  3.60 s
           |     |     |     |     |     |     |     |
frames   4800 28800 52800 76800 100800 124800 148800 172800
```

Los ataques comparan ventanas RMS de 5 ms con los 20 ms anteriores. No se marcan los primeros 20 ms. Se exigen threshold y rise_db. Con silencio previo la relación en dB queda indefinida. Se conserva la primera ventana válida de cada intervalo mínimo. La última puede ser parcial. El pico localiza una muestra dentro de la ventana. Las marcas no distinguen clics, percusión y consonantes.

<a id="preview-a-timed-lyric-track-from-a-wav"></a>
## Previsualizar una pista de letra desde un WAV

Elige un canal vocal y una fuente de texto. Sin archivo se usa el reconocedor de Windows de la sección siguiente para proponer frases y palabras. Falta validar el canto. Con un archivo UTF-8, escribe una línea por pasaje separado. Sin reconocedor, se asignan las líneas en orden mediante ventanas de valor eficaz de 10 ms. No se verifica el texto. El acompañamiento continuo puede ocultar pausas.

```sh
cd sdk/portable-dsp/examples/c-api
python portable_dsp_lyrics.py vocal.wav --layer-id lead --language ja-JP --lines lyrics.txt --lrc guide.lrc
python portable_dsp_lyrics.py vocal.wav --layer-id lead --language ja-JP --lrc recognized.lrc
python -m unittest test_portable_dsp_lyrics
```

```text
lyric_candidates_wav(source, *, layer_id, language, provider=None, lines=None,
    channel=0, start_frame=0, frame_count=None, threshold=0.01, gap_ms=300,
    release=None, min_active_ms=0) -> dict
lyric_lrc(track) -> str

16 kHz     [2400,9600)      [14400,21600)
              220+330 Hz        220+330 Hz
lyrics.txt    空                空
LRC           [00:00.15]空      [00:00.90]空
```

Usa PCM16 mono o estéreo de 8 a 48 kHz durante 60 segundos como máximo. Elige provider o lines. El umbral RMS está en (0,1] y gap_ms es un entero de 10 a 60000. Un recuento distinto genera ValueError. Revisa los límites aunque coincidan. Conserva el JSON con fotogramas, finales, repeticiones, confianza y hash PCM. LRC solo conserva texto e inicios en centésimas. Se rechazan tiempos duplicados, corchetes e inicios desde 100 minutos. No se sobrescriben archivos ni se modifica la partitura.

<a id="locate-spoken-words-in-a-wav"></a>
## Localizar palabras habladas en un WAV

Busca palabras en una pista de narración. Compila el proveedor local con Windows PowerShell y .NET Framework y ejecuta Python 3.11 o posterior. Se requiere el idioma de dictado instalado. Selecciona un canal de un WAV PCM16 mono o estéreo, de 8 a 48 kHz, hasta 60 segundos. Identifica la capa de cada toma. El ejemplo no usa micrófono ni servicio en red.

```powershell
cd sdk/portable-dsp/examples/c-api
Add-Type -AssemblyName System.Speech
$speech = [System.Speech.Recognition.SpeechRecognitionEngine].Assembly.Location
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo "/reference:$speech" /reference:System.Web.Extensions.dll SpeechProvider.cs
$voice = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voice.SelectVoice("Microsoft Haruka Desktop")
$env:OSTF_SPEECH_TEST_WAV = Join-Path $env:TEMP ([guid]::NewGuid().ToString() + ".wav")
$voice.SetOutputToWaveFile($env:OSTF_SPEECH_TEST_WAV)
$voice.Speak("今日はいい天気です。明日は音楽を聞きます。")
$voice.Dispose()
python portable_dsp_transcribe.py $env:OSTF_SPEECH_TEST_WAV --language ja-JP --layer-id narration
python -m unittest test_portable_dsp_transcribe
```

```text
transcribe_wav(source, *, layer_id, language, provider, channel=0,
               start_frame=0, frame_count=None) -> dict
provider(pcm16le_bytes, sample_rate_hz, language) -> {engine, language, phrases}
phrase: text, pcm (base64 of exact mono samples), words
word: text, confidence [0,1], startTicks, durationTicks (100 ns from phrase start)

22,050 Hz | [0, 30800)             [49280, 89980)
          | 今日はいい天気です        明日は音楽を聴きます
          |                              音楽 [61380, 70620)
```

Busca la palabra en words del JSON. Los intervalos usan fotogramas del original desde cero y excluyen el final. El usuario identifica la capa. Los límites y la confianza son estimaciones. Se incluye el hash del PCM seleccionado. Una coincidencia ausente o ambigua o un tiempo inválido genera ValueError. Sin reconocimiento se devuelve no-recognition. Si falta el proveedor o el idioma, la operación falla. Revisa los candidatos antes de editar. El audio y la partitura se conservan.

<a id="compare-a-take-with-background-noise"></a>
## Comparar una toma con el ruido de fondo

Selecciona un pasaje de ambiente y otro con el instrumento. Usa un perfil por pasaje y canal. Incluye solo ventanas completas dentro de la selección. Mantén la ganancia y la frecuencia de muestreo. Compara las mismas bandas antes y después de un efecto o localiza la primera ventana con la potencia máxima de una celda. La música presente en la referencia también entra en la media.

```text
#include <portable_dsp/spectral_profile.hpp>
portable_dsp::SpectralProfile
  bool add(const SpectrumAnalyzer::Frame&)    ready frames, hop 256
  void reset()                              discard the entire selection
  uint64_t windows(), start_frame(), end_frame_exclusive()
  double bin_hz()
  optional<Bin> bin(size_t index)            0..512
    mean_power, max_power, max_start_frame
  optional<Band> compare(const SpectralProfile& measured,
                         size_t first_bin, size_t end_bin)
    reference_power, measured_power         sum of means over [first_bin,end_bin)
    change_db                               10 log10(measured / reference)

add -> false, unchanged: invalid power, wrong grid, gap or duplicate
bin / compare -> nullopt: empty, incompatible grid or invalid range
change_db -> nullopt: either power is zero

48 kHz       noise        noise + 750 Hz       change
[15,18)    1.6880e-7  ->    7.8079e-3        +46.6515 dB
[63,66)    1.9058e-7  ->    1.9058e-7         +0.0000 dB
```

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/noise_profile.cpp -o noise_profile
./noise_profile
```

El ejemplo suma un tono de 750 Hz al mismo ruido sintético y agrupa tres celdas por banda. Un cambio positivo indica mayor potencia. La diferencia no identifica la fuente ni determina la relación señal-ruido. El audio se conserva. La posición indica el inicio de la ventana de máxima potencia.

<a id="check-an-independent-meter-and-measure-playback-cost"></a>
## Verificar otro medidor y medir el coste de reproducción

Ejecuta desde sdk/portable-dsp con Python y NumPy 2.3.5. La referencia calcula la ponderación K a partir de los parámetros, realiza convolución directa y evalúa umbrales y percentiles en PCM16. Comparte el comparador. Sin la grabación CC0 de la sección siguiente, omite --recording y --emit y salta el comando de comparación. Usa un archivo de salida nuevo.

```sh
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/check_independent_loudness.py ./loudness_meter --recording timp_snare.wav --emit independent.json
python examples/c-api/compare_loudness.py examples/c-api/timp-snare.loudness.json independent.json
c++ -std=c++17 -O2 -Iinclude examples/loudness_playback_cost.cpp -o playback_cost
./playback_cost
```

```text
Windows x64 · Clang 23.1.6 -O2 · push + read_live
48000 Hz LR     p50 us    p99 us     max us   > interval / 4096
 32               2.9       3.3      3670.5      1
 64               5.0      71.8      7943.8      6
128               9.2      35.4      4480.2      6
256              17.8      98.7      5010.4      0
512              34.9     190.2      4612.1      0
```

En ambas frecuencias y configuraciones, las 12 selecciones generadas y la grabación coincidieron dentro de 1e−7 LU o dB. Posiciones, recuentos y picos lineales fueron idénticos. Tras 3 s de calentamiento se midieron 4096 bloques por caso con reloj monotónico. Los 20 casos están en examples/loudness-playback-windows.csv. En 35 de 81920 llamadas se superó la duración del bloque. La planificación del sistema influye y no permite predecir cortes en un DAW.

<a id="compare-loudness-reports-between-hosts"></a>
## Comparar informes de sonoridad entre aplicaciones

Usa el mismo PCM mono o estéreo L/R y los mismos fotogramas a 44100 o 48000 Hz. Reinicia los filtros sin remuestrear ni mezclar canales. La opción --report añade los metadatos y el SHA-256 del PCM seleccionado en float32 entrelazado little-endian. Compara informes completos con el mismo audio, reloj, intervalo y unidades. El ejemplo resta la referencia al candidato. Solo se aceptan ausencias comunes. No se aplica un umbral de aprobación.

Tras recompilar, ejecuta desde sdk/portable-dsp. El primer ejemplo mide un segundo y el segundo toda la grabación. La prueba de picos usa NumPy 2.3.5. Descarga la grabación por separado.

```sh
python examples/c-api/portable_dsp_loudness_wav.py timp_snare.wav ./loudness_meter --report --start-frame 441 --frame-count 44100
python examples/c-api/portable_dsp_loudness_wav.py timp_snare.wav ./loudness_meter --report > candidate.json
python examples/c-api/compare_loudness.py examples/c-api/timp-snare.loudness.json candidate.json
python examples/c-api/check_peak_44100.py ./loudness_meter timp_snare.wav
python examples/c-api/check_legacy_loudness.py ./previous_meter ./loudness_meter
```

```text
portable-dsp.loudness/1    loudness-v1.json
portable_dsp::LoudnessMeter
  static capabilities(uint32_t hz, unsigned channels) -> Capabilities { playback, offline }
  reset_selection(uint32_t rate_hz, unsigned channels, uint64_t start_frame, uint32_t max_frames) -> bool
  progress() const -> optional<Progress>
  read_live() const -> optional<Reading>
  read() const -> optional<Reading>
  read_range() const -> Range

bit    1 M    2 S    4 maxima    8 sample_peak    16 true_peak    32 I    64 LRA
       |------------ playback 31 ---------------------------|
       |---------------------- offline 127 ---------------------------------|

timp_snare.wav     44100 Hz   LR   [0,101788)
[0 ------------------------ 101430)       100 ms / 10 ms
[0 -------------------------------- 101788) PCM
M -94.3993 LUFS    I -19.5549 LUFS    S null    LRA null
sample 0.798859 linearFS    true 0.800568 linearFS    -1.932035 dBTP
```

[VSCO-2-CE · timp_snare.wav](https://raw.githubusercontent.com/sgossner/VSCO-2-CE/440300901dfe9275fd84e0b7763af1f8443ae62e/Miscellania%20Raw/Misc%201/timp_snare.wav) · [CC0 1.0](https://github.com/sgossner/VSCO-2-CE/blob/440300901dfe9275fd84e0b7763af1f8443ae62e/LICENSE)

Una frecuencia o configuración no admitida devuelve dos máscaras cero. Prepara antes de reproducir. push y read_live no reservan memoria y se usan en serie en un hilo. Se calcula el pico como si el audio terminara ahora, vaciando una copia del filtro. La sonoridad integrada y su recuento filtrado no están disponibles en directo. Usa read para la integrada y read_range para LRA fuera de línea. No se garantizan plazos del anfitrión.

Progress da intervalos absolutos desde start_frame hasta limit_end (capacidad) y processed_end (audio aceptado), sin incluir el final. Un bloque rechazado no avanza. loudness_end y maxima_end marcan pasos completos de 100 y 10 ms. Reading conserva posiciones relativas. Antes de recibir audio no hay lectura. El lector rechaza selecciones vacías. El silencio da picos lineales cero y dBTP nulo. Las ventanas silenciosas o incompletas dan niveles y posiciones nulos. M e I requieren 400 ms, S y LRA 3 s. Sin ventanas aceptadas el agregado es nulo. Una sola ventana da 0 LU de LRA. La diferencia con FFT 64× fue de 0,005879 dB en la grabación y como máximo 0,137762 dB en cinco pulsos desplazados.

<a id="measure-at-the-source-sample-rate"></a>
## Medir a la frecuencia de muestreo original

Para una mezcla a 44,1 kHz, recompila el programa y pasa el WAV mono o estéreo original. Se usa la frecuencia de la cabecera sin remuestrear. Divide el inicio en fotogramas entre sampleRateHz para obtener segundos. El ejemplo a 48 kHz sigue funcionando.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix44100.wav ./loudness_meter
```

```text
LoudnessMeter::reset(rate_hz, channels, max_frames) -> bool
rate_hz       10 ms      100 ms     400 ms      3 s      997 Hz S (mono, -20 dBFS)
44100           441        4410      17640   132300      -23.007524 LUFS
48000           480        4800      19200   144000      -23.010286 LUFS
44100 Hz   |-- 1323 frames --|------- 132300 frames -------|
           0               0.03 s                        3.03 s
```

Usa 44100 o 48000 Hz, uno o dos canales y un límite positivo de fotogramas. Para otras frecuencias reset devuelve false sin cambiar el estado y el lector genera ValueError. El argumento final opcional de --native-float y --trace vale 48000 por defecto. A 44,1 kHz la interpolación de cuatro fases estima picos a 176,4 kHz. El seno de amplitud uno a 11025 Hz y 45° dio +0,0453 dBTP. Con cuatro pares de frecuencia y fase, las estimaciones fueron de −0,2924 a +0,0453 dBTP.

<a id="compare-loudness-range-across-mixes"></a>
## Comparar el rango de sonoridad entre mezclas

Compara el mismo fragmento antes y después de aplicar compresión. Un LRA menor indica menos variación entre pasajes suaves y fuertes. Comprueba el número de ventanas aceptadas. Una sola ventana da 0 LU y aporta poca información sobre la mezcla.

```cpp
// After reset() and push(), outside the audio callback
const auto range = meter.read_range();
if (range.range_lu) std::printf("%.2f LU", *range.range_lu);
```

```text
LoudnessMeter::Range read_range() const
  std::uint32_t windows, gated_windows
  std::optional<double> low_lufs, high_lufs, range_lu
WAV JSON
  lraWindows, lraGatedWindows, lraLowLufs, lraHighLufs, loudnessRangeLu

1 kHz stereo, 20 s x 5             627 / 971
-20 LUFS                 +-----+              P95  -19.99330 LUFS
-35 LUFS          +------+     +------+       P10  -34.99330 LUFS
-50 LUFS   -------+                   +------ LRA   15.00000 LU
```

[EBU Tech 3342 (2023), §§3–5](https://tech.ebu.ch/docs/tech/tech3342.pdf) · [EBU Loudness test set v05 © EBU](https://tech.ebu.ch/publications/ebu_loudness_test_set)

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix.wav ./loudness_meter
python examples/c-api/check_loudness_reference.py --range-only /path/to/ebu-loudness-test-setv05.zip ./loudness_meter
```

Vuelve a compilar el programa. El cálculo fuera de línea reserva memoria y ordena ventanas completas de 3 s cada 100 ms. Se calcula la potencia media a partir de −70 LUFS y se descartan las ventanas más de 20 LU por debajo de esa media. LRA es P95 menos P10, con índices redondeados al más próximo y empates hacia arriba. Sin ventanas válidas no hay niveles ni rango. El último comando requiere Python 3.11 o posterior y un ZIP con licencia para investigación interna no comercial.

<a id="locate-the-loudest-windows"></a>
## Localizar los intervalos de mayor sonoridad

Para revisar un golpe de batería o un pasaje sostenido, divide el fotograma inicial entre sampleRateHz para obtener segundos. Vuelve a compilar el ejemplo de abajo. Los cuatro campos nuevos de Reading quedan vacíos si solo hay silencio o falta audio. Se comparan ventanas completas cada 10 ms desde el reinicio. En caso de empate se conserva la primera. Las lecturas actuales y los umbrales mantienen el paso de 100 ms.

```text
LoudnessMeter::Reading
  std::optional<double>        max_momentary_lufs, max_short_term_lufs
  std::optional<std::uint32_t> max_momentary_start_frame, max_short_term_start_frame
WAV JSON
  maxMomentaryLufs, maxMomentaryStartFrame, maxShortTermLufs, maxShortTermStartFrame
drums.wav (48 kHz)
  M          [1.10 ---- 1.50) s    -26.3174 LUFS
  S   [0.70 ----------------------------- 3.70) s    -27.8772 LUFS
```

[EBU Loudness test set v05 © EBU](https://tech.ebu.ch/publications/ebu_loudness_test_set) · [EBU Tech 3341 (2023), Table 1](https://tech.ebu.ch/docs/tech/tech3341.pdf#page=8)

```sh
python examples/c-api/check_loudness_reference.py /path/to/ebu-loudness-test-setv05.zip ./loudness_meter
```

Solo para investigación interna no comercial. Usa Python 3.11 o posterior y el ZIP con licencia aparte. El programa comprueba SHA-256 y lee sin reproducir. Las lecturas absolutas de las pruebas 1–5 y 7–23 pasaron en 60 archivos estéreo. Quedan fuera la prueba multicanal 6, la escala relativa y el rango de sonoridad.

<a id="measure-loudness-and-true-peak-at-48-khz"></a>
## Medir sonoridad y pico verdadero a 48 kHz

Comprueba una mezcla mono o estéreo antes de exportarla. El ejemplo C++17 mide dos señales sintéticas. Para un WAV PCM16 o PCM24 de 48 kHz, pasa al lector de Python la ruta del ejemplo compilado. En Windows incluye la extensión .exe. Se conserva el audio y su frecuencia de muestreo.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/loudness_meter.cpp -o loudness_meter
./loudness_meter
python examples/c-api/portable_dsp_loudness_wav.py mix.wav ./loudness_meter
```

```text
#include <portable_dsp/loudness_meter.hpp>
portable_dsp::LoudnessMeter
  bool reset(uint32_t rate_hz, unsigned channels, uint32_t max_frames)
  bool push(const float* pcm, size_t frames)
  optional<Reading> read() const
  reset: 48000 Hz, 1 or 2 channels, max_frames > 0, allocation may throw
  push: finite interleaved floats, 1..remaining frames, headroom allowed
  false -> invalid input, no samples consumed
  read: nullopt before input
  Reading: frames, loudness_end_frame, blocks, gated_blocks, sample_peak,
           true_peak, true_peak_dbtp, momentary_lufs, short_term_lufs, integrated_lufs
  measure_wav(source, executable) -> dict

997 Hz mono    |---- -20 dBFS ----| -60 dBFS |
               0 s               2 s        3 s
M (400 ms)                         [--------]   -63.0107 LUFS
S (3 s)        [----------------------------]   -24.7710 LUFS
I (-70 LUFS, -10 LU)       20 / 27 blocks       -23.3489 LUFS
12 kHz, 45 deg   sample -3.0103 dBFS   4x +0.0447 dBTP
```

[ITU-R BS.1770-5, Annexes 1–2](https://www.itu.int/dms_pubrec/itu-r/rec/bs/R-REC-BS.1770-5-202311-I%21%21PDF-E.pdf) · [EBU Tech 3341](https://tech.ebu.ch/loudness)

Se miden las últimas ventanas completas de 400 ms y 3 s cada 100 ms. La sonoridad integrada usa bloques completos que superan ambos umbrales. El silencio, la falta de bloques válidos o la duración insuficiente producen valores ausentes. Los picos incluyen el tramo final y se completa la interpolación con ceros sobre una copia. Los +0.0447 dBTP del seno de 12 kHz con pico teórico de 0 dB reflejan el error de interpolación. Reserva memoria con reset y ejecuta read fuera del procesamiento de audio, pues recorre todo el historial. La conformidad formal no está verificada.

<a id="track-a-frequency-band-over-time"></a>
## Seguir una banda de frecuencia en el tiempo

Usa un medidor por banda. Pasa cuadros ready consecutivos de SpectrumAnalyzer para mono o de StereoAnalyzer para Mid, Side y estéreo. La potencia estéreo suma Mid y Side y equivale a la media de ambos canales. Selecciona las frecuencias centrales dividiendo ambos límites por bin_hz y redondeando hacia arriba. Se excluye el límite superior.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/band_meter.cpp -o band_meter
./band_meter
```

```text
#include <portable_dsp/band_meter.hpp>
portable_dsp::BandMeter
  bool reset(uint32_t rate_hz, Source source, size_t first_bin, size_t end_bin,
             double attack_ms=10, double release_ms=150, uint32_t hold_ms=500)
  bool push(const SpectrumAnalyzer::Frame&, Reading&)
  bool push(const StereoAnalyzer::Frame&, Reading&)
  Reading: start_frame, end_frame_exclusive, peak_start_frame, rms, smoothed_rms, held_rms
  Source: mono | mid | side | stereo
  rate_hz > 0, 0 <= first_bin < end_bin <= 513, 0..60000 ms
  false -> invalid settings, clock, sequence, source or selected power
           state and output unchanged

48 kHz   Side [63,66)   3000 Hz   attack 0 ms   release 40 ms   hold 30 ms
start_frame    rms       smoothed_rms    held_rms
       1024    0.176777      0.176777    0.176777
       2048    0.000000      0.148304    0.176777
       2560    0.000000      0.129792    0.000000
```

![Nivel eficaz Side, suavizado y retenido](../../../../../sdk/portable-dsp/examples/band_meter.svg)

La primera lectura inicializa la pantalla. El ataque y la caída suavizan la potencia antes de extraer la raíz. Cero desactiva el suavizado en esa dirección. Se retiene el valor eficaz sin suavizar. Un valor igual o superior reinicia el plazo. Al vencer se adopta la lectura actual aunque sea inferior al valor suavizado. Reinicia al saltar. No mide el pico verdadero.

<a id="check-stereo-cancellation-in-mono"></a>
## Comprobar cancelaciones al pasar a mono

Comprueba un bus después de ampliar la imagen estéreo. Prepara un analizador C++17 por par y entrega muestras sincronizadas entre bloques. Reinicia al saltar. Tras las primeras 1024 muestras se actualiza cada 256. Una correlación global positiva puede ocultar cancelaciones en ciertas frecuencias.

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/stereo_meter.cpp -o stereo_meter
./stereo_meter
```

```text
#include <portable_dsp/stereo_analyzer.hpp>
portable_dsp::StereoAnalyzer
  bool reset(uint32_t sample_rate_hz, uint64_t first_frame = 0)
    false: zero rate or first_frame > UINT64_MAX - 1024, state unchanged
  Status push(float left, float right, Frame& output)
    invalid: no reset, nonfinite sample or clock overflow, neither input consumed
    collecting: output unchanged
    ready: [start_frame, end_frame_exclusive), bin_hz, left_rms, right_rms,
           mid_rms, side_rms, optional<double> correlation
           spectrum[0..512]: mid_power, side_power, optional<double> phase_rad

48 kHz       L         R       |phase|     Mid=(L+R)/2    Side=(L-R)/2
 750 Hz    +0.50     +0.50        0°         +0.50             0
3000 Hz    +0.25     -0.25      180°           0              +0.25
correlation +0.600000                RMS    0.353553         0.176777
```

El valor eficaz y la correlación normalizada sin retardo incluyen la componente continua y no usan ventana. Si un canal está en silencio, la correlación queda indefinida. La fase en radianes es derecha menos izquierda y se omite si alguna amplitud corregida es inferior a 0.000001. Suma las potencias unilaterales de Hann por banda. El tono de 3000 Hz desaparece al promediar los canales. Una sola frecuencia no determina el retardo.

<a id="monitor-a-continuous-audio-spectrum"></a>
## Medir el espectro de audio continuo

Usa un analizador C++17 por canal para comparar la entrada y salida de un efecto, visualizar pistas y buses o examinar armónicos de un oscilador. Créalo antes del procesamiento, conserva el estado entre bloques y reinicia al saltar. Tras las primeras 1024 muestras hay un resultado cada 256. Solo ready actualiza el cuadro. Copia los valores para la pantalla a otro búfer.

```cpp
#include <portable_dsp/spectrum_analyzer.hpp>
using Meter = portable_dsp::SpectrumAnalyzer;
Meter meter;
Meter::Frame frame;
if (!meter.reset(48000, 0)) return 1;
for (float sample : samples) {
    const auto state = meter.push(sample, frame);
    if (state == Meter::Status::invalid) return 1;
    if (state == Meter::Status::ready) consume(frame);
}
```

```text
bool reset(uint32_t sample_rate_hz, uint64_t first_frame = 0)
  false -> rate == 0 or first_frame > UINT64_MAX - 1024 (state unchanged)
Status push(float sample, Frame& output)
  invalid -> no reset, nonfinite input or clock overflow (no advance)
  collecting -> incomplete window or hop
  ready -> [start_frame, end_frame_exclusive), peak, rms, bin_hz,
           spectrum[513], amplitude[513], power[513]

48 kHz   750 Hz       3000 Hz
           |             |
        0.500000      0.250000      amplitude
           |             |
        0.353553      0.176777      band RMS
           +---sqrt(a²+b²)---+
                0.395285            RMS
```

```sh
cd sdk/portable-dsp
c++ -std=c++17 -O2 -Iinclude examples/spectrum_meter.cpp -o spectrum_meter
./spectrum_meter
```

El pico y el valor eficaz usan las muestras originales. La FFT compleja usa una ventana de Hann periódica. Multiplica el índice por bin_hz para obtener la frecuencia. Amplitude estima el pico de una senoide aislada centrada en una celda. La raíz de la suma de power por banda da el nivel ponderado por la ventana. El ejemplo divide en 1500 Hz. No requiere detectar notas.

<a id="measure-pitch-and-level-in-a-pcm-window"></a>
## Medir el tono y el nivel en una ventana PCM

Ejecuta este prototipo de Python en el directorio de ejemplos c-api. Pasa muestras normalizadas de un canal. El canal y el primer fotograma identifican la selección en la grabación original.

```python
from portable_dsp_analysis import analyze_pcm_window
import math

pcm = [0.5 * math.sin(math.tau * 440 * i / 16000) for i in range(1600)]
result = analyze_pcm_window(pcm, sample_rate_hz=16000, start_frame=3200)
print(result["pitchHz"], result["peak"], result["rms"])
```

```text
analyze_pcm_window(samples, *, sample_rate_hz, start_frame, channel=0,
                   min_hz=80.0, max_hz=1000.0, cache=None) -> dict
ValueError: 1 <= min_hz < max_hz <= sample_rate_hz / 4  (required)
            L = ceil(sample_rate_hz / min_hz) <= 1024
            3L + 1 <= len(samples) <= 4096
PCM 16 kHz   3200 |~~~~ 440 Hz ~~~~| 4800 (exclusive)
                  +-> pitchHz 440.108   peak 0.5   rms 0.353553
```

Usa muestras finitas de −1 a 1 y posiciones enteras desde cero. El pico y el valor eficaz incluyen la componente continua. El análisis de tono la elimina. Un tono nulo indica el motivo. La periodicidad no demuestra el aislamiento de una fuente.

<a id="reuse-unchanged-pcm-windows"></a>
## Reutilizar ventanas PCM sin cambios

Comparte una caché en memoria por trabajador sin conexión entre los ejemplos de PCM, tono WAV, contorno y notas candidatas. Cada llamada valida la entrada y calcula SHA-256 sobre las muestras del canal en formato binary64 little-endian. Deben coincidir el resumen, el intervalo, el canal, la frecuencia de muestreo, los límites de tono y el motor. El WAV se vuelve a leer. Al descartar la caché se liberan las entradas.

```python
from portable_dsp_analysis import PcmWindowCache, analyze_pcm_window

cache = PcmWindowCache(capacity=64)
pcm = [0.0] * 1024
options = dict(sample_rate_hz=16000, start_frame=0, cache=cache)
first = analyze_pcm_window(pcm, **options)
assert analyze_pcm_window(pcm.copy(), **options) == first
pcm[0] = 0.25
assert analyze_pcm_window(pcm, **options)["peak"] == 0.25
assert (cache.hits, cache.misses) == (1, 2)
```

```text
WAV     [440 Hz] [440 Hz] [440 Hz]
           |        |        |
edit    [440 Hz] [silence] [440 Hz]
         reuse    compute   reuse
```

La capacidad se mide en ventanas. Se exige un entero de 1 a 4096 o se genera ValueError. Se descarta primero la ventana que lleva más tiempo sin usarse. Omite cache para conservar el comportamiento original. Cada resultado es un diccionario independiente.

<a id="estimate-a-pitch-contour-from-a-pcm-wav"></a>
## Estimar el contorno de altura y previsualizar notas candidatas

El [ejemplo de Python](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py) analiza sin conexión un canal seleccionado. Cada ventana completa aporta su posición en la fuente, la altura en Hz y la periodicidad. Las ventanas sin una estimación utilizable quedan en el JSON con el motivo.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --hop-frames 2048 --window-count 8
```

<a id="preview-note-candidates-on-the-source-frame-grid"></a>
### Previsualizar notas candidatas en la cuadrícula de origen

Con `--min-note-windows 2`, se agrupan al menos dos ventanas contiguas con la misma nota MIDI más cercana a partir de La4 = 440 Hz. El silencio y los cambios de altura separan los grupos. El final es exclusivo y la resolución temporal depende de la ventana.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2
```

<a id="align-wav-note-candidates-to-the-score"></a>
### Alinear notas candidatas de WAV con el score

Los comandos requieren una compilación de desarrollo que incluya la API de ticks de origen de Core. Utiliza el SDK de Python de este checkout y compila el SDK de JavaScript desde la misma revisión. La API devuelve posiciones fraccionarias en el orden escrito y prolonga el último tempo. El llamante decide la cuantización y la colocación en clips.

Ejecuta los dos comandos desde la raíz del repositorio con el SDK de Python instalado. El primero genera las notas candidatas y el segundo muestra su posición en el score. `--wav-origin-tick` fija el tick de origen para el fotograma cero del WAV. Los límites conservan sus fracciones exactas según el mapa de tempo.

```sh
python sdk/portable-dsp/examples/c-api/portable_dsp_pitch_wav.py examples/sdk/anchored-sustain/source.wav --start-frame 0 --frame-count 2048 --window-count 8 --min-note-windows 2 > note-candidates.json
python examples/sdk/preview-audio-note-alignment.py examples/6.0/a-path-into-the-chorus.ostf note-candidates.json --wav-origin-tick 960 --snap-ticks 120
```

`--snap-ticks 120` también muestra la cuadrícula más cercana de 120 ticks y el error de cada límite. En caso de empate, se elige el índice de cuadrícula par. Si los dos extremos coinciden al redondear, se conserva el intervalo exacto y se indica que la nota quedó reducida a un punto. Se sigue el orden escrito del score y los archivos solo se leen.

<a id="stage-wav-note-candidates-in-an-empty-clip"></a>
### Preparar notas WAV en un clip vacío

Reutiliza el JSON del ejemplo WAV anterior. Revisa las posiciones de cuadrícula que produce el primer comando antes de ejecutar el segundo. Este vuelve a calcular la alineación con los bytes del score y del análisis y crea un archivo separado si todas las notas encajan. El ejemplo llama a la API pública de Core de la versión de desarrollo.

```sh
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment.json
python examples/sdk/preview-audio-note-alignment.py examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment.json --track lead --clip lead-1 --stage-output candidate.ostf
```

El destino es un clip vacío y activo en una pista melódica activa sin grupos de tomas. Las notas existentes de esa pista no pueden solaparse con las candidatas. Solo se edita la lista de notas del clip y la velocidad queda sin asignar. El ejemplo se vuelve a abrir con la nota MIDI 69 desde el tick 1440 hasta el 1800.

<a id="review-and-stage-wav-note-candidates-in-javascript"></a>
<a id="stage-wav-note-candidates-in-javascript"></a>
### Revisar y preparar notas WAV con JavaScript

Reutiliza el JSON de análisis WAV. Compila primero el SDK de TypeScript con `npm ci --prefix sdk/typescript` y `npm run build --prefix sdk/typescript`. El ejemplo también admite una instalación aislada mediante `OSTF_TEST_INSTALLED_NPM` con el directorio del paquete.

```sh
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --wav-origin-tick 1440 --snap-ticks 120 > reviewed-alignment-js.json
node examples/sdk/preview-audio-note-alignment.mjs examples/sdk/composition-with-intro.ostf note-candidates.json --review reviewed-alignment-js.json --track lead --clip lead-1 --stage-output candidate-js.ostf
```

Python y JavaScript pueden preparar un Core a partir de la revisión del otro. Ambos ejemplos llaman a la API pública de Core para preparar el candidato. En Windows se cotejaron los valores JSON, los rechazos y los bytes del Core. La estimación de altura del WAV se realiza en Python.

<a id="measure-128-pitch-bends-per-block"></a>
## Medir 128 cambios de Pitch Bend por bloque

Usa `--sine-poly-bend-benchmark` con el mismo ejecutable y módulo. Cada bloque de 256 fotogramas a 48 kHz recibe 16 cambios en cada uno de ocho canales. La prueba mide 20000 llamadas tras el calentamiento y compara las muestras Float32 con el DSP directo.

Windows x64, compilación Release con Clang 23.1.6. El tiempo transcurrido incluye la planificación del sistema. El período del bloque es de 5333 µs.

| Ruta | Mediana µs | P99 µs | Máximo µs | Supera el período |
| --- | ---: | ---: | ---: | ---: |
| Portable DSP | 26.2 | 130.7 | 27710.1 | 9 |
| CLAP | 43.9 | 308.1 | 7653.6 | 11 |

<a id="measure-polyphonic-clap-note-volume"></a>
<a id="measure-128-held-note-volume-events-per-block"></a>
## Medir 128 eventos de volumen de nota por bloque

Cada bloque de 256 cuadros a 48 kHz contiene 16 eventos de volumen para cada una de ocho notas. Tras comparar 128 bloques estéreo con el DSP directo, se miden 20 000 llamadas por ruta.

```sh
./clap-build/portable_dsp_clap_test \
  ./clap-build/portable_dsp_sine_poly_clap.clap --sine-poly-volume-benchmark
```

Tres ejecuciones de Windows x64 Release en un Core i5-6600. El tiempo transcurrido incluye la planificación del sistema y el período del búfer fue de 5,33 ms.

| Ruta | Mediana µs | P99 µs | Veces por encima de 5,33 ms |
| --- | ---: | ---: | ---: |
| Portable DSP | 29.8–31.1 | 104.8–142.6 | 5, 0, 1 |
| CLAP | 30.4–31.8 | 108.7–157.2 | 4, 4, 1 |

<a name="score-pitch-bend-audition"></a>

<a id="audition-a-saved-score-pitch-bend"></a>
## Escuchar un Pitch Bend guardado en Core

Core guarda un `value14` MIDI cuyo centro es 8192. La preescucha usa el rango explícito del receptor y comprueba la nota y los eventos que la señalan. El mapa de tempo traduce Source Tick a fotogramas, y el motor independiente recibe frecuencias absolutas en Hz.

| Evento | Source Tick | Fotograma | Hz |
| --- | ---: | ---: | ---: |
| Nota base | 240 | 12000 | 440.00 |
| Máximo | 480 | 24000 | 493.88 |
| Mínimo | 720 | 36000 | 392.00 |
| Centro | 960 | 52000 | 440.00 |
| Fin de nota | 1200 | 68000 | |

```sh
python examples/sdk/preview-pitch-bend.py examples/sdk/pitch-bend-audition.ostf bend.json --bend-range 2
node examples/sdk/preview-pitch-bend.mjs examples/sdk/pitch-bend-audition.ostf bend-js.json --bend-range 2
python sdk/portable-dsp/examples/c-api/portable_dsp_sine_voice_wav.py SHARED_LIBRARY bend.json bend.wav
```

El ejemplo cubre una sola nota sostenida y sus eventos asignados. El estado del receptor MIDI y la reproducción completa corresponden al host. [Ejemplo Core](../../../../../examples/sdk/pitch-bend-audition.ostf) · [Código Python](../../../../../examples/sdk/preview-pitch-bend.py)

Ambos ejemplos integran los BPM decimales originales con el SDK y redondean los empates hacia el par. Los eventos y el WAV de la muestra coinciden. [JavaScript](../../../../../examples/sdk/preview-pitch-bend.mjs)

<a name="c-api-for-resetting-processors-and-rendering-a-voice-pool"></a>
<a id="c-processor-lifecycle"></a>

## API C para reiniciar procesadores y renderizar un grupo de voces

[Cabecera C](../../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

| Operación | Cuándo usarla |
|---|---|
| `portable_dsp_c_capability_id` | Enumerar los ID de capacidades de la biblioteca instalada. |
| `portable_dsp_c_delay_process_planar` | Procesar entradas y salidas de retardo Float32 por separado. |
| `portable_dsp_c_delay_reset` | Borra el historial del retardo. |
| `portable_dsp_c_low_pass_reset` | Borra el historial del filtro paso bajo. |
| `portable_dsp_c_biquad_reset` | Borra el historial del filtro bicuadrático. |
| `portable_dsp_c_low_pass_process_planar` | Procesa el filtro paso bajo con canales separados. |
| [`portable_dsp_c_low_pass_set_cutoff`](#change-the-cutoff-through-c-and-python) | Cambia el corte de un filtro paso bajo en curso. |
| `portable_dsp_c_biquad_process_planar` | Procesa el biquad con canales separados. |
| `portable_dsp_c_fir_process_planar` | Aplica el FIR con canales separados. |
| `portable_dsp_c_fir_reset` | Borra el historial del filtro FIR. |
| `portable_dsp_c_compressor_process_planar` | Comprime canales Float32 separados con un detector compartido. |
| `portable_dsp_c_compressor_reset` | Reinicia la envolvente del compresor. |
| `portable_dsp_c_sample_peak_limiter_process_planar` | Procesa canales Float32 separados con un limitador vinculado. |
| `portable_dsp_c_sample_peak_limiter_drain_planar` | Extrae la cola anticipada en búferes de canal separados. |
| `portable_dsp_c_sample_peak_limiter_reset` | Reinicia la envolvente del limitador de picos de muestra. |
| `portable_dsp_c_sine_voice_pool_render` | Renderiza un bloque en el búfer de salida. Si un evento se queda sin voz, se conservan la salida y el estado de las voces. |
| `portable_dsp_c_sine_voice_render_planar` | Renderizar una voz en canales Float32 separados. |
| `portable_dsp_c_sine_voice_pool_render_planar` | Renderizar el conjunto de voces en canales Float32 separados. |
| `portable_dsp_c_sine_voice_pool_reset` | Borra las voces activas y conserva el grupo preparado. |
| `portable_dsp_c_sine_voice_pool_destroy` | Libera el grupo y su memoria fuera de la devolución de llamada de audio. |

<a id="parametric-eq-wav"></a>
<a id="offline-parametric-eq"></a>
## Ecualizador paramétrico sin conexión

Atenúa 250 Hz y realza 3 kHz. Repite --band con Hz, Q y dB para aplicar de una a ocho bandas de campana fijas. Usa un archivo nuevo. La saturación cancela la exportación. PCM16 y PCM24 mono o estéreo. La entrada de 24 bits en 32 se guarda en tres bytes. Sin copia de metadatos ni automatización en tiempo real.

[`portable_dsp_parametric_eq_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_parametric_eq_wav.py) · [`parametric_eq_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/parametric_eq_demo.py)

```sh
cd sdk/portable-dsp/examples/c-api
python parametric_eq_demo.py LIBRARY eq-demo
python portable_dsp_parametric_eq_wav.py LIBRARY eq-demo/dry.wav result.wav --band 250 1 -6 --band 3000 1.2 5
```

`LIBRARY` = Portable DSP C ABI 1 (.dll / .so / .dylib) · `dry.wav` → `wet.wav` · 48 kHz · 4 s

![Ganancia medida en 20 frecuencias](../../../../../sdk/portable-dsp/examples/c-api/eq-response.svg)

250 Hz → −5.975 dB · 3 kHz → +4.956 dB

<a id="crossfade-two-eq-settings"></a>
## Fundido entre dos ajustes de EQ

Ejecuta el ejemplo de C++ con una ruta WAV nueva. Dos bancos de ocho bandas procesan cada trama estéreo. La mezcla pasa de oscura a brillante en 500 ms y cambia de dirección dos veces cerca de 2,25 s. Cada transición parte de la mezcla actual. Solo cambia la mezcla, sin edición por banda ni integración con un host.

[`eq_morph.cpp`](../../../../../sdk/portable-dsp/examples/standalone/eq_morph.cpp)

```sh
cmake --build example-build --target portable_dsp_eq_morph
ctest --test-dir example-build -R eq_morph --output-on-failure
./example-build/portable_dsp_eq_morph morph.wav
```

```text
A ── EQ × 8 ── × (1 − mix) ──┐
                              + ── morph.wav
B ── EQ × 8 ── × mix ─────────┘
mix   0 → 1 → 0.75 → 1 → 0
```

<a id="stereo-and-ping-pong-delay"></a>
## Retardo estéreo y ping-pong

Compara tres versiones de seis segundos de la misma frase. En estéreo cada canal repite por separado, el izquierdo cada 250 ms y el derecho cada 375 ms. En ping-pong el eco cambia de lado cada 250 ms. La mezcla tiene partes iguales de señal original y eco. La amplitud de cada repetición se reduce a la mitad. Usa nombres de archivo nuevos. El diagrama muestra un impulso unitario a la izquierda.

[`stereo_echo.cpp`](../../../../../sdk/portable-dsp/examples/standalone/stereo_echo.cpp) · 48 kHz · PCM16

```text
ms                0       250       500       750
Stereo     L    0.500    0.500     0.250     0.125
           R    0        0         0         0
Ping-pong  L    0.500    0         0.250     0
           R    0        0.500     0         0.125
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
ctest --test-dir example-build -R stereo_echo --output-on-failure
./example-build/portable_dsp_stereo_echo dry dry.wav
./example-build/portable_dsp_stereo_echo stereo stereo.wav
./example-build/portable_dsp_stereo_echo ping-pong ping-pong.wav
```

<a id="set-delay-time-by-note-value"></a>
### Ajustar el retardo por figura musical

Tras la ruta del nuevo WAV, indica un tempo fijo de negra (20–400 BPM, hasta tres decimales) y una figura. Usa 1/4, 1/8 o 1/16. Añade un punto para el puntillo o t para un tresillo. En estéreo puedes añadir otra figura para la derecha. El ping-pong comparte un intervalo. Se redondea a la trama más cercana a 48 kHz y los empates hacia arriba. Solo cambia el intervalo del eco. La frase original se conserva y la exportación termina a los seis segundos aunque quede eco.

```text
120 BPM     0 ms     166.67 ms     250 ms     333.33 ms     375 ms     500 ms
1/8t        L          R                        L                        R
1/8         L                        R                                   L
1/8.        L                                                 R
```

```sh
./example-build/portable_dsp_stereo_echo ping-pong eighth.wav 120 1/8
./example-build/portable_dsp_stereo_echo ping-pong dotted.wav 120 1/8.
./example-build/portable_dsp_stereo_echo ping-pong triplet.wav 120 1/8t
./example-build/portable_dsp_stereo_echo stereo split.wav 123.456 1/4t 1/16.
```

<a id="tape-delay"></a>
## Retardo de cinta

Compara la misma frase de seis segundos a 120 BPM. Los dos primeros ejemplos usan corcheas y partes iguales de señal original y efecto. El modo cinta modula el retardo alrededor del intervalo y suaviza cada eco con saturación y un filtro de paso bajo. Ambos canales comparten la modulación y conservan historiales separados. El último ejemplo usa una corchea con puntillo y más realimentación.

```text
          0.7 Hz ±48 frames + 6.1 Hz ±4 frames
                         ↓
in ──┬── (+) ── delay ── tanh ── LP 3.2 kHz ──┬── × wet ──┐
     │    ↑                                   │           │
     │    └──────────── × feedback ────────────┘           (+) ── out
     └──────────────────── × (1 − wet) ───────────────────┘
```

Tras el tempo y la figura, indica dos porcentajes enteros o ninguno. La realimentación admite 0–95 y la señal procesada 0–100. Ambos valores son 50 por defecto. Con 0 de señal procesada se conservan las muestras originales. Usa archivos nuevos. El WAV de 48 kHz termina a los seis segundos aunque quede eco.

```sh
./example-build/portable_dsp_stereo_echo stereo clean.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape tape.wav 120 1/8
./example-build/portable_dsp_stereo_echo tape long.wav 120 1/8. 75 65
```

<a id="stereo-chorus"></a>
## Coro estéreo

Compara los mismos acordes centrados sin efecto, con el coro predeterminado y con mayor amplitud estéreo. Cada canal mezcla la señal original con una voz retardada alrededor de 15 ms. El oscilador derecho se adelanta el ángulo indicado. Usa nombres nuevos. Indica los cuatro enteros u omítelos todos. Una velocidad de 40 equivale a 0,40 Hz.

```text
L ── dry + delay (15 ms ± depth, 0°)    ── L
R ── dry + delay (15 ms ± depth, phase) ── R

          rate (0.01 Hz)   depth (ms)   phase (°)   wet (%)
          1–500            0–10         0–180       0–100
chorus    40               3            90          40
wide      65               5            180         45
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo chorus chords.wav 40 3 90 0
./example-build/portable_dsp_stereo_echo chorus chorus.wav
./example-build/portable_dsp_stereo_echo chorus wide.wav 65 5 180 45
```

Al promediar ambos canales de estos seis segundos de acordes a 48 kHz en PCM16, el nivel RMS bajó 0,71 dB con el ajuste predeterminado y 0,98 dB con el amplio respecto al RMS estéreo. El resultado depende de la señal.

<a id="stereo-flanger"></a>
## Flanger estéreo

Compara los mismos seis segundos de acordes con realimentación positiva y negativa. El retardo oscila alrededor de 2,5 ms. Los valores negativos invierten la polaridad del retorno. La entrada al bucle se multiplica por uno menos el valor absoluto de la realimentación. La señal directa queda fuera de este ajuste.

Usa archivos nuevos. Indica los cinco enteros u omítelos para usar los valores predeterminados. Con profundidad y realimentación a cero y mezcla al 50 %, tras las primeras 120 tramas a 48 kHz se cancela el tono de 200 Hz y pasa el de 400 Hz.

```text
          rate (0.01 Hz)   depth (0.1 ms)   phase (°)   feedback (%)   wet (%)
          1–500            0–24             0–180       −95…95         0–100
default   25               20               90          55             50

L delay   0.5 ms ←──── 2.5 ms ────→ 4.5 ms
R delay   0.5 ms ←──── 2.5 ms ────→ 4.5 ms   (+90°)
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo flanger dry-chords.wav 25 20 90 55 0
./example-build/portable_dsp_stereo_echo flanger flanger.wav
./example-build/portable_dsp_stereo_echo flanger negative.wav 25 20 90 -55 50
```

<a id="stereo-phaser"></a>
## Phaser estéreo

Mezcla los acordes originales con una cadena de filtros pasa todo. Cada etapa barre alrededor de 1 kHz. La profundidad predeterminada de 24 semitonos abarca de 250 Hz a 4 kHz. El oscilador derecho se adelanta 90 grados. Usa archivos nuevos e indica los seis enteros u omítelos todos.

```text
          stages    rate (0.01 Hz)   depth (semitones)   phase (°)   feedback (%)   wet (%)
          2/4/6/8   1–500            0–36                0–180       −90…90         0–100
default   4         30               24                  90          25             50

250 Hz ←──── 1 kHz ────→ 4 kHz
         −24       +24
```

Para comparar etapas, cambia solo el primer número. Con profundidad y realimentación a cero y mezcla al 50 %, el tono de 1 kHz se anula con dos o seis etapas y pasa con cuatro u ocho.

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo phaser dry-phaser.wav 4 30 24 90 25 0
./example-build/portable_dsp_stereo_echo phaser four.wav
./example-build/portable_dsp_stereo_echo phaser eight.wav 8 30 24 90 25 50
./example-build/portable_dsp_stereo_echo phaser negative-six.wav 6 30 24 90 -35 50
```

<a id="tremolo-and-auto-pan"></a>
## Trémolo y panoramización automática

Compara los mismos seis segundos de acordes. El trémolo cambia las dos ganancias a la vez. La panoramización empieza en el centro y avanza hacia la derecha. Para canales idénticos mantiene la potencia total con una ganancia máxima de √2 por lado. No mezcla los canales.

```text
120 BPM · 1/4 · 100%
ms              0       125       250       375       500
Tremolo L+R     1       0.5       0         0.5       1
Auto Pan L      1       0         1         √2        1
Auto Pan R      1       √2        1         0         1
```

Usa un archivo nuevo. Elige sine o triangle, profundidad (0–100 %) y velocidad en centésimas de hercio (1–999) o tempo fijo y figura. Cada figura equivale a un ciclo, conservando las fracciones de trama. La onda predeterminada es sinusoidal, con 75 % y 4 Hz para el trémolo y 100 % y 0,5 Hz para la panoramización.

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo tremolo chords.wav sine 0 400
./example-build/portable_dsp_stereo_echo tremolo tremolo.wav
./example-build/portable_dsp_stereo_echo auto-pan auto-pan.wav
./example-build/portable_dsp_stereo_echo tremolo tremolo-sync.wav triangle 85 123.456 1/8.
./example-build/portable_dsp_stereo_echo auto-pan auto-pan-sync.wav triangle 85 123.456 1/8.
```

<a id="room-and-hall-reverb"></a>
## Reverberación de sala y auditorio

Compara la misma frase de seis segundos en una sala pequeña y un auditorio. Tras el retardo inicial llegan las primeras reflexiones y una cola generada por ocho líneas de retardo. Usa archivos nuevos e indica los cinco enteros u omítelos todos. El tiempo nominal de caída en graves se expresa en centésimas de segundo. El filtro actúa en cada retorno. La anchura cero centra solo el efecto.

```text
        pre (ms)   decay (0.01 s)   cutoff (kHz)   width (%)   wet (%)
        0–200      20–600           1–20           0–100       0–100
room    8          90               9              100         40
hall    35         300              6              100         40

−60 dB    0         0.5        1.0        1.5        2.0 s
room      ├────────────┤ 0.58
hall      ├─────────────────────────────────────┤ 1.75
```

Los modos de impulso envían un pulso de 0,5 por la izquierda y por defecto solo exportan el efecto. Al integrar hacia atrás la energía estéreo PCM16 a 48 kHz y triplicar el intervalo entre −5 y −25 dB se estimaron 0,58 s y 1,75 s para una caída de 60 dB. Se añade a la fuente el tiempo nominal más 0,5 s.

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo dry dry.wav
./example-build/portable_dsp_stereo_echo room room.wav
./example-build/portable_dsp_stereo_echo hall hall.wav
./example-build/portable_dsp_stereo_echo room-ir room-ir.wav
./example-build/portable_dsp_stereo_echo hall-ir hall-ir.wav
./example-build/portable_dsp_stereo_echo room-ir mono-ir.wav 0 90 9 0 100
```

<a id="plate-reverb"></a>
## Reverberación de placa

Compara la misma frase de seis segundos con sala y auditorio. Seis etapas pasa todo por canal difunden la señal antes de la red de ocho retardos. Los valores iniciales son 15 ms de retardo, 2,2 s de caída nominal, corte a 12 kHz, anchura del 100 % y efecto al 40 %. El impulso se exporta por defecto solo con efecto.

Con un impulso izquierdo de amplitud 0,5, se cuentan ventanas de 1 ms que alcanzan −60 dBFS en algún canal durante los primeros 50 ms tras el retardo inicial. Las barras muestran cantidades. El intervalo de −5 a −25 dB de energía da una caída estimada de 60 dB en 1,51 s. No se usaron mediciones de una placa física.

```text
Room    24/50  ████████████████████████
Hall     7/50  ███████
Plate   50/50  ██████████████████████████████████████████████████
```

```sh
cmake --build example-build --target portable_dsp_stereo_echo
./example-build/portable_dsp_stereo_echo plate plate.wav
./example-build/portable_dsp_stereo_echo plate-ir plate-ir.wav
./example-build/portable_dsp_stereo_echo plate-ir narrow-plate.wav 0 220 12 0 100
```

<a id="overdrive-distortion-and-fuzz"></a>
## Overdrive, distorsión y fuzz

Usa la biblioteca C ABI independiente con un WAV PCM16 o PCM24 mono o estéreo de 16 a 96 kHz. La demostración crea una carpeta nueva con cuatro archivos de igual nivel RMS. El segundo comando procesa tu archivo. Se rechazan destinos existentes y recortes. Se conserva la duración sin copiar metadatos. La entrada de 24 bits en 32 se guarda en tres bytes.

[`drive_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/drive_demo.py) · [`portable_dsp_drive_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_drive_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python drive_demo.py LIBRARY drive-demo
python portable_dsp_drive_wav.py LIBRARY input.wav output.wav fuzz --drive 24 --tone-hz 6000 --level 0.22 --mix 1
```

La señal procesada se interpola a cuatro veces la frecuencia, se distorsiona y se filtra para eliminar la continua y atenuar agudos antes de reducir la frecuencia. La señal original no compensa la fase. Drive es la ganancia de entrada, tone-hz el corte por debajo de Nyquist, level la ganancia procesada y mix su proporción. Se indica el tercer armónico relativo a la fundamental de 500 Hz con pico de 0,25 a 48 kHz y ajustes predeterminados.

```text
                drive (0,64]    H3 (dBc)       −30                      0
overdrive       4               −23.50         ██████
distortion      10              −11.57         ██████████████████
fuzz            24               −9.78         ████████████████████

tone-hz [20, Fs/2)     level [0,1]     mix [0,1]     block-frames [1,65536]
```

<a id="bit-crusher"></a>
## Reducción de bits

Compara la cuantización a seis bits, la retención durante 12 tramas y ambas juntas en un riff de 48 kHz. De los 64 niveles disponibles, el riff usa 17. La retención introduce aliasing de forma intencionada. Se conservan la frecuencia de muestreo y el número de tramas.

```text
48 kHz → 4,000 Hz × 12
frame      0   1   …  11  12  13  …  23  24
dry        A   B   …   L   M   N  …   X   Y
hold       A   A   …   A   M   M  …   M   Y
```

Usa una carpeta o archivo nuevo. Indica bits (2–24), intervalo o ambos. Elige un número entero positivo de tramas o una frecuencia entera desde 1 Hz hasta la frecuencia de origen. Desde la trama cero se capturan ambos canales a la vez con valores independientes. Los empates se redondean alejándose de cero. Mix va de 0 (original) a 1 (efecto, predeterminado). Se admiten WAV PCM16 y PCM24 mono y estéreo. Los datos de 24 bits en 32 se guardan en tres bytes. No se copian metadatos. Python no requiere biblioteca nativa.

[`bitcrusher_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/bitcrusher_demo.py) · [`portable_dsp_bitcrusher_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_bitcrusher_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python bitcrusher_demo.py crusher
python portable_dsp_bitcrusher_wav.py crusher/dry.wav result.wav --bits 6 --hold-frames 12
python portable_dsp_bitcrusher_wav.py crusher/dry.wav blend.wav --update-hz 4000 --mix 0.5
```

<a id="dynamic-eq-for-one-band"></a>
## Ecualización dinámica de una banda

Compara la frase original con un corte fijo de 9 dB y otro dinámico a 2 kHz, Q 5. El mayor nivel RMS de banda de los dos canales durante 10 ms controla ambos lados. La relación determina la reducción sobre el umbral hasta el límite. El ataque y la liberación suavizan el control en dB. Se resta parte de la banda filtrada. La reducción máxima indicada es el valor de control.

[`dynamic_eq_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/dynamic_eq_demo.py) · [`portable_dsp_dynamic_eq_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_dynamic_eq_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python dynamic_eq_demo.py LIBRARY dynamic-eq
python portable_dsp_dynamic_eq_wav.py LIBRARY dynamic-eq/dry.wav result.wav --center-hz 2000 --q 5 --threshold-dbfs -24 --ratio 4 --max-cut-db 9 --attack-ms 10 --release-ms 100
```

Usa una carpeta o archivo nuevo. LIBRARY es la biblioteca Portable DSP C ABI 1. Admite PCM16 y PCM24 mono o estéreo a 16–96 kHz con centro inferior a Nyquist. Conserva las tramas y guarda 24 bits en 32 en tres bytes. No copia metadatos ni permite recorte o sobrescritura. La prueba independiente a 48 kHz mide ventanas de 100 ms con centro de 1 kHz, Q 4 y un tono constante de 250 Hz.

```text
Q 0.1–100    threshold −120…0 dBFS    ratio 1–100    max cut 0–48 dB
attack / release 0.1–5000 ms          block 1–65536 frames

               0.3–0.4 s       1.2–1.3 s       2.3–2.4 s
 250 Hz          0.00 dB        −0.02 dB         0.00 dB
1000 Hz          0.00 dB        −8.33 dB         0.00 dB
```

<a id="three-band-compressor"></a>
## Compresor de tres bandas

Compara el bucle original con la compresión de graves, medios o agudos y luego de las tres bandas. Cada banda tiene un detector de picos estéreo enlazado. Indica umbral en dBFS, relación, ataque y liberación en milisegundos. Una relación de 1 conserva esa banda. Dos filtros FIR de fase lineal separan las bandas. Al exportar se compensan unos 6 ms de retardo y se conserva el número de tramas.

[`multiband_demo.py`](../../../../../sdk/portable-dsp/examples/c-api/multiband_demo.py) · [`portable_dsp_multiband_wav.py`](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_multiband_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python multiband_demo.py LIBRARY multiband
python portable_dsp_multiband_wav.py LIBRARY multiband/dry.wav result.wav --crossovers 300 3000 --low -24 4 5 80 --mid -24 4 5 80 --high -24 4 5 80
```

Usa una ruta nueva y la biblioteca Portable DSP C ABI 1. Se admite PCM16 y PCM24 mono y estéreo a 16–96 kHz. Deja al menos 200 Hz entre los cortes y respecto a 0 Hz y Nyquist. Las bandas se solapan cerca de los cortes. La tabla mide tres tonos simultáneos a 48 kHz con una banda activa por vez. Se rechazan sobrescrituras y recortes. Se omiten datos auxiliares y se guardan los 24 bits en tres bytes.

```text
threshold −96…0 dBFS    ratio 1–20    attack / release 0–5000 ms
low ─── 300 Hz ─── mid ─── 3000 Hz ─── high

             100 Hz       1000 Hz       6000 Hz
low         −8.36 dB       0.00 dB       0.00 dB
mid         +0.01 dB      −8.32 dB       0.00 dB
high         0.00 dB       0.00 dB      −8.40 dB
```

<a id="noise-gate-and-expander"></a>
## Puerta de ruido y expansor

Use la puerta para silenciar las pausas o el expansor para atenuar con más suavidad. Comparten el pico de todos los canales en 5 ms. La puerta empieza cerrada, abre a −32 dBFS y espera 40 ms por debajo de −37 dBFS. El expansor atenúa 1 dB por cada dB por debajo de −32 dBFS. Ambos limitan la reducción a 48 dB y la suavizan en dB con constantes de apertura y cierre de 2 y 80 ms. Use rutas de salida nuevas.

[gate_demo.py](../../../../../sdk/portable-dsp/examples/c-api/gate_demo.py) · [portable_dsp_gate_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_gate_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python gate_demo.py gate
python portable_dsp_gate_wav.py gate/dry.wav tight.wav --mode gate --hold-ms 15
python portable_dsp_gate_wav.py gate/dry.wav soft.wav --mode expander --ratio 1.5
```

RMS medido en los mismos intervalos de las ocho notas del ejemplo PCM24 a 48 kHz.

```text
RMS dBFS     50–150 ms   520–620 ms   850–950 ms
dry             -17.36       -41.34       -43.19
gate            -17.36       -41.34       -87.43
expander        -17.36       -42.30       -49.46
```

## De-esser

Compare dry.wav y wet.wav y escuche removed.wav para comprobar si se pierde voz. El ejemplo sintetiza armónicos y ruido. La banda de 4,5–9,5 kHz debe superar −32 dBFS y quedar a menos de 12 dB del nivel total en el mismo canal. La reducción compartida alcanza 8 dB. Use rutas nuevas y una biblioteca Portable DSP C ABI 1.

[deesser_demo.py](../../../../../sdk/portable-dsp/examples/c-api/deesser_demo.py) · [portable_dsp_deesser_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_deesser_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python deesser_demo.py LIBRARY deesser
python portable_dsp_deesser_wav.py LIBRARY deesser/dry.wav check.wav --listen
```

Ganancia medida con dos tonos a 48 kHz. La amplitud a 6500 Hz se mantiene en 0,08 y la de 250 Hz baja de 0,42 a 0,08.

```text
PCM16/24    1–2 ch    16–96 kHz    FIR 2 ms
1000 Hz ≤ --low-hz ≤ --high-hz − 500 Hz    --high-hz ≤ Nyquist − 500 Hz
--threshold-dbfs −120…0    --relative-db −60…0    --max-cut-db 0…24
                150–250 ms    450–550 ms
 250 Hz            0.00 dB       0.00 dB
6500 Hz            0.00 dB      −7.07 dB
```

## Transient Shaper

Escuche punch.wav para resaltar el golpe, short.wav para acortar la cola y soft-long.wav para suavizar el ataque y destacar la caída. La diferencia entre las envolventes de pico rápida y lenta determina la ganancia común de los dos canales. Los controles parten de 0 dB. Use rutas nuevas y reduzca trim si se rechaza la exportación por saturación.

[transient_demo.py](../../../../../sdk/portable-dsp/examples/c-api/transient_demo.py) · [portable_dsp_transient_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_transient_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python transient_demo.py transient
python portable_dsp_transient_wav.py transient/dry.wav check.wav --attack-db -6 --sustain-db 6
```

Cambio de RMS respecto a dry.wav en ocho golpes sintéticos a 48 kHz, medido desde cada ataque.

```text
PCM16/24    1–2 ch    16–96 kHz
--attack-db / --sustain-db −18…+18    --trim-db −36…0

                attack   sustain     0–10 ms    120–220 ms
punch              +6         0     +4.69 dB       0.00 dB
short               0        −9      0.00 dB      −6.47 dB
soft-long          −6        +6     −4.50 dB      +4.34 dB
```

## Sidechain Ducker

Compare before.wav y after.wav con la misma melodía. El comando solo exporta el acompañamiento. Use rutas nuevas y dos WAV mono o estéreo con igual frecuencia de muestreo y número de tramas. Si cualquier canal de control alcanza −30 dBFS, ambos canales bajan hasta 12 dB. Cada detección reinicia la espera de 100 ms. El ataque y la recuperación completos duran 5 y 250 ms con rampas lineales en dB.

[ducker_demo.py](../../../../../sdk/portable-dsp/examples/c-api/ducker_demo.py) · [portable_dsp_ducker_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_ducker_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ducker_demo.py ducker
python portable_dsp_ducker_wav.py ducker/bed.wav ducker/key.wav check.wav --depth-db 12
```

Cambio de RMS del acompañamiento en cuatro frases sintéticas de dos segundos a 48 kHz. Se mantiene la atenuación entre notas a los 760–790 ms.

```text
PCM16/24    --threshold-dbfs −120…0    --depth-db 0…96
--attack-ms / --hold-ms / --release-ms 0…10000
ms      100–200   400–600   760–790   1400–1450   1700–1900
dB         0.00    −12.00    −12.00       −8.24        0.00
```

## Stereo Imager

Compare dry.wav con wide.wav y narrow.wav con auriculares y compruebe el centro en mono.wav. En cada banda, 0 suprime la diferencia entre canales, 1 la conserva y 2 la duplica. Las bandas se solapan alrededor de 200 Hz por defecto. La exportación compensa los 10 ms de retardo FIR y rechaza la saturación. Use una biblioteca Portable DSP C ABI 1 y rutas nuevas.

[imager_demo.py](../../../../../sdk/portable-dsp/examples/c-api/imager_demo.py) · [portable_dsp_imager_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_imager_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python imager_demo.py LIBRARY imager
python portable_dsp_imager_wav.py LIBRARY imager/dry.wav check.wav --low-width 0 --high-width 1.5
```

Medición en PCM24 a 48 kHz con 440 Hz en el centro y dos tonos laterales. El cambio máximo del promedio mono fue medio paso de PCM24.

```text
Stereo PCM16/24    16–96 kHz    100 Hz ≤ --crossover-hz ≤ Nyquist − 200 Hz
--low-width / --high-width    0…2
Side = (L − R) / 2       60 Hz       2000 Hz
wide (0 / 1.5)        −46.15 dB     +3.52 dB
```

## WAV Auto Pan

Compare con auriculares center.wav, sweep.wav (cuatro tiempos, 100 %) y pulse.wav (un tiempo, 55 %). Elija Hz o BPM fijos con negras por ciclo. Por defecto la onda sinusoidal empieza en el centro y va a la derecha. En mono se conserva la potencia total. En estéreo se mezcla el canal opuesto con el de destino y puede haber suma o cancelación. Reduzca trim si se detecta saturación. Use rutas nuevas.

[autopan_demo.py](../../../../../sdk/portable-dsp/examples/c-api/autopan_demo.py) · [portable_dsp_autopan_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_autopan_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python autopan_demo.py autopan
python portable_dsp_autopan_wav.py autopan/arp.wav check.wav --bpm 120 --beats 4
```

Muestras medidas con una entrada mono constante de 0,5 en PCM24 a 48 kHz, 120 BPM y cuatro negras por ciclo.

```text
PCM16/24   1–2 ch → 2 ch
--rate-hz 0.005…60    |    --bpm 20…400   --beats 0.125…64
--depth 0…1     --phase-deg −360…360     --trim-db −36…0
s       0.0      0.5      1.0      1.5      2.0
L     0.35355   0.000   0.35355   0.500   0.35355
R     0.35355   0.500   0.35355   0.000   0.35355
```

## Auto Wah

Compare las notas pulsadas de dry.wav, up.wav y down.wav. En up, el centro de la banda pasa de 400 a 2400 Hz al subir la envolvente de −36 a −15 dBFS. Down invierte el recorrido. Ambos canales siguen la entrada más fuerte con ataque de 5 ms y recuperación de 65 ms. Un Q mayor estrecha la banda. La mezcla inicial contiene un 75 % de señal filtrada. Use rutas nuevas. La saturación detiene la exportación.

[wah_demo.py](../../../../../sdk/portable-dsp/examples/c-api/wah_demo.py) · [portable_dsp_wah_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_wah_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python wah_demo.py wah
python portable_dsp_wah_wav.py wah/dry.wav check.wav --direction down
```

Ganancia medida con dos tonos simultáneos en PCM24 a 48 kHz. Ambas amplitudes suben de 0,004 a 0,32 a los 0,5 s.

```text
PCM16/24   1–2 ch   16–96 kHz
20 Hz ≤ --low-hz < --high-hz ≤ 0.45 × Fs
−120 ≤ --floor-dbfs < --ceiling-dbfs ≤ 0
--q 0.5…20   --mix 0…1   --attack-ms / --release-ms 0.1…5000

             0.30–0.40 s             0.80–0.90 s
          400 Hz     2400 Hz      400 Hz     2400 Hz
up        0.00 dB   −11.84 dB   −11.84 dB     0.00 dB
down    −11.84 dB     0.00 dB     0.00 dB   −11.84 dB
```

## Ring Modulator

Compare dry.wav con metal.wav (317 Hz), blend.wav (50 % original) y sweep.wav (portadora externa de 40 a 640 Hz). Use rutas nuevas. La portadora externa debe coincidir en frecuencia de muestreo y número de tramas. Una portadora mono actúa en ambos canales. Una estéreo requiere entrada estéreo y multiplica cada canal por su equivalente. Las sumas por encima de Nyquist se pliegan en la banda de audio.

[ringmod_demo.py](../../../../../sdk/portable-dsp/examples/c-api/ringmod_demo.py) · [portable_dsp_ringmod_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_ringmod_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python ringmod_demo.py ringmod
python portable_dsp_ringmod_wav.py ringmod/dry.wav check.wav --carrier-wav ringmod/carrier.wav
```

Amplitudes de pico medidas al multiplicar una senoide de 1000 Hz y amplitud 0,5 por otra de 250 Hz sin mezclar la señal original, en PCM24 a 48 kHz.

```text
PCM16/24    1–2 ch    16–96 kHz    --mix 0…1
0 < --carrier-hz < Fs/2    --phase-deg −360…360
Hz          250        750       1000       1250
Peak     <0.000001    0.250    <0.000001    0.250
```

## Frequency Shifter

Compare dry.wav con up.wav (+75 Hz), down.wav (−75 Hz) y ring.wav (ambos sentidos). Cada componente se desplaza la misma cantidad de Hz, cambiando las proporciones armónicas. Se compensan los 10 ms de retardo del FIR de Hilbert. Cerca de cero y de Nyquist aumenta la señal residual en sentido opuesto. Al cruzar estos límites se produce plegamiento. Use una biblioteca Portable DSP C ABI 1 y rutas nuevas. Reduzca trim si se detecta saturación.

[frequency_shift_demo.py](../../../../../sdk/portable-dsp/examples/c-api/frequency_shift_demo.py) · [portable_dsp_frequency_shift_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_frequency_shift_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python frequency_shift_demo.py LIBRARY shift
python portable_dsp_frequency_shift_wav.py LIBRARY shift/dry.wav check.wav --shift-hz 75
```

Amplitudes de pico medidas entre 50 y 150 ms con tonos simultáneos de 1000 y 1600 Hz de amplitud 0,2 cada uno en PCM24 a 48 kHz.

```text
PCM16/24   1–2 ch   16–96 kHz   |--shift-hz| < Fs/2
--mix 0…1    --trim-db −36…0
Hz           800        1200        1400        1800
−200        0.200     <0.000001    0.200     <0.000001
+200      <0.000001    0.200     <0.000001    0.200
```

## Vocoder

Escuche chord.wav (portadora) y vowels.wav (vocales sintéticas de control), luego vocoder.wav y blend.wav (25 % del acorde original). En cada una de las 18 bandas, el canal de control más fuerte regula la banda correspondiente del acorde. Se conservan los canales de la portadora. Iguale la frecuencia de muestreo y el número de tramas. Use una biblioteca Portable DSP C ABI 1 y rutas nuevas. Si hay saturación, reduzca la ganancia de la señal procesada.

[vocoder_demo.py](../../../../../sdk/portable-dsp/examples/c-api/vocoder_demo.py) · [portable_dsp_vocoder_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_vocoder_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python vocoder_demo.py LIBRARY vocoder
python portable_dsp_vocoder_wav.py LIBRARY vocoder/chord.wav vocoder/vowels.wav check.wav
```

Amplitudes de pico medidas a 48 kHz con dos tonos simultáneos de amplitud 0,16 en la portadora. El tono de control cambia a los 0,5 s.

```text
PCM16/24   1–2 ch   16–96 kHz   18 × 1/3 octave   125–6350 Hz
--attack-ms 0.1…500    --release-ms 0.1…2000    --gain-db −36…36    --mix 0…1
                         500 Hz     2000 Hz
0.30–0.40 s   500 Hz →   0.1676     0.0323
0.80–0.90 s  2000 Hz →   0.0319     0.1661
```

## Granular Delay

Compare dry.wav con fixed.wav (300 ms), scatter.wav (hasta 140 ms adicionales por grano) y reverse.wav (cada grano se reproduce al revés). Los granos de 100 ms se solapan un 50 %. Ambos canales comparten la temporización de la misma semilla. En sentido inverso el retardo debe durar al menos un grano. La cola cubre el retardo máximo y puede terminar en silencio. Use rutas nuevas.

[granular_delay_demo.py](../../../../../sdk/portable-dsp/examples/c-api/granular_delay_demo.py) · [portable_dsp_granular_delay_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_granular_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python granular_delay_demo.py granular
python portable_dsp_granular_delay_wav.py granular/dry.wav check.wav --reverse --scatter-ms 140 --seed 42 --mix .65
```

Posiciones del impulso medidas en tramas a 48 kHz PCM24 con retardo de 300 ms, granos de 100 ms, dispersión nula y solo señal procesada.

```text
PCM16/24   1–2 ch   16–96 kHz   --seed 0…4294967295    --mix 0…1
--delay-ms 0…3000    --grain-ms 5…500    --scatter-ms 0…1000
             frame    amplitude
dry           1200      0.50000
fixed        15600      0.50000
reverse      13199      0.24984
             17999      0.25016
```

## Spectral Freeze

Compare dry.wav, freeze.wav y blend.wav (55 % sostenido). El primer acorde se captura a los 0,3 s y dura hasta los 4,3 s. Cada canal usa las 1280 tramas anteriores para estimar el avance de fase. La señal sostenida sustituye el intervalo con fundidos y puede prolongar el archivo. El primer fundido debe caber en el original y cada fundido puede durar como máximo la mitad del intervalo. Use rutas nuevas. Los comandos compilan el programa auxiliar para Windows.

[freeze_synth.cpp](../../../../../sdk/portable-dsp/examples/c-api/freeze_synth.cpp) · [freeze_demo.py](../../../../../sdk/portable-dsp/examples/c-api/freeze_demo.py) · [portable_dsp_freeze_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_freeze_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include freeze_synth.cpp -o freeze_synth.exe
python freeze_demo.py freeze_synth.exe freeze
python portable_dsp_freeze_wav.py freeze_synth.exe freeze/dry.wav check.wav --start-frame 14400 --hold-ms 4000 --fade-ms 150
```

Amplitudes medidas en PCM24 a 48 kHz con una fuente de 0,5 s sostenida desde 0,25 s durante dos segundos.

```text
PCM16/24   1–2 ch   16–96 kHz   --start-frame ≥ 1280
--hold-ms 10…30000   --fade-ms 1…15000   --mix 0…1
             0.1–0.2 s    1.0–1.1 s    2.0–2.1 s
 440 Hz       0.25000      0.24999      0.24998
1230 Hz       0.12500      0.12499      0.12497
```

## Spectral Delay

Compare dry.wav, rising.wav (primero el bajo) y falling.wav (primero la campana). Indique los retardos en orden de graves, medios y agudos. Por defecto los grupos de la FFT se separan a 500 y 3000 Hz. Con retardos distintos se reservan 1023 tramas de cola adicionales al mayor retardo. Los ataques cerca de los cruces pueden difuminarse. Use rutas nuevas y reduzca trim si hay saturación. Los comandos son para Windows.

[spectral_delay.cpp](../../../../../sdk/portable-dsp/examples/c-api/spectral_delay.cpp) · [spectral_delay_demo.py](../../../../../sdk/portable-dsp/examples/c-api/spectral_delay_demo.py) · [portable_dsp_spectral_delay_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_spectral_delay_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include spectral_delay.cpp -o spectral_delay.exe
python spectral_delay_demo.py spectral_delay.exe spectral
python portable_dsp_spectral_delay_wav.py spectral_delay.exe spectral/dry.wav check.wav --delays-ms 300 150 0
```

Amplitudes de pico medidas con tres tonos simultáneos de 150 ms a 48 kHz PCM24 y retardos de 0, 150 y 300 ms.

```text
PCM16/24   1–2 ch   16–96 kHz   FFT 1024   hop 256
--delays-ms 0…3000 × 3   --crossovers 500 3000   --mix 0…1   --trim-db −36…0
ms               200 Hz       1200 Hz       4800 Hz
 25–125          0.150       <0.000001     <0.000001
175–275         <0.000001     0.150        <0.000001
325–425         <0.000001    <0.000001      0.150
```

## Shimmer Reverb

Compare dry.wav, hall.wav, shimmer.wav y octave.wav. El envío a la sala contiene un 0 %, 65 % o 100 % de sonido una octava más alto. Las notas originales conservan su altura. Las tres mezclas llevan un 45 % de reverberación. La superposición de fragmentos de 100 ms puede colorear los ataques. Use rutas nuevas y reduzca trim si hay saturación. En Windows sustituya LIBRARY por la ruta de la biblioteca estática Portable DSP compilada con las mismas herramientas.

[shimmer.cpp](../../../../../sdk/portable-dsp/examples/c-api/shimmer.cpp) · [shimmer_demo.py](../../../../../sdk/portable-dsp/examples/c-api/shimmer_demo.py) · [portable_dsp_shimmer_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
clang++ -std=c++17 -O2 -static -I../../include shimmer.cpp LIBRARY -o shimmer.exe
python shimmer_demo.py shimmer.exe shimmer
python portable_dsp_shimmer_wav.py shimmer.exe shimmer/dry.wav check.wav --shimmer 65
```

Amplitudes de pico del canal izquierdo entre 100 y 200 ms después de un tono de 400 Hz de un segundo. Se midió solo la reverberación con un decaimiento nominal de un segundo.

```text
PCM16/24   48 kHz   1–2 ch → 2 ch
--shimmer 0…100 %   --decay-cs 20…600 (0.2–6 s)   --pre-ms 0…200
--mix 0…1   --trim-db −36…0
                400 Hz       800 Hz
  0 %          0.033261     0.000027
100 %          0.000064     0.040530
```

## Reverse Reverb

Compare dry.wav, hall.wav, reverse.wav y rise.wav (65 % del envío una octava arriba). Use el programa auxiliar de Shimmer Reverb anterior. Solo la reverberación crece al revés. La señal original avanza con un desplazamiento de leadFrames (78030 tramas en el ejemplo). Añada --keep-length para mantener la posición y duración y descartar la cola anterior al inicio. El retardo previo fija el intervalo antes de cada golpe aislado. Use rutas nuevas.

[shimmer.cpp](../../../../../sdk/portable-dsp/examples/c-api/shimmer.cpp) · [reverse_reverb_demo.py](../../../../../sdk/portable-dsp/examples/c-api/reverse_reverb_demo.py) · [portable_dsp_shimmer_wav.py](../../../../../sdk/portable-dsp/examples/c-api/portable_dsp_shimmer_wav.py)

```sh
cd sdk/portable-dsp/examples/c-api
python reverse_reverb_demo.py shimmer.exe reverse
python portable_dsp_shimmer_wav.py shimmer.exe reverse/dry.wav check.wav --reverse --shimmer 0 --decay-cs 150 --mix .65
```

RMS del canal izquierdo con impulso de 0,5, solo reverberación, caída de 1,5 s e intervalo de 25 ms. Los tiempos negativos preceden al golpe.

```text
48 kHz   PCM16/24    1–2 ch → 2 ch    --reverse [--keep-length]
ms         −1000…−900     −500…−400     −125…−25
RMS dBFS      −99.52         −77.22       −51.43
```
