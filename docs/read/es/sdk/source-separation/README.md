# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/source-separation/README.md)



<a id="planar"></a>

<a id="offline-clip-integration--20261221-rc4"></a>
## Integración de clips sin conexión · 2026.12.21-rc.4

Run [ostf_separation_planar_v1](../../../../../sdk/source-separation/include/ostf_separation.h) en un trabajador anfitrión para un clip seleccionado. Pase el primer marco de línea de tiempo del clip, uno o dos planos flotantes contiguos y dos conjuntos de aviones de destino. Seleccione HPSS con una guía nula o con un portazo con notas relativas de clip. El descriptor del método proporciona las dos funciones. Los tallos de instrumentos siguen sin estar disponibles.

El callback de progreso corre a cero y después de cada bloque escenificado. Regrese a nonzero para cancelar, incluyendo en el último bloque. Publish both tracks only after status 0. Mantenga los búferes privados y válidos en todo el mundo. Esta ruta offline estrena tanto salidas completas en memoria. Para largas sesiones use los callbacks de bloqueo existentes. Los viejos binarios carecen de este símbolo.

~~~c
ostf_separation_planes_v1 pcm = {
    {left, right}, {{harmonicL, harmonicR}, {percussiveL, percussiveR}}, frames
};
ostf_separation_result_v1 result;
int status = ostf_separation_planar_v1(
    OSTF_SEPARATION_COMPONENTS, "hpss", NULL, 0, origin, frames, 2, rate,
    4096, &pcm, NULL, NULL, &result);
~~~

[planar_host](../../../../../sdk/source-separation/examples/installed-c/planar.c) → [clip_worker](../../../../../sdk/source-separation/examples/installed-c/worker.c) → [C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) → salidas[función][canal]

Capture una selección estable y su revisión de edición. Mantenga el módulo cargado hasta que el trabajador regrese y ha copiado cualquier cadena de rol prestada. En el hilo del editor, rechazar los resultados de estalla si la fuente cambió. Insertar ambas pistas juntas en result.input_start. El ejemplo carga un módulo nativo, sin dependencia de formato DAW o plug-in.

Use planos de salida descomunados con capacidad ≥ marcos. Proporción 1–65536 marcos por bloque y entrada finita en [−1, 1]. Situación 1 significa entrada inválida, 2 fracaso de la asignación, 3 cancelación, 4 I/O fracaso y 5 método no compatible. En el fracaso accepted_frames cuenta el trabajo descartado, incluso cuando iguala la longitud del clip.

## Whole-clip HPSS

Esta versión preliminar en C++17 permite reducir los ataques al practicar. Llame a la función C una vez por clip desde un hilo de trabajo del editor o complemento, fuera del callback de audio. No requiere archivos OSTF ni modelos.

```c
#include "ostf_hpss.h"
int ostf_hpss_v1(const float *input, size_t frames, unsigned channels,
                 unsigned sample_rate_hz, float *harmonic, float *percussive);
```

Use tres búferes disjuntos de frames × channels valores float intercalados. Indique cuadros y Hz positivos, uno o dos canales y entrada finita entre −1 y 1. Se conservan reloj y longitud. Los picos pueden superar la unidad. Devuelve 0 en caso de éxito, 1 por argumentos inválidos y 2 por falta de memoria. Los errores conservan las dos salidas.

La ventana Hann de 1024 muestras avanza 256. Ambos canales comparten máscara. Solo con nueve intervalos completos se usa el primer cuartil si la mediana de potencia lo supera en más de ocho veces. El exceso sobre cuatro veces la potencia sostenida refuerza el ataque. Los clips cortos ofrecen poco contexto. Se conservan ABI C y orden, pero cambia la señal. Guarde los resultados previos para reproducirlos exactamente.

```text
PCM ──┬── HPSS ────────── H ──────┬── H + P ≈ PCM
      └── PCM − H ─────── P ──────┘
                                    H + 0.3 × P
```

Compile aquí. El ejemplo Python guarda tres archivos WAV PCM16 con ganancia común en una carpeta nueva. Omita la entrada para sintetizar cuatro segundos. Ajuste la ruta de la biblioteca y use --dll-dir para dependencias de Windows.

```sh
cmake -S . -B build -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release -V
python examples/separate.py build/libostf_separation.so demo
python examples/separate.py build/libostf_separation.so stems input.wav
```

<a id="pitch-guided"></a>

