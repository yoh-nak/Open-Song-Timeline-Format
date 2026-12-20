# OSTF Source Separation

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/source-separation/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/source-separation/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/source-separation/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/source-separation/README.md)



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

HPSS devuelve dos estimaciones en orden: harmonic (sonido sostenido) y percussive (ataques y residuo). Enumere métodos y salidas desde cero hasta NULL. Un método desconocido devuelve NULL. Solo existe hpss. Las versiones anteriores conservan la llamada para el clip completo.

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
