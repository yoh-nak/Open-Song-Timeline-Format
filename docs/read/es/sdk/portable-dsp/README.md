<a id="portable-dsp-for-c"></a>
# Portable DSP para C++

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/portable-dsp/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/portable-dsp/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/portable-dsp/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/portable-dsp/README.md)


Esta versión preliminar independiente aplica una ganancia constante a un búfer de audio de la aplicación. Se compila con CMake 3.20 o posterior y un compilador C++17. El directorio de código es autónomo y la biblioteca instalada proporciona el objetivo de CMake `PortableDSP::portable_dsp`.

<a id="build-and-run"></a>
## Compilar y ejecutar

Use este directorio como directorio de trabajo. Compile, ejecute la prueba unitaria e instale en un prefijo local.

```sh
cmake -S . -B build -DPORTABLE_DSP_BUILD_TESTS=ON -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix ./install
```

El ejemplo independiente encuentra el paquete instalado y comprueba dos tramas estéreo entrelazadas. Los valores esperados son `0.25`, `-0.25`, `0.5`, `-0.5`.

```sh
cmake -S examples/standalone -B example-build -DCMAKE_PREFIX_PATH="$PWD/install" -DCMAKE_BUILD_TYPE=Release
cmake --build example-build --config Release
ctest --test-dir example-build -C Release --output-on-failure
```

<a id="apply-gain-to-a-block"></a>
## Aplicar ganancia a un bloque

```cpp
#include <portable_dsp/gain.hpp>

float samples[] = {0.5f, -0.5f, 1.0f, -1.0f};
const bool applied = portable_dsp::process_gain(samples, 4, 0.5f);
```

La función multiplica cada muestra por el mismo factor lineal de amplitud en el mismo búfer. La longitud se expresa en muestras. Para búferes por canal, llame a la función una vez por canal. Una ganancia no finita o un búfer nulo con longitud positiva devuelve false antes de escribir. Proporcione muestras finitas y una ganancia que mantenga finito el resultado. La llamada no mantiene estado, reserva memoria, recorta muestras ni suaviza cambios de ganancia.

<a id="compatibility-and-distribution"></a>
## Compatibilidad y distribución

La API se ofrece como versión preliminar del código fuente. Compile la biblioteca con el compilador y el entorno de ejecución del consumidor. La versión preliminar no garantiza la ABI de C++ ni resultados de coma flotante idénticos entre herramientas. Recompile los consumidores cuando cambie la API y conserve el identificador del commit con cada compilación distribuida.

Copie este directorio completo para compilar desde el código fuente en otro proyecto. La compilación y el paquete instalado funcionan sin archivos OSTF ni SDK de plugins. La hoja de ruta de adaptadores abarca VST3, CLAP y AU. Esta versión preliminar incluye el algoritmo de ganancia, una función para procesar bloques y un ejemplo independiente en C++.

El código y el ejemplo usan la licencia MIT. Incluya el aviso de licencia al distribuir la biblioteca o su código fuente. [License](../../../../../sdk/portable-dsp/LICENSE)