## pitch-guided

### 2026.12.21-rc.3

En el ejemplo Python --refine-harmonics, los cambios falsos cayeron de 16 a cero en 64 mezclas sintéticas que duran entre 80 y 200 ms. Los 16 controles de desintegración en solitario corrigieron ± 25 % de compensación.

parcial-consenso/3 comprueba la amplitud armónica y la fase en cinco ventanas dentro de cada nota. Mantiene la guía si la variación relativa al candidato supera el 2% de la energía medida y la guía explica más de la mitad de esa variación. A 44.1 y 48 kHz ambos salidas para seis notas adyacentes coinciden con los renders concatenados de una sola nota. No hay seguimiento continuo. Defaults y C ABI no cambian. Replay un resultado anterior con el array guía guardado a través de --guide sin refinamiento.

```text
220 Hz + (216.8 or 223.2 Hz)    × 4 phases
ms                   80  100  120  150  159  160  175  200
rc.2 changes / 8      2    2    4    4    2    2    0    0
rc.3 changes / 8      0    0    0    0    0    0    0    0
```

`python tests/check_short.py LIBRARY`

[Python](../../../../../sdk/source-separation/tests/check_short.py) · [rc.2 JSON](../../../../../sdk/source-separation/tests/short-rc2.json) · [rc.3 JSON](../../../../../sdk/source-separation/tests/short.json)

### 2026.12.21-rc.2

El ejemplo Python --refine-harmonics redujo cambios de guía falso de 16 a 0 en 32 mezclas sintéticas. A través de cuatro tomas de otro cantante, el error objetivo cayó en 7 de 8 casos detubados en comparación con la guía no corregida.

parcial-consensus/2 mantiene la guía cuando dos o más armónicos solicitados permanecen al menos dos cubos de frecuencia de los picos candidatos con al menos 1/16 de su poder. Los competidores no resueltos o débiles pueden escapar de la detección. Defaults y C ABI no cambian. Reproduce un viejo resultado con su matriz de guía guardada a través de --guide y sin refinamiento.

Aritmética significa en dB para ocho ±25 Porcentaje de casos 277 Hz backing. Las cuatro guías de referencia permanecieron sin cambios. Respaldo de las fugas aumentado hasta 0.54 dB. Pase la carpeta que contiene la lista WAVs a... tomas.

```text
dB (8)                 guide    partial-consensus/2
target error           -7.35         -13.85
target → residual      -7.35         -14.14
backing → target      -27.27         -27.23
```

`python tests/check_competing.py LIBRARY --takes takes`

[Python](../../../../../sdk/source-separation/tests/check_competing.py) · [rc.1 JSON](../../../../../sdk/source-separation/tests/competing-rc1.json) · [rc.2 JSON](../../../../../sdk/source-separation/tests/competing.json) · [Dataset de voz humana WAV / MIT](../../../../../sdk/source-separation/tests/other-voices.json)

### 2026.12.21-rc.1

El ejemplo Python añade...refine-harmonics. El error objetivo cayó en todos 24 Casos de estudio en cuatro VocalSet vocales. Respaldo de las fugas aumentado hasta 2.49 dB.

Pruebe esto en notas sostenidas con un fundamental débil. Requiere --guide y excluye --refine-guide. Más de 200 ms en el centro de notas, verifique armónicos 2-8. Requiere al menos tres estimaciones dentro de un rango de 8 céntimo e índices armónicos con mayor divisor común 1. Aplicar la mediana offset sólo para las magnitudes de 6 a 50 centavos. Mantenga la entrada por menos de 16 períodos o pruebas insuficientes. En result.json, requested_guide es la entrada, guía el valor aplicado y guide_refinement es parcial-consensus/1. Defaults y C ABI no cambian. No hay seguimiento continuo ni identificación de instrumentos.

Medios rítmicos de valores dB para ±25 céntimos con respaldo 277 Hz y 0, 9 o 18 dB/s fades. Doce guías de referencia se quedaron sin cambios. Estas condiciones reutilizan cuatro extractos cortos.

```text
dB (24)               steady-phase/3    partial-consensus/1
target error               -2.82              -10.84
target → residual          -2.92              -11.02
backing → target          -25.91              -26.10
```

```sh
python examples/result.py LIBRARY out input.wav --guide notes.json --refine-harmonics
python tests/check_partials.py LIBRARY --voices voices
```

