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

HPSS usa ventanas Hann de 1024 muestras con salto de 256 a cualquier frecuencia de muestreo. Las medianas de nueve puntos en tiempo y frecuencia de la potencia sumada dan una máscara común. El resto incluye ataques y filtraciones. Los clips breves aportan poco contexto. No aísla voces ni instrumentos concretos.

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
python examples/measure_hpss.py install/lib/libostf_separation.so
```

En la prueba sintética de Windows x64, la fuga hacia percusión fue de −12,20 dB y hacia sonidos sostenidos de −3,69 dB. Los ocho picos conservaron su posición pero bajaron de 2,33 a 2,94 dB y la energía inicial de 4,88 a 5,81 dB. No se evaluaron grabaciones.

Cada modelo futuro requiere otro identificador, roles ordenados, referencias autorizadas y mediciones por rol de fuga, distorsión y transitorios. HPSS no mide aislamiento de voz, batería o bajo.

[C](../../../../../sdk/source-separation/examples/installed-c/main.c) · [Python](../../../../../sdk/source-separation/examples/measure_hpss.py) · [JSON](../../../../../sdk/source-separation/tests/quality.json)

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

[C](../../../../../sdk/source-separation/tests/hpss.c) · [Python](../../../../../sdk/source-separation/examples/separate.py) · [ostf_hpss.h](../../../../../sdk/source-separation/include/ostf_hpss.h)