[Python](../../../../../sdk/source-separation/tests/check_partials.py) · [JSON](../../../../../sdk/source-separation/tests/partials.json) · [VocalSet CC BY 4.0](../../../../../sdk/source-separation/tests/voice-sources.json)

### 2026.12.20-rc.6

El Python ejemplo de fase estable/3 acepta lanzamientos estables con decadencia exponencial. Las correcciones de un offset de +25 % en un tono sintético de 220 Hz aumentaron de 6 a 12 de 12 casos. No se produjeron correcciones falsas en 96 pruebas vecinas.

Con --refine-guide, un tono constante rechazado consigue un segundo cheque en nueve posiciones. Ambos canales deben ajustarse a una desintegración exponencial compartida con al menos un 25% de amplitud restante y a la mayoría de 4% relativa complejo error de amplitud en cada posición. El ejemplo mezcla un 9 dB/s decaimiento con 277 Hz por un segundo. No hay seguimiento continuo ni identificación de instrumentos. Para reproducir un resultado anterior, suministre la matriz de guía guardada a través de --guide sin --refine-guide.

```text
220 Hz + 277 Hz      guide (Hz)    target error (dB)
steady-phase/2         223.20          -10.94
steady-phase/3         220.00          -25.51
```

`python tests/check_decay.py LIBRARY` · [Python](../../../../../sdk/source-separation/tests/check_decay.py) · [JSON](../../../../../sdk/source-separation/tests/decay.json)

### 2026.12.20-rc.5

El ejemplo Python utiliza la fase 2 estable para reducir las correcciones falsas. Con un objetivo de 220 Hz y un vecino de 218 o 222 Hz, los cambios en la guía correcta cayeron de 30 a 0 a 48 casos.

Nueve ventanas situadas sobre hasta la mitad de un segundo comprueban la amplitud y la fase del tono propuesto. Más del 2% de energía variable mantiene la guía de entrada. Probamos tres ratios de amplitud y ocho fases. Ambos barridos ±6 Hz/s mantenían el lanzamiento suministrado. Esto no rastrea el lanzamiento continuamente y puede saltar notas de cambio de nivel. Para reproducir rc.4, pasar el array guía guardado a --guide sin --refine-guide.

```text
220 Hz + 222 Hz   (2:1, 0°)
steady-phase/1    +12.9892 cent
steady-phase/2      0.0000 cent
```

[Python](../../../../../sdk/source-separation/tests/check_nearby.py) · [JSON](../../../../../sdk/source-separation/tests/nearby.json)

### --refine-guide

Use --refine-guide con --guide para notas sostenidas. constante-fase/3 compara la fase a través de cuatro ventanas superpuestas cerca de cada centro de notas. Se ajusta a la mayoría de 50 centavos y mantiene un lanzamiento por nota. La evidencia corta, débil o inestable deja sin cambios al guía. Ambos canales comparten la corrección. result.json mantiene requested_guide y la guía efectiva. Omitir la bandera preserva el comportamiento anterior. Un tono más fuerte cercano puede malinterpretar la estimación.

Refinación de guía opcional en el ejemplo Python. Para un tono de 220 Hz con acompañamiento de 277 Hz, el error objetivo cayó en ±25 y ±50 centavos. La huelga residual se mantuvo en el marco 72000 con 95.83% de amplitud pico. Cuatro vocales VocalSet a los +25 centavos no cambiaron. No hay seguimiento continuo ni identificación de instrumentos.

```sh
python examples/result.py LIBRARY corrected --guide examples/pitch.json --refine-guide
python tests/check_nearby.py
python tests/check_refinement.py LIBRARY --voices voices
```

```text
220 Hz + 277 Hz     target error (dB)
guide (cent)       -50      -25       0      +25      +50
pitch-comb/1      -2.89   -11.55   -27.16   -11.10    -2.70
steady-phase/3   -27.16   -27.16   -27.16   -27.16   -27.16
```

[Python](../../../../../sdk/source-separation/tests/check_refinement.py) · [JSON](../../../../../sdk/source-separation/tests/refinement.json)

2026.12.20-rc.3 añade extracción guiada por tono. La biblioteca C++17 y el ejemplo con la biblioteca estándar de Python no requieren el paquete OSTF SDK. Solo se probó Windows x64, sin DAW ni panel de escucha.

Para ensayar una melodía conocida indique la frecuencia fundamental de cada nota. El método de CPU sin conexión pitch-comb/1 promedia muestras de la misma fase en cada canal. No usa modelos. También pasan fuentes al unísono o en sus armónicos. Las consonantes sordas pueden quedar en el residuo.

```text
0                    96000                  192000 frames @ 48000 Hz
|------ 220 Hz -------|------- 330 Hz -------|
PCM → pitched-target + residual ≈ PCM
```

Consulte OSTF_SEPARATION_PITCH en el índice 0. Desactive la extracción guiada si falta. Pase al menos un intervalo relativo al clip, en orden y sin solapamiento. La llamada sin guía devuelve 5 para pitch-comb. HPSS y la disponibilidad de pistas por instrumento no cambian.

```c
#include <ostf_separation.h>
typedef struct {
    uint64_t start_frame;
    uint64_t frames;
    double frequency_hz;
} ostf_pitch_span_v1;

int ostf_separation_run_pitch_v1(const ostf_pitch_span_v1 *guide, size_t count,
                                 uint64_t input_start, uint64_t frames, unsigned channels,
                                 unsigned sample_rate_hz, size_t block_frames, void *user,
                                 ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                                 ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

Mono o estéreo entre 8000 y 192000 Hz. Cada intervalo abarca al menos seis ciclos de 50 a 1600 Hz. Se aplican fundidos de 3 ms. En los huecos el residuo conserva la entrada. Se lee hasta 100 ms a cada lado. Rigen las reglas de bloques y errores indicadas abajo. Las guías inválidas devuelven 1 antes de leer.

```sh
python examples/result.py build/libostf_separation.so guided --guide examples/pitch.json
python tests/check_pitch.py build/libostf_separation.so
```

Con guía de 220 Hz, la fuga del tono de 277 Hz fue de −38,77 dB. Al unísono y a la octava fue de unos −0,02 dB. Con cuatro vocales de VocalSet y un tono de 277 Hz, el error relativo a la vocal aislada, incluidos los fundidos, fue de −16,64 a −8,16 dB. La guía procede de cada voz aislada. No acredita separación instrumental.

[C](../../../../../sdk/source-separation/examples/installed-c/pitch.c) · [JSON](../../../../../sdk/source-separation/examples/pitch.json) · [Python](../../../../../sdk/source-separation/tests/check_pitch.py) · [VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [JSON](../../../../../sdk/source-separation/tests/pitch-measurements.json)

## HPSS

La enumeración original solo devuelve hpss y sus dos roles, harmonic y percussive. Para otros métodos consulte la capacidad.

```c
const char *ostf_separation_method_v1(size_t index);
const char *ostf_separation_role_v1(const char *method, size_t output);
int ostf_hpss_blocks_v1(uint64_t frames, unsigned channels, unsigned sample_rate_hz,
    size_t block_frames, void *user, ostf_hpss_read_v1 read_pcm,
    ostf_hpss_write_v1 write_pcm, ostf_hpss_cancel_v1 cancel, uint64_t *written_frames);
```

Use un hilo de trabajo y una fuente estable con acceso aleatorio. Mantenga el formato PCM anterior y elija entre 1 y 65536 cuadros por bloque. Los índices parten de cero. Las lecturas se solapan y deben devolver la cantidad exacta. Acepte ambos búferes temporales juntos devolviendo cero. Separe el contador de los datos de usuario.

La cancelación es opcional. Devuelva un valor distinto de cero antes o después de leer o antes de escribir para detenerse con código 3. Una lectura corta o escritura rechazada devuelve 4. El contador obligatorio written_frames cuenta solo pares aceptados. Descarte el trabajo parcial si falla. Al terminar ambas salidas tienen la longitud original.

```text
read    [context | 65521 frames | context]
write            [H + P aligned] [next ...]
```

El ejemplo MIT sintetiza un acorde y ocho golpes con decaimiento a 48 kHz. La fuga compara la energía de la salida incorrecta con la entrada aislada. En mezcla se mide el error respecto a cada fuente limpia. Se compara el pico entre −5 y +20 ms y la energía de los primeros 10 ms.

```sh
python examples/measure_hpss.py build/libostf_separation.so
```

<a id="install-for-an-external-c-project"></a>
## Instalación para un proyecto externo en C

Compila e instala la versión preliminar en un directorio y configura el ejemplo independiente en C con esa ruta. Para enlazar la biblioteca estática, habilita C++. En Windows el ejemplo compartido copia la DLL junto al ejecutable.

```sh
cmake --install build --config Release --prefix install
cmake -S examples/installed-c -B build-client -DCMAKE_PREFIX_PATH="$PWD/install"
cmake --build build-client --config Release
ctest --test-dir build-client -C Release --output-on-failure
```

Enlaza con el objetivo importado de CMake OSTFSeparation::ostf_separation y llama a ostf_hpss_v1 con un búfer PCM. La instalación incluye la cabecera de C y la licencia MIT. [Ejemplo externo en C](../../../../../sdk/source-separation/examples/installed-c/CMakeLists.txt)

<a id="separation-result"></a>

## separation-result/1

Consulte cada capacidad desde el índice cero. La biblioteca conserva el descriptor y devuelve NULL al terminar. Solo harmonic-percussive ofrece hpss. Ningún método está habilitado para instrumentos. Una combinación desconocida devuelve 5 sin leer PCM. Use las funciones originales en versiones anteriores.

```c
#include <ostf_separation.h>
const ostf_separation_info_v1 *ostf_separation_query_v1(const char *capability, size_t index);
int ostf_separation_run_v1(const char *capability, const char *method,
                           uint64_t input_start, uint64_t frames, unsigned channels,
                           unsigned sample_rate_hz, size_t block_frames, void *user,
                           ostf_hpss_read_v1 read_pcm, ostf_separation_write_v1 write_pcm,
                           ostf_hpss_cancel_v1 cancel, ostf_separation_result_v1 *result);
```

```text
harmonic-percussive → hpss/2 → [0] harmonic     i → input_start + i
                             → [1] percussive   i → input_start + i
instrument-stems    → NULL
```

La revisión 2 identifica la ponderación de transitorios. Modelo, versión y licencia del modelo son nulos. MIT solo cubre el código. Se distingue el destino de compilación CPU sin conexión de Windows x64 verificado. Ambas salidas mantienen frecuencia, canales y número de cuadros aceptados.

input_start indica la posición inicial. Las llamadas usan cuadros relativos al clip y las reglas de bloques anteriores. Proporcione un puntero de resultado separado. Argumentos ausentes o desbordamiento devuelven 1. Confirme solo con estado 0. Descarte ambas pistas al fallar incluso con cuadros aceptados.

El ejemplo Python mantiene el clip en memoria y entrega result.json y dos WAV PCM16 en una carpeta nueva tras completar las escrituras. Divida las muestras con signo por pcm16_scale. Indique el WAV tras la carpeta u omítalo para la demostración. El JSON es un ejemplo independiente de los documentos OSTF.

```sh
python examples/result.py install/lib/libostf_separation.so result --origin 4294967313
python tests/check_result.py install/lib/libostf_separation.so
```

[C ABI](../../../../../sdk/source-separation/include/ostf_separation.h) · [C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/result.py) · [JSON](../../../../../sdk/source-separation/tests/result.json)

En Windows x64 la fuga del acorde hacia la percusión pasó de −12,20 a −21,03 dB y la inversa de −3,69 a −10,94 dB. Se mantuvieron los ocho tiempos de pico. La pérdida inicial de energía bajó de 4,88–5,81 a 1,47–1,98 dB.

```text
                         2026.12.18-rc.1    2026.12.20-rc.1
H → P (dB)                 −12.20      →       −21.03
P → H (dB)                  −3.69      →       −10.94
```

Para probar voces, coloque los cuatro WAV originales de voice-sources.json en voices/. Se verifica cada hash, se extraen 7728 cuadros a 44,1 kHz y se añade un golpe sintético de banda ancha. La fuga de las vocales sostenidas a la percusión bajó 2,46–7,60 dB. Son pruebas de desarrollo sin escucha ciega ni aislamiento vocal. Omita --voices para usar solo síntesis.

```sh
python tests/check_quality.py install/lib/libostf_separation.so --voices voices
python examples/compare_hpss.py old/libostf_separation.so install/lib/libostf_separation.so --voices voices
```

[VocalSet](../../../../../sdk/source-separation/tests/voice-sources.json) · [Python](../../../../../sdk/source-separation/examples/compare_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/comparison.json)

Evalúe cada combinación de método, versión de modelo, roles y entorno por separado. Exija pistas aisladas autorizadas y una mezcla fija. Defina antes los criterios de alineación, fuga, distorsión y ataques por rol. Sin referencia queda sin evaluar. HPSS no sirve para certificarla.

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
