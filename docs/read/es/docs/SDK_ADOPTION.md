<a id="ostf-sdk-adoption-and-acceptance"></a>
# Adopción y aceptación del SDK de OSTF

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SDK_ADOPTION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SDK_ADOPTION.md) [![Español](../../../images/nav/lang-es.svg)](SDK_ADOPTION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SDK_ADOPTION.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../SDK_ADOPTION.md)



Complemento de desarrollo para SDK 1.0.0 y OSTF 6.0.0. El anfitrión controla la selección, la interfaz, la devolución de llamada de audio y el dispositivo de salida. El contrato sirve a DAW, apps de notación, software de audio y complementos. [Lanzamiento del SDK 1.0.0](releases/SDK-1.0.0.md) · [Ámbito del SDK legible por máquinas](../../../../sdk/SCOPE.json) · [Guía para desarrolladores](../sdk/DEVELOPER_GUIDE.ja.md)

<a id="run-and-share-the-reference-acceptance-matrix"></a>
## Ejecutar y compartir la matriz de aceptación de referencia

Desde el código fuente, use el entorno del SDK de Python y compile TypeScript, o indique los paquetes instalados de Python y npm. El ejecutor registra por separado la selección de capacidades, el PCM sin conexión, el descubrimiento y la edición con Tools, la preparación MIDI y la transferencia OSTFP. Proporcione la biblioteca local C ABI o los binarios CLAP de referencia para incluir las comprobaciones nativas correspondientes.

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --native DSP_LIBRARY --sidechain --clap CLAP_HOST POLYPHONIC_MODULE --clap-notes NATIVE_NOTE_MODULE
python examples/sdk/check-sdk-adoption.py artifacts/adoption-native --verify
python examples/sdk/check-sdk-adoption.py artifacts/adoption-installed --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

Cada directorio nuevo guarda la matriz, las trazas y los artefactos. La matriz registra resultados, omisiones, entorno, versión del SDK, ABI nativa observada y hashes. La verificación recalcula los hashes y vuelve a comprobar las transferencias OSTFP aprobadas a partir de los archivos, presets y WAV guardados. Si hay casos de render retenido, vuelve a renderizar los grafos y comprueba audio, retardo, tempo, desplazamiento y rechazo de un tick fuera del rango. Usa la versión del SDK JavaScript registrada en el informe. Las pruebas de DAW externos, E/S y plazos del callback se registran por separado.

Las pruebas aprobadas de OSTF Tools se verifican de nuevo a partir de las propuestas, los proyectos, las salidas de Deshacer y las trazas de detección guardadas. Se comparan los resúmenes con los de la captura. Se comprueba la identidad del código fuente cuando consta, y durante la detección se verifican los hashes de los paquetes del SDK. La verificación lee las pruebas sin iniciar DAW, herramienta ni host de referencia.

[Ejecutor de aceptación de referencia](../../../../examples/sdk/check-sdk-adoption.py)

<a id="render-saved-gain-steps-before-a-filter-and-delay"></a>
### Procesar pasos de ganancia guardados antes del filtro y el retardo

El OSTFP de referencia vincula una pista escalonada normalizada de Production Session a un parámetro de ganancia. La cadena aplica ganancia, un filtro biquad promediador de dos coeficientes y un retardo de tres fotogramas. Cada cambio se aplica en el primer fotograma de audio situado en su tick de origen o después. Si varios cambios coinciden en el mismo fotograma, se usa el valor del tick posterior. Se omite el punto del final exclusivo.

La referencia verifica 48 y 96 kHz con un cambio de tempo en el tick 8. A 48 kHz los ticks 1 y 2 corresponden al fotograma 1 y los ticks 9 y 12 al fotograma 5. A 96 kHz corresponden a fotogramas distintos. El procesamiento continuo mediante el ABI de C coincide con la señal estéreo Float32 calculada de manera independiente en cuatro tamaños de bloque e incluye la cola de cuatro fotogramas. Mover la ganancia después del filtro cambia la salida en el fotograma 4 y el receptor rechaza ese orden guardado.

A 44,1 kHz, los ticks 8 y 9 corresponden al fotograma 4. Se aplica la ganancia del tick 9. El final exclusivo se sitúa exactamente en el fotograma 25,725. La entrada tiene 26 fotogramas, seguidos de cuatro fotogramas de cola del filtro y el retardo. La comprobación de la ABI de C compara los 30 fotogramas con la referencia racional. Los registros anteriores con solo 48 y 96 kHz se pueden volver a comprobar.

```sh
python examples/sdk/check-saved-gain-series.py DSP_LIBRARY --export EVIDENCE
python examples/sdk/check-saved-gain-series.py --verify EVIDENCE
```

La matriz de aceptación nativa registra esta prueba cuando se proporciona la biblioteca del ABI de C. La evidencia incluye el OSTFP y los datos Float32 de entrada, esperados y capturados. La verificación vuelve a compilar la pista de automatización guardada y compara las salidas conservadas sin cargar la biblioteca nativa. La medición cubre el procesamiento sin conexión de una entrada estéreo sintética antes del fader del canal.

<a id="replay-the-saved-gain-steps-in-a-clap-callback"></a>
### Reproducir cambios de ganancia guardados en una función CLAP

Compile el ejemplo CLAP Basic Graph con `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Importe `dry.wav` en el fotograma cero de una pista estéreo e inserte Portable DSP Basic Graph Preview. Inicie el anfitrión con `OSTF_CLAP_PREPARED_GAIN_STEPS` apuntando a `gain-steps.txt`, `OSTF_CLAP_NOTE_TRACE_DIR` apuntando a una carpeta de captura existente, y `OSTF_CLAP_CALLBACK_TIMING=1` y `OSTF_CLAP_CALLBACK_PCM=1`. Reproduzca desde el fotograma cero a 48 kHz durante al menos dos segundos. El ejemplo carga la lista de cambios de tamaño limitado al activarse. La función usa la posición CLAP en segundos y aplica los eventos de ganancia dentro del bloque antes del filtro y el retardo.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --capture TRACE_JSON CALLBACK_PCM
```

Dos DAW en Windows x64 coincidieron en los 96 000 fotogramas estéreo Float32, incluida la cola del filtro y del retardo. Los bloques medidos fueron de 144, 480 y 1024 fotogramas. Con 144, un cambio coincidió con el inicio del segundo bloque. El verificador comprueba PCM y tiempos por separado. Se cubre la reproducción continua y la posición al inicio del bloque.

Para probar un salto, prepare la entrada alternativa e inicie la reproducción desde el fotograma cero. Antes del fotograma 64 797 y sin detener la reproducción, salte al 64 800 a 48 kHz (1,35 segundos). El filtro y el retardo empiezan sin historial y se aplica la última ganancia guardada antes del destino. Las capturas de Windows x64 coincidieron en ambos anfitriones. Uno emitió un reinicio CLAP y el otro cambió la posición.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --prepare SEEK_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --seek --capture TRACE_JSON CALLBACK_PCM
```

Compile el ejemplo CLAP con la traza y el CRT de depuración compartido de Windows. La prueba del anfitrión comprueba PCM exacto durante saltos en ambas direcciones, un reinicio y 512 bloques consecutivos. Una asignación, una liberación y una lectura síncrona calibran los contadores. Si aumentan durante una llamada observada, la prueba falla. Quedan pendientes la instrumentación en DAW y los bucles.

```sh
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_basic_graph_saved_gain -V
```

Para comprobar el DAW a 96 kHz sin conexión, prepare la entrada continua a esa frecuencia. Importe el WAV en el fotograma cero, inserte el mismo ejemplo CLAP y exporte dos segundos en PCM24 estéreo sin dither, normalización ni cola adicional. Proporcione el WAV y la captura de la función de audio para comparar cada salida con la referencia OSTFP. Los valores de esta prueba se representan exactamente en PCM24.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --prepare INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 96000 --capture TRACE_JSON CALLBACK_PCM --rendered-wave EXPORT.wav
```

A 96 kHz, un DAW en Windows x64 produjo los 192 000 fotogramas estéreo previstos con bloques de 144 y 1024 fotogramas. La ejecución sin conexión con bloques de 144 superó el período nominal en cinco llamadas y el PCM coincidió. El dispositivo WASAPI compartido funcionó a 48 kHz, por lo que queda pendiente la reproducción con un dispositivo a 96 kHz.

Usa los mismos comandos de preparación y captura con `--rate 44100` para los datos de prueba a 44,1 kHz. REAPER 7.86 y Transit 0.7.6 para Windows x64 coincidieron con los 88 200 fotogramas estéreo de referencia en el callback Float32 y en el PCM24 decodificado de la exportación. Ambos anfitriones usaron el mismo binario CLAP. REAPER usó bloques de 144 y 1 024 fotogramas. Transit usó bloques de 1 024 con bloques más cortos en los límites. En la ejecución de 144 fotogramas, el cambio de ganancia del fotograma 144 cayó al inicio del siguiente bloque. Se detectó un desplazamiento de un fotograma en la exportación en el fotograma 143 del proyecto. Por separado, el anfitrión de referencia Windows Debug registró cero reservas o liberaciones de la CRT compartida y cero E/S de proceso en 520 callbacks. Estas pruebas abarcan las exportaciones sin conexión y los recursos del anfitrión de referencia. Está pendiente verificar la reproducción en un dispositivo de audio a 44,1 kHz.

En otra ejecución de Transit en tiempo real a 44,1 kHz, el punto de inserción CLAP coincidió con los mismos 88 200 fotogramas Float32. Los 253 callbacks de 441 fotogramas finalizaron dentro de sus periodos de 10 ms. La salida de la pista estaba desconectada. Se verificó el callback del complemento con un dispositivo activo. La captura de la salida del dispositivo queda para otra prueba.

Para verificar la reproducción enrutada, prepara los datos de prueba continuos con `--origin 22050` a 44,1 kHz. Esto deja medio segundo de silencio antes de la señal de prueba. Captura el callback CLAP y, simultáneamente, los flujos WASAPI del proceso y del punto de conexión aislado. Usa la frecuencia de mezcla activa del punto de conexión en ambos flujos WASAPI. Los registros deben identificar el mismo proceso y el mismo instante de preparación de la captura. El comprobador alinea las dos salidas por marcas de tiempo de los paquetes y coteja el callback con la referencia a la frecuencia del proyecto.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --rate 44100 --origin 22050 --prepare INPUT
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

En esta ejecución de Windows, un flujo de referencia independiente informó de un punto de conexión compartido a 48 kHz y conversión desde un cliente a 44,1 kHz. El callback enrutado de Transit coincidió con los 88 200 fotogramas a la frecuencia del proyecto. En la captura del proceso a 48 kHz hubo una señal de 95 fotogramas. La captura aislada del punto de conexión, alineada por marcas de tiempo, registró silencio durante esa ventana. El comprobador detectó 95 diferencias y ningún fotograma ausente. La salida del dispositivo no superó la comprobación y se desconoce la causa del silencio en la captura.

Para comprobar si el punto de conexión puede capturar una señal conocida, reproduce un WAV estéreo PCM16 a la frecuencia de mezcla y registra ambos flujos WASAPI simultáneamente. El verificador alinea el inicio de cada señal, compara el PCM con el WAV de origen y comprueba el reloj de los paquetes por separado. En el control de Windows a 48 kHz hubo señal en ambas capturas. Ninguna reprodujo todo el PCM de origen. Las marcas de tiempo del proceso revelaron un hueco dentro de la señal aunque hubo cero marcas de discontinuidad. El control confirma la presencia de señal en el punto de conexión. Queda pendiente verificar la coincidencia exacta de la salida.

```sh
python examples/sdk/check-saved-gain-device.py --control CAPTURE CONTROL.wav
```

Uso `--control-stream process` o `--control-stream endpoint` para comprobar una captura realizada por separado. Se reprodujo el mismo WAV de control a 48 kHz en nueve procesos nuevos, siempre un segundo después de que el observador estuviera listo. Las tres capturas del proceso coincidieron con el PCM de origen y el reloj de los paquetes. Las tres capturas del punto de conexión difirieron del origen. En las tres capturas simultáneas también difirió el PCM del proceso y hubo huecos en el reloj de los paquetes, pese a que no se señaló ninguna discontinuidad. Evalúa estos modos de captura por separado.

```sh
python examples/sdk/check-saved-gain-device.py --control PROCESS_ONLY CONTROL.wav --control-stream process
python examples/sdk/check-saved-gain-device.py --control ENDPOINT_ONLY CONTROL.wav --control-stream endpoint
```

Uso `--process-only` en el verificador si solo se capturaron el callback CLAP y el bucle de retorno del proceso. Proporciona la frecuencia del proyecto, el origen preparado y el control independiente del punto de conexión. Si las frecuencias de captura y del proyecto difieren, el verificador informa de la diferencia y comprueba la continuidad de los paquetes. La comparación muestra por muestra se hace a la misma frecuencia. Usa `--callback-index 1` si el anfitrión guardó el registro activo como basic-graph-1.json tras una activación distinta.

En Transit 0.7.6 para Windows x64, dos ejecuciones a 44,1 kHz capturadas a 44,1 kHz coincidieron con la referencia CLAP, pero el PCM del proceso difería tras alinear el comienzo de las señales. En otras dos ejecuciones se capturó a 48 kHz y el reloj de los paquetes fue continuo durante la señal. Con el proyecto, la captura y la mezcla compartida a 48 kHz, ambas ejecuciones coincidieron con la referencia CLAP y con los 29 fotogramas activos del proceso. Se verificó la ruta de captura individual del proceso para esta configuración a 48 kHz. El punto de conexión del dispositivo requiere otra prueba.

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --callback-index 1
```

Añadir `--peer` para cotejar dos capturas individuales contra la misma referencia y comparar su PCM activo. Si hace falta, especifica otro índice de callback para la segunda captura. En Windows x64, REAPER 7.86 coincidió con Transit 0.7.6 usando el mismo binario CLAP y la misma automatización a 48 kHz. Con los bloques de 144 y 1 024 fotogramas observados en REAPER, los 29 fotogramas activos de cada captura del proceso coincidieron byte por byte con Transit. El callback de cada anfitrión coincidió con la referencia completa del proyecto, y el reloj de los paquetes fue continuo en el intervalo activo. Esta prueba cubre el bucle de retorno del proceso. El punto de conexión del dispositivo se mide aparte.

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --process-only --peer TRANSIT_CAPTURE --peer-callback-index 1
```

Uso `--endpoint-only` con una captura independiente del dispositivo compartido a 48 kHz y su traza de procesamiento. El informe conserva el registro de captura y devuelve `no-signal` cuando no hay un inicio de señal para alinear la forma de onda o los paquetes. En dos ejecuciones de REAPER coincidió todo el PCM de la llamada de procesamiento y ambas capturas del dispositivo solo contenían ceros. Al reproducir por separado un tono de 250 ms en el mismo DAW sin el efecto, la captura fue parcial. Faltaron intervalos de paquetes con bloques de 144 fotogramas y hubo solapamiento con bloques de 1.024. La equivalencia de la forma de onda en el dispositivo sigue pendiente de verificación.

```sh
python examples/sdk/check-saved-gain-device.py EVIDENCE REAPER_CAPTURE ENDPOINT_CONTROL.json --rate 48000 --origin 24000 --endpoint-only
```

El registro de captura nativo indica la duración máxima de la consulta de sesiones de audio en `longestSessionCheckQpcTicks`. Divide ese valor entre `packetClock.qpcFrequencyHz` para obtener segundos. En tres pruebas de control independientes sin DAW, la consulta más larga duró entre 46 y 141 ms según la prueba. Todas las capturas fallaron en la verificación de la forma de onda o del reloj.

Al trasladar las comprobaciones de sesión a otro hilo, se capturó el tono de control completo en las tres pruebas. Las posiciones de los fotogramas del dispositivo fueron continuas y persistieron los solapamientos en la correspondencia de QPC. Dos pruebas de REAPER capturaron los mismos 29 fotogramas activos con cobertura continua de paquetes. La amplitud del tono de control y de la forma de onda de REAPER fue de aproximadamente el 7,15 % de la referencia. El verificador informa por separado del factor de escala ajustado y del residuo, y exige una coincidencia exacta del PCM. Al detectar otra sesión de reproducción antes o durante la captura, la sonda omitió el guardado del PCM. Las comprobaciones muestrean la actividad de las sesiones periódicamente.

La comparación de niveles de reproducción usa mediciones estables que se toman antes y después del tramo activo. Convierte el valor en dB del dispositivo a una escala lineal, aplica el volumen de sesión y compara cada muestra con el PCM capturado. En tres controles WAV y en REAPER y Transit, el dispositivo estaba a −22,918 dB, el volumen de sesión era 1,0 y ninguno estaba silenciado. El error absoluto máximo de la predicción fue inferior a 4 × 10⁻¹⁰ en todas las observaciones. Ambos DAW produjeron también un PCM idéntico byte por byte durante los 29 fotogramas activos a 48 kHz. La comparación conserva los resultados originales de PCM y del reloj.

Para probar la reproducción entre frecuencias, prepara un WAV Float32 con la referencia DSP a la frecuencia del proyecto. Abre un proceso nuevo del DAW, retira el efecto y reproduce el WAV a la frecuencia del proyecto por la misma ruta de salida. Captura ambas reproducciones a la frecuencia de mezcla del dispositivo. La sonda nativa puede terminar tras un intervalo fijo con el DAW abierto. El verificador comprueba que el WAV de control contiene toda la referencia a la frecuencia del proyecto y compara ambas formas de onda medidas a su frecuencia común.

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare EVIDENCE CONTROL.wav --rate 44100 --origin 22050
portable_dsp_c_wasapi --capture-isolated-endpoint PID endpoint.f32le 48000 --duration-ms 4200 > endpoint.json
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE CONTROL.wav ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050
```

En Transit 0.7.6 para Windows x64, el procesamiento a 44,1 kHz coincidió en los 88.200 fotogramas del proyecto. Las dos capturas del dispositivo a 48 kHz abarcaron 95 fotogramas activos con cobertura continua de paquetes. La diferencia absoluta máxima fue de 4,66 × 10⁻¹⁰. Se rechazó la comparación directa entre las muestras de referencia a 44,1 kHz y las del dispositivo a 48 kHz.

El host de referencia WASAPI independiente puede ejecutar el mismo caso CLAP a 44,1 kHz y enviar la salida verificada a un dispositivo compartido a 48 kHz. Prepara las entradas nativas, configura las variables de entorno descritas arriba para los cambios de ganancia y la traza de procesamiento, y usa un archivo de inicio nuevo en cada prueba. Inicia la captura del dispositivo con el PID antes de crear el archivo. En la prueba de control, reproduce directamente el PCM de referencia preparado. Verifica ambas capturas con el mismo comando de control de frecuencia, pasando el PCM sin contenedor en lugar de un WAV y seleccionando la entrada sin contenedor.

```sh
python examples/sdk/check-saved-gain-rate-control.py prepare-native EVIDENCE PREPARED --rate 44100 --origin 22050
portable_dsp_c_wasapi --clap-graph MODULE --sample-rate 44100 --saved-graph-pcm PREPARED/input.f32le PREPARED/expected.f32le ACTIVE_START_FILE --blocks 480
portable_dsp_c_wasapi --sample-rate 44100 --play-reference-pcm PREPARED/control.f32le CONTROL_START_FILE --blocks 480
python examples/sdk/check-saved-gain-rate-control.py verify EVIDENCE PREPARED/control.f32le ACTIVE_CAPTURE CONTROL_CAPTURE ENDPOINT_CONTROL.json --rate 44100 --origin 22050 --control-raw
```

El procesamiento del host de referencia coincidió en los mismos 88.200 fotogramas. La salida a 48 kHz y el control directo contenían 40 fotogramas activos cada uno, con una diferencia absoluta máxima de 9,32 × 10⁻¹⁰. La comparación con el control de Transit registró una cobertura de salida distinta, por lo que la equivalencia se comprueba por ruta de reproducción.

<a id="retain-rate-conversion-routes-in-the-adoption-matrix"></a>
#### Conservar las rutas de conversión de frecuencia en la matriz de adopción

Guarda la prueba del dispositivo y el manifiesto de rutas de versión 1 en la raíz del paquete. Registra una sola vez la frecuencia y el origen del proyecto. Para cada ruta, registra el tipo y la versión del host, la plataforma, la arquitectura, las identidades de su binario y del módulo CLAP, el índice de procesamiento y el formato de control. Guarda los registros y el PCM de la ejecución activa y del control en directorios separados. Conserva la traza y el PCM de procesamiento con la captura activa, la fuente de control en la raíz de la ruta y ambos registros nativos cuando se use el host de referencia.

```text
ROUTE_BUNDLE/
  endpoint-probe.json
  routes.json                         # version, projectRateHz, origin, routes
  ROUTE_ID/                           # id, host, hostVersion, hostKind,
                                      # os, architecture, hostBinary, moduleBinary,
                                      # callbackIndex, controlFormat
    control.wav                       # use control.f32le for raw
    active/
      basic-graph-0.json
      basic-graph-0.f32
      endpoint.json
      endpoint.f32le
    control/
      endpoint.json
      endpoint.f32le
```

Usa el tipo de host `daw` o `reference-host` y el formato de control `wave` o `raw` y un SHA-256 y una longitud en bytes para cada identidad de binario. Añade `native.json`  en los directorios de captura activa y de control para un host de referencia. La verificación de la matriz vincula las observaciones con el SDK, la ABI nativa y la referencia de ganancia registrados. Vuelve a comprobar la forma de onda y los paquetes de cada ruta sin abrir los hosts.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-rate-control-evidence ROUTE_BUNDLE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La comparación entre sistemas operativos también vuelve a verificar los controles de frecuencia retenidos. El informe sitúa cada ruta dentro de la captura que la conservó, con la plataforma de host registrada y el resultado de la verificación. La lista de comprobaciones portátiles coincidentes sigue exigiendo el mismo resultado en los distintos sistemas operativos.

Para probar el bucle, habilite `OSTF_CLAP_LOOP_TRACE=1` y reproduzca desde el fotograma cero en el intervalo `[0, 46080)` a 48 kHz durante al menos dos vueltas. El verificador comprueba la posición de cada llamada, exige que cada vuelta empiece un bloque y compara el audio con la ganancia restaurada y el historial del filtro y del retardo borrado. Dos DAW en Windows x64 coincidieron con la referencia con bloques de 144, 480 y 1024 fotogramas. Ninguno llamó al reinicio CLAP en esas vueltas. La prueba cubre los límites de bloque.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --prepare LOOP_INPUT
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --capture TRACE_JSON CALLBACK_PCM
```

Cuando la longitud del bucle difiera del tamaño habitual del bloque, use `--loop-end` para indicar el fotograma final excluido y `--clock-only` para inspeccionar la señal de cada vuelta. La traza registra indicadores y límites en segundos en el inicio del bloque, además de eventos de transporte internos. El informe distingue las fuentes de tiempo. Omita `--clock-only` para verificar el PCM si todas las vueltas llegaron al inicio del bloque.

```sh
python examples/sdk/check-saved-gain-callback.py EVIDENCE --loop --loop-end 24144 --clock-only --capture TRACE_JSON CALLBACK_PCM
```

A 48 kHz, los dos DAW en Windows x64 dividieron sus llamadas en el límite del bucle de 24 144 fotogramas y el PCM coincidió. Uno también indicó los límites en segundos. El otro comunicó la nueva posición al comenzar la siguiente llamada. Ninguna captura requirió eventos dentro del bloque.

El ejemplo acepta eventos de transporte CLAP explícitos dentro del bloque. Valida la lista completa antes de escribir audio y divide la cadena en cada posición. Un salto restaura la ganancia y borra el historial del filtro y del retardo. Una actualización continua conserva el historial. Un evento fuera del bloque se rechaza sin cambiar muestras ni estado DSP.

El anfitrión de referencia de Windows envió saltos en ambas direcciones dentro de llamadas de ocho fotogramas a 48 y 96 kHz. El PCM coincidió y se verificaron los contadores calibrados de memoria y E/S. Dos DAW independientes volvieron a coincidir con el PCM esperado al dividir ellos los bloques. Verificar un salto dentro de un bloque requiere un evento de transporte explícito. El informe distingue los límites en segundos.

<a id="retain-independent-daw-captures-in-the-adoption-matrix"></a>
### Conservar capturas de DAW independientes en la matriz de adopción

Use la estructura de archivos que se muestra. Incluya entre dos y ocho entradas, una por ID. Conserve el nombre PCM indicado en la traza. Para una exportación sin conexión, guarde el PCM24 como export.wav.

```text
CAPTURES/
  captures.json
  CAPTURE_ID/
    dry.wav
    trace.json
    basic-graph-0.f32
    export.wav
```

Use esta estructura para cada entrada y reemplace etiquetas, resúmenes y tamaños por los valores observados. El comando de preparación muestra el resumen del paquete. La captura en directo admite continuous, seek y loop. La exportación usa continuous. El final del bucle se excluye y los demás modos usan null.

```json
{
  "version": 1,
  "captures": [
    {
      "id": "example-host-loop",
      "host": "Example host",
      "hostVersion": "1.0",
      "os": "Windows",
      "architecture": "AMD64",
      "hostBinary": {"sha256": "HOST_SHA256", "byteLength": 1},
      "moduleBinary": {"sha256": "CLAP_SHA256", "byteLength": 1},
      "project": {"sha256": "PROJECT_SHA256", "byteLength": 1},
      "sourceOstfpSha256": "OSTFP_SHA256",
      "execution": "live-callback",
      "mode": "loop",
      "sampleRateHz": 48000,
      "loopEnd": 24144
    }
  ]
}
```

Se necesitan al menos dos binarios de anfitrión distintos con el mismo modo, frecuencia, bucle y binario CLAP. La revisión coteja el WAV de entrada, el reloj y el PCM con la serie OSTFP. La matriz vincula la serie a las versiones de SDK y ABI C y al resumen de la biblioteca de referencia. Los resúmenes del anfitrión, módulo y proyecto identifican las fuentes registradas. El tiempo se informa por separado.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --saved-gain-callback-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="check-the-published-sdk-10-ostfp-reader"></a>
### Comprobar el lector OSTFP publicado del SDK 1.0

Indique los paquetes publicados de Python y npm de la versión 1.0.0 y seleccione el contrato del lector publicado. La prueba comprueba la migración desde 5.4, la conservación exacta del archivo, el audio conservado, la huella del preajuste opcional y el rechazo si falta un preajuste externo obligatorio. La matriz registra el contrato del lector y vuelve a comprobar el rechazo con el lector JavaScript publicado. La matriz de desarrollo comprueba por separado el diagnóstico previo estructurado, la reapertura autorizada y la colocación de audio externo.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --released-handoff-contract --omit-tools
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="replay-from-an-edition-source-zip"></a>
### Repetir las pruebas desde el ZIP de fuentes de la edición

Extrae el ZIP de fuentes de la edición, comprueba sus sumas y prepara la versión de referencia desde la raíz extraída. El índice del ZIP enlaza estas instrucciones. La tarea de distribución usa `--require-adoption` al verificar el ZIP para comprobar también los scripts de repetición, los hosts de referencia, los casos de prueba, el PCM esperado y el diagnóstico esperado. Ejecuta el comando anterior con las distribuciones Python y npm de la misma compilación del SDK y verifica la matriz resultante. La tarea de distribución de Ubuntu repite la prueba desde el ZIP extraído, incluidos los casos de guardado, deshacer y reapertura de ambos hosts. Las pruebas nativas y de dispositivos tienen tareas o registros propios.

Pasar `--edition-source ZIP RECEIPT` junto con `--distribution` tanto al capturar como al reproducir. Antes de las pruebas, el ejecutor compara los archivos extraídos con el ZIP y registra los hashes del ZIP y del recibo en la matriz de aceptación. La tarea agregada verifica el ZIP de fuentes y coteja esos hashes, el archivo npm, la wheel de Python y los resultados de las pruebas.

<a id="replay-the-retained-audio-opening-bundle"></a>
### Reproducir el paquete de apertura de audio conservado

Usa el ZIP de aceptación OSTFP del SDK 1.1.26 o posterior si contiene `expected-retained-render-opening.json`. Obtén el hash de `SHA256SUMS.txt` en la publicación. Ejecuta el script de esta copia del código con el SDK de Python instalado y proporciona el punto de entrada de JavaScript. Añade `--native-consumer` con el ejecutable de referencia de Package C para comparar los tres lectores.

```sh
python examples/sdk/replay-retained-opening-acceptance.py OSTFP-ACCEPTANCE.zip --sha256 ZIP_SHA256 --javascript-sdk NPM_PACKAGE/dist/index.js
```

El informe verifica el ZIP original, los campos de diagnóstico y la vista de partitura verificada. También prueba un preset ausente, incorrecto y recuperado en un punto de control temporal y comprueba que se obtiene el mismo WAV al reabrir y deshacer. El ZIP de aceptación y los proyectos originales son de solo lectura.

Para una compilación de desarrollo instalada que incluya la comprobación previa de restauración nativa, añade `--check-native-restore`. El host compara un renderizador ausente, uno coincidente y un archivo obsoleto. Con el preset correcto se reproduce el mismo WAV conservado al reabrir y tras deshacer. Un destino ocupado devuelve `HANDOFF_OUTPUT_EXISTS` y conserva sus bytes.

<a id="compare-portable-captures-across-operating-systems"></a>
### Comparar capturas portátiles entre sistemas operativos

El flujo de distribución usa los paquetes instalados del SDK y una ABI de C compilada localmente en Linux, macOS y Windows. Guarda cada captura y compara seis grupos portables que cubren capacidades, PCM exacto, MIDI, transferencia OSTFP y transporte. Cada captura conserva su sistema operativo, arquitectura e identidad de biblioteca. Con los mismos paquetes, el flujo exige que los hosts independientes de Tools en JavaScript y Python superen las pruebas de detección, vista previa, aplicación, guardado, deshacer y reapertura. Las pruebas nativas de CLAP, VST3 y AU conservan evidencias independientes.

Indique el commit del código fuente y un directorio de captura por sistema operativo. El comparador verifica los resúmenes de los archivos y exige que coincidan las versiones de SDK y ABI y los resultados registrados. Rechaza resultados ausentes, diferencias o informes nativos que identifiquen otra biblioteca.

Para una distribución de CI, usa `--distribution` con el directorio que contiene el informe de distribución, el archivo npm y la wheel de Python. Indica ambas rutas de instalación y el commit de origen. La captura y la repetición comparan los archivos del SDK instalado con los archivos de distribución. La matriz vincula cada captura con los hashes de los paquetes y el informe de su propio entorno de ejecución.

```sh
python examples/sdk/check-sdk-adoption.py comparison.json --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

`handoffOpening` registra el preset ausente, incorrecto y verificado para un mismo archivo. `operations` conserva el estado y el motivo por operación, y `packageCRead` conserva la decisión de lectura de Package C. Los diagnósticos mantienen el código, el ID y la ubicación. Cuando Package C devuelve `edition-companion-validation-required`, valida los mismos bytes, límites y recursos verificados con el SDK de scripts antes de actualizar la decisión de lectura.

`stateRestore` separa la verificación de bytes guardados, la coincidencia del receptor, la aplicación y la verificación posterior. Para aplicar el estado nativo se requiere un adaptador del host. Tras aplicarlo, el host relee el estado o mide la señal pertinente. Un WAV conservado y verificado respalda la ruta de audición revisada. La edición y el procesamiento en tiempo real tienen requisitos propios.

<a id="check-native-restore-before-loading-a-plug-in"></a>
### Comprobar la restauración nativa antes de cargar un complemento

Usa `assessOstfpNativeRestore` o `assess_ostfp_native_restore` con un OSTFP inspeccionado, su hash revisado, los ID de canal y dispositivo, y el motor observado por el host receptor. Usa `renderer: null` cuando la búsqueda termine sin coincidencias. El resultado vincula el hash y la longitud del estado guardado al dispositivo, e indica un código estable y la ubicación en la solicitud si se rechaza.

Un motor coincidente da `requires-check` con `apply-and-verify-native-state`. Si se guardó una versión y la observada falta o difiere, se devuelve `renderer-version-review-required`. El host usa el resultado para decidir si intenta restaurar, y comprueba después la relectura del estado o la audición. El audio conservado se revisa por separado junto con las entradas de su renderizado.

```sh
python examples/sdk/check-native-restore-preflight.py
```

<a id="capability-and-diagnostic-contract"></a>
## Contrato de capacidades y diagnósticos

Lee de forma independiente la familia y revisión del documento, la revisión del perfil, la revisión del contrato de operación y la ABI nativa cargada. Core 6.0.0, el manifiesto OSTFP 2.0.0, Portable DSP 1.0.0 o 1.1.0, la revisión 1 de propuestas de Tools y la ABI C 1 tienen versiones distintas. [Versionado y perfiles](../spec/6.0/CONFORMANCE_AND_VERSIONING.md) · [Declaraciones de la ABI C](../../../../sdk/portable-dsp/include/portable_dsp/c_api.h)

Consulta el SDK instalado con `describeCapabilities` o `describe_capabilities` para obtener el perfil del SDK instalado. Llama a `selectOffer` o `select_offer` con requisitos separados para lectura, conservación, edición y renderizado. Especifica la familia y versión exactas para cada acción. Una oferta acotada puede devolver `unknown` y requiere comprobaciones específicas. Inspecciona la ABI cargada y sus capacidades antes de preparar el procesador. La aceptación en tiempo real requiere evidencia de la ruta de procesamiento y de la devolución de llamada.

Los diagnósticos de dependencias incluyen targetId con el identificador y profilePointer con la ubicación de availability en el JSON original. El campo path existente se mantiene al reordenar la lista. Por ejemplo, el índice 1 se indica como /dependencies/1/availability.

La prueba compartida usa la misma solicitud en Python y JavaScript. Una solicitud de lectura selecciona el visor. Una solicitud de lectura, conservación y edición selecciona el editor que conserva datos. El renderizado sin conexión limitado a estéreo de 48 kHz requiere otra comprobación. Pedir mono a 44,1 kHz devuelve dos avisos `limit-not-met` para la frecuencia y el número de canales. La repetición comprueba el identificador de oferta, el código y la ubicación del diagnóstico y los bytes del perfil. [Datos de prueba del flujo](../../../../examples/sdk/adoption-offer-workflows.json)

Conserva el estado, código y JSON Pointer de cada hallazgo. Para una excepción del SDK, conserva el código, el mensaje y el puntero si existe. Añade la identidad y ubicación de entrada que conozca el anfitrión. Un fallo numérico en serie identifica el marco, canal y nodo cuando están disponibles. Evita adivinar datos ausentes. [Diagnósticos y resultados de conversión](../sdk/API_REFERENCE.md)

El renderizador informa de rutas relativas a la solicitud cuando no se encuentra el grafo, no coinciden la frecuencia o los canales, o la entrada del detector falta o está mal nombrada. El host aporta el ID del grafo y las rutas y causas provienen del diagnóstico del SDK. Algunas versiones anteriores pueden dejar la ruta vacía.

La comprobación de la ruta nativa preparada informa por separado de la versión del grafo y la ABI nativa. Un recibo de dispositivo verificado también identifica la frecuencia del cliente, la de mezcla, la conversión en modo compartido y el intervalo de tamaños de bloque observados. Cuando el anfitrión exige conservar la frecuencia, el ejemplo rechaza una conversión medida antes de ejecutar. Si faltan pruebas o el recibo antiguo carece de estos datos, el requisito queda pendiente. Una observación sin conversión aún requiere verificar la función de audio en el anfitrión solicitado. El requisito se aplica a la ruta de tiempo real y deja intacta la evaluación sin conexión.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay --library DSP_DLL --processor gain-filter-delay --client-rate 44100 --endpoint-probe WASAPI_EXE --endpoint-report OBSERVATION.json --require-rate-preserving-endpoint
```

Distingue el rechazo o la cancelación de un candidato válido. Conserva los bytes originales y las salidas existentes. Antes de guardar una conversión, muestra las pérdidas o sustituciones y deja que el anfitrión decida si adopta el candidato.

<a id="ostfp-opening-preflight"></a>
## Comprobación previa para abrir OSTFP

Uso `preflightEditionOstfp` o `preflight_edition_ostfp` para obtener el informe de apertura versión 1. Distingue la lectura acotada, la conservación exacta del original, la edición, la preescucha guardada, el renderizado sin conexión y la ejecución en tiempo real. Las versiones del paquete, la partitura y los documentos adjuntos se indican por separado de la ABI de ejecución.

Consulta declaredVersions para conocer las versiones declaradas por el Manifest para el paquete y la partitura, incluso si falta un recurso obligatorio o la edición no es compatible. El campo es null si el Manifest OSTFP no permite leer el par. Las API de scripting informan de las versiones verificadas en documentVersions cuando la lectura acotada de la edición se completa.

Si se pudieron capturar los datos de origen, el informe devuelve su identidad exacta incluso cuando se bloquea la lectura. La aplicación que llama conserva esos bytes. Una lectura lista cubre las comprobaciones acotadas del validador. La edición, la preescucha y el renderizado requieren verificaciones propias. La preescucha usa audio conservado y requiere que coincida con su objeto y que haya un decodificador. La ejecución en tiempo real requiere pruebas de la ABI exacta y de la ruta del host.

Cada hallazgo incluye un código y una causa, con la ruta, el JSON Pointer o el ID afectado cuando se conocen. Usa el código, la posición y el ID como datos estructurados. La causa es texto para mostrar. Un preset opcional sin resolver sigue visible y permite la lectura acotada.

Para un recurso externo declarado ausente, el informe identifica su ID y su posición de base cero en el manifiesto OSTFP. La falta de un recurso obligatorio impide la lectura y conserva la identidad del archivo capturado. El anfitrión controla el acceso a los recursos externos.

El host puede pasar el SHA-256 registrado al revisar el OSTFP con expectedArchiveSha256 en JavaScript o expected_archive_sha256 en Python. El SDK calcula el hash del archivo capturado antes de analizar el ZIP o consultar los recursos proporcionados. Si el archivo ha cambiado, el informe conserva su identidad observada y devuelve SDK.STALE_ARTIFACT en /originalIdentity/sha256. La apertura queda bloqueada hasta que el host revise el archivo nuevo.

```javascript
const opening = await preflightEditionOstfp(source, limits, suppliedAssets, {
  expectedArchiveSha256: reviewed.sha256,
});
```

```python
opening = preflight_edition_ostfp(
    source, limits, external_assets=supplied_assets, expected_archive_sha256=reviewed["sha256"]
)
```

Solicite un resumen independiente de la partitura con includeScoreOverview en JavaScript, include_score_overview en Python o --score-overview en el host de referencia. Tras comprobar el hash y la estructura Core en el alcance admitido, scoreOverview contiene la ruta, la versión, el título, el PPQ y la identidad de los bytes. readScore puede estar disponible aunque falte un recurso necesario para abrir el proyecto completo. Una partitura dañada no produce un resumen, y al omitir la opción se conserva el formato anterior del informe.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --score-overview
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --score-overview
```

```json
{
  "code": "SDK.UNRESOLVED_RESOURCE",
  "targetId": "required-audio",
  "memberPath": "manifest.json",
  "pointer": "/externalAssets/1",
  "cause": "Required external asset was not supplied."
}
```

```sh
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/handoff.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/handoff.ostfp
```

[Declaración en TypeScript](../sdk/reference/typescript/archive.md#preflighteditionostfp) · [Declaración en Python](../sdk/reference/python/archive.md#preflight_edition_ostfp)

<a id="locate-incompatible-format-and-version-fields"></a>
### Localizar campos de formato y versión incompatibles

Cuando el lector de la edición rechaza un Manifest antiguo, indica el miembro `manifest.json` y `/packageVersion`. Si el descriptor del Score en el Manifest difiere de la versión Core requerida, el puntero es `/score/version` dentro del Manifest. Si el descriptor coincide pero difiere la versión en el propio Score enlazado, el puntero es `/version` dentro de ese miembro Score. Los formatos incompatibles señalan sus respectivos campos. Los SDK anteriores pueden omitir estas ubicaciones. El archivo capturado queda disponible para su conservación o una migración seleccionada explícitamente.

```sh
python examples/sdk/read-ostfp-preflight.py examples/sdk/serial-delay.ostfp
node examples/sdk/read-ostfp-preflight.mjs examples/sdk/serial-delay.ostfp
```

Si una declaración de documento complementario especifica un perfil incompatible, el diagnóstico identifica el campo del Manifest por el índice del documento y devuelve su ID. Una discrepancia en el documento enlazado señala ese miembro y su campo, como la versión del perfil o la versión del Score referenciado. Se conserva el código de Manifest inválido. Los suplementos opcionales desconocidos que el lector puede conservar siguen disponibles con sus bytes originales.

<a id="open-a-project-with-authorized-external-bytes"></a>
### Abrir un proyecto con recursos externos autorizados

En el SDK de desarrollo, pase un mapa del ID del recurso a sus bytes una vez autorizado el acceso. El host decide de dónde obtenerlos y el SDK verifica el SHA-256 del manifiesto. El mapa tiene presupuestos propios de cantidad y bytes totales, con los mismos límites que las entradas y el tamaño expandido del ZIP. Ambas implementaciones capturan los bytes antes de validar el archivo.

```ts
const assets = new Map([["required-audio", authorizedBytes]]);
const report = await preflightEditionOstfp(archive, limits, assets);
```

```python
assets = {"required-audio": authorized_bytes}
report = preflight_edition_ostfp(archive, limits, external_assets=assets)
```

Las API de inspección y validación admiten la misma entrada. Un hash coincidente resuelve el recurso y permite la lectura dentro de los límites. La llamada de SDK 1.0 omite el mapa. El archivo y sus vínculos internos conservan sus bytes, y el SDK no accede a la red. Mantenga los bytes bajo control del host y compruebe el renderizado por separado.

Si el informe de apertura incluye verifiedExternalAssets, cada entrada identifica un recurso suministrado cuyo resumen coincide con el Manifest. Se devuelve id, pointer y la identidad de los bytes (sha256 y byteLength) en el orden del Manifest. Tras proporcionar bytes autorizados, coteja las entradas y vuelve a comprobar la operación deseada. Los recursos ausentes o que no coinciden quedan fuera. Si no hay entradas verificadas, se omite el campo.

Para un paquete de edición, pase las copias verificadas de los recursos a la comprobación del alcance de edición de Tools. Devuelve la identidad del archivo original y las revisiones requeridas del paquete y sus documentos complementarios. La comprobación puede continuar al resolver los bytes obligatorios. La revisión indicada se aplica antes de solicitar o confirmar una edición.

```ts
const scope = await inspectOstfpToolsEditScope(archive, limits, { candidate: true, externalAssets: assets });
```

```python
scope = inspect_ostfp_tools_edit_scope(archive, limits, candidate=True, external_assets=assets)
```

Los ejemplos de hosts independientes de Tools aceptan el hash del archivo obtenido en la evaluación de apertura y una selección explícita de recursos locales. Ejecuta cualquiera de los comandos con una selección capturada y un directorio de salida existente.

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp SELECTION.json OUTPUT --project-sha256 HASH --external-asset required-preset=FILE
```

Omite la opción del recurso para reproducir la ausencia de un recurso obligatorio. Ambos hosts devuelven `asset-recovery-required` si faltan los datos o no coinciden. Una vez verificado el recurso, `opening.operations.read.status` pasa a `ready` y `dependency-review-required` sigue siendo necesario antes de solicitar una propuesta de edición. En estos casos, los hosts conservan los bytes del archivo y mantienen vacíos el historial de deshacer y el directorio de salida.

Ambos hosts de referencia leen como máximo 1.000.001 bytes del proyecto seleccionado antes de contactar con la herramienta. Si el proyecto supera el límite de 1.000.000 de bytes o no se puede leer, devuelven un diagnóstico en /project. Se conservan el archivo de trabajo, el punto de control previo de SQLite y el estado de deshacer.

Si se elimina o cambia el proyecto seleccionado mientras la herramienta prepara la propuesta, ambos hosts de referencia devuelven SDK.STALE_ARTIFACT en /project/sha256 antes de escribir la vista previa. Se conserva el estado concurrente del proyecto.

Tras guardar una edición revisada con los recursos recuperados, abre el OSTFP guardado en un proceso nuevo del otro host de referencia. Usa el SHA-256 del archivo guardado, vuelve a suministrar el ajuste preestablecido obligatorio y previsualiza la segunda edición. Ambos hosts deben partir del valor de la primera edición, guardar el mismo segundo archivo y restaurar el primero al deshacer. El SHA-256 anterior a la primera edición se rechaza.

Para verificar un OSTFP de prueba guardado con otra versión instalada del SDK de npm, indica el directorio del paquete en OSTF_TEST_INSTALLED_NPM y ejecuta la comprobación de solo lectura. Proporciona la ruta del ajuste preestablecido para el archivo recuperado cuando el lector acepte recursos del host. Compara los valores SHA-256 del archivo, la partitura y el adjunto.

```sh
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved SAVED.ostfp
node examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs --verify-saved RECOVERED.ostfp PRESET.bin
```

Para verificar la comprobación en otra DAW, crea una toma MIDI de prueba y una entrada de deshacer conocida. Llama a la comprobación de referencia desde el host antes de aplicar un cambio. Tras cada rechazo, compara los bytes de los eventos de la toma, la revisión del proyecto y las etiquetas de deshacer y rehacer. Prueba la entrada existente de deshacer y rehacer, guarda el proyecto nativo y vuelve a comparar los eventos MIDI al abrirlo en un proceso nuevo.

Una captura de una DAW en Windows x64 cubrió un preset ausente, uno distinto, uno verificado pendiente de revisión, un archivo obsoleto y un archivo ilegible. Los cinco casos conservaron la revisión del proyecto y las etiquetas de deshacer y rehacer. Ambas operaciones siguieron disponibles y los bytes de los eventos MIDI coincidieron al volver a abrir el proyecto nativo. La comprobación utilizó un puente al host de referencia de Python. Aplicar una propuesta de Tool aceptada tras recuperar el recurso es una operación independiente.

| Finding | Condition |
| --- | --- |
| `SDK.STALE_ARTIFACT` | Los bytes suministrados difieren del hash del manifiesto |
| `SDK.UNRESOLVED_RESOURCE` | El ID no está declarado o falta el hash en el manifiesto |
| `SDK.RESOURCE_LIMIT` | La cantidad o el total de bytes superan el límite |

El ejemplo comprueba el SHA-256 del archivo seleccionado antes de abrir el recurso autorizado. Lee el recurso con un límite de bytes, imprime la comprobación previa de la edición y devuelve el código 1 si se bloquea la lectura. La prueba cubre una selección coincidente y un archivo sustituido. El comparador entre sistemas incluye los informes del preset obligatorio cuando están registrados.

```sh
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset AUTHORIZED_FILE
node examples/sdk/check_host_external_asset.mjs edition SONG.ostfp SELECTED_ARCHIVE_SHA256 required-preset PRESET_FILE --asset required-audio WAV_FILE
```

Asigna un ID distinto a cada archivo autorizado. En el modo edition, el comando admite varios ID con sus rutas y limita la entrada total a 8 MiB. Rechaza los ID duplicados antes de la lectura e identifica el ID afectado si falla una lectura local. La prueba pasa un preset obligatorio junto a un WAV correcto, ausente o reemplazado. Compara los diagnósticos de Python y JavaScript y confirma la integridad del paquete y los dos archivos suministrados.

La comprobación previa informa en una llamada de los problemas de recursos externos que puede comprobar. Si faltan los dos archivos requeridos, identifica por separado el preset y el audio. Si los hashes no coinciden o hay un ID sin declarar, el mismo informe devuelve los ID afectados y los punteros del manifiesto. Los recursos declarados se enumeran en orden de manifiesto. Si falla una comprobación obligatoria, se bloquean la lectura y el renderizado y se conserva la posibilidad de guardar los bytes originales. El lector y el validador de la edición siguen devolviendo el primer rechazo.

En el caso de prueba compartido, entregar ambos archivos correctos permite reabrir el mismo archivo y conservar el WAV guardado. La preescucha informa de la región externa superpuesta en el documento de producción guardado. Antes de ofrecer la reproducción, el anfitrión debe comprobar el intervalo solicitado y las dependencias del renderizado guardado.

La vista previa de C++ `preflightOstfpExternalAssets` comprueba las declaraciones externas y las copias de bytes suministradas tras verificar los miembros locales. Devuelve la identidad del archivo original, los ID opcionales que faltan y diagnósticos estructurados. Use `--cpp-reader` para comparar los cinco casos de recursos externos con el mismo informe. Otras comprobaciones determinan las vinculaciones del documento y la disponibilidad de la reproducción.

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER
```

La vista previa de Rust puede participar en la misma prueba con los ZIP sin comprimir. Compile el ejemplo y pase su ejecutable con `--rust-reader`. Ambos lectores nativos se pueden ejecutar en el mismo comando.

```sh
cargo build --offline --manifest-path sdk/rust/Cargo.toml --example check_ostfp_external_assets
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER
```

La ABI C rechaza regiones de salida que se superponen entre sí o con entradas, incluidos los límites, descriptores, identificadores y bytes de los recursos. El rechazo no escribe ninguna salida. Active la prueba de superposición del ejemplo C con un archivo y recursos válidos.

```sh
check_ostfp_package_c PROJECT.ostfp --check-overlap --external-assets ASSET_ID LOCAL_FILE
```

Para consultar las versiones declaradas y el estado de cada operación desde C, use la prueba de apertura del mismo programa. Ejecútela antes y después de proporcionar el recurso obligatorio. Compare la identidad del archivo, el código de diagnóstico, el objetivo, el JSON Pointer y los estados de `preserve` y `readScore`. La lectura completa de la edición y las operaciones posteriores requieren sus propias comprobaciones. El comando C que comprueba los recursos sigue disponible.

Package C devuelve scoreOverview cuando readScore está disponible. Este campo preliminar contiene la ruta del miembro verificado, la versión del formato, el título, el PPQ y la identidad de sus bytes. Si la verificación de la partitura falla, el campo se omite.

```sh
check_ostfp_package_c PROJECT.ostfp --opening --external-assets
check_ostfp_package_c PROJECT.ostfp --check-overlap --opening --external-assets ASSET_ID LOCAL_FILE
```

Para reproducir los casos de presets opcionales ausentes, no coincidentes y verificados, ejecute la comparación de Python con el consumidor C instalado y pase su informe a la prueba de JavaScript. La comparación comprueba la misma identidad del archivo y los campos de diagnóstico en los tres SDK.

La aceptación del lector nativo compara cuatro estados del preset opcional en el mismo archivo revisado. Omitirlo conserva la vista general de la partitura y permite leer la edición. Un archivo del mismo tamaño con otro hash bloquea la edición y señala el SHA-256 del preset. Tras la recuperación, retirar el preset restablece el diagnóstico y la disponibilidad iniciales.

Una declaración de recurso externo con un SHA-256 mal formado devuelve `SDK.INVALID_MANIFEST` con el ID del recurso, `manifest.json` y `/externalAssets/<index>/sha256`. La lectura de la edición se bloquea y siguen disponibles el OSTFP original y el resumen verificado de la partitura. Si se entregan bytes sin un hash declarado, se devuelve `SDK.UNRESOLVED_RESOURCE`. Si los bytes no coinciden con un hash válido, se devuelve `SDK.STALE_ARTIFACT`. Tras corregir la declaración, revisa la identidad del nuevo archivo antes de volver a entregar el recurso.

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_C_READER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 HANDOFF_REPORT_SHA256 > opening.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --opening-report opening.json
```

La prueba nativa también verifica una reparación explícita en un OSTFP separado. Comprueba el hash del miembro Production, actualiza la referencia DSP y su hash en el manifiesto, y vuelve a abrir la copia reparada con el preset autorizado. El archivo rechazado y los miembros ajenos al cambio se comprueban byte a byte.

Volver a abrir un archivo reparado comprueba su estructura y sus enlaces. La prueba también comprueba la vigencia de la revisión. Un recibo con los bytes DSP anteriores impide la escucha y no genera salida. Con un recibo de revisión explícita de los bytes DSP modificados se puede exportar el mismo WAV guardado.

Cambiar las marcas de tiempo del ZIP modifica la identidad del archivo y conserva los bytes de los miembros revisados. Después de volver a comprobarlos, el mismo recibo puede autorizar la exportación del mismo WAV guardado.

La matriz de distribución exige dos comprobaciones de superposición en cada entorno. Una se ejecuta sin recursos y otra con el ajuste y la grabación autorizados. Los lectores archivados conservan su comprobación ordinaria. Al usar require-overlap-controls se requiere un consumidor con la comprobación de superposición.

El ejemplo en C carga la biblioteca de inspección y emite el mismo informe de recursos. Compile con las opciones del ejemplo de C++ y de la ABI de paquetes en C. Después ejecute la prueba de transferencia compartida con `--c-reader`. Los tres ejemplos nativos se pueden ejecutar juntos.

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --cpp-reader PATH_TO_CPP_READER --rust-reader PATH_TO_RUST_READER --c-reader PATH_TO_C_READER
```

[Ejemplo de host con archivos locales](../../../../examples/sdk/check_host_external_asset.mjs)

<a id="reassess-the-same-ostfp-after-locating-required-files"></a>
#### Volver a evaluar el mismo OSTFP tras localizar los archivos requeridos

Ejecute cualquiera de los anfitriones de referencia sin argumentos de recursos para obtener el informe inicial. Copie `originalIdentity.sha256` en el segundo comando. Indique el ID de recurso del manifiesto para cada archivo local autorizado. Antes de abrirlos se comprueba el hash del proyecto.

Si no se puede leer un archivo local o supera el límite del host, ambos comandos de referencia devuelven host-input-refused e identifican el recurso mediante su ID y su posición de entrada. assessmentWithoutSuppliedAssets contiene la evaluación independiente del archivo sin recursos locales, incluida la identidad del original, las decisiones por operación y el resumen de la partitura si se solicitó. Corrige el archivo local y repite el intento con el hash original.

El comando de referencia de Package C con --opening devuelve el mismo rechazo de la entrada y la evaluación inicial de apertura. Si cambió el hash del archivo, lo rechaza antes de abrir los recursos proporcionados. Es necesario volver a revisar el archivo antes de intentar recuperarlo.

Con un consumidor actualizado de Package C para Windows x64 incluido en el paquete, el siguiente comando reproduce un audio local ausente, el rechazo de un hash desactualizado y la verificación de ambos recursos obligatorios desde otra carpeta. Compara las identidades del archivo original y de la partitura e indica qué operaciones requieren comprobaciones adicionales.

La verificación de la distribución exige que los tres entornos nativos presenten el mismo resultado de recuperación local protegida. La matriz coteja el archivo y las identidades de ambos recursos con el inventario del material de prueba y compara las decisiones por operación antes y después de la recuperación.

```sh
python -B examples/sdk/replay-adoption-bundle.py --live-package-c --require-package-c-local-recovery
```

```sh
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp
node examples/sdk/read-ostfp-preflight.mjs artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp
python examples/sdk/read-ostfp-preflight.py artifacts/handoff/required-assets.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --asset required-preset=artifacts/handoff/external-preset.bin --asset required-audio=artifacts/handoff/external-audio.wav
```

Una vez verificados ambos archivos, `operations.read` pasa a `ready` y se conserva la identidad del archivo. La edición, la preescucha de audio conservado, el renderizado sin conexión y el procesamiento en tiempo real requieren sus comprobaciones específicas. Al retirar una selección obligatoria, se vuelve a bloquear la lectura. Si la selección del archivo ha quedado obsoleta, se devuelve `SDK.STALE_ARTIFACT` antes de abrir el archivo local. Si este no se puede leer, se informa de su ID y posición. Los dos anfitriones conservan los bytes originales y generan un informe nuevo en cada llamada.

Si falta una entrada declarada en el ZIP, consulta en el informe de apertura la ubicación en el manifiesto y el ID de la declaración. Si falta la partitura, la ubicación es /score/path. Si falta un documento auxiliar o un recurso, el informe indica la ubicación de su ruta y su ID. La vista previa de apertura en C aún puede mostrar la partitura verificada. Conserva el archivo original para recuperarlo.

La vista previa de apertura del Package C indica que el audio conservado no se puede escuchar si el manifiesto no enlaza recursos de Production. Devuelve no-bound-retained-audio-candidate. Si existe un enlace, el host aún debe comprobar los elementos del renderizado y el decodificador.

Si el JSON del manifiesto o sus declaraciones de versión son inválidos, el informe de apertura de Package C conserva la identidad del archivo, devuelve declaredVersions con valor null y bloquea las operaciones del proyecto. El diagnóstico de la declaración indica el JSON Pointer afectado. La API C anterior para comprobar recursos sigue devolviendo su estado de error.

Si el ZIP está dañado, el informe de apertura devuelve SDK.INVALID_PACKAGE_HEADER y el SHA-256 de la entrada dentro del límite. Bloquea la lectura y la ejecución para que el host pueda conservar los bytes exactos y solicitar un archivo intacto.

Cuando se puede leer la declaración de versión, Package C distingue un paquete con versión no admitida de una partitura cuya versión no coincide con la exigida por un paquete admitido. El informe apunta a /packageVersion o a /score/version y conserva las versiones declaradas para revisar una migración.

Una región WAV enlazada puede ser una entrada normal de Production. Si no se declara una alternativa Portable DSP, Package C informa de que no hay un renderizado guardado para escuchar.

Si un documento Portable DSP conocido declara un renderizado conservado y omite el SHA-256 de Production, el informe bloquea la lectura y la escucha. Package C indica el documento DSP y /productionSha256. La identidad del archivo y la vista verificada de la partitura siguen disponibles.

Cada host de referencia reabre el primer archivo guardado por el otro host, rechaza la huella anterior y aplica una segunda edición revisada. El flujo de distribución conserva el origen, los dos guardados y el resultado de deshacer. La comparación comprueba ambas direcciones, el preset, el adjunto y el archivo restaurado exacto.

Un renderizado conservado de Portable DSP requiere una región de Production que haga referencia al recurso de audio declarado. Si la región falta o utiliza otro recurso, Package C indica el ID del renderizado alternativo y la posición en regionIds. La partitura verificada por separado se mantiene disponible.

Si el render declara un recurso de audio ausente de Production, el informe de apertura identifica audioAssetId y el ID de la alternativa de render. La partitura verificada y el archivo original siguen disponibles.

Un recurso de audio declarado también requiere su propio vínculo en el Manifest para el documento Production. Si falta ese vínculo, la apertura identifica la alternativa guardada y bloquea la preescucha aunque haya otros recursos de audio vinculados.

El recurso vinculado debe ser una fuente de audio. Al abrir el archivo también se comprueban el dispositivo, el grafo de Portable DSP y el canal de origen de Production declarados por la alternativa guardada. Las referencias ausentes se identifican por su campo exacto. La partitura verificada y el archivo original siguen disponibles.

Cada ID de región solo puede aparecer una vez en una alternativa guardada. La cobertura empieza en un Tick entero no negativo, dura al menos un Tick y termina como máximo en 2^53 − 1. Al abrir el archivo se identifica el elemento repetido de regionIds o el objeto coverage fuera de rango.

La evaluación de apertura admite el alcance de las muestras del borrador con relationship unassessed y basis authored-fixture. Una aproximación o una declaración del autor requiere una revisión independiente. Una alternativa con la lista de regiones vacía puede leerse y no ofrece preescucha del audio guardado.

Los informes de apertura de Python y JavaScript devuelven el mismo diagnóstico que Package C para estas referencias de región y la falta de la huella de Production. Incluyen la ruta del documento DSP, el JSON Pointer y el ID del objetivo. El host puede mostrar la causa antes de volver a abrir los recursos.

En el consumidor C de referencia, indica el SHA-256 revisado con `--expected-archive-sha256` antes de indicar los archivos. Con los mismos bytes, se conserva el informe de apertura. Un cambio incluso en el comentario ZIP devuelve `SDK.STALE_ARTIFACT` En el `/originalIdentity/sha256` antes de abrir los archivos seleccionados.

```sh
check_ostfp_package_c artifacts/handoff/required-assets.ostfp --opening --expected-archive-sha256 ARCHIVE_SHA256 --external-assets required-preset artifacts/handoff/external-preset.bin required-audio artifacts/handoff/external-audio.wav
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --require-freshness --reference-node node
```

Si la edición del paquete no es compatible, los tres SDK localizan el error en manifest.json en `/packageVersion`. Si reconocen la edición del paquete pero la versión declarada de la partitura es incompatible, señalan `/score/version`. Ambos casos devuelven `SDK.UNSUPPORTED_FORMAT`, mantienen las versiones declaradas para el diagnóstico y permiten conservar el archivo original.

La partitura integrada puede declarar una versión o un formato incompatible incluso si su hash coincide con el del manifiesto. El informe devuelve SDK.UNSUPPORTED_FORMAT con la ruta del miembro y el puntero JSON /version o /format. Conserva las versiones declaradas y la identidad del archivo e impide obtener el resumen de la partitura.

La prueba de apertura compara C, Python y JavaScript con el mismo OSTFP. Comprueba la identidad del archivo original, el resumen de la partitura, los estados de las operaciones, el código de diagnóstico, el ID del elemento y su ubicación tras recuperar u omitir el preset, suministrar un hash distinto con el mismo tamaño, sustituir el archivo y abrir un ZIP dañado. Tras la recuperación, Package C exige validar los documentos adjuntos para leer la edición. Python y JavaScript indican que la lectura dentro de su alcance está disponible.

Al proporcionar los dos archivos obligatorios se comprueban sus hashes declarados. Si un recurso de Production sigue sin una vinculación local en el manifiesto, la evaluación de apertura de Package C, Python y JavaScript devuelve `unbound-resource` con la ruta del miembro Production y el ID del recurso. El informe conserva las identidades de los archivos externos verificados. El host puede gestionar por separado la autorización y la vinculación. Package C sigue requiriendo validar los documentos complementarios antes de considerar legible toda la edición.

Una vinculación local pertenece a un documento y a un tipo de recurso específicos. La evaluación de apertura revisada de Package C comprueba también los recursos declarados de Core y los recursos reconocidos de Portable DSP y Musical Expression en la edición vigente del paquete. Cuando el mismo ID aparece en los tres documentos, vincular el recurso de DSP elimina únicamente el diagnóstico de DSP. El informe sigue indicando las rutas pendientes de Core y Musical Expression.

Puede existir una vinculación local aunque la declaración del recurso y el archivo incluido discrepen. Si el hash, el tipo de medio, la finalidad o el tamaño en bytes del recurso verificado no coinciden, se devuelve `SDK.INVALID_MANIFEST` con el puntero `/bindings/{index}` en `manifest.json` y el ID del recurso del documento. Siguen disponibles el resumen de la partitura verificada y la identidad del archivo original. La lectura completa, la edición, la vista previa y el renderizado quedan bloqueados hasta revisar de nuevo el vínculo.

Un registro de documento conocido también rechaza una vinculación con un tipo de recurso incorrecto. Por ejemplo, un documento DSP requiere una vinculación de recursos DSP. El informe identifica la fila del manifiesto y el ID del recurso para distinguir una declaración incorrecta de un recurso sin vincular.

La ausencia de una declaración de recurso, la falta de un registro de documento y una vinculación repetida se señalan con causas distintas en la fila correspondiente del manifiesto. La vista de la partitura verificada sigue disponible. Editar o renderizar requiere corregir el paquete y ejecutar una nueva comprobación previa.

Los documentos opacos supplement y metadata se pueden conservar como miembros del paquete. Su contenido carece de un registro estándar de recursos para vinculaciones locales. El informe de apertura señala la vinculación no válida en el manifiesto y conserva el acceso al archivo original y a la vista de partitura verificada por separado.

La cobertura de un renderizado conservado requiere un tick de inicio entero y una duración entera positiva dentro del rango admitido. Un campo de tick ausente o con un valor de texto bloquea la preescucha. El informe señala la cobertura de la alternativa y conserva el archivo y la vista de partitura verificada.

Si falta el objeto de cobertura o tiene un tipo JSON incorrecto, el informe señala la misma alternativa y el campo de cobertura con un diagnóstico de manifiesto inválido. La preescucha queda bloqueada y el host puede seguir mostrando la vista de partitura verificada.

Si la lista `renderAlternatives` o una de sus entradas tiene un tipo incorrecto, se devuelve `SDK.INVALID_MANIFEST` con el ID del documento DSP. El JSON Pointer identifica la lista o la posición exacta de la entrada, incluso después de entradas válidas.

[Prueba de aceptación](../../../../examples/sdk/test_package_c_reviewed_opening.py)

Los hosts de referencia C, Python y JavaScript devuelven el ID del recurso y su posición con índice inicial cero si no pueden abrir un archivo local o los archivos suministrados exceden el límite del host. La comprobación del archivo original precede la lectura. Si se rechaza un archivo, el paquete se conserva y no se emite una evaluación de apertura.

Genere el preajuste y el WAV requeridos a partir del ejemplo de referencia fijado. Pase el ejecutable de Python de confianza al verificador de JavaScript para comparar los dos programas con los mismos informes esperados, incluidos los casos de selección obsoleta y archivo local ausente.

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python
```

En el informe de C, un cambio en un archivo de audio o en un documento adjunto puede bloquear la lectura completa, mientras el resumen de la partitura verificada sigue disponible. La prueba comprueba también una suma incorrecta y una partitura malformada con suma válida. Ambos casos impiden consultar el resumen.

Una entrada de canal inválida en un documento Production devuelve SDK.INVALID_MANIFEST en la posición concreta de la lista, por ejemplo production.json y /channels/1. Los hosts de referencia de C, Python y JavaScript comparan este diagnóstico con el mismo archivo. El host C todavía puede leer el resumen de la partitura verificado de forma independiente.

```sh
python examples/sdk/tools-editing/check_native_asset_edit_recovery.py PACKAGE_C_CONSUMER --require-opening --retained-handoff artifacts/handoff --handoff-report-sha256 REPORT_SHA256
```

Con los mismos archivos de prueba, el anfitrión de referencia JavaScript puede reabrir por su cuenta el OSTFP con un preajuste obligatorio y exportar el WAV guardado tras verificarlo. Compara la partitura, los documentos Production y DSP, el audio de entrada, los ajustes, el preajuste, el WAV conservado y el intervalo de ticks con el recibo revisado. Compara su resultado con el de Python y exige una ruta de salida nueva. La repetición de la prueba vuelve a crear el WAV en un directorio temporal y comprueba el hash registrado.

```sh
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff --python-reader python --export-required-preview artifacts/required-preset-peer.wav
```

<a id="place-an-authorized-external-wav-in-a-receiving-host"></a>
### Colocar un WAV externo autorizado en el host receptor

El ejemplo lee la declaración externa y el recurso de Production elegido por la región. Exige que coincidan URI, propósito y SHA-256, comprueba el WAV y deriva la posición de los Source Ticks guardados. Usa el WAV autorizado completo, fija su desplazamiento y coloca el clip en una ruta mono a ganancia unitaria. A 48 kHz usa [17, 12017) del WAV en [12000, 24000) de la línea de tiempo. Exporta PCM16 mono desde el fotograma cero con silencio después del clip. La verificación indica el primer fotograma absoluto que difiere.

```sh
python examples/sdk/place-external-ostfp-audio.py required-assets.ostfp ARCHIVE_SHA256 external-audio.wav external-preset.bin --render RECEIVING_HOST.wav
```

En REAPER 7.86 para Windows x64, dos aperturas del proyecto nativo en procesos nuevos produjeron PCM decodificado idéntico. Se rechazó un desplazamiento de un fotograma. El ejemplo solo lee el OSTFP, el WAV y el preset. El hash del preset se verifica por separado. Cargar el preset en un complemento requiere otra prueba.

<a id="reopen-a-native-effect-with-the-external-wav"></a>
#### Reabrir el efecto nativo con el WAV externo

Genera las pruebas con el comando indicado. El ejemplo usa un efecto CLAP Gain Preview en una ruta estéreo con el clip mono al centro. El receptor usa el preset autorizado cuando coincide con el estado enlazado en el OSTFP. Esta política corresponde al ejemplo. La prueba de conflicto autoriza un preset distinto del estado guardado y lo rechaza antes de abrir el efecto.

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/effect-handoff --with-preset-playback
python examples/sdk/place-external-ostfp-audio.py effect-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-half.bin --preset-playback --reopened-state EXPORTED_STATE.bin --render RECEIVING_HOST.wav
```

En la aplicación receptora, usa los intervalos del informe, restaura los bytes verificados en el efecto indicado, guarda el proyecto y vuelve a abrirlo. Proporciona el estado exportado por esa instancia y un render PCM16 mono a 48 kHz desde el fotograma cero, con silencio antes y después de la región. Compara por separado la media ganancia y la ganancia unitaria. Para comprobar Deshacer, omite el efecto de media ganancia y exporta, deshaz la omisión, guarda y repite la comprobación de media ganancia.

En REAPER 7.86 para Windows x64, cada ganancia conservó su estado y su PCM al reabrir. La omisión produjo PCM a ganancia unitaria y Deshacer devolvió el PCM a media ganancia. Se rechazaron un estado sustituido y un render unitario enviado para la prueba de media ganancia. El receptor abrió un proyecto nativo proyectado. Los formatos de complemento y de estado dependen del receptor.

<a id="verify-a-vst3-preset-container-and-its-component-state"></a>
#### Verificar el contenedor de preset VST3 y su estado de componente

La prueba VST3 registra por separado el hash del contenedor externo y el del componente enlazado. El preset tiene un ID de clase y dos bloques fijos. Se comprueban la clase y la igualdad de los bytes del componente y del controlador antes de aplicar el estado. El efecto es una ganancia estéreo sin ruta de detección. Coloca el WAV mono a la izquierda y mantén silencio a la derecha. Proporciona los bytes del componente guardado y el render estéreo PCM16.

```sh
python examples/sdk/place-external-ostfp-audio.py effect-vst3-half.ostfp ARCHIVE_SHA256 effect-audio.wav effect-vst3-half.vstpreset --preset-playback --effect-format vst3 --reopened-state COMPONENT.bin --render RECEIVING_HOST.wav --render-stereo-left
```

Transit 0.7.6 en Windows x64 importó un DAWproject con el WAV completo y conservó su desplazamiento. El adaptador utilizó el estado devuelto por el lector de presets al abrir el proyecto nativo guardado. Tras reabrir en un proceso nuevo, ambas ganancias conservaron los bytes del componente y coincidieron las 24500 muestras izquierdas. El canal derecho quedó en silencio. Se rechazaron una clase distinta, un estado desactualizado y la presencia de señal a la derecha. El analizador cubre la estructura de bloques de esta prueba.

<a id="capture-an-auv3-preset-with-externally-placed-audio"></a>
#### Capturar un preset AUv3 con audio externo colocado

La sonda de macOS captura el estado de documento del efecto como lista binaria de propiedades y procesa el WAV autorizado. El emisor conserva todo el WAV y el preset. El receptor verifica ambos hashes, restaura el preset en un proceso AUv3 nuevo y renderiza la región en su posición guardada. La comprobación compara por valor toda la lista de propiedades, las lecturas Gain y Other gain y las 24500 muestras Float32 mono, incluidos los silencios. También verifica los parámetros de la segunda instancia.

```sh
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE --probe AU_PROBE --baseline reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp
PYTHONPATH=sdk/python/src python3 examples/sdk/tools-editing/check_au_external_preset.py EVIDENCE
```

El primer comando captura en macOS. El segundo verifica las pruebas guardadas sin ejecutar la sonda. En Windows se usó una sonda simulada y se rechazaron un desfase de un fotograma y un cambio en el segundo parámetro. Queda pendiente capturar esta ruta en macOS.

Para comprobar el audio, el receptor independiente FluidSynth puede cargar el SoundFont sintético tras verificar el hash del recurso obligatorio en OSTFP. Use el mismo plan MPE en las dos ejecuciones y compare los hashes de PCM Float32. Revise también los diagnósticos de ausencia y discrepancia. El host elige cómo cargar el instrumento. El ejemplo comprueba la reproducción local sin conexión.

```sh
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_EXTERNAL --require-external-soundfont
python examples/sdk/check-mpe-fluidsynth.py MPE_PLAN FLUIDSYNTH_LIBRARY OUTPUT_CONTROL
```

Para comprobar el intercambio de archivos, pase el mismo plan MPE preparado al ejemplo del reproductor independiente. Este recibe un SoundFont y un archivo MIDI estándar, guarda un WAV estéreo y lo compara con una versión sin el evento de presión. La prueba asigna un tick MIDI por muestra a 48 kHz y mantiene el orden de los mensajes simultáneos. Comprueba el inicio, la liberación y la presión en el canal seleccionado. El controlador de salida a archivo permite repetir la prueba con otros tamaños de bloque. El informe registra el modo, el tamaño de bloque y el hash del PCM medido. Los plazos del dispositivo y el comportamiento del DAW se miden por separado.

```sh
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FAST
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_128 --file-driver-block 128
python examples/sdk/check-mpe-player.py MPE_PLAN FLUIDSYNTH_EXE OUTPUT_FILE_512 --file-driver-block 512
python examples/sdk/check-sdk-adoption.py OUTPUT_MATRIX --mpe-player FLUIDSYNTH_EXE
```

[Ejemplo de aceptación con un reproductor independiente](../../../../examples/sdk/check-mpe-player.py)

En Windows, el ejemplo de bucle de proceso captura el flujo WASAPI del reproductor aparte como Float32 estéreo a 48 kHz. Usa el mismo SoundFont autorizado y dos programas MIDI con silencio inicial. La captura se limita al PID del reproductor. Se comprueban las marcas de tiempo, la continuidad de los paquetes, el intervalo de inicio de las notas, su liberación y la atenuación por presión en el canal seleccionado. La salida predeterminada reproduce brevemente tonos de prueba a nivel bajo. Se mide la mezcla del proceso de Windows. La conversión física, el uso en un DAW y los plazos de las devoluciones de llamada requieren pruebas separadas.

```sh
python examples/sdk/check-mpe-player-loopback.py MPE_PLAN FLUIDSYNTH_EXE WASAPI_PROBE OUTPUT_LOOPBACK
```

[Código del observador WASAPI](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp) · [Ejemplo de captura del proceso](../../../../examples/sdk/check-mpe-player-loopback.py)

<a id="combine-opening-diagnostics-with-a-native-runtime-inquiry"></a>
### Combinar el diagnóstico de apertura con una consulta del entorno nativo

El comando Python de referencia puede inspeccionar una biblioteca C ABI local de confianza junto al informe de apertura. Registra la ABI observada, los identificadores de capacidades y los símbolos requeridos que falten para una ruta preparada. El registro WASAPI solo se acepta si coinciden los binarios, el procesador, la frecuencia del cliente y el número de canales. La consulta identifica un procesador en el entorno instalado. La vinculación al grafo del proyecto y la aptitud de tiempo real del host receptor requieren comprobaciones propias.

```sh
python examples/sdk/read-ostfp-preflight.py SONG.ostfp --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --channels 2 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

<a id="verify-runtime-refusal-with-compiled-controls"></a>
#### Verificar el rechazo del entorno de ejecución con controles compilados

El ejemplo de cliente C puede compilar cinco bibliotecas de control cargables. Cubren una ABI anterior y otra posterior, una capacidad sin declarar, una función sin exportar y un ID de capacidad duplicado. La consulta verifica el código de diagnóstico, el ID del procesador y el puntero exactos. En la prueba de Windows, abrir el mismo OSTFP con cada control bloqueó únicamente la ruta nativa en tiempo real seleccionada. La lectura siguió funcionando, el renderizado sin conexión conservó su estado de comprobación previo y el archivo mantuvo su hash. Un cliente histórico de ABI 1 produjo la misma salida tras sustituir la biblioteca por la versión actual de Windows.

```sh
cmake -S sdk/portable-dsp/examples/c-api -B inventory-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_CHECK_RUNTIME_INVENTORY=ON
cmake --build inventory-build --config Release
ctest --test-dir inventory-build -C Release -R portable_dsp_runtime_inventory_controls -V
```

[Prueba de consulta del entorno de ejecución C](../../../../sdk/portable-dsp/examples/c-api/check_runtime_inventory_controls.py)

<a id="match-the-selected-graph-to-the-prepared-path"></a>
#### Comparar el grafo seleccionado con la ruta preparada

La prevalidación de desarrollo compara el grafo seleccionado con dos rutas de referencia preparadas. Comprueba frecuencia, canales, nodos, ajustes, reinicio, puertos y conexiones, e identifica el documento DSP vinculado. Si el grafo difiere, bloquea la ruta y no adjunta el registro. La comprobación cubre la configuración. La aritmética Float64 declarada y la devolución de llamada nativa Float32 son distintas. El host receptor aún requiere verificación en tiempo real.

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/native-preflight --native-preflight-rate 44100
python examples/sdk/read-ostfp-preflight.py artifacts/native-preflight/native-preflight.ostfp --graph-id mono-sidechain-compressor --library DSP_DLL --processor mono-sidechain-compressor --client-rate 44100 --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json
```

<a id="require-reference-callback-evidence-before-selecting-a-native-path"></a>
#### Exigir observaciones del callback de referencia antes de seleccionar una ruta nativa

Aplique el requisito opcional de callback de referencia a un grafo seleccionado. Comprueba que una misma observación verificada cubra el tiempo, el heap con un control calibrado y la E/S del proceso, para la biblioteca nativa, el procesador, la frecuencia y la disposición de canales exactos. El informe distingue observación, ausencia de evidencia e incumplimiento observado. Cada exceso de tiempo o actividad de heap o E/S tiene código, procesador, ubicación y causa. Los contadores de E/S cubren el proceso durante los intervalos observados y no identifican la llamada responsable.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_PROBE DSP_DLL OBSERVATION.json \
  --fixture gain-filter-delay --sample-rate 48000 --blocks 150 --observe-heap --observe-io
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --endpoint-probe WASAPI_PROBE --endpoint-report OBSERVATION.json --require-reference-callback
```

En Windows x64 con compilación Debug se midieron 150 intervalos por procesador, para ganancia, filtro y retardo y para el compresor con sidechain mono. En ambas rutas hubo una captura dentro del presupuesto de tiempo y sin actividad de heap ni E/S observada. Otra captura de la ruta de ganancia incrementó el contador de E/S del proceso en uno e incumplió el requisito. Sin un informe aplicable, o con el de otro procesador, quedó pendiente. Los bytes del proyecto se conservaron. Aún hay que verificar el callback del host real. El procesamiento sin conexión y la lectura del proyecto mantienen sus propias evaluaciones.

<a id="attach-independent-playback-evidence-to-the-selected-graph"></a>
#### Vincular la reproducción de un host independiente con el grafo seleccionado

Para el grafo estéreo fijo de ganancia, filtro y retardo, reúna los WAV Float32 seco, procesado y renderizado tras reabrir. Nómbrelos dry.wav, graph.wav y reopened.wav. Añada el proyecto del host como project.bin, la captura estéreo intercalada del proceso como live.f32le y su recibo continuo como capture.json. Indique el fotograma de inicio dentro de la captura. El informe identifica los archivos, el ejecutable del host y el módulo DSP mediante SHA-256.

```sh
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE \
  --host-build "Recorded host version and platform" --start-frame CAPTURE_START --rate 48000
python examples/sdk/check-basic-graph-host-playback.py CAPTURE/report.json HOST_EXE GRAPH_MODULE --rate 48000 --verify
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --host-playback-report CAPTURE/report.json --host-executable HOST_EXE --host-module GRAPH_MODULE
```

La comprobación deriva la forma de onda procesada a partir de la señal seca con un historial de cuatro fotogramas, verifica la reapertura con igualdad exacta y compara el intervalo de reproducción indicado. La comprobación previa vincula el resultado solo con una configuración de grafo equivalente y mantiene separada la consulta de la ABI de C. En un DAW independiente para Windows x64 coincidieron exactamente los 96000 fotogramas estéreo a 48 kHz. Sustituir el módulo hizo que se rechazara el informe.

Quien realiza la captura declara su relación con el host, el proyecto y el módulo. La repetición verifica las identidades de archivo y los resultados de señal. El informe abarca el PCM de salida del proceso. Los plazos del callback, las asignaciones, la E/S bloqueante y la salida física requieren evidencia independiente.

<a id="compare-live-clap-callbacks-in-independent-hosts"></a>
#### Comparar llamadas CLAP en tiempo real en hosts independientes

Compila el ejemplo Basic Graph con `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Para cada proceso del host, define `OSTF_CLAP_NOTE_TRACE_DIR` a un directorio vacío distinto y establece `OSTF_CLAP_CALLBACK_TIMING=1` y `OSTF_CLAP_CALLBACK_PCM=1`. Reproduce el archivo de prueba y desactiva el plug-in para guardar la traza y el PCM estéreo Float32 entrelazado. Usa el WAV seco en el punto de inserción, antes del panorama, la ganancia o el encaminamiento posteriores. Desactiva esta opción de compilación en el uso habitual.

```sh
python examples/sdk/check-basic-graph-callback.py DRY.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --peer PEER_TRACE.json PEER_PCM.f32 PEER_PROJECT --peer-host PEER_EXE --require-within-period
portable_dsp_clap_host_test --basic-graph-process-check GRAPH_MODULE
```

La comprobación exige registros completos, alinea la entrada común por la primera muestra distinta de cero y compara la salida incluida la cola. La alineación permite revisar la señal a través de los límites de bloque. Usa un marcador temporal medido por separado para comprobar la posición absoluta. La comparación por pares exige identidades de entrada y módulo iguales, PCM alineado idéntico y tamaños de bloque distintos. La opción `--peer-host` también exige ejecutables distintos del host. La prueba de tiempo compara cada llamada del plug-in con el periodo de su bloque.

Indica el fotograma de captura que corresponde al fotograma cero del archivo de prueba con `--start-frame` o, en la segunda captura, con `--peer-start-frame`. Mide estos desplazamientos de forma independiente de la forma de onda procesada. El informe indica si usó el fotograma indicado o detectó el inicio.

Para el archivo de prueba situado en el fotograma cero del proyecto, usa `--timeline --peer-timeline` para obtener ambos fotogramas iniciales del transporte CLAP de los hosts. La comprobación redondea los segundos Q31 al fotograma de muestra más cercano y exige llamadas de reproducción consecutivas que cubran todo el archivo con un reloj continuo. Si hay un salto, un bucle o un vacío en el transporte, se rechaza la comparación. La posición se mide en el punto de inserción del plug-in.

La prueba con REAPER 7.86 y Transit 0.7.6 reprodujo los 96 000 fotogramas estéreo en la posición indicada por los hosts a 48 kHz. En Windows x64 se observaron llamadas de 144, 1024 y 480 fotogramas. Las capturas comenzaron en el fotograma cero del proyecto y la reproducción fue continua.

Con todos los modos de traza activos, el host de referencia Debug de Windows ejecutó 512 llamadas consecutivas de 144 fotogramas a cada frecuencia de 44,1 y 48 kHz. Se registraron todas las llamadas de preparación y de la secuencia sostenida. En las 1038 llamadas medidas, los contadores calibrados no detectaron operaciones de heap en el CRT compartido ni incrementos de E/S del proceso.

<a id="verify-a-forward-seek-with-and-without-a-host-reset"></a>
#### Verificar un salto hacia delante con o sin reinicio del host

Coloca el WAV generado en el fotograma cero del proyecto. Reproduce desde cero, salta al fotograma 64 800 durante el primer tramo de señal y sigue hasta oír el segundo. Captura la salida del plug-in y el transporte con las mismas opciones de traza. Si el host duplica una fuente mono en los canales de entrada, genera la copia mono con `--channels 1` para el proyecto y usa la versión estéreo para comparar.

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py SEEK.wav
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --seek --require-within-period
```

La comprobación sigue el reloj del host a ambos lados de un salto hacia delante y contrasta la señal medida con dos referencias. Una conserva cuatro fotogramas del historial DSP y la otra los borra. El archivo de prueba debe revelar la diferencia entre ambas. Añade `--require-seek-reset` si el flujo de trabajo requiere un reinicio en el salto.

En Windows x64 a 48 kHz, REAPER 7.86 reinició el estado en el salto con bloques de 144 y 1024 fotogramas. Transit 0.7.6 conservó el historial con bloques de 480 fotogramas. Cada grabación coincidió exactamente con su referencia. Al exigir el reinicio, se rechazó la captura de Transit y se indicó el fotograma del salto.

<a id="verify-repeated-playback-over-a-loop-boundary"></a>
#### Verificar la reproducción repetida en un límite de bucle

Usa el mismo WAV y configura el bucle desde el fotograma 0 hasta el 24 144, sin incluir este último. Inicia la reproducción en el fotograma 0 y deja que el bucle vuelva al inicio al menos una vez. Además de las opciones de tiempo y PCM, define `OSTF_CLAP_LOOP_TRACE=1`. Así se registran los eventos de transporte y sus desplazamientos en muestras.

```sh
python examples/sdk/check-basic-graph-callback.py SEEK.wav TRACE.json PCM.f32 PROJECT HOST_EXE GRAPH_MODULE \
  --loop-range 0 24144 --require-within-period
```

El informe indica si cada vuelta se observó al inicio de un bloque, llegó en un evento dentro del bloque o se dedujo a partir del rango facilitado y del reloj de los bloques contiguos. La comparación de PCM usa el estado DSP que corresponde a los reinicios observados. Se rechaza la captura si el reloj presenta un vacío o un evento contradictorio.

A 48 kHz en Windows x64, REAPER 7.86 y Transit 0.7.6 dividieron los bloques en el límite del bucle, conservaron el historial DSP y coincidieron con la referencia en tres vueltas. En dos ejecuciones, REAPER suministró diez bloques por debajo del mínimo anunciado al activar. El ejemplo Basic Graph acepta bloques cortos no vacíos dentro del máximo preparado e informa de la discrepancia. Los eventos con desplazamiento dentro del bloque se verificaron con datos sintéticos.

<a id="verify-host-bypass-with-a-downstream-tap"></a>
#### Verificar la derivación del host en un punto de medida posterior

Coloca el WAV generado en el fotograma cero del proyecto e inserta Basic Graph seguido de CLAP Gain Preview con traza y ganancia unitaria. Alterna la derivación del host solo para Basic Graph, cerca de los fotogramas 19 200 y 33 600 a 48 kHz. Guarda la traza y el PCM de Gain Preview. El punto de medida sigue recibiendo la salida aunque el primer plug-in se suspenda.

```sh
python examples/sdk/prepare-basic-graph-seek-fixture.py BYPASS.wav --bypass
python examples/sdk/check-basic-graph-callback.py BYPASS.wav TAP.json TAP.f32 PROJECT HOST_EXE TAP_MODULE \
  --bypass-window 19200 33600 --bypass-tolerance 1500 --effect-module GRAPH_MODULE --require-within-period
```

La tolerancia de búsqueda se mide en fotogramas del proyecto. Usa límites apropiados para el control del host y regístralos aparte del intervalo seco medido. El verificador compara toda la salida observada, incluida la cola de cuatro fotogramas, con referencias de historial continuo, suspendido y reiniciado. Las transiciones con fundido y otros comportamientos requieren referencias propias.

En Windows x64, REAPER 7.86 coincidió con la referencia de reinicio y Transit 0.7.6 con la de historial suspendido. Ambas capturas dieron PCM seco exacto durante la derivación. En REAPER, los puntos medidos difirieron de los solicitados en la envolvente. En Transit, los cambios se hicieron con comandos en vivo. Estas observaciones corresponden a la derivación del efecto de ejemplo gestionada por el host.

<a id="replay-retained-clap-captures-without-the-daw-or-plug-ins"></a>
#### Volver a verificar las capturas CLAP sin el DAW ni los plug-ins

Conserva por caso el WAV del punto de inserción como dry.wav, la traza como trace.json, el Float32 con su nombre original y la salida de una sola captura como report.json. Guárdalos en timeline, seek, loop y bypass. La verificación requiere el SDK de Python. La matriz completa también requiere Node.js y el SDK de JavaScript.

```sh
python examples/sdk/replay-basic-graph-callback.py bypass CAPTURES/bypass
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

La repetición comprueba los tres archivos de entrada y vuelve a calcular la posición por fotograma, el PCM y los tiempos de llamada. Compara el resultado con el informe guardado. Las huellas del host, el plug-in y el proyecto proceden del informe original. La procedencia de la captura requiere otras pruebas del host. Cada caso tiene su propio estado en la matriz. Si faltan las capturas, estos casos figuran como no ejecutados.

Compare dos capturas de la línea temporal con el mismo módulo y los mismos valores de entrada sin procesar, a distintas frecuencias de muestreo. La comprobación usa el reloj y el plazo de cada captura. La coincidencia del PCM por fotogramas verifica el retardo fijo en fotogramas. Su duración en segundos cambia con la frecuencia.

```sh
python examples/sdk/replay-basic-graph-callback.py timeline CAPTURE_44100 --rate-peer CAPTURE_48000
```

En Transit 0.7.6 para Windows x64, los 96.000 fotogramas estéreo alineados coincidieron byte por byte. Se respetó el periodo en las 320 llamadas de 441 fotogramas a 44,1 kHz y en las 274 llamadas de 480 fotogramas a 48 kHz. La comparación cubre el punto de inserción, un ejecutable del host y un módulo CLAP.

Use el mismo comando de reproducción con `--host-peer` para comparar los registros de dos ejecutables de host a la misma frecuencia observada. El módulo y las muestras de entrada deben coincidir en ambas capturas.

```sh
python examples/sdk/replay-basic-graph-callback.py timeline FIRST_HOST --host-peer SECOND_HOST
```

A 44,1 kHz, las capturas de REAPER 7.86 con Dummy Audio y la de Transit 0.7.6 coincidieron en los 96.000 fotogramas estéreo. REAPER registró 634 llamadas de 256 fotogramas y 189 de 1.024. Transit registró 320 llamadas de 441 fotogramas. Todas se completaron dentro de sus periodos. La comparación verifica las llamadas programadas del complemento y el PCM en el punto de inserción. Dummy Audio proporciona el reloj de planificación para REAPER.

Cuando disponga del ejecutable original, el módulo CLAP y el proyecto, páselos en ese orden con --source para la primera captura y --peer-source para la segunda. La reproducción coteja sus tamaños y SHA-256 con los recibos antes de comparar el PCM. Puede omitir los archivos originales al verificar una captura separada. Su coincidencia confirma la identidad de los archivos registrados. La verificación usa las llamadas y el PCM capturados.

El comando de reproducción del paquete coteja la captura extraída con el ZIP original y su SHA-256 revisado por separado. Comprueba cada archivo frente al inventario y al ZIP y vuelve a ejecutar las tres comparaciones a 44,1 y 48 kHz. Las aplicaciones, los módulos y los proyectos DAW se mantienen separados de este paquete.

```sh
python examples/sdk/replay-basic-graph-callback.py bundle EXTRACTED --archive CAPTURE.zip --archive-sha256 REVIEWED_SHA256
```

La matriz de adopción del SDK admite por separado la comparación entre hosts y la comparación entre frecuencias. La matriz guarda los WAV, las trazas de callbacks, los archivos PCM y los informes de cada par. La verificación vuelve a calcular la comparación con los archivos conservados después de moverlos.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-graph-host-pair HOST_A HOST_B \
  --clap-graph-rate-pair RATE_A RATE_B --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

<a id="use-retained-clap-evidence-in-the-project-preflight"></a>
#### Usar capturas CLAP conservadas en la comprobación previa del proyecto

Asocia una captura conservada a la configuración estéreo fija de referencia con la misma frecuencia de muestreo. La aplicación receptora puede repetir la opción de requisito para incluir varios casos en su política de comprobación previa.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id gain-filter-delay \
  --library DSP_DLL --processor gain-filter-delay --client-rate 48000 \
  --clap-callback-evidence loop CAPTURES/loop --require-clap-callback-case loop
```

La evaluación identifica el documento del grafo seleccionado y las identidades de origen registradas. Si falta un caso obligatorio, se requiere una comprobación. Una frecuencia incompatible o un informe modificado bloquean el requisito de verificación. Una repetición correcta satisface este requisito, y el host solicitado sigue requiriendo una prueba en vivo de sus llamadas.

En Windows x64 a 48 kHz, REAPER 7.86 y Transit 0.7.6 produjeron los mismos 96 000 fotogramas estéreo que la referencia. Se observaron bloques de 144 y 1024 en REAPER y de 480 en Transit. Las 1487 llamadas medidas terminaron dentro de su periodo. En el host de referencia Debug de Windows, 14 llamadas a 44,1 y 48 kHz no registraron asignaciones ni liberaciones en el CRT compartido ni incrementos de E/S del proceso. Los controles positivos detectaron actividad del heap y una lectura síncrona. Las capturas de los DAW abarcan el tiempo del plug-in y el PCM en el punto de inserción. Las mediciones del CRT y de E/S corresponden al host de referencia.

<a id="verify-the-saved-dsp-graph-against-the-exported-sidechain"></a>
### Verificar el grafo DSP guardado con la entrada lateral exportada

Indique el ID opcional del grafo DSP al exportar la ruta estéreo CLAP de referencia. La vista previa compara el mapeo de canales y los parámetros del compresor guardados con el estado vinculado del plug-in. Renderiza con el detector activo y con el detector en silencio, y registra los dos hashes PCM. El receptor repite el renderizado y compara las capturas del DAW con esas formas de onda.

```sh
python examples/sdk/export-sidechain-dawproject.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --frames FRAMES --dsp-graph GRAPH_ID
```

<a id="offline-dsp-acceptance"></a>
## Aceptación de DSP sin conexión

La ruta preparada del host diferencia los booleanos JSON de los números. Al rechazar un nodo o una entrada, detailPointer localiza el detalle en el orden guardado y pointer identifica el campo que lo contiene. La comprobación del punto de conexión comienza cuando el grafo seleccionado coincide con la configuración preparada.

Un proyecto ilegible o un grafo DSP seleccionado incompatible detiene la comprobación de arranque antes de cargar la biblioteca. El informe separa las pruebas de frecuencia del punto de conexión, PCM conservado del host y actividad de recursos en el callback. Una observación guardada que coincide deja pendiente comprobar la ejecución en el host receptor.

Cuando el renderizador sin conexión rechaza una estructura, devuelve un JSON Pointer al grafo, la entrada, el nodo o la conexión guardados. Esto incluye ID de nodo incorrectos, nodos duplicados, anchos de canal incompatibles y campos no admitidos. Un solo campo desconocido se identifica por su nombre escapado. Si hay varios, el puntero identifica el objeto que los contiene.

El [catálogo de parámetros estáticos del grafo](../../../../examples/sdk/dsp-parameter-contract.json) recoge los nombres, unidades y valores obligatorios de los campos guardados de ganancia, retardo entero y biquad normalizado del renderizador en serie. La ganancia usa una relación de amplitud lineal con signo. El retardo se expresa en fotogramas de audio y está sujeto al límite de memoria de historial configurado. El biquad requiere los cinco coeficientes y la estabilidad global de su denominador. La referencia usa una conversión lineal para la ganancia y redondea hacia arriba los valores intermedios del retardo entero. No define normalización de interfaz para cada coeficiente del biquad.

El catálogo se aplica al subconjunto estático del renderizador con el perfil Portable DSP 1.0.0. En estos casos los campos carecen de valores predeterminados implícitos, interpolación y suavizado. Los controles del host guardan el valor convertido en el campo correspondiente. Una versión de perfil coincidente conserva estas interpretaciones. Los controles en tiempo real con suavizado o interpolación siguen el contrato de procesamiento preparado o automatización.

```sh
python -B examples/sdk/check-dsp-parameter-contract.py
python -B examples/sdk/check-dsp-parameter-contract.py --native PORTABLE_DSP_C_LIBRARY
```

El verificador crea casos temporales a partir de los OSTFP guardados, actualiza sus resúmenes en el manifiesto y entrega entradas idénticas a los SDK de Python y TypeScript. Seis casos producen el PCM esperado, nueve rechazan campos no válidos y uno rechaza un historial de retardo excesivo. La ejecución nativa opcional comprueba un biquad estable cerca del límite del denominador y rechaza tres casos marginales o inestables. El ZIP de aceptación permite repetir estas comprobaciones tras instalar los SDK incluidos.

Para las compilaciones actuales del SDK, añada `--require-pointers` para comprobar la ubicación de los errores además de sus códigos. El caso de prueba selecciona el segundo grafo del documento DSP guardado. Una ganancia inválida en su segundo nodo da `/graphs/1/nodes/1/gain`. Un coeficiente biquad inválido o ausente señala su campo. Un fallo de estabilidad que depende de ambos coeficientes señala el nodo biquad completo, donde el host puede leer su ID y los dos coeficientes del denominador. El verificador también puede comparar las salidas y los rechazos originales con SDK anteriores a estos punteros.

El mismo comando comprueba grafos guardados de compresión estéreo con una cadena lateral mono. Tanto la alimentación directa del detector como la matriz explícita de duplicación unitaria producen el mismo PCM esperado. Si no se suministra una señal opcional, el detector recibe silencio. El verificador distingue entre errores guardados de entradas y conexiones y errores de la llamada. Por ejemplo, un ancho de detección guardado inválido señala `/graphs/1/inputs/1/channels`, mientras que un búfer de detección suministrado con un tamaño incorrecto señala `/invocation/sidechain/inputF64le`. La repetición opcional de la ABI C comprueba la misma señal de detección mono con dos particiones de bloques.

<a id="compare-the-clap-reference-host-with-the-sdks"></a>
### Comparar el host CLAP de referencia con los SDK

Tras compilar los SDK en una copia del repositorio, siga las instrucciones de [compilación del ejemplo CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect) y ejecute el mismo verificador con la biblioteca de la ABI, el host de referencia y el módulo de cadena lateral.

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --native PORTABLE_DSP_C_LIBRARY --clap CLAP_HOST SIDECHAIN_MODULE
```

La prueba del host CLAP normaliza la señal compartida del detector a `[0, 1, 0.25, 1]` y aplica un umbral de −12 dBFS, una relación de 2:1 y una relajación de 50 ms. A 44,1 y 48 kHz envía la señal estéreo y el detector mono a puertos separados. Compara la salida con el mismo cálculo que usan las pruebas de los SDK sin conexión y de la ABI de C. A continuación restaura la configuración del complemento en un proceso nuevo. Comprueba los cuatro fotogramas de audio en un bloque y en bloques de 1, 2 y 1. Un detector silencioso debe reproducir la señal original. El informe JSON registra el puerto, los hashes de los binarios, las muestras esperadas y los errores máximos. La prueba de referencia en Windows x64 obtuvo un error nativo máximo de 1.416 × 10⁻⁸. La prueba comprueba el proceso CLAP de referencia y la concordancia de las formas de onda.

El ZIP de aceptación del SDK puede ejecutar la misma comparación con los SDK incluidos y binarios nativos compilados localmente. Desde el directorio extraído, indique las rutas de la biblioteca de la ABI, el host de referencia y el módulo CLAP.

```sh
python -B examples/sdk/replay-adoption-bundle.py --clap-sidechain PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

La comparación usa el grafo estéreo seleccionado a 44,1 kHz y los mismos 257 fotogramas para Python y JavaScript en Float64 y el procesamiento nativo en Float32. El compresor usa el detector mono declarado. Tras reiniciar, el procesamiento nativo se repite con tamaños desiguales. El informe mide diferencias de PCM. Los plazos del dispositivo se miden por separado.

```sh
python examples/sdk/check_prepared_dsp_pcm.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY mono-sidechain-compressor artifacts/mono-key-pcm
node examples/sdk/check-prepared-dsp-pcm.mjs artifacts/native-preflight/native-preflight.ostfp artifacts/mono-key-pcm
```

Los dos programas leen los mismos datos, validan los grafos vinculados de OSTFP y comparan los bytes Float64. La ganancia y el retardo estéreo usan todas las muestras. El biquad mono usa el canal izquierdo. Se verifican la cola, los metadatos de compensación y el rechazo de otra frecuencia de muestreo. La selección conserva `unknown` en la oferta acotada y rechaza versiones de módulo o documento y acciones incorrectas. [Muestras esperadas](../../../../examples/sdk/adoption-vectors.json) · [Ejecutor Python](../../../../examples/sdk/check-adoption.py) · [Ejecutor JavaScript](../../../../examples/sdk/check-adoption.mjs)

```sh
npm --prefix sdk/typescript run build
python examples/sdk/check-adoption.py
node examples/sdk/check-adoption.mjs
```

El contrato publicado del grafo define los tipos de puerto, las unidades, el estado inicial, la compensación y la cola en fotogramas. El renderizador de referencia parte de un reinicio con frecuencia y número de canales fijos. Para la colocación se usan las API existentes de Source Tick, Visit finita y fotogramas de audio. La reconstrucción después de un salto, la continuidad de la automatización y la duración de la llamada de audio en un host real se comprueban por separado. [Uso de DSP y ejemplos nativos](../sdk/portable-dsp/README.md) · [Guía de audio](../../../guides/es/audio.md)

<a id="check-overlapping-notes-in-an-independent-host"></a>
### Comprobar notas superpuestas en un anfitrión independiente

Carga el instrumento sinusoidal CLAP de prueba que recibe eventos de nota nativos. A 48 kHz y 120 BPM, coloca la nota MIDI 69 en los fotogramas 0–4800 y 2400–7200, con velocidades 64 y 96. Usa una sola instancia y una relajación de 480 fotogramas. Exporta 24 000 fotogramas estéreo de cada nota por separado, de ambas juntas y de ambas después de volver a abrir el proyecto. Mantén la ganancia de pista, el sonido y los ajustes de exportación. El instrumento mezcla las voces linealmente, así que la suma de las tomas individuales sirve de referencia. Como control positivo, usa una instancia distinta para cada nota.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480
```

El informe indica el primer fotograma y canal que difieren, el error absoluto máximo y la igualdad exacta de muestras al reabrir. Comprueba por separado la segunda nota después de la relajación de la primera. Reutiliza el decodificador WAV existente sin añadir requisitos al SDK ni al formato. [Partitura de prueba](../../../../examples/sdk/stacked-notes.ostf) · [Comprobador WAV](../../../../examples/sdk/tools-editing/check_stacked_note_daw.py)

Añade el proyecto guardado y su observación para vincular los WAV con las notas almacenadas en el receptor. Los canales se numeran desde cero. Incluye el identificador de nota si el receptor lo expone en el proyecto guardado. La entrega de identificadores durante la ejecución requiere una observación propia.

<a id="observe-the-hosts-clap-note-input"></a>
### Observa las notas CLAP que envía el host

Configura el ejemplo independiente de CLAP con `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Inicia un host de prueba con `OSTF_CLAP_NOTE_TRACE_DIR` apuntando a un directorio vacío existente, abre el proyecto guardado, renderízalo y descarga el instrumento. El ejemplo de sintetizador sinusoidal con notas nativas registra el tipo de evento, el ID de nota, el puerto, el canal, la tecla y el desplazamiento de muestra. Al desactivarse escribe un JSON por activación observada. Usa un directorio por proceso y descarta los registros con un valor distinto de cero en `omitted`. El callback copia a un búfer fijo y no escribe archivos. Deja esta opción de compilación desactivada para el uso habitual.

En una captura sin conexión en Windows x64, las dos variantes de instancia única guardaron las notas en los fotogramas 0–4800 y 2400–7200. El host envió Note Off para el ID 0 junto con Note On para el ID 1 en el fotograma 2400 y Note Off para el ID 1 en el 4800. Los cuatro eventos usaron el canal 0 incluso cuando el archivo guardó los canales 0 y 1. Cada instancia del control separado recibió una duración de 4800 fotogramas. Los tres PCM reabiertos coincidieron exactamente con las exportaciones de la compilación sin registro.

En una prueba aparte con MIDI importado, el Poly Pressure guardado se dirigía al canal 0 y a la tecla 69. En el fotograma 3600 el instrumento recibió CLAP Pressure con valor 32/127 para el ID 1, la segunda voz, después del Note Off del ID 0. Estos resultados cubren la ruta sin conexión de una compilación de un host independiente. El host de referencia también envió una expresión Volume específica de la prueba al ID 1 mientras sonaba el ID 2.

Proporciona un registro por instancia guardada. Mide el fotograma que corresponde al fotograma cero del WAV en el inicio de la exportación o con un marcador independiente. Alinear cada registro con su primer Note On ocultaría los inicios desplazados. El informe JSON incluye los hashes de los registros, las duraciones medidas y los diagnósticos del callback junto a los diagnósticos PCM por separado. Para la prueba de presión MIDI importada, utiliza CLAP Pressure ID 6 y el valor 32/127. La comprobación opcional de expresión verifica la entrega a la primera nota durante la superposición. Para comprobar el efecto sonoro, compara los WAV de expresión por separado.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --clap-trace track-1 192000 TRACE.json --clap-expression 3600 6 0.25196850393700787
```

Para la reproducción continua desde el fotograma cero de la canción, usa `--clap-trace track-1 transport TRACE.json` cuando el host proporciona la línea de tiempo en segundos de CLAP. El verificador convierte la posición de punto fijo a fotogramas de audio y suma el desplazamiento desde la última actualización de transporte. Esta prueba rechaza datos de posición ausentes, bucles, preroll y movimientos hacia atrás.

En Windows x64, cuatro casos de reproducción en tiempo real a 48 kHz reprodujeron los resultados de los eventos sin conexión, incluidos los errores de apagado y de destino de expresión. El reloj de transporte situó cada callback en la canción sin usar Note On como origen. La captura por proceso con WASAPI coincidió exactamente con el PCM sin conexión al alinear las formas de onda. La captura registró cero discontinuidades y errores de marca de tiempo. Las pruebas cubren la entrega de eventos y el audio capturado en una sola compilación de host. La asignación de memoria y el bloqueo en distintos hosts en tiempo real siguen sin medir.

<a id="check-saved-gates-and-addressed-note-delivery-after-reopen"></a>
#### Comprobar las duraciones guardadas y la entrega de notas direccionadas tras reabrir

Para el ejemplo A4 fijo a 48 kHz, captura las filas de notas nativas y la salida del instrumento CLAP con trazas antes y después de reabrir el mismo proyecto guardado. Cada fila CSV contiene el fotograma inicial, el final exclusivo, el canal desde cero, la altura y la velocidad. Usa las referencias WAV independiente con y sin expresión del renderizador C ABI. En el control de segundo canal, coloca la segunda nota en el canal 1 y la presión en el 0.

Activa la grabación de PCM con `OSTF_CLAP_CALLBACK_PCM=1` en ambas ejecuciones.

```sh
python examples/sdk/check-addressed-note-reopen.py PROJECT expressed.wav --plain-wave stacked.wav \
  --before BEFORE.csv BEFORE.json BEFORE.f32 --reopened REOPENED.csv REOPENED.json REOPENED.f32 \
  --second-channel 1
```

El informe comprueba por separado las duraciones guardadas, las direcciones recibidas y el PCM capturado. Al comparar la reapertura, relaciona las notas por su función en la secuencia, lo que admite nuevos ID si se conservan las relaciones de direccionamiento. Coincidir con la referencia sin expresión demuestra el resultado de las duraciones. La expresión direccionada requiere además el evento y la forma de onda correctos.

En REAPER 7.86 en Windows x64, la observación guardada en un solo canal mostró el final de la segunda nota en el fotograma 4800 en lugar del 7200. Al separar canales, ambas duraciones se conservaron y el PCM sin expresión coincidió exactamente. Ninguna captura aportó ID CLAP distintos ni presión direccionada. Las observaciones de notas, eventos y PCM de cada caso coincidieron antes y después de reabrir.

<a id="compare-an-mpe-route-for-the-same-two-notes"></a>
#### Comparar una ruta MPE para las mismas dos notas

Genere el MIDI de audición a partir del ejemplo Core intacto. Asigne las notas superpuestas a dos canales miembro MPE y aplique un factor temporal de 1200 después de convertir los ticks en fotogramas. Importe el MIDI como fuente multimedia y guárdelo junto al proyecto. Registre los eventos y el PCM antes y después de reabrir con el instrumento MPE habilitado para capturas.

```sh
python examples/sdk/check-addressed-note-mpe-route.py --write-midi intent.mid
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --native-capture NATIVE_CAPTURE --native-second-channel 1
```

El verificador compara el orden, el fotograma y el canal miembro de cada mensaje. Compara 8000 fotogramas estéreo con la referencia de la ABI de C y comprueba los bytes PCM tras reabrir. La selección exige que coincidan la entrega y el audio. La captura nativa opcional informa por separado de su rechazo. La ruta MPE se configura manualmente y la evidencia corresponde al ejemplo y receptor indicados.

En Windows x64, REAPER 7.86 entregó los siete mensajes en ambas ocasiones, incluida la presión en el canal de la primera nota en el fotograma 3600. El PCM tuvo error cero frente a la referencia y coincidió byte a byte. Al cambiar el canal de presión al de la segunda nota, el verificador devolvió `mpe-message-channel` y dejó la ruta sin seleccionar.

Para verificar en modo de solo lectura, conserve los archivos con la estructura indicada. Use el canal 1, contando desde cero, para la segunda nota del control nativo. La matriz copia los archivos verificados y vuelve a calcular la comparación al verificarse.

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  route-comparison.json
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  native/captured.rpp
  native/before-notes.csv
  native/after-notes.csv
  native/before/notes-0.json
  native/before/notes-0.f32
  native/after/notes-0.json
  native/after/notes-0.f32
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --addressed-note-route-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="measure-heap-and-io-in-the-clap-reference-callback"></a>
### Medir la memoria y la E/S en el callback de referencia CLAP

Compila Portable DSP, el host de referencia CLAP y el instrumento de notas nativas con el CRT de depuración compartido de MSVC. Exporta el plan de notas superpuestas con el ejecutor existente y pásalo al host. El control comprueba primero que detecta asignaciones, liberaciones y una lectura síncrona del módulo cargado. El comando falla si falta un control o detecta operaciones de memoria o E/S de proceso durante el callback.

```sh
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_NOTE_CLAP --export KEEP_RESULTS
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-process-check KEEP_RESULTS/stacked.txt
```

La ejecución de referencia en Windows x64 observó cinco asignaciones, cinco liberaciones y una lectura de calibración. Durante 599 llamadas a 48 kHz, todos los contadores del callback fueron cero. La prueba repite la cancelación con notas superpuestas y un evento Volume para una nota. Comprueba la salida estéreo y la repetición del PCM junto con los contadores de memoria y E/S. El alcance abarca el CRT de depuración compartido y la E/S del proceso de Windows durante el callback de referencia. Las esperas del núcleo, los hilos de un DAW independiente y otros asignadores requieren mediciones aparte.

<a id="translate-vst3-events-to-portable-dsp-voices"></a>
### Convertir eventos VST3 en voces de Portable DSP

El ejemplo autónomo VST3 acepta un bus de eventos y genera estéreo Float32 mediante el grupo de voces de Portable DSP. Note On, Note Off, Volume y Tuning usan el ID de nota VST3. Un Volume normalizado de 0.25 equivale a ganancia unitaria y 0.125 equivale a la mitad. Los ID ausentes, las direcciones en conflicto y los tipos de expresión no admitidos generan un diagnóstico y preservan el bloque de audio y el estado de las voces.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-notes -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT
cmake --build build-vst3-notes --config Release
ctest --test-dir build-vst3-notes -C Release --output-on-failure
```

La prueba directa compara notas superpuestas, expresión y apagado independiente con dos voces sinusoidales separadas a 44.1 y 48 kHz y bloques de 257 y 509 fotogramas. El rechazo y el reinicio se comprueban por separado. [Evento Note Expression de VST3](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/structSteinberg_1_1Vst_1_1NoteExpressionValueEvent.html) · [Código del ejemplo](../../../../sdk/portable-dsp/examples/vst3/note_events.hpp)

En Windows, el ejemplo también compila un instrumento VST3. Un segundo CTest descubre su fábrica, abre un componente y envía Note On, Volume, Tuning y Note Off mediante la lista de eventos VST3. Compara el PCM en los modos de proceso sin conexión y en tiempo real. El módulo tiene una entrada de eventos y una salida estéreo. El host puede descubrir Tuning en el bus cero mediante el controlador de expresión de nota. Falta medir el guardado y la reapertura de Tuning en un DAW independiente.

Tuning en VST3 aplica en semitonos 240 veces la diferencia entre el valor normalizado y 0.5. Por ejemplo, 0.55 sube una octava la nota destinataria y 0.5 restaura la afinación inicial, incluido el ajuste en cents. La voz conserva la continuidad de fase y aplica el cambio en la muestra del evento. Otra nota sostenida del mismo tono MIDI mantiene su frecuencia. El ejemplo rechaza una frecuencia igual o superior a Nyquist antes de escribir el audio. [Rangos de Note Expression en VST3](https://steinbergmedia.github.io/vst3_doc/vstinterfaces/namespaceSteinberg_1_1Vst.html)

El host VST3 de referencia también prueba un reinicio sin conexión en el fotograma 4000. Detiene y reanuda el procesamiento en el mismo componente, procesa y descarta el prefijo y compara los fotogramas 4000 a 7299 con el PCM estéreo continuo. Dos notas A4 superpuestas siguen activas al reanudar. El host descarta por separado un Note Off y un evento Volume antiguos con ID de nota 17 antes de construir la lista VST3. El instrumento detecta IDs ausentes o desconocidos. Un evento antiguo cuyo ID vuelve a ser válido puede pasar la validación del instrumento, como muestran ambos controles sin filtro. Conserve la generación del transporte en cada evento en cola hasta la entrega. El informe indica el fotograma objetivo, el ID de nota y el código de diagnóstico. La prueba cubre el ciclo de procesamiento del módulo de referencia y el audio sin conexión.

Un DAW independiente en Windows detectó el módulo como instrumento y renderizó seis configuraciones antes y después de reabrir el proyecto. Todos los PCM coincidieron con sus exportaciones originales. En las dos configuraciones de instancia única, la segunda voz terminó demasiado pronto. Dividir las voces entre instancias coincidió con la suma de las exportaciones VST3 en solitario dentro de la tolerancia. El caso de presión importada cambió el PCM. La forma de onda por sí sola no identifica el evento VST3 ni su destinatario.

<a id="observe-events-received-at-the-vst3-process-boundary"></a>
### Observar los eventos recibidos en el procesamiento VST3

Compila el módulo con `-DPORTABLE_DSP_VST3_NOTE_TRACE=ON`. Sitio `OSTF_VST3_NOTE_TRACE_DIR` a un directorio vacío existente, abre el proyecto, renderízalo y descarga el instrumento. Usa un directorio por proceso del host. El observador registra los desplazamientos de muestra, el fotograma del bloque en el proyecto cuando el host lo proporciona y el evento que causó un rechazo. Un conteo de omisiones distinto de cero invalida el registro para la comparación.

A 48 kHz el DAW independiente envió Note Off para ID 0 y Note On para ID 1 en el fotograma 2400. Ambos usaron el canal 0 incluso en el proyecto con canales separados. En el fotograma 3600, Poly Pressure llegó al ID 1, aunque la presión guardada señalaba el canal 0 y la primera nota. El instrumento anterior rechazaba el bloque con el evento no compatible. El nuevo instrumento de referencia aplica la presión dirigida como una ganancia lineal tras comprobar ID, tono y canal. La respuesta es específica de este instrumento. En la repetición se mantuvo el destino incorrecto elegido por el host, pero se aceptó el evento, cambió el PCM en el fotograma 3600 y llegó el Note Off posterior.

Compara una renderización continua del mismo proyecto guardado por cada ruta. Selecciona una traza por activación del instrumento en cada renderización. El verificador compara los fotogramas del proyecto, el orden de eventos, sus destinatarios, los valores y el rechazo de bloques. El informe conserva los hashes de las trazas y los modos de proceso declarados por VST3. El resultado compara la entrega de eventos entre rutas. Usa las pruebas de notas guardadas y PCM para juzgar la fidelidad musical.

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline OFFLINE_TRACE.json --playback PLAYBACK_TRACE.json --sample-rate 48000
```

Cuatro casos de reproducción a 48 kHz en el DAW independiente de Windows coincidieron con las trazas de exportación y con el PCM tras alinear las formas de onda. VST3 indicó el modo 0 en ambas rutas. La captura de proceso WASAPI confirmó la reproducción en tiempo real y no registró discontinuidades ni errores de marca de tiempo. También se reprodujeron el apagado temprano en una sola instancia y la presión dirigida al ID 1 en el fotograma 3600.

Un segundo DAW de Windows cargó el instrumento después de incorporar un controlador sin parámetros y un estado guardado vacío. Al reabrir el proyecto con canales separados se conservaron ambas duraciones. En un solo canal, la inspección del proyecto indicó que las dos notas terminaban en el fotograma 4800. En ambas capturas los eventos VST3 Note On, Note Off y Poly Pressure tenían el ID de nota `-1`. Sus posiciones y direcciones coincidieron tras reabrir. El instrumento rechazó los eventos y la captura previa al dispositivo no contenía sonido audible del instrumento. Las rutas ensayadas reproducen los eventos sin identidad nativa de nota.

El instrumento de referencia ofrece un modo de compatibilidad opcional por dirección. Configure la variable antes de abrir el host. Un Note On sin ID puede iniciar una voz local en una dirección libre de canal y altura. Un Note Off o Poly Pressure sin ID puede actuar sobre una única voz activa en la dirección. Un solapamiento ambiguo se diagnostica como `ambiguous_note_address` (error de bloque 11 de la traza). El bloque rechazado conserva el estado y el búfer de salida. Volume requiere ID nativo y el modo por defecto requiere ID nativo para los eventos de nota. La opción se selecciona al activar el módulo y se conserva en el entorno de prueba.

```text
OSTF_VST3_NOTE_ADDRESS_FALLBACK=1
```

En el host independiente de Windows se reprodujeron ambas notas en canales separados a 48 kHz y se aplicó al canal 0 la presión en el fotograma 3600. El error máximo frente a la referencia estéreo calculada fue 1,31e-8. El control de un solo canal informó de ambigüedad en el fotograma 2400 y no encontró una voz correspondiente para la liberación en 7200. Cada captura de 10000 fotogramas coincidió byte a byte con su reapertura. La prueba cubre el direccionamiento por canal y altura.

Use la opción de evidencia VST3 al crear la matriz para conservar las dos capturas y sus resultados. El informe distingue disponibilidad de ID nativos, el modo de canal y altura, el solapamiento en una dirección y la reapertura. Compara todo el PCM de canales separados y los primeros 1024 fotogramas del control de ambigüedad con referencias calculadas. La verificación de la matriz comprueba los hashes y repite la comparación. Los resultados corresponden a las capturas entregadas.

```text
CAPTURES/{split,same}/
    project.bin                  # Copy of the DAW's saved project
    stored-notes.txt             # startFrame endFrame channel pitch velocity
    audio.f32le                  # Stereo at 48 kHz, project frames 0 through 9999
    trace/notes-0.json
    reopen/stored-notes.txt
    reopen/audio.f32le
    reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_address_fallback.py CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-address-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

Si la grabación contiene eventos de parada o previsualización, use el final exclusivo indicado. El primer evento en el fotograma cero fija el reloj de activación. Se comprueba la coherencia de relojes dentro del intervalo y se informa de los eventos posteriores excluidos. La comparación de trazas comprueba repetibilidad. Valide la entrega musical con la comprobación de notas guardadas y direcciones.

```sh
python examples/sdk/tools-editing/check_vst3_note_trace.py --offline PLAY.json --playback REOPEN.json \
  --sample-rate 48000 --project-end-frame 10000
```

La prueba de ID nativos toma el reloj de muestras de un host CLAP y llama a un instrumento VST3 cargado aparte. Su secuencia fija asigna ID 17 y 23 a dos A4 superpuestos en el canal 0. El volumen del fotograma 3600 apunta al ID 17, y las liberaciones llegan en 4800 y 7200. En un DAW Windows x64 la traza VST3 recibió los cinco eventos y el PCM estéreo previo al dispositivo coincidió con el cálculo con un error máximo de 1,12e-8. Un nuevo proceso reabrió el proyecto y reprodujo byte a byte el PCM de 10000 fotogramas. Se verifica la ruta del adaptador. El proyecto conserva el adaptador y su salida, y la prueba entrega la secuencia directamente a VST3.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 \
  -DPORTABLE_DSP_VST3_LIVE_ID_FIXTURE=ON -DPORTABLE_DSP_VST3_NOTE_TRACE=ON \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" \
  -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Release
```

La misma compilación crea un adaptador Tuning separado llamado portable_dsp_vst3_live_tuning_fixture.clap. Envía a la nota 17 los valores normalizados 0.55, 0.45 y 0.5 en los cuadros 3600, 4200 y 4600. El segundo La4 conserva el ID 23 y su afinación inicial. En cada host se comparan los 10000 cuadros estéreo con una referencia de fase continua y se exige el mismo PCM byte a byte al reabrir.

La misma compilación incluye este adaptador para la reproducción digital en Windows `portable_dsp_vst3_device_id_fixture.clap`. Los 12 000 fotogramas de silencio inicial mantienen las notas fuera de la rampa de inicio. La prueba envía dos la4 solapados a un solo instrumento VST3 y dirige Volume únicamente al ID 17. Guarda los binarios del adaptador y del instrumento en la raíz. En las `first` y `reopen` carpetas, conserva los proyectos abiertos y guardados, la observación del anfitrión, la traza VST3 y ambas capturas WASAPI. Se comprueba que un proceso nuevo abrió el proyecto guardado exacto, que las capturas de proceso de 10 000 fotogramas son idénticas y que cada salida digital coincide con la referencia estéreo calculada al nivel medido.

Para comparar los dos DAW, sitúa esas carpetas dentro de `primary` y `peer`. Conserva los bytes originales del proyecto de cada DAW como `saved.project` y `opened.project` en cada fase. Guarda una copia de cada binario en la raíz. La verificación comprueba cuatro procesos separados y dos ejecutables distintos. Informa por separado de la igualdad de bytes y de la tolerancia teniendo en cuenta el nivel de cada extremo digital.

Para medir el procesador VST3 interno, compila ambos binarios con el CRT compartido de MSVC Debug y configura `OSTF_VST3_DEVICE_PROCESS_TRACE_DIR` con la ruta absoluta a la carpeta de trazas antes de iniciar cada anfitrión. Conserva `trace/device-process-0.json` en cada fase y ejecuta `--require-activity` con la herramienta de verificación independiente. Verifica un registro acotado del mismo proceso que las capturas WASAPI, coteja la primera y última posición de audio con QPC y compara cada llamada con la duración de su bloque. El control de memoria crea y libera un componente VST3. El control de E/S lee el módulo del instrumento antes de reproducir. Los contadores del CRT abarcan la llamada interna en el hilo observado. Los de E/S abarcan todo el proceso del anfitrión durante esa llamada y no identifican el origen de una operación ni si bloqueó.

Para probar la reanudación en vivo, deja cargado el adaptador. Reproduce desde el fotograma cero y detén el transporte después del evento Volume mientras siga sonando al menos una nota. Deja un intervalo de silencio, vuelve al inicio y reproduce la secuencia completa. En la carpeta de cada DAW, guarda los bytes del proyecto, una traza de notas continua, un informe de actividad y ambas capturas WASAPI continuas. La verificación comprueba dónde se detuvo el procesador y qué identificadores de nota seguían activos. Confirma el reinicio entre las dos secuencias de llamadas y compara la primera toma hasta después del cambio de Volume, así como los 10 000 fotogramas de la segunda, con la forma de onda calculada. El informe se limita a la llamada de reinicio medida.

```sh
python examples/sdk/check-vst3-native-id-restart.py RESTART_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-restart RESTART_BUNDLE
```

El adaptador de ID también acepta 44,1 kHz. Al activarse, convierte cada posición absoluta de la referencia de 48 kHz al fotograma más cercano y redondea los empates hacia arriba. Tras 250 ms de silencio, las notas comienzan en los fotogramas 11 025 y 13 230. Volume cambia en el fotograma 14 333 y las notas se liberan en los fotogramas 15 435 y 17 640. La ventana de comparación a 44,1 kHz abarca 9 188 fotogramas después del silencio inicial.

Para verificar la salida del instrumento antes de la mezcla del DAW y de la conversión del dispositivo, configura también `OSTF_VST3_DEVICE_PROCESS_PCM=1` y conserva `trace/device-process-0.f32le` junto con las trazas de notas y actividad. Registra el sistema de audio utilizado en la observación del anfitrión. Usa `--callback-only` al verificar el conjunto. El comprobador compara el pase completo hasta la interrupción y la ventana posterior a la reanudación, con sus tramos iniciales de silencio. Informa de la salida del procesador por separado de los resultados WASAPI.

```sh
python examples/sdk/check-vst3-native-id-restart.py CALLBACK_BUNDLE --callback-only
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-callback-restart CALLBACK_BUNDLE
```

Para preparar el salto a la posición fija, configura `OSTF_VST3_DEVICE_PREPARED_SEEK=1` antes de abrir el adaptador de referencia. Durante la activación, la prueba adelanta el estado de las voces VST3 usando hasta 128 fotogramas de memoria de trabajo por llamada y descarta ese audio. El anfitrión parte del fotograma 14 700 a 44,1 kHz o 16 000 a 48 kHz. Las dos notas la4 siguen activas y la nota 17 ya recibió Volume. En cada carpeta de frecuencia de muestreo, guarda `primary` y `peer` con capturas `continuous` y `seek` hechas desde el mismo proyecto. Conserva la traza VST3 de la activación que produjo la reproducción y la captura calibrada de la llamada de proceso. La prueba compara 5 513 fotogramas a 44,1 kHz y 6 000 a 48 kHz con la forma de onda continua, incluidas ambas liberaciones. Esta prueba opcional prepara un único punto de inicio antes de reproducir.

```sh
python examples/sdk/check-vst3-prepared-seek.py SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-prepared-seek SEEK_BUNDLE
```

Para probar cambios preparados durante la reproducción, configura `OSTF_VST3_DEVICE_LIVE_HANDOFF=1` además de las opciones de traza y PCM, y reproduce una vez desde cero a 48 kHz. La prueba solicita un salto hacia delante al fotograma de origen 16 000 y uno hacia atrás al 14 400. Un hilo prepara la instancia en espera con bloques de tamaño fijo. El DAW sigue procesando el instrumento activo hasta poder adoptar el otro en el límite de un bloque. El transporte del DAW es continuo mientras la prueba cambia su posición de origen.

Conserva el proyecto abierto y guardado, las dos trazas de notas nativas, las decisiones, el PCM de proceso y ambas capturas WASAPI en las carpetas de los dos anfitriones `primary` y `peer`. El verificador comprueba los dos períodos de espera y los dos recibos que devuelven la instancia anterior. Calcula la forma de onda esperada a partir de los puntos de cambio observados en cada anfitrión y compara por separado la salida del procesador, la captura del proceso y el extremo digital. Después del salto hacia atrás se puede comparar byte por byte el mismo intervalo de origen entre ambos anfitriones.

```sh
python examples/sdk/check-vst3-live-handoff-device.py LIVE_HANDOFF_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-live-handoff LIVE_HANDOFF_BUNDLE
```

Para probar los saltos de transporte enviados por la propia DAW, habilite `OSTF_VST3_DEVICE_HOST_SEEK=1` junto con las mismas opciones de trazado y PCM. Inicie la reproducción desde cero a 48 kHz. Durante la reproducción, mueva la posición del proyecto al fotograma 17 760 y luego al 10 128 antes de que termine la primera preparación. El hilo de referencia retrasa deliberadamente la primera preparación. La llamada de audio sigue procesando la fuente activa hasta que puede adoptar la última preparación en el límite exacto de un bloque del host. El ejemplo reserva 12 bloques de preparación, registra un reloj de salida continuo y devuelve la instancia en espera al hilo cuando una solicitud se sustituye o pierde su límite.

Guarde las observaciones de ambas DAW con la misma estructura que en el cambio programado y use `trace/host-seek-handoff.json` como registro de decisiones. La prueba de aceptación compara las dos salidas de audio y sus trazas de notas con una secuencia independiente. Informa por separado de la coincidencia de la captura de proceso y la salida digital de cada DAW. En la primera pareja de Windows, ambas salidas del instrumento coincidieron con un error máximo de 1,115e-8. Un host coincidió en las dos capturas digitales. En el otro se observaron diferencias en ambas tras el cambio de posición. La prueba abarca el instrumento de referencia a 48 kHz y los dos saltos registrados.

```sh
python examples/sdk/check-vst3-host-seek-device.py HOST_SEEK_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek HOST_SEEK_BUNDLE
```

Para localizar las diferencias de salida, repita los saltos con 256, 512 y 1024 fotogramas por llamada. Inserte el [JSFX de captura maestra](../../../../examples/sdk/tools-editing/ostf_host_seek_master.jsfx) en el canal maestro con ganancia unitaria. Conéctese a `OSTF_Host_Seek_Master` y ponga la celda cero a cero antes de iniciar la reproducción. Tras detenerla, llame al [exportador Lua](../../../../examples/sdk/tools-editing/export_host_seek_master.lua) con la ruta de salida `master-tap.f32le`. En cada captura, registre la versión del host, el modo WASAPI, la frecuencia de muestreo y el tamaño de bloque notificado en cuatro campos separados por tabulaciones en `device.tsv`. Guarde las capturas en directorios llamados `256`, `512` y `1024` junto a los dos binarios de referencia. El verificador compara la captura maestra completa con la salida de cada llamada e informa por separado de los intervalos con diferencias y los paquetes asociados para el proceso y el punto de conexión de audio.

A 256 fotogramas, la ventana de preparación de 12 bloques dura 64 ms. La referencia puede informar `seek-target-missed-boundary` y mantener activo el instrumento actual. Para ampliar la ventana de preparación, configure `OSTF_VST3_HOST_SEEK_MIN_PREPARATION_MS` antes de la activación. La referencia redondea la duración por exceso a un bloque entero y usa al menos 12 bloques. Con un mínimo de 240 ms, la misma prueba de 256 fotogramas adoptó el salto más reciente. Puede guardar una captura de recuperación en `recovery-256` junto con sus dos binarios. El verificador exige entonces un límite incumplido en la captura original y la adopción correcta en la repetición.

Enable `OSTF_VST3_HOST_SEEK_CANCEL_SUPERSEDED=1` para probar la cancelación en el hilo de trabajo con la ventana original de 12 bloques. La referencia pausa la primera preparación después de procesar 12 288 fotogramas. Entre bloques, el hilo consulta la generación más reciente. Al recibir el siguiente salto, descarta el estado parcial y reinicia el procesador en espera para el nuevo destino. Guarde la captura de cancelación y sus dos binarios en `cancel-256`. La repetición exige una primera preparación parcial que no se publica, una segunda preparación completa y su adopción en el límite exacto del host. Las dos trazas nativas de notas se comparan con los prefijos realmente preparados.

Para una prueba independiente de cancelación en la que las dos capturas digitales coincidan con la referencia, guarde la evidencia de la segunda DAW en `cancel-peer`. Esta prueba usa los mismos dos binarios que la captura de cancelación. El verificador comprueba que el segundo host y su proceso son distintos.

```sh
python examples/sdk/check-vst3-host-seek-master.py HOST_SEEK_MASTER_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-host-seek-master HOST_SEEK_MASTER_BUNDLE
```

```sh
python examples/sdk/check-vst3-native-id-device.py CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --vst3-native-id-device-playback CAPTURE_BUNDLE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

La comprobación usa las carpetas primary y peer. Cada una contiene el proyecto guardado, las trazas y el PCM originales y reabiertos y un origin.json con la compilación del host, el sistema operativo, la arquitectura, el modo de captura y los hashes del host, el adaptador y el ejecutable VST3. Ambos hosts usan el mismo adaptador y módulo VST3. La comparación informa por separado del error Float32 y de la igualdad de bytes. En Windows, la reproducción antes del dispositivo y la exportación sin conexión del segundo host difirieron como máximo en 1.51e-16. Ambos restauraron el adaptador al reabrir el proyecto. El adaptador genera los eventos Tuning. La edición y la recuperación del Tuning creado en el DAW requieren otra prueba.

```text
primary/ and peer/
  origin.json         hostBuild, os, architecture, captureMode
                      hostExecutableSha256, adapterSha256, vst3ModuleSha256
  project.bin
  audio.f32le
  trace/notes-0.json
  reopen/audio.f32le
  reopen/trace/notes-0.json
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE --tuning
python examples/sdk/tools-editing/check_vst3_native_identity.py PAIR --tuning-pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Cargue el módulo CLAP en un host a 48 kHz. Defina las dos variables antes de abrir el host y separe los directorios de las ejecuciones original y reabierta. Inicie en el fotograma cero. Use los mismos nombres de trazas y PCM que en la prueba por dirección. Pase al verificador los bytes del proyecto guardado.

```text
OSTF_VST3_REFERENCE_MODULE=ABSOLUTE_PATH_TO_TEST_VST3_MODULE
OSTF_VST3_NOTE_TRACE_DIR=TRACE_DIRECTORY
```

```sh
python examples/sdk/tools-editing/check_vst3_native_identity.py CAPTURE_DIRECTORY --project SAVED_PROJECT
```

Para la matriz, guarde la captura del adaptador nativo junto a una copia del proyecto llamado project.bin. Entréguela junto a la captura de compatibilidad por dirección. La matriz registra por separado los ID nativos verificados en el adaptador con reloj del host y la ausencia de esos ID en la ruta por dirección. La verificación repite ambas comparaciones con los archivos conservados. El caso nativo comprueba la reapertura y la forma de onda calculada, incluido el cambio de volumen de la primera nota.

```sh
python examples/sdk/check-sdk-adoption.py OUTPUT \
  --vst3-address-evidence ADDRESS_CAPTURES --vst3-native-evidence NATIVE_CAPTURE
python examples/sdk/check-sdk-adoption.py OUTPUT --verify
```

Usa una observación del proyecto guardado y una traza VST3 por instancia para verificar que la ruta mantiene la intención antes de aceptar el intercambio. La prueba compara los fotogramas exactos, canal, altura, duración y la presión o Volume opcionales de la primera nota. VST3 Volume se identifica por bus e ID. Para Poly Pressure comprueba también el canal y la altura. Dos trazas iguales en reproducción y exportación pueden fallar al compararse con el proyecto guardado.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json --vst3-trace track-1 TRACE.json --vst3-expression 3600 pressure 0.25196850393700787
```

En los cuatro casos, la ruta VST3 medida envió el primer Note On en el fotograma 1 y el proyecto indicaba el fotograma 0. Con instancias separadas, los intervalos sostenidos y el PCM pasaron la comprobación de ondas, mientras la prueba de eventos detectó el desfase exacto. En los casos con instancia única también se notificaron las diferencias de apagado, canal o destino de expresión cuando aparecieron.

<a id="save-a-score-derived-tuning-schedule"></a>
#### Guardar una secuencia Tuning derivada de la partitura

Use el adaptador portable_dsp_vst3_score_tuning_fixture.clap de la misma compilación. El comando de preparación lee el clip Core elegido con el SDK, convierte los ticks de origen con el mapa de tempo y traduce cada Pitch Bend de 14 bits dirigido a una nota a VST3 Tuning con un rango explícito. El estado guarda los ID de nota de la prueba, cuadros y valores normalizados. El adaptador adopta el estado validado al iniciar la reproducción. Los cambios recibidos durante la reproducción se aplican al reiniciar desde el cuadro cero.

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf SCORE_STATE.bin --bend-range 6
python examples/sdk/replay-vst3-score-tuning.py examples/sdk/stacked-tuning.ostf CAPTURE --bend-range 6
```

Pase los bytes generados como estado CLAP del adaptador al preparar el proyecto. Extraiga el estado tras guardar en el host y de nuevo al abrir el proyecto guardado en un proceso nuevo. Conserve en cada captura el estado, la traza de eventos VST3 y 10000 cuadros PCM estéreo Float32. El verificador comprueba el estado y el orden de los eventos con la partitura, compara el audio con la suma de voces independientes y exige PCM idéntico al reabrir.

```text
CAPTURE/
  first/state.bin
  first/trace/notes-0.json
  first/audio.f32le
  reopen/state.bin
  reopen/trace/notes-0.json
  reopen/audio.f32le
```

La prueba cubre hasta ocho notas afinadas deterministas y 128 eventos en un reloj lineal de ticks de origen a 48 kHz. Rechaza Pitch Bend para todo un canal, controles no admitidos y cambios fuera de una nota sostenida. El ejemplo pasa de 120 a 150 BPM y vuelve a la afinación inicial en el cuadro 4520. La prueba del DAW de Windows restauró el adaptador desde el estado del proyecto. Este formato de estado privado pertenece al adaptador de referencia y queda fuera del esquema OSTF y de los formatos de preset generales.

Para comparar dos hosts, guarde la misma partitura y el mismo rango receptor en la carpeta de la pareja. Copie los proyectos nativos originales y reabiertos al lado de cada estado extraído. Registre las identidades del host y del adaptador con los mismos campos de origin.json de la prueba Tuning fija. Guarde la selección de partitura y el rango receptor en capture.json. La matriz conserva las entradas y vuelve a comprobar ambos estados contra la partitura antes de comparar el PCM de los dos hosts.

```text
PAIR/
  score.ostf
  capture.json        {"trackId":"lead","clipId":"stacked","bendRangeSemitones":6}
  primary/ and peer/
    origin.json
    first/project.bin, first/state.bin, first/trace/notes-0.json, first/audio.f32le
    reopen/project.bin, reopen/state.bin, reopen/trace/notes-0.json, reopen/audio.f32le
```

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

En ambas capturas de Windows, cada proyecto reabierto reprodujo su estado y los 10000 cuadros estéreo byte a byte. La diferencia máxima entre la captura de transporte y la exportación sin conexión no superó 1.51e-16. La interfaz nativa de estado CLAP del primer host rechazó un estado mal formado y conservó el estado y el PCM anteriores. La comparación abarca un adaptador común basado en la partitura y dos rutas de persistencia. La matriz trata ambos proyectos nativos como archivos opacos.

<a id="compare-direct-clap-tuning-with-the-saved-vst3-captures"></a>
#### Comparar Tuning directo en CLAP con capturas VST3 guardadas

El host de referencia CLAP lee la misma secuencia y envía Note On, Note Off y Tuning de CLAP por ID de nota. Comprueba la igualdad byte a byte del PCM Float32 con bloques alternos de 257 y 509 cuadros, y con bloques de 113 cuadros en una segunda ejecución. También verifica ambas notificaciones direccionadas NOTE_END, incluida la liberación de 480 cuadros de cada nota. Este host ejecuta las expresiones CLAP directamente y prescinde del módulo VST3.

```sh
python examples/sdk/check-clap-score-tuning.py PAIR --native CLAP_HOST NATIVE_NOTE_CLAP --export CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-score-tuning-pair PAIR --clap-score-tuning-evidence CLAP_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

El verificador compara la salida CLAP con la partitura y las dos capturas VST3. En Windows, CLAP y la exportación sin conexión coincidieron byte a byte. La diferencia frente a la captura de transporte del otro host fue de aproximadamente 1.5e-16. El host de referencia rechazó una secuencia truncada. La prueba verifica la intención musical de la partitura y el instrumento de referencia. Grabar y guardar Tuning CLAP editado en un DAW independiente requiere otra prueba.

<a id="reopen-a-host-authored-midi-clip-and-check-clap-channel-bend"></a>
#### Reabrir un clip MIDI creado en el DAW y verificar la inflexión de canal en CLAP

Use una instalación aislada de REAPER con el módulo instrumentado `portable_dsp_sine_poly_clap` . Instale el [capturador JSFX](../../../../examples/sdk/tools-editing/ostf_clap_channel_bend_tap.jsfx) en la carpeta Effects de esa instalación. Configure WASAPI a 48 kHz y bloques de 1024 fotogramas. Inicie el [script de prueba de ReaScript](../../../../examples/sdk/tools-editing/capture_clap_channel_bend.lua) en un proyecto vacío a 120 BPM y 960 ticks MIDI por negra. `OSTF_REAPER_WORK` indica una carpeta de trabajo nueva. Configure `OSTF_CLAP_CAPTURE` para usar la carpeta `first` y configure también `OSTF_CLAP_NOTE_TRACE_DIR` para `first/trace`. Cree ambas carpetas antes de iniciar. Para la reapertura, ejecute el script en una instancia nueva con `OSTF_CLAP_REOPEN=1` y los destinos correspondientes `reopen` y `reopen/trace` . El script cierra cada instancia de prueba al terminar la captura.

```sh
python examples/sdk/tools-editing/check_clap_channel_bend.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-channel-bend-evidence CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La matriz vuelve a comprobar las posiciones guardadas, la traza CLAP y el PCM usando los archivos conservados. Registra el anfitrión y el controlador por separado de la versión del SDK utilizada en las otras comprobaciones. El proyecto guardado se conserva con su hash y la comprobación sin conexión lee las posiciones exportadas por el DAW.

En REAPER 7.86 x64, las dos notas A4 superpuestas y las tres inflexiones llegaron a la entrada CLAP en las posiciones MIDI guardadas. El anfitrión cuantizó los fotogramas solicitados 4680 y 4520, y guardó el primer fin de nota y el retorno a la afinación inicial en 4675 y 4500. El receptor aplicó su rango fijo de ±2 semitonos al canal MIDI 3, mientras el canal 2 mantuvo su afinación original. Los 10000 fotogramas estéreo Float32 capturados antes de la salida al dispositivo coincidieron byte por byte tras reabrir. El error máximo frente a la referencia matemática de dos voces fue 1.31e-8, con una tolerancia de 2e-7. La prueba cubre la inflexión de canal MIDI 1.0. La entrega de Tuning nativo de CLAP, MIDI 2.0 en ejecución y la negociación de una zona MPE requieren pruebas propias.

<a id="check-for-pitch-expression-loss-between-saving-and-playback"></a>
#### Comprobar pérdidas de expresión de afinación entre el guardado y la reproducción

Use las mismas dos notas A4 y los tres puntos de inflexión en un archivo MIDI. Importe el archivo en otro DAW, asigne por turno cada instrumento de referencia con seguimiento y guarde el proyecto. Repita la exportación de audio en una instancia nueva. La verificación comprueba ambos proyectos frente a la entrada y compara, por receptor, las trazas y el PCM antes y después de reabrir.

```sh
python examples/sdk/check-clap-bend-delivery-contrast.py --write-midi bend.mid
python examples/sdk/check-clap-bend-delivery-contrast.py CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --clap-bend-delivery-contrast CAPTURE_DIRECTORY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La matriz conserva el MIDI original, dos proyectos guardados y dos reabiertos, cuatro trazas CLAP y cuatro exportaciones WAV. El registro de capacidades distingue la conservación de datos, la pérdida en la reproducción dirigida a notas y la ausencia observada de Tuning nativo. Una comprobación aprobada indica que el resultado se reprodujo a partir de la evidencia conservada.

En Transit 0.7.6 para Windows x64 se conservaron las posiciones MIDI guardadas, los canales y los valores de inflexión. Las rutas examinadas reunieron ambos canales en el canal 1 y alteraron la secuencia de Note Off. El receptor MIDI recibió las tres inflexiones de canal. El receptor CLAP nativo recibió los ID de nota emparejados, pero ningún evento Tuning. Cada receptor produjo PCM idéntico byte por byte tras reabrir el proyecto. La prueba permite comprobar por separado la conservación de datos, la expresión y la duración efectiva de las notas.

<a id="verify-addressed-tuning-against-the-clap-transport"></a>
#### Verificar Tuning por nota con el transporte de CLAP

Use el receptor de notas nativas con seguimiento en la prueba de dos notas. Proporcione la traza CLAP sin procesar, PCM estéreo Float32 y el fotograma de activación al inicio de la captura. El verificador compara la posición del proyecto con el desplazamiento en la llamada, vincula los ID del anfitrión en Note On y verifica Tuning en semitonos y los intervalos de ambas notas. Si se aporta una captura tras reabrir el proyecto, ambas deben superar las mismas comprobaciones de eventos y PCM. El anfitrión puede asignar ID distintos después de reabrir.

```sh
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf TRACE.json AUDIO.f32le --bend-range 6 --trace-origin FRAME
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning.ostf FIRST.json FIRST.f32le --bend-range 6 --trace-origin FIRST_FRAME --reopen REOPEN.json REOPEN.f32le --reopen-origin REOPEN_FRAME
```

El anfitrión de referencia independiente aporta una traza positiva para comprobar la configuración de medición. Para verificar el editor de expresión de notas de un DAW se necesita una captura de ese DAW después de editar, guardar y reabrir su propio proyecto.

Para preparar y verificar el ejemplo con repetición finita, indique el ID del plan de interpretación. La referencia sigue el orden resuelto de las Visitas, integra el tempo escrito de cada intervalo de origen y redondea el tiempo acumulado al fotograma de audio. Cada aparición de una nota escrita tiene su propio ID nativo. La prueba admite Visitas fijas con un intervalo de origen explícito y rechaza las notas truncadas.

```sh
python examples/sdk/prepare-vst3-score-tuning.py examples/sdk/stacked-tuning-repeat.ostf SCHEDULE.bin --bend-range 6 --performance-plan repeat
CLAP_HOST NATIVE_NOTE_CLAP --sine-native-score-tuning SCHEDULE.bin > OUTPUT.json
python -c "import json,struct; pcm=json.load(open('OUTPUT.json', encoding='utf-8-sig'))['pcm']; open('AUDIO.f32le','xb').write(struct.pack('<%sf' % len(pcm), *pcm))"
python examples/sdk/check-clap-transport-tuning.py examples/sdk/stacked-tuning-repeat.ostf TRACE.json AUDIO.f32le --bend-range 6 --performance-plan repeat
```

La segunda Visita empieza en el fotograma 6600. Tuning llega a la nueva nota en los fotogramas 10200, 10800 y 11120. La referencia compara ambas particiones de bloques y mide las cuatro liberaciones. Una traza dirigida al ID anterior de la primera Visita se rechaza con el ID de la segunda Visita y el tick de interpretación en el diagnóstico.

La misma secuencia finita de Visitas se puede guardar en dos DAW como estado del adaptador de referencia. Incluya `"performancePlanId": "repeat"` en la configuración de la captura doble. La verificación sin conexión comprueba la secuencia guardada, los eventos VST3 y el PCM antes y después de reabrir cada proyecto. La comparación directa con CLAP comprueba el mismo PCM y los cuatro eventos NOTE_END frente a la pareja guardada.

```sh
python examples/sdk/replay-vst3-score-tuning.py PAIR --pair
python examples/sdk/check-clap-score-tuning.py PAIR --verify CLAP_CAPTURE
```

El ZIP de aceptación puede contener las capturas de ambos anfitriones, la comparación con CLAP directo, los scripts de verificación y la wheel de Python publicada. El empaquetador coteja la wheel con el recibo de publicación y reproduce la evidencia sin conexión antes de escribir el archivo. El README incluido indica los comandos para un entorno de Python limpio.

```sh
python tools/package_tuning_acceptance.py PAIR CLAP_CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Tuning-Acceptance.zip
```

<a id="measure-heap-and-io-in-the-vst3-reference-callback"></a>
### Medir la memoria y la E/S en el callback de referencia VST3

Activa la prueba con una instalación Debug de Portable DSP y compila el módulo VST3 y el host de referencia con el mismo CRT de depuración compartido de MSVC. La prueba requiere detectar asignaciones y liberaciones del módulo y una lectura síncrona de calibración. Comprueba el PCM en secuencias repetidas de notas superpuestas y mide solo la llamada de procesamiento VST3.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build-vst3-debug -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DVST3_SDK_ROOT=VST3_HEADERS_ROOT -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON
cmake --build build-vst3-debug --config Debug
ctest --test-dir build-vst3-debug -C Debug --output-on-failure
```

El host de referencia en Windows x64 observó cero asignaciones, liberaciones y operaciones de E/S en 1.586 llamadas. Usó 48 kHz con bloques de 257 fotogramas en modo sin conexión y 44.1 kHz con bloques de 509 fotogramas en modo de tiempo real. Los controles detectaron cinco asignaciones, cinco liberaciones y una lectura síncrona. La medición cubre el host de referencia y el CRT compartido. La planificación del dispositivo, las esperas del núcleo y otros asignadores necesitan pruebas aparte.

```sh
python examples/sdk/tools-editing/check_stacked_note_daw.py FIRST.wav SECOND.wav STACKED.wav REOPENED.wav --first-off 4800 --second-off 7200 --release 480 --saved-notes SAVED_PROJECT OBSERVATION.json
```

```json
{
  "format": "OSTF-DAWSavedStackedNotes-1",
  "hostBuild": "Receiver version, OS and architecture",
  "projectIdentity": {"sha256": "PROJECT_SHA256", "byteLength": 10000},
  "sampleRateHz": 48000,
  "exports": {
    "stacked": {"sha256": "STACKED_SHA256", "byteLength": 192116},
    "reopened": {"sha256": "REOPENED_SHA256", "byteLength": 192116}
  },
  "notes": [
    {"pitch": 69, "channel": 0, "startFrame": 0, "endFrame": 4800, "instanceId": "voice", "noteId": "a"},
    {"pitch": 69, "channel": 1, "startFrame": 2400, "endFrame": 7200, "instanceId": "voice", "noteId": "b"}
  ]
}
```

El anfitrión de Windows x64 terminó ambas voces al soltar la primera nota, incluso en canales MIDI distintos. El proyecto reabierto y la captura WASAPI del proceso reprodujeron exactamente la misma terminación prematura. El control con instancias separadas pasó con un error absoluto máximo de 7,46 × 10⁻⁹ y muestras idénticas tras reabrir. Se guardó un preajuste nativo con ganancia 0,5, se cambió a 0,75 y se recuperó el preajuste. Los bytes de estado y la forma de onda tras reabrir coincidieron con los guardados. Sigue pendiente demostrar que un anfitrión independiente conserva la identidad de nota en una sola instancia.

Envía el evento nativo CLAP Volume solo a la primera nota en el fotograma 3600, con una relación lineal de 32 dividido por 127. El instrumento de prueba lo aplica de inmediato y lo mantiene durante la relajación. Exporta la expresión antes de guardar y después de volver a abrir el proyecto. El comprobador compara cada exportación con las dos tomas individuales y escala solo la primera a partir del fotograma indicado. Detecta eventos perdidos y cambios aplicados a ambas voces o a la nota incorrecta. Cada aplicación decide cómo convertir la presión de la partitura en ganancia para un instrumento concreto.

```sh
python examples/sdk/tools-editing/render_stacked_note_reference.py DSP_LIBRARY REFERENCE
python examples/sdk/tools-editing/check_stacked_note_daw.py REFERENCE/first.wav REFERENCE/second.wav REFERENCE/stacked.wav REFERENCE/stacked-block509.wav --first-off 4800 --second-off 7200 --release 480 --expression-wavs REFERENCE/expressed.wav REFERENCE/expressed-block509.wav --expression-frame 3600 --expression-ratio 0.25196850393700787
```

El generador usa la ABI de C existente con bloques de 257 y 509 fotogramas. En Windows, ambas exportaciones con expresión fueron idénticas muestra a muestra y coincidieron con la ganancia esperada dentro de 7,46 × 10⁻⁹. Estos WAV sirven de referencia para la comparación sin conexión. El guardado y la reapertura en un DAW se verifican por separado. [Generador de WAV de referencia](../../../../examples/sdk/tools-editing/render_stacked_note_reference.py)

<a id="replay-auv3-gain-automation-at-a-tempo-boundary"></a>
### Verificar la automatización de ganancia AUv3 en un cambio de tempo

La prueba AUv3 fuera de línea guarda el OSTFP, la identidad de la sonda y el PCM mono Float32 a 48 kHz de dos procesos nuevos. Al reabrir lee los puntos de ganancia de Score y de la pista de Production. Los cambios ocurren en los fotogramas 256, 511, 512 y 768, en dos bloques de 512. Se comprueban las dos salidas, incluida la segunda instancia, y la lectura de ganancia después de cada bloque. El control retiene la ganancia anterior una muestra más y debe fallar en el fotograma 512. Se usa el módulo AUv3 de ganancia de referencia.

```sh
xcrun clang++ -std=c++17 -fobjc-arc -Wall -Wextra -Werror examples/sdk/tools-editing/au_parameter_tree_probe.mm -framework AudioToolbox -framework AVFoundation -framework Foundation -o AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE --capture --probe AU_PROBE
python examples/sdk/tools-editing/check_au_timed_evidence.py AU_EVIDENCE
```

La captura requiere macOS. El último comando verifica la evidencia guardada sin cargar el módulo y se puede ejecutar en otros sistemas con el SDK. Para comprobar también la identidad de la sonda, pase el binario compilado mediante su opción.

<a id="check-an-independent-hosts-sidechain-export"></a>
### Comprobar la exportación de cadena lateral de un anfitrión independiente

El ejemplo genera WAV Float32 para la señal principal estéreo y el detector mono. El OSTFP identifica el grafo y la matriz unitaria que duplica el detector en los dos canales enlazados del compresor. Importe ambos WAV desde la trama cero, conserve las muestras incluso cuando el detector supere la unidad y aplique los ajustes del grafo guardado. Exporte exactamente 257 tramas estéreo, guarde y vuelva a abrir el proyecto, exporte de nuevo y realice una tercera exportación con el detector en silencio, manteniendo la ruta y el compresor activos. Use Float32 o PCM24 empaquetado.

```sh
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave prepare
python examples/sdk/tools-editing/check_prepared_sidechain_host.py artifacts/native-preflight/native-preflight.ostfp DSP_LIBRARY artifacts/sidechain-wave compare ACTIVE.wav REOPENED.wav SILENT_DETECTOR.wav HOST_PROJECT "Host version, OS and architecture"
```

El verificador reconstruye el material a partir del grafo vinculado y comprueba la frecuencia de muestreo y el número exacto de tramas. Informa del error máximo y de la primera diferencia superior a 2⁻²² en cada exportación. Calcula el hash del proyecto aportado. El operador declara la identidad del anfitrión y las condiciones de captura. Es un ejemplo de aceptación de PCM fuera de línea que usa las interfaces existentes del SDK y de la ABI de C.

Cada captura inválida o discrepancia de PCM incluye un código de diagnóstico, el tipo de captura, un JSON Pointer y la causa. Un problema en una captura conserva los resultados de las demás.

<a id="native-processor-acceptance"></a>
### Aceptación del procesador nativo

Compila la biblioteca compartida con `PORTABLE_DSP_BUILD_C_API=ON` y pasa su ruta al script. Antes de preparar el flujo, comprueba la ABI 1 y las capacidades declaradas de ganancia, retardo y biquad. Usa las funciones C y los ejemplos Python existentes, así que también funciona con binarios anteriores de la ABI 1 que declaren esas capacidades. [Script de reproducción nativa](../../../../sdk/portable-dsp/examples/c-api/check_adoption_native.py)

```sh
python sdk/portable-dsp/examples/c-api/check_adoption_native.py PATH_TO_SHARED_LIBRARY examples/sdk/adoption-vectors.json
```

A 44,1 y 48 kHz, el script compara byte a byte la salida Float32 con bloques completos, irregulares y de un solo fotograma. El material identifica los dos ceros negativos que produce la inversión de ganancia nativa. La prueba se repite tras reiniciar y comprueba que rechazar un bloque demasiado grande conserva el búfer y la salida posterior. El retardo usa un número fijo de fotogramas y el biquad usa coeficientes fijos. El informe registra el resumen criptográfico de la biblioteca y el entorno. Esta prueba comprueba el PCM en el límite del procesador nativo. Los ejemplos anteriores comprueban la validación de OSTFP y los metadatos de latencia.

Una verificación independiente de WASAPI calcula dos presupuestos a partir de las observaciones QPC. Compara el tiempo de DSP con la duración de las tramas entregadas a la frecuencia del cliente. Para estimar el margen de la cola, resta de la duración del audio en cola el tiempo transcurrido desde que comienza la consulta de relleno hasta la entrega del búfer. Informa por separado de la cola vacía y de los avisos de cola sin exceso de DSP. El PCM se verifica antes de enviarlo como silencio. Las interrupciones del dispositivo y la continuidad audible requieren pruebas aparte.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL OBSERVATION_JSON
```

Para comparar los tiempos y la continuidad PCM de una misma ejecución, capture el marcador estéreo a 48 kHz y vuelva a comprobar su informe con el archivo Float32 capturado. Repita en otra carpeta con el control de bloqueo. La prueba normal comprueba los 96 000 fotogramas del marcador y ambos márgenes. El control comprueba que un bloqueo deliberado del envío produce una diferencia cerca del bloque afectado y registra las muestras del reloj de hardware que rodean esa diferencia. La captura en bucle mide la mezcla de Windows del proceso de prueba. La salida física requiere otra captura.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL MARKER_DIR --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONTROL_DIR --sample-rate 48000 --observe-device-clock --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL MARKER_DIR/report.json --marker-pcm MARKER_DIR/capture.f32le
python sdk/portable-dsp/examples/c-api/check_wasapi_deadlines.py WASAPI_EXE DSP_DLL CONTROL_DIR/report.json --marker-pcm CONTROL_DIR/capture.f32le
```

El archivo de aceptación opcional incluye ambas capturas, la sonda y la DLL de Windows usadas para medir, y los comandos de reproducción en Python. La verificación lee los binarios para comprobar sus hashes y puede ejecutarse en otro sistema operativo sin abrir un dispositivo de audio. El empaquetador rechaza las capturas facilitadas en orden inverso.

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR MARKER_DIR CONTROL_DIR
```

Para el compresor con cadena lateral mono, use el mismo grafo de prueba en ambas capturas. La señal principal es una secuencia de pulsos estéreo. El detector repite un ciclo de 127 fotogramas y reduce a la mitad la amplitud de los pulsos en los fotogramas 37 a 90 de cada ciclo. La referencia de Python comprueba la posición y la amplitud de cada pulso, incluidos aquellos cuya amplitud debe mantenerse. Use los comandos anteriores de temporización y empaquetado con las dos carpetas de captura de la cadena lateral.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL SIDECHAIN_CONTROL_DIR --fixture mono-sidechain-compressor --sample-rate 48000 --observe-device-clock --stall-control
```

Si la conversión de frecuencia en modo compartido cambia las muestras capturadas, la comparación exacta conserva las observaciones, la captura y la primera diferencia como evidencia de rechazo. La reproducción compara la diferencia indicada con la captura original. La entrada opcional de discrepancia incluye esta evidencia junto con la prueba normal y el control de bloqueo verificados para el mismo grafo.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_EXE DSP_DLL CONVERTED_DIR --verify-mismatch
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --wasapi-marker-evidence BINARIES_DIR SIDECHAIN_DIR SIDECHAIN_CONTROL_DIR --wasapi-mismatch-evidence CONVERTED_DIR
```

En Windows, la prueba de la C ABI instalada comparó 16 llamadas de una cadena de ganancia, biquad y retardo con una referencia PCM estéreo independiente. A 48 y 96 kHz, ambas particiones cruzaron la rampa de ganancia y conservaron la cola del filtro. El CRT de depuración compartido y calibrado registró cero asignaciones y liberaciones. Los contadores de E/S del proceso no aumentaron durante las llamadas. El recuento corresponde al proceso de prueba autónomo. Otros asignadores, las esperas de hilos y la planificación del DAW quedan fuera de esta medición.

Una prueba de cadenas de espera de Windows muestreó el hilo que llama mientras la misma cadena de la C ABI instalada procesaba 32 768 bloques consecutivos por ejecución. En las cinco repeticiones se detectaron el mutex de control y su propietario. Las 115 observaciones activas no mostraron esperas ni estados desconocidos, y el PCM final coincidió con la referencia en todas las ejecuciones. El observador muestrea las cadenas de espera compatibles con Windows. Los resultados cubren los instantes observados, y los plazos del dispositivo y las esperas breves o no compatibles necesitan pruebas aparte.

El ZIP de aceptación permite volver a comprobar esta captura de Windows a partir de las líneas de observación. La preparación comprueba el registro original de CTest, el control con espera insertada y la DLL mediante sus hashes. Conserva las observaciones sin rutas de la máquina e identifica la DLL. La reproducción reconstruye los recuentos, la calibración y el rechazo sin ejecutar el observador de Windows.

```sh
python examples/sdk/check_portable_dsp_wait_chain.py stage STAGED MEASUREMENT_JSON REPEAT_LOG CONTROL_LOG PORTABLE_DSP_C_DLL
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --dsp-wait-chain-evidence STAGED
```

Añadir `--sidechain` para exigir la entrada lateral intercalada del compresor. Con un umbral de 0 dB y una relación de 2, un detector mono de amplitud 4 reduce a la mitad la señal estéreo principal. El script compara las dos particiones y rechaza el uso del mismo búfer para el detector y la señal principal antes de procesar la entrada válida. [Contrato de puertos y parámetros del compresor](../sdk/portable-dsp/README.md#c-abi-compressor-sidechain)

Compila con `PORTABLE_DSP_BUILD_TESTS=ON` para ejecutar la prueba de memoria dinámica del procesador preparado. El contador cubre la carga de prueba en el proceso C++. La verificación en tiempo real también requiere observar los tiempos de las llamadas, la E/S y la reproducción sostenida en el host.

```sh
ctest --test-dir BUILD_DIRECTORY -C Release -R "^portable_dsp_prepared_heap$" --output-on-failure
```

Usa el adaptador CLAP de referencia para guardar un OSTFP y reabrirlo en otro proceso. Su comprobante verifica los ajustes restaurados, el enrutamiento y el PCM. La medición registra las llamadas que exceden el período del bloque. Informa ese recuento por separado de la coincidencia PCM y registra la frecuencia, el tamaño del bloque y la compilación del host. [Procedimientos CLAP de guardado, reapertura y medición](../sdk/portable-dsp/README.md#clap-sidechain-compressor)

A 48 kHz, el anfitrión CLAP de referencia en Windows x64 comprobó la coincidencia exacta de Float32 con el DSP directo en 20 000 llamadas medidas por ruta y tamaño de bloque. Con bloques de 64 cuadros, 4 llamadas de CLAP y 6 directas superaron el periodo. Con bloques de 1024 cuadros no hubo excesos en esta ejecución. La prueba usó el hilo que invoca el procesamiento, sin dispositivo de audio.

<a id="observe-a-windows-audio-endpoint"></a>
### Observar un dispositivo de salida de audio de Windows

Compile el ejemplo opcional de WASAPI con MSVC y el SDK de Windows, usando la ABI C instalada de Portable DSP. Antes de iniciar el flujo, la prueba prepara la ganancia, un filtro de promedio de dos coeficientes y un retardo de tres cuadros. Comprueba las muestras de cada búfer y lo envía como silencio, por lo que el tono de prueba es inaudible.

El ejemplo CLAP ejecuta el mismo grafo fijo con puertos estéreo Float32. Cada canal aplica una ganancia de 0,5, un promedio de dos coeficientes y un retardo de tres cuadros. Un impulso de 0,5 produce 0,125 en los cuadros 3 y 4. El efecto declara una cola de cuatro cuadros y el desplazamiento de tres cuadros forma parte de la señal. El reinicio limpia el historial del filtro y el retardo. La activación reserva búferes de hasta 65 536 cuadros. El ejemplo carece de parámetros ajustables y de dependencias del formato de proyecto.

Tras configurar la [compilación del ejemplo CLAP](../sdk/portable-dsp/README.md#build-the-optional-clap-gain-effect), compila y prueba el grafo. El anfitrión de referencia comprueba el mismo impulso a 44,1 y 48 kHz en un bloque completo y en bloques divididos in situ. Si se configuró el validador independiente, la misma selección de CTest también lo ejecuta.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_basic_graph_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Release -R portable_dsp_clap_basic_graph --output-on-failure
```

En el DAW receptor, inserta el módulo en una pista estéreo y compara el impulso antes y después de aplicar el efecto, a la misma frecuencia y posición. Usa una captura del proceso de audio del DAW receptor para comprobar el PCM de reproducción. Registra por separado la duración de la llamada, la asignación y la E/S bloqueante. [Código del grafo CLAP](../../../../sdk/portable-dsp/examples/clap/basic_graph_plugin.cpp)

Al verificar una nueva pareja de hosts con la política sin actividad en callbacks, el rechazo incluye la ubicación de la primera ventana observada y sus contadores registrados. Los contadores de E/S del proceso sitúan la actividad en el tiempo. No identifican el hilo que la causó.

<a id="measure-the-clap-callback-on-a-windows-endpoint"></a>
### Medir la llamada CLAP en un dispositivo de salida de Windows

Activa las opciones del ejemplo WASAPI y usa las mismas cabeceras de CLAP en ambas compilaciones. El anfitrión de referencia abre una salida estéreo y envía silencio mientras comprueba el PCM calculado. Mide solo el intervalo de la llamada de procesamiento CLAP. La preparación de búferes, la copia de la salida y el envío a WASAPI se miden por separado.

```sh
cmake -S sdk/portable-dsp/examples/c-api -B WASAPI_BUILD -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON -DPORTABLE_DSP_WASAPI_CLAP=ON -DCLAP_INCLUDE_DIR=CLAP_HEADERS
cmake --build WASAPI_BUILD --config Release --target portable_dsp_c_wasapi
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --fixture clap-gain-filter-delay --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE GRAPH_CLAP REPORT.json --verify
```

Para observar el montón, compila la biblioteca DSP, el módulo CLAP y la sonda WASAPI con el CRT de depuración compartido de MSVC. El control detecta asignaciones y liberaciones al activar y desactivar el módulo. El control de E/S lee un byte del módulo antes de iniciar la transmisión. Los contadores de E/S de Windows registran la actividad del proceso durante las llamadas de audio. Atribuir esperas a un hilo requiere otra traza.

<a id="measure-the-clap-sidechain-with-the-same-endpoint-probe"></a>
#### Medir la cadena lateral CLAP con la misma sonda del dispositivo

Carga el compresor de demostración con un puerto de programa estéreo y un puerto detector mono independiente. El anfitrión envía ráfagas y silencio al detector y comprueba que su señal se conserva. Mide la llamada CLAP y luego compara las muestras estéreo con el compresor C ABI instalado, usando los mismos valores de umbral, relación y liberación. El comprobante identifica por hash la sonda, el módulo CLAP y la biblioteca C ABI de referencia.

```sh
WASAPI_EXE --clap-sidechain SIDECHAIN_CLAP --self-test
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --fixture clap-mono-sidechain-compressor --reference-library DSP_DLL --sample-rate 48000 --blocks 300 --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py WASAPI_EXE SIDECHAIN_CLAP REPORT.json --reference-library DSP_DLL --verify
```

```sh
cmake -S sdk/portable-dsp/examples/c-api -B wasapi-build -DCMAKE_PREFIX_PATH=DSP_INSTALL_PREFIX -DPORTABLE_DSP_BUILD_WASAPI_EXAMPLE=ON
cmake --build wasapi-build --config Release --target portable_dsp_c_wasapi
ctest --test-dir wasapi-build -C Release -R portable_dsp_c_wasapi_samples --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --blocks 3000
```

El modo de cadena lateral ejecuta un compresor enlazado. Su detector mono independiente repite un patrón de 127 cuadros, con un nivel alto entre los cuadros 37 y 90. El umbral es 0 dBFS y la relación es 2:1, con ataque y liberación instantáneos. El nivel alto reduce a la mitad la amplitud de todos los canales del programa. Antes de cada envío silencioso, la prueba comprueba la salida y el detector de solo lectura. Ejecute las dos pruebas sin dispositivo con el patrón siguiente.

```sh
ctest --test-dir wasapi-build -C Release -R 'portable_dsp_c_wasapi_.*samples' --output-on-failure
wasapi-build/Release/portable_dsp_c_wasapi.exe --sidechain --blocks 3000
```

El informe JSON guarda la frecuencia y el tamaño del búfer del dispositivo, sus tiempos declarados, el avance del reloj de audio, los cuadros enviados, el mayor intervalo entre eventos y los tiempos de procesamiento. Un relleno de cero es una observación de la cola. El temporizador abarca la preparación de muestras y las llamadas DSP. Al compartir evidencias, registre por separado el dispositivo y su controlador. La prueba de muestras se ejecuta sin dispositivo. Si falta el dispositivo o no se admite el formato de mezcla, el resultado indica que no se ejecutó.

[Código de la prueba WASAPI](../../../../sdk/portable-dsp/examples/c-api/wasapi.cpp)

<a id="bind-clap-endpoint-observations-to-a-saved-graph"></a>
#### Vincular observaciones de CLAP a un grafo guardado

Proporcione la sonda, el módulo CLAP y la biblioteca de referencia C ABI usados en la observación del punto de conexión. La comprobación previa verifica las identidades de los tres binarios, el procesador, la frecuencia del cliente y el número de canales. Un resultado válido se aplica al punto de conexión de referencia y deja pendiente la validación del host independiente.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --graph-id GRAPH_ID --processor mono-sidechain-compressor --library DSP_DLL --client-rate 48000 --endpoint-probe PROBE --endpoint-report CLAP_REPORT.json --endpoint-clap-module SIDECHAIN_CLAP --require-rate-preserving-endpoint --require-reference-callback
```

<a id="verify-the-loaded-wasapi-library-and-endpoint-observation"></a>
### Verificar la biblioteca WASAPI cargada y la observación del dispositivo

Antes de abrir el dispositivo, la sonda de Windows comprueba la ruta de la DLL cargada, su ABI y las capacidades necesarias para el caso. El verificador registra las identidades del ejecutable y la DLL e indica si algún bloque DSP excedió su propia duración de audio.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --fixture mono-sidechain-compressor
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --verify
```

La verificación recalcula los resúmenes de los binarios y vuelve a evaluar los tiempos guardados. La sonda comprueba el PCM preparado y envía silencio al dispositivo. La calificación en tiempo real aún requiere comprobar las asignaciones, la E/S bloqueante y un host independiente.

Compile la DLL y el ejemplo WASAPI con el CRT dinámico de depuración de MSVC para usar la observación opcional de memoria. La sonda comprueba primero que puede observar una asignación y liberación de la DLL al preparar y destruir un retardo. Después registra asignaciones, reasignaciones y liberaciones durante el DSP en el hilo de renderizado. Los recuentos corresponden a esta ruta del CRT de depuración.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_DLL heap-observation.json --fixture mono-sidechain-compressor --observe-heap
```

<a id="measure-render-submission-separately-from-dsp"></a>
#### Medir la entrega del búfer por separado del DSP

Con el trazado QPC activado, la sonda registra la reactivación, el inicio de la consulta de cola, el fin de la entrega y las muestras en cola de cada bloque. El verificador calcula el percentil 99 y el máximo desde la reactivación hasta la entrega. Cuenta las colas vacías por separado de los casos en que la entrega excedió la duración restante estimada de una cola no vacía.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --sample-rate 48000 --blocks 6000 --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --verify
```

La estimación de cola incluye el trabajo del host, como verificar las muestras y entregar el búfer a WASAPI. La ventana DSP más corta sigue disponible para analizar el procesador. La estimación no identifica interrupciones del dispositivo ni garantiza tiempo real. [Semántica de la cola WASAPI](https://learn.microsoft.com/en-us/windows/win32/coreaudio/rendering-a-stream)

<a id="match-render-warnings-to-windows-audio-engine-events"></a>
#### Correlacionar avisos de entrega con eventos del motor de audio de Windows

Registre el proveedor Microsoft-Windows-Audio durante la misma prueba silenciosa. Use una sesión nueva y archivos nuevos. La consola requiere permiso para iniciar el trazado.

```powershell
$session = 'OSTF-WasapiAudioCheck'
logman create trace $session -p Microsoft-Windows-Audio 0x0600000000000000 0x5 -ct perf -o engine.etl -ets
if ($LASTEXITCODE -ne 0) { throw 'Trace did not start' }
try {
  python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL submission.json --blocks 1800 --trace-windows
  if ($LASTEXITCODE -ne 0) { throw 'Endpoint check failed' }
} finally {
  logman stop $session -ets
}
tracerpt engine.etl -o engine.xml -of XML -rts
tracerpt engine.etl -summary engine-summary.txt
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL submission.json engine.xml engine-summary.txt correlation.json
```

El verificador asocia el proceso de la sonda con un solo objeto del motor de audio mediante notificaciones al cliente. Comprueba el reloj QPC sin convertir, las pérdidas y los recuentos de eventos seleccionados en las dos exportaciones de tracerpt. Asocia los eventos de interrupción y descarte del mismo objeto a los intervalos de entrega. Puede haber un aviso de cola sin evento asociado. La continuidad audible sigue sin verificarse. [Opciones de tracerpt](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tracerpt)

<a id="compare-the-process-loopback-waveform"></a>
#### Comparar la forma de onda de bucle del proceso

Esta prueba opcional de Windows emite un marcador suave de dos segundos mediante ganancia, filtro y retardo. El bucle de proceso de Windows captura solo la sonda. Use una salida compartida estéreo de 48 kHz. Se compara cada canal muestra a muestra, incluido un breve silencio antes y después.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-capture --verify
```

El informe conserva los recuentos de muestras, los indicadores de discontinuidad y marca temporal, el tiempo de entrega y los hashes binarios. La observación corresponde a la mezcla capturada del proceso. La salida física y las devoluciones de llamada de una DAW requieren mediciones separadas. La sonda habitual sigue enviando silencio. [Captura de bucle de aplicación de Windows](https://learn.microsoft.com/en-us/samples/microsoft/windows-classic-samples/applicationloopbackaudio-sample/)

<a id="compare-an-intentional-buffer-stall-with-captured-samples"></a>
#### Comparar un retraso deliberado con las muestras capturadas

Para probar el detector, ejecute la prueba del marcador con `--stall-control` en un directorio nuevo. Pausa una vez la entrega en el bloque 80 y continúa leyendo el bucle. La prueba exige una cola vacía y que la primera diferencia PCM esté cerca del límite previsto. Si aparece antes, se rechaza. Es un fallo de prueba deliberado.

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --stall-control
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stall-capture --verify
```

Para comparar la misma ejecución, capture el trazado de audio de Windows durante la prueba del marcador con el procedimiento anterior. Pase el informe y el archivo Float32 al verificador del motor. Incluye los objetos de reproducción y captura vinculados al proceso e informa los eventos seleccionados aparte de la comparación PCM.

```powershell
python sdk/portable-dsp/examples/c-api/check_wasapi_engine_trace.py PROBE DLL stall-capture/report.json engine.xml engine-summary.txt correlation.json --marker-pcm stall-capture/capture.f32le
```

<a id="observe-hardware-position-and-loopback-pcm-in-one-run"></a>
#### Observar la posición del hardware y el PCM de loopback en la misma ejecución

La observación opcional registra un resultado del reloj del dispositivo WASAPI por cada ventana de envío. Consulta la posición antes de leer la ocupación del búfer y fuera del intervalo medido de DSP. Guarda el fotograma del hardware, la marca QPC en unidades de 100 ns y el resultado de la llamada. El verificador comprueba el orden y contrasta la marca temporal con la ventana de envío en el mismo reloj QPC. Cuenta las consultas fallidas y las excluye de la serie de posiciones. El informe presenta por separado las posiciones, el tiempo de la cola y el PCM del loopback de proceso. [Referencia de Microsoft sobre la posición del dispositivo](https://learn.microsoft.com/en-us/windows/win32/api/audioclient/nf-audioclient-iaudioclock2-getdeviceposition)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --trace-windows --observe-device-clock --sample-rate 48000
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL position.json --verify
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL marker-clock --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py PROBE DLL stalled-clock --observe-device-clock --stall-control
```

A 48 kHz en Windows x64, la prueba de marcador obtuvo 250 lecturas válidas de la posición del hardware y un PCM exacto en los 96 000 fotogramas y los márgenes de silencio del loopback de proceso. La pausa deliberada de envío también obtuvo 250 lecturas válidas y la posición del hardware avanzó durante la pausa. El PCM difirió a partir del fotograma 33 123 del marcador pese a que no se notificaron discontinuidades ni errores de marcas de tiempo en los paquetes. La posición describe el reloj del dispositivo. Las muestras de la salida física requieren una medición independiente.

Con la misma opción, la sonda también registra la posición en el PCM copiado, la longitud, las marcas y la hora QPC de cada paquete de loopback. El verificador estima la hora QPC del primer pulso o de la primera muestra distinta en el control de pausa usando su posición dentro del paquete. Presenta las posiciones de hardware medidas más cercanas antes y después. Si falta una observación en un lado, indica un valor nulo. Las posiciones delimitan la estimación en el tiempo. La muestra sigue midiéndose en el loopback de proceso.

En el control de pausa de envío a 48 kHz, la hora QPC estimada de la primera muestra diferente cayó dentro de la pausa registrada. Las observaciones de hardware más cercanas antes y después fueron los fotogramas 37 920 y 41 760 del dispositivo. El paquete de la muestra diferente no tenía marcas de discontinuidad ni de error de tiempo. Repetir con el informe guardado reprodujo el resultado. Se rechazaron los registros con huecos o filas de paquetes omitidas.

<a id="repeat-the-endpoint-check-at-different-client-sample-rates"></a>
#### Repetir la prueba con distintas frecuencias del cliente

El host de referencia admite frecuencias de cliente de 44100, 48000 y 96000 Hz. Registra la frecuencia del cliente, la de mezcla del motor y los tamaños mínimo y máximo de los bloques DSP. Cuando las frecuencias difieren, WASAPI convierte el flujo del cliente al formato compartido. El comprobador compara el PCM preparado antes de la conversión y mide cada llamada DSP frente a la duración de su bloque real. [Indicadores de flujo de WASAPI](https://learn.microsoft.com/en-us/windows/win32/coreaudio/audclnt-streamflags-xxx-constants)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL client-44100.json --sample-rate 44100
```

<a id="observe-io-in-the-dsp-processing-window"></a>
#### Observar E/S durante el procesamiento DSP

La prueba opcional toma los contadores de E/S del proceso de Windows antes y después de cada intervalo DSP. Una lectura síncrona de la DLL cargada antes de iniciar el dispositivo verifica que los contadores detectan lecturas. El informe separa lecturas, escrituras y otras operaciones. Los contadores abarcan todo el proceso, por lo que un incremento no identifica el hilo ni diferencia la E/S síncrona de la asíncrona. [Contadores de E/S de procesos de Windows](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-io_counters)

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL io-observation.json --fixture mono-sidechain-compressor --observe-io
```

<a id="match-dsp-windows-to-an-external-windows-trace"></a>
#### Cruzar los intervalos de DSP con una traza externa de Windows

Activa las dos opciones de observación para registrar los intervalos QPC del hilo de audio y, antes de iniciar el flujo, una espera y una lectura síncrona conocidas. Un recolector independiente debe normalizar la traza al mismo reloj QPC y proporcionar los límites de captura, el número de eventos perdidos y los intervalos por hilo. El comprobador verifica el ejecutable y la DLL, exige ambos controles positivos y cuenta los tramos que se solapan con los intervalos semiabiertos del DSP. Un recuento de cero solo describe la traza entregada. La captura y decodificación de ETW se hacen por separado.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py PROBE DLL observation.json --observe-io --trace-windows
python sdk/portable-dsp/examples/c-api/check_wasapi_trace.py PROBE DLL observation.json trace.json
```

```text
format = "OSTF-Windows-QPC-Spans-1"
clock = "windows-qpc"
frequencyHz, startQpc, endQpc, lostEvents
events[] = {kind: "wait" | "file-io", processId, threadId, startQpc, endQpc}
```

Antes de usar una traza real, ejecuta la prueba de aceptación siguiente, que no requiere un dispositivo. Comprueba la detección de esperas y E/S de archivos, el contacto en el límite, otros hilos, la ausencia de controles, eventos perdidos y cambios en los binarios. El comprobador informa los intervalos de DSP que quedan por debajo de la resolución como `unresolvedDspWindows` y rechaza una captura sin intervalos medibles.

```sh
python -B sdk/portable-dsp/examples/c-api/test_wasapi_trace.py
```

<a id="retain-independent-clap-validation-with-sidechain-replay"></a>
### Conservar la validación independiente de CLAP junto a la reproducción de la cadena lateral

Use la versión fijada de clap-validator para registrar el ciclo de vida del mismo módulo que se usa en la reproducción de la cadena lateral OSTFP. Comprueba el descriptor, el audio con varios tamaños de bloque y frecuencias, el reinicio y la reactivación, los eventos de parámetros y la restauración del estado. Las pruebas obligatorias deben aprobarse. El acta conserva los resúmenes del validador y del módulo, los resultados originales y los motivos de las omisiones.

```sh
python examples/sdk/tools-editing/verify_clap_sidechain_distribution.py CLAP_HOST SIDECHAIN_MODULE artifacts/sidechain-evidence --host-build HOST_BUILD --validator CLAP_VALIDATOR
python examples/sdk/tools-editing/clap_validator_evidence.py CLAP_VALIDATOR artifacts/sidechain-evidence/sidechain-replay/reference-binaries/module artifacts/sidechain-evidence/independent-clap-validator --verify
```

La reproducción de referencia comprueba la ruta del detector y compara PCM después de guardar y volver a abrir el OSTFP. El validador independiente comprueba el ciclo de vida del módulo y su estado nativo. Registre estas observaciones por separado de las capturas en un DAW de producción y de los tiempos del dispositivo de audio.

En x86-64, el adaptador de cadena lateral trata como cero los operandos subnormales y los resultados por subdesbordamiento durante el procesamiento DSP. Con la puesta a cero desactivada en el host, la prueba comprueba 16 bloques consecutivos. Verifica una salida de ceros, que los bytes de las entradas principal y detectora se conserven y que se restaure el modo de coma flotante del host. Una muestra no finita del detector cerca del final del bloque debe dejar intactas ambas salidas y restaurar el modo del host.

El validador independiente mide un intervalo mayor que incluye la preparación del hilo de audio, la generación de las entradas y el procesamiento. El resultado de tiempo sigue siendo una comprobación obligatoria. Ante una advertencia o una salida con error, el CI de Windows conserva el JSON y stderr para el diagnóstico. El recibo de aprobación exige superar las comprobaciones originales. [Código de medición del validador](https://github.com/free-audio/clap-validator/blob/152b982/src/tests/plugin_instance/processing.rs#L157-L206)

El host de referencia x86-64 mide solo la llamada de procesamiento CLAP. Prepara los búferes estéreo de programa y mono de detección antes de medir 20 000 bloques por fila, e invierte el orden de las muestras normales y subnormales en la segunda pasada. La prueba verifica el PCM y la restauración del modo de coma flotante. El CSV registra los tiempos y el número de bloques que superaron su período de audio.

```sh
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 48000 256
CLAP_HOST SIDECHAIN_MODULE --sidechain-denormal-benchmark 44100 64
```

El compresor nativo reutiliza dentro de un bloque la ganancia de las envolventes del detector iguales o inferiores al mínimo numérico existente y la vuelve a calcular tras un cambio de curva. Se comparan el PCM y el modo de coma flotante del anfitrión. En una ejecución de referencia de Windows x64, la mediana con entradas subnormales para 256 fotogramas a 48 kHz bajó de 13,9 a 6,2 microsegundos. Algunos bloques de esa prueba excedieron el período. El validador independiente sigue siendo una comprobación obligatoria separada.

El ejemplo Gain CLAP utiliza la misma protección de coma flotante durante el procesamiento de ganancia. Su prueba con un host comprueba entradas subnormales positivas y negativas y verifica que la configuración de coma flotante del llamador se restaura tanto al completar el proceso como al rechazarlo.

Para reproducir el grafo guardado, use paquetes Python y JavaScript de la misma versión del SDK. El proceso que renderiza el audio informa de la versión de JavaScript que cargó. La reproducción la coteja con el SDK importado por Python antes de aceptar el audio. La reproducción nativa informa por separado de la versión de la ABI C y del hash de la biblioteca.

<a id="check-sidechain-wav-exports-from-another-host"></a>
### Comprobar exportaciones WAV de cadena lateral de otro anfitrión

Prepare los WAV estéreo del programa y mono del detector a partir de una reproducción nativa verificada. El caso registra el archivo, el estado del dispositivo, la frecuencia, el número exacto de cuadros y los ajustes del compresor. La prueba de distribución de Windows incluye este caso y un WAV separado del anfitrión de referencia.

Coloque ambos WAV en el cuadro cero del anfitrión receptor. Envíe el programa estéreo a la entrada principal del efecto y el detector mono a su entrada de detección, con ganancia unitaria. Exporte solo el programa estéreo procesado, en el rango exacto y a la frecuencia del caso, como WAV Float32 o PCM24 empaquetado. Desactive el estiramiento temporal, la normalización y el dither.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py prepare NATIVE_DETECTOR_REPLAY artifacts/daw-wave
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave HOST_EXPORT.wav --host-name HOST --host-build BUILD
```

El verificador coteja los archivos de entrada con la reproducción nativa original y compara en orden las muestras estéreo. Informa del error absoluto máximo y del primer cuadro y canal que difieren. Rechaza cambios de frecuencia o número de cuadros. La comprobación cubre el PCM exportado. Conserve el proyecto del anfitrión y el registro del enrutamiento para documentar cómo se hizo la exportación.

Para comprobar el guardado y la reapertura, exporte con la ruta activa, guarde y cierre el proyecto del DAW, vuelva a abrirlo y exporte otra vez. Genere una tercera exportación desactivando solo la ruta del detector. Pase los dos archivos adicionales con las opciones siguientes. Las primeras dos exportaciones deben coincidir con la referencia procesada y la de control con el programa original del mismo material de prueba. El informe identifica cada WAV y registra su primera diferencia por separado.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav
```

La prueba de distribución para Windows prepara WAV de referencia para la ruta activa, tras reabrir y con el detector desactivado, tanto a 48 kHz como a 44,1 kHz. Verifica que desactivar el detector solo cambie el indicador de la ruta y el resumen criptográfico del documento Production en el OSTFP guardado.

Para verificar la reproducción, captura el proceso receptor como PCM Float32 estéreo a la frecuencia de prueba. Indica el comprobante de captura y el cuadro que corresponde al cuadro cero del material. El verificador exige paquetes continuos, valida el tamaño del PCM y compara el rango indicado con la referencia procesada. Registra por separado la duración de la llamada y la asignación de memoria.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --playback-pcm LIVE.f32le --playback-receipt CAPTURE.json --playback-start-frame START
```

<a id="verify-the-saved-detector-route-and-imported-media"></a>
#### Verificar la ruta del detector guardada y los medios importados

Junto con las tres exportaciones y la captura del proceso, aporte una declaración de ruta obtenida del proyecto guardado. El verificador coteja archivo, dispositivo, estado y ruta de origen, compara las muestras estéreo de programa y mono del detector con las entradas preparadas y vincula el proyecto, el ejecutable y el módulo por sus hashes. Rechaza una clave conectada al propio programa o a otra pista.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY DAW_FIXTURE ACTIVE.wav \
  --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav \
  --saved-project NATIVE_PROJECT --routing-record ROUTE.json --playback-pcm LIVE.f32le \
  --playback-receipt CAPTURE.json --playback-start-frame START \
  --bind-route IMPORTED_PROGRAM.wav IMPORTED_DETECTOR.wav HOST_EXE PROCESSOR_MODULE
```

Los objetos de identidad contienen longitud en bytes y SHA-256 en byteLength y sha256. El estado guardado del plug-in usa ese mismo objeto para sus bytes decodificados.

| Field | Datos del registro |
| --- | --- |
| format | OSTF-Sidechain-DAW-Route-1 |
| source | Identidad archive, programChannelId, detectorChannelId, routeId, deviceId, portId y pluginId de la observación OSTFP verificada |
| savedProject, pluginState | Identidades del proyecto nativo guardado y del estado vinculado del procesador |
| binaries, hostMedia | Identidades de los archivos hostExecutable y processorModule y los WAV program y detector |
| hostRoute | Identificadores de host como cadenas en programTrackId, detectorTrackId, keyFromTrackId y keyToTrackId, más keyToPortId |
| hostRoute | enabled true, tapPoint preFader o postFader, detectorGainDb como valor finito en dB, detectorTrimDb y keyGainDb en cero y detectorMuted y detectorDirectOutput false |

El WAV detector contiene la señal ya resuelta por la ruta OSTFP. La prueba aplica el ajuste estático adicional del fader del host receptor y excluye el detector de la mezcla directa. La toma pre-fader usa el detector preparado sin cambios. La toma post-fader aplica la ganancia guardada antes de avanzar la envolvente del compresor de referencia. La declaración describe la ruta nativa guardada y el verificador compara los medios y el audio suministrados.

En un DAW independiente Windows x64, la salida pre-fader a −6.0206 dB coincidió exactamente con la referencia a ganancia unitaria. La salida post-fader cambió y coincidió con su propia referencia dentro de 1.49e-8 a escala completa en 3000 fotogramas estéreo. Ambas sesiones conservaron la forma de onda tras reabrir y en la captura del proceso. Deshacer restauró la ruta post-fader y la forma de onda exacta. Invertir la toma en la declaración con las mismas capturas falló. La exportación sin detector coincidió exactamente con el programa seco.

<a id="check-saved-detector-fader-automation-in-offline-and-live-modes"></a>
#### Comprobar la automatización guardada del fader del detector en exportación y reproducción

Para un receptor cuya regla de interpolación por bloques se haya medido, añada el objeto siguiente a hostRoute en la declaración de ruta vinculada. Los puntos usan fotogramas de audio desde cero en el reloj de los medios preparados. El primero va en el fotograma cero. El host evalúa la curva en dB en el primer y último fotograma de cada bloque y luego interpola las amplitudes lineales correspondientes. El comparador conserva una sola envolvente continua a lo largo de todas las muestras del detector.

```json
{
  "faderAutomation": {
    "interpolation": "linear-amplitude-per-block",
    "blockFrames": {"offline": 1024, "playback": 480},
    "points": [
      {"frame": 0, "gainDb": 0},
      {"frame": 503, "gainDb": 0},
      {"frame": 997, "gainDb": -6.0206},
      {"frame": 1463, "gainDb": -6.0206},
      {"frame": 1753, "gainDb": 0},
      {"frame": 2999, "gainDb": 0}
    ]
  }
}
```

Una exportación aislada del detector y una captura de proceso coincidieron con el modelo en un DAW Windows x64 con bloques de 1024 fotogramas al exportar y 480 al reproducir. Estos tamaños describen la interpolación observada; la semántica OSTF y los plazos del callback son comprobaciones distintas. En 3000 fotogramas estéreo, pre-fader coincidió exactamente con la clave sin cambios y post-fader coincidió con la referencia de cada modo dentro de 7.46e-9 a escala completa. Reabrir y deshacer conservaron la salida correcta. Usar el tamaño de exportación para la reproducción hizo fallar solo la comparación en vivo.

<a id="replay-a-variable-callback-partition"></a>
##### Repetir la prueba con una partición variable de bloques

Cada modo puede listar las longitudes de bloque en el orden de procesamiento. Han de ser positivas y cubrir exactamente el intervalo comparado. Un entero sigue indicando un tamaño repetido con un posible último bloque más corto. El comando procesa el detector de 3000 fotogramas mediante la ABI de C de Portable DSP en bloques de 257, 1, 480, 512, 257, 699, 1 y 793 fotogramas. Genera las muestras del detector a partir de las ganancias declaradas en los extremos y conserva el historial del compresor entre llamadas.

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY
```

En Windows x64, suministrar las mismas muestras del detector en un solo bloque produjo exactamente los mismos bytes. El error máximo de la ejecución variable frente a la referencia fue 7.46e-9. Invertir la lista de bloques en la referencia sin cambiar la longitud total y reiniciar el compresor en cada límite fallaron como controles independientes. El resultado corresponde a la referencia nativa sin conexión. Un host independiente puede suministrar su partición observada para la misma comparación.

El flujo de distribución ejecuta esta prueba junto con la repetición del sidechain CLAP en Linux, macOS y Windows. Cada captura conserva el detector, la salida en bloques variables, la salida en un solo bloque, el control con reinicio y los bytes de la biblioteca nativa. La comparación revalida el PCM y los dos controles sin cargar la biblioteca capturada. Dentro de cada captura, las salidas de bloque único y variable deben coincidir byte a byte. Entre plataformas se aplica la tolerancia PCM documentada.

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY DSP_LIBRARY \
  --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py NATIVE_DETECTOR_REPLAY \
  --verify CAPTURE_DIRECTORY
```

Dos compilaciones nativas de Windows x64 produjeron exactamente el mismo PCM de bloques variables en la repetición local. Se rechazaron la omisión de una captura y una captura Windows etiquetada como Linux. Linux y macOS están configurados en el flujo y su ejecución queda por verificar en CI.

<a id="compare-actual-processor-spans-during-daw-playback"></a>
##### Comparar los intervalos reales del procesador durante la reproducción del DAW

Registre el fotograma inicial y la longitud de cada llamada del procesador, el inicio y la longitud de su callback del host y los nanosegundos medidos. La traza contiene sampleRateHz, omitted y spans; cada intervalo presenta los cinco enteros en ese orden. Recorte la captura al mismo intervalo del proyecto e indique su origen. El verificador comprueba continuidad y límites del callback antes de derivar la partición de automatización.

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block
```

Quien captura declara la relación entre binarios, proyecto y captura. El comando registra los hashes y registra por separado la concordancia con la referencia y los tiempos de las llamadas. Use host-callback solo cuando cada llamada registrada abarque todo su callback padre dentro del intervalo comparado.

Añadir `--require-processor-budget` para comprobar si la suma de los tiempos DSP medidos cabe en el período de la correspondiente llamada del anfitrión. El informe cuenta por separado las llamadas completas y parciales. Una llamada parcial acredita una superación si el tiempo medido por sí solo excede el período entero. Para aprobar se requiere al menos una llamada completa. La medición cubre las llamadas DSP registradas. El procesamiento del anfitrión, la planificación del dispositivo y las esperas bloqueantes externas a esas llamadas requieren observaciones propias.

La repetición de dos capturas de anfitriones independientes en Windows x64 superó la comprobación a 48 kHz en cinco llamadas completas de Transit de 480 fotogramas y dos de REAPER de 1024 fotogramas. Una traza copiada con un tiempo DSP un nanosegundo superior al período padre fue rechazada aunque el PCM siguiera coincidiendo.

Durante la reproducción Windows x64 a 48 kHz, un adaptador CLAP de prueba recibió callbacks fijos de 1024 y 144 fotogramas. Los dividió en 9 y 30 llamadas respectivamente para el mismo intervalo de 3000 fotogramas. Ambas capturas coincidieron dentro de 7.46e-9 a escala completa. Se rechazó un desplazamiento de un fotograma con las mismas longitudes. El adaptador silenció la salida después de la captura. Los intervalos del procesador dentro del adaptador variaron; los callbacks del host fueron fijos en cada ejecución.

<a id="observe-heap-and-io-in-recorded-processor-spans"></a>
##### Observar el uso del heap y la E/S en los intervalos del procesador

El campo opcional `activity` registra el método y el alcance, los recuentos de los controles positivos y una fila por intervalo. Cada fila contiene el fotograma inicial del proyecto, la longitud, las asignaciones, las liberaciones, las lecturas, las escrituras y las demás operaciones de E/S, en ese orden. El comando comprueba las coordenadas e informa de la actividad por separado de la coincidencia de la señal. Añada `--require-no-activity` para exigir una observación calibrada sin eventos detectados. Las trazas anteriores se pueden comparar sin la opción.

En Windows x64, un hook del CRT de depuración observó las operaciones del heap compatibles en el hilo DSP. Los contadores de Windows abarcaron la E/S del proceso durante los intervalos medidos. Antes de la reproducción los controles detectaron una asignación, una liberación y una lectura. Las dos ejecuciones registraron cero operaciones en 9 y 30 intervalos. El PCM coincidió con un error máximo de 7.46e-9 a escala completa. Quedan por verificar otros asignadores, las esperas bloqueantes, la atribución de la E/S y la seguridad en tiempo real del anfitrión completo.

<a id="replay-observations-from-two-host-applications"></a>
##### Volver a verificar las observaciones de dos anfitriones

Pase con --peer la segunda traza, la captura, el ejecutable del anfitrión, el módulo y el proyecto guardado. Ambas ejecuciones usan los mismos materiales, automatización, origen del proyecto y alcance de la traza. El comando recalcula la referencia por separado para cada partición observada. Informa de la coincidencia con las referencias y de la igualdad de bytes entre capturas y entre módulos. La comprobación estricta de actividad se aplica a ambas ejecuciones. Conserve las entradas y use --verify-report para detectar cambios al repetir el análisis.

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --require-no-activity \
  --peer PEER_TRACE.json PEER_LIVE.f32le PEER_HOST_EXE PEER_DSP_MODULE PEER_SAVED_PROJECT > comparison.json
# Repeat the command with --verify-report comparison.json and without the output redirection.
```

Un segundo DAW de Windows x64 reabrió su proyecto guardado y reprodujo el mismo PCM de programa y detector con el mismo módulo. La captura de proceso WASAPI se alineó con la primera muestra activa. El reloj de callbacks se obtuvo por separado del transporte del anfitrión. Con callbacks de 480 fotogramas se midieron 15 llamadas al procesador. La captura y la del anfitrión con 1024 fotogramas coincidieron con sus referencias dentro de 7.46e-9 a escala completa. Los bytes PCM difirieron. Ambas ejecuciones cumplieron la comprobación de actividad en el ámbito medido. Se rechaza reutilizar los mismos bytes del ejecutable. La independencia de las implementaciones se acredita identificando los anfitriones.

El [referencia escalar en C++](../../../../examples/sdk/tools-editing/sidechain_reference.hpp) implementa el caso de prueba sin enlazar con el SDK de Portable DSP. Pase cada fotograma del programa y la muestra escalada del detector a la misma instancia en todos los bloques. Reinicie la envolvente antes de una nueva ejecución. El ejemplo usa 48 kHz, un umbral de −18 dBFS, una relación de 4:1 y una constante de liberación de 2400 fotogramas.

Añada --require-distinct-modules para exigir que los módulos tengan bytes distintos. En Windows x64 un anfitrión usó la referencia escalar a través del adaptador de prueba y el otro usó el compresor del SDK. Ambos coincidieron con la referencia de su partición dentro de 7.46e-9 a escala completa y superaron la comprobación de actividad en el alcance medido. La opción rechazó reutilizar el mismo módulo. Los hashes distinguen los binarios. El código fuente y la configuración de compilación identifican la implementación usada.

<a id="retain-sidechain-playback-in-the-adoption-matrix"></a>
##### Conservar la reproducción de sidechain en la matriz de adopción

Conserve la comparación aprobada de los dos anfitriones, los puntos de automatización y los tres archivos del detector nativo. Copie la traza y el PCM estéreo recortado de cada anfitrión en su subcarpeta. Registre los nombres, versiones y plataformas en el manifiesto.

```text
CAPTURES/
  comparison.json
  automation.json
  hosts.json
  source/
    project.ostfp
    observation.json
    output.f32le
  primary/
    trace.json
    live.f32le
  peer/
    trace.json
    live.f32le
```

```json
{
  "primary": {"name": "First host", "version": "1.0", "os": "Windows", "architecture": "AMD64"},
  "peer": {"name": "Second host", "version": "1.0", "os": "Windows", "architecture": "AMD64"}
}
```

La revisión obtiene el detector del OSTFP y calcula la muestra y la ganancia esperadas al inicio de cada tramo observado. Cada ejecución se coteja según su propia partición. La matriz vincula la verificación a las versiones del SDK y del ABI C y al resultado de capacidad de sidechain nativo. Los resúmenes del anfitrión, módulo y proyecto provienen de la comparación original. El paquete conserva los datos necesarios para la revisión.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain --sidechain-daw-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="observe-the-detector-at-an-automation-boundary"></a>
##### Medir el detector en un límite de automatización

Use la toma en un adaptador de referencia para registrar la entrada mono del anfitrión y la entrada efectiva del compresor. Inicialice un búfer acotado antes de reproducir, copie tramos consecutivos en el hilo de audio y escriba pares Float32 en orden little endian tras detener el procesamiento. Proporcione el archivo y el fotograma relativo del punto de automatización. El verificador exige un inicio de tramo y muestra si también es un inicio de llamada del anfitrión. [Código de la toma del detector](../../../../examples/sdk/tools-editing/sidechain_detector_tap.hpp)

```sh
python examples/sdk/tools-editing/check_sidechain_callback_clock.py NATIVE_DETECTOR_REPLAY POINTS.json TRACE.json LIVE.f32le \
  --host-executable HOST_EXE --processor-module DSP_MODULE --host-project SAVED_PROJECT \
  --project-origin 4096 --scope adapter-sub-block --detector-tap DETECTOR.f32le --automation-boundary 1024
```

Para comparar dos anfitriones, añada los argumentos y la toma del segundo anfitrión. Guarde cada toma como detector.f32le en su subcarpeta. A 48 kHz, el compresor del SDK y la implementación escalar independiente coincidieron con los 3 000 valores del detector antes y después de la ganancia. El punto 1024 cayó al inicio de una llamada en un DAW y de un subbloque en el otro. Ambos resultados estéreo coincidieron con sus referencias.

Uso `--require-callback-budget` para comprobar la ventana completa de procesamiento CLAP de cada llamada que se solapa con la muestra. El tiempo incluye la ganancia del detector, el compresor y las capturas en memoria. La ventana debe contener los tramos del procesador y respetar el periodo del bloque anfitrión. Los contadores de asignaciones y E/S siguen limitados a los tramos del compresor. Se pueden volver a comprobar las capturas anteriores con su alcance original.

A 48 kHz, REAPER 7.86 y Transit 0.7.6 ejecutaron el mismo módulo CLAP de depuración. Las 22 llamadas de 144 fotogramas y las siete de 480 respetaron sus periodos. Cada captura estéreo de 3.000 fotogramas coincidió con su referencia calculada para la partición. Los contadores calibrados de los tramos del compresor registraron cero asignaciones y liberaciones de la CRT de depuración y cero incrementos de E/S del proceso. El tiempo del host completo y las esperas bloqueantes requieren otras mediciones.

En las compilaciones Debug de Windows con el observador habilitado, configure `OSTF_SIDECHAIN_ACTIVITY_SCOPE=callback` y punto `OSTF_SIDECHAIN_ACTIVITY_MODULE` al módulo cargado. En este modo, los contadores abarcan el procesamiento del complemento desde la entrada hasta la salida. Verifique con `--require-no-callback-activity` y `--require-callback-budget`. La reproducción conserva el alcance medido y los recuentos positivos de calibración.

En la repetición de ventana completa a 48 kHz, las 29 llamadas se completaron dentro de sus periodos y ambas salidas coincidieron con las referencias PCM. El enlace CRT de depuración calibrado registró cero asignaciones y liberaciones en el hilo de la llamada. Los contadores de proceso de Windows no registraron incrementos durante las ventanas medidas. Otros asignadores y las esperas bloqueantes necesitan observaciones separadas.

Las trazas de llamadas en Windows pueden incluir un reloj QPC junto con los contadores de tiempo y recursos. Cada fila guarda el fotograma del proyecto, el tamaño del bloque, el identificador del hilo y los instantes de inicio y fin en unidades QPC. La traza también registra el identificador del proceso y la frecuencia del reloj. La reproducción comprueba que las filas cubren las llamadas cronometradas en orden. Estos intervalos indican dónde buscar en una traza de hilos independiente.

Normalice una traza de Windows recogida independientemente a `OSTF-Windows-QPC-Spans-1`. Indique el identificador de captura y el reloj `windows-qpc` junto con la frecuencia, el intervalo semiabierto de captura, el número de eventos perdidos, los identificadores de proceso y los tipos de evento recogidos. Cada evento de espera o E/S incluye los identificadores de proceso e hilo y un intervalo QPC semiabierto. Conserve los tiempos QPC originales al exportar.

Marque los intervalos de los controles deliberados de espera y E/S de archivo en un documento `OSTF-Windows-QPC-Controls-1` con el mismo identificador de captura, reloj y frecuencia. Los controles requieren identificadores de proceso e hilo y deben quedar fuera de las llamadas medidas. El verificador exige ambos eventos de control, cero pérdidas y cobertura del proceso y del intervalo de las llamadas.

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

El resultado contabiliza los eventos que coinciden con una llamada en su hilo y enumera los fotogramas afectados. Las muestras usan ventanas reales de las llamadas junto con eventos externos sintéticos. Un conteo cero describe la traza suministrada y su cobertura declarada. Para evaluar el host en directo hace falta una captura externa.

Para una exportación decodificada del kernel de Windows, convierte las esperas y lecturas a intervalos antes de verificar las callbacks. `OSTF-Windows-Kernel-QPC-Events-1` incluye la frecuencia QPC sin convertir, los límites de captura, cero pérdidas registradas y vidas de hilo únicas en `threads`. Ordena `events` por `qpc`. Los eventos `thread-waiting` y `thread-ready` llevan `threadId`, y `read-start` y `read-complete` llevan `requestId`. El inicio de lectura también lleva el `threadId` iniciador. La espera termina al pasar a estado ejecutable. La lectura corresponde al hilo iniciador aunque se complete en otro. Proporciona ambos controles positivos y la vida del hilo que cubre cada callback. La entrada es JSON decodificado. La captura y decodificación de ETL son pasos separados.

```sh
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py DECODED_KERNEL.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

<a id="read-an-existing-windows-etl-on-its-original-qpc-clock"></a>
###### Leer un ETL de Windows con su reloj QPC original

El decodificador de referencia de Windows lee un ETL existente con marcas de tiempo nativas sin convertir. Exporta la pertenencia de los hilos, las transiciones de espera y disponibilidad, y las solicitudes y finalizaciones de lectura. Los ID de solicitud son ordinales locales. Se excluyen las rutas de origen y los punteros del núcleo.

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/normalize_windows_kernel_qpc.py RAW_KERNEL.json --selection SELECTION.json > EXTERNAL.json
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json CONTROLS.json
```

```json
{
  "format": "OSTF-Windows-Kernel-Selection-1",
  "captureId": "capture-example",
  "startQpc": 1000000,
  "endQpc": 1800000,
  "threads": [
    {"processId": 1200, "threadId": 3400},
    {"processId": 1200, "threadId": 3500}
  ]
}
```

Usa el ID de captura de los controles positivos. Sustituye los ticks QPC y los ID de procesos e hilos del ejemplo por los valores medidos, incluidos los hilos de callback y de control. El adaptador comprueba la pertenencia de los hilos y rechaza intervalos incompletos, flujos sin cobertura y pérdidas registradas. La verificación sigue requiriendo ambos controles positivos y la cobertura completa de cada callback.

Una traza ETL pública permitió comprobar las marcas crudas y la pertenencia de hilos en Windows. Carecía de los eventos de planificación y lectura requeridos, por lo que la selección la rechazó. Una prueba construida cubre el emparejamiento y la atribución a callbacks. Sigue pendiente verificar una captura del sistema con un DAW en ejecución.

Compila y ejecuta el ejemplo controlado de ETW en Windows para probar la captura y la reproducción. El ejemplo emite marcadores de aplicación alrededor de esperas y lecturas reales. El consumidor ETW utiliza marcas QPC sin convertir, y la reproducción comprueba los controles con límites QPC medidos por separado. Se espera una espera y una lectura en el hilo de callback y una lectura simultánea en otro hilo. El resultado abarca el ejemplo instrumentado. La certificación en un DAW requiere un registro de sistema independiente.

```sh
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_wait_etw_control.py windows-wait-etw.exe --scratch SCRATCH_DIRECTORY
```

<a id="capture-the-controlled-callback-with-windows-kernel-events"></a>
###### Capturar el callback de control con eventos del núcleo de Windows

La prueba de aceptación de Windows registra un callback de prueba y un trabajador separado con un perfil WPR breve. Compara los eventos de planificación y de archivos capturados de forma independiente con los marcadores de la aplicación. Ejecútala desde una cuenta de Windows autorizada para registrar el rendimiento del sistema.

```cmd
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_wait_etw_control.cpp /Fe:windows-wait-etw.exe advapi32.lib
cl /std:c++17 /EHsc /W4 /WX examples/sdk/tools-editing/windows_kernel_etl.cpp /Fe:windows-kernel-etl.exe advapi32.lib tdh.lib
python examples/sdk/tools-editing/check_windows_kernel_callback.py windows-wait-etw.exe windows-kernel-etl.exe --scratch SCRATCH_DIRECTORY
```

La captura de Windows en el entorno alojado conservó 5.913 hechos descodificados sin pérdidas registradas. Dos esperas y una lectura coincidieron con el callback de prueba en su propio hilo. Otra espera y otra lectura fueron concurrentes en otro hilo. Este material mide el callback controlado. Queda por verificar un DAW real y la seguridad en tiempo real continuo.

[Evidencia del núcleo en la prueba controlada](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49966961983) · [Material de reproducción medido](../../../../examples/sdk/fixtures/windows-kernel-callback-control.json)

<a id="run-the-sidechain-fixture-continuously"></a>
##### Ejecutar de forma continua la muestra de cadena lateral

Prepare copias consecutivas de la señal de programa estéreo y del detector mono verificados. El adaptador admite hasta 32 copias a 48 kHz. Configure el mismo número en `OSTF_SIDECHAIN_REPEAT_COUNT`, coloque ambos WAV en el fotograma 4.096 del proyecto y dirija el detector a la entrada de cadena lateral. El compresor mantiene su estado entre copias. La reproducción reconstruye la entrada repetida y verifica la continuidad de toda la captura.

```sh
python examples/sdk/tools-editing/prepare_sustained_sidechain.py NATIVE_DETECTOR_REPLAY INPUTS --repeats 32
```

Cada uno de los dos DAW de Windows procesó 96.000 fotogramas con el mismo módulo CLAP. Las 668 llamadas de REAPER y las 201 de Transit respetaron sus periodos, y ambas salidas coincidieron con sus referencias PCM según la partición. El contador de proceso de Transit aumentó en cuatro operaciones de otro tipo de E/S durante las ventanas, de modo que la verificación estricta rechazó esa captura. El contador no identifica el hilo de origen ni determina si hubo bloqueo.

Para incluir la prueba continua en la matriz de adopción del SDK, guarde la salida directa de la comprobación estricta de recursos como strict-activity.json junto a comparison.json. Use las mismas opciones de tiempo, PCM y detector en ambas ejecuciones. La matriz vuelve a calcular el resultado estricto a partir de los contadores de cada llamada. Una repetición correcta puede conservar el rechazo de la comprobación estricta.

El ejemplo Windows Debug de cadena lateral puede consultar cadenas de espera en un hilo de observación. Activa OSTF_SIDECHAIN_WAIT_SAMPLES junto con la medición del callback completo. Primero se comprueba que el observador detecta una espera real de mutex. Solo se atribuye una muestra si toda la consulta se hizo dentro de la ventana QPC del callback en el mismo hilo. Una observación vacía o no concluyente deja pendiente la ausencia de esperas. Wait Chain Traversal se limita a los objetos de sincronización que Windows admite.

[Wait Chain Traversal de Microsoft](https://learn.microsoft.com/en-us/windows/win32/debug/wait-chain-traversal)

La reproducción sostenida también puede comprobar un grafo compresor Portable DSP guardado. Facilita por separado el proyecto y el identificador del grafo. Se comprueba que el programa base, el detector y el estado del plug-in coincidan con el origen medido. Se usa el detector efectivo medido en cada host después de la automatización del fader. Con la biblioteca C ABI, se renderiza siguiendo la partición observada y conservando el estado entre bloques. El cotejo usa la salida de inserción grabada. El resultado de recursos del callback en vivo se mantiene separado.

```sh
python examples/sdk/replay-sidechain-daw-captures.py CAPTURES NATIVE_REPORT.json --sustained --saved-graph GRAPH.ostfp GRAPH_ID --native-library LIBRARY --retain RELOCATED
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native DSP_LIBRARY --sidechain \
  --sidechain-sustained-evidence CAPTURES --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

<a id="check-the-sustained-evidence-when-opening-its-source-ostfp"></a>
##### Comprobar la evidencia continua al abrir el OSTFP original

Al abrir un OSTFP que contiene el grafo, los ejemplos receptores en Python y JavaScript pueden exigir que el grafo seleccionado concuerde con las grabaciones sostenidas. Comprueban el compresor guardado, el programa y el detector proyectados y el estado registrado del plug-in. Si cambia un parámetro, el diagnóstico indica su ubicación en el documento DSP. La capacidad en tiempo real del host receptor sigue pendiente tras la coincidencia. La política estricta puede rechazar el uso en tiempo real y permitir la lectura del proyecto.

```sh
python examples/sdk/read-ostfp-preflight.py PROJECT.ostfp --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --require-sustained-sidechain replay
node examples/sdk/read-ostfp-preflight.mjs PROJECT.ostfp --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json --sustained-sidechain-graph GRAPH_ID --python PYTHON_EXE --require-sustained-sidechain replay
```

El ejemplo receptor vuelve a comprobar la proyección DSP registrada del archivo de origen exacto. La política de reproducción comprueba el PCM y el periodo de las llamadas. El host receptor todavía necesita su propia verificación en directo. La política de actividad cero también comprueba la actividad de recursos registrada. Un rechazo con esa política bloquea la operación en tiempo real y conserva las evaluaciones de lectura y procesamiento sin conexión.

```sh
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain replay
python examples/sdk/read-ostfp-preflight.py SOURCE.ostfp \
  --sustained-sidechain-evidence CAPTURES NATIVE_REPORT.json --require-sustained-sidechain zero-callback-activity
```

Si se bloquea la lectura de la edición, los ejemplos de recepción en Python y JavaScript dejan sin abrir la captura y el informe nativo suministrados. Devuelven `sustainedSidechainReplay.status = not-checked` con el motivo `edition-unreadable`. Si se exige revalidar la reproducción, se bloquea en `/operations/read` y se informa el identificador del grafo seleccionado cuando existe. Se conservan el archivo original y el resumen de la partitura comprobado por separado.

El ejemplo de JavaScript lee el OSTFP y aplica la política de recepción en Node.js. Usa el mismo verificador local de Python para comprobar las muestras PCM, los tiempos y la actividad de los recursos. Indica la ruta de una instalación de Python de confianza que tenga disponible el SDK de OSTF. Para aplicar la política estricta, sustituye replay por zero-callback-activity en el mismo comando.

```sh
node examples/sdk/read-ostfp-preflight.mjs SOURCE.ostfp \
  --sustained-sidechain-capture CAPTURES --sustained-sidechain-native-report NATIVE_REPORT.json \
  --python PYTHON_EXE --require-sustained-sidechain replay
```

<a id="build-the-detector-adapter-from-source"></a>
##### Compilar el adaptador del detector desde el código fuente

Indique la ubicación de las cabeceras CLAP y, para la variante SDK, del paquete CMake de Portable DSP. Ambas producen ostf_sidechain_detector_clap.clap. Cargue una variante por instancia de DAW porque comparten identificador. La variante escalar usa una implementación distinta y puede compilarse con el adaptador, sus dos cabeceras auxiliares y las cabeceras CLAP.

```sh
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-sdk \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build build/detector-sdk
cmake -S examples/sdk/tools-editing/sidechain-detector-clap -B build/detector-scalar \
  -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DOSTF_SIDECHAIN_SCALAR_REFERENCE=ON
cmake --build build/detector-scalar
```

Use los WAV de programa y detector de la carpeta daw-wave-fixture. Colóquelos en el fotograma 4096 con ganancia unitaria y sin fundidos. Envíe el programa estéreo a la entrada principal y el detector mono a la entrada lateral de OSTF Test Sidechain Partition. Reproduzca desde antes del inicio a 48 kHz. Defina las variables de entorno con rutas nuevas antes de iniciar el anfitrión. El adaptador escribe al desactivarse. Use automation.json y el subdirectorio sidechain-host-run/native-regions-gain del ensayo de distribución.

```text
OSTF_SIDECHAIN_WITNESS=TRACE.json
OSTF_SIDECHAIN_DETECTOR_TAP=DETECTOR.f32le
OSTF_SIDECHAIN_OUTPUT_TAP=LIVE.f32le
```

Para calibrar los contadores por tramo, habilite OSTF_SIDECHAIN_WINDOWS_OBSERVATION y compile con el CRT Debug compartido de MSVC. Indique la ruta del módulo con OSTF_SIDECHAIN_ACTIVITY_MODULE y use una instancia por proceso. La salida se capta en los pines del plug-in. Las dos capturas posteriores del anfitrión en Windows coincidieron byte a byte y comprobaron el encaminamiento por separado.

<a id="check-that-compression-state-survives-processor-boundaries"></a>
##### Comprobar que el estado de compresión se conserva entre intervalos

Añada --compare-reset-model para comparar la captura con una segunda referencia que reinicia la envolvente antes de cada intervalo posterior al primero. La automatización del detector, las entradas y la partición se mantienen. El informe incluye cada reinicio en fotogramas de proyecto y la comparación con el modelo reiniciado. El código de salida exige la coincidencia con la referencia de estado continuo. La coincidencia con el modelo reiniciado ayuda a diagnosticar una pérdida de estado en este caso.

El adaptador escalar se ejecutó dos veces en el mismo anfitrión Windows x64 con el mismo módulo. Ambas trazas tuvieron 15 intervalos. La ejecución normal coincidió con la referencia de estado continuo dentro de 7.46e-9 a escala completa. En la ejecución que reinició la envolvente, la primera diferencia superó la tolerancia en el fotograma 4800 del proyecto y el error máximo fue de 0.08818 a escala completa. Esta captura coincidió con el modelo reiniciado dentro de 1.50e-8 y falló la comprobación de estado continuo.

<a id="reconstruct-compression-state-before-a-seek"></a>
##### Reconstruir el estado de compresión antes de un salto

Use --seek-frame y --history-trace juntos. Suministre una traza de la reproducción completa, conserve el origen del caso de prueba y entregue una captura y una traza que comiencen en el salto. Si el destino cae dentro de un intervalo del historial, evalúe la rampa de ganancia original y conserve solo las muestras anteriores al destino. A partir del destino, calcule la ganancia con los intervalos observados después del salto. El verificador compara también con una envolvente recién inicializada. Las diferencias de la señal se indican en fotogramas desde el comienzo de la captura.

Durante la activación, el adaptador preparó el estado procesando 704 muestras escaladas del detector. Cargó ese estado en el fotograma 4800 del proyecto, sin acceso a archivos en las llamadas DSP medidas. En un anfitrión WASAPI de Windows x64, los siguientes 2296 fotogramas estéreo coincidieron byte por byte con la captura ininterrumpida. Otra ejecución del mismo módulo con la envolvente vacía falló en la primera muestra, con un error máximo de 0.025585 a escala completa. Ambas ejecuciones tuvieron los mismos 11 intervalos observados.

El fotograma de destino 4750 estaba dentro del intervalo original de 4354 a 4799. Conservar la rampa original antes del salto dio un error máximo de 7.46e-9 en los 2346 fotogramas capturados. Recalcular la rampa del historial con el intervalo acortado falló en la primera muestra, con un error máximo de 0.000193. La captura correcta difirió de la reproducción continua porque cambiaron los límites de la rampa en los bloques posteriores al salto.

<a id="verify-seek-history-in-the-native-distribution-test"></a>
##### Verificar el historial de salto en la prueba de distribución nativa

La prueba de distribución usa la ABI C nativa con un salto al fotograma 654 desde el inicio del material. Conserva la salida posterior al salto, el control con la rampa acortada, el control con envolvente vacía y los bytes exactos de la biblioteca. La referencia usa la rampa original antes del salto y la partición dividida después. La comparación entre plataformas requiere las tres capturas, verifica los controles que deben fallar y compara el PCM restaurado de cada plataforma.

```sh
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE NATIVE_LIBRARY --output CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_sidechain_automation_partitions.py FIXTURE --verify CAPTURE_DIRECTORY
```

En Windows x64, las bibliotecas Release y Debug produjeron salidas y controles idénticos byte por byte. La salida restaurada coincidió con la referencia dentro de 7.46e-9 a escala completa. La rampa acortada y la envolvente vacía fallaron desde la primera muestra. Los trabajos están configurados para Windows, Linux y macOS. Aún queda por verificar la ejecución en Linux y macOS.

Para verificar Deshacer, desconecta el detector y comprueba primero la señal seca. Deshaz el cambio, comprueba que el proyecto nativo restaura la pista del detector y su punto de toma, y compara otra exportación con la referencia activa. Mantén el detector fuera de la mezcla audible durante toda la prueba.

<a id="retain-the-host-project-and-routing-record"></a>
#### Conservar el proyecto y el registro de enrutamiento

Añade el proyecto guardado y un registro de enrutamiento a la comprobación de los tres archivos exportados. El informe registra sus tamaños en bytes y resúmenes SHA-256 junto con los resultados WAV. Conserva los originales y repite la comparación con el informe guardado para detectar cambios. Comprueba en el host las conexiones de entrada, detector y salida. El verificador trata el proyecto y el registro como archivos binarios opacos.

```sh
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json > comparison.json
python examples/sdk/tools-editing/check_sidechain_daw_wave.py compare NATIVE_DETECTOR_REPLAY artifacts/daw-wave ACTIVE.wav --host-name HOST --host-build BUILD --reopened REOPENED.wav --detector-off CONTROL.wav --saved-project PROJECT --routing-record ROUTING.json --verify-report comparison.json
```

Un detector mono guardado puede alimentar un compresor estéreo mediante una matriz explícita de duplicación con ganancia unitaria. El canal de Production y la entrada de cadena lateral siguen siendo mono. La selección y el borrado de la Visit conservan la ruta y la matriz. Las pruebas comparan el detector y el PCM estéreo durante la repetición, comprueban el guardado con revisión y Undo, y rechazan una fuente estéreo conectada directamente al puerto mono.

<a id="replay-the-saved-visit-detector-with-the-c-abi"></a>
### Reproducir el detector de Visit guardado mediante la ABI de C

Indique la ruta de una biblioteca de confianza para activar la prueba nativa de aceptación de WAV de Production. La prueba lee del OSTFP los ajustes del compresor y la matriz unitaria. Las pruebas del SDK comparan el detector y el PCM procesado durante la repetición de Visit. La prueba nativa compara una entrada mono y su duplicación estéreo explícita en un bloque, con un corte en el límite de Visit y con bloques desiguales que lo cruzan. Cada partición comienza tras un reinicio. El informe opcional registra los hashes del paquete, el grafo, el PCM y la biblioteca. La prueba mide la coincidencia de muestras fuera de línea.

```sh
OSTF_VISIT_SIDECHAIN_C_LIBRARY=PATH_TO_SHARED_LIBRARY OSTF_VISIT_SIDECHAIN_REPORT=NEW_REPORT.json python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
```

El caso con una liberación de ocho tramas silencia solo el detector durante la Visit repetida. La señal principal conserva la atenuación de la Visit anterior y recupera la ganancia unitaria al decaer la envolvente. Un reinicio explícito en la trama 55 produce ganancia unitaria desde la primera trama repetida. Ambas comparaciones se realizan dentro del intervalo de entrada, sin solicitar cola posterior.

Indique el directorio opcional para guardar el OSTFP verificado, los WAV del detector mono resuelto y de la señal estéreo principal, y las dos salidas de referencia. El material incluye el detector Float64 exacto para regenerar las referencias. El anfitrión receptor puede importar los WAV desde la trama cero, aplicar los ajustes guardados y exportar 110 tramas estéreo a 48 kHz como Float32 o PCM24 empaquetado. Realice una captura continua, vuelva a abrir el proyecto guardado y capture de nuevo. Repita con un único reinicio explícito del compresor justo antes de la trama 55.

```sh
OSTF_VISIT_SIDECHAIN_WAV_BUNDLE=artifacts/visit-wave python -I tools/check_production_wave_binding.py node sdk/typescript/dist/index.js sdk/python/src
python examples/sdk/tools-editing/check_visit_sidechain_wave.py artifacts/visit-wave CONTINUOUS.wav REOPENED.wav RESET_AT_VISIT.wav HOST_PROJECT "Host version, OS and architecture"
```

El verificador regenera la referencia con el archivo y el detector resuelto del material, verifica sus hashes y compara por separado las tres exportaciones. El proyecto guardado y la versión declarada del anfitrión identifican la entrega. Para comprobar interoperabilidad, use capturas obtenidas en el anfitrión receptor.

Las referencias WAV se calculan a partir de las muestras Float32 reales. El material registra la diferencia máxima frente a la reproducción del detector Float64 de la suite compartida.

<a id="share-a-saved-detector-between-vst3-and-clap"></a>
### Compartir un detector guardado entre VST3 y CLAP

Este ejemplo para Windows abre un OSTFP con dos hosts nativos de referencia independientes. El mismo WAV mono alimenta, a través de los puertos detectores respectivos, el módulo de ganancia mono VST3 y el compresor estéreo CLAP. Cada salida se compara con su propia señal esperada.

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE artifacts/shared-sidechain
node examples/sdk/tools-editing/check-shared-sidechain-hosts.mjs artifacts/shared-sidechain
```

La prueba de aceptación modifica solo la ganancia del detector VST3, rechaza un ID de dispositivo incorrecto y vuelve a abrir el archivo original para comprobar la recuperación exacta de ambos PCM. Usa la inspección de paquetes y la edición acotada de ganancia de cadena lateral del SDK 1.0.0. El enrutamiento en DAW de producción y los tiempos del dispositivo requieren mediciones propias.

La exportación WAV opcional prepara las entradas para el receptor y las salidas de referencia. El ejemplo VST3 usa un programa mono y el ejemplo CLAP usa un programa estéreo. Ambos reciben el mismo WAV detector mono. El manifiesto identifica el archivo, el estado del dispositivo, el puerto y los WAV. Importa el programa y el detector en el cuadro cero, excluye el detector de la mezcla principal y compara cada salida con su WAV de referencia.

Un adaptador que recibe un TUID en orden COM de Windows puede convertir los tres primeros campos al ID de clase VST3 canónico antes de buscarlo en OSTFP. Aplica la conversión únicamente cuando el anfitrión indique ese orden. El verificador de conexiones VST3 compara el valor original con la clase cargada del mismo módulo.

El complemento VST3 de referencia comienza con entrada y salida de programa mono. También acepta entrada y salida de programa estéreo si el anfitrión negocia esa configuración. El detector auxiliar es mono en ambos casos. Para comparar un programa mono en un anfitrión que exporta en estéreo, envía el programa a la izquierda con ganancia unitaria, deja la derecha en silencio y verifica ambos canales. Guarda el preajuste y el proyecto nativos, cambia la ganancia, recupera el preajuste y vuelve a abrir el proyecto con la ruta del detector intacta.

```sh
python examples/sdk/tools-editing/check_shared_sidechain_hosts.py VST3_HOST VST3_MODULE CLAP_HOST CLAP_MODULE OUTPUT --daw-waves
python examples/sdk/tools-editing/check_vst3_sidechain_binding.py VST3_HOST VST3_MODULE VST3_GAIN_MODULE --windows-tuid RAW_WINDOWS_TUID
```

<a id="retain-sidechain-evidence-by-plug-in-format"></a>
#### Conservar la evidencia de sidechain por formato de plug-in

Guarde la captura común de CLAP y VST3 en shared y la captura de referencia AU en au. En shared incluya los archivos original, editado y restaurado, las dos salidas PCM de cada uno y report.json. En au incluya project.ostfp, observation.json y capture.f32le.

```sh
python examples/sdk/replay-sidechain-format-evidence.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --sidechain-format-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

El informe agrupa por formato el ID del puerto, el número de canales, los rechazos de vinculación, la identidad del estado guardado y la salida. Los hosts de referencia CLAP y VST3 de Windows procesaron el mismo detector de 512 fotogramas. Sus salidas tienen distinto número de canales y procesamiento de señal. Cambiar la ganancia de VST3 dejó CLAP intacto y reabrir el original restauró ambos. El ejemplo AU independiente vuelve a comprobar su captura de cuatro fotogramas y la ruta guardada. Estos registros cubren el procesamiento de referencia y la resolución de recursos. El siguiente ejemplo utiliza ambas capturas para crear un proyecto con los tres formatos.

<a id="share-one-detector-between-clap-vst3-and-au"></a>
#### Compartir un detector entre CLAP, VST3 y AU

Construye un OSTFP con un WAV de detección mono, tres rutas y un WAV de programa por dispositivo. El ejemplo de Python lee el estado guardado de los directorios de captura anteriores y produce cuatro archivos: el original, una edición de la ganancia del detector VST3, una edición independiente de la ganancia del detector AU y el original restaurado byte por byte. Cada edición reduce a la mitad la amplitud del detector en su ruta. El ejemplo de JavaScript vuelve a abrir los archivos y comprueba los rechazos de vinculación, los miembros intactos, los cambios de producción acotados y la salida calculada a partir de los WAV guardados.

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py SHARED_CAPTURE AU_CAPTURE OUTPUT
node examples/sdk/tools-editing/check-three-format-sidechain.mjs OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence OUTPUT
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Añadir `--clap HOST MODULE` y `--vst3 HOST MODULE` para hacer nuevas capturas con los hosts de referencia del ejemplo anterior. En macOS, `--au-probe HOST` utiliza la sonda AU del ejemplo de captura independiente. Si se omite la opción nativa de un formato, el informe omite su salida nativa. Este hito capturó CLAP y VST3 en Windows x64. Los valores AU coinciden muestra por muestra con la captura anterior de macOS, con ambos signos de cero considerados iguales. Quedan por comprobar una nueva ejecución de AU con el proyecto combinado y la temporización de callbacks en DAW independientes.

La matriz conserva la observación AU original, su proyecto y su PCM, así como las salidas independientes del proyecto combinado. Registra el sistema operativo y la arquitectura de la captura y las huellas de los binarios nativos. Tras mover la carpeta, vuelve a verificar las entradas archivadas, los manifiestos y el PCM sin cargar un complemento. Las comprobaciones combinada y separada pueden coexistir en una matriz. Una verificación correcta cubre las pruebas aportadas en esa ejecución. Consulta la lista de formatos nativos para saber cuáles se ejecutaron.

La ejecución de referencia en macOS guarda cuatro archivos OSTFP. Un receptor de Windows puede reabrir exactamente esos archivos con sus propias sondas de CLAP y VST3. La comparación vuelve a verificar ambas capturas, coteja cada archivo y sus pruebas anteriores de AU byte por byte y compara las muestras nativas de CLAP con una tolerancia absoluta de 0,0000002. La igualdad exacta del PCM se registra por separado. Al exigir Windows y macOS, la comprobación requiere CLAP y VST3 nativos en Windows y CLAP y AU nativos en macOS.

```sh
python examples/sdk/tools-editing/check_three_format_sidechain.py MAC_CAPTURE WINDOWS_CAPTURE --reopen --clap CLAP_HOST CLAP_MODULE --vst3 VST3_HOST VST3_MODULE
python examples/sdk/replay-sidechain-format-evidence.py MAC_CAPTURE --combined --peer WINDOWS_CAPTURE --windows-macos
```

<a id="measure-the-projected-clap-route-in-two-daws"></a>
##### Medir la ruta CLAP proyectada en dos DAW

Exporta una prueba de reproducción de 3.000 fotogramas a partir de los recortes de programa y detección CLAP de cuatro fotogramas del OSTFP compartido. La exportación repite los recortes e inserta un único intervalo de silencio de 137 fotogramas en el detector para detectar un desplazamiento de cuatro fotogramas. Importa los WAV en el fotograma 4.096 del proyecto y sigue la configuración anterior del adaptador. Usa una grabación posterior independiente junto con las capturas del procesador y del detector del adaptador. Esta prueba importa WAV en el DAW y mide el adaptador de referencia. El OSTFP original, VST3 y AU conservan sus comprobaciones separadas en los hosts de referencia.

```sh
python examples/sdk/tools-editing/check_combined_sidechain_daw.py prepare SOURCE.ostfp BUNDLE
python examples/sdk/tools-editing/check_combined_sidechain_daw.py check SOURCE.ostfp BUNDLE TRACE.json DETECTOR.f32le PROCESSOR.f32le DOWNSTREAM.f32le HOST_EXE MODULE HOST_PROJECT \
  --peer PEER_TRACE.json PEER_DETECTOR.f32le PEER_PROCESSOR.f32le PEER_DOWNSTREAM.f32le PEER_HOST_EXE PEER_MODULE PEER_PROJECT
```

Dos DAW en Windows x64 reprodujeron el material a 48 kHz con compilaciones distintas del adaptador. En el fotograma 5.120 del proyecto, el punto de automatización coincidió con el inicio de una llamada de 1.024 fotogramas en un DAW y con el inicio de un intervalo de procesamiento dentro de una llamada de 480 fotogramas en el otro. Cada grabación posterior coincidió byte por byte con la salida de su procesador. La diferencia respecto de cada referencia fue como máximo de 0,000000015 a escala completa.

<a id="retain-the-projected-daw-captures-in-the-acceptance-matrix"></a>
###### Conservar las capturas de DAW proyectadas en la matriz de aceptación

Añade el project.ostfp original, el comparison.json de ambos hosts y hosts.json al conjunto de WAV preparado. Utiliza los mismos metadatos primary y peer que en el ejemplo anterior de llamadas del DAW. Guarda trace.json, detector.f32le, processor.f32le y downstream.f32le en el subdirectorio de cada host.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --combined-sidechain-evidence COMBINED_CAPTURE --combined-sidechain-daw-evidence DAW_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La reverificación requiere el OSTFP original exacto de la comprobación de tres formatos. Regenera los dos WAV, comprueba los límites medidos de las llamadas y coteja el detector bruto y efectivo, la salida del procesador y la grabación posterior. Las huellas del host, del módulo y del proyecto guardado identifican las pruebas aportadas. Tras mover la carpeta, se usan esos identificadores y no se requieren ejecutables del host ni del complemento.

<a id="open-a-saved-native-sidechain-directly"></a>
##### Abrir directamente una cadena lateral nativa guardada

El receptor de referencia abre el OSTFP y utiliza el SDK para inspeccionar la cadena de dispositivos y la vinculación del detector, resolver el estado y los recursos WAV y situar las regiones de audio nativas en el reloj de la partitura. Indica la ruta y el puerto detector que comunica tu adaptador. Añade el host y el módulo CLAP para escuchar el compresor estéreo de referencia seleccionado. El receptor comprueba de nuevo el puerto activo, restaura el estado exacto y procesa desde memoria a partir del fotograma cero.

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID clap PLUGIN_ID PORT_ID --frames 3000 --clap HOST MODULE --output-pcm NEW.f32le
```

Este ejemplo prepara hasta un segundo de regiones nativas PCM16 a 44,1 o 48 kHz desde production.json. La escucha corresponde al dispositivo seleccionado. Hay adaptadores para el compresor CLAP de referencia, el efecto VST3 de referencia en Windows y el efecto AU de referencia en macOS. Una ruta desactivada aporta silencio aunque falte su fuente. Una vinculación ausente en una ruta activa, un puerto incorrecto y una región ajustada producen diagnósticos distintos antes de escuchar. El archivo original conserva sus bytes.

Para audicionar un OSTFP con un preset externo cotejado, agrega `--expected-sha256 ARCHIVE_SHA256 --external-preset ASSET_ID LOCAL_FILE` al comando. El receptor comprueba el OSTFP antes de leer el archivo local. Valida el hash declarado del preset y compara sus bytes con el estado vinculado del dispositivo seleccionado antes de cargarlo. El informe conserva la identidad del OSTFP y registra el preset, el dispositivo, la ubicación y el hash. Si falta el preset o difiere del estado, se detiene la audición.

El adaptador VST3 negocia los buses principal y auxiliar antes de procesar, lee de nuevo el estado guardado y procesa hasta 8.192 fotogramas en bloques de 127. El ejemplo de aceptación comprueba mono a 48 kHz y estéreo a 44,1 kHz con detector mono. Genera los OSTFP original y con la ganancia del detector editada, la salida Float32 intercalada y un registro para cada ejecución.

```sh
python examples/sdk/tools-editing/receive_ostfp_sidechain.py PROJECT.ostfp ROUTE_ID DEVICE_ID vst3 PLUGIN_ID PORT_ID --frames 720 --program-channels 1 --vst3 VST3_HOST VST3_MODULE --output-pcm NEW.f32le
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT
```

Añada la prueba de reapertura VST3 para registrar la entrada principal, la auxiliar y la salida principal activas, y leer el estado del componente después del renderizado. Cada OSTFP guardado se abre en dos procesos distintos del anfitrión de referencia. La comprobación exige identificadores de proceso distintos y la misma configuración de buses, los mismos bytes de estado y la misma salida Float32. La ejecución estéreo mide tres controles con el módulo activo. Intercambiar los canales principales, desconectar el detector o retrasarlo un fotograma cambia la salida.

```sh
python examples/sdk/tools-editing/check_vst3_archive_receiver.py VST3_HOST VST3_MODULE OUTPUT --reopen
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT --require-vst3-reopen --retain RELOCATED_EVIDENCE
```

El adaptador AU comprueba la señal principal, el detector y la salida mono a 44,1 y 48 kHz. Lee de nuevo la lista de propiedades restaurada y registra por separado la igualdad semántica y la igualdad de bytes. Compara la referencia de cuatro fotogramas con una captura nativa anterior de macOS y prepara proyectos originales y editados de 720 fotogramas a ambas frecuencias. Con el verificador de macOS, solicita nuevas renderizaciones en bloques de 512 y 257 fotogramas y compara sus bytes PCM. La evidencia conserva la medición anterior por separado del PCM recién calculado.

La comprobación estricta de ambas frecuencias exige las nueve pruebas nativas de AU. Verifica los dos buses de entrada y la frecuencia de salida, coteja las listas de propiedades devueltas con el estado AU guardado y repite la edición de ganancia del detector sobre el archivo original conservado. Para cada frecuencia y estado de edición, las dos particiones de bloques deben conservar el mismo proyecto y producir los mismos bytes PCM. El flujo de macOS registra el commit usado y la tarea de Windows coteja la evidencia descargada con ese commit y con el informe de verificación original.

```sh
python examples/sdk/replay-direct-sidechain-auditions.py DIRECT_AU_EVIDENCE --require-au-two-rate-native --source-commit COMMIT
python examples/sdk/check-sdk-adoption.py MATRIX --native-au-two-rate-evidence DIRECT_AU_EVIDENCE --source-commit COMMIT
```

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE NEW_OUTPUT --probe AU_PROBE
python examples/sdk/replay-direct-sidechain-auditions.py OUTPUT
```

Los mismos casos AU pueden exigir un preset externo autorizado explícitamente. El material declara por SHA-256 la lista binaria de propiedades capturada y conserva en el OSTFP el estado vinculado al dispositivo. Antes de reproducir se comprueba el rechazo de archivos ausentes o con bytes distintos. Con `--probe`, el host de referencia de macOS restaura el estado autorizado y verifica la lista de propiedades leída y el PCM a ambas frecuencias. Para verificar la captura, vuelve a autorizar `authorized-preset.plist` para cada caso. El estado y la declaración son datos sintéticos de aceptación.

```sh
python examples/sdk/tools-editing/check_au_archive_receiver.py PRIOR_AU_CAPTURE OUTPUT --required-external-preset --probe AU_PROBE
```

<a id="replay-retained-direct-auditions"></a>
###### Volver a verificar las escuchas directas guardadas

Coloca cada OSTFP original y su resultado en un directorio de caso. Guarda el JSON del receptor como receipt.json y el PCM medido como output.f32le. Para un caso de preparación, conserva el recibo preparado y reference.f32le. Los casos AU también necesitan el project.ostfp, observation.json y capture.f32le verificados anteriormente en au-prior.

```json
{
  "format": "OSTF-Direct-Sidechain-Auditions-1",
  "cases": ["clap-48000", "vst3-stereo", "au-reference"]
}
```

Guarda la lista como cases.json. La verificación reconstruye el puerto, el reloj, los recortes de origen, el estado y la ganancia del detector a partir del OSTFP original y compara el PCM con la referencia de la prueba. Las capturas nativas y el PCM de referencia calculado se identifican por separado. Para las capturas nativas se conservan el entorno y las identidades de los binarios.

```sh
python examples/sdk/replay-direct-sidechain-auditions.py CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --direct-sidechain-audition-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="reconstruct-the-selected-sidechain-through-native-host-apis"></a>
###### Reconstruir la cadena lateral seleccionada con las API nativas del host

Una integración puede abrir el OSTFP con el SDK y preparar el programa, el detector y el estado exacto del plug-in antes de editar una sesión del host. El ejemplo recibe un hash verificado del archivo y un puerto de detector observado por el host. El recibo identifica los dos WAV Float32 alineados, los bytes del estado y la ruta de origen. Lee el recibo al finalizar la preparación y verifica cada archivo antes de importarlo.

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE clap PLUGIN PORT --sha256 ARCHIVE_SHA256 --frames 3000 --output PREPARED
```

Importa ambas entradas en el fotograma y a la frecuencia indicados. Desconecta la salida audible del detector, restaura el estado del dispositivo y conecta el detector únicamente a la entrada auxiliar elegida. Su ganancia ya está aplicada al WAV. El host gestiona la confirmación y el deshacer. El OSTFP de origen conserva el proyecto completo.

En un host Windows x64, la integración creó una sesión mediante llamadas nativas de importación de audio, restauración de estado y enrutamiento. Las exportaciones con la ruta activa, desconectada, deshecha y reabierta en un proceso nuevo coincidieron con las referencias PCM derivadas del OSTFP y con las capturas equivalentes de DAWproject. El comando de apertura del host rechazó el OSTFP. La integración lo leyó mediante el SDK. La comprobación es una referencia sin conexión en tiempo real para la ruta seleccionada. [Ejemplo de preparación](../../../../examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py)

El plan de restauración editable entrega al anfitrión identificadores estables de pistas, dispositivo y puerto, dos entradas de audio preparadas, el estado exacto del dispositivo y una ruta auxiliar explícita. Importe ambas entradas con ganancia unitaria en el reloj del plan. Mantenga el detector fuera de la salida principal. Si hay una ruta auxiliar, conecte la declarada. Los WAV preparados ya reflejan el ajuste del detector y la colocación de las regiones. Antes de editar la sesión nativa, compruebe el plan y los medios con el OSTFP revisado y el puerto observado en el anfitrión receptor.

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000
python -B examples/sdk/tools-editing/stage_native_sidechain_restore.py SOURCE.ostfp ROUTE PORT_OBSERVATION.json STAGED --sha256 ARCHIVE_SHA256 --frames 3000 --verify
```

Cuando el anfitrión receptor informa de que el dispositivo nativo o el puerto auxiliar no está disponible, puede preparar un render conservado para el intervalo aislado de sidechain. La persona revisora usa los elementos devueltos por el ejemplo para vincular el OSTFP original, el plan de enrutamiento, los dos WAV de entrada, el estado nativo y el intervalo de fotogramas, y añade la identidad del WAV aprobado. Proporcione el resumen de la revisión por separado. El receptor comprueba las identidades, el formato del WAV y su duración antes de escribir un paquete con una sola fuente de reproducción. Conserva intactos el OSTFP original y las entradas nativas para restaurarlos más tarde en un anfitrión compatible. El ejemplo usa una revisión verificada junto al OSTFP original.

```sh
python -B examples/sdk/tools-editing/stage_native_sidechain_fallback.py SOURCE.ostfp PORT_OBSERVATION.json REVIEW.json RETAINED.wav STAGED --route ROUTE --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256 --unavailable device-unavailable --frames 3000
```

Antes de volver a la ruta nativa, escúchela por separado. La revisión comprueba los archivos de restauración guardados, el puerto observado, el estado leído del anfitrión y la escucha comparada con el audio conservado. La aprobación queda vinculada a los bytes exactos del proyecto preparado. Si el proyecto sigue vigente, el anfitrión puede aplicar el cambio en una sola acción deshacible. La fuente conservada sigue seleccionada hasta que el anfitrión confirma el cambio. La ventana revisada corresponde a una comparación sin conexión de la ruta seleccionada.

```sh
python -B examples/sdk/tools-editing/review_native_sidechain_resume.py STAGED PORT_OBSERVATION.json NATIVE_OBSERVATION.json PREPARED_PROJECT STATE_READBACK.bin NATIVE_AUDITION.wav --sha256 ARCHIVE_SHA256 --review-sha256 REVIEW_SHA256
```

Durante la reproducción puede usarse la escucha aprobada en un límite exacto de fotograma. El ejemplo de control comprueba el proyecto escuchado, la generación de reproducción y el fotograma de disponibilidad. El selector recibe las dos entradas estéreo ya alineadas y selecciona la nativa en el fotograma pedido solo si se publicó antes la disponibilidad para la generación actual. REAPER mantuvo activas ambas entradas durante un pase hacia adelante. Tanto las devoluciones de llamada de 144 como de 1.024 fotogramas cambiaron en el mismo fotograma interior. Los mensajes antiguos o tardíos dejaron seleccionada la ruta conservada. La captura registra la entrada seleccionada por fotograma por separado del PCM principal.

Una discontinuidad invalida la generación de reproducción anterior en el selector. Después del salto, publique de nuevo la disponibilidad con una generación más reciente antes del fotograma solicitado. La prueba de salto hacia atrás deja visible una publicación antigua en una ejecución y publica una nueva en otra. El verificador reproduce el salto observado, la entrada seleccionada por fotograma y la referencia conservada del máster desde otro directorio.

```sh
python -B examples/sdk/replay_sidechain_seek_boundary.py STAGED HOST_CAPTURE
```

El selector nativo de sidechain en C++ recibe la confirmación de disponibilidad desde una cola de capacidad limitada entre los hilos de control y audio. Aplica la selección en el fotograma exacto del proyecto, incluso dentro de un bloque. Un salto sin una nueva generación invalida la aprobación pendiente. La prueba independiente ejecuta un compresor y un selector con el mismo material y bloques de 144 y 1.024 fotogramas, comprueba cada fotograma de salida y cuenta las llamadas al montón de C++ en el hilo de procesamiento. Los tiempos corresponden a ese proceso independiente en el equipo medido. Los plazos de las devoluciones de llamada de la DAW y el montón de C requieren mediciones propias.

```sh
cmake -S sdk/portable-dsp -B BUILD -DPORTABLE_DSP_BUILD_TESTS=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_prepared_heap --output-on-failure -V
```

La prueba CLAP independiente ejecuta el selector C++ en una devolución de llamada de la DAW. Usa la línea de tiempo en segundos del proyecto y mantiene la fuente de reserva si ese reloj falta. El parámetro arma un fotograma del proyecto tras la revisión de control y caduca cuando cambia la generación de reproducción. Las sondas opcionales de CRT de depuración y QPC miden la devolución de llamada del adaptador nativo. Los cambios de E/S corresponden a todo el proceso anfitrión durante los intervalos medidos. El compresor anterior y el motor de audio completo se miden por separado.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED HOST_CAPTURE --start-frame 48000 --boundary-frame 49333
```

Compare la captura del máster y la de la pista después del selector en un segundo anfitrión con el mismo binario CLAP. A 48 kHz, las llamadas de 1024 y 480 fotogramas seleccionaron el audio nativo en el fotograma 49 333 del proyecto. Sin una solicitud de activación, ambas conservaron el audio de respaldo. Los dos puntos de observación entregaron el mismo PCM Float32 en 3000 fotogramas. Los tiempos de las llamadas y la actividad de E/S del proceso se midieron por separado.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED MASTER_CAPTURE --peer-track-capture TRACK_CAPTURE --start-frame 48000 --boundary-frame 49333
```

Para una captura con retroceso, el verificador comprueba el registro del salto con el reloj observado y su nueva generación. En el anfitrión de 480 fotogramas, saltar al fotograma 12 000 invalidó la solicitud anterior. Una nueva solicitud seleccionó el audio nativo en el fotograma 49 333. Sin renovar la solicitud, continuó el audio de respaldo. Ambos casos coincidieron con el PCM de referencia.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED SEEK_CAPTURE --post-selector-trace --require-backward-seek --start-frame 48000 --boundary-frame 49333
```

Ajuste a cero el fotograma de activación del módulo de prueba para cancelar una conmutación pendiente. Si el audio ya ha conmutado, sigue por la ruta nativa durante la generación de reproducción actual.

Para verificar una cancelación, grabe una pasada continua manteniendo la solicitud y otra retirándola antes de su límite. La reproducción de la prueba verifica los comprobantes de las órdenes del anfitrión, las decisiones de espera y cancelación, la generación de reproducción y el PCM capturado.

```sh
python -B examples/sdk/replay-sidechain-clap-handoff.py STAGED CANCELLATION_CAPTURE --post-selector-trace --require-cancellation --start-frame 48000 --boundary-frame 49333
```

Para atribuir esperas, guarde en cada fase los intervalos del planificador decodificados por separado como scheduler-waits.json. Incluya solo intervalos en estado de espera. El tiempo listo para ejecutar y las esperas de hilos de fondo quedan fuera del total. El verificador exige cobertura de los hilos de llamada y calibración, cero eventos perdidos y solapamiento con la pausa conocida. Sin captura informa not-measured. Determinar la causa de la espera requiere evidencia adicional.

```text
format          "OSTF-SchedulerWaits-1"
clock           "windows-qpc"
frequencyHz     integer
processId       integer
capturedQpc     [firstTick, lastTick]
coveredThreads  [threadId, ...]
lostEvents      0
waits           [[threadId, startTick, endTickExclusive], ...]
```

<a id="replay-the-native-host-saves"></a>
###### Comprobar los archivos guardados por el host nativo

Conserva juntos el OSTFP de origen, los archivos preparados y el recibo de preparación. Añade el proyecto del host y el WAV Float32 de cada fase. Para la reapertura, usa un proceso nuevo. La observación de rutas usa los campos de fase descritos más abajo para el receptor de DAWproject. En este caso, las cuatro fases tienen un dispositivo y la salida principal del detector está desconectada.

```text
source.ostfp
{program,detector}.wav
device-state.bin
receipt.json
routing.json
{active,detached,undo,reopened}.project
{active,detached,undo,reopened}.wav

routing.json:
  format = "OSTF-NativeSidechainHostRouting-1"
  preparation = {byteLength, sha256} of receipt.json
  archive, clock = values from receipt.json
  host = {name, version, os, architecture}
  phases = {active, detached, undo, reopened}
```

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-host-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

La comprobación vuelve a generar los dos WAV, el estado y el recibo a partir del OSTFP. Compara las cuatro exportaciones con la referencia sin efecto o con la cadena lateral activa, y vincula cada observación con el proyecto y el WAV exactos. El verificador conserva los proyectos nativos como archivos opacos. [Ejemplo de comprobación](../../../../examples/sdk/replay-native-sidechain-host.py)

Para preparar un proyecto con un preset externo cotejado, añade `--external-preset ASSET_ID LOCAL_FILE` al comando de preparación y proporciona la misma autorización al reproducir la evidencia. El recibo registra el ID del preset, el ID del dispositivo, la ubicación y el hash. Conserva la ruta autorizada en la configuración local del host receptor. Los archivos preparados contienen el estado guardado del dispositivo y las dos entradas de audio. La repetición vuelve a cotejar el manifiesto, el estado, el recibo y las entradas antes de interpretar las capturas.

El [material grabado de sidechain](../../../../examples/sdk/fixtures/reviewed-sidechain-preset-host-acceptance.zip) contiene las capturas sin conexión de un DAW Windows en cuatro etapas: ruta activa, desconexión, deshacer y reapertura en un proceso nuevo. En cada etapa coincidieron los 2.400 fotogramas estéreo a 48 kHz. Los hashes de los contenedores WAV variaron. Para repetir este caso sintético, descomprime el archivo y pasa `--external-preset reviewed-preset DIRECTORY/device-state.bin`. El preset seleccionado explícitamente y el estado vinculado contienen los mismos bytes en este caso.

El [material VST3 del DAW](../../../../examples/sdk/fixtures/reviewed-vst3-preset-host-acceptance.zip) añade un programa mono, un detector mono y una salida mono asignada a la izquierda de la captura estéreo. Coinciden 2.400 fotogramas a 48 kHz con la ruta activa, desconectada, tras deshacer y al reabrir en otro proceso. El mismo comando de repetición del host acepta su `device-state.bin` sintético como preset autorizado. La [audición VST3 de referencia](../../../../examples/sdk/fixtures/reviewed-vst3-preset-audition.zip) registra el estado y el PCM coincidentes de dos procesos con programa estéreo y detector mono. Su repetición directa autoriza el archivo de un caso mediante `--external-preset CASE ASSET_ID LOCAL_FILE`.

En la cadena lateral CLAP de referencia, indica el ID del grafo guardado con la opción de grafo DSP del comando que prepara la entrada nativa. La reproducción localiza el documento complementario en el OSTFP original y recalcula las referencias con el detector activo y en silencio. En un DAW de Windows x64 a 48 kHz, los 3000 fotogramas estéreo de cada etapa coincidieron byte a byte: conexión, desconexión, deshacer y reapertura. El SDK prepara las entradas y el DAW reconstruye un proyecto nativo. La captura corresponde al máster antes de la salida al dispositivo.

Para la prueba VST3 con canales distintos, conserve las observaciones de la señal principal estéreo y del detector mono del anfitrión independiente, junto con los bytes de estado del componente y del controlador de cada fase. La comprobación estricta verifica el punto de toma guardado, exige un proceso nuevo al reabrir y compara directamente las exportaciones activa, deshecha y reabierta con la salida medida del anfitrión de referencia. El registro identifica el módulo exacto que usaron ambos anfitriones. La comparación usa proyectos guardados y exportaciones sin conexión.

```sh
python examples/sdk/replay-native-sidechain-host.py CAPTURES --require-vst3-stereo --retain RELOCATED_EVIDENCE
```

Algunos anfitriones VST3 solicitan el mismo número de canales para las entradas principal y auxiliar. El módulo de prueba puede recibir el detector mono en el primer canal de una entrada auxiliar estéreo y silencio en el segundo. Active la opción de compilación del detector con relleno y deje el segundo pin auxiliar sin conectar. Si llegan muestras distintas de cero a ese pin, el módulo se niega a procesar antes de escribir en la salida. El OSTFP sigue describiendo un único detector mono, por lo que ambos proyectos receptores usan los mismos archivos de programa y detector. La verificación compara cada anfitrión con la referencia medida con su propio módulo y luego coteja las cuatro capturas estéreo.

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_PADDED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py MONO_RECEIVER --peer PADDED_RECEIVER --compare-detector-transports
```

Para probar el mismo binario, active la opción de compilación del detector duplicado. El segundo canal auxiliar debe estar en silencio durante todo el bloque o coincidir exactamente con el primero. Una señal independiente se rechaza antes del procesamiento. Configure OSTF_VST3_SIDECHAIN_INPUT_DIR en un directorio nuevo para cada ejecución y conserve las muestras entrelazadas del programa y del detector junto con los registros de llamadas. La verificación coteja las muestras con el OSTFP guardado y compara las cuatro fases de los proyectos receptores. La captura utiliza una compilación de prueba instrumentada.

Para comprobar por separado el uso de recursos de la función de retorno, active `OSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR` y `OSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK`, desactive `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE`, y compile con la CRT compartida de depuración de MSVC. Ejecute `ctest -C Debug -R ostf_vst3_sidechain_detector_process --output-on-failure` en el directorio de compilación. En el host de referencia para Windows x64, las configuraciones silenciosa y duplicada coincidieron byte a byte con la PCM mono. A 44,1 y 48 kHz, no se registraron asignaciones ni liberaciones de la CRT de depuración en el hilo de audio ni aumentos de los contadores de E/S del proceso. El control positivo registró una asignación, una liberación y una lectura síncrona a cada frecuencia. La planificación en un DAW real, las esperas bloqueantes y la salida física requieren pruebas aparte.

El paquete de aceptación de reproducción por software en Windows reproduce capturas de dos DAW con el mismo binario VST3 a 44,1 kHz. El verificador comprueba la entrada estéreo, el detector y la continuidad de la reproducción. La salida izquierda coincide byte a byte en los 28 669 fotogramas compartidos. El cuerpo del procesador tardó como máximo 3,3 microsegundos con relleno silencioso y 10,0 con el detector duplicado. Las pruebas de plazos del dispositivo y de salida física son independientes.

La traza estéreo añade un archivo PCM para el canal derecho, con los mismos límites de bloque que el izquierdo. El paquete verifica ambos canales con reproducción por software a 44,1 kHz y con dispositivo a 48 kHz. A 48 kHz ambos DAW coincidieron byte a byte con la referencia durante 32 765 fotogramas desde el principio. El verificador comprueba el registro del dispositivo y rechaza capturas derechas ausentes, recortadas o alteradas. La captura se hace a la salida del plug-in antes del mezclador y del dispositivo.

El paquete de Windows verifica la captura VST3 y la captura WASAPI de la misma reproducción y del mismo proceso. A 48 kHz, Transit coincidió en los 32 765 valores de cada canal y en los bytes del izquierdo. En REAPER, la salida maestra coincidió en valores con la del procesador, pero la captura del proceso presentó diferencias. Una repetición coincidió con una ganancia inicial lineal de 512 fotogramas y ganancia unitaria después. Se registra como diagnóstico y la comparación estricta sigue fallando. Se indican por separado las marcas de paquetes, los valores y la identidad binaria.

```sh
cmake -S sdk/cpp -B BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_HEADERS -DOSTF_CPP_VST3_SIDECHAIN_DUPLICATED_DETECTOR=ON -DOSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON
python examples/sdk/replay-native-sidechain-host.py FIRST_RECEIVER --peer SECOND_RECEIVER
```

<a id="reopen-a-native-vst3-sidechain"></a>
###### Volver a abrir una cadena lateral VST3 nativa

Los mismos comandos de preparación y comprobación admiten el ejemplo de referencia VST3 estéreo. El adaptador traduce el identificador de clase canónico al del host, restaura el estado del componente y comprueba sus bytes después de guardar. El host puede encapsular los bytes del componente y del controlador en su propio proyecto. Registra en la observación de enrutamiento la identidad de los bytes originales del componente.

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --output PREPARED
python examples/sdk/replay-native-sidechain-host.py CAPTURES
```

La referencia VST3 con la ruta desconectada conserva la ganancia guardada y recibe un detector silencioso. Un host Windows x64 a 48 kHz coincidió con las referencias conectada y desconectada dentro de la tolerancia Float32 durante 720 fotogramas. La misma prueba cubrió deshacer y reabrir en un proceso nuevo. Cada fase conservó la identidad del componente VST3 y una captura independiente del proceso en tiempo real.

<a id="prepare-a-reference-preset-and-verify-a-mono-vst3-host"></a>
###### Preparar un preset de referencia y verificar un host VST3 mono

Para el dispositivo VST3 de referencia, solicita un archivo de preset cuando el host importe el estado mediante su API de presets. Las entradas preparadas conservan los bytes originales del componente. El preset encapsula los dos bloques de estado idénticos de este dispositivo y su hash queda registrado en el recibo de preparación.

```sh
python examples/sdk/tools-editing/prepare_native_sidechain_host_inputs.py SOURCE.ostfp ROUTE DEVICE vst3 CLASS_ID PORT --sha256 ARCHIVE_SHA256 --frames 720 --channels 1 --reference-vst3-preset --output PREPARED
```

Usa una fuente mono para un host con disposición mono. Para presentar la salida mono a la izquierda en una captura estéreo, declara la asignación indicada y conserva el lado derecho en silencio. Comprueba que el panorama guardado y el enrutamiento se mantengan tras deshacer y volver a abrir.

```text
routing.json:
  hostOutputLayout = "mono-to-left"
```

El segundo DAW externo Windows x64 usó un OSTFP mono de prueba con el mismo estado de componente VST3 que la prueba estéreo. Su adaptador guardó los ajustes importados como una edición reversible antes de desconectar el detector en una segunda edición. La lectura del estado y el PCM del máster y del proceso se comprobaron después de cada fase guardada.

<a id="compare-real-time-process-output-with-the-same-ostfp"></a>
###### Comparar la salida del proceso en tiempo real con el mismo OSTFP

Añade una captura de proceso y su recibo para cada fase, además de un registro de reproducción que identifique la observación de rutas guardada. Los archivos son opcionales como conjunto. El fotograma inicial es un desplazamiento dentro de la captura e incluye cualquier silencio inicial. El reloj de la canción se conserva.

```text
{active,detached,undo,reopened}-process.f32le
{active,detached,undo,reopened}-process.json
playback.json:
  format = "OSTF-NativeSidechainHostPlayback-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of saved native project
    pcm = {byteLength, sha256} of process Float32 PCM
    capture = {byteLength, sha256} of process JSON receipt
    startFrame = index of the first selected song frame in captured PCM
process JSON receipt:
  {processId, sampleRateHz, channels, frames, packets, discontinuities, timestampErrors}
```

Ejecuta el mismo comando de comprobación del host. Verifica que el PCM estéreo sea continuo a la frecuencia declarada, compara las cuatro ventanas alineadas con las referencias OSTFP y exige un ID de proceso distinto para la captura de reapertura. La prueba de bucle de Windows x64 comprueba la salida en tiempo real. Las asignaciones de memoria, la E/S bloqueante y los plazos de la función de procesamiento requieren instrumentación independiente.

Si el recibo incluye el reloj de paquetes de WASAPI, la comprobación verifica que las filas cubran el PCM capturado y relaciona los extremos de la ventana con las marcas de tiempo de los paquetes. Distingue las posiciones de fotograma del dispositivo que no están disponibles de las marcas de tiempo que avanzan. El reloj de paquetes y el audio real se comprueban por separado. [Verificador del reloj de paquetes](../../../../examples/sdk/check-wasapi-packet-clock.py)

En una prueba de reapertura en Windows x64, tres procesos nuevos iniciaron la reproducción inmediatamente tras la señal de que la captura estaba lista. Dos capturas solo contenían ceros y la otra difería de la referencia. Al esperar un segundo tras la misma señal, las tres capturas coincidieron. Los seis recibos indicaron cero discontinuidades y errores de marca de tiempo. Esta observación corresponde al host y a la configuración de captura evaluados.

<a id="replay-a-second-host-with-a-timeline-aligned-master-capture"></a>
###### Comprobar un segundo host con la captura máster alineada a la línea de tiempo

Un adaptador del host puede recoger su PCM máster en una posición conocida de la línea de tiempo. Conserva las mismas entradas preparadas y los cuatro proyectos nativos guardados. Usa Float32 estéreo sin encapsular para la ventana del máster, desde la posición declarada del host. El observador del proceso registra su propia captura y su desplazamiento inicial.

```text
{active,detached,undo,reopened}-master.f32le
routing.json:
  format = "OSTF-NativeSidechainLiveRouting-1"
  hostStartFrame = host placement in frames
  phases.*.pcm = {byteLength, sha256} of the timeline-aligned master PCM
```

Usa los demás campos de enrutamiento y reproducción del ejemplo anterior. La comprobación compara la ventana completa del máster directamente con la referencia OSTFP y verifica por separado la captura del proceso.

```sh
python examples/sdk/replay-native-sidechain-live-import.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-live-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

Dos DAW independientes de Windows x64 restauraron la misma cadena lateral CLAP estéreo desde el mismo OSTFP mediante operaciones nativas del host. En el segundo host, la posición guardada del clip era el fotograma 4096. Las capturas del máster y del proceso coincidieron con los 3.000 fotogramas de referencia en cada fase. La observación cubre la coincidencia del audio y el enrutamiento declarado por el host para la ruta elegida.

<a id="observe-clap-sidechain-callback-resources"></a>
###### Observar el uso de recursos en la cadena lateral CLAP

Compila el ejemplo CLAP y el host en MSVC Debug con el CRT de depuración compartido. Activa `PORTABLE_DSP_CLAP_SIDECHAIN_PROCESS_CHECK=ON` al configurar el ejemplo y ejecuta las pruebas indicadas.

```sh
ctest --test-dir CLAP_BUILD -C Debug -V -R portable_dsp_clap_sidechain_process
```

El host de referencia comprueba que puede observar asignaciones y liberaciones al activar y desactivar el módulo cargado. Una lectura síncrona del módulo comprueba el contador de E/S del proceso. Después compara 512 devoluciones de llamada consecutivas por caso con un compresor de referencia directo, con una entrada principal estéreo, un detector mono y cambios de parámetros dentro de los bloques. Se observa cada llamada por separado. La prueba abarca la actividad del CRT de depuración compartido en el hilo de la llamada y los cambios en los contadores de E/S del proceso. Los plazos del dispositivo, las llamadas en DAW independientes, otros asignadores y el bloqueo fuera de esos contadores requieren pruebas separadas.

<a id="observe-vst3-sidechain-callback-resources"></a>
###### Observar el uso de recursos en la cadena lateral VST3

Compila el módulo de prueba VST3 de C++ y su herramienta de verificación en MSVC Debug con el CRT de depuración compartido. Activa el módulo y la prueba de procesamiento al configurar CMake.

```sh
cmake -S sdk/cpp -B VST3_BUILD -DOSTF_CPP_BUILD_VST3_TEST_FIXTURES=ON -DOSTF_CPP_VST3_SIDECHAIN_PROCESS_CHECK=ON -DOSTF_CPP_VST3_SDK_ROOT=VST3_SDK
cmake --build VST3_BUILD --config Debug --target ostf_vst3_fixture_probe ostf_vst3_sidechain_fixture
ctest --test-dir VST3_BUILD -C Debug -V -R ostf_vst3_sidechain
```

La herramienta calibra el contador del montón creando y liberando la clase de audio seleccionada. Calibra el contador de E/S con una lectura síncrona. Después ejecuta el módulo VST3 con señal principal estéreo, detector mono y un último bloque corto. A 44,1 y 48 kHz compara las 512 llamadas con la ganancia y la respuesta esperadas, comprueba que se conservan los búferes de entrada e informa del uso de recursos. El módulo prueba el contrato de buses y procesamiento VST3 con una respuesta de ganancia sencilla. Los plazos del dispositivo, las llamadas en DAW independientes y los recursos fuera de los contadores requieren mediciones por separado.

La prueba adicional detiene y vuelve a preparar el mismo componente a la misma frecuencia. La segunda pasada solo cambia el tamaño de bloque a 127 cuadros. En Windows x64, a 44.1 kHz coincidieron byte a byte 32,765 cuadros con bloques de 64 y 127. A 48 kHz coincidieron 131,069 cuadros con bloques de 256 y 127. Las llamadas medidas registraron cero operaciones de memoria en el CRT de depuración compartido y cero incrementos de E/S en ambas pasadas. La tarea de distribución de Windows conserva ambas capturas PCM y los contadores medidos a cada frecuencia.

```sh
ctest --test-dir VST3_DEBUG_BUILD -C Debug -R '^ostf_vst3_sidechain_partition_' --no-tests=error --verbose
```

<a id="verify-the-windows-callback-evidence-bundle"></a>
###### Verificar el paquete de evidencias de las llamadas de Windows

La tarea de distribución de Windows ejecuta ambas sondas de referencia a 44.1 y 48 kHz. El recibo registra el commit de origen, la plataforma, la configuración, el número de callbacks, los recursos observados y los SHA-256 de las dos sondas, ambos complementos y sus resultados. Con `--vst3-partitions`la repetición calcula de forma independiente el PCM planar Float32 esperado, compara cada partición guardada y comprueba las mediciones de recursos y el número de callbacks. El formato anterior del recibo se puede verificar sin esta opción.

```sh
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --clap-bin CLAP_DEBUG --vst3-bin VST3_DEBUG --source-commit COMMIT --vst3-partitions
python examples/sdk/check-sidechain-process-evidence.py EVIDENCE --verify --vst3-partitions
```

<a id="compare-independent-daw-exports-against-the-vst3-partition-reference"></a>
###### Comparar las exportaciones de un DAW independiente con la referencia de particiones VST3

Prepara exactamente el canal izquierdo del programa y el detector mono empleados por la sonda. Envía el programa a la instancia VST3 mono y el detector solo a la entrada auxiliar. Panoramiza la salida mono totalmente a la izquierda del máster estéreo. Mantén la ganancia unitaria y exporta WAV Float32 a la frecuencia del caso de prueba, en el intervalo exacto y sin fades, dither ni normalización. Exporta abriendo el proyecto en dos procesos distintos.

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 --exports FIRST.wav REOPENED.wav
```

Pasar `--peer` con otro directorio de prueba y sus dos exportaciones para comparar el PCM decodificado entre hosts. La herramienta comprueba las entradas y los cuatro WAV frente a la misma referencia antes de comparar los hashes de PCM.

```sh
python examples/sdk/check-vst3-sidechain-host-exports.py FIXTURE --evidence EVIDENCE --rate 44100 \
  --exports FIRST.wav REOPENED.wav --peer PEER_FIXTURE PEER_FIRST.wav PEER_REOPENED.wav
```

Dos DAW independientes en Windows x64 usaron el mismo binario VST3 y coincidieron exactamente con la referencia izquierda en 32,765 cuadros a 44.1 kHz y 131,069 a 48 kHz. El canal derecho quedó en silencio. El PCM decodificado coincidió byte a byte antes y después de reabrir y entre ambos hosts en cada frecuencia. El segundo host también guardó sin la ruta de detección a 48 kHz, deshizo la edición y exportó la ruta restaurada. Las muestras coincidieron con el proyecto activo reabierto. Estas mediciones abarcan el audio sin conexión. Los plazos de callback, las asignaciones de memoria y las salidas físicas tienen pruebas propias.

Registra las identidades de ambos hosts y del módulo cargado, el encaminamiento observado y los hashes del proyecto nativo y los WAV en `capture.json`. El ejemplo usa directorios separados `first` y `peer` con subdirectorios para ambas frecuencias y sus archivos de entrada, proyecto y exportación. Guarda el recibo de referencia verificado en `probe` y los proyectos desconectado y restaurado, junto con el WAV restaurado, en `undo`. La comprobación vincula la ruta declarada por el host con los bytes del proyecto correspondiente y vuelve a cotejar el audio sin ejecutar un DAW.

```sh
python examples/sdk/replay-vst3-sidechain-host-pair.py CAPTURE --retain RETAINED
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-host-pair RETAINED --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

Si la compilación incluye cambios locales, indica el commit base y añade la opción siguiente. La verificación coteja los registros y binarios conservados con el comprobante sin cargar los complementos. El comprobante cubre los dos módulos de referencia y los contadores observados.

```text
--local-changes
```

Para incluir este paquete en una matriz de adopción del SDK, indica su directorio al crear la matriz. Al trasladar la matriz resultante se conservan las cuatro observaciones y las huellas de sus archivos.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --windows-sidechain-process-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La comparación de distribución entre sistemas descarga por separado el paquete de Windows y exige que su commit y arquitectura coincidan con los de la matriz de Windows. Registra el resultado en la captura de Windows. Las pruebas portables comunes y las mediciones de recursos de las llamadas en Windows se pueden verificar individualmente.

<a id="trace-the-vst3-processor-during-daw-playback"></a>
###### Medir el procesador VST3 durante la reproducción en el DAW

Compila el módulo de prueba de cadena lateral para Windows con `OSTF_CPP_VST3_SIDECHAIN_HOST_TRACE=ON`. Sitio `OSTF_VST3_SIDECHAIN_TRACE_DIR` a un directorio vacío existente, carga el módulo y reproduce la ruta mono desde el fotograma cero del proyecto. Usa un motor de audio por software y descarga el procesador al detener la reproducción. El módulo de prueba opcional registra una traza de tamaño limitado y el PCM del canal cero durante el procesamiento, y escribe ambos al desactivarse.

```sh
python examples/sdk/check-vst3-sidechain-callback-trace.py EVIDENCE HOST_OBSERVATION TRACE_MODULE TRACE.json TRACE.f32le
```

En un DAW Windows x64 con reproducción por software, el PCM del procesador coincidió byte por byte con la referencia en 32 765 fotogramas a 44,1 kHz y 131 069 a 48 kHz. Las posiciones del proyecto fueron continuas. Se registraron 70 llamadas de 470 o 471 fotogramas y 256 llamadas de 512 fotogramas, respectivamente. Las llamadas más largas duraron 25,0 y 27,6 microsegundos. Todas terminaron dentro de la duración de su bloque. Se mide el cuerpo del procesador y se informa por separado del intervalo entre inicios. La devolución de llamada completa del host, la actividad de memoria dinámica y E/S y la salida física requieren pruebas independientes.

Para incluir ambas frecuencias en una matriz portátil, coloca el módulo instrumentado en la raíz de la captura y guarda los bytes originales del proyecto de cada frecuencia como `first.project`. Guarda la observación del host, los dos WAV de entrada y la traza siguiendo esta estructura. Coloca el comprobante de referencia y sus archivos originales en `probe/`.

```text
CAPTURE/
  ostf_vst3_sidechain_fixture.vst3
  probe/
    receipt.json
    ...
  44100/ and 48000/ (same layout)
    first.project
    host-observation.json
    program.wav
    detector.wav
    trace/
      vst3-sidechain-0.json
      vst3-sidechain-0.f32le
```

```sh
python examples/sdk/replay-vst3-sidechain-playback.py CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-playback CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La verificación coteja el proyecto y el módulo con sus identificadores registrados, los WAV con las entradas de prueba y la temporización y el PCM con la traza y la referencia. Una llamada que supere la duración de su bloque hace fallar la prueba. El verificador lee los archivos conservados sin abrir el host ni cargar el módulo. La exportación sin conexión y la opción Deshacer tienen sus propias entradas en la matriz.

<a id="compare-device-playback-with-wasapi-loopback"></a>
###### Comparar la reproducción en un dispositivo con el retorno WASAPI

Captura el mismo material de prueba mediante un dispositivo de salida a 48 kHz. Antes de reproducir, inicia el observador WASAPI para el PID del DAW con registro del reloj de paquetes. Detén el transporte después de superar el final del material. Conserva la traza del procesador, la observación del host, el proyecto nativo, el comprobante de captura del proceso y el PCM estéreo. Con un dispositivo aislado, el mismo observador también permite registrar su salida para compararla por separado.

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5800 > CAPTURE/process.json
python examples/sdk/check-vst3-sidechain-wasapi.py CAPTURE REFERENCE TRACE_MODULE NATIVE_PROJECT
```

```text
CAPTURE/
  host-observation.json
  process.json
  process.f32le
  endpoint.f32le (with --isolated-endpoint-output)
  trace/
    vst3-sidechain-0.json
    vst3-sidechain-0.f32le
```

La comparación alinea el primer fotograma no nulo tras el silencio inicial y comprueba toda la ventana de referencia, incluido el canal derecho silencioso y la cola. Comprueba el PID, el reloj de muestras, la identidad del proyecto y los indicadores de los paquetes que se solapan con la ventana. Para que la captura del proceso pase, se exige PCM izquierdo idéntico byte por byte, silencio a la derecha, material completo y llamadas dentro de la duración de su bloque. Las diferencias del dispositivo se informan por separado.

En una captura de un DAW Windows x64 a 48 kHz, el procesador VST3 y el retorno del proceso coincidieron con los 131 069 fotogramas de referencia. La llamada más larga duró 17,3 microsegundos entre 274 llamadas de 480 fotogramas. En la primera captura coincidió la salida del procesador, pero faltaron los últimos 8 544 fotogramas en el retorno del proceso. La captura simultánea del dispositivo en el ensayo satisfactorio difirió de la referencia y registró una discontinuidad de paquetes dentro de la ventana. Estas observaciones abarcan señales digitales y tiempos del procesador. La salida acústica y los plazos de extremo a extremo del host requieren mediciones independientes.

<a id="distinguish-endpoint-level-from-missing-frames"></a>
###### Distinguir el nivel del dispositivo de los fotogramas ausentes

Genera los WAV con marcadores de posición y utilízalos en la misma ruta mono de programa y detector a 48 kHz. Mantén la ganancia del procesador de prueba en 0,35. Registra el retorno del proceso, el retorno del dispositivo aislado, la traza VST3 y los niveles del dispositivo y la sesión. Cada secuencia de signos de 128 fotogramas identifica una posición con independencia del nivel del dispositivo.

```sh
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-vst3-sidechain-marked-wasapi.py CAPTURE --verify TRACE_MODULE NATIVE_PROJECT
```

La comparación indica las posiciones de los marcadores en ambas capturas. Si el desplazamiento del dispositivo es constante, coteja cada fotograma con el nivel registrado usando una tolerancia absoluta de 2⁻²⁴. En un ensayo satisfactorio a 48 kHz en Windows x64 coincidieron todos los fotogramas a −21,6058 dB, con un error máximo de 1,21 × 10⁻⁹. Al repetir, la salida VST3 coincidió con la referencia, pero se midieron desplazamientos de −960 fotogramas en el retorno del proceso y de −864 en el del dispositivo. El dispositivo indicó discontinuidades en ese intervalo. Los resultados del proceso y el dispositivo se evalúan por separado. Las mediciones identifican desplazamientos en las capturas digitales. Su causa permanece sin determinar.

Para conservar la comparación, crea dos directorios de captura llamados `intact` y `shifted`. Conserva los WAV generados, las dos señales de retorno y el comprobante de captura, la observación del host y la traza del procesador en cada directorio. Guarda cada proyecto original como `first.project` junto a su captura. Guarda el módulo instrumentado en el directorio raíz del par.

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi PAIR
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La verificación comprueba ambos resultados. En el ensayo con desplazamiento, la marca temporal del paquete del proceso avanzó 960 fotogramas de más con respecto a la longitud del paquete anterior, sin indicador de discontinuidad. La posición del dispositivo avanzó 864 fotogramas con un indicador de discontinuidad. Los saltos correspondieron a los desplazamientos observados en las dos grabaciones. Cerca de ambos intervalos, las llamadas VST3 comenzaron con unos 10 ms de separación y su PCM coincidió con la referencia. El resultado satisfactorio de la verificación valida las mediciones conservadas, incluido el ensayo de reproducción fallido.

<a id="compare-the-same-device-fixture-in-two-daws"></a>
###### Comparar el mismo material de prueba en dos DAW

Usa el mismo módulo instrumentado y los mismos WAV en ambos DAW. Registra los proyectos nativos originales y las identidades de los ejecutables. Si el transporte aplica un fundido inicial, añade silencio antes del primer fotograma de la fuente y registra su posición en `projectStartFrame` en la observación del host. El procesador debe avanzar de forma continua durante toda la ventana de referencia. Las llamadas posteriores a esa ventana pueden corresponder al transporte detenido.

```sh
python examples/sdk/compare-vst3-sidechain-marked-wasapi-hosts.py TRACE_MODULE \
  --first FIRST_CAPTURE FIRST_PROJECT FIRST_DAW_EXE \
  --peer PEER_CAPTURE PEER_PROJECT PEER_DAW_EXE
```

Con la fuente en el fotograma cero, el segundo DAW coincidió en el procesador, pero ambos retornos mostraron un fundido inicial lineal de 512 fotogramas. Con 4 096 fotogramas de silencio inicial en ese DAW, los dos DAW de Windows x64 coincidieron en los 131 069 fotogramas del procesador y el retorno del proceso. Las capturas digitales del dispositivo coincidieron dentro de la tolerancia al nivel observado. La comparación al mismo nivel exige la referencia completa y rechaza el caso del fundido aunque se explique con una rampa de un bloque. Los resultados corresponden al dispositivo y a los ajustes de transporte probados. Las garantías generales de tiempo real requieren pruebas adicionales.

Para volver a comprobar las pruebas en otro entorno, guarda las capturas satisfactorias en `first` y `peer`y la captura independiente del fundido de inicio del segundo DAW en `start-fade`. Usa la misma estructura que para el par anterior y guarda cada proyecto nativo original como `first.project`. Los ejecutables permanecen con sus propietarios. La verificación utiliza las identidades registradas durante la captura.

```sh
python examples/sdk/replay-vst3-sidechain-marked-wasapi.py HOST_CAPTURES --two-hosts
python examples/sdk/check-sdk-adoption.py MATRIX --vst3-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Para aprobar esta entrada, las dos capturas sin diferencias deben proceder de DAW distintos y la del fundido de inicio de otra ejecución del segundo DAW. La verificación exige los dos resultados satisfactorios y reproduce el fallo del fundido y su ajuste a una rampa de un bloque.

<a id="compare-marked-clap-sidechain-playback"></a>
###### Comparar la reproducción CLAP de cadena lateral con marcadores

Usa la señal principal estéreo y el detector mono generados a 48 kHz. Silencia la salida directa del detector y enrútalo a la entrada de detección del compresor. Usa el umbral de −18 dBFS y la relación de 4:1 del material de prueba. Inicia la reproducción con silencio inicial y guarda las capturas del proceso y del dispositivo aislado junto con el proyecto nativo y sus comprobantes.

```sh
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --prepare
python examples/sdk/check-clap-sidechain-marked-wasapi.py CAPTURE --verify CLAP_MODULE NATIVE_PROJECT
```

Ambos DAW Windows x64 coincidieron byte por byte en los 131 069 fotogramas del retorno del proceso. El retorno digital del dispositivo coincidió al nivel medido, con un error absoluto máximo de 1,94 × 10⁻⁹. Coincidieron los 274 marcadores de ambas rutas. Una señal sin procesar puede coincidir en las posiciones de los marcadores, por lo que también se compara la forma de onda comprimida completa. Estas pruebas abarcan el retorno digital. Los tiempos de las llamadas y el uso de recursos del procesador requieren mediciones independientes.

Para volver a verificar CLAP en otra ubicación, coloca el módulo verificado en la raíz y las capturas en `first` y `peer`. Guarda cada proyecto nativo como `first.project`. Conserva los WAV, la observación del host, el comprobante de captura y ambos retornos. La verificación coteja ambas capturas de proceso byte por byte y comprueba cada dispositivo digital al nivel registrado.

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-marked-wasapi-hosts HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="measure-clap-sidechain-processing-on-a-device"></a>
###### Medir el procesamiento CLAP de cadena lateral en un dispositivo

Compila el módulo de cadena lateral CLAP con MSVC en modo Debug, el CRT de depuración compartido y estas opciones. Establece el directorio de trazas y usa en la calibración el mismo módulo CLAP que carga el host. Usa el material marcado con silencio previo y registra el primer fotograma del proyecto en la observación del host.

```text
PORTABLE_DSP_CLAP_NOTE_TRACE=ON
PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON
OSTF_CLAP_NOTE_TRACE_DIR=TRACE_DIRECTORY
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
OSTF_CLAP_CALLBACK_ACTIVITY_MODULE=CLAP_MODULE
OSTF_CLAP_CALLBACK_QPC_SPANS=1
```

```sh
python examples/sdk/check-clap-sidechain-device-callback.py CAPTURE CLAP_MODULE NATIVE_PROJECT TRACE_JSON
```

Para la prueba de reproducción con un **preset CLAP externo obligatorio**, genera un OSTFP de un segundo con el host de referencia y el módulo CLAP sin instrumentación. Se obtienen la señal principal estéreo, el detector mono, el preset autorizado, el estado verificado y el PCM de referencia. Consulta las identidades y la ruta en `receipt.json`. En un host independiente, importa ambos WAV desde el fotograma cero, restaura `device-state.bin` y conecta el detector a `clap-port.2`. Guarda el proyecto y vuelve a abrirlo. Espera a que arranque el dispositivo de audio antes de reproducir a 48 kHz. Mantén la reproducción hasta superar el fotograma 48 000 y detenla para que el módulo instrumentado guarde la traza.

```sh
python examples/sdk/tools-editing/prepare_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000
```

Para repetir la recuperación sin conexión en otra plataforma, copia juntos `source.ostfp`, `receipt.json`, `reference.f32le` y `authorized-preset.bin`. Ejecuta el comando con el host de referencia CLAP y el módulo de esa plataforma. Se comprueban los rechazos por preset ausente, bytes incorrectos e identidad antigua antes de volver a reproducir con la autorización local explícita. En un mismo host, las particiones de 256 y 509 fotogramas deben dar un PCM idéntico. La comparación con el PCM de la plataforma de referencia admite una diferencia absoluta de 2⁻²² y registra por separado la igualdad de bytes. La distribución genera la fuente en Linux y transfiere los mismos bytes a Windows y macOS. La prueba abarca el host de referencia sin conexión.

```sh
python examples/sdk/tools-editing/replay_restored_sidechain_callback.py CLAP_REFERENCE_HOST CLAP_MODULE FIXTURE_OUTPUT FIXTURE_OUTPUT/authorized-preset.bin
```

Añade `--verify-reset` para comprobar un reinicio explícito de CLAP. El host de referencia procesa hasta la muestra más intensa de la entrada lateral y repite el primer bloque sin reiniciar para comprobar la influencia del historial del detector. Después reinicia y repite toda la captura con ambos tamaños de bloque. El PCM y los bytes del preset guardado deben coincidir con sus valores anteriores a la comprobación. Esta prueba sin conexión mide el reinicio del procesador. El transporte del DAW y la seguridad del callback se prueban por separado.

En un host Windows x64 con WASAPI, el PCM de los fotogramas 0 a 47 999 coincidió exactamente. Las 334 llamadas que abarcaron ese intervalo procesaron bloques de 144 fotogramas y duraron como máximo 305,1 µs. Los contadores calibrados del CRT de depuración registraron cero asignaciones y liberaciones. El proceso del host registró una escritura y otra operación de E/S. La traza cubre la salida del procesador. Quedan por verificar la atribución y el bloqueo de E/S.

Usa --peer-trace para comprobar dos trazas de host frente a un PCM de referencia. Indica --peer-start si el segundo host coloca los clips en otro cuadro del proyecto. Cada traza debe cubrir todo el intervalo. La orden falla si algún callback supera la duración de su bloque. El informe mide los tiempos y recursos por separado. Guarda la identidad de la compilación del host, el proyecto nativo y el módulo junto a cada traza.

```sh
python examples/sdk/check-restored-sidechain-callback.py PRIMARY_TRACE REFERENCE_PCM --rate 48000 --start 0 --peer-trace PEER_TRACE --peer-start 4096
```

La verificación del ZIP de callbacks compara los dos hosts, antes y después de reabrir, con el mismo audio de referencia estéreo Float32. Comprueba las identidades de los WAV, el reloj de muestras y la vinculación del preset obligatorio. El informe muestra por host el intervalo de callbacks y las observaciones de recursos.

```sh
python examples/sdk/replay-restored-sidechain-bundle.py CAPTURES_ZIP --expected-sha256 REVIEWED_SHA256
```

La comprobación de reinicio de cadena lateral restaurada separa dos fases de reproducción que comienzan en el cuadro cero del proyecto. Exige una parada dentro del material, silencio previo si el material comienza después del cuadro cero, coincidencia completa con la referencia tras reiniciar y que se cumpla el plazo de cada bloque. En Windows x64 con Null Audio se detuvo tras 48 callbacks y se reinició durante 112 callbacks. Coincidieron los 48 000 cuadros de referencia. La traza no registró una llamada de reinicio de CLAP. No se midieron los bloqueos de E/S ni la salida del dispositivo.

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 4096
```

Para comprobar un salto hacia atrás durante la reproducción, coloca un proyecto revisado de 48 kHz llamado `reviewed.rpp` en un directorio de captura nuevo. Sitúa las entradas recuperadas de programa y detector en el fotograma cero y conserva el preset CLAP y el ruteo lateral verificados. En el host WASAPI aislado a 48 kHz, apunta `OSTF_SIDECHAIN_PEER` a ese directorio y `OSTF_CLAP_NOTE_TRACE_DIR` al subdirectorio de trazas. Configura `OSTF_CLAP_CALLBACK_PCM=1` y `OSTF_CLAP_CALLBACK_TIMING=1`. Ejecuta el script Lua enlazado y entrega su `transport.txt` junto con la traza del procesador. El verificador exige reproducción activa alrededor del salto, callbacks contiguos en el reloj de captura y coincidencia del PCM antes y después del salto.

[Script Lua de transporte del host](../../../../examples/sdk/tools-editing/reaper-restored-sidechain-live-seek.lua)

```sh
python examples/sdk/check-restored-sidechain-restart.py TRACE_JSON REFERENCE_PCM --rate 48000 --start 0 --live-seek-log TRANSPORT_LOG
```

Un segundo host Windows x64 repitió el salto durante la reproducción con Null Audio y el mismo preset recuperado. En ese proyecto ambas entradas empiezan en el fotograma 4096. El comando de vuelta a cero devolvió el destino mientras el contador de posición del host seguía avanzando. La traza CLAP registró el salto de posición del proyecto y los offsets contiguos de los callbacks. Usa el mismo verificador con `--start 4096` para esa disposición. Ambos hosts reprodujeron los 48 000 fotogramas de referencia tras el salto.

Para medir recursos, asigna a `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` la ruta del módulo CLAP instrumentado y configura `OSTF_CLAP_CALLBACK_QPC_SPANS=1`. Añade `--require-activity` para rechazar trazas sin contadores calibrados. El informe distingue el último callback antes del salto y el primero después del salto de las fases completas de reproducción. El registro del host puede guardar `seekTarget` por separado de la posición observada opcional `seekAfter`. La línea de tiempo de CLAP confirma el salto real. La diferencia de QPC mide el tiempo entre callbacks. Los contadores de E/S cubren el proceso del host. Las esperas del planificador y la salida del dispositivo requieren capturas propias.

Para atribuir muestras independientes de cadenas de espera de Windows, ejecuta `callback-wct HOST_PID DURATION_MS` durante el salto y conserva la salida JSON. Pásala como `--wait-samples WCT_JSON` junto con el registro del salto y la traza QPC de callbacks. El informe cuenta las muestras enteramente contenidas en un callback del mismo hilo y da la cobertura por fase y para los dos callbacks del límite. En la prueba con Null Audio, el observador calibrado obtuvo 35 muestras. Ninguna quedó dentro de un callback seleccionado, por lo que no se verificaron las esperas del planificador.

Para observar un hilo concreto de callback, identifícalo en una traza de ensayo del mismo host en ejecución y pasa su ID como tercer argumento opcional de `callback-wct`. El verificador comprueba que el hilo figura en la reproducción medida. Las fases en otros hilos quedan fuera de la observación. Con el muestreo dirigido, la consulta más corta duró unos 29 ms y el callback más largo, unos 0,30 ms. El informe muestra ambas duraciones y el número de consultas lo bastante cortas para caber en un callback. Las esperas del planificador requieren una captura con mayor resolución.

Un segundo host independiente de Windows x64 con WASAPI también coincidió con los 48 000 cuadros de referencia al reiniciar, con el material situado en el cuadro cero del proyecto. Registró 164 callbacks antes de detenerse y 374 tras reiniciar. No hubo llamadas de reinicio de CLAP ni incrementos de los contadores de asignación o E/S medidos durante la reproducción. El bloqueo y la salida física quedaron fuera de la captura.

Para comparar la salida, coloca ambos clips en el fotograma 4 096 del proyecto para dejar silencio antes de la señal. Activa `OSTF_CLAP_CALLBACK_QPC_SPANS=1` y captura por separado el proceso y la salida digital de WASAPI, con los relojes de los paquetes y los niveles de reproducción. Ejecuta el comando en la reproducción inicial y tras abrir el proyecto guardado en otro proceso del host. La salida del proceso debe coincidir byte a byte con la referencia. La comparación de la salida digital usa el volumen observado y registra los puntos de referencia QPC en ambos extremos.

```sh
python examples/sdk/check-restored-sidechain-callback.py TRACE_JSON FIXTURE_OUTPUT/reference.f32le --rate 48000 --start 4096 --wasapi RECEIPT_JSON PROCESS_PCM ENDPOINT_PCM
```

En un segundo host Windows x64 independiente coincidieron los 48 000 fotogramas de las llamadas de procesamiento y de la salida del proceso, tanto al inicio como tras reabrir. Ambas capturas de la salida digital coincidieron al nivel observado de −20,398 dB, con un error absoluto máximo de 1,93 × 10⁻⁹ de escala completa. Cada prueba abarcó 101 llamadas de 480 fotogramas, con máximos de 179,4 µs y 240,8 µs, y sin asignaciones ni liberaciones observadas en el CRT de depuración. Quedan por verificar el origen y el bloqueo de E/S y la salida analógica.

Para comprobar las esperas en el mismo intervalo, añade `--wait-trace NORMALIZED_QPC_JSON` con una captura de eventos sin pérdidas y sus controles de espera y E/S, o `--wait-samples WCT_RECEIPT_JSON` con el muestreo de otro proceso. Una consulta WCT solo se atribuye a una llamada si su intervalo QPC completo cabe dentro de esa llamada en el mismo hilo. El control de exclusión mutua pasó en ambas pruebas. Ninguna de las 48 consultas iniciales ni de las 50 posteriores a la reapertura se pudo atribuir a las 101 llamadas seleccionadas por prueba. El estado fue `no-attributed-samples`. La comparación de audio pasó. La atribución de espera y E/S requiere una captura independiente con cobertura suficiente.

En una captura de eventos, `matchedEvents` y `affectedProjectFrames` describen eventos del hilo de la llamada. `otherThreadsInHost` muestra los solapamientos de otros hilos del mismo proceso. El solapamiento en otro hilo no demuestra que la llamada esperara por él. Un evento que abarque llamadas en varios hilos puede aparecer en ambos recuentos. El proveedor de archivos de Windows denegó el acceso al activar la captura filtrada por proceso, por lo que no se obtuvo una medición independiente de E/S.

A 48 kHz, ambos DAW independientes para Windows x64 produjeron PCM idéntico en los 131 069 fotogramas de referencia y coincidieron en las comparaciones de retorno digital. Las llamadas más largas duraron 354,2 microsegundos en 274 bloques de 480 fotogramas y 184,9 microsegundos en 256 bloques de 512. El CRT de depuración calibrado del hilo de retorno registró cero asignaciones y liberaciones en ambas pruebas. Los contadores de E/S del proceso registraron 17 operaciones de otro tipo en la primera y ningún incremento en la segunda. Esos contadores no identifican el módulo responsable ni si hubo bloqueo. La duración medida corresponde al procesamiento interno en el intervalo observado.

Para conservar las dos pruebas de callbacks, usa la estructura de reproducción CLAP anterior con el módulo instrumentado. En el directorio de cada DAW añade `trace/callback.json` y el archivo PCM que indica ese JSON en el mismo directorio. Conserva los bytes de la traza y el nombre original del PCM. La verificación comprueba la calibración de recursos, el procesamiento correcto dentro de la duración de los bloques medidos y las grabaciones digitales correspondientes.

```sh
python examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks
python examples/sdk/check-sdk-adoption.py MATRIX --clap-sidechain-device-callback-hosts CALLBACK_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Una vez compilados los dos SDK y la biblioteca nativa de la ABI de C, compare las mismas capturas guardadas con un grafo Portable DSP guardado.

```sh
python -B examples/sdk/replay-clap-sidechain-marked-wasapi.py CALLBACK_CAPTURES --callbacks \
  --native PORTABLE_DSP_C_LIBRARY --save-graph compared-sidechain.ostfp
```

El grafo usa el programa estéreo de la captura, la entrada directa del detector mono, un umbral de −18 dBFS, una relación de 4:1 y una relajación de 50 ms. El verificador recorta los límites de bloque medidos al intervalo del programa y reutiliza la partición de cada host en la ABI de C. En las dos capturas de Windows, ambos SDK coincidieron byte a byte al redondear a Float32, y ambas particiones de la ABI de C reprodujeron los 131 069 fotogramas ya verificados en la salida CLAP. El informe registra por separado la coincidencia exacta y el error absoluto máximo. La comparación reutiliza las llamadas medidas a 48 kHz.

<a id="verify-stereo-routing-at-441-khz"></a>
###### Verificar el enrutamiento estéreo a 44,1 kHz

Genere la prueba de 8191 fotogramas y compare el grafo guardado, la ABI de C y el host CLAP de referencia a 44,1 kHz. La prueba contiene dos canales de programa distintos y un detector mono con tramos activos y silenciosos. El comando de preparación escribe los WAV de entrada y de referencia, el grafo OSTFP y sus hashes. La verificación informa del error máximo por canal y comprueba que la salida Float32 se mantiene al cambiar la partición en bloques.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --prepare
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE \
  --reference PORTABLE_DSP_C_LIBRARY CLAP_HOST SIDECHAIN_MODULE
```

Para capturar las llamadas de un DAW, coloque las dos entradas WAV en el fotograma 4096 del proyecto, con los fundidos desactivados. Envíe el programa estéreo a las entradas principales y el detector a la cadena lateral mono con ganancia unitaria. Mantenga el detector fuera de la mezcla audible. Ajuste el compresor a −18 dBFS, 4:1 y 50 ms de relajación. Reproduzca desde el fotograma cero con el registro de tiempos y PCM de CLAP activado. Conserve la identidad del proyecto guardado, el módulo y el host junto con la captura. Compare la salida del procesador CLAP a 44,1 kHz y registre por separado la frecuencia del dispositivo de salida si es distinta.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON
```

Añadir `--device-capture CAPTURE_DIRECTORY` para comparar una grabación WASAPI emparejada de la misma reproducción. Guarde `ready.json`, `process.json` con el registro del dispositivo de salida anidado, `process.f32le` y `endpoint.f32le` juntos. El verificador vincula las tres observaciones al mismo proceso y reloj de inicio. Informa de la frecuencia observada de cada flujo, la posición de los paquetes al inicio y al final de la señal y el resultado de alinear ambos flujos digitales mediante el reloj compartido. Indica una discrepancia de frecuencia al comparar una captura de 48 kHz con la referencia de 44,1 kHz. Las diferencias de forma de onda al alinear el inicio de la señal se informan por separado.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY
```

Para preparar un control de reproducción, reproduzca el WAV esperado de la prueba desde el fotograma 4096 en un proceso nuevo, con ganancia unitaria y sin efectos. Seleccione el mismo dispositivo y siga el mismo procedimiento de captura WASAPI emparejada. Guarde en el directorio de control las capturas, una copia del WAV verificado con el nombre `program.wav`, el proyecto guardado y `control.json`. El registro de control identifica el proceso observado, la frecuencia y el intervalo de la fuente, el número de efectos, el dispositivo seleccionado, el nombre del proyecto guardado y los hashes de los archivos. El verificador detecta si las marcas de tiempo de los paquetes se solapan en ambas pruebas. Compara entre sí las capturas de proceso y, por separado, las del dispositivo de salida a sus frecuencias observadas.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --device-capture CAPTURE_DIRECTORY --playback-control CONTROL_DIRECTORY
```

En dos controles de Windows se produjo el mismo solapamiento de marcas de tiempo a 48 kHz sin cargar efectos. Las grabaciones de la prueba con efecto y del control, alineadas por el inicio de la señal, tenían 8982 fotogramas por flujo. Las diferencias absolutas máximas fueron de 1.79 × 10⁻⁷ en la captura de proceso y 2.24 × 10⁻⁸ en el dispositivo de salida. La salida del procesador a 44,1 kHz siguió coincidiendo byte a byte con su referencia.

El informe también contrasta el intervalo de señal copiado con las posiciones de dispositivo de los paquetes. En un intervalo continuo, las posiciones avanzan en todos los paquetes que lo cubren y no hay huecos, solapamientos ni posiciones inválidas en su interior. El intervalo de dispositivo es semiabierto y usa la frecuencia de captura del flujo. En Windows, las posiciones del dispositivo de salida abarcaron de forma continua los 8982 fotogramas activos en la prueba con efecto y en los dos controles. Las posiciones del proceso no avanzaron y esos intervalos siguen sin verificarse por posición. La comparación por reloj compartido sigue indicando un solapamiento de marcas de tiempo.

Uso `--peer-callback PEER_TRACE_JSON` para comparar una segunda captura del procesador en el mismo intervalo de transporte y a la misma frecuencia del proyecto. El verificador exige procesos calibrados distintos e indica si la salida Float32 es idéntica. Dos hosts independientes de Windows reprodujeron los 8191 fotogramas a 44,1 kHz, con bloques de 441 y 1024 fotogramas. El primero usó un dispositivo de audio y el segundo una salida por software. Conserve la identidad del host y del complemento, junto con el modo de reproducción de cada captura.

```sh
python -B examples/sdk/check-clap-stereo-sidechain.py STEREO_FIXTURE --callback TRACE_JSON \
  --peer-callback PEER_TRACE_JSON
```

Reproduzca el par de procesadores con una biblioteca C ABI local de Portable DSP para compararlo directamente con las muestras CLAP capturadas. La C ABI usa los límites exactos de las llamadas dentro del intervalo de prueba de cada anfitrión. La comprobación informa del error por canal, de la igualdad exacta en Float32 y de la primera diferencia de tres controles de encaminamiento. Los controles intercambian los canales principales, desconectan el detector o lo retrasan un fotograma. La C ABI procesa los controles con las mismas entradas y reinicia su estado entre ejecuciones.

```sh
python -B examples/sdk/replay-clap-stereo-host-pair.py HOST_CAPTURES --native ABI_LIBRARY
python -B examples/sdk/replay-adoption-bundle.py --stereo-sidechain-library ABI_LIBRARY
```

Antes de leer el PCM, llame a preflightPortableDspSerial o preflight_portable_dsp_serial con el número de fotogramas y de canales principales, más el ID y el número de canales del puerto de detección. Se comprueban el grafo, las rutas y los límites del renderizador offline, y se devuelven las identidades del archivo y del documento DSP, los fotogramas solicitados y el uso de la entrada o del silencio. El estado ready abarca las entradas y los límites propuestos. Las muestras se comprueban al renderizar.

```sh
python -B examples/sdk/check-dsp-parameter-contract.py --require-pointers --require-preflight
```

Si la biblioteca declara compressor-preflight, el host nativo puede comprobar los canales de programa y del detector, el reloj, el bloque, los eventos y el presupuesto de memoria auxiliar antes de crear un identificador. El diagnóstico indica el campo rechazado y, si falta presupuesto, el espacio necesario. Una configuración válida aún puede fallar al reservar memoria o procesar audio.

Esta consulta se aplica a un compresor de la ABI C. La comprobación de scripts verifica el grafo guardado en OSTFP, sus vínculos y la ejecución offline propuesta. La consulta nativa recibe los ajustes que el host eligió para el procesador.

El SDK 1.0.0 publicado exige el mismo número de canales en la entrada de detección y en la principal. Ambos SDK 1.0.0 publicados devuelven SDK.INVALID_ARGUMENT con esta entrada principal estéreo y detección mono. El control con ambas entradas estéreo coincide con la referencia Float32 en 1.0.0 y 1.1.10. Use una versión con detección mono, como 1.1.10, para el material original.

<a id="verify-two-overlapping-instrument-voices-through-device-playback"></a>
###### Verificar dos voces de instrumento solapadas durante la reproducción

Vuelve a abrir la prueba autorizada de dos instancias con 12 000 fotogramas de silencio antes del material. Conserva el proyecto original, las trazas de notas y parámetros, los bytes del preajuste restaurado, la mezcla sin conexión y el solo limpio de la segunda voz. Guarda las capturas del proceso y del dispositivo de la misma ejecución.

```sh
python examples/sdk/check-instrument-pressure-device-playback.py CAPTURE CLAP_MODULE NATIVE_PROJECT \
  PRESET_OSTFP PRESET_BYTES SECOND_SOLO_WAV OFFLINE_MIX_WAV FIRST_TRACE SECOND_TRACE
```

Los dos DAW de Windows x64 entregaron las duraciones revisadas y solo cambiaron la primera voz en el fotograma 3 600 relativo a la prueba. Un DAW entregó presión de nota nativa. El otro aplicó el ajuste de ganancia aprobado a la primera instancia aislada. La segunda voz coincidió con su solo limpio en ambos DAW. Cada captura de proceso de 12 000 fotogramas coincidió byte por byte con su referencia sin conexión. El error absoluto máximo del dispositivo digital fue de 4,77 × 10⁻¹⁰ al nivel medido. El alcance abarca dos instancias aisladas con el preajuste y los ajustes de transporte revisados.

Para conservar la comparación de reproducción, guarda la ejecución con presión nativa en `first`, la ejecución con ganancia de instancia aislada en `peer`, y un intento separado de presión nativa sin modificar del segundo DAW en `loss`. Guarda el OSTFP compartido, los bytes del preajuste y el módulo instrumentado en la raíz. La prueba de control conserva una observación de presión guardada y la mezcla limpia sin conexión.

```sh
python examples/sdk/replay-instrument-pressure-device-playback.py HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-pressure-device-playback HOST_CAPTURES
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La prueba de presión nativa del segundo DAW conservó el evento guardado en el fotograma 3 600. Se iniciaron y finalizaron las dos notas, y ninguna instancia recibió presión. La captura de proceso y la salida digital reprodujeron la mezcla limpia. La reproducción de la evidencia verifica por separado esa pérdida y la coincidencia entre ambas rutas de expresión.

<a id="verify-a-master-capture-at-a-second-sample-rate"></a>
###### Verificar una captura del máster a una segunda frecuencia de muestreo

Prepara el OSTFP y los WAV a la frecuencia indicada por el host receptor. Si solo se graba el máster, añade los siguientes campos al comprobante de enrutamiento.

```text
routing.json:
  captureScope = "master-only"
  masterClock.audioBackend = observed backend
  masterClock.phases.{active,detached,undo,reopened} = {sampleRateHz, frames, processId}
```

La verificación coteja la frecuencia y el total de fotogramas observados con la preparación y exige un proceso nuevo al reabrir. El informe indica el alcance de la captura del máster. Los comprobantes anteriores a esta opción siguen requiriendo PCM del proceso.

Un host Windows x64 indicó 44,1 kHz y 256 fotogramas con Dummy Audio. Las capturas de 720 fotogramas coincidieron con la referencia tras conectar, desconectar, deshacer y reabrir en un proceso nuevo. El error absoluto máximo fue de `3.725290298461914e-09`. El material de prueba conserva el mismo estado VST3 que el caso de 48 kHz y sitúa el clip en el mismo tick de la partitura. La captura del máster comenzó en el fotograma 4096. La prueba de 44,1 kHz cubre solo el máster. El dispositivo WASAPI compartido indicó 48 kHz. La salida física y el uso de recursos en la devolución de llamada quedaron fuera de esta prueba.

<a id="compare-two-observed-master-block-partitions"></a>
###### Comparar dos particiones observadas de bloques máster

Añade una observación de bloques a cada captura alineada con la línea de tiempo. Registra el tamaño que declara el host y cada bloque máster completo que cruza la ventana elegida. La comprobación recorta el primer y el último bloque a la ventana, busca huecos y solapamientos, y compara las particiones observadas.

```text
first/blocks.json
second/blocks.json
blocks.json:
  format = "OSTF-NativeSidechainHostBlocks-1"
  routing = {byteLength, sha256} of routing.json
  phases.{active,detached,undo,reopened}:
    project = {byteLength, sha256} of the saved project
    master = {byteLength, sha256} of the timeline-aligned master PCM
    nominalBlockFrames = host-reported block size
    rows = [[hostStartFrame, frameCount], ...]
```

Guarda ambas carpetas de captura bajo el mismo directorio. La comparación exige el mismo OSTFP, las mismas entradas preparadas, la misma compilación del host y la misma posición. Devuelve resultados de PCM del máster y del proceso por separado para las cuatro fases.

```sh
python examples/sdk/compare-native-sidechain-live-blocks.py PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --native-sidechain-block-evidence PAIR
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

En un host Windows x64 a 48 kHz, la solicitud de 128 fotogramas produjo bloques máster de 144. La solicitud de 1.024 produjo bloques de 1.024. Ambas particiones produjeron los mismos 3.000 fotogramas estéreo en todas las capturas del máster y del proceso. La traza describe el punto de observación del máster. Los tiempos y las asignaciones dentro de cada función de procesamiento del plug-in requieren instrumentación independiente.

<a id="compare-the-master-tap-and-the-process-capture"></a>
###### Comparar la toma del máster con la captura del proceso

Usa una toma de ganancia unitaria en el máster para recoger la salida estéreo Float32 antes del dispositivo. Conserva la traza de la función de procesamiento y captura la misma reproducción con el observador del proceso. La comparación alinea cada flujo de forma independiente en su primera muestra no nula con respecto a la referencia OSTFP. Informa de las señales ausentes y de los intervalos exactos que difieren. La alineación mide la coincidencia del audio. Medir la latencia absoluta entre los puntos requeriría un reloj compartido.

```sh
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project
```

Seis reaperturas en procesos nuevos con la toma del máster produjeron PCM exacto. Las tres iniciadas al avisar el observador que estaba listo registraron una captura del proceso completamente silenciosa. Las tres iniciadas un segundo después coincidieron en ambos puntos. La divergencia se produjo después de la toma del máster. La ruta al dispositivo y la captura por bucle siguen siendo posibles causas. El resultado temporal corresponde a esta configuración. [Script de comparación](../../../../examples/sdk/check-native-sidechain-master-playback.py)

<a id="observe-the-shared-endpoint-in-the-same-run"></a>
###### Observar el dispositivo compartido en la misma prueba

En un dispositivo de prueba aislado de Windows, la sonda WASAPI puede guardar el PCM de la salida predeterminada junto con la captura del proceso. Usa una salida compartida estéreo Float32 a la frecuencia seleccionada. La sonda comprueba las sesiones de reproducción activas que observa, exige una sesión del proceso objetivo y rechaza la captura si detecta una sesión activa ajena.

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le --packet-clock --event-wait --announce-ready --isolated-endpoint-output ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 PROCESS.json PROCESS.f32le HOST.project --endpoint-receipt ENDPOINT.json --endpoint-pcm ENDPOINT.f32le
```

La sonda imprime un recibo del proceso con un recibo de salida anidado. Guarda ese objeto por separado para el comando de comparación. Compara los tres flujos e inspecciona las marcas de paquetes de cada captura. El informe puede conservar como observación una discrepancia, una captura de ceros o una discontinuidad. El punto de salida observa el motor de audio antes de la salida física.

<a id="run-the-two-observers-independently"></a>
###### Ejecutar los dos observadores por separado

Usa el comando exclusivo de salida para establecer su referencia. Selecciona el tipo de captura de salida al comparar su recibo y PCM con la toma máster. La prueba exclusiva del proceso usa el comando de captura de proceso y el modo de comparación predeterminado. Para una prueba simultánea con observadores separados, inicia ambos comandos para el mismo proceso y espera a que ambos anuncien que están listos antes de reproducir.

```sh
portable_dsp_c_wasapi --capture-isolated-endpoint PID ENDPOINT.f32le
python examples/sdk/check-native-sidechain-master-playback.py VERIFIED_CAPTURES MASTER.json MASTER.f32 ENDPOINT.json ENDPOINT.f32le HOST.project --capture-kind endpoint
```

<a id="hand-the-selected-sidechain-inputs-to-a-dawproject-receiver"></a>
###### Transferir las entradas seleccionadas de cadena lateral por DAWproject

Revisa la transferencia antes de escribir un DAWproject. Los dos WAV Float32 llevan las entradas de programa y del detector en el mismo reloj de muestreo. La pista del detector se importa silenciada. El informe identifica la conexión y el estado nativo originales y enumera lo que se conserva en el OSTFP. Acepta exactamente ese informe para escribir el archivo. [Especificación y esquemas de DAWproject](https://github.com/bitwig/dawproject#format-specification)

```sh
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 > preview.json
python examples/sdk/export-sidechain-dawproject.py PROJECT.ostfp ROUTE DEVICE clap PLUGIN PORT --frames 3000 --accept preview.json --output HANDOFF.dawproject > export.json
```

En el DAW receptor, retira el detector de la mezcla audible, quítale el silencio y conéctalo solo a la entrada auxiliar del efecto. El WAV del detector ya incorpora la ganancia guardada. En un DAW de Windows x64, la importación silenciada y la ruta desconectada coincidieron con la entrada seca. Una vez configurada la ruta, los WAV activo, restaurado con Deshacer y reabierto en otro proceso coincidieron con la referencia durante 3.000 fotogramas y entre sí byte por byte.

```sh
python examples/sdk/check-sidechain-dawproject-receiver.py PROJECT.ostfp export.json HANDOFF.dawproject \
  --host-build "Name, version, OS and architecture" --muted-import MUTED.wav --active ACTIVE.wav --detached DETACHED.wav \
  --undo UNDO.wav --reopened REOPENED.wav --saved-project ACTIVE_PROJECT --undo-project UNDO_PROJECT --reopened-project REOPENED_PROJECT
```

<a id="replay-the-saved-dawproject-sidechain-route"></a>
###### Volver a verificar la ruta de cadena lateral de DAWproject

Reúne los archivos indicados en un directorio. Cada proyecto contiene los bytes guardados por la aplicación receptora y se empareja con un WAV Float32. Captura la reapertura en un nuevo proceso de la aplicación.

```text
source.ostfp
handoff.dawproject
export.json
routing.json
{muted-import,active,detached,undo,reopened}.project
{muted-import,active,detached,undo,reopened}.wav
```

La observación del enrutamiento usa los campos indicados. Identifica cada archivo mediante su longitud en bytes y su SHA-256. Usa las identidades del archivo OSTFP y del DAWproject y el reloj de muestras del informe de exportación. Conserva los dos identificadores de pista en las cinco fases.

```text
format = "OSTF-SidechainDawprojectRouting-1"
archive, dawproject = {byteLength, sha256}
clock = {sampleRateHz, startFrame, frames}
host = {name, version, os, architecture}
phases.{mutedImport,active,detached,undo,reopened}:
    project, pcm = {byteLength, sha256}
    tracks = {program, detector}
    detector = {output, muted, faderGainDb, pan, otherDestinations}
    device = {format, pluginId, state: {byteLength, sha256}} | null
    route = {sourceTrackId, destination, tapPoint} | null
```

Durante la importación, el detector está silenciado y conectado a la salida principal. Después, se levanta el silencio y se desconecta su salida principal. En las cinco fases, el fader está a 0 dB, el panorama está centrado y no hay destinos adicionales. El dispositivo está ausente en la importación. Las tres fases con la cadena lateral conectada usan el mismo ID de pista detectora, el destino device-sidechain y la toma postFader. La ruta es nula al importar y al desconectar la cadena lateral.

```sh
python examples/sdk/replay-sidechain-dawproject-receiver.py CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --sidechain-dawproject-evidence CAPTURES
python examples/sdk/check-sdk-adoption.py EVIDENCE --verify
```

La verificación vuelve a calcular las referencias con y sin el efecto a partir del OSTFP de origen, compara los cinco WAV y comprueba que la observación identifica el proyecto guardado y el WAV exactos de cada fase. Los proyectos nativos se conservan como evidencia sin interpretar su formato. La aplicación receptora proporciona la observación, por lo que un revisor puede abrir los archivos guardados en esa aplicación y comprobarlos de forma independiente. [Script de verificación](../../../../examples/sdk/replay-sidechain-dawproject-receiver.py)

<a id="seek-latency-matched-bypass-and-tail"></a>
### Búsqueda, bypass con latencia alineada y cola

Una partitura de dos Visit repite los mismos ticks de origen a través de un cambio de tempo. A 48 y 96 kHz se comprueba la posición de origen de cada cuadro y se rechaza el primero fuera del plan. El programa usa los relojes de Visit para programar los cambios de ganancia.

Durante el bypass, la señal seca pasa por un retardo equivalente y la ruta procesada sigue activa. Para reconstruir la posición con exactitud se reproduce y descarta el prefijo. La prueba de reinicio parte del mismo cuadro con el retardo y la ganancia reiniciados. Al acabar el plan, el anfitrión introduce ceros para emitir la cola del retardo.

Python llama al suavizador de ganancia y al retardo fijo de ABI 1. JavaScript vuelve a abrir el OSTFP y calcula el PCM esperado de forma independiente. Compare por separado el render continuo, el tramo reconstruido, la salida tras el reinicio y la cola. El ejemplo verifica PCM sin conexión y utiliza un bypass instantáneo elegido por el anfitrión. Los tiempos de callback continuos y el comportamiento en un DAW independiente requieren pruebas separadas.

```sh
python sdk/portable-dsp/examples/c-api/check_transport_seek.py PATH_TO_SHARED_LIBRARY examples/sdk --export artifacts/transport-seek
node examples/sdk/check-transport-seek.mjs artifacts/transport-seek
```

[Score](../../../../examples/sdk/transport-seek.ostf) · [Vectores de entrada](../../../../examples/sdk/transport-seek-vectors.json) · [Prueba de búsqueda nativa](../../../../sdk/portable-dsp/examples/c-api/check_transport_seek.py) · [Verificación de búsqueda en JavaScript](../../../../examples/sdk/check-transport-seek.mjs)

La prueba del heap en C++ con memoria preasignada combina ganancia y dos retardos fijos durante una transición de bypass, la cola y el primer bloque tras un reinicio fuera del callback. En Windows x64 no se observaron reservas ni liberaciones de memoria de C++ en esos bloques.

<a id="tools-acceptance"></a>
## Aceptación de Tools

Compila el SDK de TypeScript y ejecuta la comprobación de edición con documentos adjuntos desde la raíz del repositorio. Genera los archivos de prueba a partir de los ejemplos publicados e informa de la vista previa, el guardado, la reapertura, la acción de deshacer y el guardado concurrente. El informe conserva las huellas del SDK y el host, los hashes del proyecto y los motivos de rechazo.

```sh
npm run build --prefix sdk/typescript
python examples/sdk/tools-editing/check_companion_edits.py --artifacts artifacts/tools-companion
python examples/sdk/tools-editing/check_companion_edits.py --verify artifacts/tools-companion
```

Los casos de referencia cubren una ruta de Production con un adjunto vinculado, Expression activo y una solicitud de división de notas en una partitura con letra. La prueba compara el significado de las solicitudes JSON y comprueba byte a byte los adjuntos y los proyectos restaurados.

El comando de verificación vuelve a comprobar los resultados con el informe y los archivos de proyecto guardados sin iniciar una herramienta ni un host. El directorio se puede mover. Con `--summary`, la verificación devuelve en JSON el hash del informe original, las plataformas de captura y verificación y los recuentos comprobados.

Usa la comprobación previa con los descriptores del host y de la herramienta, la selección capturada y el SHA-256 exacto del proyecto al seleccionar el objetivo. El informe incluye la versión de la partitura, la del paquete si corresponde, la revisión 1 de la propuesta y las identidades de la entrada y la solicitud preparadas. Si el proyecto cambia, la selección no se resuelve o se retira una capacidad durante la ejecución, se devuelve un rechazo estructurado. El éxito cubre la preparación o la posibilidad de solicitar una propuesta. El host valida la respuesta y controla la aplicación y la acción de deshacer.

Antes de solicitar un cambio de velocidad, añadir una escala o dividir una nota, los hosts de referencia usan la inspección de paquetes del SDK. Una ruta sencilla de Production con un adjunto vinculado supera la comprobación. Si hay Expression activo, se devuelve la ruta del documento y el código `expression-state` antes de que el host contacte con la herramienta.

Para dividir notas, el host también comprueba la partitura original y las notas seleccionadas con una propuesta vacía en memoria. Por ejemplo, el escritor actual requiere revisión si la partitura contiene letra. Esta comprobación cubre restricciones del origen y de la selección. Los segmentos, su efecto sobre las extensiones y la vigencia de la revisión se comprueban al preparar la respuesta. La comprobación previa de Python devuelve el hash de la solicitud serializada por Python.

Con la misma herramienta y un paquete con esa ruta de Production, los hosts de referencia en JavaScript y Python emitieron la solicitud preparada, cambiaron la velocidad de 100 a 90, guardaron y volvieron a abrir la partitura editada. Ambos actualizaron las vinculaciones de la partitura y de Production, conservaron el adjunto byte por byte y restauraron el OSTFP original al deshacer. Ambos hosts de referencia también se detienen antes de contactar con la herramienta si las dependencias requieren revisión. Devuelven la misma ruta y el mismo motivo que la comprobación de solo lectura y conservan los bytes del proyecto y el estado de deshacer.

```sh
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostf SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction
python examples/sdk/tools-editing/preflight_project_edit.py SCORE.ostfp SELECTION.json HOST.json TOOL.json --project-sha256 PROJECT_SHA256 --host-feature edit-transaction --runtime-description CAPTURED_DESCRIPTION.json
```

Ejecuta el verificador del perfil con la misma Tool de Python en los anfitriones de JavaScript y Python. Comprueba selección, aceptación y rechazo, captura antes de aplicar, guardado, reapertura y deshacer para Core y OSTFP. El verificador de inicio prueba el escaneo, las capacidades anunciadas y negociadas y el rechazo por E/S estándar enmarcada. [Editar el perfil](../spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md) · [Instrucciones para dos anfitriones](../examples/sdk/tools-editing/README.md) · [Guía de descubrimiento](../examples/sdk/tools-editing/README.md#reproduce-the-reference-reports)

```sh
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
python examples/sdk/tools-editing/check.py --stdio-tool python --require-preview --require-preview-apply --require-preview-stale --require-undo-conflict --require-capability-refusal --verify-evidence artifacts/adoption-tools.json --artifacts artifacts/adoption-tools
```

La prueba de vista previa obsoleta captura una vista previa válida y guarda una edición concurrente antes de aplicar. El anfitrión de referencia basado en archivos informa de un cambio de hash. El anfitrión SQLite informa de un cambio de revisión. Ambos rechazan la aplicación y conservan los bytes del proyecto concurrente y la profundidad de deshacer. El informe conserva la vista previa propuesta, el proyecto en el momento de previsualizar y la ubicación del diagnóstico.

La prueba de revisiones SQLite realiza dos guardados concurrentes antes de aplicar. El primero cambia el proyecto y el segundo restaura sus bytes originales. El anfitrión rechaza la vista previa de la revisión 1 cuando el almacén llega a la revisión 3. Tras reabrirlo, una nueva vista previa permite aplicar la misma propuesta y Deshacer recupera los bytes originales en la revisión 5. La prueba se aplica a anfitriones con una revisión persistente del proyecto.

```sh
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision
python examples/sdk/tools-editing/check_sqlite_preview_revision.py artifacts/preview-revision --verify
```

<a id="check-a-tools-velocity-proposal-in-a-native-project"></a>
### Verificar una propuesta de velocidad de un Tool en un proyecto nativo

El puente enlaza el clip Core y sus dos ID de nota con un ID nativo estable de toma y una instantánea a 960 PPQ. Use las API nativas de edición y deshacer del anfitrión. Antes de escribir, compare el ID de toma, posiciones, canal, alturas y velocidades con la vista previa. Guarde tras aplicar y reabra en un proceso nuevo para observar la toma. Observe también el resultado de deshacer y una edición concurrente que cambie la selección antes de aplicar. Se registran los hashes de los proyectos y las instantáneas observadas.

El verificador vuelve a codificar la solicitud acordada del Editing Profile y prepara la propuesta con el SDK. Comprueba el cambio de velocidad de 100 a 90, la segunda nota en 96, los valores tras guardar y reabrir, deshacer y el valor conservado de la edición concurrente. El puente abarca una operación de nota acotada. El anfitrión aporta su proyecto y deshacer, y el script auxiliar aporta el mapeo OSTF y la negociación con el Tool.

```text
source.ostf, preview.ostf, preview-working.ostf
description.json, request.json, proposal.json
before.csv, before-apply.csv, applied.csv, reopened.csv, undone.csv, stale.csv, stale-after.csv
before.project, applied.project, undone.project, stale.project, stale-diagnostic.json

CSV line 1: stable native take ID
CSV lines 2–3: start tick,end tick,channel,pitch,velocity
```

```sh
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_velocity_edit.py CAPTURE_DIRECTORY HOST_EXE --verify-report REPORT.json
python examples/sdk/tools-editing/check_native_velocity_edit.py FIRST_DIRECTORY FIRST_EXE --peer SECOND_DIRECTORY SECOND_EXE
```

La comparación exige binarios distintos e igualdad byte por byte del original, el descriptor del Tool, la solicitud, la propuesta y la vista previa. Se comprueban por separado los proyectos nativos y las notas de cada anfitrión. Si la captura incluye `stale-undone-control.csv`, una sola acción nativa de deshacer tras el rechazo debe revertir la edición concurrente.

<a id="verify-a-native-note-split-as-one-undoable-edit"></a>
### Verificar una división de nota con una sola acción de Deshacer

Prepara la propuesta aislada y las listas de notas anterior y posterior. La nota seleccionada se convierte en dos ataques a 960 PPQ, con un silencio entre los ticks 480 y 960. Aplica ambos ataques en una sola acción nativa de Deshacer. Registra las mismas observaciones que en la prueba de velocidad, con tres filas tras aplicar y reabrir. Incluye la observación después de deshacer el cambio de longitud competidor. Se verifican el silencio, las velocidades, la nota intacta, el rechazo por obsolescencia y las dos notas restauradas.

```sh
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY --prepare
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE
python examples/sdk/tools-editing/check_native_note_split.py CAPTURE_DIRECTORY HOST_EXE --atomicity-control CONTROL_DIRECTORY SECOND_HOST_EXE
```

En Windows x64, REAPER 7.86 conservó la división al guardar y reabrir y restauró el original con un Deshacer. Un cambio de longitud competidor se mantuvo al rechazar la división obsoleta. En Transit 0.7.6, los comandos separados de editar y añadir obtuvieron las mismas notas. El primer Deshacer dejó la nota acortada y el segundo la restauró. El control conserva el estado intermedio para comprobar el requisito de un solo Deshacer. El ejemplo usa una vista previa Core y aplica ediciones nativas mediante un puente.

Un host independiente también puede preparar el clip editado fuera del destino y reemplazarlo con una sola acción nativa. Registra la pista, el clip, el intervalo, las notas y el historial de deshacer antes de preparar, después de aplicar, al reabrir y tras deshacer en la sesión de edición. El reemplazo puede asignar otro ID de clip. Usa esta ruta solo si la identidad del clip y sus vínculos dependientes permiten el reemplazo.

```sh
python examples/sdk/tools-editing/check_native_note_split.py IN_PLACE_CAPTURE FIRST_HOST_EXE --replacement-peer REPLACEMENT_CAPTURE SECOND_HOST_EXE
```

La captura del reemplazo conserva el mismo origen, vista previa y mensajes. El recibo registra la identidad del ejecutable, las observaciones por fase y las huellas de los proyectos nativos guardados y los registros del host. En Transit 0.7.6 se pegó un clip preparado en otra pista sobre el destino con una sola entrada Paste. Reabrir en otro proceso conservó el resultado. Deshacer en la sesión de edición restauró el ID del clip original y ambas notas. El WAV mono ubicado por separado conservó su posición y las muestras Float32 importadas coincidieron exactamente con la fuente PCM16. La prueba usa un puente entre la propuesta OSTF y el reemplazo y deshacer nativos.

```text
clip-replacement.json
  hostExecutable, nativeArtifacts
  phases[before, copy, applied, reopened, undone, stale, stale-after, stale-undone]
    ppq, sampleRateHz, undoHistory, canRedo
    target, staged = {trackId, clipId, name, start, end, notes}
    audio = {trackId, clipId, start, end}
stale-diagnostic.json
native-audio.wav, imported-audio.wav
```

Usa la comprobación de sustitución con los ID de proyecto, pista y clip capturados por el host y un token de estado que cambie al cambiar el destino o sus dependencias. Incluye el inventario actual de referencias y su cobertura. La referencia permite sustituir solo si el token coincide y un inventario completo no encuentra dependencias. El host debe mantener la condición hasta la escritura con su propio límite de transacción. El host que actualiza referencias de forma atómica puede verificar esa ruta por separado.

```text
SELECTION_JSON = {projectId, stateToken, trackId, clipId}
CURRENT_JSON = {projectId, stateToken, trackId, clipId, referenceCoverage, references}
referenceCoverage = complete | partial | unavailable
references[] = {kind, id}
```

```sh
python examples/sdk/tools-editing/preflight_clip_replacement.py SELECTION_JSON CURRENT_JSON
python -m unittest discover -s examples/sdk/tools-editing -p test_preflight_clip_replacement.py
```

En la prueba de Transit, pegar sin comprobar conservó el otro miembro del grupo mientras el clip nuevo quedó fuera. La comprobación rechazó un grupo conocido, la cobertura desconocida y un grupo añadido después de la vista previa. En cada rechazo se preservaron los clips y el historial de deshacer observados justo antes de aplicar.

Para comprobar una división en el mismo clip con un grupo nativo, captura el destino MIDI y un clip de audio en el mismo grupo. Guarda el ID nativo, el ID de toma y el ID de grupo de cada elemento durante la vista previa, la aplicación, la reapertura y al deshacer. Para la prueba de conflicto, cambia solo el grupo del audio tras la vista previa. El adaptador comprueba el grupo antes de editar las notas. El rechazo conserva la pertenencia del cambio en conflicto y el historial de deshacer.

```text
group-{before,before-apply,applied,reopened,undone,stale,stale-after,stale-undone}.csv
Each file has two rows: target or peer, item ID, take ID, group ID
group-stale-notes.csv, group-stale-diagnostic.json, group-stale.rpp
audio-{before,applied,reopened,undone}.csv, native-audio.wav
```

```sh
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped
```

REAPER 7.86 para Windows x64 conservó los ID y el grupo del destino y del audio al guardar, reabrir en otro proceso y deshacer una vez en la sesión de edición. El audio de 48 kHz que compartía el grupo retuvo su posición y recorte. Se rechazó aplicar tras un cambio en el grupo aunque las notas seguían coincidiendo con la vista previa.

El caso agrupado puede obtener al momento su propuesta de un VST3 real con Editing Profile. Antes de solicitarla, el adaptador del DAW captura las notas nativas, el grupo y el contador de cambios del proyecto. En la ruta de edición llama a un proceso de prueba separado, que negocia con el módulo y devuelve la proyección validada de las notas. El adaptador compara el contador vigente, las notas y el grupo con la selección antes de iniciar un solo bloque de deshacer. La verificación vincula las capturas y la proyección obtenida con los resúmenes del descriptor, la solicitud, la propuesta y los binarios.

```sh
python examples/sdk/tools-editing/check_native_note_split.py PROPOSAL_DIRECTORY --prepare --vst3 PROFILE_LOADER PROFILE_MODULE --selection-folder HOST_SNAPSHOTS
python examples/sdk/tools-editing/check_native_note_split.py GROUPED_CAPTURE HOST_EXE --grouped --vst3 PROFILE_LOADER PROFILE_MODULE
```

```text
HOST_SNAPSHOTS: selected-notes.csv, selected-group.csv, selected-revision.txt
PROPOSAL_DIRECTORY: source.ostf, preview.ostf, preview-working.ostf, description.json, request.json,
                    proposal.json, split-projection.csv, vst3-selection.json
GROUPED_CAPTURE: all of the above plus the native group evidence,
                 host-transport.txt, before-apply-revision.txt, applied-revision.txt
```

<a id="project-a-bounded-scale-addition-onto-a-native-key-lane"></a>
### Proyectar una escala acotada en la pista de tonalidad nativa

El ejemplo de tonalidad acotada proyecta una adición validada de `edit-scale` en una pista de tonalidad del host ya existente. El proyecto nativo guardado a 48 kHz tiene un Do mayor anterior y un cambio a Sol mayor en el límite final. A 120 BPM y 960 PPQ, el intervalo de La menor natural [480, 960) de la herramienta corresponde a las tramas [12 000, 24 000). Transit guarda La menor en 12 000 y conserva el Sol mayor final y una nota ajena a la edición. Un solo Deshacer nativo, Rehacer y la reapertura en otro proceso reproducen el estado observado. El Core candidato se guarda como un artefacto separado. El adaptador rechaza una captura guardada distinta, la ausencia de una tonalidad de cierre y las escalas fuera de la proyección medida.

```sh
python -B examples/sdk/tools-editing/check_bounded_key_projection.py CAPTURE_DIRECTORY
```

La comparación de dos anfitriones usa la misma solicitud, propuesta de Tool y versión candidata de Core guardada. Transit proyecta la tonalidad en la pista de tonalidad del proyecto. REAPER 7.86 la proyecta en los metadatos de armadura MIDI de una toma dedicada. Ambos conservan do mayor, el cambio a sol mayor en el límite y la nota MIDI ajena al guardar, deshacer, rehacer y volver a abrir en otro proceso. La proyección común admite la tónica, la alteración y los intervalos exactos declarados por cada adaptador y rechaza los límites fraccionarios en fotogramas. Ante ediciones simultáneas, el anfitrión debe comprobar la revisión al confirmar.

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE
```

La referencia de REAPER comprueba el proyecto, su revisión nativa, el ID de la toma y los bytes MIDI justo antes de iniciar la transacción de deshacer. Un cambio simultáneo a re mayor deja obsoleta la propuesta aprobada de la menor. El anfitrión la rechaza y conserva el cambio simultáneo y el historial. Deshacer ese cambio restaura los bytes MIDI originales y hace avanzar la revisión, por lo que la propuesta antigua sigue siendo rechazada. Una vista previa nueva puede aplicarse y guardarse en un solo paso de deshacer. La comprobación y la edición se ejecutan en el hilo del anfitrión sin ceder el control entre ellas.

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-commit-guard
```

La aplicación de una edición de tonalidad revisada requiere una transacción protegida del anfitrión. El auxiliar envía el ID del proyecto, la revisión, el resumen de la instantánea y la tonalidad propuesta a una única función del anfitrión, que compara y confirma dentro de la misma transacción. Tras confirmar, el auxiliar devuelve el candidato Core para guardarlo por separado. Si el anfitrión carece de esa capacidad, devuelve un rechazo legible por máquinas antes de enviar la edición. En Transit 0.7.6 el comando normal ignoró una revisión esperada adicional y sobrescribió la tonalidad de una edición simultánea. La ruta protegida conservó ese cambio y su historial de deshacer.

```sh
python -B examples/sdk/tools-editing/check_unguarded_key_host.py CAPTURE_DIRECTORY
```

La referencia de Python envía la edición de tonalidad revisada a REAPER mediante un directorio local aislado. El anfitrión rechaza la vista previa antigua después de que una edición nativa y su reversión hayan avanzado la revisión, aunque los bytes de la tonalidad vuelvan a coincidir. Una solicitud nueva se confirma con una entrada de deshacer y una revisión nueva. La reproducción verifica las solicitudes de Python, las confirmaciones nativas, la tonalidad y el historial intactos tras el rechazo, y el MIDI guardado y reabierto tras la aceptación. La prueba abarca una operación acotada de armadura MIDI.

```sh
python -B examples/sdk/tools-editing/compare_bounded_native_keys.py TRANSIT_CAPTURE REAPER_CAPTURE --require-bridge
```

Proporcione los dos directorios de captura a la matriz de aceptación del SDK con `--tools-native-key-bridge-evidence`. La matriz conserva las entradas para la reproducción y vuelve a comprobar las solicitudes y los recibos nativos al verificar el resultado desde otro directorio. Si no se proporciona el par, el resultado de esta comprobación opcional es `not-run`.

```sh
python -B examples/sdk/check-sdk-adoption.py OUTPUT --omit-tools --released-handoff-contract --python-site PYTHON_SITE --npm NPM_PACKAGE --tools-native-key-bridge-evidence TRANSIT_CAPTURE REAPER_CAPTURE
python -B examples/sdk/check-sdk-adoption.py OUTPUT --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
```

<a id="discover-an-installed-tool-from-a-native-selection"></a>
### Descubrir una herramienta instalada desde una selección nativa

El ejemplo de velocidad acepta una captura de notas nativas y una configuración local del host con la referencia portable, las rutas de búsqueda explícitas y una aprobación local. Explora los descriptores, resuelve el intervalo de versiones guardado y negocia la capacidad activa mediante mensajes enmarcados por entrada y salida estándar. El adaptador del DAW revisa la selección nativa antes de aplicar la propuesta preparada. El DAW guarda el proyecto nativo y gestiona deshacer.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE
```

```text
LOCAL_CONFIG = {reference, approval, toolDiscovery: {roots, target}}
SELECTED_NOTES_CSV = take ID on the first row, then start, end, channel, pitch, velocity
CAPTURE = native note and project evidence plus tool-preview, native-history.json,
          after-preview.csv, approval-before.csv, approval-after.csv and changed-package
```

Para la referencia guardada, Transit 0.7.6 seleccionó una herramienta aprobada entre tres descriptores, recibió la propuesta y cambió la velocidad de 100 a 90 en una edición nativa. Un proceso nuevo leyó el valor guardado, y una operación de deshacer en la sesión de edición restauró 100. Al cambiar los bytes del paquete instalado, el adaptador exigió renovar la aprobación local antes de iniciarlo. Las notas nativas y el historial de deshacer se conservaron durante el rechazo.

La prueba de reapertura lee la referencia portable de la herramienta desde el estado del proyecto nativo. La configuración local aporta por separado las rutas de búsqueda y la aprobación. Se abre el mismo proyecto guardado desde otro directorio y se descubre la herramienta compatible en una raíz de instalación distinta. El adaptador verifica la referencia después de aplicar, reabrir y deshacer. Sin aprobación, el descriptor se resuelve y la referencia guardada sigue legible, pero se rechazan el arranque y la edición nativa.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --project-reference EXPORTED_REFERENCE_JSON
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --reopened-reference
```

```text
LOCAL_CONFIG = {approval, toolDiscovery: {roots, target}}
CAPTURE also includes relocated.project, discovery-response.txt, approval-response.txt,
  reference-{saved,before-apply,applied,reopened,undone,approval-before,approval-after}.json,
  approval-{notes,undo}-{before,after}.txt and no-approval/tool-preview
```

<a id="hand-off-a-draft-tool-reference-in-ostfp"></a>
### Transferir una referencia de herramienta en borrador mediante OSTFP

El ejemplo lee por ID de instancia un documento opcional de referencias en borrador. Comprueba el resumen del miembro y el ID del proyecto contenedor antes de resolver el paquete instalado. Dos adaptadores ejercitaron la transferencia en Windows x64. La referencia salió de un proyecto REAPER guardado. El receptor usó la partitura exacta del paquete y sus propias rutas y aprobación para obtener una propuesta para Transit. Si solo existía una versión incompatible, conservó la referencia sin resolver, las notas y el historial nativo de deshacer.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare CAPTURE LOCAL_CONFIG SELECTED_NOTES_CSV --ostfp-reference PACKAGE INSTANCE_ID
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff PACKAGE INSTANCE_ID
```

El documento en borrador se mantiene como metadatos opacos opcionales. El adaptador de transferencia lee el archivo y prepara una propuesta para la partitura seleccionada. El DAW aplica y guarda la edición nativa. El OSTFP original, el audio vinculado, el documento Production y los bytes de la referencia se conservan en ambos resultados de descubrimiento.

El escritor del paquete en borrador prepara por defecto un cambio de velocidad en un OSTFP nuevo. Comprueba la identidad del archivo de entrada y la operación declarada, valida el documento de referencia vinculado al proyecto y usa el escritor del SDK para actualizar la partitura y el vínculo de Production afectado. Conserva los bytes exactos de la referencia y los medios. El escritor del SDK también revisa otras dependencias desconocidas. Una edición sin cambios de velocidad devuelve el archivo original byte por byte.

```sh
python examples/sdk/tools-editing/stage_ostfp_reference_velocity.py SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
node examples/sdk/tools-editing/stage-ostfp-reference-velocity.mjs SOURCE_OSTFP SELECTION_JSON PROPOSAL_JSON CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --expected-sha256 SOURCE_SHA256
python examples/sdk/tools-editing/prepare_discovered_velocity.py verify CAPTURE HOST_EXE --ostfp-handoff SOURCE_OSTFP TOOL_INSTANCE --staged-candidate CANDIDATE_OSTFP
```

Los ejemplos independientes en Python y JavaScript producen manifiestos equivalentes y miembros de partitura, Production, referencia de Tool y recursos idénticos byte por byte con la misma entrada y propuesta. Compare el manifiesto analizado y los bytes de los miembros por separado de la serialización ZIP. Compruebe que una huella de entrada obsoleta, una instancia ausente o una dependencia opaca ajena impidan crear el candidato. Use una ruta de salida nueva para cada ejecución.

La transacción de referencia guarda el archivo candidato tras comprobar la revisión esperada del punto de control. Un proceso nuevo de Python volvió a abrir el candidato preparado por JavaScript. Deshacer restauró el archivo original exacto mientras coincidía la revisión confirmada. Al rechazar una petición antigua de deshacer, se conservó la edición posterior ya aceptada.

Ambos comandos de preparación también aceptan `--operation split-notes`. Pasa la misma selección capturada y la misma propuesta a ambos comandos. El anfitrión puede registrar los ID reservados en la matriz de la selección `newNoteIds` , en el orden que usa el escritor de divisiones. El SDK rechaza las colisiones y las cantidades incorrectas. Si se usan los mismos ID, los resultados se pueden cotejar miembro por miembro aunque difiera la serialización ZIP. Al aplicar en el anfitrión nativo se comprueba el hash del candidato exacto preparado para ese anfitrión.

Cada anfitrión externo conserva su confirmación, transacción y deshacer. Registra las versiones del anfitrión, Tool y SDK, el SO, la arquitectura, el transporte y la revisión. Conserva la entrada, la propuesta, el resultado guardado y la evidencia de deshacer. Compara el contenido musical por separado de los bytes. Usa las pruebas nativas para cada formato y el adaptador independiente para evidencia de terceros.

El host puede incrustar el OSTFP completo como datos del proyecto e incluirlo en la misma entrada de Deshacer que la edición nativa de notas. Una prueba en Windows x64 guardó y reabrió en procesos separados el proyecto editado y el restaurado. El proyecto editado contenía el archivo candidato exacto. Deshacer restauró el archivo original exacto y las notas originales. El adaptador también rechazó una vista previa obsoleta tras cambiar solo el archivo incrustado. El verificador puede exportar el archivo reabierto a un nuevo archivo independiente en un sistema de archivos que admita enlaces duros.

```sh
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE
python examples/sdk/tools-editing/check_embedded_archive_velocity.py CAPTURE HANDOFF SOURCE_OSTFP CANDIDATE_OSTFP COMPETING_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

Registre un CSV y un OSTFP por fase en el directorio de captura. Use before, applied, reopened-applied, undone, reopened-undone y stale como nombres base. Cada CSV contiene el ID estable de la toma nativa en la primera línea, seguido de filas de notas con inicio, fin, canal, altura y velocidad. La captura stale debe conservar el archivo en conflicto y las notas nativas originales.

Si el DAW descarta al guardar campos de proyecto desconocidos, conserve el OSTFP como archivo independiente. El adaptador receptor lee la referencia de Tool guardada, obtiene una nueva propuesta y prepara el OSTFP por separado. El host realiza la edición nativa y gestiona Deshacer. Antes de exportar a un archivo nuevo, el verificador compara las notas reabiertas en otro proceso con el candidato verificado. El OSTFP original sigue disponible tras Deshacer en el host. La exportación representa la revisión guardada que se comprobó.

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --export-reopened EXPORTED_OSTFP
```

Use el mismo formato CSV para before, preview-native, applied, reopened-applied, undone y reopened-undone. Incluya selection.json, la propuesta de Tool y ambas partituras de vista previa en el directorio preview. Incluya en receipt.json las vinculaciones de los archivos de origen y candidato y las listas de historial before, applied y undone.

Si la aplicación exige que la exportación corresponda a un proyecto nativo guardado concreto, registra el archivo exacto que el host abrió para la observación de reapertura. Antes de escribir el OSTFP independiente, facilita el proyecto guardado actual y una captura nueva de las notas nativas.

```sh
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --record-native-save SAVED_PROJECT > NATIVE_SAVE_JSON
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP \
  --instance-id TOOL_INSTANCE --require-native-save NATIVE_SAVE_JSON CURRENT_PROJECT CURRENT_NOTES_CSV \
  --export-reopened EXPORTED_OSTFP
```

El host aporta la asociación entre el archivo nativo original y las notas observadas. La comprobación opcional verifica el archivo guardado exacto y las notas actuales. Guardar de nuevo puede cambiar la identidad del archivo aunque Deshacer haya restaurado las mismas notas. El verificador indica la diferencia antes de publicar, y el host coordina las ediciones durante la exportación.

<a id="replay-independent-daw-save-and-export-evidence"></a>
#### Repetir la verificación del guardado y la exportación de un DAW independiente

Guarda estos archivos en un solo directorio de evidencia. La selección portable contiene únicamente operation, mode, target, noteIds, startTick y endTick.

| Location | Contents |
| --- | --- |
| Root | source.ostfp, candidate.ostfp, exported.ostfp, native-save.json y el objeto archiveEditPreflight de exportación independiente como preflight.json |
| capture/ | Las seis capturas CSV nativas, selection.json, receipt.json y la propuesta y las dos partituras en preview/ |
| accepted/ | El proyecto guardado observado como project.bin y las notas observadas como notes.csv |
| notes-changed/ y project-changed/ | project.bin y notes.csv del caso, más el rechazo de exportación en refusal.json |
| origin.json | Versión 1 con instanceId, hostBuild, os, architecture y hostExecutableSha256 del host de grabación |

```sh
python examples/sdk/tools-editing/replay_native_save_export.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-save-evidence EVIDENCE --python-site SDK_SITE
python examples/sdk/check-sdk-adoption.py MATRIX --verify --python-site SDK_SITE
```

La repetición comprueba la propuesta de la herramienta, el historial nativo de Deshacer, las notas al reabrir y la identidad por bytes de la exportación OSTFP independiente. También reproduce ambos diagnósticos de guardado obsoleto y comprueba la ausencia de exportaciones en los casos rechazados. La identidad de origen procede del registro de captura. La repetición usa el SDK de Python instalado y se ejecuta sin el DAW original.

Para comparar dos receptores, pasa el segundo directorio con `--peer`, o añade `--tools-native-save-peer-evidence PEER` a la matriz. Ambas capturas deben reproducirse con binarios de host distintos y coincidir en la selección, la propuesta, las velocidades y los bytes de OSTFP. Cada host conserva sus propias identidades de proyecto y toma.

Un host que solo expone las acciones superiores de Deshacer y Rehacer puede registrar observed-native-undo-head-and-redo como historyScope y la edición deshecha como redoTop. En ese caso, before contiene como máximo la acción anterior al frente de Deshacer. Las capturas de REAPER y Transit usaron distintas vistas del historial y exportaron OSTFP con los mismos bytes.

El adaptador de referencia puede exigir un modo de guardado antes de iniciar Tool. Declare las capacidades disponibles en la lista local archiveEditFeatures. Los dos modos requieren edit-transaction. embedded-project requiere project-owned-ostfp y shared-archive-note-undo. standalone-export requiere standalone-ostfp-export. El adaptador indica las capacidades que faltan sin cambiar de modo. Declare el comportamiento comprobado en el host receptor.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export
python examples/sdk/tools-editing/check_external_archive_velocity.py CAPTURE SOURCE_OSTFP CANDIDATE_OSTFP --instance-id TOOL_INSTANCE --archive-preflight PREFLIGHT_JSON --export-reopened EXPORTED_OSTFP
```

La vista previa escribe tool-preview/staged.ostfp y tool-preview/archive-edit-preflight.json. El verificador de exportación puede exigir una comprobación previa de standalone-export cuyas vinculaciones de origen y candidato coincidan con la captura de edición. El informe registra el modo solicitado y las identidades de bytes. El host comprueba la vigencia y gestiona la aplicación y Deshacer.

<a id="replay-audited-project-sync-captures"></a>
#### Reproducir capturas auditadas de Project Sync

Active las exportaciones de mensajes nativos, las revisiones de almacenamiento y la auditoría de transacciones del host al ejecutar el ejemplo. Pase el informe, la carpeta de exportaciones y el registro original a la matriz de adopción. [Ejemplo de aceptación de Project Sync en un host](../examples/sdk/tools-editing/README.md#verify-project-sync-in-the-same-daw)

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --tools-project-sync-evidence REPORT EXPORTS HOST_LOG
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La matriz conserva el descriptor, la solicitud y la propuesta del Tool, la traza de Project Sync, las siete exportaciones OSTFP y el registro de transacciones del host. La reproducción comprueba la edición seleccionada, la vista del observador, las revisiones guardadas, Undo, Redo y la reapertura, incluidas las propuestas obsoletas, denegadas y de sesiones cerradas. El informe registra el hash del ejecutable del host. Para calificar un DAW independiente, verifique por separado el ejecutable y el origen del registro. La matriz reproduce los datos sin necesitar el ejecutable ni los binarios del plug-in.

Indique las rutas de instalación aislada con `--python-site` y `--npm` en los dos comandos de la matriz para comprobar el SDK instalado. El flujo de distribución está configurado para capturar la prueba de referencia auditada en Windows y volver a verificar sus datos en Linux. El comando de reproducción independiente puede exigir el mismo commit de origen y verificador de la captura.

```sh
python examples/sdk/tools-editing/replay_project_sync_capture.py REPORT EXPORTS HOST_LOG --source-commit COMMIT
```

<a id="publish-project-sync-from-native-daw-transactions"></a>
#### Publicar Project Sync desde transacciones nativas del DAW

El controlador de aceptación de Python usa el anfitrión y los clientes de Project Sync para las suscripciones. El backend proporciona las operaciones nativas de edición, deshacer, rehacer, guardar y reabrir. Devuelve la revisión nativa, el OSTFP incrustado y la altura y velocidad de las notas leídas del clip seleccionado. El controlador las comprueba contra la partitura antes de emitir avisos. La revisión de almacenamiento de cada punto guardado procede del DAW y se gestiona por separado de la revisión Project Sync del proyecto abierto.

```mermaid
flowchart LR
  T["VST3 Tool"] -->|"Negotiated velocity proposal"| B["DAW backend"]
  B -->|"Edit, Undo, Redo or reopen"| P["Native notes and embedded OSTFP"]
  P -->|"Observed notes and archive"| H["Project Sync host"]
  H -->|"Revision notice and scoped reply"| E["Editor Tool client"]
  H -->|"Revision notice and scoped reply"| O["Observer Tool client"]
  P -->|"Saved checkpoint"| S["OSTFP export and storage revision"]
```

La captura de REAPER 7.86 en Windows x64 usó un cargador VST3 separado para los mensajes de la herramienta y un proceso aislado del DAW para las operaciones nativas. La velocidad MIDI y el archivo incrustado cambiaron en una sola entrada del historial. Deshacer restauró ambos y Rehacer recuperó la edición. Otro proceso abrió el proyecto guardado. El observador redujo el ámbito a la altura y siguió recibiendo avisos. Se rechazaron una respuesta del ámbito anterior y una edición de la instancia previa. La prueba usa clientes Python para las vistas restringidas y observa una secuencia serializada de edición, deshacer y rehacer.

Para usar el controlador desde un adaptador, llame a `native_project_sync.capture` con los bytes del OSTFP de trabajo, el objeto del caso y el directorio de exportaciones del verificador. El controlador enumera los métodos del backend. Use otro ID de instancia al reabrir y compruebe la revisión nativa dentro de la misma operación serializada que aplica la edición o cambia el historial. El comando anterior acepta las exportaciones y el registro de transacciones resultantes.

<a id="replay-a-native-edit-made-after-a-tool-preview"></a>
#### Verificar una edición nativa posterior a la vista previa de una herramienta

El caso comienza con velocidad 100. Una herramienta propone 90, pero el DAW guarda una edición independiente a 75 antes de enviar la primera propuesta. La transacción nativa recibe la revisión de la vista previa y la rechaza con `SDK.STALE_ARTIFACT`. La nota observada, el OSTFP incrustado, las entradas superiores de Deshacer y Rehacer y la revisión del almacenamiento son iguales antes y después del rechazo. Una nueva solicitud VST3 lee 75 y propone 65. Deshacer vuelve a 75, Rehacer restaura 65 y un proceso nuevo lee 65 del proyecto guardado.

Un cliente JavaScript independiente del SDK de OSTF lee solo la altura por entrada y salida estándar. Recibe avisos del DAW después de la edición competidora, la nueva edición, Deshacer y Rehacer, aunque la altura permanezca en 77. Rechaza una respuesta anterior a la revisión solicitada e ignora mensajes de la suscripción retirada al reabrir. La edición rechazada no genera avisos.

Repita la verificación con el mismo SDK y el cliente independiente. El verificador revisa las dos solicitudes y propuestas VST3, las revisiones nativas, los bytes de cada punto guardado y los mensajes limitados a la altura. Es un escenario independiente de aceptación. La traza Project Sync de versión 5 conserva sus campos.

```sh
python examples/sdk/tools-editing/native_project_conflict.py CAPTURE --observer node examples/sdk/tools-editing/project-sync-pitch-observer.mjs
```

<a id="verify-two-editors-working-from-the-same-revision"></a>
#### Verificar dos editores que trabajan desde la misma revisión

La prueba conecta una herramienta VST3 mediante el cargador y un editor JavaScript separado por entrada y salida estándar. Ambos preparan una propuesta desde la revisión 1. JavaScript solo tiene permiso sobre la primera nota y VST3 recibe las notas seleccionadas. El adaptador vincula cada suscripción a su canal y comprueba la operación, los ID de nota y la revisión antes de solicitar el cambio nativo.

```mermaid
sequenceDiagram
  participant A as VST3 Tool
  participant H as DAW adapter
  participant B as JavaScript Tool
  H->>A: Revision 1, selected notes
  H->>B: Revision 1, first note
  Note over A,B: Both prepare a proposal for velocity 100
  B->>H: Apply 75 from revision 1
  H-->>B: Committed native edit, revision 2
  A->>H: Apply 90 from revision 1
  H-->>A: SDK.STALE_ARTIFACT
  H->>A: Refresh revision 2, velocity 75
  A->>H: Apply 65 from revision 2
  H-->>B: Revision 3, refresh to velocity 65
```

En la captura de REAPER 7.86, el adaptador rechazó las ediciones del canal de solo lectura, incluido un intento de usar el ID de la suscripción de un editor. También rechazó el intento del editor JavaScript de cambiar la segunda nota. Project Sync bloqueó la solicitud obsoleta y el control de revisión nativa rechazó una copia que simulaba haber sido enviada. Deshacer volvió al primer valor aceptado, 75. Rehacer restauró 65, y un nuevo proceso abrió el proyecto con ese valor. La suscripción anterior ya no podía editar.

La herramienta VST3 también volvió a intentarlo con la revisión actual y un ID de propuesta que la herramienta JavaScript ya había confirmado. El adaptador devolvió `SDK.IDEMPOTENCY_CONFLICT` sin añadir otra entrada al historial nativo.

La verificación independiente comprueba ambos mensajes de propuesta, los rechazos por permisos y los puntos de control nativos. Con el comando del editor también reproduce los intercambios JavaScript registrados. El DAW confirma las operaciones en serie y ambas propuestas pueden quedar pendientes.

```sh
python examples/sdk/tools-editing/native_project_two_editors.py CAPTURE --editor node examples/sdk/tools-editing/project-sync-velocity-editor.mjs
```

Para incluir este caso en la matriz de adopción, adjunte la huella del ejecutable nativo original y la versión del DAW que hizo la captura. El verificador conserva las exportaciones portables, los mensajes de las herramientas, la transcripción del editor y el registro de observaciones nativas. La verificación sin conexión comprueba el rechazo de la solicitud nativa, las entradas superiores de Deshacer y Rehacer y el proyecto leído por otro proceso del DAW. El resumen distingue el anfitrión de captura del entorno de verificación.

```sh
python examples/sdk/tools-editing/replay_native_two_editors.py CAPTURE --host-evidence HOST_EXECUTABLE --host-build "DAW name, version, OS and architecture" --retain EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-native-two-editors-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="require-a-revision-check-inside-native-apply"></a>
#### Exigir la comprobación de revisión dentro de Apply nativo

El ejemplo de edición incrustada en borrador puede exigir `native-revision-guard` dentro del campo del anfitrión `archiveEditFeatures`. Con esta capacidad, el anfitrión comprueba la revisión esperada dentro de la misma transacción serializada que modifica las notas y el OSTFP del proyecto. Si solo existe Deshacer compartido, se puede usar el ejemplo serializado anterior. Active la condición cuando el estado pueda cambiar entre la propuesta y la confirmación.

Pasar `--require-native-revision-guard` al preparar una vista previa vinculada del proyecto incrustado. Si falta la capacidad, antes de iniciar la herramienta el adaptador devuelve `TOOLS.ARCHIVE_HOST_FEATURE_UNAVAILABLE` junto con la instancia de la herramienta, la ubicación de la capacidad y la función faltante. La vista previa conserva el requisito para Apply. Si la revisión vigente difiere, devuelve `SDK.STALE_ARTIFACT` En el `/project/revision`. Aunque la comprobación previa de Apply resulte elegible, el anfitrión nativo realiza la comparación y confirma el cambio.

La oferta acotada del perfil de implementación puede declarar la función en borrador `org.ostf.draft.archive-edit.native-revision-guard.v1`. Una declaración coincidente permite continuar con las comprobaciones en ejecución. Las ofertas anteriores, las exportaciones independientes y las vistas previas sin esta condición conservan su comportamiento. REAPER verificó la ruta condicionada y el adaptador de comandos públicos de Transit se detuvo antes de la vista previa al faltar la capacidad.

Reproduzca la captura con el SDK de Python 1.0.0 publicado y el SHA-256 verificado de forma independiente de `guarded-apply-capture.json`. La captura incluye los OSTFP original y candidato, la selección nativa, el vínculo con la revisión y el intercambio del Tool por entrada y salida estándar con tramas. La comprobación verifica el cambio de velocidad de una nota, la conservación exacta de los demás archivos, los vínculos actualizados del Score y Production y las decisiones de admisión y rechazo del host. También prueba una revisión obsoleta para confirmar que la comprobación previa a Apply devuelve `SDK.STALE_ARTIFACT`. `SDK.STALE_ARTIFACT`.

```sh
python examples/sdk/tools-editing/replay_guarded_archive_apply.py CAPTURE --manifest-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --tools-guarded-archive-apply-evidence CAPTURE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La reproducción abarca la vista previa grabada y la decisión previa a Apply. La confirmación nativa, Deshacer y Rehacer requieren capturas separadas de transacciones del host. Esta prueba de referencia usa la API existente del SDK 1.0.0.

El adaptador de dos editores vincula los permisos a la instancia nativa conectada. Si se activa otra instancia con la misma revisión, Aplicar, Deshacer y Rehacer informan obsolescencia antes de enviar cambios. Una propuesta sin cambios de velocidad conserva el historial y la revisión de Project Sync. El DAW receptor comprueba la revisión nativa de forma atómica al confirmar.

En la captura estricta, active require_instance_guard. Anuncie native-project-instance-guard cuando el receptor admita mutate_project. El método recibe la operación, la instancia conectada y la revisión prevista, y comprueba ambas en el mismo paso nativo que la edición o el historial. Un cambio de proyecto después de la comprobación inicial conserva el proyecto de destino, su archivo y su historial.

El host de referencia SQLite muestra una operación Apply atómica con acceso directo a los datos. Prepare un candidato con el escritor OSTFP existente y sustituya un único punto de control usando la revisión esperada. El punto de control contiene las notas del host, los bytes OSTFP y ambas pilas del historial. Dos conexiones compiten tras comprobar la misma revisión y preparar sus candidatos. Solo se completa una sustitución. La solicitud perdedora devuelve `SDK.STALE_ARTIFACT` y el historial de Deshacer queda intacto.

```sh
python -m unittest discover -s examples/sdk/tools-editing -p test_sqlite_guarded_archive_host.py -v
```

La prueba también negocia con un Tool separado mediante entrada y salida estándar, rechaza un candidato que no coincide y verifica Deshacer, Rehacer y la reapertura en otro proceso. El host utiliza las API de paquetes y puntos de control del SDK de Python 1.0.0. Un adaptador de DAW necesita una transacción nativa con el mismo comportamiento observable.

Trate la revisión del anfitrión de referencia como un token opaco. Vincula la revisión con el identificador del proyecto y la ubicación local de la base de datos. Una copia conserva el historial al abrirse, pero rechaza las propuestas pendientes del original. Una propuesta sin cambios de velocidad conserva la revisión y ambas pilas de historial. Los puntos de control antiguos siguen siendo legibles y reciben un identificador en la primera escritura correcta.

La matriz de adopción del SDK ejecuta esta prueba de referencia como `tools-sqlite-revision-guard`, incluso cuando la suite completa de Editing Profile se ejecuta en un trabajo separado. La matriz guarda los hashes del script de prueba y del registro para poder verificarlos después de moverlos. Para reproducir las observaciones en vivo, ejecute de nuevo la prueba con el SDK instalado y el OSTFP de dos notas.

Los ejemplos de Project Sync también sustituyen el permiso del editor por una suscripción de solo lectura de notas en la misma revisión. El anfitrión rechaza una edición en cola de la suscripción retirada y las escrituras de la nueva. Conserva los bytes de trabajo, no envía avisos de cambio y puede rehacer la edición anterior. El ZIP de aceptación repite la comprobación con ambos SDK instalados.

El adaptador nativo también comprueba el cambio de permisos mientras se puede rehacer la edición. En Windows x64 se compararon las notas y el punto de guardado del DAW antes y después de cada rechazo y se verificó el OSTFP tras rehacer y reabrir. El archivo opcional `project-sync-grant-replacement.json` vincula los códigos de rechazo con los hashes de los archivos guardados. El verificador sin conexión sigue aceptando las capturas anteriores.

Un segundo DAW en Windows x64 reprodujo la misma propuesta mediante un adaptador de edición en serie. Ambos DAW devolvieron los mismos códigos de rechazo en la misma revisión, sin alterar las notas ni los datos guardados. Los archivos OSTFP coincidieron byte a byte tras aplicar, deshacer, rehacer y reabrir. La segunda captura usó la propuesta guardada y una sola entrada de deshacer para las notas y el archivo. El adaptador comprobó los permisos antes de escribir en el DAW. La negociación con una Tool activa y las transacciones frente a ediciones simultáneas requieren pruebas aparte.

```sh
python examples/sdk/tools-editing/compare_project_sync_grants.py REFERENCE_CAPTURE PEER_CAPTURE
```

Un proceso de control separado edita la primera nota después de que el adaptador comprueba la vista previa. En la prueba de Transit sin nueva comprobación, la edición concurrente cambió la velocidad de 90 a 103, y el comando anterior sobrescribió ese valor con 80. Una acción nativa de deshacer restauró 103. La comprobación antes de enviar rechazó la selección modificada. También rechazó la selección restaurada de 103 a 90 porque el historial nativo había avanzado. Ambos rechazos conservaron las notas, el historial y el punto de guardado. La comprobación de capacidades siguió rechazando operaciones que exigían una verificación atómica de la revisión en el DAW.

```sh
python examples/sdk/tools-editing/check_native_apply_interleave.py CAPTURE
```

El ZIP de aceptación permite reproducir juntos los controles de edición intercalada y la comprobación de revisión realizada por el otro DAW. Cada prueba conserva su material y su alcance. Una captura comprueba la sobrescritura y los dos rechazos de la nueva comprobación. La otra comprueba el rechazo de la revisión obsoleta en el DAW, una edición actualizada, deshacer, rehacer y reabrir.

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --native-edit-safety INTERLEAVED_CAPTURE GUARDED_CAPTURE
```

El ZIP de aceptación puede incluir las dos capturas nativas y el comparador. La verificación usa el SDK incluido para comprobar los inventarios, el registro de transacciones y los puntos de guardado. Puede ejecutarse sin instalar ninguno de los dos DAW.

El adaptador del segundo DAW también inició una Tool como proceso separado mediante entrada y salida estándar con tramas. Descubrió el paquete compatible, comprobó su aprobación local y negoció la operación activa. El adaptador inició un proceso de la Tool para cada propuesta, incluida la edición que quedó en espera después de deshacer. Si la Tool retiraba la operación al inicializarse, se la rechazaba antes de pedir una propuesta. La reproducción sin conexión comprueba el intercambio y el historial nativo resultante. El adaptador ejecuta en serie los comandos del DAW. Las ediciones simultáneas aún requieren que el DAW controle la revisión al confirmar.

```sh
python tools/package_adoption_acceptance.py ISOLATED_RUN ACCEPTANCE_ZIP --project-sync-native-pair REFERENCE_CAPTURE PEER_CAPTURE
# From the extracted bundle:
python -B examples/sdk/replay-adoption-bundle.py
```

El adaptador nativo también comprueba el cambio de permisos mientras se puede rehacer la edición. En Windows x64 se compararon las notas y el punto de guardado del DAW antes y después de cada rechazo y se verificó el OSTFP tras rehacer y reabrir. El archivo opcional `project-sync-grant-replacement.json` vincula los códigos de rechazo con los hashes de los archivos guardados. El verificador sin conexión sigue aceptando las capturas anteriores.

Al reabrir un proyecto SQLite, el anfitrión de referencia coteja la copia de trabajo con el punto de control antes de iniciar la herramienta detectada. Mantiene esa revisión durante la inicialización y la vista previa, incluso si otro proceso guarda bytes idénticos. Una exportación o revisión obsoleta conserva el archivo de trabajo y el historial de deshacer. La copia actual permite continuar con el descubrimiento, la vista previa, la aplicación, la recarga y el deshacer.

<a id="replay-native-history-with-an-embedded-ostfp"></a>
#### Revalidar el historial nativo con un OSTFP integrado

Para un archivo integrado en el proyecto, capture la edición y las acciones nativas Deshacer y Rehacer en la misma sesión. Guarde y vuelva a abrir en procesos nuevos los estados aplicado, deshecho y rehecho. Después deshaga la edición y confirme un cambio nativo independiente. Capture esa rama y vuelva a abrirla. La entrada anterior de Rehacer debe haber desaparecido y tanto las notas nativas como el archivo integrado deben permanecer en el estado deshecho.

La reproducción lee la propuesta del Tool, la selección, la vista previa y la vinculación exacta de Apply. En cada fase, conserve el CSV nativo de notas y el OSTFP extraído. Conserve las instantáneas nativas opacas anteriores a la edición, aplicadas, deshechas, rehechas y ramificadas como archivos .bin. Registre sus hashes y la identidad del host de captura en origin.json. Las columnas de history.tsv son la fase, la última entrada de Undo y la de Redo. Si el host expone la pila de Undo y solo un valor booleano para Redo, use history.json, versión 1. Cada una de las seis fases en observations registra las etiquetas de undo de la más antigua a la más reciente y el booleano canRedo. El verificador vuelve a calcular el candidato y el resultado de Apply, y comprueba el historial y los estados reabiertos.

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

En la captura de REAPER 7.86 para Windows x64, la edición cambió la velocidad de 90 a 80. Deshacer recuperó 90 y los bytes OSTFP originales. Rehacer recuperó 80 y los bytes del candidato. Tras deshacer y renombrar una pista, la acción Rehacer desapareció y se conservaron la velocidad 90 y el archivo original al reabrir.

Una segunda captura en el mismo anfitrión usa la propuesta del Editing Profile `split-notes` y la función del SDK de Python `write_ostfp_note_splits` . A 960 ticks por negra, una nota que abarca los ticks 0–1920 se convierte en dos notas que abarcan 0–480 y 960–1920. La nota ajena a la edición permanece en su sitio. La referencia guardada de la herramienta debe declarar expresamente `split-notes` Para `note-selection`. La comprobación coteja el inicio, el final, el canal, la altura y la velocidad de cada nota, además de los bytes exactos del archivo incrustado. Deshacer restaura la nota y el archivo originales. Rehacer restaura la división con su hueco. Una edición independiente después de deshacer descarta la entrada de rehacer. El ejemplo de referencia también verifica que se conservan el audio vinculado y los ajustes de la herramienta.

Compara dos capturas con el mismo OSTFP de origen, instancia de la herramienta, selección, propuesta e ID reservados para las notas. Cada captura debe superar la verificación individual de aplicación e historial. La comparación coteja las notas de cada fase y el contenido de los paquetes candidatos. Las huellas de los ZIP pueden diferir entre anfitriones. El informe conserva ambos historiales y los identificadores registrados de sus ejecutables. Comprueba también el origen de las grabaciones al evaluar implementaciones independientes.

```sh
python examples/sdk/tools-editing/replay_embedded_archive_history.py FIRST --peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --tools-embedded-history-evidence FIRST --tools-embedded-history-peer SECOND
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

En Windows x64, Transit 0.7.6 reprodujo la propuesta del Tool capturada para REAPER 7.86. Los dos hosts coincidieron en las posiciones, las velocidades y los bytes exactos del OSTFP. En Transit, un solo Undo nativo restauró las notas y el archivo, Redo volvió a aplicar la división, y cambiar el nombre de una pista tras Undo eliminó Redo. Cuatro procesos nuevos de Transit reabrieron de forma independiente los proyectos aplicado, deshecho, rehecho y ramificado, y recuperaron los estados esperados.

En la primera prueba de Transit se perdieron datos del archivo cuando el comentario de una sola pista se truncó a 4096 caracteres al reabrir. La captura correcta guardó datos privados de prueba en 20 campos de comentarios. La prueba abarca la reproducción de la propuesta conservada y una entrada de historial nativo en un contexto de edición serializado. La negociación en vivo y las ediciones simultáneas requieren evidencia adicional del host.

Para vincular una vista previa con su aplicación, proporcione el ID del proyecto del host y su revisión al capturar las notas. Use un ID limitado a la sesión del host y una revisión que avance con los cambios del proyecto. Justo antes de aplicar, capture la selección actual, el archivo de origen, el candidato y las capacidades del host. Compare los valores dentro de la transacción o del contexto de edición serializado que aplica la propuesta.

```sh
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode embedded-project --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode embedded-project --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION
```

La comprobación devuelve el campo que difiere y el ID de la instancia de Tool. Si faltan capacidades del host, también se bloquea la aplicación. Un resultado apto es una comprobación de solo lectura de la instantánea proporcionada. El host debe conservar el mismo contexto durante la escritura y gestionar Deshacer.

El adaptador puede declarar cada modo de guardado en Implementation Profile 1.0. La declaración de referencia usa un Claim de edición acotado para el modo incrustado y uno de escritura acotado para la exportación independiente. Ambos especifican OSTFP Manifest 2.0.0 y un ID de función provisional que identifica el modo. El SDK general devuelve unknown para las condiciones acotadas. Antes de iniciar Tool, el adaptador comprueba la función, el límite de bytes y las dependencias. Después comprueba por separado el estado actual del host.

```sh
python examples/sdk/tools-editing/archive_edit_profile.py declare HOST_CONFIG --implementation-id org.example.host --implementation-name "Example Host" --implementation-version 1.0.0
python examples/sdk/tools-editing/archive_edit_profile.py assess PROFILE_JSON --offer standalone-export --mode standalone-export --package-size OSTFP_BYTES
python examples/sdk/tools-editing/prepare_discovered_velocity.py prepare OUTPUT HOST_CONFIG SELECTED_NOTES_CSV --ostfp-reference SOURCE_OSTFP TOOL_INSTANCE --archive-edit-mode standalone-export --archive-profile-offer PROFILE_JSON standalone-export --native-project-id PROJECT_ID --native-revision REVISION
python examples/sdk/tools-editing/verify_archive_edit_apply.py OUTPUT/tool-preview/archive-apply-binding.json CURRENT_HOST_CONFIG CURRENT_NOTES_CSV CURRENT_OSTFP STAGED_OSTFP --mode standalone-export --native-project-id CURRENT_PROJECT_ID --native-revision CURRENT_REVISION --archive-profile PROFILE_JSON
```

Guarde el resultado de la declaración como PROFILE_JSON. La aplicación requiere los mismos bytes del perfil que se usaron para preparar el candidato. Los ID pertenecen al adaptador de referencia provisional y las declaraciones describen el modo que ofrece el host. Son independientes del inventario de capacidades del SDK instalado.

Ejecute la prueba de edición de archivos desde el árbol de código con los SDK instalados de Python y JavaScript. El ejecutor genera el OSTFP de entrada y la herramienta local de prueba. Comprueba ambos modos de guardado, compara ambos escritores y verifica la conservación exacta de la referencia de Tool, el WAV y el adjunto. La prueba incrustada comprueba el guardado y Deshacer en nuevas conexiones SQLite. La prueba independiente crea un archivo nuevo y rechaza destinos existentes. También se rechazan perfiles o revisiones obsoletos y se comprueban, antes de iniciar Tool, ofertas incompatibles o capacidades ausentes.

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY
python examples/sdk/tools-editing/check_archive_edit_acceptance.py CAPTURE_DIRECTORY --verify
```

La verificación compara los bytes conservados y vuelve a ejecutar los hosts de referencia en un directorio temporal. La matriz de adopción del SDK incluye esta comprobación cuando se habilitan las pruebas de Tools. La prueba usa almacenamiento de referencia y un proceso Tool con comunicación enmarcada. La compatibilidad del DAW nativo requiere una captura separada.

Al recopilar resultados de distintos sistemas operativos, indique el commit de Git usado para cada captura. El comprobante registra el sistema, la arquitectura, las versiones de los entornos y ambos SDK, y las huellas del vector y del informe. La comparación verifica los archivos conservados y coteja los manifiestos analizados y los bytes exactos de los demás miembros. Registra por separado la huella de cada ZIP de origen para admitir encabezados propios de la plataforma.

```sh
python examples/sdk/tools-editing/check_archive_edit_acceptance.py NEW_CAPTURE_DIRECTORY --source-commit SOURCE_COMMIT
python examples/sdk/tools-editing/compare_archive_edit_acceptance.py --source-commit SOURCE_COMMIT --capture Windows WINDOWS_DIRECTORY --capture Linux LINUX_DIRECTORY --capture Darwin MACOS_DIRECTORY
```

La tarea de Tools compara los tres directorios capturados. El informe identifica los hosts y el almacenamiento de referencia, y cada captura conserva su evidencia local.

<a id="verify-a-note-split-alongside-bound-ostfp-audio"></a>
### Verificar una división de nota con audio vinculado en OSTFP

El ejemplo usa la propuesta existente de Editing Profile, el escritor OSTFP de divisiones y la API de posición de Audio Region nativa. Guarda y reabre la división conservando el WAV, un adjunto opaco, el canal y el recorte de audio. Solo cambian la partitura, su huella en Production Session y las huellas afectadas en el manifiesto. Deshacer restaura el ZIP original byte por byte. Si solo cambia el audio vinculado tras la vista previa, se rechaza la aplicación obsoleta y el paquete más reciente permanece en el disco.

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify
python examples/sdk/tools-editing/check_split_package_audio.py PACKAGE_CAPTURE --verify --native NATIVE_CAPTURE HOST_EXE
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify
```

La prueba mediante un puente al DAW coteja la misma solicitud y propuesta y observa por separado las notas MIDI y el clip de audio. Las capturas de antes, aplicación, reapertura y deshacer anotan la frecuencia, el fotograma inicial, el final exclusivo y el inicio en la fuente. En REAPER 7.86 para Windows x64 las cuatro capturas dieron 48000, 0, 11250 y 19. Una sola operación de deshacer restauró las notas. El DAW manejó el MIDI nativo y la posición del audio, y el SDK de referencia se encargó de la lectura y escritura OSTFP.

Para comprobar el render fuera de línea, usa un proyecto a 48 kHz y renderiza 11750 fotogramas PCM16 mono desde el inicio de la línea de tiempo. Conserva los fundidos de 10 ms en los bordes del clip nativo. Guarda las versiones anterior, aplicada y deshecha y el control con un fotograma de desplazamiento de la fuente en el directorio audio-renders de la captura. El verificador comprueba la identidad exacta del PCM entre los tres renders, compara con la fuente las muestras entre fundidos y comprueba por separado la cola silenciosa y el control desplazado.

```text
NATIVE_CAPTURE/audio-renders/{before,applied,undone,offset-control}.wav
```

```sh
python examples/sdk/tools-editing/check_split_package_audio.py PAIRED_CAPTURE --javascript --verify --native NATIVE_CAPTURE HOST_EXE --rendered-audio
```

El cargador de referencia C++ para Windows obtiene la misma división directamente del módulo VST3 de prueba de Editing Profile. El host de referencia Python negocia la operación declarada, prepara la respuesta y guarda la transacción en SQLite. Tras deshacer, al reabrir el almacén se obtiene el ZIP original en la revisión 3. Si cambia el WAV vinculado tras la vista previa, la revisión competidora 2 permanece al volver a conectar y la propuesta obsoleta no añade un paso de deshacer. La repetición verifica las huellas del cargador y del módulo, la propuesta capturada, el proyecto ajeno y el audio archivado.

```sh
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE
python examples/sdk/tools-editing/check_split_package_audio.py VST3_CAPTURE --javascript --vst3 PROFILE_LOADER PROFILE_MODULE --verify
```

<a id="match-an-independent-host-transaction-log"></a>
### Cotejar el registro de transacciones de un anfitrión independiente

Active la auditoría de transacciones del anfitrión en la prueba de inicio junto con el descubrimiento y las trazas de inicialización. El adaptador aporta el ejecutable y la compilación del DAW, su registro y los artefactos conservados. La prueba coteja previsión, guardado, reapertura y deshacer para Core independiente y OSTFP, también tras el descubrimiento. Verifica contra las exportaciones la solicitud y propuesta de edición, los archivos de vista previa y guardado, la partitura reabierta, el proyecto restaurado y la profundidad de deshacer.

El registro JSON de versión 1 incluye la compilación y una entrada por caso auditado, en el orden de captura. Cada caso indica su formato, nombre, resumen de la traza de inicio y cuatro eventos ordenados. Los campos son los siguientes. Los resúmenes SHA-256 cubren los bytes exactos de los archivos o trazas de comunicación.

```text
format = OSTF-Tools-Editing-Host-Transactions
version = 1
hostBuild
cases[] = {format, case, initializeSha256, events}
events[0] = {stage: preview, requestSha256, proposalSha256, candidateSha256, workingSha256, undoDepth}
events[1] = {stage: save, projectSha256, undoDepth}
events[2] = {stage: reopen, scoreSha256}
events[3] = {stage: undo, workingSha256, undoDepth}
```

```sh
python examples/sdk/tools-editing/check_draft_startup_adapter.py --host-adapter DAW_ADAPTER --host-build DAW_BUILD --require-discovery --require-initialize-trace --require-host-transactions --evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS
python examples/sdk/tools-editing/check_draft_startup_adapter.py --verify-evidence artifacts/daw-report.json --artifacts artifacts/daw-exports --daw-executable DAW_EXECUTABLE --daw-log DAW_TRANSACTIONS --require-host-transactions
```

La auditoría coteja el registro aportado con los artefactos comprobados. Un resultado de interoperabilidad de terceros requiere además constancia de su procedencia en el DAW independiente. Conserve la compilación, la identidad del ejecutable y los registros nativos junto con la captura.

<a id="stacked-note-instrument-acceptance"></a>
## Aceptación del instrumento con notas de la misma altura

La partitura de prueba solapa dos notas A4 en una pista. El evento de presión señala la primera. Python y JavaScript reabren un OSTFP y comparan los bytes exactos de la partitura, los intervalos de nota de la Visit, el destino de la presión y la relación entre Source Tick y fotograma. La vista previa nativa asigna una voz distinta a cada ID, aplica una regla de presión a ganancia a la primera voz y termina las voces por separado. Compara el bloque completo con los bloques divididos, verifica el PCM dentro de la tolerancia y comprueba el silencio tras reiniciar.

La comprobación previa rechaza la conversión del caso a un canal MIDI 1.0 fijo. Informa del canal y la tecla compartidos y del destino de la presión por separado, con Source Tick e ID afectados. Los códigos pertenecen al ejemplo de referencia. La conversión general y la exportación a MPE o MIDI 2.0 requieren comprobar sus capacidades y rutas.

[Partitura con notas de la misma altura](../../../../examples/sdk/stacked-notes.ostf) · [Prueba del instrumento nativo](../../../../sdk/portable-dsp/examples/c-api/check_instrument_adoption.py) · [Comparación en JavaScript](../../../../examples/sdk/check-instrument-adoption.mjs)

```sh
python sdk/portable-dsp/examples/c-api/check_instrument_adoption.py PATH_TO_SHARED_LIBRARY examples/sdk/stacked-notes.ostf > instrument.json
node examples/sdk/check-instrument-adoption.mjs instrument.json
```

<a id="clap-note-identity-and-scoped-cancellation"></a>
### Identidad de notas CLAP y cancelación dirigida

El host CLAP autónomo lee un plan acotado de preescucha generado con las ventanas Visit y MIDI del SDK. El ejemplo amplía por 256 la relación entre Source Tick y fotograma. Convierte la presión guardada en una relación CLAP Volume dirigida a la nota y compara la salida con voces de Portable DSP renderizadas por separado.

La prueba usa el ID CLAP para detener la segunda nota propia después de terminar la primera. Una nota iniciada por separado en el mismo canal y altura sigue sonando hasta su propio final. El host comprueba los eventos Note End, el silencio tras el final y la coincidencia del PCM al cambiar las particiones.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-clap-note-adoption.py CLAP_HOST NATIVE_CLAP_MODULE --export artifacts/clap-note
```

[Compilar el instrumento CLAP de notas nativas](../sdk/portable-dsp/README.md#address-stacked-notes-by-clap-note-id) · [Prueba de aceptación del SDK a CLAP](../../../../examples/sdk/check-clap-note-adoption.py)

<a id="compare-midi-routes-before-export"></a>
### Comparar rutas MIDI antes de exportar

Ejecute la comprobación de referencia sobre una partitura con dos notas la4 superpuestas. El informe JSON indica el ID del evento, el tick de origen y el motivo para rechazar la ruta MIDI 1.0 de un solo canal. MPE utiliza canales miembro distintos. MIDI 2.0 UMP utiliza índices de nota distintos e indica que los paquetes omiten los ID de nota de OSTF.

```sh
python examples/sdk/check-midi-expression-preflight.py
```

Si la ruta elegida solo dispone de un canal o índice, el informe identifica la segunda nota y devuelve una salida vacía. Esta comprobación sin conexión prepara los paquetes en memoria. La entrega y el sonido efectivos dependen del host y del instrumento receptores.

<a id="replay-both-routes-from-the-same-score"></a>
#### Reproducir ambas rutas desde la misma partitura

Proporcione una biblioteca local de FluidSynth y el receptor independiente MIDI 2.0 compilado a partir de los ejemplos de Portable DSP. El comando vuelve a abrir desde OSTFP la misma partitura comprobada y envía los mensajes aceptados a ambos receptores en las mismas posiciones de trama a 48 kHz.

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER
```

La comprobación MPE compara el PCM con y sin el evento de presión y verifica que la otra voz permanece idéntica byte a byte. La comprobación MIDI 2.0 compara una forma de onda calculada de forma independiente, rechaza la falta de reinicio y detecta un cambio del índice de nota. Ambas verifican que, tras la reapertura, su propio PCM se conserva. Los receptores usan modelos sonoros distintos. Las pruebas miden audio sin conexión.


<a id="compare-host-delivery-and-retained-captures"></a>
#### Comparar la entrega del host y las capturas conservadas

Añada el host CLAP de referencia y su módulo MIDI 2.0 para comparar las llamadas de procesamiento. Proporcione los directorios de capturas de aislamiento MPE y de contraste UMP para cotejar las observaciones guardadas con la misma partitura de la comprobación previa. Si cambia un paquete UMP, el JSON indica su posición, trama, índice de nota y las palabras esperadas y recibidas.

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --clap CLAP_HOST CLAP_MODULE --host-evidence MPE_ISOLATION UMP_CONTRAST
```


<a id="check-a-native-daw-export-against-the-same-audition"></a>
#### Comprobar la exportación de un DAW con el mismo material de prueba

Añada el directorio que contiene el Clip File de origen, ambas exportaciones, los archivos nativos del proyecto y, cuando sea aplicable, el control de presión. El verificador vincula el origen al mismo material de prueba antes de comparar ambas exportaciones. En modo estricto, una exportación que cambie el material de prueba produce un estado de salida de error y un informe JSON. La entrega al callback se mide por separado.

```sh
python examples/sdk/check-midi-expression-receivers.py FLUIDSYNTH_LIBRARY UMP_RECEIVER --host-export-evidence CAPTURE --require-lossless-host-export
```


<a id="mpe-note-identity-and-channel-reuse"></a>
### Identidad de nota MPE y reutilización de canales

El planificador de referencia toma una ruta de perfil MPE suministrada por el host y asigna notas A4 solapadas a canales miembro distintos. Convierte la presión dirigida a una nota en Channel Pressure para su miembro activo. El simulador MIDI comprueba que Note Off termina únicamente su nota y que la presión del miembro reutilizado es cero antes del siguiente Note On.

Un perfil sin confirmar, una zona no válida, canales miembro insuficientes, una Upper Zone heredada, una expresión sin asignación y presión para una nota liberada provocan el rechazo del plan completo e identifican el objeto. Para eventos temporales se incluye el Source Tick. La Upper Zone heredada requiere su propia asignación porque el perfil MPE de MIDI-CI sitúa al Manager en el canal más bajo. [Especificación del perfil MPE de MIDI-CI](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf)

La exportación incluye las partituras de la prueba dentro de archivos OSTFP y la secuencia ordenada de bytes. JavaScript reabre los archivos y reproduce los mensajes en memoria. El ejemplo emplea la información de perfil suministrada por el host. La negociación con dispositivos, la E/S MIDI en vivo y la conversión general a MPE quedan fuera de esta prueba.

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption
```

[Planificador MPE en Python](../../../../examples/sdk/check-mpe-adoption.py) · [Simulación del receptor MIDI en JavaScript](../../../../examples/sdk/check-mpe-adoption.mjs)

<a id="confirm-the-mpe-route-before-sending-notes"></a>
#### Confirmar la ruta MPE antes de enviar notas

El iniciador y el respondedor de referencia intercambian SysEx MIDI-CI v2 entre procesos locales. Parten de dos MUID conocidos en un mismo enlace. El iniciador comprueba la lista de perfiles del canal y consulta los canales disponibles y el soporte de presión. Solicita un canal gestor y dos miembros, verifica el aviso de activación por difusión y confirma la asignación actual mediante una consulta dirigida antes de generar notas con el planificador existente.

```sh
python examples/sdk/check-mpe-profile-negotiation.py MPE_PLAN --midi-output negotiated.mid
```

El ejemplo registra cada solicitud y respuesta. Si el interlocutor es incorrecto, falta soporte de presión, la zona está activa, falta una confirmación o la asignación difiere, emite un diagnóstico sin eventos de interpretación. El intercambio correcto produjo exactamente el MIDI usado en la reactivación medida. La prueba usa mensajes posteriores a Discovery en un enlace aislado.

[Ejemplo de negociación](../../../../examples/sdk/check-mpe-profile-negotiation.py) · [Respondedor de referencia](../../../../examples/sdk/mpe-ci-reference-responder.py) · [MIDI-CI v1.2 y configuración de perfiles](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=39) · [Configuración del perfil MPE](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-120-UM_v2-0-3_MIDI_Polyphonic_Expression_Profile.pdf#page=13)

<a id="check-discovery-and-stop-when-the-route-is-withdrawn"></a>
#### Comprobar Discovery y detener el envío si se retira la ruta

La sesión local genera un MUID nuevo, difunde Discovery y comprueba la dirección de la respuesta y el Output Path ID devuelto antes de negociar MPE. El enlace privado debe producir exactamente una respuesta utilizable. La prueba verifica los paquetes MIDI por separado y puede retirar o redimensionar el perfil cuando ya se han iniciado dos notas. Una respuesta perdida, una retirada o cambio de tamaño, o la invalidación de cualquiera de los MUID detiene los eventos restantes. Un informe de otro canal permite continuar en el orden previsto.

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN
```

La sesión detenida informa de las notas que ya se enviaron y seguían activas. El host se encarga de recuperar las voces pendientes y de decidir si vuelve a descubrir y negociar la ruta. La prueba local usa un marcador del transporte por paquete para reproducir el punto de retirada. Los transportes MIDI no confirman los paquetes de interpretación de esta forma.

[Comprobación de la sesión](../../../../examples/sdk/check-mpe-ci-session.py) · [Discovery y gestión de MUID en MIDI-CI v1.2](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-101-UM_v1-2_MIDI-CI_Specification.pdf#page=27)

<a id="re-establish-a-fresh-route-after-invalidation"></a>
#### Restablecer una ruta nueva tras la invalidación

Ejecuta la misma comprobación del enlace privado en modo de recuperación. Si se invalida alguno de los MUID, la reproducción se detiene. El punto de referencia debe confirmar que liberó las dos notas activas antes de repetir Discovery. El lado invalidado usa un MUID nuevo. El iniciador confirma la nueva asignación y vuelve a reproducir desde el principio. Sin confirmación de reinicio o con una respuesta de un MUID retirado, se impide volver a empezar.

```sh
python examples/sdk/check-mpe-ci-session.py MPE_PLAN --recovery
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

El reinicio del punto final pertenece al transporte privado de prueba. MIDI-CI no exige desactivar perfiles al invalidar un MUID. En una comprobación de audio separada, el host CLAP de referencia tocó el mismo prefijo y reinició el instrumento con ambas notas activas. Verificó el silencio y el rechazo de los dos Note Off anteriores. Volver a reproducir desde el inicio reprodujo el PCM sin interrupción muestra por muestra.

El flujo de distribución del SDK reutiliza el plan MPE generado con los paquetes instalados. Ejecuta las pruebas de sesión privada y recuperación en Linux, macOS y Windows, y guarda ambos informes en el artefacto MIDI-CI. En Windows también compila la sonda WinMM y ejecuta la prueba `portable_dsp_winmm_ci_parser` de CTest. Las pruebas usan un interlocutor de referencia y mensajes SysEx sintéticos, sin conectar dispositivos MIDI.

El artefacto incluye el plan, su OSTFP de prueba y ambos informes. Verifica los archivos extraídos con el SDK de Python empleado para la captura.

```sh
python examples/sdk/check-mpe-ci-session.py CAPTURE/plan --verify CAPTURE/session.json CAPTURE/recovery.json
```

El verificador reabre el OSTFP, reproduce los mensajes guardados de Discovery y perfil, comprueba los eventos de interpretación exactos y verifica qué notas activas y MUID cambiaron. Los rechazos anteriores al establecimiento de una ruta o a la reanudación se comprueban mediante los códigos de resultado registrados. El resumen JSON incluye los hashes de la partitura y de ambos informes, así como el número de casos.

La comparación de distribución reabre las capturas de Linux, macOS y Windows. Verifica los archivos y el commit de origen de cada comprobante, y luego compara la partitura recuperada y los eventos de interpretación en orden. Discovery utiliza MUID nuevos, por lo que cada informe conserva su propio hash. El resumen se incluye en el artefacto de la matriz de distribución.

```sh
python examples/sdk/compare-mpe-ci-captures.py --source-commit COMMIT \
  --capture Linux LINUX_CAPTURE --capture Darwin MACOS_CAPTURE --capture Windows WINDOWS_CAPTURE
```

<a id="select-a-windows-midi-connection"></a>
#### Elegir una conexión MIDI en Windows

Compila el objetivo independiente de Windows `portable_dsp_mpe_winmm_probe`. Enumera los puertos WinMM y usa sus nombres exactos. La prueba en seco comprueba la selección sin abrir los puertos. Discovery abre ambos puertos y envía SysEx de MIDI-CI. Para cambiar el perfil MPE de un dispositivo dedicado, usa la opción de activación independiente.

```sh
python examples/sdk/check-mpe-ci-winmm.py PROBE --list
python examples/sdk/check-mpe-ci-winmm.py PROBE --dry-run --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --discover --input "INPUT PORT" --output "OUTPUT PORT"
python examples/sdk/check-mpe-ci-winmm.py PROBE --enable-profile --input "INPUT PORT" --output "OUTPUT PORT"
```

La sonda nativa vuelve a comprobar los nombres antes de abrir los puertos. Usa búferes SysEx de tamaño limitado y rechaza mensajes incompletos al agotar la espera, datos mal formados y desbordamientos. La compilación en Windows, la enumeración de puertos, la prueba del analizador nativo y el protocolo entre procesos se verificaron sin abrir puertos. El descubrimiento MIDI-CI y la activación del perfil físicos requieren una prueba con un dispositivo dedicado.

[Adaptador WinMM](../../../../examples/sdk/check-mpe-ci-winmm.py) · [Búferes de entrada SysEx de WinMM](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midiinaddbuffer) · [Salida SysEx de WinMM](https://learn.microsoft.com/en-us/windows/win32/api/mmeapi/nf-mmeapi-midioutlongmsg)

<a id="compare-an-imported-mpe-midi-file-at-the-clap-input"></a>
#### Comparar un MIDI MPE importado en la entrada CLAP

Compila el módulo MIDI sinusoidal polifónico con `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON` y usa su registro de entrada MIDI CLAP. Importa el MIDI original producido por el ejemplo de reproductor independiente, asigna el instrumento de observación, guarda, vuelve a abrir y renderiza. El verificador coteja los bytes MIDI importados con el plan en el OSTFP reabierto antes de comparar orden, canales y fotogramas absolutos. Los diagnósticos JSON cuentan los canales desde cero.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_sine_poly_clap
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json
```

En un DAW independiente de Windows el proyecto guardado conservó los canales miembros MIDI 2 y 3. La ruta interna envió todas las notas y presiones capturadas por el canal 1. El segundo Note On coincidió con un Note Off prematuro de la primera nota. La presión prevista para el fotograma 3072 llegó al canal 1 en el 3075. El observador polifónico captura la presión, pero no la traduce a audio. En FluidSynth, con los mismos bytes MIDI, la presión redujo el pico del canal objetivo. El otro canal y el intervalo anterior a la presión se mantuvieron. Los resultados describen las dos rutas probadas. No se probó la negociación MIDI-CI.

<a id="replay-the-same-plan-in-a-clap-mpe-instrument"></a>
#### Reproducir el mismo plan en un instrumento MPE CLAP

El instrumento CLAP usa el gestor 1 y los miembros 2 y 3. El host inicializa la presión a cero al comenzar cada nota. El instrumento aplica la presión posterior como ganancia lineal a la nota sostenida en ese miembro. Al reutilizar el canal comienza una nueva voz interna y la anterior conserva su apagado.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_mpe_clap
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN CLAP_HOST MPE_CLAP_MODULE
```

El ejecutor verifica el OSTFP reabierto y envía diez paquetes MIDI en las posiciones exactas. La prueba de Windows x64 compara 10.240 fotogramas estéreo a 48 kHz con tres voces generadas por separado. Verifica PCM idéntico con bloques de 257 y 509 fotogramas, silencio tras reiniciar una nota activa y rechazo de un bloque con canales fusionados. El host de este ejemplo conserva la asignación de canales MPE suministrada. La ruta es fija y no negocia MIDI-CI.

Para observar las llamadas MPE, compila Portable DSP, el módulo CLAP y el host de referencia con el CRT de depuración compartido de Windows. El modo verifica primero que puede detectar asignaciones del instrumento y una lectura síncrona. Luego mide solo las llamadas de procesamiento, incluidos los controles con entrada MIDI rechazada.

```sh
python examples/sdk/check-mpe-clap-playback.py MPE_PLAN DEBUG_CLAP_HOST DEBUG_MPE_MODULE --observe-process
```

En Windows x64 se midieron 980 llamadas a 48 kHz con bloques de 257 y 509 fotogramas. Durante las llamadas no se registraron asignaciones ni liberaciones en el CRT de depuración compartido, ni operaciones de E/S del proceso. La calibración detectó cinco asignaciones, cinco liberaciones y una lectura síncrona. También pasaron las pruebas de PCM y reinicio. La planificación del dispositivo, las esperas de subprocesos y otros asignadores requieren pruebas separadas.

Uso `--midi-output performance.mid` en el comando de reproducción para exportar los mismos eventos sin los controles de panorama de SoundFont. Importa el archivo en el DAW, asigna el instrumento MPE con trazado, guarda, vuelve a abrir y renderiza 10.240 fotogramas estéreo a 48 kHz. La comparación WAV opcional contrasta Float32 o PCM24 sin dither con una señal calculada de forma independiente.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid TRACE.json --without-stereo-pan --reference-instrument-wave RENDER.wav
```

Un segundo DAW en Windows x64 conservó ambos canales miembro y las diez posiciones de evento antes y después de reabrir. En el fotograma 4096 envió Channel Pressure cero antes del Note Off saliente. La prueba requiere el orden inverso para conservar la fase de liberación de la voz saliente e inicializar la siguiente voz. Ambas trazas notificaron `mpe-reuse-pressure-before-release`, y ambos renders produjeron PCM idéntico. La primera diferencia respecto de la referencia apareció en el fotograma 4096.

Añadir `--reuse-delay-control` tanto a la exportación MIDI como a la comprobación de entrega para usar un archivo de control independiente. El reinicio y Note On entrantes pasan del fotograma 4096 al 4097, mientras el Note Off saliente queda en 4096. En el mismo DAW las diez posiciones coincidieron antes y después de reabrir, con PCM idéntico y un error máximo inferior a 7e-8 frente a la señal de control. El cambio de un fotograma es explícito en el archivo de control.

Una etapa explícita de eventos MIDI en el segundo DAW superó la prueba original sin desplazamientos. Solo para esta prueba, retuvo Channel Pressure cero en el miembro 2 hasta el siguiente paquete. Si ese paquete era la liberación de A4 en el mismo miembro y fotograma, emitió la liberación seguida de presión cero. Después reenvió el Note On entrante y conservó todos los paquetes y posiciones. Los dos PCM coincidieron muestra a muestra, con un error máximo inferior a 7e-8 respecto de la señal original.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN performance.mid FIRST_TRACE.json --without-stereo-pan --reference-instrument-wave FIRST.wav --after-reopen REOPENED_TRACE.json REOPENED.wav
```

La comprobación combinada exige que ambas capturas coincidan con el plan original y la forma de onda de referencia, y que el PCM decodificado sea idéntico. Si el host cambia el fotograma o reordena paquetes, se rechaza el par aunque coincidan los renders. Para el uso general, el host necesita saber explícitamente qué presión inicializa la nota nueva. Un evento de presión cero también puede ser una edición intencional de la nota que está sonando.

Con `--state-package STATE.ostfp`, la misma comprobación obtiene la ganancia de referencia del OSTFP. Exige el mismo Score, el ID exacto del instrumento CLAP y un estado de Production Session con hash verificado. La decodificación del estado es propia del instrumento de referencia. En una prueba local, un puente entregó al proyecto nativo del DAW los bytes opacos obtenidos con el SDK instalado. La ganancia guardada de 0,5 se mantuvo al reabrir y ambos renders coincidieron con su señal de referencia. La comprobación con la ganancia predeterminada rechazó esos mismos renders.

<a id="recover-the-measured-render-without-the-instrument"></a>
#### Recuperar el render medido sin el instrumento

El borrador de congelación permite transportar esta audición como reemplazo previo al mezclador. El emisor deriva un Score lineal para el reloj de la audición, multiplica por 1024 los ticks de notas y presión de la prueba y usa la única Visit idéntica como reproducción lineal. Conserva el Score y el paquete de estado originales. Antes de preparar el WAV estéreo, comprueba la secuencia de eventos capturada y su forma de onda frente a la ganancia vinculada.

```sh
python examples/sdk/check-mpe-frozen-handoff.py stage MPE_PLAN STATE.ostfp TRACE.json RENDER.wav HANDOFF
python examples/sdk/check-mpe-frozen-handoff.py receive HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 recovered.wav
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256
```

El receptor toma el SHA-256 de un registro de transferencia autorizado y verifica el estado de origen exacto, incluidos el Score y el estado del instrumento. Recupera el WAV sin instanciar el instrumento y conserva su estado en el paquete. Este receptor acotado rechaza cambios en el estado de origen o el rango. Los SDK de Python y JavaScript instalados generaron resultados de congelación idénticos byte a byte. Un DAW abrió el audio recuperado en una pista sin efectos y renderizó los mismos 10.240 fotogramas PCM antes y después de reabrir. El ejemplo usa el borrador de congelación y la importación de audio del DAW.

[Borrador de Track Freeze](../spec/6.0/TRACK_FREEZE_DRAFT.md) · [Transferencia con Python](../../../../examples/sdk/check-mpe-frozen-handoff.py) · [Reproducción con JavaScript](../../../../examples/sdk/check-mpe-frozen-handoff.mjs)

Cuando el host encuentra el instrumento CLAP correspondiente, prepara la descongelación y vuelve a generar el MIDI desde el Score lineal restaurado. El ejemplo exporta los bytes exactos del estado enlazado y el MIDI regenerado. El paquete resultante conserva el Score y el WAV retenido. Si el ID del instrumento es distinto, no se prepara la operación.

```sh
python examples/sdk/check-mpe-frozen-handoff.py unfreeze HANDOFF/linear.ostfp HANDOFF/frozen.ostfp AUTHORIZED_FROZEN_SHA256 RESTORED --instrument-id org.ostf.portable-dsp.sine-mpe-reference
node examples/sdk/check-mpe-frozen-handoff.mjs HANDOFF/linear.ostfp HANDOFF/frozen.ostfp recovered.wav AUTHORIZED_FROZEN_SHA256 RESTORED/unfrozen.ostfp
```

La comprobación JavaScript reproduce el mismo ZIP descongelado. En la transferencia medida, un puente local importó el MIDI regenerado y entregó el estado guardado al instrumento CLAP del DAW mediante la etapa explícita de ordenación. Las diez entradas del instrumento coincidieron con la audición original antes y después de reabrir y el PCM decodificado fue idéntico al WAV congelado. Las comprobaciones usan renders fuera de línea. El descubrimiento, los cambios del proyecto y Deshacer corresponden a cada implementación.

Para reproducir en tiempo real, coloca la audición en un fotograma conocido del proyecto. Registra la entrada CLAP y captura el bucle WASAPI del proceso anfitrión a 48 kHz en estéreo. La prueba usa la posición declarada para los tiempos MIDI y alinea el bucle por la primera muestra activa para comparar la forma de onda. Esa alineación no desplaza los tiempos MIDI previstos.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN replay.mid TRACE.json --without-stereo-pan --project-start-frame 12000 --state-package STATE.ostfp --process-loopback RECEIPT.json CAPTURE.f32le
```

Con la etapa de ordenación instalada, el DAW Windows entregó los diez paquetes sin cambios en las posiciones previstas. La captura no registró discontinuidades ni errores de marcas temporales. La señal coincidió con la forma de onda de ganancia 0,5 con un error máximo inferior a 6.4e-9. Cuando faltó la etapa, se observó presión cero antes de Note Off y falló la comparación de la señal. Esta ejecución midió la entrega en tiempo de proyecto y el PCM de salida. El host de referencia mide por separado el heap y la E/S.

Para medir la duración de las llamadas, configura `OSTF_CLAP_CALLBACK_TIMING=1` en el entorno del host con el módulo que permite trazas, y pasa `--require-callback-timing` al mismo verificador. El observador mide la duración de la llamada al instrumento, incluido el trazado de eventos activado, y guarda los datos al desactivar el instrumento. El verificador agrupa las llamadas por tamaño real de bloque y detecta errores, observaciones incompletas y tiempos superiores al período del bloque.

A 48 kHz, se midió la misma ruta ordenada del DAW con bloques efectivos de 144 y 1024 fotogramas. Para la primera ejecución se solicitaron 128. En 1438 y 181 llamadas, los máximos fueron 0,285 ms y 0,154 ms, respectivamente. Ninguna llamada superó el período de su bloque. Ambas capturas coincidieron en los diez paquetes MIDI y en el PCM alineado. La medición cubre la llamada al instrumento. Los plazos globales del host y las causas de espera requieren comprobaciones separadas.

<a id="render-mpe-member-messages-with-a-standalone-receiver"></a>
#### Renderizar mensajes MPE con un receptor independiente

Compile el ejemplo de C++ con una instalación de Portable DSP. El receptor recibe posiciones absolutas en muestras y bytes MIDI de los canales miembro 2 y 3. El controlador usa el reloj Source Tick del SDK y estira los eventos por un factor de 256 para una audición. El receptor aplica Channel Pressure a la ganancia de la voz correspondiente. El receptor no recibe IDs persistentes de notas OSTF.

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=INSTALL
cmake --build BUILD --config Release --target portable_dsp_mpe_members
node examples/sdk/check-mpe-adoption.mjs artifacts/mpe-adoption PATH_TO_RECEIVER
```

Compare 2.112 muestras mono a 48 kHz con una forma de onda independiente, con un error absoluto máximo de 2e-7. La prueba exige igualdad exacta con dos divisiones en bloques y silencio tras reiniciar una voz activa. Se rechazan sin audio la omisión de la inicialización de presión, un Note Off con clave incorrecta y un byte MIDI extra. Use `--mpe-receiver PATH_TO_RECEIVER` para registrar este caso opcional en la matriz de aceptación. El receptor reutiliza el reloj público y la API del ejemplo Portable DSP. La negociación y la transmisión MIDI en vivo se comprueban por separado.

[Receptor MPE de C++](../../../../sdk/portable-dsp/examples/standalone/play_mpe_members.cpp) · [Ejecutor de la matriz de aceptación](../../../../examples/sdk/check-sdk-adoption.py)

<a id="compare-mpe-playback-in-an-independent-synthesizer"></a>
#### Comparar la reproducción MPE en un sintetizador independiente

Pase una biblioteca compartida local de FluidSynth a la prueba sin conexión. El ejecutor reabre OSTFP, verifica los bytes previstos y genera un SoundFont senoidal original. El preset asigna Channel Pressure a la atenuación y panoramiza los dos miembros en lados opuestos. Compare la presión activada y desactivada, la reutilización con y sin inicialización y un mensaje All Sound Off durante notas superpuestas.

```sh
python examples/sdk/check-mpe-adoption.py artifacts/mpe-adoption
python examples/sdk/check-mpe-fluidsynth.py artifacts/mpe-adoption PATH_TO_FLUIDSYNTH_LIBRARY artifacts/mpe-fluidsynth
```

El canal no afectado debe coincidir exactamente. Tras la cola de liberación, el canal reutilizado debe coincidir con una nota nueva mientras suena el mismo segundo miembro. El control con presión residual debe seguir atenuado. El informe registra la versión del receptor, la plataforma, las posiciones en muestras y los hashes. La ruta sin conexión se configura explícitamente. La negociación MIDI-CI y la transmisión en vivo se prueban por separado. FluidSynth es una dependencia externa opcional con su propia licencia.

[Prueba con un receptor independiente](../../../../examples/sdk/check-mpe-fluidsynth.py) · [Descargas y licencia de FluidSynth](https://www.fluidsynth.org/download/) · [Especificación de SoundFont](https://www.synthfont.com/sfspec24.pdf#page=39)

<a id="capture-mpe-timing-on-a-dedicated-winmm-loopback"></a>
#### Capturar tiempos MPE en un bucle WinMM dedicado

Compile la sonda de Windows y enumere sus puertos. Seleccione solo la entrada y la salida conectadas a un bucle de prueba dedicado. El ejecutor vuelve a abrir el mismo OSTFP y envía los bytes aprobados de nota y presión. Comprueba el orden y los tiempos con las marcas temporales del controlador WinMM. El margen de 25 ms es un umbral de diagnóstico independiente de los requisitos de audio en tiempo real.

```sh
cmake --build BUILD --config Release --target portable_dsp_mpe_winmm_probe
PATH_TO_PROBE --list
python examples/sdk/check-mpe-winmm.py artifacts/mpe-adoption PATH_TO_PROBE artifacts/winmm-mpe.json --dedicated-loopback INPUT_ID OUTPUT_ID
```

El informe distingue el envío previsto, el envío del host y el intervalo de recepción del controlador. El intervalo incluye la incertidumbre medida de la llamada de inicio y la resolución de milisegundos. Un paquete ausente, alterado o tardío hace fallar la prueba. La prueba comprueba la entrega MIDI 1.0 por la ruta MPE configurada. La negociación MIDI-CI y la temporización de las devoluciones de llamada de audio requieren pruebas aparte.

[Ejecutor de la captura](../../../../examples/sdk/check-mpe-winmm.py) · [Marca temporal del controlador WinMM](https://learn.microsoft.com/en-us/windows/win32/multimedia/mim-data)

<a id="midi-20-note-index-rotation"></a>
### Rotación de índices de nota en MIDI 2.0

El host proporciona un grupo y un canal MIDI 2.0 dedicados con soporte de Pitch 7.9, gestión por nota y presión polifónica. El planificador usa el número de nota como índice temporal y transporta La4 en el atributo Pitch 7.9. La nota iniciada después se apaga primero. Su índice se reutiliza mientras la primera nota sigue sonando con su presión. Antes de reutilizar el índice se envía un mensaje de gestión por nota con las opciones Detach y Reset. [Rotación de números de nota UMP y Pitch 7.9](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=91) · [Escalado de bits MIDI](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-115-U_v1-0-2_MIDI%202.0%20Bit%20Scaling%20and%20Resolution.pdf#page=12)

Una ruta sin confirmar, la falta de índices libres o la presión fuera de la duración de la nota objetivo hacen que se rechace todo el plan. El informe identifica el elemento afectado e indica que UMP no incluye los ID persistentes de nota de OSTF. Python prepara los paquetes con la partitura Core guardada y JavaScript comprueba tono, presión y apagado con la partitura reabierta. El ejemplo usa un receptor en memoria y capacidades declaradas por el host.

```sh
python examples/sdk/check-midi2-note-rotation.py artifacts/ump-note-rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation
```

<a id="render-the-ump-with-the-standalone-receiver"></a>
#### Renderizar UMP con el receptor independiente

Compile el receptor C++ independiente con una instalación de Portable DSP y páselo a la comprobación anterior. JavaScript programa las palabras UMP con el reloj de la partitura reabierta y alarga el ejemplo 256 veces para que se oigan las tres notas La4. C++ recibe solo las dos palabras UMP y su posición de muestra. Usa el atributo Pitch para la frecuencia y el índice para dirigir la voz actual. Esta audición convierte la presión polifónica en ganancia lineal para la voz indicada.

```sh
cmake -S sdk/portable-dsp/examples/standalone -B BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL
cmake --build BUILD --config Release --target portable_dsp_ump_rotation
node examples/sdk/check-midi2-note-rotation.mjs artifacts/ump-note-rotation PATH_TO_RECEIVER
```

La prueba compara el procesamiento en un bloque y en bloques divididos, y coteja cada muestra con un cálculo sinusoidal independiente. Comprueba que un reinicio detiene una voz activa y rechaza antes de generar audio los mensajes mal enrutados o sin gestión por nota previa. El ejemplo se ejecuta sin conexión con una ruta facilitada por el host.

El flujo de aceptación compila este receptor con el paquete C++ instalado en cada sistema operativo. La comparación verifica el SDK, el sistema, la arquitectura y el resumen del ejecutable, y exige que las pruebas de PCM, reinicio y rechazo pasen en cada sistema.

<a id="replay-the-same-two-notes-through-midi-20"></a>
#### Reproducir las mismas dos notas mediante MIDI 2.0

La audición empaqueta el ejemplo Core intacto en un OSTFP y vuelve a abrirlo. Usa el mismo reloj de 48 kHz y la misma escala temporal que MPE. Ambas rutas inician las notas en los fotogramas 0 y 2400, aplican presión a la primera en el 3600 y las apagan en los fotogramas 4800 y 7200. MPE usa dos canales miembro. El receptor MIDI 2.0 usa dos índices de nota en un grupo y un canal dedicados. Los ID persistentes de OSTF se conservan en la partitura.

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER
```

El receptor comprueba la coincidencia entre distintas divisiones de bloque y el silencio tras el reinicio. El verificador compara 8000 muestras mono con una referencia sinusoidal independiente que usa la escala de valores MIDI 2.0. Tras reabrir deben coincidir las palabras de los paquetes y los bytes PCM. Si falta Per-Note Management, se rechaza la entrada antes de emitir PCM. Enviar la presión al otro índice activo produce un flujo válido y un audio incorrecto que la prueba detecta. El receptor es un ejemplo sin conexión con una ruta configurada. Su referencia incorpora las diferencias de codificación frente a MPE.

<a id="exchange-the-audition-as-a-midi-20-clip-file"></a>
#### Intercambiar la audición como archivo Clip MIDI 2.0

Exporte las dos notas, ábralas y guárdelas con otra implementación de archivos Clip MIDI 2.0. Con 24 000 ticks por negra y 120 BPM, un tick equivale a un fotograma a 48 kHz. El verificador comprueba la cabecera temporal y todos los UMP en su orden. Si cambia el destino de la presión, antes de reproducir informa de la posición del paquete, el fotograma y el grupo, canal e índice esperados. Los ID OSTF se conservan en la partitura. [Especificación de archivos Clip MIDI](https://amei.or.jp/midistandardcommittee/MIDI2.0/MIDI2.0-DOCS/M2-116-U_v1-0_MIDI_Clip_File_Specification.pdf)

Genera un archivo de audición nuevo para comprobar los tiempos del proyecto. El valor corregido de Set Tempo es de 50.000.000 unidades de 10 nanosegundos por negra. Las primeras capturas de contraste conservan un clip con 1.200 BPM en la cabecera. En esas capturas, el host de referencia procesó posiciones de cuadro explícitas. La comprobación de contraste sigue verificando esa observación y la comprobación actual del clip guardado exige el reloj corregido. [Set Tempo en UMP](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=63)

Si el DAW importa el clip a su propia representación de proyecto, exporta la pista de prueba antes de guardar. Guarda el proyecto nativo y sus archivos asociados, ábrelos en un proceso nuevo y vuelve a exportar la misma pista. Compara la interpretación exportada con la resolución de ticks y el tempo de cada archivo.

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2
```

El informe comprueba la igualdad de bytes, la estabilidad de la interpretación exportada tras reabrir y el intercambio sin pérdidas con el origen de forma independiente. Usa la opción sin pérdidas si deben mantenerse los paquetes de voz de canal, sus tiempos y el final de la audición. La comprobación abarca una prueba acotada de tempo constante y solo lee los archivos exportados.

Añade la opción de pérdidas de paquetes para revisar el archivo exportado antes de aceptarlo. El informe identifica atributos Pitch 7.9 omitidos, mensajes Per-Note Management omitidos o modificados y paquetes de voz de canal añadidos u omitidos. Si los mismos paquetes temporizados cambian de orden, también lo indica. Cada entrada incluye la posición del paquete o gesto, el fotograma exacto, el grupo y canal, el índice de nota cuando corresponde y las palabras de origen y exportación disponibles. La matriz incluye estos diagnósticos en las capturas nuevas y sigue verificando los informes anteriores.

```sh
python examples/sdk/check-addressed-ump-file-reopen.py audition.midi2 before.midi2 reopened.midi2 --packet-losses --require-lossless
```

Para conservar esta observación con las pruebas de adopción del SDK, coloca la entrada y las exportaciones en CAPTURE con los nombres `source.midi2`, `before.midi2` y `reopened.midi2`. Coloca el proyecto guardado y sus archivos asociados en el `native/` . Si la exportación conserva las direcciones de ambas notas y su evento de presión, proporciona `retargeted.midi2`, una copia de la exportación reabierta que solo cambia el índice de nota de la presión a la otra nota de la prueba. El par estable debe superar la comprobación y el cambio de dirección debe fallarla. El informe registra las identidades de los archivos nativos y si el intercambio preservó el original.

Si las exportaciones carecen de las direcciones que requiere el control, omite el archivo con la dirección cambiada. Un par estable aún puede documentar la pérdida de la conversión. El informe registra por qué no se pudo realizar el control de dirección y la consulta de instrumentos incluye ese hallazgo. La entrega por llamada se comprueba por separado.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --ump-file-reopen-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

En Windows x64, el DAW independiente abrió una copia trasladada del proyecto nativo con su archivo MIDI asociado. Ambas exportaciones conservaron 120 BPM y la misma interpretación. El nombre de exportación cambió los bytes. Frente a la entrada, las exportaciones usaron el grupo 0, omitieron los atributos de afinación de los dos Note On y cuantizaron tres posiciones en menos de una muestra a 48 kHz. Los dos clips terminaron en el último Note Off. Se rechazó un control que cambió el destino de presión solo tras reabrir. Usa la prueba de callbacks por separado para medir la entrega a CLAP.

El control de presión requiere que las dos direcciones Note Index estén activas en el Group y canal del evento de presión. Si la presión llega a otra ruta o después de la nota, el control no está disponible y se indican la dirección y la posición del evento.

Run `compare-addressed-ump-boundaries.py` con la captura del archivo, el contraste de falta de entrega y las dos capturas de callbacks. Informa de la exportación estable con pérdidas, los siete paquetes coincidentes y el PCM idéntico de los callbacks de referencia con bloques distintos, y los diagnósticos independientes de falta de entrega.

Al volver a verificar los archivos con el informe detallado, se encontraron dos mensajes Per-Note Management modificados y ocho paquetes de voz de canal añadidos en cada exportación. Los cambios se mantuvieron al guardar y reabrir.

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip audition.midi2
# Open and save audition.midi2 in another implementation as reopened.midi2.
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2
```

El intercambio con JZZ 1.9.6 y JZZ-midi-SMF 1.9.9 conservó los bytes exactos del clip en dos procesos. El clip leído produjo las mismas muestras en el receptor C++ sin conexión. Un paquete dirigido al otro índice activo siguió siendo legible por la biblioteca externa y generó una discrepancia en el verificador OSTF. La prueba cubre intercambio de archivos y renderizado sin conexión. [API de Clip de JZZ-midi-SMF](https://jazz-soft.net/doc/JZZ/midifile.html)

<a id="send-the-reopened-clip-file-to-a-clap-midi-20-instrument"></a>
#### Enviar el archivo Clip reabierto a un instrumento CLAP MIDI 2.0

El host de referencia comprueba el puerto de notas MIDI 2.0 del complemento y entrega los siete UMP con desplazamientos relativos a la llamada. A 48 kHz los canales coinciden y un bloque y las particiones de 509 fotogramas producen el mismo PCM. El ejemplo usa una ganancia de un octavo y ataque y liberación de duración cero para compararlo con el receptor autónomo. Rechaza la ausencia de Per-Note Management y el PCM cambia si la presión se envía al otro índice activo.

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_clap
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE
```

En Windows una compilación con CRT de depuración compartida permite medir memoria e I/O. La calibración observa una reserva y una liberación del módulo y una lectura síncrona del proceso. En 17 llamadas se observaron cero operaciones de reserva, liberación e I/O. La evidencia corresponde al host de referencia y a esta entrada. La reapertura nativa y la planificación en tiempo real en un DAW externo requieren capturas propias.

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap DEBUG_HOST DEBUG_MODULE --clap-observe
```

<a id="check-the-host-declaration-and-delivered-ump-independently"></a>
#### Comprobar por separado la declaración del host y los UMP recibidos

Compile el instrumento CLAP con `-DPORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Capture la declaración del puerto, los tiempos de las llamadas, los eventos y el PCM antes y después de reabrir el proyecto. Configure `OSTF_CLAP_NOTE_TRACE_DIR` en un directorio distinto para cada captura y active `OSTF_CLAP_CALLBACK_TIMING=1` y `OSTF_CLAP_CALLBACK_PCM=1`.

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32
```

El verificador presenta la declaración del host por separado de los eventos entregados. Detecta la ausencia de UMP mientras se ejecutan las llamadas de audio. Para confirmar la entrega exige las palabras UMP en el orden previsto, posiciones relativas al transporte, desplazamientos acordes con los límites de bloque, PCM coincidente con la referencia y PCM idéntico entre ejecuciones. Señala dialectos mezclados y orígenes de proyecto contradictorios. Identifica cada mensaje MIDI 1.0 observado mediante sus bytes y posición en la llamada. Los hosts que entregan MIDI 1.0 o notas nativas pueden usar una ruta verificada por separado, como el ejemplo MPE.

Para vincular ambos registros al proyecto guardado, proporciona un recibo OSTF-ClapMidi2ReopenCapture-1, el ejecutable del host, el binario del plug-in y el miembro Clip File guardado. Anota el nombre, la versión, el sistema operativo y la arquitectura del host. Identifica cada archivo por el número de bytes y el SHA-256. Registra el proyecto y los dos binarios en la raíz. Para cada observación registra un ID de sesión distinto, la acción y la identidad del proyecto, la traza y el PCM. El operador declara la sesión y la acción. La comprobación verifica los bytes y los datos de los callbacks.

```sh
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --project PROJECT --project-clip-member clips/notes.midi2 --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --capture-receipt capture.json --host-binary HOST --module INSTRUMENT.clap
```

```text
format = OSTF-ClapMidi2ReopenCapture-1
host = {name, version, os, architecture}
project, hostBinary, module = {byteLength, sha256}
observations.before = {sessionId, action: before-save, project, trace, pcm}
observations.reopened = {sessionId, action: opened-saved-project, project, trace, pcm}
```

Si un proyecto guardado en ZIP contiene un archivo MIDI 2.0 Clip File, indica la ruta de ese archivo dentro del proyecto según la estructura del host. El verificador compara el orden y la temporización de los paquetes con los de la prueba e indica si coinciden los bytes del clip. Proporciona los dos pares de captura para verificar también la entrega. El comando siguiente solo evalúa el clip guardado.

```sh
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --project PROJECT --project-clip-member clips/notes.midi2
```

El directorio trasladable contiene capture.json, intent.midi2 y saved.project, además de una traza y su PCM en cada carpeta before y reopened. Añade al recibo projectClipMember con la ruta exacta del miembro ZIP. Comprueba el directorio con la opción de evidencias de reapertura o con la matriz de adopción del SDK. El conjunto no contiene binarios ejecutables. El informe indica si las identidades registradas se cotejaron con archivos binarios locales suministrados por separado.

```sh
python examples/sdk/check-addressed-note-ump-capture.py --reopen-evidence CAPTURE --retain RELOCATED
python examples/sdk/check-sdk-adoption.py MATRIX --ump-callback-reopen-evidence RELOCATED
```

```text
CAPTURE/
  capture.json
  intent.midi2
  saved.project
  before/notes-0.json
  before/notes-0.f32
  reopened/notes-0.json
  reopened/notes-0.f32
```

Para comprobar el procedimiento completo, genere dos capturas con el host de referencia en procesos distintos.

```sh
python examples/sdk/check-addressed-note-ump-route.py PATH_TO_RECEIVER --clip reopened.midi2 --clap PATH_TO_HOST PATH_TO_MODULE --capture-reference CAPTURE
python examples/sdk/check-addressed-note-ump-capture.py reopened.midi2 --before CAPTURE/before/notes-0.json CAPTURE/before/notes-0.f32 --reopened CAPTURE/reopened/notes-0.json CAPTURE/reopened/notes-0.f32
```

En Windows x64, REAPER 7.86 cargó el instrumento MIDI 2.0 antes y después de abrir el proyecto guardado. El host declaró notas CLAP y MIDI 1.0. El archivo MIDI de control conservó las dos duraciones y ambas fases ejecutaron cientos de llamadas. El instrumento que usa exclusivamente MIDI 2.0 no recibió UMP en ninguna fase. La observación corresponde a esa versión y ruta.

Un control MIDI 1.0 utilizó el módulo de doble dialecto en un DAW Windows x64 con el controlador Null Audio. Registró un reinicio de controladores, un Note On y un Note Off antes y después de reabrir el proyecto nativo. La declaración del host no estaba disponible. Ambas fases registraron mensajes MIDI 1.0 y fueron rechazadas como entrega MIDI 2.0. La entrada era un clip nativo MIDI 1.0. La conversión desde un Clip File MIDI 2.0 requiere una captura propia.

Conserva este control por separado de la prueba de ausencia de entrega. Guarda el proyecto nativo como project.native y los registros exactos de llamadas como before.json y reopened.json. En host.json registra el alcance native-midi1-control, el nombre del host, versión, sistema operativo, arquitectura y controlador, las identidades del host y del complemento, y las huellas exactas del proyecto y los registros. La verificación exige un Note On y un Note Off MIDI 1.0 en el mismo canal y tecla, comprueba sus desplazamientos en los bloques y compara los bytes MIDI 1.0 antes y después de reabrir. La consulta del instrumento lo presenta como una observación de entrega de eventos e incluye cualquier rechazo de procesamiento en los diagnósticos.

```text
host.json
  scope = "native-midi1-control"
  host = {name, version, os, architecture, driver}
  hostBinary, module = {byteLength, sha256}
  savedProject = {byteLength, sha256} of project.native
  observations.before = {byteLength, sha256} of before.json
  observations.reopened = {byteLength, sha256} of reopened.json
```

```sh
python examples/sdk/check-addressed-note-ump-capture.py --midi1-control CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --midi1-callback-control CAPTURE
python examples/sdk/check-instrument-adoption.py MATRIX --operation midi1-independent-callback-control
```

Conserva las dos observaciones como contraste en la matriz de adopción del SDK. Coloca `intent.midi2` y el proyecto nativo del DAW independiente `captured.rpp` en la raíz de CAPTURE. Coloca cada par de `notes-0.json` y `notes-0.f32` en estos directorios `reference/before`, `reference/reopened`, `independent/before` y `independent/reopened`. El par de referencia proviene de dos procesos nuevos que usan el mismo clip. El par independiente se graba antes de guardar y tras reabrir en otro proceso.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --clap-ump-contrast-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La verificación exige que las dos capturas de referencia coincidan en el orden de los paquetes y en el PCM. En las dos capturas independientes se exige que el host no anuncie MIDI 2.0 y que no entregue UMP. La matriz también verifica la identidad del proyecto guardado y de los archivos PCM. Se vuelven a comprobar las capturas en modo de solo lectura. La entrega nativa de UMP antes de guardar y después de reabrir en otro DAW sigue siendo un caso de aceptación aparte.

<a id="check-ump-in-a-host-library-without-a-song-timeline"></a>
#### Comprobar UMP en una biblioteca anfitriona sin línea de tiempo

Una biblioteca anfitriona autónoma puede suministrar la prueba mediante desplazamientos en fotogramas y dos palabras UMP. La comprobación usa un origen de renderizado conocido, cero de forma predeterminada, y compara la declaración del puerto, los desplazamientos de las llamadas, el orden de los paquetes y el PCM. El informe se limita a una renderización de llamadas. Para evaluar el guardado y la reapertura, usa la comprobación emparejada del proyecto.

Una biblioteca anfitriona CLAP de desarrollo independiente entregó los siete paquetes a 48 kHz en Windows x64. Las particiones de 509 y 257 fotogramas produjeron PCM idéntico byte por byte y coincidieron con el anfitrión de referencia. Con los manejadores predeterminados de la biblioteca, el verificador conservó las pruebas de paquetes y PCM e informó `CLAP_HOST_DIALECT_UNKNOWN`. La aplicación puede anunciar el dialecto MIDI 2.0 que implementa mediante la extensión de puertos de notas del anfitrión CLAP. Registra esa declaración por separado del flujo de paquetes.

En una segunda ejecución, una corrección local en el enlace del anfitrión permitió que la extensión de puertos de notas devolviera la declaración MIDI 2.0 durante la activación. Ambas particiones superaron las comprobaciones de declaración, eventos y PCM con el mismo binario del complemento. Esta evidencia corresponde a la compilación probada de la biblioteca anfitriona. La reapertura de proyectos DAW y la salida de dispositivo tienen pruebas propias.

```sh
python examples/sdk/check-addressed-note-ump-route.py --write-clip intent.midi2
python examples/sdk/check-addressed-note-ump-route.py --write-packets packets.txt
# Use a trace-enabled CLAP build and set OSTF_CLAP_NOTE_TRACE_DIR to CAPTURE.
# Enable OSTF_CLAP_CALLBACK_TIMING=1 and OSTF_CLAP_CALLBACK_PCM=1.
CLAP_HOST CLAP_MODULE --sine-ump-callback-render < packets.txt
python examples/sdk/check-addressed-note-ump-capture.py intent.midi2 --callback-render CAPTURE/notes-0.json CAPTURE/notes-0.f32
```

<a id="use-one-instrument-with-configured-midi-20-and-mpe-routes"></a>
#### Usar un instrumento con rutas configuradas de MIDI 2.0 y MPE

El instrumento de referencia declara MIDI sin procesar y MIDI 2.0 en un puerto y prefiere MIDI 2.0. El host selecciona una codificación disponible y establece la ruta. Para MPE usa los canales miembro 2 y 3 y envía la inicialización de presión. Para MIDI 2.0 usa el grupo 4, el canal 3 y dos índices de nota. El instrumento conserva una ruta configurada hasta el reinicio. Rechaza el bloque que contiene eventos dirigidos a ambas rutas antes de actualizar audio o voces.

El MIDI sin procesar de canales no asignados no afecta a las voces configuradas ni consume el límite de procesamiento. Un miembro sin inicializar ignora Note On hasta recibir la inicialización de presión. El informe MPE identifica el MIDI de canales no asignados y verifica las notas admitidas con los paquetes y el PCM previstos.

Usa el instrumento senoidal MIDI 1.0 como control sonoro para la misma entrada. En un host Windows x64 con Null Audio a 48 kHz y 512 fotogramas por llamada, guarda y vuelve a abrir un clip con dos notas A4 solapadas. En este host, las llamadas entregaron ambas notas consecutivamente por el canal 1. En ambas capturas, el host envió CC121 al iniciar el transporte, seguido de velocidades 64 y 96, con reactivación en el fotograma 2400 y Note Off final en el 4800. El instrumento simple produjo 6000 fotogramas PCM estéreo idénticos antes y después de reabrir, incluida la liberación. El instrumento de alcance delimitado completó todas las llamadas y produjo silencio porque el canal 1 queda fuera de sus canales miembros MPE. Estas observaciones corresponden al PCM de las llamadas y al enrutamiento MIDI 1.0. La salida de dispositivo y la entrega MIDI 2.0 nativa tienen casos de aceptación separados.

Compila ambos módulos de onda senoidal con `PORTABLE_DSP_CLAP_NOTE_TRACE=ON`. Sitio `OSTF_CLAP_NOTE_TRACE_DIR` a un directorio nuevo para cada ejecución y activa `OSTF_CLAP_CALLBACK_TIMING=1` y `OSTF_CLAP_CALLBACK_PCM=1`. Pasa la traza JSON de la instancia activa y conserva el archivo homónimo `.f32` a su lado.

```sh
python examples/sdk/check-clap-midi1-route-control.py --plain PLAIN_BEFORE.json PLAIN_REOPENED.json --scoped SCOPED_BEFORE.json SCOPED_REOPENED.json
```

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_ump_mpe_clap
python examples/sdk/tools-editing/render_stacked_note_reference.py C_ABI_LIBRARY REFERENCE --no-envelope
python examples/sdk/check-addressed-note-mpe-route.py --midi intent.mid --project PROJECT --reference REFERENCE/expressed.wav --before BEFORE.json BEFORE.f32 --reopened REOPENED.json REOPENED.f32 --require-dual
```

En Windows x64, REAPER 7.86 usó el puerto MIDI sin procesar para la ruta MPE configurada. Los siete mensajes coincidieron antes de guardar y después de reabrir. Los 8000 fotogramas estéreo coincidieron exactamente con la referencia MPE independiente. El mismo módulo aceptó los siete paquetes MIDI 2.0 del host de referencia. Cada ruta usa la referencia de su codificación.

Una segunda captura de REAPER envió una nota por el canal MIDI 9 desde otra pista al mismo puerto. Los informes antes y después de reabrir identifican ambos eventos fuera de ruta y confirman el mismo PCM. El host de referencia comprueba el PCM al intercalar 257 mensajes de canales no asignados durante la reproducción MIDI 2.0. El validador CLAP independiente en Windows registró 33 pruebas aprobadas, cero fallos y 11 omitidas.

<a id="replay-the-saved-gates-and-pressure-refusal"></a>
#### Volver a verificar los intervalos guardados y el rechazo de la presión

Conserve las capturas originales de notas y audio con el proyecto nativo, el MIDI de audición y el WAV de referencia independiente. Guarde la comparación aceptada y un control que solo cambie el canal de presión de la primera nota de 2 a 9. El control reutiliza el PCM original. La verificación comprueba las notas guardadas, confirma el inicio y fin de la nota separada del canal 9 en ambas fases y comprueba que el control no seleccione la ruta MPE.

```text
CAPTURE/
  intent.mid
  captured.rpp
  expressed.wav
  before-notes.csv
  after-notes.csv
  before/notes-0.json
  before/notes-0.f32
  after/notes-0.json
  after/notes-0.f32
  dual-mpe-route.json
  before-retargeted.json
  retargeted-refusal.json
```

```sh
python examples/sdk/check-addressed-note-mpe-route.py --isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --dual-mpe-isolation-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La verificación de la matriz vuelve a calcular ambos resultados con las entradas conservadas. Utiliza los bytes del proyecto para identificar la captura y las notas guardadas para comprobar los intervalos. No inicia el DAW al verificar.

<a id="bank-and-program-at-a-visit-entry"></a>
### Banco y programa al inicio de una Visit

El material de prueba inicia la reproducción en Source Tick 3840. Asocia los últimos MSB y LSB de Bank Select con orden explícito antes de Program Change en el mismo bus lógico y canal. Un Tick anterior se informa por separado. Un Bank Select ordenado después del Program Change no afecta a ese programa.

El host de referencia prepara los mensajes Bank Select y Program Change de MIDI 1.0 o un paquete Program Change de MIDI 2.0 con Bank Valid, según el destino configurado. El Group de UMP se obtiene del enrutamiento del host. Las comprobaciones usan salidas en memoria independientes para ambos protocolos. [Especificación de Program Change de MIDI 2.0](https://amei-music.github.io/midi2.0-docs/amei-pdf/M2-104-UM_v1-1-2_UMP_and_MIDI_2-0_Protocol_Specification.pdf#page=56)

Los datos de banco incompletos, el orden ambiguo y el canal sin resolver impiden generar el mensaje de programa. Un programa OSTF resuelto tampoco genera mensajes en un protocolo sin destino configurado en el host. Los casos que cambian la ruta del host reabren los mismos bytes OSTFP.

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
node examples/sdk/check-midi-entry.mjs artifacts/midi-entry
```

[Script Python de material de prueba](../../../../examples/sdk/check-midi-entry.py) · [Comparación en JavaScript](../../../../examples/sdk/check-midi-entry.mjs)

<a id="ostfp-handoff-with-retained-audio"></a>
## Transferencia de OSTFP con audio conservado

El host de referencia abre el OSTFP con el complemento nativo ausente. Conserva los ajustes opacos vinculados, indica que el preset externo opcional está sin resolver y compara los datos suministrados por el host con el resumen declarado. El preset se declara como recurso externo genérico. Los datos verificados pueden entregarse al consumidor previsto.

El anfitrión de referencia puede comprobar un comprobante obligatorio para escuchar audio guardado. Requiere los SHA-256 del OSTFP y del comprobante revisado por separado. El suplemento privado org.example.ostf.handoff-receipt 1.0.0 debe contener los bytes revisados del comprobante. El anfitrión comprueba también los datos guardados y el intervalo de ticks antes de escribir un WAV nuevo. [Prueba de aceptación](../../../../examples/sdk/test_ostfp_handoff_preview.py)

Vuelve a abrir el mismo OSTFP en el anfitrión JavaScript con el directorio de pruebas que contiene report.json. Indica los dos SHA-256 revisados y una ruta nueva para el WAV. El anfitrión reevalúa el suplemento obligatorio, valida los datos del audio guardado y deriva los límites de fotogramas del score. Puedes comparar directamente los hashes de WAV y PCM con el resultado de Python.

```sh
node examples/sdk/check-ostfp-handoff.mjs FIXTURES --reviewed-companion-archive PROJECT.ostfp --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --export-reviewed-companion-preview NEW.wav
```

Para aplicar audio conservado y revisado a un proyecto de referencia, indica el SHA-256 del archivo al solicitar la aprobación de reproducción y al aplicarla. El anfitrión SQLite vincula la revisión del suplemento obligatorio a la misma revisión que la selección de audio. Una conexión nueva puede reabrir el audio guardado y su revisión. Deshacer elimina la selección y su revisión juntas y conserva el OSTFP exacto.

El ejemplo compara las identidades de la partitura, Production, el documento del grafo DSP, la entrada, los ajustes y el WAV conservado. Comprueba el canal de origen y el intervalo en Tick antes de decodificar. Si cambia la entrada, el grafo, los ajustes o el intervalo solicitado, se rechaza antes de decodificar el PCM. La relación sigue sin evaluarse porque la forma de onda se creó por separado.

El script de Python exporta el OSTFP aceptado, tres archivos modificados y el informe. El de JavaScript reabre cada archivo y verifica el recurso conservado, la ruta, los ajustes, el preset y las dependencias modificadas. El ejemplo usa el material fijo de 5.4 y las migraciones admitidas para crear un OSTFP 2.0. [Prueba de transferencia en Python](../../../../examples/sdk/check-ostfp-handoff.py) · [Comprobación de archivos en JavaScript](../../../../examples/sdk/check-ostfp-handoff.mjs)

Si un miembro no supera la comprobación SHA-256, el validador de la edición devuelve la ruta del miembro junto con el código de error. Un error de integridad de bytes no tiene un JSON Pointer.

Si falta un miembro declarado o una ruta se declara dos veces, la comprobación previa informa del campo de ruta en el manifiesto y del ID del recurso o documento cuando está disponible. Se conserva el código de manifiesto inválido. La transferencia a DAWproject se rechaza antes de escribir y conserva el archivo de origen y los proyectos ya exportados.

```sh
python tools/bootstrap_baseline.py
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff --with-missing-members
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff
```

<a id="transfer-instrument-state-between-hosts"></a>
### Transferir el estado de un instrumento entre anfitriones

Resuelva el instrumento por su formato de plug-in e ID y lea su estado vinculado de Production con el lector de OSTFP. El anfitrión CLAP de referencia guarda una ganancia de 0,5 y el script incorpora el estado a un OSTFP y lo restaura en otro proceso. El receptor compara ambos canales de una prueba A4 de 64 cuadros a 48 kHz con la forma de onda esperada y vuelve a guardar los mismos bytes de estado.

La ausencia del instrumento, un ID distinto y una versión de estado rechazada conservan el archivo original. Los diagnósticos identifican el instrumento, el miembro de estado y el campo de Production. El SDK rechaza un resumen de miembro distinto antes de abrir el instrumento. Puede verificar el resumen de un preset externo opcional con los bytes entregados por el anfitrión. El ejemplo deja Bank y Program sin asignar y conserva el estado nativo guardado al verificar el preset externo.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_poly_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/instrument-transfer
```

[Prueba del estado del instrumento](../../../../examples/sdk/check-instrument-preset-transfer.py) · [Verificación de la transferencia en JavaScript](../../../../examples/sdk/check-instrument-preset-transfer.mjs)

El mismo ejecutor prueba un preset externo obligatorio que contiene el estado serializado del instrumento de referencia. El receptor contrasta los bytes autorizados con el manifiesto y exige que sean idénticos al estado nativo guardado antes de crear el instrumento. La ausencia de bytes, un hash incorrecto y un preset con un hash declarado que difiere del estado guardado se rechazan antes de llamar al anfitrión. El caso autorizado restaura el instrumento desde los bytes externos en un proceso nuevo. Añade `--require-external-recall` al verificador JavaScript para exigir esta evidencia.

Conserva la identidad del archivo de la evaluación anterior antes de solicitar el ajuste preestablecido. Si cambia el OSTFP seleccionado, el receptor de referencia devuelve SDK.STALE_ARTIFACT en /originalIdentity/sha256 antes de iniciar el instrumento. La prueba cambia únicamente el comentario del ZIP y usa el ajuste correcto. El verificador de JavaScript puede exigir esta prueba con --require-archive-freshness.

En un anfitrión independiente, guarda el proyecto nativo tras cargar el estado autorizado. Ábrelo en otro proceso y guarda una segunda captura. Extrae el estado del instrumento de ambos proyectos en el formato del anfitrión y exporta el mismo intervalo estéreo Float32 a 48 kHz antes y después de reabrir. Exporta también un control con otro preset y las mismas notas y extensión. El verificador compara los estados extraídos con el preset del OSTFP, confirma la coincidencia exacta del PCM y exige una forma de onda distinta para el control.

```sh
python examples/sdk/check-instrument-recall-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET SAVED_PROJECT REOPENED_PROJECT SAVED_STATE REOPENED_STATE RECALLED_WAV REOPENED_WAV CONTROL_WAV --instrument-id CLAP_ID
```

Para conservar dos capturas independientes de recuperación fuera de línea, coloque `source.ostfp`, `preset.bin` y `capture.json` en la raíz de la evidencia. Coloque los archivos de los hosts en `primary` y `peer`. Cada directorio contiene `saved-project`, `reopened-project`, `saved-state.bin`, `reopened-state.bin`, `control-state.bin`, `recalled.wav`, `reopened.wav` y `control.wav`. Registre en el acta de la captura el ID del instrumento, el alcance de los eventos y las huellas del host, del instrumento, de los proyectos y del estado alternativo. El verificador comprueba la autorización del preset y los bytes del estado extraído con el SDK de desarrollo.

```sh
python examples/sdk/check-instrument-recall-capture.py --evidence EVIDENCE --archive-sha256 REVIEWED_SHA256 --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-native-recall-evidence EVIDENCE
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall
```

Pasa --archive-sha256 con el hash registrado en la revisión anterior del OSTFP para asociar la reproducción de la captura a ese archivo. Incluso si solo cambia el comentario ZIP, el verificador lo rechaza antes de leer el proyecto nativo y el PCM. Las capturas de Transit y REAPER coincidieron con la identidad registrada del archivo.

El verificador de JavaScript comprueba el preset archivado y el PCM sin conexión con una implementación independiente del SDK. Verifica el OSTFP revisado antes de leer el preset o las capturas de los hosts. Cada host debe reproducir su PCM original al reabrir. El informe también identifica el primer fotograma que difiere entre los hosts.

```sh
node examples/sdk/check-instrument-recall-capture.mjs EVIDENCE --archive-sha256 REVIEWED_SHA256
```

El resultado de JavaScript abarca la restauración del estado del preset y el guardado y la reapertura sin conexión. La entrega de eventos de nota, la ejecución en tiempo real y la salida física requieren evidencia específica.

Las pruebas de distribución generan una captura sintética de dos hosts y la reproducen con el wheel de Python y el paquete npm instalados. El informe registra seis controles de rechazo y su resultado queda fijado mediante un hash. Para reproducir una observación de un DAW real, utilice los datos de la captura original.


La consulta de evidencia del instrumento también acepta el SHA-256 del OSTFP revisado para la operación preset-native-state-recall. Si coincide, el resultado incluye la identidad del archivo original. Si no coincide, devuelve SDK.STALE_ARTIFACT antes de volver a verificar la captura del host.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-native-state-recall --archive-sha256 REVIEWED_SHA256
```

Dos hosts independientes guardaron y recuperaron los mismos 12 bytes autorizados de estado CLAP. En cada host, la exportación estéreo Float32 de 24 000 fotogramas a 48 kHz coincidió después de reabrir el proyecto en un proceso nuevo, y cambiar el preset alteró la exportación de control. El audio de los dos hosts empezó a diferir en el fotograma 2 400, donde comienza su segunda nota MIDI 1.0 del mismo tono. La consulta informa de la recuperación verificada y de la diferencia PCM entre hosts mediante `REFERENCE.HOST_PCM_DIFFERS`. [Verificador de recuperación en dos hosts](../../../../examples/sdk/check-instrument-recall-capture.py)

Para el control de notas superpuestas, reproduzca los proyectos guardados y reabiertos con un instrumento capaz de registrar callbacks. Guarde cada traza de notas CLAP y su WAV Float32 en el directorio delivery, por ejemplo como same-channel-primary-saved.json y same-channel-primary-saved.wav. Los casos son same-channel y separate-channels, los roles son primary y peer y las fases son saved y reopened. En delivery/capture.json, registre el SHA-256 del instrumento como instrumentExecutableSha256. El verificador usa la línea temporal en segundos de CLAP y comprueba que los eventos y el PCM se mantienen al reabrir.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-overlap-delivery
```

Las notas están previstas entre los fotogramas 0–4 800 y 2 400–7 200. En el caso de un mismo canal, un host envió los cuatro eventos en sus posiciones previstas sin identificadores de nota. El otro host envió un fin de nota para la primera en el fotograma 2 400 antes de iniciar la segunda, que terminó en 4 800. La secuencia se mantuvo al reabrir. Con canales separados, el primer host conservó ambas duraciones y envió las notas por canales distintos. El segundo volvió a enviar ambas notas al primer canal y acortó las duraciones. La consulta de capacidades informa de estas observaciones por separado de la recuperación del preset.

Para probar instancias separadas, asigne una nota a cada una de dos copias del mismo instrumento y cargue el preset autorizado en ambas. Exporte la mezcla y cada pista aislada como control. Repita la exportación de la mezcla tras abrir el proyecto guardado en un proceso nuevo. Conserve las capturas de ambos hosts en split-instances, dentro del conjunto de recuperación. Use primary y peer como prefijos de los hosts.

| Archivos por host | Evidence |
| --- | --- |
| primary-saved-project y primary-reopened-project | Bytes del proyecto nativo verificados con savedProjectSha256 y reopenedProjectSha256 en el registro de primary |
| primary-saved-1.json, primary-saved-1-state.bin y los archivos equivalentes de la instancia 2 y de la fase reopened | Traza CLAP y bytes del preset extraídos de cada instancia |
| primary-saved.wav, primary-reopened.wav, primary-solo-first.wav y primary-solo-second.wav | Exportaciones de mezcla y pistas aisladas en estéreo Float32 que cubren los mismos 24 000 fotogramas a 48 kHz |

Guarde los registros de primary y peer y el valor instrumentExecutableSha256 en split-instances/capture.json. El verificador comprueba el estado y la duración de cada nota en su instancia, la coincidencia exacta del PCM al reabrir y la suma de las pistas aisladas. Ambos hosts reprodujeron la misma mezcla de 24 000 fotogramas byte por byte. En cada host, la mezcla difirió de la suma de los controles aislados como máximo en 3,73 × 10⁻⁹ en amplitud Float32.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-instances
```

Para probar la presión en la primera de las notas aisladas, use la posición y el valor de la partitura. Guarde el proyecto, vuelva a abrirlo en un proceso nuevo y capture las dos entradas CLAP, ambos estados del instrumento, la mezcla completa y el solo de la segunda nota. Guarde las capturas en split-pressure del mismo conjunto, con los nombres de archivo de split-instances y los mismos campos en capture.json. Omita la exportación solo-first. El verificador usa los solos sin presión, confirma que el de la segunda nota permanece igual, localiza los eventos de presión entregados y comprueba la mezcla durante el resto de la nota y su liberación.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-split-pressure
```

En el caso medido a 48 kHz, el valor de presión 32 de la partitura se aplica al primer la en el fotograma 3 600. Un host entregó CLAP Pressure en ese punto y su mezcla estéreo coincidió con la ganancia esperada de 32/127 en la primera voz, con un error absoluto máximo de 3,73 × 10⁻⁹. El otro host entregó los inicios y finales de las notas. La traza no contenía CLAP Pressure y la mezcla coincidió con el control sin presión. Ambos hosts repitieron sus respectivos resultados al reabrir y los solos de la segunda nota coincidieron con sus referencias. La consulta indica la ausencia de presión mediante `REFERENCE.CLAP_PRESSURE_NOT_DELIVERED` en la ruta observada.

El instrumento sinusoidal de referencia permite traducir la presión a ganancia sin conexión cuando la nota objetivo tiene su propia instancia. Multiplique por la proporción de presión la ganancia del preset autorizado. En la prueba a 48 kHz, la ganancia permanece en 0,5 antes del fotograma 3600 y luego pasa a 0,5 × 32/127. Compartir la instancia con otra nota de la partitura devuelve `REFERENCE.GAIN_TARGET_NOT_ISOLATED` con ambos ID de nota. Esta política de audición corresponde al instrumento de referencia y a su formato de estado.

Genere la prueba offline con el SDK Python del checkout. El comando escribe el mismo OSTFP y preset autorizado usados en las capturas, un plan por fotogramas y cuatro WAV estéreo Float32 de referencia calculados con la fórmula senoidal. El plan incluye los intervalos y velocidades de las notas, el objetivo, el salto de ganancia, el rechazo de una instancia compartida y las huellas de la prueba. Los WAV generados contienen los resultados esperados.

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE
```

Para comprobar un solo anfitrión, aplique el plan, guarde el proyecto y vuelva a abrirlo. Conserve en el directorio generado las instantáneas nativas como saved-project y reopened-project. Nombre las trazas saved-first.json y saved-second.json, y use los nombres correspondientes al reabrir. Guarde los bytes de estado como saved-first-state.bin y con el mismo patrón para la otra instancia y fase. Añada saved.wav, reopened.wav y solo-second.wav. Registre host, hostVersion, os, architecture, hostExecutableSha256, instrumentExecutableSha256, savedProjectSha256 y reopenedProjectSha256 en capture.json. El verificador reproduce los datos esperados y compara los eventos recibidos y el PCM decodificado. Use la opción de comparación cuando disponga de una captura independiente de otro sistema operativo.

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-capture
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-hosts OTHER_CAPTURE
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-captures OTHER_CAPTURE
```

La comparación entre anfitriones exige dos ejecutables distintos y permite la misma compilación del instrumento en el mismo sistema operativo. REAPER 7.86 y Transit 0.7.6 en Windows x64 entregaron el cambio de ganancia en el fotograma 3600 con la misma compilación del instrumento CLAP. Cada anfitrión guardó y reabrió su propio proyecto con los estados autorizados de ambas instancias. Las cuatro exportaciones estéreo decodificadas coincidieron byte a byte durante los 24.000 fotogramas. También coincidieron los dos solos intactos. Esto verifica la ruta offline de Windows observada en dos anfitriones.

Compile el ejemplo CLAP de notas nativas con `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` y establezca `OSTF_CLAP_PARAMETER_TRACE=1` para capturar. Guarde los proyectos del anfitrión par antes y después de reabrir, ambos estados y trazas por fase, ambas mezclas y el segundo solo en `split-gain`. Use los nombres de la prueba con instancias separadas, sin el prefijo del anfitrión. Registre las huellas de los proyectos y del ejecutable del instrumento, hostRole, instanceByNote y sharedInstanceByNote en capture.json. Incluya los controles sin presión y de presión nativa. El verificador comprueba el salto de ganancia recibido, el estado, el solo intacto, la identidad del PCM tras reabrir y la tolerancia frente a la salida de presión nativa.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain
```

En la captura de Windows x64, la ruta alternativa entregó la ganancia 0,12598425 en el fotograma 3600 en ambas fases. El audio renderizado difirió como máximo en 3,73 × 10⁻⁹ respecto al render con presión nativa del otro anfitrión. La consulta de presión nativa sigue registrando la pérdida de entrega original en el anfitrión par.

Para comparar esta ruta offline entre sistemas operativos, conserve una matriz capturada de forma independiente en cada sistema con el mismo OSTFP, preset y versión del SDK. La comparación reproduce ambos paquetes, exige binarios nativos distintos y comprueba la ruta y el rechazo de una instancia compartida. Informa por separado de la igualdad de bytes PCM y del error máximo de muestra. Si una muestra supera la tolerancia absoluta de 2⁻²², indica el primer fotograma y canal afectados. La comprobación cubre el renderizado offline.

```sh
python examples/sdk/check-instrument-adoption.py FIRST_MATRIX --compare-isolated-gain SECOND_MATRIX
```

Para comprobar el cambio de ganancia durante la reproducción, active las trazas de duración de callbacks y de PCM con `OSTF_CLAP_CALLBACK_TIMING=1` y `OSTF_CLAP_CALLBACK_PCM=1`. Abra los proyectos guardados y reabiertos en procesos nuevos con dos tamaños de callback. Capture las dos salidas antes del máster silenciado. Guarde los bytes de estado, la traza y la salida Float32 intercalada de cada instrumento en `gain-playback`, con los prefijos short-saved, short-reopened, long-saved y long-reopened. Para cada prefijo, guarde el proyecto como PREFIX-project y los archivos de cada instrumento como PREFIX-N-state.bin, PREFIX-N.json y PREFIX-N.f32, donde N es 1 o 2. Registre en capture.json la huella del instrumento y, para cada ejecución, el controlador, la frecuencia de muestreo, el tamaño de bloque informado y la posición final de reproducción.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-playback
```

El verificador alinea el PCM de cada instrumento con el reloj del proyecto mediante los eventos recibidos. Comprueba el cambio de ganancia, compara 12.000 fotogramas por instancia entre reproducciones y coteja la suma con la mezcla offline. En REAPER 7.86 para Windows x64 se observaron bloques de 144 y 1.024 fotogramas a 48 kHz. La suma difirió como máximo en 3,73 × 10⁻⁹ de la mezcla offline y cada callback medido se ejecutó dentro de la duración de su bloque. La observación cubre el callback del plug-in antes del máster. La asignación de memoria, la E/S bloqueante y la salida al dispositivo requieren pruebas propias.

Para comprobar la reproducción en un solo anfitrión, agregue un directorio playback a su captura offline verificada. Abra los mismos proyectos guardado y reabierto en procesos nuevos. Guarde saved-first.json y saved-first.f32 y los archivos correspondientes al segundo instrumento y la fase de reapertura. Registre hostExecutableSha256, instrumentExecutableSha256 y, por fase, projectSha256, device y observedPositionFrames en playback/capture.json. Si el transporte avanza y las trazas y el PCM están vacíos, el resultado es observed-unavailable e indica la fase y las instancias.

```sh
python examples/sdk/check-isolated-gain-audition.py CAPTURE --verify-playback
python examples/sdk/check-isolated-gain-audition.py CAPTURE --compare-playback OTHER_CAPTURE
```

Tras detener la reproducción, descargue el instrumento o abra un proyecto vacío y espere a que se terminen de escribir las trazas. La captura inicial de Transit solo contenía registros vacíos de activación. Tras descargar explícitamente el instrumento, Transit 0.7.6 entregó el cambio de ganancia en el fotograma 3600 en callbacks de 480 fotogramas a 48 kHz. REAPER 7.86 y Transit reprodujeron el mismo PCM en las dos salidas de instrumento durante 12.000 fotogramas, antes y después de reabrir. La comparación cubre los callbacks del instrumento.

El anfitrión de referencia Debug de Windows mide por separado las asignaciones, liberaciones y operaciones de E/S en los callbacks de la ruta de ganancia aislada. Compile el runtime, el anfitrión y el instrumento CLAP con el CRT Debug compartido de MSVC. Los controles ejercitan la asignación y liberación dentro del módulo del instrumento y una lectura síncrona antes de medir los callbacks. La prueba restaura el preset de referencia fuera del procesamiento, modifica la ganancia de salida en el fotograma 3600 y compara el resultado con la señal original escalada por la proporción definida y con el renderizado de presión nativa. Exige PCM idéntico entre tamaños de bloque y coteja el segundo instrumento con su control intacto. La observación abarca los callbacks de instrumento del anfitrión de referencia.

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DCMAKE_PREFIX_PATH=PORTABLE_DSP_DEBUG_INSTALL -DCLAP_INCLUDE_DIR=CLAP_INCLUDE -DCMAKE_BUILD_TYPE=Debug -DPORTABLE_DSP_CLAP_ISOLATED_GAIN_PROCESS_CHECK=ON
cmake --build CLAP_BUILD --config Debug --target portable_dsp_clap_test portable_dsp_sine_native_clap
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_sine_isolated_gain_process -V
```

Para verificar el máster y la salida del proceso, inserte en el máster una ganancia CLAP a nivel unitario con trazas y capture el PID del anfitrión con el reloj de paquetes de WASAPI. En cada configuración pruebe el inicio inmediato y el inicio con 12.000 fotogramas de silencio previos. En este último, desplace las dos notas y el cambio de ganancia. Guarde proyecto, estado y trazas como en el paquete de reproducción. En gain-master añada immediate o preroll al prefijo de cada ejecución y guarde PREFIX-master.json, PREFIX-master.f32, PREFIX-process.json y PREFIX-process.f32le. Registre en capture.json las huellas de los ejecutables del instrumento, la toma del máster y el observador del proceso.

```sh
portable_dsp_c_wasapi --capture-process PID PROCESS.f32le 48000 --packet-clock --event-wait --announce-ready
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-note-isolated-gain-master
```

El verificador compara el PCM del instrumento con la toma del máster, alinea el PCM del proceso mediante un tramo único de la forma de onda posterior al cambio de ganancia y comprueba la cobertura del reloj de paquetes. En REAPER 7.86 para Windows x64 a 48 kHz, el arranque inmediato produjo un fundido lineal limitado al primer callback. Con bloques de 144 y 1.024 fotogramas difirieron 143 y 1.023 fotogramas respectivamente. Con prerreproducción en silencio, los 24.000 fotogramas coincidieron byte a byte tanto al guardar como al reabrir. La observación termina en el loopback del proceso de Windows.

Para la prueba de presión con notas superpuestas, dirige las dos notas a instancias separadas del mismo instrumento CLAP restaurado. Envía la presión de la primera nota a su instancia. El instrumento sinusoidal de referencia usa el último valor válido de Volume o Pressure como ganancia lineal. El verificador usa el reloj de la partitura y la expansión temporal de 1.200 del caso de prueba. Comprueba los límites de las notas y el destino de la presión antes de comparar el PCM con las dos capturas individuales.

```text
CAPTURE/
  saved-project.bin           reopened-project.bin
  saved-first-state.bin      reopened-first-state.bin
  saved-second-state.bin     reopened-second-state.bin
  saved-first-trace.json     reopened-first-trace.json
  saved-second-trace.json    reopened-second-trace.json
  first.wav  second.wav  expressed.wav  reopened.wav
```

```sh
python examples/sdk/check-instrument-pressure-capture.py REQUIRED_OSTFP AUTHORIZED_PRESET CAPTURE --instrument-id CLAP_ID
```

Para la prueba MPE de una sola instancia, proporciona el preset obligatorio al verificador de entrega MIDI. Vuelve a abrir el OSTFP con los bytes autorizados y los compara con el estado extraído de ambas capturas del proyecto nativo antes de comprobar las dos trazas y las exportaciones de audio. El adaptador del anfitrión conserva los canales miembro y el orden de liberación e inicialización dentro del mismo fotograma. La comparación de estado exige la partitura exacta del caso de prueba MPE.

<a id="send-events-in-the-exported-frame-order"></a>
#### Enviar los eventos en el orden de fotogramas exportado

La herramienta de ejemplo exporta una secuencia ordenada desde el caso reabierto. Incluye los hashes de OSTFP y de la partitura, la frecuencia de muestreo, el factor de escala de los fotogramas y, por paquete, el fotograma, el ID de nota, la función y los bytes MIDI. El adaptador del host envía los paquetes en el orden del arreglo y en posiciones relativas al bloque. En el fotograma 4096 envía Note Off, presión de canal inicial y Note On. Puede seguir el arreglo sin inferir la función de la presión cero ni cotejar alturas concretas.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --export-schedule > schedule.json
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json observer.json --ordered-schedule
```

Use una consola que redirija la salida estándar nativa en UTF-8. Conserve el archivo exportado y use la misma escala al exportar y verificar. Si cambia el orden de los paquetes del mismo fotograma, la herramienta rechaza el archivo aunque la traza sea válida. El modo Standard MIDI File sigue disponible. La secuencia usa un formato de ejemplo independiente de las versiones de la API del SDK y de los esquemas OSTF.

En Windows x64, un DAW independiente usó una pequeña etapa de despacho antes de una sola instancia CLAP, con un clip de audio silencioso y sin clips MIDI importados. Los renders sin conexión a 48 kHz entregaron los diez paquetes antes y después de reabrir el proyecto nativo. El estado del preset obligatorio y el PCM estéreo decodificado coincidieron exactamente entre ambos renders. El error absoluto máximo frente a una señal de referencia independiente fue inferior a 6.46e-8. La prueba cubre una pasada continua sin conexión desde el fotograma cero. La búsqueda, los bucles, la reproducción en dispositivos y otros formatos requieren pruebas propias.

Para verificar un cambio de partición en bloques, añada `--require-repartition` a una ejecución con `--after-reopen TRACE WAV` y `--reference-instrument-wave WAV`. La comprobación exige los mismos paquetes en el mismo orden y en los mismos fotogramas de proyecto, PCM decodificado idéntico y al menos un cambio en la posición de un paquete dentro de su bloque. Si las posiciones son idénticas, el código es `mpe-event-block-offsets-unchanged`. Para verificar un tamaño de bloque concreto, consulte por separado las longitudes de las llamadas que registró el plug-in receptor.

El mismo DAW independiente renderizó la secuencia con llamadas observadas de 256 y 480 fotogramas tras desactivar el procesamiento anticipado de efectos. Los tres paquetes del fotograma 4096 pasaron de la posición 0 a la 256 dentro de su bloque y conservaron el orden. Los cuatro renders, antes y después de reabrir para cada tamaño, entregaron los mismos diez paquetes y PCM decodificado idéntico. La prueba fue sin conexión.

<a id="rebuild-the-instrument-state-before-a-seek"></a>
#### Reconstruir el estado del instrumento antes de saltar

Para un salto exacto a nivel de muestra, el host de referencia reinicia el instrumento, reenvía los paquetes en orden desde el estado inicial y descarta el audio anterior al fotograma objetivo. Conserva el estado resultante y envía los paquetes del objetivo en el primer bloque audible. La prueba salta al fotograma 3120 con notas superpuestas y presión, al 4096 al reutilizar un canal, y al 4301 durante una cola de liberación. Cada salida estéreo debe coincidir muestra a muestra con el render continuo. El control que solo restablece las notas sostenidas y la presión actual difiere porque el sintetizador reinicia sus osciladores y envolventes.

La prueba nativa de salto en frío distingue el transporte que reanuda del que reconstruye la voz. A 48 kHz, reproduzca A4 en los fotogramas 0 a 47999 y C5 en 48000 a 71999. Con A4 sonando después del fotograma 12000, vuelva a ese fotograma. Suministre la traza CLAP y la captura estéreo de proceso, más los renders Float32 continuo y de arranque en frío hasta el fotograma 96000. El verificador alinea el inicio, la liberación en el salto y el C5 posterior en los relojes de activación y de la canción. Comprueba el silencio después de la cola y la coincidencia del resto con el render en frío. La observación registra la ausencia de reconstrucción y por sí sola no certifica un salto con sonido continuo.

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

Para preparar en silencio, coloque un interruptor de señal después del instrumento y reproduzca desde el fotograma cero. Ajuste el interruptor a cero desde el inicio y a uno en el fotograma de apertura. Conserve el render sin compuerta como `reference.wav`. Suministre el proyecto guardado como `gated.project`, los renders sin conexión como `gated-bounce.wav` y `gated-reopened.wav`, además de la traza en vivo y la captura del proceso durante la reproducción con compuerta. El verificador identifica la apertura en cada forma de onda. En el modo exacto, rechaza una salida tardía aunque luego coincida con la referencia. En el anfitrión medido, el silenciamiento del mezclador abrió tarde dentro del bloque. El interruptor CLAP abrió en la muestra pedida en vivo y sin conexión.

```sh
python examples/sdk/check-held-note-seek-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --muted-prefix-frame 12001 --gate-module SWITCH_MODULE --require-exact-prefix
```

En la prueba de cambio entre dos instancias, desplace la segunda copia del clip 30025 fotogramas. Mantenga su salida en silencio hasta el fotograma de referencia 12001. En el fotograma 42026 de la canción cierre la compuerta saliente y abra la entrante en la misma muestra. Acorte el A4 saliente para que su Note Off llegue en el fotograma 45000. Ambas instancias usan el mismo ID local de A4. El A4 entrante continúa hasta 78025.

Compare el PCM estéreo en vivo, sin conexión y tras reabrir con la referencia continua hasta el cambio y luego desde la posición de referencia entrante. Conserve las trazas de ambas instancias y los dos renders con el proyecto nativo. Un control que envía Note Off a la voz entrante en 45000 falla tanto en eventos como en PCM. El cambio se programa sobre una línea de tiempo en marcha. El bucle y la admisión de eventos por generación tienen criterios de aceptación propios.

```sh
python examples/sdk/check-instrument-switch-capture.py CAPTURE_DIRECTORY OUTGOING_TRACE.json INCOMING_TRACE.json HOST_EXE CLAP_MODULE SWITCH_MODULE
```

Para comprobar la ruta de bucle nativa con el mismo material, habilite el intervalo semiabierto desde el fotograma 12001 hasta el 60001. Empiece en el inicio y registre tres ciclos completos. Proporcione la declaración del bucle, la captura estéreo en vivo y la traza CLAP, además de los renders Float32 continuo y con arranque en frío y el proyecto de entrada. La prueba verifica cada Note On C5 en 48000 y su Note Off en el retorno con ambos relojes. También informa del indicador de bucle observado en los eventos. En el caso sin reconstrucción hay una breve liberación al volver y silencio hasta el C5 siguiente, aunque el A4 suena durante ese intervalo en la referencia continua.

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE
```

El anfitrión medido no activó el indicador de bucle CLAP en estos eventos, aunque el reloj de la canción volvió al inicio configurado. Dos capturas coincidieron muestra a muestra. Otra superó la comprobación de eventos, pero falló la del PCM del segundo ciclo. Ante una discrepancia se informa de la comparación, del ciclo y del primer fotograma distinto en la canción y en la captura.

Para medir a la vez la salida del instrumento y la captura del proceso, use la compilación con trazas y ajuste OSTF_CLAP_CALLBACK_PCM a 1. Pase al verificador, mediante la opción PCM de callback, el archivo asociado a la traza en vivo. El instrumento reserva 524288 fotogramas estéreo al activarse y escribe el Float32 entrelazado al desactivarse. Las lagunas o el límite dejan incompleto el archivo. El verificador contrasta por separado ambos relojes antes de indicar dónde observó la discrepancia.

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32
```

Para un tercer punto, inserte CLAP Gain Preview con trazas y ganancia unitaria como último efecto de la pista maestra. Con la grabación PCM de callback activada, el ejemplo de ganancia escribe un registro de mezcla y su archivo PCM. Proporcione ambos archivos y el módulo. El verificador compara el instrumento, el efecto maestro y la captura con el mismo bucle y alinea sus orígenes por separado. Un fallo informa del primer fotograma distinto. La medición se toma en la salida del efecto maestro, antes de la salida final y la captura.

```sh
python examples/sdk/check-held-note-loop-capture.py CAPTURE_DIRECTORY LIVE_TRACE.json HOST_EXE CLAP_MODULE --callback-pcm CALLBACK.f32 --master-tap MIX_TRACE.json MIX.f32 GAIN_MODULE
```

La captura WASAPI del proceso puede registrar el reloj de cada paquete. Cada fila contiene el fotograma PCM copiado, la cantidad de fotogramas, las banderas, la posición de dispositivo indicada y la marca QPC en unidades de 100 nanosegundos. El verificador compara un marcador recurrente tanto en el PCM concatenado como en el reloj de paquetes. Con una grabación simultánea del máster y un marcador alineado, indica por separado los rangos del máster no observados y las diferencias de PCM recibido. La posición del dispositivo se mantuvo constante en el bucle de proceso medido, por lo que se comparó con QPC. [Referencia de GetBuffer de Microsoft](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudiocaptureclient-getbuffer)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --anchor SECOND --anchor-period-frames 48000 --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END
```

<a id="check-master-window-continuity"></a>
##### Verificar la continuidad de la ventana del máster

Use la comparación estricta siguiente para exigir que se observe toda la ventana del máster seleccionada. El comando falla con códigos de diagnóstico distintos para los fotogramas no observados, las diferencias en PCM y las marcas de discontinuidad en los límites de paquetes dentro de la ventana. El arranque y el vaciado fuera de la ventana siguen visibles en los diagnósticos de paquetes. La comparación abarca la toma máster del anfitrión y el loopback de proceso de Windows. La salida física y los plazos de planificación del anfitrión requieren mediciones separadas.

```sh
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --anchor FIRST --master MIX.f32 --master-alignment MASTER_ANCHOR MASTER_START MASTER_END --require-continuous-master
```

La opción de espera por eventos usa las notificaciones de WASAPI en lugar del sondeo periódico. La versión 2 guarda el contador QPC bruto en la adquisición, su frecuencia y el número de notificaciones de audio. El verificador compara la antigüedad de los paquetes y el intervalo entre adquisiciones en los saltos de reloj. Sigue aceptando registros de la versión 1. Compare la misma región musical, pues el arranque y el vaciado final pueden abarcar intervalos diferentes. [Referencia de SetEventHandle de Microsoft](https://learn.microsoft.com/windows/win32/api/audioclient/nf-audioclient-iaudioclient-seteventhandle)

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le 48000 --packet-clock --event-wait > PACKETS.json
```

Para una interrupción controlada, espere el JSON de disponibilidad en la salida de error antes de ordenar la reproducción. Registre el contador QPC de Windows inmediatamente antes de enviar la orden y después de su respuesta, en el mismo reloj. La pausa opcional retrasa una vez la lectura tras copiar el número de fotogramas indicado, sin retener un búfer. El registro incluye ambos extremos de la pausa. Mantenga grabado el máster y compare los paquetes alrededor del retraso. Un tramo ausente y una diferencia de forma de onda demuestran que un retraso puede reproducir el patrón en la prueba. El mismo patrón no identifica la causa de una laguna anterior sin instrumentación.

```sh
portable_dsp_c_wasapi --capture-process PID LOOPBACK.f32le --packet-clock --event-wait --announce-ready --pause-drain 85000 120 > PACKETS.json
python examples/sdk/check-wasapi-packet-clock.py PACKETS.json LOOPBACK.f32le --launch-clock LAUNCH.json
```

```json
{
  "captureReadyQpc": 2201315103845,
  "qpcFrequencyHz": 10000000,
  "playSentQpc": 2201315606747,
  "playReplyQpc": 2201316088780
}
```

```sh
python examples/sdk/check-mpe-clap-playback.py prepared-plan CLAP_HOST MPE_MODULE
```

El informe registra los fotogramas de salto y los distintos tamaños de bloque antes y después de cada objetivo. Para reanudar otros instrumentos con exactitud se requiere un estado inicial reproducible y todas las entradas relevantes durante la reconstrucción. La aceptación cubre el comportamiento sin conexión del instrumento de referencia. El salto interactivo de un DAW, la reproducción en dispositivos y el coste de reproducir historiales más largos requieren pruebas propias.

En la misma prueba de referencia se reinicia tres veces el intervalo desde el fotograma 4096 hasta justo antes del 6500, sin desactivar la instancia CLAP. En cada reinicio el host avanza la generación del transporte y reconstruye el estado del instrumento. Un evento conserva la generación del transporte que lo puso en cola. El host descarta un Note Off de una generación anterior antes de pasar el bloque a CLAP, y entrega los mismos bytes MIDI de la generación actual al fotograma 6144. El informe registra el código de diagnóstico, el ID de la nota y los fotogramas. Las tres vueltas deben coincidir con el PCM del render continuo en ese tramo. En el control sin filtro, CLAP acepta el Note Off antiguo y libera prematuramente una nota sostenida. La prueba cubre reinicios programados sin conexión en el host de referencia.

<a id="prepare-the-next-instrument-instance-ahead-of-a-held-note-loop"></a>
#### Preparar la siguiente instancia antes de un bucle con notas sostenidas

La prueba del módulo VST3 cargado utiliza dos instancias. La instancia en espera reconstruye los primeros 4000 fotogramas en bloques de hasta 113. La salida audible utiliza la instancia activa antes del límite y la instancia en espera después. Al cambiar, el host rechaza el Note Off anterior con `stale-transport-event`. Ambos canales coinciden con la reproducción continua, incluidas las liberaciones previstas en los fotogramas 4800 y 7200. Entregar ese mismo evento con la generación activa cambia ambos canales en el primer bloque. La prueba se ejecuta sin conexión y registra el resultado en `preparedInstanceSwitch`.

Active la opción de CMake indicada para repetir la comparación en modo de proceso VST3 en tiempo real con ganchos de observación del CRT compartido de depuración de Windows. Portable DSP debe enlazarse con el mismo CRT. La prueba CTest indicada compara las mismas muestras e informa recuentos propios. En Windows x64 se registraron 131 llamadas al procesador, sin asignaciones ni liberaciones del CRT ni incrementos de los contadores de E/S del proceso durante las llamadas. Se detectaron las asignaciones de preparación y una lectura de control. El host de referencia orquesta las llamadas. Los plazos del dispositivo de audio y la planificación del host completo requieren mediciones propias.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B build/vst3 -DPORTABLE_DSP_VST3_PROCESS_CHECK=ON -DCMAKE_BUILD_TYPE=Debug \
  -DVST3_SDK_ROOT="PATH_TO_VST3_HEADERS" -DPortableDSP_DIR="PATH_TO_DEBUG_PORTABLE_DSP_CONFIG"
cmake --build build/vst3 --config Debug
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_prepared_switch_process --output-on-failure -V
```

La prueba de reinicio VST3 reutiliza la misma cola acotada en cuatro casos de salto. Reproduce el prefijo hasta el fotograma 4000 en una sola instancia reiniciada. Al filtrar una liberación o expresión anterior, ambos canales coinciden con la reproducción continua. En controles separados, borrar la generación capturada cambia el primer bloque. Se comprueban el módulo cargado y el instrumento directo en Windows x64.

La referencia de salto preparado distingue la generación de transporte solicitada de la posición actual del instrumento. El control prepara la instancia VST3 en espera e indica su ruta, generación, fotograma exacto, ranura y frecuencia de muestreo. En el límite del bloque, el audio adopta la instancia registrada que coincide. Si la preparación se retrasa o la oferta difiere, el procesador activo continúa en su posición. El control espera la resolución antes de reutilizar una ranura.

A 44,1 y 48 kHz, el anfitrión comprueba 512 fotogramas de audio que sigue reproduciéndose ante ofertas rechazadas. Luego conmuta y compara ambos canales con la reproducción continua en el destino. Comprueba que una solicitud superada deja disponible el destino válido en cola y que se rechaza una liberación de la generación anterior tras la conmutación. La prueba usa un anfitrión de referencia nativo y un instrumento VST3 cargado.

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_ready_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_ready_seek_process --output-on-failure -V
```

La referencia con dos hilos usa una cola de capacidad fija para las ofertas preparadas por el hilo de control y otra para los recibos del hilo de audio. Al publicar una ranura, el hilo de control deja de escribir en ella hasta consumir el recibo. Un rechazo devuelve la ranura ofrecida. Una aceptación devuelve la ranura que estaba activa para poder reiniciarla y prepararla para otro salto. El anfitrión pausa el hilo de control a mitad de la preparación y verifica la salida de la instancia activa. Luego realiza un salto hacia delante y otro hacia atrás en ambas frecuencias. Las esperas de coordinación ocurren fuera de la admisión de audio y de las llamadas al procesador.

```sh
ctest --test-dir build/vst3 -R portable_dsp_vst3_threaded_seek_handoff --output-on-failure -V
ctest --test-dir build/vst3 -C Debug -R portable_dsp_vst3_threaded_seek_process --output-on-failure -V
```

El host CLAP de referencia puede iniciar la vuelta siguiente con una instancia activada por separado cuyo estado se reconstruyó antes de volver al inicio. Procesa el prefijo en esa instancia sin enviar su audio a la salida. En el límite divide el bloque de salida, cambia a la instancia preparada y vuelve a preparar la instancia retirada para la siguiente vuelta. Los eventos del final exclusivo quedan fuera del bucle. El estado del preset y el estado de reproducción reconstruido cumplen funciones distintas.

La comprobación de reproducción registra este caso en preparedLoop. El tramo va del fotograma 3120 al 6143 y comienza con dos notas sostenidas. Con bloques de 509 fotogramas, los dos retornos entre las tres vueltas ocurrieron dentro de un bloque y las tres continuaciones coincidieron con el PCM estéreo continuo. Una instancia reiniciada sin el prefijo quedó en silencio al comienzo del bucle y no pasó la comparación.

Un trabajador prepara la instancia de reserva y la devuelve tras completar el reinicio y procesar el prefijo. La prueba retiene al trabajador y comprueba que la solicitud vuelve sin adquirir una instancia aún pendiente. El controlador sin conexión espera antes de renderizar el bloque que termina en el límite. En el cambio solo se consulta la disponibilidad, sin esperar. Cada informe registra el mayor de dos tiempos, desde que el trabajador comienza hasta terminar el reinicio y el prefijo. Se excluyen la espera en cola, los plazos del dispositivo y la planificación de un DAW independiente.

Si la siguiente instancia llega tarde, el selector de referencia comprueba la ruta y la generación solicitadas frente a las entradas listas. Da prioridad a un instrumento preparado que coincida. En su ausencia, elige PCM ya decodificado que el host autorizó para ese origen e intervalo exactos, o silencio si no hay coincidencias. El receptor mantiene la selección hasta el siguiente retorno. Un resultado tardío de la generación anterior no sustituye el audio a mitad de vuelta.

La prueba CLAP de referencia retuvo deliberadamente la preparación durante el retorno del bucle. Usó el PCM continuo ya verificado como fuente retenida, reprodujo la vuelta completa de 3024 fotogramas sin esperar al trabajador y reanudó el instrumento en el siguiente retorno con estado recién preparado. Una preparación antigua junto con PCM antiguo seleccionó silencio. El informe registra estos resultados en lateLoopFallback. Para usar un archivo alternativo, cargue y verifique los medios antes de retornar. La prueba comprueba la selección y el PCM en un host de referencia sin conexión.

El informe de reproducción también incluye `workerPublication`. Tras su último acceso al instrumento de reserva, el proceso publica la generación y el índice del próximo evento en una ranura de un solo uso. En el límite se consulta la ranura con una lectura acquire. El controlador de prueba sin conexión controla cuándo avanza el proceso. Primero comprueba una publicación tardía mientras suena el PCM retenido; luego cambia el intervalo de origen a `[4096, 6500)` mientras el resultado anterior sigue disponible. Ante el resultado obsoleto se selecciona el PCM autorizado para el intervalo nuevo. Tras publicar la generación nueva, el instrumento adquiere prioridad y reproduce el intervalo con coincidencia exacta por muestra. El ejemplo conserva la ABI de Portable DSP y el formato OSTFP. La publicación en un DAW independiente y el comportamiento en tiempo real del host completo se verifican por separado.

El campo `preparedLoopAdmission` del informe sigue un Note Off demorado durante el cambio de instancia en el fotograma 4096. El productor conserva la generación del momento en que se programó el evento. La cola de capacidad fija, con un productor y un consumidor, rechaza escrituras cuando está llena. El consumidor rechaza el evento anterior con el código `stale-transport-event` aunque coincidan la ruta, el canal y la altura. Los tres eventos vigentes mantienen su orden y el Note Off vigente libera la nota en el fotograma 6144. El PCM estéreo Float32 coincide exactamente con la reproducción continua. En el control, quitar la generación del evento anterior cambia el primer bloque. Un coordinador fuera de línea programa al productor fuera de la llamada de renderizado. Los plazos del callback y la integración en un DAW independiente requieren pruebas específicas.

<a id="reject-events-from-a-previous-transport-before-adapter-delivery"></a>
#### Rechazar eventos de un transporte anterior antes de enviarlos al adaptador

Los hosts de referencia CLAP y VST3 usan el mismo ejemplo de admisión de eventos. El host asigna una identidad de ruta local a la activación receptora y una generación de transporte dentro de esa ruta. Registra ambas al poner el evento en cola. Al saltar o reiniciar el bucle, el host avanza la generación y reconstruye el estado de audio necesario antes de enviar eventos de la nueva generación. Las tareas retrasadas conservan su marca original. Si no se puede avanzar sin reutilizar una marca, retire la identidad de esa ruta antes de aceptar más eventos.

El ejemplo añade los eventos aceptados en el orden existente a un bloque de capacidad fija que posee quien llama. Una ruta distinta, una generación anterior o futura, o la falta de espacio dejan intactos el bloque y su contador. El host sigue gestionando los tiempos, la coordinación entre hilos, el reinicio, la reconstrucción y la actuación ante un bloque lleno. El ejemplo requiere un solo escritor del bloque de salida y usa los mismos códigos antes de convertir o entregar según el formato.

```text
wrong-transport-route
stale-transport-event
future-transport-event
transport-event-block-full
```

Las pruebas nativas comprueban que se mantenga el orden de los eventos aceptados y que los rechazados no modifiquen el bloque. Ambos informes registran el código común de evento obsoleto y comparan el PCM reanudado con la señal continua. Es un ejemplo C++ del lado del host que no incorpora nuevas exportaciones del SDK ni campos de archivo OSTF. [Ejemplo compartido de admisión](../../../../sdk/portable-dsp/examples/common/transport_event_admission.hpp)

<a id="verify-event-delivery-across-actual-daw-loop-wraps"></a>
#### Verificar la entrega de eventos al volver al inicio del bucle en un DAW real

Capture una activación CLAP durante varias vueltas de un bucle que comienza en cero. La herramienta usa la línea temporal en segundos de CLAP con el indicador de bucle para situar los eventos en la canción y los fotogramas crecientes de la activación para distinguir vueltas. Exige el intervalo indicado entre vueltas y compara cada vuelta completa con la secuencia ordenada. Los diagnósticos distinguen el número de vueltas, la distancia entre límites y las diferencias de paquetes. La comprobación normal de captura continua sigue excluyendo el transporte en bucle.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json loop-trace.json \
  --ordered-schedule --loop-cycles 16384 3
```

En el DAW independiente de Windows x64, el bucle abarcó toda la frase MPE y su cola de liberación. A 48 kHz y con llamadas observadas de 1024 fotogramas, cada una de las tres vueltas entregó los diez paquetes. El paso de planificación del host descartó por vuelta un Note Off artificial de una generación anterior. El control sin filtro entregó once paquetes por vuelta y fue rechazado. Una compuerta después del instrumento silenció la salida. La prueba cubre la entrega de eventos en reproducción real al volver tras la frase completa. La coincidencia exacta del audio y la reconstrucción cuando se cruzan notas sostenidas requieren pruebas propias.

<a id="check-whether-a-loop-boundary-needs-instrument-reconstruction"></a>
#### Comprobar si un límite de bucle necesita reconstruir el instrumento

Antes de enviar la secuencia ordenada, use la comprobación previa con el fotograma inicial, el final exclusivo y la longitud de la cola de liberación del instrumento receptor, medidos en fotogramas de audición. El instrumento sinusoidal de referencia usa 480 fotogramas de liberación a 48 kHz. Use unknown si desconoce la longitud. El resultado ready confirma que, con la secuencia y la cola declarada, ninguna voz se arrastra a través de los límites.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 0 16384 480
python examples/sdk/check-mpe-clap-delivery.py prepared-plan --preflight-loop 3120 6144 480
```

La comprobación evalúa el estado del instrumento justo antes de procesar los eventos de cada límite. Un Note Off en el final exclusivo queda fuera del bucle. El rechazo identifica el límite, el ID de nota y los fotogramas de inicio y liberación de la nota. Distingue notas sostenidas, colas pendientes y colas de duración desconocida. Si un límite depende de un estado anterior, muévalo o use una ruta del host que reconstruya explícitamente el estado. En el caso de referencia, terminar en 8671 corta la última ventana de liberación y terminar en 8672 la incluye. La comprobación lee el plan OSTFP verificado y emite diagnósticos antes de invocar un instrumento. Cubre esta secuencia MPE y la cola declarada.

<a id="recover-a-rendered-loop-window-when-the-instrument-is-unavailable"></a>
#### Recuperar un tramo renderizado del bucle cuando el instrumento no está disponible

Use una congelación de pista completa vinculada del ejemplo de transferencia MPE y el hash autorizado del paquete congelado. El receptor comprueba la instantánea de origen y el vínculo de congelación antes de escribir un WAV del intervalo semiabierto seleccionado. Copia el PCM entero sin cambiar frecuencia de muestreo, profundidad de bits ni disposición de canales. El informe vincula los hashes de origen y salida con el intervalo exacto. Los dos archivos OSTFP conservan la partitura, el estado del instrumento y el audio congelado completo.

```sh
python examples/sdk/check-mpe-frozen-handoff.py receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window.wav --start-frame 3120 --end-frame 6144

node examples/sdk/check-mpe-frozen-handoff.mjs receive-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 window-js.wav --start-frame 3120 --end-frame 6144
```

El tramo medido comienza con dos notas sostenidas y contiene 3024 fotogramas estéreo a 48 kHz. Su PCM coincide con un render que reconstruye el instrumento hasta el fotograma 3119 antes de abrir la salida. Un DAW independiente colocó tres copias contiguas en una pista de audio sin plug-ins ni fundidos. Ambos renders sin conexión, antes y después de reabrir, reprodujeron exactamente los 9072 fotogramas previstos. Se trata de audio alternativo con coordenadas explícitas de origen. Queda fuera el reinicio en vivo de un instrumento al volver al límite del bucle.

Los ejemplos de los SDK de Python y JavaScript instalados recuperaron archivos WAV e informes idénticos para el tramo PCM24 medido y una prueba independiente PCM16. El ejemplo JavaScript usa el lector del borrador de congelación del repositorio y su comprobación PCM con límites. Ambos rechazan un hash no autorizado de congelación, una instantánea de origen modificada, un intervalo fuera del render retenido y un destino existente.

Para verificar la exportación de un DAW receptor, declare la posición en los fotogramas de esa exportación. La herramienta vuelve a abrir y autoriza el tramo de origen, compara todas las muestras en esa posición y exige silencio exacto fuera de ella. El límite de error es explícito y se mide en unidades del bit menos significativo del WAV receptor. De forma predeterminada se exige PCM exacto tras convertir sin pérdida a una escala común.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 12000 --max-error-lsb 1
```

Un segundo DAW independiente conservó byte a byte el WAV PCM24 de origen en un proyecto portátil con referencia relativa. Las exportaciones PCM16 antes de guardar, tras reabrir y tras trasladar el paquete tuvieron PCM idéntico y actividad solo entre los fotogramas 12000 y 15023. La comprobación de fidelidad rechazó las tres en la posición declarada porque el error máximo superó 121 unidades del bit menos significativo de PCM16. Un tramo interior comparado con un desplazamiento de un fotograma tuvo un error menor, pero la herramienta conserva la posición declarada. La conservación del paquete y la repetibilidad del render se verificaron por separado.

<a id="compare-a-prepared-instrument-retained-pcm-and-a-second-prepared-instrument"></a>
#### Comparar un instrumento preparado, PCM retenido y otro instrumento preparado

Un DAW independiente renderizó tres tramos contiguos en un reloj común de fotogramas. El primero y el tercero usan dos instancias CLAP preparadas por separado y restauradas a partir del mismo estado. El central usa el PCM congelado autorizado. Cada instrumento procesó su prefijo antes del tramo audible. El primer instrumento empezó en el fotograma 3120, el audio retenido en 6144 y el segundo instrumento en 9168. El proyecto guardado registra esa ruta explícita.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 host-render.wav --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3
```

La herramienta compara cada repetición en su fotograma previsto. Antes y después de reabrir, los 9072 fotogramas PCM24 coincidieron exactamente con el tramo autorizado repetido tres veces, con silencio antes del primer tramo. Sustituir un fotograma al comienzo del tramo central hizo fallar la segunda repetición. Se mide una transición sin conexión programada en un DAW. La selección automática cuando un trabajador llega tarde durante una llamada en vivo requiere una prueba propia.

<a id="verify-readiness-based-routing-during-live-playback"></a>
#### Verificar el enrutamiento según la disponibilidad durante la reproducción

En un DAW Windows x64 a 48 kHz con bloques de 1024 fotogramas, una señal de prueba indicó si el segundo instrumento CLAP estaba listo. El enrutador eligió el primero en el fotograma 3120 y el PCM congelado autorizado en el 6144. La señal llegó en el 8000 y el enrutador mantuvo ese PCM hasta el 9168, cuando eligió el segundo instrumento. La prueba registró por separado la ruta y el audio anterior al silenciamiento. La señal simula la disponibilidad del proceso de preparación. La publicación del resultado y el cumplimiento de plazos quedan sin verificar en este DAW.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625
```

Capture Float32 little-endian sin cabecera a 48 kHz con canales estéreo intercalados. El host registra la frecuencia por separado. El verificador exige silencio fuera del intervalo y mide el error absoluto a escala completa por pasada. El PCM retenido coincidió exactamente. Cada pasada de instrumento tuvo un error máximo de 5.960464477539063e-8 respecto del PCM24 autorizado. La comparación de WAV entero conserva las unidades LSB y sus campos de informe.

Para exigir coincidencia exacta del PCM retenido y tolerar pequeñas diferencias de redondeo en las pasadas del instrumento, use la opción de índice basado en uno que se muestra abajo. El verificador indica la pasada que falla y su fotograma inicial. La opción también funciona con WAV de PCM entero.

```sh
python examples/sdk/check-mpe-frozen-handoff.py compare-window linear.ostfp frozen.ostfp \
  AUTHORIZED_FROZEN_SHA256 live.f32le --start-frame 3120 --end-frame 6144 \
  --placement-frame 3120 --repeat-count 3 --max-absolute-error 0.0000002384185791015625 \
  --require-exact-pass 2
```

En otra prueba de reproducción, el proceso de preparación publicó la disponibilidad después de procesar los primeros 3120 fotogramas con un instrumento CLAP de reserva. En 6144 se seleccionó el PCM retenido y se mantuvo esa ruta al llegar el aviso durante la pasada. En 9168 se seleccionó el instrumento preparado. Con bloques de 144 y 1024 fotogramas, la pasada central fue exacta y el mayor error de las pasadas de instrumento frente al PCM24 autorizado fue 5.960464477539063e-8. Los máximos medidos de las llamadas del instrumento fueron 13.1 y 60.1 microsegundos respectivamente, sin saltos de la línea de tiempo ni llamadas que excedieran el período del bloque.

En el control, el aviso llegó después del fotograma 9168. Como esa pasada no tenía un reemplazo autorizado, se mantuvo en silencio durante toda la tercera pasada y solo esa pasada falló en la comparación. La captura se tomó antes de silenciar la salida y la medición de tiempo cubre el instrumento de prueba. La salida física, los plazos del host completo y otro host en reproducción real quedan sin verificar.

Vuelva a verificar el caso del trabajador con el comando. Proporcione las observaciones del trabajador como un objeto JSON y las rutas como una lista de objetos con fotograma entero y nombre de ruta. Registre la ruta activa en 3120, el audio retenido en 6144 y 9000 y la instancia preparada en 9168. Entregue la captura estéreo Float32 previa al silencio desde 0 hasta 12191. Para el control tardío, registre silencio en 9168 y active la opción de control tardío. El verificador compara el audio autorizado de OSTFP, la disponibilidad, las rutas y el PCM. Los hashes identifican los archivos usados. Las rutas se comprueban en los fotogramas registrados y los contadores cubren el instrumento.

```json
[
  {"frame": 3120, "route": "live"},
  {"frame": 6144, "route": "retained"},
  {"frame": 9000, "route": "retained"},
  {"frame": 9168, "route": "prepared"}
]
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256
```

Para comparar un Note Off anterior, compile el objetivo CLAP opcional y use un host que enrute ambas salidas estéreo. La primera lleva el instrumento preparado y la segunda su marca de disponibilidad. Use el primer tramo en directo y el segundo retenido descritos arriba. Si la instancia está lista, seleccione su salida en el fotograma 9168. Capture dos ejecuciones con los mismos ajustes, una con la comprobación de generación y otra con la excepción exclusiva de prueba. Use un JSON nuevo por ejecución. El verificador compara generaciones, rutas observadas y la primera diferencia PCM por canal. En Windows x64 ambos canales del control difirieron desde el fotograma de admisión 9168.

```sh
cmake -S sdk/portable-dsp/examples/clap -B build/clap -DPORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST=ON \
  -DCLAP_INCLUDE_DIR="PATH_TO_CLAP_HEADERS" -DPortableDSP_DIR="PATH_TO_PORTABLE_DSP_CONFIG"
cmake --build build/clap --config Release --target portable_dsp_worker_handoff_clap
```

```text
OSTF_WORKER_RECEIPT=worker.json
OSTF_WORKER_UNFILTERED_RELEASE=1
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le
```

Para probar la admisión fuera del instrumento, habilite el modo de entrada externa y coloque una etapa MIDI del host antes del módulo. En el fotograma 9168 se compara la generación capturada 1 con la activa 3. La ejecución filtrada no envía nada. El control envía los tres bytes Note Off 129, 69 y 0 en ese fotograma. Guarde la configuración y la ruta en cada proyecto. Registre por separado la decisión y lo que el módulo recibe. En un host independiente Windows x64, el módulo recibió cero liberaciones en el caso filtrado y una en el fotograma 9168 en el control. Ambos proyectos reprodujeron el PCM original byte a byte al reabrirlos en un proceso nuevo. La prueba usa una etapa MIDI del host y un calendario propios del caso.

```text
OSTF_WORKER_EXTERNAL_RELEASE=1
```

```json
{"admissionFrame":9168,"blockStartFrame":8192,"sampleOffset":976,"queuedGeneration":1,"activeGeneration":3,"forwarded":false}
```

```sh
python examples/sdk/check-mpe-worker-handoff.py linear.ostfp frozen.ostfp worker.json routes.json live.f32le \
  --frozen-sha256 AUTHORIZED_FROZEN_SHA256 --unfiltered-control control.json control-routes.json control.f32le \
  --host-decisions decision.json control-decision.json
```

<a id="verify-a-muted-reconstruction-in-a-daw"></a>
#### Verificar la reconstrucción silenciosa en un DAW

Renderice dos veces la misma secuencia ordenada desde el fotograma cero. En el segundo render, silencie la salida después del instrumento hasta el fotograma objetivo, manteniendo activos los eventos de entrada y el procesamiento del instrumento. Incluya el fotograma objetivo en la parte audible. La herramienta compara las dos trazas completas, exige silencio digital exacto antes del objetivo en el segundo WAV y compara el PCM decodificado desde el objetivo. Use el ejemplo para el fotograma 3120 o indique el objetivo del segundo render.

```sh
python examples/sdk/check-mpe-clap-delivery.py prepared-plan schedule.json continuous-trace.json \
  --ordered-schedule --without-stereo-pan --reference-instrument-wave continuous.wav \
  --after-reopen muted-trace.json muted.wav --muted-prefix-frames 3120
```

Para el caso con preset obligatorio, use también las opciones de abajo para indicar el OSTFP, el preset externo autorizado y el estado nativo extraído de cada proyecto. En la prueba en un DAW independiente con Windows x64, una sola instancia CLAP restaurada recibió los diez paquetes sin importar un clip MIDI. Los objetivos 3120, 4096 y 4301 tuvieron un prefijo silencioso y una continuación idéntica al render continuo. Se rechazaron el control sin silenciar y el retrasado un fotograma. El procedimiento usa renders sin conexión que comienzan en el fotograma cero.

```sh
python examples/sdk/check-mpe-clap-delivery.py MPE_PLAN IMPORTED_MIDI SAVED_TRACE --without-stereo-pan --reference-instrument-wave SAVED_WAV --after-reopen REOPENED_TRACE REOPENED_WAV --state-package REQUIRED_OSTFP --external-preset PRESET --host-states SAVED_STATE REOPENED_STATE
```

Usa el modo de notas nativas para transferir una partitura con dos notas A4 superpuestas y presión dirigida a una sola. El receptor reconstruye los eventos desde la partitura guardada y restaura el preajuste de ganancia vinculado antes de reproducir. Los dos procesos de referencia comparan el hash de 2080 fotogramas a 48 kHz. Cada proceso comprueba que coinciden ambos canales y que la liberación y la expresión se aplican al ID de nota correspondiente. El otro instrumento sinusoidal MIDI tiene un ID diferente y se rechaza incluso si los bytes de estado coinciden. El ejemplo usa un anfitrión autónomo y conserva los contratos del paquete y del SDK.

La captura conserva el plan de notas nativas, el PCM de ambos procesos y el preset externo suministrado. El verificador JavaScript deriva el plan del OSTFP reabierto y compara los archivos PCM byte a byte. Una decisión de referencia separada rechaza proyectar el evento de presión dirigido a un único canal MIDI 1.0 e identifica las dos notas activas en esa posición.

```sh
cmake --build CLAP_BUILD --config Release --target portable_dsp_clap_test portable_dsp_sine_native_clap
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST NATIVE_CLAP_MODULE artifacts/native-note-handoff --native-notes
node examples/sdk/check-instrument-preset-transfer.mjs artifacts/native-note-handoff --native-notes --require-native-pcm
```

<a id="resolve-a-midi-patch-in-the-receiving-host"></a>
### Resolver un sonido MIDI en el anfitrión receptor

En un Visit fijo, lea el bus lógico, el canal, Bank Select MSB y LSB y Program Change mediante la inspección pública de reproducción. El receptor asigna explícitamente esa combinación al formato e ID de un instrumento local y al resumen de su estado. El banco 0:5 y el programa 17 del canal 3 del bus de voz seleccionan el estado de prueba del receptor.

La prueba abre el instrumento en otro proceso solo si hay una asignación exacta, un instrumento disponible y bytes de estado coincidentes. Comprueba el tono de prueba del receptor. Una asignación ausente o ambigua, un instrumento no disponible, un estado ausente o modificado, o una selección de origen sin resolver generan un diagnóstico antes de la escucha. El diagnóstico incluye el miembro del archivo, Track, Clip, evento, Visit y Source Tick. La partitura y el archivo de estado del receptor conservan sus bytes.

La asignación es una decisión del anfitrión de referencia para un único Program Change al entrar en un Visit. La prueba verifica el estado local aplicado. Quedan pendientes la equivalencia acústica con el instrumento emisor, el envío MIDI en directo y un formato portátil de asignación. Al estado nativo de OSTFP y a un preset externo declarado por separado se les aplican sus reglas de vinculación y verificación.

```sh
python examples/sdk/check-midi-entry.py artifacts/midi-entry
python examples/sdk/check-instrument-preset-transfer.py CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/instrument-transfer
python examples/sdk/check-midi-patch-map.py artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp CLAP_HOST POLYPHONIC_CLAP_MODULE artifacts/patch-report.json
node examples/sdk/check-midi-patch-map.mjs artifacts/midi-entry artifacts/instrument-transfer/matching.ostfp artifacts/patch-report.json
```

[Vectores de prueba de asignación](../../../../examples/sdk/midi-patch-vectors.json) · [Prueba de asignación en Python](../../../../examples/sdk/check-midi-patch-map.py) · [Verificación de asignación en JavaScript](../../../../examples/sdk/check-midi-patch-map.mjs)

<a name="instrument-preset-map-draft-v1"></a>

<a id="instrument-preset-map-draft"></a>
#### Borrador de Instrument Preset Map

Los ejemplos anteriores asignaban estados de plug-in y bancos de sonido con convenciones locales separadas. El borrador 1 define un JSON adjunto opcional. Se conservan los esquemas Core y OSTFP y las interfaces del SDK 1.0. Los proyectos existentes pueden conservar su mapa local y probar el borrador seleccionando un Program Change y aportando el receptor y la vinculación. [Esquema JSON del borrador](../../../../spec/6.0/instrument-preset-map.draft-1.schema.json)

El origen identifica los bytes exactos de la partitura, una Visit fija y un Program Change de una pista y un clip al comienzo de la Visit. Resuelve desde la partitura el bus lógico, el canal y ambos valores Bank Select. Rechaza el Program Change ausente o ambiguo, la ruta sin resolver o el Bank incompleto antes de preparar el destino.

El destino identifica el OSTFP receptor por su SHA-256 exacto y declara un motor ofrecido explícitamente. bound-state identifica el canal de Production, el dispositivo de instrumento y el recurso de estado, y verifica el hash guardado. external-bank-program declara el recurso externo del Manifest, su hash y el Bank y Program receptores. El host aporta los bytes autorizados. La referencia usa los datos suministrados y el motor indicado. Si cambia la partitura, el paquete o el estado, revisa de nuevo el mapa.

```sh
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID
python examples/sdk/check-instrument-preset-map.py SOURCE.ostfp RECEIVER.ostfp MAP.json --renderer KIND ID --asset AUTHORIZED_ASSET
python examples/sdk/test_instrument_preset_map.py
```

En Windows, la comprobación resolvió el mismo Voice Bus, canal 3, Bank 0:5 y Program 17 hacia un estado nativo vinculado o hacia Bank 3 y Program 42 de un banco externo. El resultado confirma la vinculación y la identidad del recurso. El motor receptor comprueba la disponibilidad del preset, la aplicación del estado y el audio renderizado.

Genere los archivos de prueba con el SDK de Python instalado y compare los comprobantes de forma independiente con el SDK de JavaScript instalado. Los ejemplos de ambos lenguajes usan las mismas API de paquetes, Visit y recursos.

```sh
python examples/sdk/check-midi-entry.py MIDI_ENTRY
python examples/sdk/build-instrument-preset-map-fixture.py MIDI_ENTRY/explicit.ostfp PRESET
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --kind clap --renderer org.ostf.portable-dsp.sine-poly-preview
node examples/sdk/check-instrument-preset-map.mjs PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --kind soundfont2 --renderer local-soundfont-receiver --asset PRESET/instrument.sf2
```

Antes de la escucha, Python vuelve a calcular el comprobante y entrega los bytes verificados al receptor local seleccionado. En Windows x64, el host de referencia restauró el estado CLAP con una ganancia de 0,5 y comprobó su renderizado. FluidSynth 2.6.3 reprodujo y liberó la nota con Bank 3 y Program 42, y obtuvo el mismo hash del PCM Float32 de referencia. Use ejecutables y bibliotecas locales de confianza para estas pruebas sin conexión.

```sh
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/native.ostfp PRESET/native.map.json PRESET/native.receipt.json --clap CLAP_HOST SINE_CLAP_MODULE > PRESET/native.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 --pcm-output PRESET/external.channel-major.f32le > PRESET/external.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.stale-receipt.json --fluidsynth FLUIDSYNTH_LIBRARY --asset PRESET/instrument.sf2 > PRESET/stale.playback.json
python examples/sdk/check-instrument-preset-map-playback.py PRESET/source.ostfp PRESET/external.ostfp PRESET/external.map.json PRESET/external.receipt.json --fluidsynth FLUIDSYNTH_LIBRARY > PRESET/missing.playback.json
```

Ejecute la prueba externa con external.stale-receipt.json para comprobar SDK.STALE_ARTIFACT. Omita --asset para comprobar SDK.UNRESOLVED_RESOURCE. Ambos comandos devuelven el código 1 antes de cargar el receptor. La aplicación en un DAW y la entrega en tiempo real a un plug-in requieren pruebas propias.

Compruebe los registros guardados después de capturar los cuatro resultados. La comprobación reconstruye los paquetes y los comprobantes, verifica la longitud, el hash, la liberación y el aislamiento de canales del PCM capturado, y revisa ambos rechazos. La entrada opcional de la matriz de aceptación conserva estos archivos para revisarlos en otro equipo. La revisión no requiere el plug-in ni la biblioteca de FluidSynth.

```sh
python examples/sdk/check-instrument-preset-map-evidence.py --evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence PRESET
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

En otra prueba en Windows x64, una conversión externa copió los 12 bytes verificados del estado CLAP a un proyecto de prueba. El DAW abrió y guardó el proyecto con ganancia de 0,5 y un estado idéntico byte por byte. Con un directorio de búsqueda CLAP vacío, el instrumento no estaba disponible y el proyecto guardado conservó los mismos bytes. La importación automática del mapa sigue sin verificarse.

Para comprobar el audio sin conexión, use el instrumento proyectado en un proyecto de una sola pista. Coloque la nota MIDI 69 con velocidad 80, Note On en la muestra 1000 y Note Off en la 4075. Renderice 10240 muestras por canal desde el inicio en PCM24 estéreo a 48 kHz, con ganancia unitaria en pista y máster, sin fundidos, dither ni normalización. Capture antes y después de reabrir el proyecto, y capture también dos controles con ganancia unitaria de plug-in y con el instrumento no disponible.

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav
```

Si un host independiente solo proporciona las dos capturas del preset restaurado, verifica la reapertura con este comando. Los 10.240 fotogramas estéreo PCM24 deben coincidir exactamente al reabrir y diferir de la referencia como máximo en un código PCM24. Usa la comprobación completa de arriba para verificar la ganancia unitaria y el control con el instrumento no disponible.

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav --reopened-only
```

El verificador compara exactamente el PCM de ambas aperturas, contrasta la forma de onda y la liberación con una referencia senoidal calculada, y comprueba la relación de ganancia y el silencio del instrumento ausente. La captura en Windows x64 coincidió dentro de un paso PCM24. Coloque los cuatro WAV en el directorio de evidencias para repetir la comprobación en la matriz de aceptación. La prueba sin conexión usa una nota. La entrega en tiempo real requiere pruebas propias.

Repita la prueba en un segundo host con el mismo estado verificado. Se exige PCM idéntico al reabrir en cada host y se admite una diferencia máxima de un paso PCM24 entre las capturas correspondientes. En Windows x64, ambos hosts independientes conservaron los 12 bytes de estado al guardar de nuevo, incluso si el instrumento no estaba disponible. Los renderizados a media ganancia y a ganancia unitaria difirieron como máximo en un paso. Los dos controles sin instrumento fueron silenciosos.

```sh
python examples/sdk/check-instrument-preset-map-audio.py PRESET/before.wav PRESET/after.wav PRESET/unity-render.wav PRESET/missing-render.wav --peer PEER/before.wav PEER/after.wav PEER/unity-render.wav PEER/missing-render.wav
```

Para repetir la comparación desde la matriz de aceptación, copie los cuatro WAV del segundo host al directorio de evidencias con el prefijo peer-, conservando los cuatro nombres originales. La comparación comprueba el audio aportado. Registre por separado la versión del host, la identidad del plug-in, el hash verificado del estado y el proyecto nativo guardado para identificar el origen de cada captura.

<a id="use-retained-audio-if-the-mapped-instrument-is-unavailable"></a>
##### Uso del audio retenido si el instrumento asignado no está disponible

Con las capturas verificadas de ambos hosts, prepare la audición mediante la API existente de congelación de pista en borrador. La partitura derivada sitúa la nota medida en un intervalo lineal de un tick por muestra a 48 kHz. Conserva el estado verificado y cubre solo las 10240 muestras por canal de la audición. El comprobante registra la Visit, la asignación de preset, el paquete derivado y las identidades del WAV y del PCM. Conserve también el proyecto original con la asignación.

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --receive retained.wav
```

Use como REVIEWED_SHA256 el hash del comprobante anotado durante la revisión. El ejemplo receptor revisa la asignación actual, la partitura lineal, el estado original del instrumento y la congelación en borrador antes de entregar el WAV. Use --native-available si el host puede utilizar el instrumento nativo. En ese caso el ejemplo no escribe en la ruta de salida. Se rechazan el audio ausente o modificado y los cambios de estado del instrumento. Al descongelar explícitamente se conservan el estado y el audio retenido.

En la prueba de recepción en Windows x64, un DAW independiente sin el instrumento CLAP importó el WAV estéreo verificado en la muestra cero. Las exportaciones sin conexión antes y después de reabrir el proyecto guardado coincidieron con las 10240 muestras por canal del PCM24 original. El procedimiento de referencia seleccionó y exportó el audio retenido. La selección automática en el DAW y el cambio en tiempo real requieren pruebas aparte.

<a id="select-the-retained-audition-from-a-receiver-scan"></a>
###### Seleccionar el audio de audición conservado a partir del escaneo del receptor

Un adaptador puede enviar al receptor el resultado completo del escaneo del formato de renderizado asignado. El inventario usa identificadores estables. Una coincidencia selecciona la ruta nativa y deja intacto el destino WAV. Si falta el identificador, selecciona el WAV alternativo verificado y conserva los archivos de origen. Los inventarios de otros formatos se rechazan. La coincidencia solo acredita disponibilidad. El anfitrión se encarga de recuperar el estado, restaurar el proyecto y reproducirlo.

```json
{
  "format": "OSTF-PresetFallbackRendererInventory-1",
  "rendererKind": "clap",
  "rendererIds": ["org.example.unrelated-instrument"]
}
```

```sh
python examples/sdk/check-instrument-preset-map-fallback.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --native-inventory INVENTORY.json --receive retained.wav
```

El adaptador receptor usó un escaneo CLAP aislado en una DAW Windows x64 para ambas rutas. Sin el identificador asignado, importó el audio alternativo seleccionado y reabrió la sesión nativa guardada en un proceso nuevo. Ambas exportaciones coincidieron en los 10 240 fotogramas PCM24. Con el identificador presente, recuperó el estado verificado en una sesión nativa de prueba existente. El renderizado difirió del audio conservado como máximo en un código PCM24. El adaptador selecciona la ruta fuera de la DAW. La apertura directa de OSTFP en la DAW requiere una prueba aparte.

Para repetir la prueba de recepción, guarde en HANDOFF las dos exportaciones del DAW como import-fallback.wav y reopen-fallback.wav. El verificador JavaScript comprueba de forma independiente la asignación de preset, vuelve a preparar la congelación desde la partitura lineal y compara ambas exportaciones con el PCM del recurso vinculado en el OSTFP. La matriz de aceptación conserva los archivos verificados y permite repetir la comparación sin DAW ni plug-in.

```sh
node examples/sdk/check-instrument-preset-map-fallback.mjs --evidence EVIDENCE --handoff HANDOFF --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="replay-the-receiver-scan-with-the-adoption-matrix"></a>
###### Reproducir el escaneo del receptor con la matriz de adopción

Añada la captura opcional del escaneo para conservar las tres selecciones observadas. Guarde las dos exportaciones alternativas y la nativa con los nombres de fase indicados. Capture los bytes de estado que expone el receptor tras reabrir. Los archivos de proyecto nativos se conservan como datos opacos. La repetición comprueba sus identidades, el hash del estado extraído, la selección según el inventario y ambas rutas de audio. Puede ejecutarse sin la DAW ni los binarios originales del complemento.

```text
DISCOVERY/
  report.json
  native-state.bin
  fallback-inventory.json, fallback.project, fallback.wav
  reopen-inventory.json,   reopen.project,   reopen.wav
  native-inventory.json,   native.project,   native.wav
```

El informe identifica el anfitrión declarado y las observaciones recogidas. El campo opcional nativeAudition acepta primary o peer e indica la audición verificada con la que debe coincidir exactamente el renderizado nativo. Puede omitirse en la evidencia existente que usa peer. Cada renderizado alternativo debe coincidir exactamente con el recurso guardado en OSTFP.

```text
format = OSTF-PresetFallbackDiscoveryEvidence-1
host, sampleRateHz, frozenSha256, nativeStateSha256
nativeAudition (optional) = primary | peer
runs.{fallback,reopen,native}:
  selection = retained-audio | native-available
  nativeDiscovery: status = not-listed | listed
                   renderer: kind, id
                   inventorySha256
  nativeStateRestored, pcmSha256, frames, projectSha256
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-discovery DISCOVERY
python examples/sdk/check-sdk-adoption.py MATRIX --verify
python examples/sdk/check-instrument-adoption.py MATRIX --operation preset-inventory-fallback
```

En Windows x64 se probó el mismo adaptador con una segunda DAW. Su escaneo CLAP aislado devolvió identificadores estables mediante EnumInstalledFX. En ambas DAW, la importación del audio alternativo y su reapertura en un proceso nuevo coincidieron en los 10 240 fotogramas PCM24 estéreo. Cada renderizado nativo coincidió con la audición verificada de esa DAW y restauró el estado original. Los dos PCM nativos difirieron como máximo en un código PCM24. [Referencia de funciones ReaScript de REAPER](https://www.reaper.fm/sdk/reascript/reascripthelp.html#EnumInstalledFX)

<a id="open-the-frozen-audition-directly-from-ostfp"></a>
###### Abrir la audición congelada directamente desde OSTFP

La entrada basada en el SDK recibe el OSTFP congelado, el comprobante revisado y el inventario actual del anfitrión receptor. Indique el hash del comprobante registrado durante la revisión. Se comprueban la identidad del archivo, el intervalo congelado, el vínculo del instrumento, los bytes del estado y el WAV conservado. Una descongelación temporal en memoria permite inspeccionar el instrumento y conservar la entrada guardada. La salida opcional escribe un archivo nuevo con el WAV alternativo si falta el instrumento o con los bytes exactos del estado nativo si está disponible. El JSON de la ruta nativa también indica la altura, la velocidad y el intervalo de fotogramas de la audición.

```sh
python examples/sdk/open-preset-fallback.py FROZEN.ostfp HANDOFF.json INVENTORY.json --receipt-sha256 REVIEWED_SHA256 --output ROUTE_BYTES
```

El receptor admite la audición acotada de una sola nota de esta prueba. Usa el comprobante revisado para la asociación del Visit y el preajuste originales. Para comprobar de nuevo esa asociación desde la partitura y el preajuste de origen se requiere el verificador completo de la transferencia. En la prueba con una DAW Windows x64, el adaptador creó una sesión nativa nueva con el estado y la nota verificados. Las rutas alternativa inicial, alternativa tras reabrir y nativa coincidieron en los 10 240 fotogramas PCM24. La DAW recibió su proyecto nativo mediante el adaptador.

<a id="choose-a-route-for-each-frozen-track"></a>
###### Elegir una ruta para cada pista congelada

Para un proyecto lineal revisado con varias pistas congeladas, el receptor comprueba por separado cada instrumento guardado y su renderizado. Proporcione un inventario completo por formato. Un identificador confirmado selecciona el estado nativo vinculado de la pista. Si falta el identificador, se elige el renderizado verificado. Si falta el inventario del formato, la transferencia se rechaza. El ZIP opcional contiene la partitura exacta, el plan de rutas y un contenido seleccionado por pista. El OSTFP original sigue siendo el registro del proyecto.

```text
format = OSTF-FrozenTrackReceiveReview-1
archiveSha256
tracks[]:
  channelId, renderId, endTick, inputSha256
  renderer: kind, id
  stateSha256, waveSha256
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --output routes.zip
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --retain-channel lead-channel --output retained-routes.zip
```

Use la selección explícita del audio conservado cuando el receptor deba reproducir el WAV aprobado para un canal. El plan registra el resultado de detección y el ID y el hash del recurso con el estado nativo guardado. Así se puede usar el render revisado aunque el anfitrión detecte el instrumento nativo. El OSTFP original con su estado editable sigue disponible para reabrirlo. Se aplican las mismas comprobaciones de revisión, recursos e intervalo de fotogramas.

Si el usuario selecciona explícitamente el audio retenido de una pista, el receptor puede usar el WAV revisado sin escanear el plug-in. Indique retain-channel para cada pista sin escaneo; si falta, la operación identifica el canal y el renderizador y se rechaza. El plan distingue not-scanned de not-listed. include-original-ostfp incluye source.ostfp sin alterar sus bytes, para conservar el estado y las referencias junto al audio aprobado. Incluya el original cuando la redistribución de sus recursos esté permitida.

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --include-original-ostfp --output HANDOFF.zip
```

Las API de desarrollo de Python y TypeScript reciben los recursos externos autorizados por su ID del manifiesto al inspeccionar, congelar, volver a renderizar o descongelar. Se comprueba el hash declarado y los bytes quedan fuera del paquete preparado. Se conserva la declaración externa. El receptor acepta archivos locales mediante external-asset y enumera los identificadores verificados. Los recursos requeridos ausentes o un SHA-256 distinto impiden escribir la salida.

Tras abrir un OSTFP con bytes externos autorizados, use resolveExternalAsset (TypeScript) o resolve_external_asset (Python) en la inspección para recuperar los bytes verificados por ID del manifiesto. Se conservan por separado de los miembros ZIP y de los enlaces a recursos. Si falta un recurso obligatorio o el SHA-256 difiere, se rechaza antes de preparar el candidato. El ejemplo de recepción muestra el SHA-256 y el tamaño en bytes para que el anfitrión pueda cotejar el preajuste antes de cargarlo.

El lector de edición del SDK siempre expone el método de recuperación de recursos externos. En TypeScript, la interfaz de inspección existente sigue admitiendo implementaciones del usuario que no proporcionan ese método.

Para una restauración nativa, pase el preajuste local con `--external-asset ID=FILE` y exíjalo en un canal revisado con `--external-preset CHANNEL=ID`. El receptor comprueba el propósito declarado y la igualdad exacta con el estado revisado del instrumento. El resultado registra el ID del manifiesto como `verifiedExternalPresetId`. Se rechaza antes de escribir la salida un preajuste con hash válido destinado a otro estado, a otro renderizador o a un canal que usa el audio conservado.

En el ejemplo de transferencia en Windows x64, un DAW carga el preajuste verificado en el instrumento CLAP revisado y guarda su proyecto nativo. Al abrirlo en un proceso nuevo, recupera del instrumento los mismos bytes de estado. La otra pista utiliza el WAV conservado y las dos renderizaciones coinciden byte por byte con la mezcla estéreo PCM24 revisada a 48 kHz.

```sh
python examples/sdk/open-frozen-tracks.py SONG.ostfp REVIEW.json --review-sha256 REVIEW_SHA256 --retain-channel lead-channel --retain-channel peer-channel --external-asset preset=PRESET.bin --output HANDOFF.zip
```

Si un renderizador detectado rechaza restaurar el estado guardado, el receptor puede aportar un comprobante de restauración con hash fijado. El comprobante vincula el rechazo al archivo revisado, el canal, el renderizador, el inventario completo y los bytes exactos de estado. Un rechazo válido selecciona el WAV revisado para ese canal, conserva el estado del instrumento y registra el motivo. El adaptador rechaza evidencia de otro proyecto, escaneo o estado.

```text
format = OSTF-FrozenTrackNativeRestore-1
status = state-refused
channelId, archiveSha256, reviewSha256, inventorySha256
renderer: kind, id
state: assetId, sha256, byteLength
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --output retained-routes.zip
```

Cuando el anfitrión confirma la solicitud pero una lectura independiente devuelve un estado diferente, puede informar `state-readback-mismatch` junto con los datos observados de `readbackState` con el hash y la longitud. Use esta vía cuando sea necesaria una restauración nativa exacta. El receptor conserva las dos identidades y selecciona el WAV aprobado. Si ambos hashes coinciden, se rechaza este resultado. Una lectura coincidente por sí sola no demuestra que el complemento haya aplicado el estado al audio.

Si la lectura del estado coincide pero el audio difiere, registre `audition-mismatch` y aporte el WAV aislado del instrumento nativo. Registre su hash, la toma prefader y el fotograma inicial cero. El receptor compara PCM24 estéreo con la frecuencia de muestreo y la duración revisadas. Una diferencia superior a un código PCM24 permite elegir el WAV aprobado. El plan indica el primer fotograma y canal que superan la tolerancia y la mayor diferencia entre muestras.

```text
status = audition-mismatch
readbackState: sha256, byteLength
audition: waveSha256, tap = preFader, startFrame = 0
```

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-receipt RESTORE.json --native-restore-receipt-sha256 RESTORE_SHA256 --native-audition NATIVE.wav --output retained-routes.zip
```

Repita la opción de intento de restauración nativa cuando falle más de un canal. Cada intento tiene un recibo con su propio hash y, si difiere la audición, su propio WAV. El receptor coteja el canal, el archivo revisado, el inventario y el estado guardado antes de escribir el ZIP. Los canales rechazados usan su WAV revisado y los demás conservan su selección. Un rechazo duplicado o un recibo con el estado de otro canal detiene la exportación e identifica el intento.

```sh
python examples/sdk/open-frozen-tracks.py FROZEN.ostfp REVIEW.json --review-sha256 REVIEWED_SHA256 --inventory INVENTORY.json --native-restore-attempt LEAD.json LEAD_SHA256 --native-restore-attempt PEER.json PEER_SHA256 PEER_AUDITION.wav --output retained-routes.zip
```

La prueba con dos DAW usa una audición discrepante en una pista y un rechazo de estado en la otra. Reutilizar la audición en el paquete de dos pistas requiere conservar el preset, el WAV aprobado, las notas y el reloj de la pista. La repetición comprueba esos datos, las referencias guardadas y las exportaciones antes y después de volver a abrir el proyecto. REAPER y Transit coincidieron con la suma estéreo aprobada en los 10 240 fotogramas.

```sh
python examples/sdk/check-frozen-multi-preset-receive.py CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

La captura en vivo por ruta directa comienza con ambos WAV aprobados. REAPER mantiene activo el WAV de la otra pista y solo admite el estado restaurado exacto en el límite previsto. El proyecto guardado, la generación del transporte y la preparación observada se verifican frente al archivo revisado. Si la preparación llega tarde, falta, es antigua o corresponde a otra ruta, se mantiene el WAV de la pista principal. Se comparan tres ciclos del máster por caso, incluida la reapertura de la sesión.

```sh
python examples/sdk/check-frozen-mixed-live.py OFFLINE_CAPTURE LIVE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Transit 0.7.6 ejecuta el mismo caso revisado de dos pistas en Windows x64 con su dispositivo de audio nulo, a 48 kHz y con bloques de 512 tramas. Un adaptador de referencia verifica el estado guardado del instrumento y evalúa el comprobante de disponibilidad antes de solicitar un cambio de fuente durante el silencio. El verificador comprueba la ruta guardada y coteja los bloques de la pista principal y del máster con los dos WAV aprobados. Un comprobante tardío, ausente, de una generación anterior o de otra ruta conserva ambos WAV de forma exacta. En la primera reproducción y tras reabrir la sesión preparada, el instrumento principal suena una trama antes. Al considerar el desfase medido, la diferencia máxima es de un código PCM24 y la segunda pista permanece alineada. Esta captura no verifica la alineación exacta del cambio de fuente ni los tiempos de la salida física.

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

El opcional `--note-origin` La verificación opcional con `--note-origin` usa el registro del instrumento antes del selector. La partitura sitúa Note On y Note Off en las tramas 25 576 y 28 651. El host los entrega en 25 575 y 28 650 en las tres capturas, incluida la prueba tardía en la que el máster sigue reproduciendo los WAV. La salida del instrumento es idéntica en las tres ejecuciones. El desfase ya está presente en la entrada MIDI al instrumento.

Los hosts que requieren alineación de muestreo pueden proporcionar expected_frames al selector de referencia. Para reproducir el instrumento nativo se requiere una observación temporal de la misma ruta, estado y generación antes del límite. Una discrepancia identifica la primera posición divergente e informa de los valores esperado y observado. --strict-timing repite el control de Transit con un estado del instrumento válido y sin una observación temporal anticipada que cumpla el requisito. Ambos WAV de respaldo coinciden exactamente y el selector devuelve source-timing-unavailable. El ejemplo de referencia sigue usando por defecto la comprobación de disponibilidad anterior.

La prueba con un dispositivo WASAPI de Windows solicitó 128 tramas de búfer y recibió bloques de 480 tramas. Reprodujo el adelanto de una trama en el inicio y la liberación MIDI, y ambos WAV de respaldo coincidieron exactamente en las 36 864 tramas estéreo comprobadas. La medición se realizó dentro de la devolución de llamada del host. La captura no incluye la salida física.

Para reproducir a 44,1 kHz hay que solicitar esa frecuencia tanto en el dispositivo como en el proyecto guardado. Las trazas confirmaron bloques de 441 tramas. Al convertir los tiempos de nota relativos al inicio del clip guardado, los eventos MIDI corresponden a las tramas 25 495 y 28 320. El instrumento recibió ambos eventos exactamente en esas tramas antes y después de reabrir. En el instante anterior previsto para el cambio aún no había una observación temporal disponible y se conservaron los dos WAV. El PCM del selector y del máster coincidió bit a bit tras reabrir. Esta comparación mide la repetibilidad de la conversión de frecuencia del host y el tiempo de los eventos.

```sh
python examples/sdk/check-frozen-transit-mixed-live.py OFFLINE_CAPTURE TRANSIT_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --resampled-rate 44100 --device-label DEVICE_LABEL
```

El adaptador de referencia de 44,1 kHz utiliza un ensayo medido para habilitar el instrumento nativo antes del límite de reproducción. Compara el proyecto guardado en el ensayo con el actual, admite solo un cambio en el título del archivo y vincula las tramas observadas a la ruta actual. Las capturas WASAPI de Windows usan bloques de 441 tramas. Tanto en la primera ejecución como al reabrir en un proceso nuevo, el selector coincide con la salida del instrumento después del límite y la segunda ruta permanece dentro de un código PCM24. Las tres señales se reprodujeron bit a bit entre ejecuciones. Los comprobantes proceden del adaptador de referencia y la medición llega hasta la devolución de llamada del host.

```sh
python examples/sdk/check-frozen-transit-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

La reproducción mediante bucle de proceso de Windows comprueba los dos intervalos audibles a ambos lados del cambio habilitado. Tras el aviso de captura lista, compara la devolución de llamada del host a 44,1 kHz con grabaciones de bucle independientes a 44,1 y 48 kHz. Para 48 kHz usa una referencia convertida linealmente e informa de la diferencia de forma de onda. Los dos intervalos tuvieron el mismo desplazamiento de trama dentro de cada grabación aceptada. El verificador rechazó una grabación cuyo intervalo entre ventanas cambió aunque WASAPI no indicara una discontinuidad. La comparación cubre el bucle de proceso y utiliza posiciones relativas de trama.

```sh
python examples/sdk/check-frozen-transit-qualified-loopback.py OFFLINE_CAPTURE REHEARSAL_CAPTURE CAPTURE_44100 --separate-48000 CAPTURE_48000 --suite-sha256 REVIEWED_SUITE_SHA256 --device-label DEVICE_LABEL
```

Un segundo adaptador de referencia aplica la misma condición de tiempo en REAPER a 48 kHz. Tanto el ensayo como la sesión actual entregan Note On en la trama 25 576 y Note Off en la trama 28 651. La prueba temporal válida habilita el instrumento nativo en la trama 24 576, en la primera reproducción y tras reabrir en otro proceso. Un comprobante de ensayo con una trama de diferencia y la falta de comprobante conservan ambos WAV de respaldo. La captura cubre las devoluciones de llamada del instrumento y del host.

```sh
python examples/sdk/check-frozen-reaper-qualified-live.py OFFLINE_CAPTURE REHEARSAL_CAPTURE SWITCH_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

El medidor del máster de REAPER silencia la salida de forma predeterminada. La prueba de aceptación activa expresamente el paso de audio y captura de forma aislada el dispositivo de salida de Windows. A 48 kHz el reloj del dispositivo es continuo durante las tres ventanas de reproducción y el silencio que las separa. El tramo protegido abarca 24 289 tramas estéreo. El bucle del proceso grabado por separado coincide bit a bit con esas muestras del host. Al aplicar el nivel medido de Windows al mismo PCM del host, el error absoluto máximo con respecto a la salida es de 8,36×10⁻¹⁰. La prueba mide la salida digital del dispositivo.

```sh
python examples/sdk/check-frozen-reaper-qualified-endpoint.py OFFLINE_CAPTURE REHEARSAL_CAPTURE ENDPOINT_CAPTURE --process-capture PROCESS_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

La verificación conjunta del cambio de fuente recibe cuatro ZIP originales y recalcula los informes registrados con SDK 1.0.0. El perfil de aceptación identifica cada archivo por SHA-256, tamaño comprimido y número de miembros, e indica el host, el adaptador y el alcance de la medición de salida. El verificador coteja por separado el resultado de cada alcance y registra el entorno local de ejecución. Extrae temporalmente un ZIP de captura cada vez y elimina los archivos extraídos al terminar. Las entradas son capturas de prueba locales que pueden contener rutas de la máquina de grabación.

```sh
python examples/sdk/replay-frozen-source-switch-acceptance.py REVIEW_ZIP REAPER_TIMING_ZIP REAPER_OUTPUT_ZIP TRANSIT_OUTPUT_ZIP
```

El paquete trasladado incluye los mismos verificadores y cuatro archivos de captura con referencias relativas a los medios. Registra los hashes de los proyectos antes y después del traslado, conserva los bytes de OSTFP y PCM, y coloca los WAV donde los proyectos guardados los referencian. Extraiga el ZIP exterior y siga el README con el SDK de Python 1.0.0 instalado. La repetición verifica las capturas de Windows sin abrir un DAW ni disponer de una copia del repositorio original.

Repita las cuatro pruebas de audio conservado tras mover la carpeta de capturas. La suite fija el OSTFP y la revisión de origen. Cada caso registra su inventario, el plan seleccionado, los hashes de los proyectos guardados, los medios importados y los WAV exportados. El verificador reconstruye la selección y compara cada fuente PCM materializada y ambas exportaciones con las pistas aprobadas. Comprueba una mezcla con ganancia unitaria y trata los proyectos guardados como evidencia opaca.

La suite también puede conservar la captura de un segundo anfitrión para un caso concreto. Su inventario, su decisión de restauración y sus proyectos se verifican por separado. Si incluye una prueba de restauración nativa, la reproducción compara el intento rechazado y el control compatible con los WAV capturados. Las mezclas de ambos anfitriones deben diferir como máximo en un código PCM24.

Uso `OSTF-FrozenRoutedRestoreCapture-1` para el ejemplo RPP que guarda una mezcla con bus estático tras rechazarse el estado nativo. Los dos WAV prefader aprobados alimentan las rutas originales. Una pista se envía al bus después del fader y la otra antes del fader. La comprobación verifica los puntos de envío y las ganancias guardados, recalcula la mezcla PCM24 con los WAV aprobados y compara ambas exportaciones con una tolerancia de un código PCM24. La primera exportación y la realizada tras reabrir el proyecto deben tener muestras idénticas. Este ejemplo de aceptación cubre el renderizado sin conexión de las rutas estéreo guardadas.

La misma captura de rutas admite un segundo registro de Transit. En este caso, el host aceptó la solicitud del preset y devolvió sus bytes, pero el estado guardado del instrumento y su audición aislada conservaron los valores iniciales. El comprobante de lectura vincula los estados solicitado y observado con el OSTFP original. La verificación comprueba el estado guardado y la audición en el mismo contexto de prueba, y examina las referencias de medios, el bus y los envíos de cada host. Las mezclas exportadas deben coincidir con una tolerancia de un código PCM24.

El módulo CLAP opcional de prueba en tiempo real usa los dos WAV prefader revisados y las ganancias estáticas derivadas del mismo bus y los mismos envíos. En la primera pasada reproduce el audio retenido de la pista principal. En la siguiente rechaza el estado obsoleto del instrumento principal y sigue reproduciendo la otra pista. En la última reproduce el instrumento recién preparado si está listo o mantiene solo la otra pista en el control sin restauración. Se comprueba cada muestra de la salida del módulo. Cada host debe reproducir esa salida al reabrir su proyecto guardado.

Siga las instrucciones de captura en tiempo real que figuran más abajo para compilar y ejecutar el módulo de prueba opcional. Configure `OSTF_PRESET_AUDITION_INPUT` para `approved.bin` y `OSTF_PRESET_AUDITION_ROUTED_PEER` para `peer.bin`. Añada el SHA-256 del archivo auxiliar preparado a los metadatos de captura de cada host con el nombre `peerSha256`. Verifique las capturas de ambos hosts con el mismo hash revisado de la suite. El ejemplo en tiempo real mide la salida del módulo CLAP de prueba. La prueba sin conexión inspecciona por separado el mezclador guardado por cada DAW.

```sh
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare INPUT_DIRECTORY
python examples/sdk/check-frozen-routed-live.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256 --verify PRIMARY PEER
```

Empaquete una captura revisada para que otro desarrollador pueda verificarla sin conexión. La carpeta de captura contiene los subdirectorios `evidence`, `reaper` y `transit` El ZIP incluye los archivos probados, los resultados esperados y el wheel de Python publicado y cotejado con su comprobante de publicación. Siga el README del ZIP para comprobar las observaciones guardadas en un entorno Python vacío y confirmar que se rechaza el silencio en la segunda pista.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256
```

El ejemplo de REAPER usa pistas separadas para el audio retenido y el instrumento restaurado, conectadas al mismo canal principal. Los ítems guardados programan el audio retenido, un intervalo sin pista principal y el instrumento restaurado, en ese orden. La segunda pista suena en los tres intervalos. REAPER aplica las ganancias y los envíos pre y posfader originales. JSFX captura el máster estéreo y silencia la señal tras el punto de captura. La prueba mide una secuencia de fuentes guardada durante la reproducción. La respuesta dinámica a la finalización de la restauración necesita su propia prueba.

Use un perfil aislado de REAPER a 48 kHz con el CLAP sinusoidal polifónico compatible y el JSFX suministrado en Effects. Prepare el directorio de captura y configure `OSTF_FROZEN_RUN` con su ruta absoluta. Ejecute el ejemplo Lua en tres procesos nuevos con `OSTF_FROZEN_PHASE` con los valores `first`, `reopen` y `withheld`. La última ejecución deja vacía la ventana del instrumento. La verificación coteja las rutas guardadas y todas las muestras del máster con el OSTFP revisado.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

[Script de captura de REAPER](../../../../examples/sdk/frozen-track-live/reaper-capture.lua) · [Captura del máster](../../../../examples/sdk/frozen-track-live/reaper-master-tap.jsfx)

El selector de restauración opcional decide durante la reproducción. El host empieza con el WAV retenido y solo señala que el instrumento está listo después de leer el estado nativo aprobado. En el siguiente límite programado, el canal principal de cuatro entradas selecciona el instrumento restaurado si el aviso llegó a tiempo. El control tardío carga el mismo estado después de ese límite y conserva el WAV hasta el final del intervalo medido. La otra pista y las rutas guardadas del mezclador se mantienen durante toda la prueba.

Instale el selector de restauración junto con el módulo de captura del máster. Ejecute el mismo script de captura con `OSTF_FROZEN_DYNAMIC=1` y añada la fase `late` El verificador compara los estados inicial y final del proyecto, la selección observada en el selector y el audio del máster. Exige audio idéntico en el control tardío y en el control sin restauración.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --dynamic
```

[Selector de restauración de cuatro entradas](../../../../examples/sdk/frozen-track-live/reaper-restore-gate.jsfx)

En el contrato de referencia, el host asigna un nuevo `routeId` al activar la ruta e incrementa `generation` cuando una operación anterior deja de ser válida. El comprobante de disponibilidad vincula el archivo, la revisión, el canal, el renderizador, el estado y WAV aprobados, el fotograma de destino y la frecuencia de muestreo. Contiene el hash del estado observado y `readyFrame` con el mismo reloj de fotogramas del proyecto que `boundaryFrame`. Una señal de disponibilidad que llega justo en el límite ya es tardía. El comprobante del audio retenido vincula por separado los bytes WAV verificados con el mismo contexto.

El selector devuelve una fuente y diagnósticos legibles por máquina con el ID de canal, el JSON Pointer y la causa. Selecciona el estado nativo validado antes del límite; en su defecto, el WAV retenido validado o el silencio de ese canal. La función de audio puede usar un ticket opaco asignado tras validar el vínculo en el lado de control. La elección queda fijada en el límite durante el intervalo medido.

```text
OSTF-FrozenRestoreBoundary-1
  archiveSha256, reviewSha256, channelId, rendererKind, rendererId
  stateSha256, waveSha256, routeId, generation, sampleRateHz, boundaryFrame
OSTF-FrozenNativeReady-1
  binding, readyFrame, readbackSha256
OSTF-FrozenRetainedSource-1
  binding, verifiedWaveSha256
```

Set `OSTF_FROZEN_TICKETS=1` junto con la opción de captura dinámica y añada las fases `stale` y `foreign` El ensayo introduce un ticket de una generación anterior y otro de una activación distinta después de confirmar el mismo estado aprobado. La verificación compara ambas decisiones con el selector de referencia y exige que el audio del máster coincida con el control sin restauración.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --tickets
```

En el ejemplo de salto hacia adelante, el selector de la pista principal avanza el ticket cuando el siguiente bloque de audio empieza en otro fotograma del proyecto. REAPER realiza el salto con el transporte en marcha. Un ticket publicado anteriormente no permite seleccionar el instrumento nativo tras el salto. En la segunda captura, el host vuelve a leer el mismo estado aprobado y publica la disponibilidad para la nueva generación antes del siguiente límite.

Set `OSTF_FROZEN_SEEK=1` además de las opciones de captura dinámica y con ticket, y grabe `seek-stale` y `seek-current`. La verificación requiere que el selector y la captura del máster identifiquen el mismo intervalo saltado. Las posiciones saltadas se rellenan con ceros. El recuento de fotogramas y la comparación de muestras distinguen esas posiciones del audio reproducido.

```sh
python examples/sdk/check-frozen-daw-mixer-live.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --seek
```

Incluya las capturas de salto verificadas en el ZIP independiente indicando su carpeta y el resumen revisado del informe. El empaquetado verifica los informes originales antes de reescribir las referencias locales de medios de REAPER. El ZIP registra los hashes de los proyectos originales y portátiles, elimina los destinos locales de exportación y verifica que las copias portátiles reproduzcan el mismo audio del máster y las mismas decisiones.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --daw-seek SEEK_CAPTURE REVIEWED_SEEK_REPORT_SHA256
```

Los anfitriones JavaScript pueden evaluar los mismos comprobantes de disponibilidad en su capa de control. El selector independiente comprueba la fuente y todos los diagnósticos frente a las observaciones guardadas de REAPER. Analice los comprobantes recibidos con `parseFrozenBoundaryJson` para rechazar antes de cualquier redondeo los contadores escritos con fracción o exponente. Se utilizó Node.js 24 para repetir las observaciones del salto y de los tickets.

```sh
node examples/sdk/replay-frozen-boundary.mjs VERIFIED_RESULT.json
```

<a id="replay-a-retained-mix-across-a-seek-in-transit"></a>
#### Verificar la mezcla retenida durante un salto en Transit

El ejemplo de Transit parte del caso revisado de discrepancia al releer el estado y conserva ambos WAV, las ganancias de pista, los envíos pre y posfader y el bus. El primer comando prepara una sesión nativa a partir del conjunto revisado. Coloca copias de los dos WAV antes, dentro y después del intervalo que se omitirá.

```sh
python examples/sdk/check-frozen-transit-seek.py EVIDENCE SETUP_DIR --suite-sha256 REVIEWED_SUITE_SHA256 --prepare
python examples/sdk/check-frozen-transit-seek.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

En Transit, abra `setup.transit` con el motor sin dispositivo físico a 48 kHz y añada el ejemplo de ganancia CLAP del repositorio al máster con ganancia unitaria. Active `OSTF_CLAP_NOTE_TRACE_DIR`, `OSTF_CLAP_CALLBACK_TIMING=1` y `OSTF_CLAP_CALLBACK_PCM=1` antes de iniciar el host. Reproduzca desde el fotograma 0, espere a que el transporte indique reproducción activa en 18432 o después y salte a 61440 antes de alcanzar 32768. Continúe hasta el fotograma 100800. Guarde como `first.transit`, vuelva a abrirlo en una nueva instancia del host, repita y guarde como `reopen.transit`. Deje ambos archivos guardados junto a la carpeta `Audio Files` sin modificar. En cada ejecución, guarde los archivos de la sonda `mix-*.json` y `mix-*.f32` En `first/` o `reopen/` con `before-locate.json`, `after-locate.json` y `before-stop.json` de `transport.status`, `locate.json` de `transport.locate`y `device.json` con el nombre del dispositivo de audio indicado.

En Windows x64, Transit 0.7.6 saltó del fotograma 20480 al 61440 en ambas ejecuciones. Todos los bloques estéreo reproducidos, incluidos los posteriores al salto, coincidieron con la mezcla retenida esperada con una diferencia máxima de un código PCM24. El verificador también rechazó una sesión guardada con un punto de toma de envío modificado. Esto verifica la reproducción de audio retenido mediante el enrutamiento del host durante un salto hacia delante en el motor sin dispositivo físico. La restauración del instrumento en vivo tras el salto y la salida física siguen siendo casos de aceptación separados.

<a id="select-a-preloaded-instrument-after-a-seek"></a>
#### Seleccionar un instrumento precargado después de un salto

En la segunda prueba de Transit, el adaptador preparó dos sesiones. Ambas contenían los mismos dos WAV retenidos y un instrumento silenciado con la misma ruta que el primer WAV. Una instancia se inició con el estado revisado y la otra con el estado predeterminado. Después del salto, el adaptador guardó y releyó el estado del instrumento mientras seguía la reproducción. Solo cambió el primer canal al instrumento cuando coincidieron todos los bytes y antes de la siguiente entrada. El segundo canal conservó su WAV y su ruta del mezclador en ambos casos.

El verificador comprueba el estado revisado, el enrutamiento guardado, la relectura y los bloques máster capturados frente a los dos WAV y una referencia de oscilador sintetizada. En este ejemplo la nota del instrumento empieza ocho fotogramas después del WAV situado en la misma posición, lo que coincide con el redondeo del inicio del clip al tick más cercano a 120 BPM y 48 kHz. Las dos mezclas se ajustaron al valor esperado con una diferencia máxima de un código PCM24. Una prueba independiente observó que la orden de cargar el preajuste devolvió el estado solicitado mientras la relectura aún mostraba el anterior. Esta prueba cubre la selección de una fuente precargada antes de una entrada posterior. La aplicación del preajuste durante la reproducción, el cambio atómico durante una entrada audible y la salida física requieren pruebas independientes.

```sh
python examples/sdk/check-frozen-transit-native-selection.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Guarde las sesiones de relectura y los guardados finales de ambos casos junto a Audio Files. Cada carpeta contiene la traza y el PCM completos de la sonda máster, y un informe de selección con las posiciones de transporte, los bytes aprobados y releídos y la fuente seleccionada.

<a id="switch-audible-sources-at-a-callback-boundary"></a>
#### Cambiar fuentes audibles en el límite de un bloque de audio

El selector de fuentes CLAP opcional recibe dos entradas estéreo. La entrada principal repite un fragmento del WAV retenido revisado. La entrada alternativa recibe una nota sostenida del instrumento precargado. El adaptador solicita la entrada alternativa tras confirmar que el estado coincide con el revisado. El selector aplica un evento en el fotograma cero al bloque entero y aplaza los demás al bloque siguiente. El verificador compara la salida del selector y el máster con referencias independientes del WAV y del oscilador. Cada bloque de la ventana activa comparada contiene exactamente una fuente.

```sh
cmake -S sdk/portable-dsp/examples/clap -B BUILD -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DCLAP_INCLUDE_DIR=CLAP_HEADERS -DPORTABLE_DSP_CLAP_NOTE_TRACE=ON
cmake --build BUILD --target portable_dsp_source_selector_clap
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

En Windows x64, Transit 0.7.6 cambió en los fotogramas 52224 y 77824, respectivamente, en la primera reproducción y al reabrir. Ambas fuentes estaban activas en cada bloque de cambio. Una relectura discrepante mantuvo el WAV durante toda la ejecución. Las tres capturas del máster coincidieron con sus referencias con una diferencia máxima de un código PCM24. Estas observaciones verifican la selección inmediata con el motor sin dispositivo físico. Una transición sin chasquidos, la sustitución del preajuste durante la reproducción y el comportamiento en tiempo real bajo carga requieren verificaciones separadas.

Añada los tres casos medidos en Transit al ZIP de aceptación usando la huella del informe de cambio revisado. El archivo conserva las sesiones nativas con rutas de medios relativas y las trazas de la reproducción observada. El verificador fuera de línea con la rueda SDK incluida comprueba las decisiones de fuente y rechaza una muestra que no corresponde a ninguna fuente completa, incluso si se aplica la misma modificación a ambas sondas.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --transit-switch SWITCH_CAPTURE REVIEWED_SWITCH_REPORT_SHA256
python -B examples/sdk/replay-frozen-acceptance.py EXTRACTED_BUNDLE
```

<a id="check-the-switch-on-a-windows-audio-device"></a>
#### Verificar el cambio en un dispositivo de audio de Windows

Capture las trazas de la salida máster y del selector junto con el bucle de retorno de proceso WASAPI controlado por eventos. Use una ventana de observación fija para evitar que guardar o cerrar el DAW interrumpa la captura. Para observar el dispositivo de salida predeterminado en la misma ejecución, añada la opción de salida de dispositivo aislado. El verificador encuentra una firma estéreo única en el cambio y sitúa cada paquete de la ventana activa. En el dispositivo compartido compara el PCM al nivel de reproducción registrado y comprueba las posiciones de fotograma del dispositivo de forma independiente del reloj del bucle de proceso.

```sh
portable_dsp_c_wasapi --capture-process PID CAPTURE/switch/process.f32le 48000 --packet-clock --event-wait --announce-ready --duration-ms 5500 --isolated-endpoint-output CAPTURE/switch/endpoint.f32le
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

Guarde el aviso de disponibilidad y el informe final en el directorio switch como ready.json y process.json. Con una MiniFuse 4 a 48 kHz, dos capturas controladas por eventos coincidieron en los 55 232 fotogramas activos del bucle de proceso. El dispositivo compartido siguió el nivel de salida medido, con un error absoluto de Float32 de hasta 2,4 × 10⁻¹⁰. Su reloj avanzó 384 fotogramas antes de la ventana activa. Los bloques de hardware fueron de 480 fotogramas. Las observaciones cubren un dispositivo y un tamaño de bloque por hardware.

<a id="audit-source-selection-inside-the-reference-callback"></a>
#### Auditar la selección de fuente dentro de la llamada de referencia

Compile la sonda WASAPI con CLAP y el selector con el mismo CRT Debug de MSVC. La sonda ejercita las dos entradas estéreo, un cambio en el primer fotograma y un evento a mitad de bloque que se aplica en la siguiente llamada. Comprueba cada muestra preparada con una referencia y envía silencio para mantener la planificación del dispositivo físico. El gancho de memoria observa el CRT Debug compartido en el hilo de audio y los contadores de E/S de Windows abarcan el intervalo de cada llamada. La activación del módulo y una lectura sincrónica proporcionan controles positivos fuera de esos intervalos.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --fixture clap-stereo-source-selector --sample-rate 48000 --blocks 384 --observe-heap --observe-io --trace-windows --observe-device-clock
python sdk/portable-dsp/examples/c-api/check_wasapi_observation.py DEBUG_PROBE DEBUG_SELECTOR REPORT.json --verify
```

Con frecuencias de cliente de 44,1, 48 y 96 kHz, el dispositivo físico de 48 kHz impulsó 384 llamadas por frecuencia. Los bloques observados oscilaron entre 216 y 1920 fotogramas. Los contadores calibrados no registraron asignaciones, liberaciones ni incrementos de E/S del proceso en las 1152 ventanas. Todas las llamadas finalizaron dentro de la duración de su bloque. En seis despertares de renderizado el relleno fue cero, una observación de planificación separada. Las esperas del núcleo, otros asignadores y el comportamiento de DAW comerciales quedan fuera del alcance de la sonda Debug.

<a id="replay-a-second-daw-at-two-callback-sizes"></a>
#### Repetir la prueba en un segundo DAW con dos tamaños de bloque

REAPER 7.86 en Windows x64 usó el mismo selector CLAP con dos entradas estéreo independientes. Tras un salto hacia delante, el controlador releyó el estado aprobado del instrumento y solicitó un cambio mientras ambas fuentes estaban activas. Con la configuración de 128 fotogramas se observaron bloques de 144 fotogramas. Con la configuración de 1.024 fotogramas los bloques fueron de 1.024. Las dos capturas del máster coincidieron con sus referencias dentro de un código PCM24 y cada cambio se produjo en un límite de bloque.

Ejecute la captura del selector de REAPER desde un proyecto vacío con un dispositivo WASAPI a 48 kHz. Instale los módulos CLAP de ganancia, selección de fuente e instrumento sinusoidal polifónico. Configure el directorio de trazas y el del selector en la carpeta de captura, active los registros de tiempo y PCM y coloque allí el WAV principal revisado y el estado del instrumento en Base64 antes de ejecutar el guion. Use carpetas separadas llamadas 128 y 1024 dentro del directorio de captura.

```text
OSTF_SELECTOR_DIR=CAPTURE/128
OSTF_CLAP_NOTE_TRACE_DIR=CAPTURE/128
OSTF_CLAP_CALLBACK_TIMING=1
OSTF_CLAP_CALLBACK_PCM=1
CAPTURE/128/lead.wav
CAPTURE/128/native-state.b64
examples/sdk/frozen-track-live/reaper-source-selector.lua
```

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256
```

El verificador comprueba el enrutamiento y el estado del instrumento guardados, distingue la configuración solicitada del dispositivo del tamaño observado y compara el máster con la salida medida del selector. Esta captura comprueba la señal y los tiempos de las llamadas para ambas particiones. La política de perfilado de Windows no permitió obtener una traza independiente de esperas del núcleo y E/S de archivos.

Incluya las dos ejecuciones de REAPER con la huella del informe revisado. El empaquetador comprueba las capturas originales, convierte las referencias a los WAV en rutas relativas y registra los hashes antes y después del traslado. La verificación desde el directorio extraído comprueba las mismas transiciones de fuente y rechaza un proyecto que mezcle las dos entradas en un único par de canales. Las opciones de cambio de REAPER y Transit se pueden incluir juntas.

```sh
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-switch REAPER_CAPTURE REVIEWED_REAPER_REPORT_SHA256
```

<a id="check-the-same-source-selection-through-vst3"></a>
#### Verificar la misma selección de fuente con VST3

Compile el selector VST3 opcional con la misma regla de bloque completo que el módulo CLAP. Un host independiente suministra una entrada estéreo principal y una auxiliar, con llamadas de 13 y 257 fotogramas a 44,1 y 48 kHz sin dispositivo físico. Compara toda la salida estéreo en los modos fuera de línea y en tiempo real, comprueba que una orden en el primer fotograma se aplica inmediatamente y que una orden a mitad de bloque se aplica en el siguiente, y verifica la restauración del valor guardado. Un desplazamiento inválido, un bus seleccionado no disponible o un estado de selección incompatible conservan la fuente seleccionada previamente.

```sh
cmake -S sdk/portable-dsp/examples/vst3 -B BUILD -DVST3_SDK_ROOT=VST3_SDK -DPortableDSP_DIR=PORTABLE_DSP_CONFIG -DPORTABLE_DSP_VST3_SOURCE_SELECTOR=ON
cmake --build BUILD
ctest --test-dir BUILD -R portable_dsp_vst3_source_selector_host --output-on-failure
portable_dsp_vst3_note_example portable_dsp_vst3_source_selector.vst3 --observe-source-selector
```

Para usar el comando de observación opcional, compile el módulo y el anfitrión de referencia con la misma biblioteca MSVC Debug CRT. El anfitrión independiente mide las asignaciones y liberaciones en el hilo de devolución de llamada y la E/S del proceso de Windows alrededor de cada llamada. Los controles positivos se ejecutan fuera de esos intervalos.

En Transit 0.7.6 para Windows x64, el escáner del anfitrión encontró el módulo de prueba VST3 y un perfil aislado lo cargó por su ID de clase. El WAV conservado alimentó la entrada estéreo principal y el instrumento la entrada auxiliar estéreo con su salida directa desactivada. Con el dispositivo silencioso a 48 kHz, el mismo procedimiento de CLAP saltó al fotograma 24 576 y comprobó el estado del instrumento antes de solicitar el cambio. La salida maestra coincidió con una fuente completa por bloque con una diferencia máxima de un código PCM24. El estado modificado mantuvo activo el WAV. Un proceso nuevo abrió el proyecto guardado tras el cambio y reprodujo el instrumento seleccionado desde el primer bloque audible sin otra solicitud.

Vuelva a comprobar las cuatro capturas con el mismo conjunto de fuentes fijado. Guarde los registros de bloques de la salida maestra y las observaciones de los comandos en `switch/`, `retained/`, `reopened/` y `restored/`, junto con los archivos `PHASE-readback.transit` y `PHASE-saved.transit` del proyecto en la raíz de la captura. La comprobación de VST3 verifica el estado del componente y del controlador guardado por el anfitrión y compara la salida maestra con ambas referencias independientes.

```sh
python examples/sdk/check-frozen-transit-active-switch.py EVIDENCE CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

La prueba WASAPI con una MiniFuse 4 a 48 kHz registró bloques de 480 fotogramas. El bucle del proceso coincidió exactamente con la salida maestra en 55 232 fotogramas que incluyeron el cambio. Tras aplicar el nivel de salida medido, la captura del dispositivo coincidió con un error absoluto máximo de 2,4 × 10⁻¹⁰. El salto de posición del dispositivo ocurrió antes del intervalo comparado. Para repetir la verificación, use las mismas fuentes y la captura física con los registros de paquetes del proceso y del dispositivo.

```sh
python examples/sdk/check-frozen-transit-wasapi.py EVIDENCE HARDWARE_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
```

REAPER 7.86 detectó el mismo módulo VST3 en un perfil aislado de Windows x64. A 48 kHz, midió bloques de 144 y 1 024 fotogramas. En ambos tamaños, la salida maestra coincidió con las referencias dentro de un código PCM24 durante el cambio y al reabrir el proyecto en un proceso nuevo. Cada reapertura usó el instrumento guardado desde el primer bloque audible. La verificación comprueba la clase VST3 guardada y ambos estados. El anfitrión de referencia mide los tiempos dentro del módulo.

```sh
python examples/sdk/check-frozen-reaper-clap-switch.py EVIDENCE REAPER_VST3_CAPTURE --suite-sha256 REVIEWED_SUITE_SHA256 --selector-format vst3
python tools/package_frozen_acceptance.py CAPTURE RELEASED_WHEEL RELEASE_RECEIPT.json OSTF-Frozen-Acceptance.zip --suite-sha256 REVIEWED_SUITE_SHA256 --reaper-vst3-switch REAPER_VST3_CAPTURE REVIEWED_REAPER_VST3_REPORT_SHA256
```

La opción ZIP copia las trazas maestras y los proyectos guardados, cambia las referencias de medios a rutas relativas y vuelve a verificar los dos tamaños de bloque con el paquete wheel del SDK incluido. La verificación rechaza entradas estéreo combinadas y un estado dañado del controlador VST3. La captura y la verificación de REAPER siguen usando CLAP de forma predeterminada.

```sh
python examples/sdk/check-frozen-restore-routes.py EVIDENCE --suite-sha256 REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-restore-routes-evidence EVIDENCE REVIEWED_SUITE_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La referencia prepara un instrumento vinculado por pista de partitura congelada. El anfitrión usa la partitura y los intervalos de ticks informados para preparar la reproducción. Conserva el proyecto original para mantener los ajustes, rutas y recursos intactos. Si falta un preajuste externo opcional, se indica su posición en el manifiesto. Si falta un recurso externo obligatorio, se rechaza la operación manteniendo la salida existente.

La prueba de dos pistas seleccionó un instrumento nativo para la primera y PCM conservado para la segunda. La DAW receptora reconstruyó el arreglo con la partitura y el contenido seleccionado. Las mezclas PCM24 estéreo inicial y reabierta coincidieron con la suma de las dos pistas verificadas en los 10 240 fotogramas.

Repita la prueba sin abrir la DAW. La carpeta de evidencias contiene el OSTFP original, la revisión, el inventario, el ZIP seleccionado, los dos proyectos guardados, las dos mezclas renderizadas, la pista nativa separada, el WAV conservado y el informe del anfitrión. El comprobador reconstruye la selección, verifica el estado CLAP y las dos rutas a ganancia unitaria y compara cada mezcla de REAPER con la suma PCM exacta.

Las capturas opcionales de Transit añaden una segunda DAW para el mismo OSTFP revisado. Cada adaptador usa el inventario de plug-ins de su anfitrión y guarda un proyecto nativo. El comprobador compara el material seleccionado, el tiempo de la nota, el estado CLAP guardado, la ruta de salida y el audio Float32 importado. En cada anfitrión, los renderizados inicial y reabierto tienen PCM idéntico. Entre REAPER y Transit para Windows x64, los 10 240 fotogramas a 48 kHz difieren en un máximo de un paso PCM24. La prueba cubre la mezcla de dos pistas a ganancia unitaria y el renderizado sin conexión.

Para incluir la segunda DAW en el mismo informe, agregue los siguientes archivos a la carpeta de evidencias.

| File | Contents |
| --- | --- |
| `transit-inventory.json`, `transit-plan.json`, `transit-report.json` | Escaneo, selección y observaciones de guardado y renderizado del receptor |
| `transit-mixed.transit`, `transit-reopen.transit` | Proyectos nativos guardados al inicio y al reabrirlos |
| `transit-mixed.wav`, `transit-reopen.wav` | Renderizados de la mezcla en PCM24 estéreo |
| `transit-native-stem.wav`, `transit-media.wav` | Pista del instrumento nativo y copia Float32 del WAV conservado que importó la DAW |

Si el mezclador tiene un bus o una ganancia distinta de la unidad, el receptor genera `OSTF-FrozenTrackReceivePlan-2`. Su campo `mixer.channels` registra los identificadores de canal de Production Session, `gainDb` y `outputChannelId`. El instrumento nativo y el WAV conservado alimentan el canal antes del fader. El adaptador receptor aplica las ganancias de canal y bus a esa señal. La referencia proyecta ganancias estáticas estéreo para pistas congeladas y hasta un bus antes del máster. Si una ruta queda fuera de este alcance, se emite un diagnóstico antes de escribir el ZIP. Una mezcla a ganancia unitaria con rutas directas conserva el formato original del plan.

```mermaid
flowchart LR
  lead["lead-channel · CLAP"] --> bus["submix · ×0.5"]
  bus --> master["master · ×1"]
  peer["peer-channel · WAV · ×0.25"] --> master
```

La prueba de ganancia guardada usa el mismo audio previo al fader que la prueba a ganancia unitaria. REAPER y Transit conservaron el bus y las ganancias al guardar y reabrir. Cada anfitrión reprodujo su propio PCM exactamente. Las diferencias entre anfitriones se mantuvieron dentro de un paso PCM24 durante los 10 240 fotogramas. Se usan los mismos nombres de archivo para verificar la ruta y la ganancia frente al plan.

El receptor genera `OSTF-FrozenTrackReceivePlan-3` cuando una pista tiene un envío estático. Una pista congelada puede enviar al bus guardado y mantener su salida principal. Cada envío registra su ID, el ID del bus, la ganancia, el punto de toma y el estado de activación. El envío previo al fader toma la entrada de canal y aplica su ganancia. El envío posterior también sigue el fader del canal. El bus aplica su ganancia después de sumar las entradas. Un envío desactivado conserva sus ajustes sin aportar señal.

```mermaid
flowchart LR
  peer["peer-channel · WAV"] --> pf["pre-fader send · ×0.5"] --> bus["submix · ×0.5"]
  peer --> pvol["peer fader · ×0.25"] --> master["master · ×1"]
  lead["lead-channel · CLAP"] --> lvol["lead fader · ×0.5"] --> master
  lvol --> post["post-fader send · ×0.25"] --> bus
  bus --> master
```

La prueba de envíos y su control con el fader más bajo usan el mismo audio y las mismas ganancias de envío. Mover ambos faders cambia las dos señales directas y la contribución posterior al fader. La contribución previa al fader conserva su nivel. La verificación comprueba el punto de toma, el destino y la ganancia guardados en ambos anfitriones y sus mezclas resultantes. El ejemplo envía una señal por pista a un único bus estéreo.

```sh
python examples/sdk/check-frozen-track-replay.py EVIDENCE --review-sha256 REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --frozen-track-receive-evidence EVIDENCE REVIEWED_SHA256
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="check-the-same-fallback-in-the-reference-audio-callback"></a>
##### Comprobación del mismo audio alternativo en la llamada de audio de referencia

Compile el host CLAP de referencia y el módulo senoidal polifónico. El controlador Python comprueba la transferencia y entrega al host el estado y el PCM autorizados antes de procesar. En cada límite el host elige una fuente para el ciclo. Si se retrasa la publicación del estado nativo, mantiene el PCM verificado hasta el siguiente límite. Si ambas opciones son obsoletas, emite silencio. Una publicación válida en el siguiente límite selecciona el instrumento nativo.

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF CLAP_HOST SINE_POLY_CLAP --receipt-sha256 REVIEWED_SHA256 --observe
```

En Windows x64, el host de referencia dividió cuatro límites de ciclo con bloques de 257 y 509 muestras a 48 kHz. El PCM retenido coincidió exactamente, el ciclo obsoleto fue silencioso y la forma de onda nativa restaurada se mantuvo dentro de un paso PCM24. En la compilación con CRT de depuración compartido, la observación calibrada no detectó asignaciones ni liberaciones de memoria, ni E/S del proceso durante 185 llamadas. La prueba usa una planificación simulada. Los plazos del hardware y el cambio en vivo en un DAW independiente requieren mediciones propias.

<a id="capture-the-same-transition-in-a-daw"></a>
##### Captura de la misma transición en un DAW

Compile el objetivo opcional portable_dsp_preset_handoff_clap con PORTABLE_DSP_CLAP_WORKER_HANDOFF_TEST habilitado. Prepare la entrada verificada fuera del DAW y configure OSTF_PRESET_AUDITION_INPUT con su ruta. Asigne rutas de salida nuevas a OSTF_PRESET_AUDITION_REPORT y OSTF_PRESET_AUDITION_PCM. El módulo lee la entrada al activarse y escribe el PCM estéreo Float32 capturado y el informe de rutas tras desactivarse. Inserte OSTF Test Preset Handoff en una pista estéreo, seleccione 48 kHz, desactive el procesamiento anticipado en esa pista y reproduzca sin interrupciones desde la muestra 0 hasta la 30719. Silencie el audio después del módulo para mantener la captura silenciosa.

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --prepare INPUT.bin
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --capture CALLBACK.json CALLBACK.f32le
```

El verificador comprueba la coincidencia exacta del ciclo retenido, el silencio del ciclo obsoleto y el ciclo nativo restaurado. Para el control sin restauración, establezca OSTF_PRESET_AUDITION_WITHHOLD_NATIVE en el entorno del host y pase --withhold-native al verificador. El último ciclo debe ser silencioso.

REAPER 7.86 en Windows x64 entregó 214 llamadas WASAPI a 48 kHz con un tamaño de bloque informado de 144 muestras. Dos límites de ciclo cayeron dentro de las llamadas. La captura coincidió exactamente al reabrir el proyecto en un proceso nuevo. La restauración quedó dentro de un paso PCM24 con respecto al audio autorizado y el control sin restauración terminó en silencio. La medición cubre la salida y la duración de la llamada del módulo de prueba. El enrutamiento general del DAW, la salida física y el soporte nativo de audio alternativo OSTFP requieren pruebas propias.

Repita la captura en vivo en otro DAW con el mismo binario de prueba y la misma entrada revisada. Guarde callback.json y callback.f32le en los directorios restore, fresh y withheld de cada host. Incluya host.json con el nombre y la versión del host, el sistema operativo, la arquitectura, el controlador de audio y los hashes SHA-256 del host, del módulo y de la entrada preparada. El motor de audio nulo de Transit 0.7.6 produjo 60 llamadas a 48 kHz. Las tres capturas coincidieron byte por byte con las de REAPER.

```json
{
  "host": "Host name",
  "version": "Host version",
  "os": "Host operating system",
  "architecture": "x64",
  "audioDriver": "Observed audio driver and sample rate",
  "hostSha256": "64 lowercase hexadecimal characters",
  "moduleSha256": "64 lowercase hexadecimal characters",
  "inputSha256": "64 lowercase hexadecimal characters"
}
```

```sh
python examples/sdk/check-instrument-preset-map-live.py EVIDENCE HANDOFF --receipt-sha256 REVIEWED_SHA256 --suite PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --instrument-preset-map-evidence EVIDENCE --instrument-preset-map-fallback HANDOFF REVIEWED_SHA256 --instrument-preset-map-live PRIMARY PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La matriz vuelve a comprobar el comprobante guardado y las seis capturas. Exige identidad exacta de Float32 tras reabrir en cada DAW y admite como máximo un paso PCM24 de diferencia entre hosts. Las observaciones incluyen la identidad de cada host. Las evidencias almacenadas se verifican sin iniciar los DAW.

<a id="query-instrument-evidence-by-operation"></a>
##### Consulta de evidencias del instrumento por operación

Use la consulta de evidencias del instrumento para repetir la verificación de una matriz guardada y obtener JSON por cada operación medida. El resultado incluye la versión del SDK, el entorno, el alcance y la identidad del archivo de evidencia. Consulte el alcance para decidir qué operaciones puede ofrecer su aplicación. La preparación de mensajes, la exportación de archivos nativos y la entrega en vivo son operaciones distintas.

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-saved-readback
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback
```

La matriz combinada de Windows x64 verificó la preparación de mensajes iniciales MIDI 1.0, la entrega MPE dirigida y la sustitución en vivo del módulo de prueba. El archivo MIDI 2.0 fue estable al reabrirlo, con pérdidas registradas respecto al original. El host CLAP de referencia entregó UMP, mientras que el host independiente no los entregó por la ruta ensayada. La consulta devuelve observed-unavailable en ese caso e incluye los diagnósticos de puerto y evento. La selección nativa de audio alternativo OSTFP en un DAW y la salida física siguen sin verificarse.

Las tres operaciones de inflexión devuelven observaciones separadas. La inflexión de canal MIDI 1.0 creada en el DAW se reprodujo al reabrir el proyecto en la ruta CLAP probada. El segundo anfitrión conservó en el archivo los datos importados de notas e inflexiones, pero su ruta de notas nativas cambió la duración de las notas y no entregó Tuning. La consulta de reproducción devuelve las posiciones esperadas y observadas de Note Off y los diagnósticos de la ruta. Las matrices sin estas capturas indican que las operaciones están pendientes de verificación.

<a id="compare-a-profile-offer-with-its-observed-operation"></a>
##### Comparación de una oferta del perfil con la operación observada

Pase un documento Implementation Profile 1.0, el identificador de la oferta y la operación exacta que desea comparar. La consulta usa la comprobación previa del SDK para la declaración y repite la matriz para obtener la observación. El perfil de ejemplo declara funciones locales de alcance limitado. El SDK indica que la semántica de esos identificadores es desconocida, y la consulta identifica la declaración exacta y el informe citado. [Perfil de ejemplo](../../../../examples/sdk/instrument-adoption-profile.example.json)

```sh
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation midi2-independent-ump-delivery --profile examples/sdk/instrument-adoption-profile.example.json --offer ump-offer
python examples/sdk/check-instrument-adoption.py MATRIX --python-site PYTHON_SITE --npm NPM_PACKAGE --operation clap-bend-addressed-playback --profile examples/sdk/instrument-adoption-profile.example.json --offer addressed-bend-offer
```

Para vincular la declaración con la operación medida, añada una entrada de evidencia external-report a la declaración correspondiente. Use el identificador exacto de operación como recordId y copie sha256 y byteLength de la evidencia reproducida, con mediaType application/json. La consulta comprueba el identificador y los bytes del artefacto. Una operación distinta del mismo informe queda desvinculada, y un hash obsoleto devuelve SDK.STALE_ARTIFACT. El informe vinculado puede mostrar una entrega no disponible, como en la prueba UMP independiente, o un audio alternativo verificado, como en la prueba CLAP de dos hosts.

Use la misma consulta de instrumentos con un paquete extraído de aceptación DAWproject. La consulta verifica el inventario y reproduce las capturas antes de devolver cinco operaciones acotadas. Distingue los eventos CLAP y el PCM verificados de los identificadores nativos ausentes, los inicios VST3 inexactos y el modo VST3 fuera de línea ausente. El informe citado puede justificar el rechazo registrado. Una cita de perfil solo vincula la evidencia del identificador de operación y del hash exactos.

```sh
python examples/sdk/check-instrument-adoption.py EXTRACTED_BUNDLE --dawproject-acceptance-bundle --operation dawproject-vst3-offline-mode
```

<a id="map-the-same-program-to-an-external-instrument-preset"></a>
#### Mapear el mismo programa a un preset de un instrumento externo

El host receptor puede mapear el banco y programa de origen a otros números de su instrumento. El JSON de referencia conserva la Visit, bus y canal de origen, ambos Bank Select y el Program Change. El destino identifica el motor, el recurso del manifiesto y su hash, y los números de banco y preset que abrirá el motor. El host aporta los bytes autorizados y comprueba el destino antes de reproducir. Este ejemplo cubre una sola Visit y queda fuera de los esquemas publicados de OSTF y OSTFP.

| Selección guardada | Instrumento receptor | Estado o recurso vinculado |
| --- | --- | --- |
| Bus de voz, canal 3, banco 0:5, programa 17 | Instrumento CLAP de referencia | Bytes de estado vinculados al paquete |
| Bus de voz, canal 3, banco 0:5, programa 17 | SoundFont, banco 3, preset 42 | Recurso externo obligatorio con SHA-256 fijado |

La prueba de SoundFont comprueba la reproducción con el mapeo y el rechazo al pasar directamente el banco y programa de origen. Si falta el mapa se identifica el evento de la partitura. Si faltan bytes o no coinciden, el diagnóstico apunta al manifiesto. TypeScript vuelve a abrir el proyecto, lee la Visit y verifica la identidad del mapa y del PCM capturado. Cada receptor tiene su propia observación. La prueba no certifica equivalencia acústica.

```sh
python examples/sdk/check-soundfont-patch-handoff.py MIDI_ENTRY/explicit.ostfp FLUIDSYNTH_LIBRARY OUTPUT
node examples/sdk/check-soundfont-patch-handoff.mjs OUTPUT
```

Vuelva a abrir los datos del host de referencia en otro proceso para verificar su selección y reproducción. Se comparan los hashes del archivo, el mapa, el banco de sonidos y la biblioteca con los de la primera ejecución. Luego se resuelve la Visit y se compara el PCM Float32 renderizado. Una entrada modificada o ausente se rechaza antes de reproducir y deja intacto el directorio de salida. Conserve el informe original con las entradas guardadas.

Para comprobar la persistencia de un proyecto nativo en un DAW independiente, asigna el banco y el programa guardados según el informe, carga el banco de sonidos con hash verificado y añade una nota A4 de prueba. Guarda el proyecto y vuelve a abrirlo en otro proceso. Registra los hashes del proyecto y del recurso y compara el PCM decodificado antes y después. Renderiza un control con los números de origen sin asignar y prueba por separado el traslado del recurso. Registra si el DAW copió el recurso, utilizó una referencia relativa o necesitó volver a vincularlo explícitamente. La prueba verifica la recuperación del preset desde el proyecto del DAW. La importación directa de OSTFP, la acción de deshacer y el funcionamiento en tiempo real requieren pruebas propias.

```sh
python examples/sdk/check-soundfont-patch-handoff.py SAVED FLUIDSYNTH_LIBRARY REOPENED --replay-saved
node examples/sdk/check-soundfont-patch-handoff.mjs SAVED REOPENED
python examples/sdk/check-sdk-adoption.py MATRIX --soundfont-library FLUIDSYNTH_LIBRARY
```

<a id="export-the-checked-retained-wav"></a>
### Exportar el WAV conservado tras verificarlo

Pasa al comando de preescucha el informe de transferencia de confianza y el canal de origen e intervalo de Tick solicitados. Primero comprueba la apertura, luego el enrutamiento, todos los objetos esperados y el PCM. Si tiene éxito, exporta los bytes originales del WAV conservado e informa los resúmenes del WAV y del PCM.

Si cambia la entrada, el grafo, los ajustes o el intervalo solicitado, se rechaza la exportación. Un archivo ilegible conserva sus diagnósticos estructurados. Se conserva cualquier destino existente. Los intentos simultáneos pueden publicar una única salida completa.

Usa la versión de desarrollo del SDK con la API de comprobación previa para la exportación y las pruebas de aceptación.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960
python examples/sdk/test_ostfp_handoff_preview.py
```

Use el argumento opcional de SHA-256 cuando haya recibido por un canal de confianza el hash exacto del informe de transferencia. Una discrepancia rechaza la exportación antes de leer el proyecto o crear un WAV. Incluso un cambio de espacios produce otro hash.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

Ambos comandos de WAV de respaldo aceptan varias opciones external-asset para archivos elegidos por el usuario. Antes de crear la salida verifican los ID del manifiesto, el límite total de bytes y la identidad de los archivos. La identidad verificada y las vinculaciones sin resolver se informan por separado. En el ejemplo de audio opcional, suministrar ambos archivos deja idénticos los bytes del intervalo WAV revisado.

```sh
python examples/sdk/ostfp_handoff_preview.py PROJECT RECEIPT OUTPUT --channel source --start-tick START --duration-ticks DURATION --external-asset optional-audio AUDIO_FILE --external-asset optional-preset PRESET_FILE --check-portable-render
```

La repetición de las pruebas compara la exportación independiente y el rechazo del archivo erróneo con el SDK TypeScript. La solicitud errónea usa el mismo destino que la exportación correcta. Se comprueba que el WAV se conserve y se verifican el código, el ID del recurso, el puntero del manifiesto y las identidades del recibo y del proyecto.

[Ejemplo de exportación del WAV conservado](../../../../examples/sdk/ostfp_handoff_preview.py) · [Pruebas de aceptación de la exportación](../../../../examples/sdk/test_ostfp_handoff_preview.py)

<a id="verify-a-locally-supplied-preset-during-handoff"></a>
#### Verificar un preset local al transferir el proyecto

Para el preset externo opcional, proporciona el archivo local después de que el host autorice el acceso. El receptor comprueba los bytes con el resumen declarado y registra la identidad verificada. El paquete y el WAV conservado mantienen sus bytes. El inventario original sigue identificando el preset como externo. Un resumen ausente, bytes incorrectos o un archivo demasiado grande impiden la exportación. Restaurar el estado del dispositivo nativo es una operación independiente.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/handoff.ostfp artifacts/handoff/report.json artifacts/retained-local.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin > artifacts/handoff/preview-report.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff artifacts/retained-local.wav --preview-report artifacts/handoff/preview-report.json --supplied-preset artifacts/handoff/external-preset.bin
```

El receptor JavaScript verifica el informe de vista previa frente a los bytes originales del informe de transferencia, el OSTFP abierto, el WAV copiado y el PCM decodificado de forma independiente. Si el informe de vista previa indica que se verificó un preajuste, entregue al receptor los mismos bytes autorizados localmente. Estas comprobaciones vinculan los archivos a una única transferencia. La ejecución del dispositivo nativo queda sin verificar.

Para un preset obligatorio, entrega los bytes autorizados al abrir el OSTFP. Si falta el archivo o su hash no coincide, la previsualización se bloquea y no se crea el WAV. El exportador de pruebas Python escribe el informe de transferencia del preset obligatorio y el WAV. El receptor JavaScript reabre ese mismo paquete OSTFP con los bytes suministrados y comprueba el archivo original, el WAV copiado, su PCM y el hash declarado del preset.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff/required-preset.ostfp artifacts/handoff/required-preset-report.json artifacts/retained-required.wav --channel source --start-tick 0 --duration-ticks 960 --external-preset artifacts/handoff/external-preset.bin
```

La comprobación del audio conservado calcula los límites Source Tick a partir de la partitura reabierta. Esto se aplica también si el anfitrión copia el audio guardado sin ejecutar el grafo. En este ejemplo, ambos límites deben corresponder a fotogramas enteros a 48 kHz y el recorte WAV debe abarcar exactamente ese intervalo. El informe registra los límites de la partitura y el intervalo de fotogramas del recurso. Si difieren, identifica la alternativa y el campo de cobertura antes de escribir el WAV. El verificador JavaScript recalcula el reloj incluso para informes anteriores sin esas observaciones.

Añada la opción retained-preview a la matriz de aceptación para ejecutar juntos la exportación de Python y la verificación de JavaScript. Use un SDK de Python que exponga la API de comprobación de apertura.

La matriz también reproduce con Portable DSP el audio guardado de 960 ticks y comprueba las identidades del WAV y del PCM con los dos SDK instalados. La solicitud de 961 ticks debe devolver un diagnóstico de cobertura antes de escribir un WAV. El control de distribución conserva ambos informes y compara las observaciones entre plataformas.

La misma matriz ejecuta los casos de retardo fijo, cambio de tempo y desplazamiento del medio. Cada informe registra los límites del reloj de origen y los intervalos de cuadros de la entrada, el recurso conservado y el grafo compensado. La comparación de distribución exige los cuatro casos.

```sh
python examples/sdk/check-sdk-adoption.py artifacts/adoption-preview --retained-preview
```

Si el preajuste entregado difiere del SHA-256 declarado, el comprobador devuelve el JSON Pointer al campo del hash en el manifiesto. Un ID no declarado apunta a la lista de recursos externos. El solicitante ya conoce el ID que facilitó.

<a id="compare-a-retained-wav-with-a-portable-dsp-render"></a>
#### Comparar el WAV conservado con una renderización Portable DSP

La prueba usa un segundo de audio mono a 48 kHz y una ganancia de tres cuartos. El WAV esperado se calcula con aritmética entera. El receptor comprueba las identidades originales y el intervalo de ticks solicitado, ejecuta el grafo Portable DSP vinculado y compara el PCM16 con redondeo al entero más cercano y empates al par. Una diferencia identifica el primer fotograma y bloquea la exportación. JavaScript repite el cálculo Float64 y verifica el WAV exportado con el original del paquete. La relación con el complemento nativo sigue sin evaluar.

El ejemplo de ganancia, filtro y retardo verifica otro WAV conservado con el grafo DSP revisado en el SDK de desarrollo. Comprueba 30 000 fotogramas PCM16 a través de un cambio de tempo, con recortes de entrada y salida y una compensación de tres fotogramas. El escaneo receptor elige el audio conservado si falta el ID del efecto CLAP guardado. El informe localiza el efecto en Production Session e identifica los bytes opacos originales. Se conserva el archivo original para restaurarlo más adelante. La equivalencia medida corresponde al grafo Portable DSP y al WAV conservado.

El receptor también puede comprobar una pista normalizada, escalonada o lineal, que apunta a la ganancia de entrada expuesta por el grafo de respaldo. Aplica la ganancia antes del filtro y el retardo, empezando con el valor guardado en el primer tick de origen. Las pistas incompatibles indican su ID y su puntero JSON antes de exportar. Si falla la validación, se conservan el archivo fuente y cualquier salida existente.

Genera el caso de automatización con `check-ostfp-handoff.py --with-portable-replay`. Pasa al receptor los archivos generados `portable-automated-replay.ostfp` y `portable-automated-replay-report.json` con una ruta de salida nueva. Los cambios de ganancia de los ticks de origen 480 y 720 caen en los fotogramas 12 000 y 18 000 respecto del recorte. El punto final del intervalo semiabierto no aporta muestras. Si el segundo escalón cambia a 0,5 y se conserva el WAV anterior, la primera discrepancia aparece en el fotograma de salida 18 005 tras el retardo y la compensación. La muestra de origen del segundo escalón vale cero.

El verificador JavaScript lee de forma independiente la automatización guardada, calcula los escalones de ganancia y coteja las salidas Float64 sin recortar y PCM16 alineada. Proporciona las dos capturas de automatización para conservar en la matriz los resultados de guardado y reapertura nativos junto con la comprobación numérica.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --automated-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

El caso lineal interpola en ticks de origen. Al cambiar el tempo, la ganancia se mantiene continua y se duplica su pendiente por muestra. El valor del punto final determina la aproximación al final del recorte. Al modificar ese punto y conservar el WAV anterior, la primera diferencia aparece en el fotograma de salida 18 010. Genera el caso con el mismo comando y usa los archivos resultantes `portable-linear-replay.ostfp` y `portable-linear-replay-report.json`.

El mismo comando genera los archivos `portable-linear-replay-96000.ostfp` y `portable-linear-refused-44100.ostfp` junto con sus informes de verificación. El receptor comprueba la frecuencia del material vinculado y la usa para determinar las posiciones en fotogramas. El caso de 96 kHz asigna la misma cobertura y los mismos límites de ganancia a los fotogramas 24 000, 48 000, 60 000 y 84 000. Verifica 60 000 muestras PCM16 retenidas y prepara 60 000 valores de ganancia para un adaptador nativo que declara ese presupuesto de eventos. El caso de 44,1 kHz termina en el fotograma 38 587,5. El receptor informa de `HANDOFF_FRAME_COVERAGE_MISMATCH` y conserva cualquier salida existente.

En un DAW independiente para Windows x64 a 96 kHz, guardar todos los valores de ganancia y reabrir el proyecto en un proceso nuevo produjo exportaciones estéreo Float32 idénticas byte por byte durante 84 128 fotogramas, incluido el silencio fuera de la región activa. El intervalo activo examinado coincidió exactamente con la ganancia Float32 esperada. Esta observación cubre las exportaciones fuera de línea. El ejemplo de transferencia DAWproject sigue aceptando audio a 48 kHz.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --linear-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="observe-dense-gain-in-the-clap-reference-callback"></a>
##### Medir la automatización densa de ganancia en el callback CLAP de referencia

Para compilar el ejemplo CLAP, use MSVC Debug con el CRT de depuración compartido en Portable DSP, el módulo de ganancia y el host de referencia. Establezca `PORTABLE_DSP_CLAP_NOTE_TRACE=OFF` y habilite la siguiente opción de prueba. `CLAP_BUILD` es el directorio de compilación configurado para el ejemplo CLAP. Ejecute las pruebas sin paralelismo para atribuir la E/S del proceso a cada prueba.

```sh
cmake -S sdk/portable-dsp/examples/clap -B CLAP_BUILD -DPORTABLE_DSP_CLAP_DENSE_GAIN_PROCESS_CHECK=ON -DPORTABLE_DSP_CLAP_NOTE_TRACE=OFF
cmake --build CLAP_BUILD --config Debug --target portable_dsp_gain_clap portable_dsp_clap_test
ctest --test-dir CLAP_BUILD -C Debug -R portable_dsp_clap_dense_gain_process -V
```

El host envía 30 000 eventos de ganancia al ejemplo independiente, uno por fotograma. Comprueba los dos canales Float32 frente al producto exacto de la muestra de entrada y la ganancia de cada fotograma. A 48 y 96 kHz, las particiones de 256 fotogramas produjeron 118 llamadas por frecuencia y las de 480 produjeron 63, incluidos los bloques finales más cortos. Todas las muestras coincidieron. Durante las llamadas medidas, el CRT de depuración compartido registró cero asignaciones y liberaciones, y los contadores de E/S del proceso no aumentaron. Cada calibración registró dos asignaciones, dos liberaciones y una lectura síncrona.

La prueba usa el punto de entrada de procesamiento CLAP existente en un host de referencia Windows x64. La planificación de audio del sistema operativo, los plazos, los bloqueos ajenos a los contadores de E/S observados y los asignadores ajenos al CRT de depuración compartido requieren mediciones separadas. [Host de referencia ejecutable](../../../../sdk/portable-dsp/examples/clap/host_test.cpp)

<a id="compare-live-gain-playback-with-the-offline-reference"></a>
##### Comparar la reproducción de ganancia en tiempo real con la referencia fuera de línea

Vuelva a abrir en un DAW nativo el proyecto con la ganancia lineal aplicada fotograma a fotograma. Active el registro de tiempos y PCM del módulo CLAP de ganancia y arranque una captura estéreo WASAPI del proceso a 48 kHz con reloj de paquetes antes de reproducir desde el fotograma cero del proyecto. Use el fotograma copiado de la captura que coincide con el inicio de la ventana de audio examinada. El verificador comprueba las posiciones de los callbacks en el proyecto, la huella digital del informe de bloques verificado y cada fotograma capturado en el reloj de paquetes WASAPI.

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME
```

En Windows x64 a 48 kHz, REAPER 7.86 ejecutó 119 llamadas de 256 fotogramas y 63 de 480 que se solaparon con la ventana examinada en dos ejecuciones independientes. En ambas, los 30 000 fotogramas estéreo coincidieron con la referencia fuera de línea y con la captura digital, sin huecos en el reloj de paquetes dentro de la ventana. El registro midió duraciones máximas de 50,3 y 81,9 microsegundos respectivamente en las llamadas activas. Estas duraciones corresponden al módulo instrumentado y a las ejecuciones medidas. El registro CLAP y la captura digital aportan evidencias distintas de la observación del CRT de depuración compartido. [Verificador de reproducción](../../../../examples/sdk/check-native-linear-gain-playback.py)

Proporcione las exportaciones estéreo Float32 a 48 kHz antes y después de que otro proceso vuelva a abrir el proyecto para comprobar el guardado y la recuperación junto con la reproducción. Exporte desde el fotograma cero del proyecto hasta el silencio posterior al tramo procesado. El verificador compara el intervalo examinado en ambos WAV con la huella digital fuera de línea y comprueba el silencio fuera del intervalo.

```sh
python examples/sdk/check-native-linear-gain-playback.py OFFLINE_REPORT.json TRACE.json CALLBACK.f32 PACKETS.json LOOPBACK.f32le CAPTURE_START_FRAME --exports BEFORE.wav REOPENED.wav
```

Un segundo DAW independiente en Windows x64 guardó los 30 000 valores mantenidos por fotograma para el mismo parámetro CLAP. Las dos exportaciones Float32 de 42 128 fotogramas coincidieron tras reabrir el proyecto en un proceso nuevo. En la reproducción en tiempo real, 63 llamadas de 480 fotogramas solaparon el tramo examinado, con PCM digital exacto y sin huecos en el reloj de paquetes en el tramo. Un proyecto de control guardó y restauró solo cuatro puntos de frontera. Su diferencia absoluta máxima respecto a la referencia verificada fue de 0,007804 y el verificador rechazó esa exportación al reabrir.

<a id="match-kernel-events-to-reviewed-native-gain-playback"></a>
###### Correlacionar eventos del núcleo con una reproducción nativa de ganancia verificada

Inicia la grabación del núcleo de Windows antes de activar el complemento de ganancia. La activación aporta los controles positivos de espera y lectura. En la misma grabación, vuelve a abrir y reproduce en el host el proyecto OSTFP preparado. Verifica el PCM conservado del callback y guarda el informe del verificador nativo de dos regiones. Conserva el OSTFP original y un SHA-256 aprobado de ese informe.

```cmd
wpr -start examples/sdk/tools-editing/windows_callback_kernel.wprp!OSTFKernel -instancename OSTFLive
```

Para iniciar el host dentro de la grabación, indica un directorio temporal existente y los argumentos que reproducen el proyecto preparado y cierran el host. Indica el ejecutable que realiza la reproducción. La salida incluye el ID de captura, el PID, el SHA-256 del ejecutable y los límites QPC. La comparación rechaza un inicio distinto o un intervalo fuera de rango. Se requieren permisos de grabación del núcleo de Windows.

```cmd
python examples/sdk/tools-editing/record_windows_kernel_playback.py --scratch SCRATCH windows-kernel-etl.exe HOST.exe HOST_ARGUMENTS > RAW_KERNEL.json
```

La grabación con nombre usa el mismo recorrido para la prueba de control de Windows y un host en primer plano. Si el host falla o agota el tiempo, se cancela la sesión propia. La captura externa y la conformidad en tiempo real continua se verifican por separado.

Sin los eventos crudos del núcleo, el comando indica los hilos y los intervalos QPC de los controles y callbacks. Con los eventos, elige un intervalo acotado que incluya ambos controles, todas las ventanas de reproducción y las esperas o lecturas completas que se solapen. Usa el ID de la captura. Puedes incluir un hilo de fondo conocido del mismo proceso. Selecciona saved o reopened para el host independiente, o 256 o 1024 para el bloque de referencia.

```cmd
wpr -stop CAPTURE.etl "OSTF gain playback" -skipPdbGen -instancename OSTFLive
windows-kernel-etl.exe CAPTURE.etl > RAW_KERNEL.json
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json --report-sha256 APPROVED_SHA256 --run reopened
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run reopened --capture-id CAPTURE_ID --from-qpc START --to-qpc END
```

Conserva el informe verificado como referencia. Para comprobar una captura nueva, indica la instantánea del proyecto, el binario CLAP con trazas, el JSON de callbacks y el PCM crudo de la nueva reproducción. Se comprueban los hashes del proyecto, los medios y el binario, las ventanas completas, el PCM exacto de inserción y el silencio fuera de la inserción.

```cmd
python examples/sdk/tools-editing/check_restored_gain_kernel_playback.py SONG.ostfp REVIEWED_PLAYBACK.json RAW_KERNEL.json --report-sha256 APPROVED_SHA256 --run 256 --live-project PLAYBACK_PROJECT --live-plugin TRACED_PLUGIN.clap --live-trace CALLBACK.json --live-pcm CALLBACK.f32
```

Con los eventos crudos del núcleo y los archivos de la nueva reproducción, los metadatos vinculan el proceso, el ejecutable y el intervalo QPC. El intervalo predeterminado es la intersección de los límites de grabación y las marcas crudas observadas. Omite los eventos para comprobar el nuevo PCM y obtener el intervalo requerido para correlacionar el núcleo.

La comparación vincula el informe verificado con el archivo original y distingue la actividad del hilo de callback de la de los hilos de fondo seleccionados en el mismo proceso. Las grabaciones existentes de dos DAW independientes confirmaron la selección y la identidad del PCM. La atribución del núcleo se probó con controles construidos sobre esas grabaciones. Queda por verificar la captura del sistema en la misma sesión del DAW y la seguridad en tiempo real continuo.

A 96 kHz, el generador del caso de prueba escribe una referencia estéreo de ganancia en Float32. Úsela para comparar los callbacks del DAW y las exportaciones antes y después de reabrir. La referencia representa únicamente la ganancia nativa. El caso de PCM16 retenido cubre por separado el grafo de ganancia, filtro y retardo.

```sh
python examples/sdk/check-native-linear-gain-playback.py portable-linear-replay-96000-native-reference.json TRACE.json CALLBACK.f32 --callback-only --exports BEFORE.wav REOPENED.wav
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 96000 --packet-clock > PACKETS.json
```

La prueba a 96 kHz en el segundo DAW coincidió con los 60 000 fotogramas de referencia en 125 llamadas activas de 448 o 512 fotogramas. La captura de proceso a 96 kHz abarcó los mismos fotogramas sin huecos en el reloj de paquetes. El PCM capturado era distinto y la comparación exacta lo rechazó. Una medición separada del dispositivo mostró un punto de salida compartido de 48 kHz con conversión de frecuencia habilitada para un flujo de 96 kHz.

Para conservar esta prueba de aceptación, reúna el OSTFP original, el recibo revisado, el mapa del adaptador, el inventario, el plan de ganancia nativo y la referencia en un directorio. Añada los bytes del proyecto nativo guardado, las dos exportaciones WAV fuera de línea, el registro y el PCM de callback, y el reloj de paquetes y el PCM de bucle. Guarde la medición separada del punto de salida junto al registro de captura. La comprobación usa los archivos conservados para reconstruir el plan y la forma de onda de referencia y repetir la comparación sin ejecutar ningún DAW.

| Archivos | Evidence |
| --- | --- |
| `source.ostfp`, `receipt.json`, `automation-map.json`, `scan.json`, `plan.json`, `native-reference.json` | Entrada revisada y plan de ganancia reconstruido |
| `native-project`, `before.wav`, `reopened.wav`, `trace.json`, `callback.f32le` | Identidad del proyecto guardado, exportaciones fuera de línea y PCM de callback en tiempo real |
| `packet-clock.json`, `loopback.f32le`, `endpoint-control.json`, `capture.json` | Comparación de la captura, observación separada del dispositivo y registro del host, el fotograma inicial alineado y las huellas SHA-256 del recibo y del proyecto nativo |

```sh
python examples/sdk/check-native-linear-playback-evidence.py EVIDENCE --retain COPIED_EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --native-linear-playback-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

El rechazo de la captura es parte del resultado esperado. La comprobación exige que el reloj de paquetes cubra todos los fotogramas activos y que el PCM capturado difiera en la alineación registrada. También exige que las exportaciones y el callback coincidan con la forma de onda de referencia. [Verificador de evidencias](../../../../examples/sdk/check-native-linear-playback-evidence.py)

Use una compilación de desarrollo del SDK para este grupo de evidencias. La compatibilidad de transferencia del lector publicado del SDK 1.0.0 conserva su comprobación separada.

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --output retained.wav
python examples/sdk/check-retained-effect-reopen.py FILTER.ostfp RECEIPT.json REAPER_CAPTURE TRANSIT_CAPTURE --receipt-sha256 SHA256
```

Para contrastar la recuperación con evidencias de DAW guardadas, genere el par lineal de casos con la opción de reproducción portátil del generador de transferencias. Use el caso de preajuste opcional para las sesiones capturadas y el de preajuste obligatorio para la recuperación. Fije el archivo de recuperación con el SHA-256 de su evaluación de apertura e indique el hash del registro correspondiente y el preajuste local que eligió el usuario.

```sh
python examples/sdk/check-retained-effect-reopen.py portable-linear-replay.ostfp portable-linear-replay-report.json REAPER_CAPTURE TRANSIT_CAPTURE \
  --receipt-sha256 CAPTURE_RECEIPT_SHA256 \
  --required-preset-recovery portable-linear-required-preset.ostfp ARCHIVE_SHA256 portable-linear-required-preset-report.json RECOVERY_RECEIPT_SHA256 external-preset.bin \
  --native-recovery-report PACKAGE_C_REPORT.json PACKAGE_C_REPORT_SHA256
```

La reproducción rechaza los bytes del preajuste si faltan o fueron modificados. Tras recuperar el archivo, compara las identidades de origen, el intervalo de frames y los bytes del WAV con cada captura verificada. El preajuste suministrado queda fuera del directorio de captura. El informe coteja la reproducción con grabaciones de ambos DAW.

Indica el informe de recuperación nativa revisado y su SHA-256 para vincular la apertura en Package C y la comprobación DSP del script con las sesiones DAW grabadas. La reproducción comprueba el mismo archivo, recibo, preset, posición e identidad del WAV. También comprueba el rechazo tras la retirada y el WAV restaurado antes de comparar los proyectos guardados.

El ZIP de aceptación de recuperación incluye el wheel público de Python, el informe revisado de Package C y las capturas guardadas de ambos DAW. El empaquetador comprueba las sesiones originales, hace portables las rutas de medios y exportación de REAPER y vuelve a comprobar las sesiones trasladadas. Desde la carpeta extraída se comprueba el inventario y se repite la comparación sin conexión, sin instalar los DAW ni acceder al repositorio.

```sh
python -B examples/sdk/replay-daw-recovery-acceptance.py --archive ../OSTF-DAW-Recovery-Acceptance.zip --archive-sha256 REVIEWED_SHA256
```

<a id="check-recovered-preset-playback-at-the-host-master"></a>
###### Comprobar la reproducción del preset recuperado en la salida maestra

Usa el mismo OSTFP revisado, el comprobante, el inventario y el preset local. Captura Float32 estéreo en la salida maestra, alineado con la línea de tiempo, en procesos separados para restauración, retirada y reapertura. Registra el cuadro de preparación, la decisión, la frecuencia y el tamaño de bloque declarados por el host, las discontinuidades y la identidad del proyecto guardado. Conserva el PCM capturado y el SHA-256 del informe juntos.

```text
capture.json: format = OSTF-RetainedPresetMaster-1
source: archive, review, preset, wave (byte length and SHA-256), targetId, range [first, end)
host, audioBackend, sampleRateHz, channels = 2, frames
phases.restored / withdrawn / reopened:
  processId, readyFrame (-1 if withheld), admitted, sampleRateHz, blockFrames,
  frames, discontinuities, project and pcm (byte length and SHA-256)
recovered.project plus restored.f32le, withdrawn.f32le and reopened.f32le
```

```sh
python -B examples/sdk/replay-retained-preset-live.py CAPTURES \
  --archive-sha256 OSTFP_SHA256 --receipt-sha256 REVIEW_SHA256 --capture-sha256 CAPTURE_SHA256 \
  --callback-sha256 CALLBACK_SHA256
```

La repetición vuelve a ejecutar la preparación del SDK y exige igualdad exacta para cada muestra Float32 no nula en el mismo cuadro del proyecto. En el silencio, la amplitud absoluta debe ser como máximo 1e-15. El informe incluye el pico observado en el silencio.

La prueba de referencia en Windows x64 usó REAPER 7.86 con WASAPI a 48 kHz y bloques declarados de 144 cuadros. La restauración, la retirada y la reapertura produjeron sendas capturas estéreo de 43 000 cuadros en procesos independientes. La restauración y la reapertura reprodujeron el WAV seleccionado en el intervalo de 30 000 cuadros, con un pico en silencio de aproximadamente 1.5e-16. La retirada permaneció por debajo de ese mismo pico. El adaptador del host transmitió el resultado de la preparación del SDK al selector de reproducción. La importación nativa de OSTFP, la salida física y los recursos del callback requieren verificación independiente.

Transit 0.7.6 en Windows x64 rechazó abrir directamente el mismo OSTFP y conservó la sesión abierta. Aceptó el DAWproject preparado por el SDK y exportó 43 000 cuadros estéreo. El audio recuperado comienza en la misma posición del proyecto, con un error máximo Float32 de unos 1.09e-8 tras aplicar la panorámica central de -3 dB medida en el host. La exportación se hizo sin reproducción en tiempo real.

El mismo proyecto de Transit se reprodujo a 48 kHz en su dispositivo silencioso. Cuatro procesos separados capturaron la restauración, la retirada, la reapertura y una activación deliberadamente tardía. Los eventos de activación se observaron en los cuadros 4 096 y 6 656. La prueba tardía quedó en silencio hasta el cuadro 18 431 y desde el 18 432 coincidió con la salida maestra sin conexión. En la retirada no hubo evento de activación y se mantuvo el silencio. La repetición verifica un reloj de callback continuo y la coincidencia en las cuatro ventanas estéreo de 43 000 cuadros. [Captura maestra grabada](../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [Regresión de la captura](../../../../examples/sdk/test_retained_preset_live.py)

La captura opcional de actividad usa un binario de ganancia instrumentado en la activación tardía. Windows registró una asignación, una liberación y una lectura durante la calibración. La repetición comprueba de nuevo los 43 000 cuadros estéreo y examina 88 callbacks de reproducción de los 97 registrados. Durante la reproducción no aumentaron los contadores de asignación y liberación del CRT de depuración del hilo de callback ni los de E/S del proceso anfitrión. Las esperas bloqueantes, la memoria fuera del CRT instrumentado y la salida física quedan pendientes de medición.

Usa el modo de evaluación para comprobar el WAV alternativo antes de elegir un destino. El informe identifica el archivo original, el audio de entrada, el documento del grafo DSP, los ajustes guardados, el intervalo de muestras, la huella verificada del WAV y los recursos externos opcionales que faltan. Si el escaneo no encuentra el efecto y se validan el comprobante y las muestras PCM, el WAV puede usarse aunque falte un preset opcional. La evaluación se rechaza si falta un preset obligatorio o si la huella del preset suministrado es incorrecta. La evaluación no escribe archivos y permite volver a abrir el proyecto guardado.

<a id="bind-the-reviewed-delivery-to-its-current-inputs"></a>
###### Vincular la entrega revisada a sus entradas actuales

El modo de solo evaluación devuelve el SHA-256 de la entrega tras validarla. Pásalo con --expected-assessment-sha256 al exportar. El receptor vincula el OSTFP, el comprobante, el inventario receptor, los bytes del preset y de los recursos, el mapa nativo opcional, la operación, la versión del SDK y la carga útil. Mover un archivo verificado a otra ruta conserva la evaluación. Si falta un recurso obligatorio, devuelve su propio rechazo. Una entrega válida que ha cambiado devuelve SDK.STALE_ARTIFACT antes de crear el destino.

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --assess-only
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --receipt-sha256 REVIEW_SHA256 --inventory SCAN.json \
  --external-preset PRESET.bin --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

Usa --assess-only --assess-native para revisar el estado nativo sin escribirlo. La exportación posterior comprueba el mismo SHA-256. El host sigue siendo responsable de cargar y enrutar el estado.

<a id="assess-native-state-and-retained-audio-from-the-same-reviewed-project"></a>
###### Evaluar el estado nativo y el audio conservado del mismo proyecto revisado

El receptor de desarrollo ofrece `--assess-routes` para informar `nativeState` y `retainedAudio` a partir del mismo archivo, registro, inventario y recursos suministrados. El comando no crea archivos de salida. Sin el preset obligatorio se bloquean ambas rutas. Al entregar los bytes autorizados, un efecto ausente puede usar el WAV conservado y aprobado, y un efecto disponible con mapeo puede entregar su estado guardado. El anfitrión receptor carga y enruta ese estado. Un mapa de automatización nativa ilegible solo produce un diagnóstico para la entrega del estado nativo.

La ruta de estado nativo comprueba el audio fuente revisado, el estado guardado y el mapa de automatización del host por separado de la comparación del render de sustitución. Si una edición de automatización revisada hace que el WAV guardado difiera de un nuevo render de Portable DSP, `retainedAudio` lo rechaza con `HANDOFF_PORTABLE_RENDER_MISMATCH`. Tras recuperar el preset obligatorio, un efecto nativo detectado aún puede devolver `native-state-ready` con el intervalo de entrada comprobado y el plan actualizado de ganancia. El host debe cargar el estado, aplicar el plan y verificar la reproducción.

```sh
python examples/sdk/receive-retained-effect.py SONG.ostfp REVIEW.json \
  --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 REVIEW_SHA256 \
  --inventory SCAN.json --external-preset PRESET.bin --assess-routes
```

Guarda `assessment.sha256` de la ruta disponible y pásalo como `--expected-assessment-sha256` para confirmar esa entrega. El estado `assessed` indica que se completaron ambas comprobaciones. Consulta el resultado de cada ruta.

Si el anfitrión receptor encuentra el efecto pero no puede cargarlo, restaurar su estado o enrutarlo, puede añadir un objeto `nativeEffectFailure` a su inventario local. Introduce el hash del OSTFP revisado en `archiveSha256`, el ID del dispositivo guardado en `deviceId` y `load-failed`, `state-restore-failed` o `routing-unsupported` en `reason`. Usa el resultado real del anfitrión. Si coinciden las entradas, el receptor informa `HANDOFF_NATIVE_EFFECT_UNUSABLE` y permite usar el WAV verificado por separado. Si difieren, devuelve `SDK.STALE_ARTIFACT`. Usa el mismo inventario para evaluar y entregar en ambos anfitriones.

Ejecuta `examples/sdk/assess-retained-clap-state.py` con el OSTFP revisado, el registro, el escaneo y los dos hashes aprobados. Usa `--host` y `--module` para indicar los binarios de referencia CLAP compilados localmente. Si el efecto de ganancia rechaza la restauración, la prueba escribe un nuevo `--observed-inventory` y devuelve el hash de aprobación de la ruta alternativa. Pasa ambos al receptor para confirmar el WAV. Si la restauración funciona, devuelve el resultado sin crear un inventario. Si la prueba no puede ejecutarse, no hay resultado de restauración. Esta comprobación cubre la restauración del estado.

Añade `--check-offline` para comprobar la ganancia nativa estática por separado de la restauración del estado. La prueba resuelve el WAV de entrada revisado, recorta los fotogramas aprobados y envía la misma señal a ambos canales del efecto CLAP. Procesa el fragmento con bloques de 127 y 256 fotogramas y compara ambos canales con los valores esperados al aplicar la ganancia. Si coincide, `offlineObservation` indica el resultado, número de fotogramas, frecuencia de muestreo e identidades PCM. La automatización produce `unsupported` para esta prueba y la restauración del estado puede confirmarse por separado. La observación abarca el procesamiento de ganancia del fragmento. El DAW receptor realiza el enrutamiento y la reproducción del proyecto completo.

Para comprobar otro anfitrión, coloca el mismo recorte revisado con el estado nativo guardado en el intervalo indicado y exporta WAV Float32 estéreo desde el fotograma cero del proyecto con la frecuencia indicada. Pasa la exportación mediante `--peer-wav`. La prueba compara ambos canales en el intervalo activo y comprueba el silencio en ambos extremos. Repite tras guardar y volver a abrir el proyecto. Si hay diferencias, indica el primer fotograma y canal (0 para el izquierdo y 1 para el derecho). `peerObservation` se informa por separado de `offlineObservation` del anfitrión de referencia.

Para varias instancias de la ganancia CLAP de referencia, ejecuta `examples/sdk/assess-ostfp-clap-chain.py` con `--expected-archive-sha256`, `--region`, `--host` y `--module`. El receptor comprueba los slots activos por su ID de dispositivo y estado, siguiendo el orden guardado del canal. Registra los slots desactivados u omitidos sin procesarlos. Un fallo de estado identifica el slot y detiene la cadena. Para una comparación independiente, pasa una exportación estéreo Float32 desde el fotograma cero con `--peer-wav`. El ejemplo comprueba hasta ocho slots antes del mezclador, para una región nativa con ganancia unitaria a 48 o 96 kHz. La automatización, las entradas auxiliares y la selección de tomas requieren un receptor compatible.

Si falta la región de audio seleccionada, el receptor de referencia indica el ID de la región, la ruta del miembro Production y `/audioRegions`. Si el proyecto carece de documento Production, indica `manifest.json` y `/documents`. Ambos informes conservan la identidad del archivo cotejado y el receptor se detiene antes de cargar un dispositivo nativo.

Para un preset CLAP externo revisado, usa `--external-asset ASSET_ID FILE` y `--match-preset DEVICE_ID ASSET_ID`. La declaración externa compara el archivo autorizado con su SHA-256. La comprobación del dispositivo exige además los mismos bytes del estado guardado en el paquete. Usa `--assess-only` para detectar ausencias, hashes erróneos o asignaciones a otro dispositivo antes de iniciar el anfitrión. Suministra el archivo correcto y repite con el mismo hash del archivo OSTFP. El archivo conserva el estado incorporado y la declaración externa.

<a id="commit-the-reviewed-payload-from-a-javascript-host"></a>
###### Guardar la salida revisada desde un host JavaScript

Usa el receptor Python para evaluar y preparar un archivo temporal. Un host JavaScript puede copiar esos bytes a su destino tras recalcular la misma evaluación de forma independiente. Guarda el hash aprobado en el estado de confianza del host. El host lee los datos actuales y el archivo preparado, verifica el hash antes de publicar y solo crea un destino nuevo. El sistema de archivos de destino debe admitir enlaces duros.

Pasa el SHA-256 del archivo revisado como `--expected-archive-sha256` al anfitrión JavaScript. Si el OSTFP ha cambiado, devuelve `SDK.STALE_ARTIFACT` para `archive` en `/originalIdentity/sha256` antes de leer los datos preparados u otros archivos de la entrega. Si el archivo sigue igual, el hash de la revisión aún vincula los recursos autorizados y los datos preparados. El receptor de Python devuelve el mismo diagnóstico del archivo.

La CLI de JavaScript publica un archivo preparado mediante un enlace físico para crear una salida nueva sin sobrescribir una ruta existente. Elija un destino en un sistema de archivos compatible con enlaces físicos, como NTFS en Windows. Los paquetes de CI del SDK 1.1.15 no pudieron crear el enlace en exFAT y la misma operación funcionó en NTFS. Los paquetes y los archivos de entrada pueden permanecer en la unidad externa.

La CLI de JavaScript en desarrollo indica cómo elegir un destino escribible compatible con enlaces físicos si falla la publicación por enlace. Las pruebas de Windows cubrieron una salida nueva en exFAT, una entrada ausente y una salida existente en NTFS. Se verificaron el diagnóstico de entrada y el rechazo de sobrescritura.

En el SDK de desarrollo, la CLI ostf-convert de Python también puede crear archivos nuevos en exFAT en Windows. Prepara el archivo completo en el directorio de destino y usa el renombrado de Windows, que rechaza un destino existente. La prueba guardó y volvió a abrir una partitura OSTF, conservó un archivo existente byte por byte y permitió guardar en la misma ruta a solo uno de dos procesos. El requisito de enlaces físicos sigue vigente para la CLI de JavaScript.

Antes de publicar la carga aprobada, el receptor de JavaScript vuelve a comprobar el OSTFP capturado y los recursos suministrados con la API de apertura. Si falta un preajuste o no coincide, devuelve el diagnóstico del Manifest antes de escribir. Cuando el SDK expone verifiedExternalAssets, el resultado incluye las identidades comprobadas junto a la misma evaluación de entrega. El host conserva el render o el estado nativo revisado previamente.

```sh
node examples/sdk/commit-retained-delivery.mjs SONG.ostfp REVIEW.json STAGED.wav \
  --inventory SCAN.json --external-preset PRESET.bin \
  --expected-archive-sha256 ARCHIVE_SHA256 \
  --expected-assessment-sha256 ASSESSMENT_SHA256 --output RECOVERED.wav
```

En Windows, usa `--python-publisher PYTHON_EXE` para la entrega o `--python-reader PYTHON_EXE` para la vista previa si el volumen es exFAT u otro similar. El Python indicado mueve el archivo completo dentro del directorio de destino y rechaza reemplazar un archivo existente. Sin la opción, los ejemplos JavaScript usan un enlace fijo.

Los dos comandos devuelven `HANDOFF_OUTPUT_EXISTS` cuando el destino está ocupado y `HANDOFF_OUTPUT_UNAVAILABLE` cuando no admite un guardado atómico. Si se pierde la respuesta del publicador tras mover el archivo preparado, `HANDOFF_OUTPUT_UNCERTAIN` indica que se comparen los bytes del destino con los aprobados antes de reintentar.

El ejemplo usa la misma versión del SDK que la evaluación y verifica la entrega del archivo. El host que importa los bytes en un proyecto debe gestionar su propia aprobación, la revisión actual del proyecto y la operación Deshacer. Para el estado nativo, indica --operation native-state y proporciona el mismo mapa de automatización si se usó uno.

<a id="apply-retained-playback-to-a-host-revision-and-undo-it"></a>
###### Aplicar el audio conservado a una revisión del host y deshacerlo

El host de referencia SQLite guarda el OSTFP original y su selección de audio conservado en un solo punto de control. La revisión genera una aprobación ligada a la revisión del proyecto receptor, al objetivo del renderizado y al hash de la evaluación. La aplicación vuelve a comprobar los datos y guarda el intervalo de muestras, el WAV exacto y la entrada para Deshacer en una actualización condicional. Una operación competidora o una aprobación anterior a Deshacer devuelve SDK.STALE_ARTIFACT. Abre el punto de control en otro proceso para inspeccionar la selección guardada.

Ejecuta la prueba de aceptación con el SDK Python instalado y la referencia base extraída. Con un preset obligatorio, comprueba los datos ausentes, cambios en el inventario, dos escritores simultáneos, reapertura y Deshacer. La referencia gestiona una selección de audio conservado y ofrece su WAV al host. La aplicación decide cuándo reproducirlo y cómo conectarlo al dispositivo.

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_retained_playback_approval_is_guarded_by_host_revision_and_undo
```

<a id="render-the-saved-playback-selection-on-the-project-timeline"></a>
###### Renderizar la selección de audio guardada en la línea de tiempo del proyecto

Prepara la línea de tiempo a partir de la revisión actual y la frecuencia de muestreo correspondiente. El adaptador de referencia lee juntos la ruta seleccionada y el WAV, coloca el PCM16 mono en el intervalo guardado con el extremo final excluido y devuelve silencio fuera de él. Admite ventanas sin conexión de tamaño acotado en cualquier orden. Tras Deshacer, prepara otra línea de tiempo para obtener el estado nuevo. La preparación con una revisión anterior se rechaza.

La prueba comprueba el PCM exacto a 48 y 96 kHz, usa tres tamaños de bloque y verifica el silencio tras Deshacer. Una frecuencia de destino diferente requiere una conversión aparte. La línea de tiempo preparada es una instantánea inmutable. El host de reproducción gestiona la invalidación, la seguridad de la función de audio y la salida al dispositivo.

```sh
python -B examples/sdk/test_ostfp_handoff_preview.py \
  RetainedPreviewTests.test_guarded_retained_timeline_renders_absolute_pcm_and_removes_it_after_undo
```

<a id="replay-an-independent-host-capture-after-apply-reopening-and-undo"></a>
###### Reproducir una captura independiente del host tras aplicar, reabrir y deshacer

La muestra medida en Windows contiene 43 000 cuadros estéreo a 48 kHz capturados en la función de audio del canal maestro del DAW receptor. El proyecto colocó el clip aprobado entre los cuadros 12 000 y 41 999. La aplicación y la reapertura en otro proceso produjeron los mismos bytes. Deshacer en el DAW retiró el clip y la señal restante se mantuvo dentro de la tolerancia de silencio.

La reproducción reconstruye la ruta OSTFP aprobada con el SDK instalado y compara exactamente las muestras no nulas. La tolerancia de 1e-12 se aplica solo al silencio esperado. La muestra cubre la función de audio del maestro y una configuración de canales. La salida al dispositivo y las garantías temporales requieren otras observaciones.

Al guardar una selección de audio conservado, el host de referencia registra las identidades del OSTFP y de la entrega aprobada, junto con las de la partitura, la producción, el DSP, la entrada, los ajustes y el WAV conservado. Al reabrir, comprueba el archivo, la ruta y los bytes de audio frente a la revisión guardada. Los puntos anteriores siguen siendo reproducibles con sus comprobaciones originales.

El punto de control conserva también las identidades de los recursos externos comprobados durante la apertura. Para volver a comprobar el origen tras reabrir o deshacer, proporciona los recursos locales autorizados con sus ID del Manifest. La comprobación de solo lectura compara el informe de apertura con la revisión guardada. Un recurso ausente o distinto deja intactos la selección, el PCM y la revisión. Si el punto de control carece de identidades de recursos guardadas, se requiere una revisión nueva para volver a comprobar el origen.

```sh
python -B examples/sdk/retained_playback_host.py PLAYBACK.sqlite --recheck-assets --external-asset required-preset PRESET.bin
```

El lector de referencia JavaScript vuelve a comprobar el punto de control de reproducción de Python mediante una conexión SQLite de solo lectura. Verifica el archivo y el WAV guardados, devuelve el intervalo del clip y compara las identidades recién verificadas de los recursos externos con la revisión guardada. Pasa la revisión leída previamente a --expected-checkpoint-revision para rechazar un guardado o una operación de deshacer posterior.

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin
```

Para volver a comprobar el mismo guardado, conserva checkpointIdentity.sha256 de la lectura correcta y pásalo como --expected-checkpoint-sha256. Pasa checkpointRevision como --expected-checkpoint-revision para detectar un guardado o una operación de deshacer posterior. El hash identifica los bytes exactos del punto de control, incluidos el ID del proyecto, el archivo original y el WAV seleccionado. Se comprueba antes de leer los recursos externos. Un OSTFP reempaquetado y revisado por separado puede usar los mismos recursos y PCM con una identidad distinta.

Ambos lectores devuelven en playbackAudio la frecuencia de muestreo, el número de fotogramas y el SHA-256 de los bytes PCM16 mono. Rechazan un intervalo guardado cuya longitud difiera de los fotogramas del WAV verificado, aunque coincida el hash de la ruta. El host de referencia usa la misma comprobación al preparar el clip en la línea de tiempo.

Los lectores de Python y JavaScript abren SQLite en modo de solo lectura. Si falta la base de datos o la fila de reproducción, devuelven SDK.UNRESOLVED_RESOURCE en /project. Otra base SQLite, una base inválida o un punto de control inválido devuelven SDK.INVALID_STRUCTURE en la misma ubicación. La revisión no inicializa una base de datos.

Para reproducir un intervalo del punto de control verificado, añade --pcm-window FIRST:COUNT y --sample-rate-hz HZ. pcmWindow incluye el intervalo semiabierto de fotogramas, la identidad de los bytes y el PCM16 mono little-endian en Base64. Rellena con silencio los fotogramas fuera del clip y admite hasta 96 000. La frecuencia de muestreo debe coincidir con la del clip.

```sh
node examples/sdk/check-retained-playback.mjs PLAYBACK.sqlite --external-asset required-preset=PRESET.bin --pcm-window 11998:7 --sample-rate-hz 48000
```

Para comprobar el renderizado de la aplicación receptora, guarda el informe del intervalo verificado y proporciona un WAV PCM16 mono exportado sin conexión desde el fotograma cero. Indica como identidad esperada el SHA-256 registrado previamente. La comparación devuelve el primer fotograma absoluto diferente y si cae dentro del clip conservado. Una comparación exacta requiere la misma frecuencia de muestreo y un WAV que cubra todo el intervalo solicitado.

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256
```

Al enviar el informe de ventana a otro host, registra el SHA-256 del archivo al aprobarlo y pásalo mediante --expected-window-report-sha256. El comparador verifica el informe antes de leer la mezcla o el medio convertido. Si la comparación es correcta devuelve windowReportIdentity. Así quedan vinculados los bytes exactos del informe y el punto de control revisado.

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --expected-window-report-sha256 REPORT_SHA256
```

Si el receptor cambia la frecuencia de muestreo, exporta por separado el clip convertido, pásalo con --converted-media, fija su SHA-256 con --expected-converted-sha256 e indica --end-rounding up o down. Los inicios deben corresponder a fotogramas enteros. Si hay salida después del final redondeado, incluye esas muestras en el WAV convertido y declara su número exacto con --tail-frames. La prueba compara el clip y la cola con la mezcla del receptor, incluido el silencio fuera de ese intervalo.

```sh
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json MIXDOWN.wav --expected-checkpoint-sha256 SHA256 --converted-media CLIP_AND_TAIL.wav --expected-converted-sha256 SHA256 --end-rounding up --tail-frames 41
```

La prueba de aceptación nativa de Package C puede usar el mismo comprobante de reproducción conservada. Añade --playback-receipt con el JSON del comprobante al comando de reapertura verificada. La prueba compara los diagnósticos y las decisiones de operación de la ABI de C con el punto de control de Python tras la reapertura y después de deshacer. Verifica los bytes del WAV guardado en ambas etapas.

Para probar un OSTFP con un preajuste y un audio obligatorios, añade --required-assets-project y --required-audio al mismo comando de aceptación. Se comprueban cinco casos: faltan ambos, se entrega solo uno de los dos, el audio no coincide y se recuperan ambos. Una recuperación parcial conserva el original y mantiene bloqueadas la preescucha y la renderización sin conexión. Con ambos recursos verificados, la preescucha aún requiere verificar el audio conservado y la renderización necesita comprobar la invocación y los recursos. La lectura completa en C requiere validar los documentos complementarios.

```sh
python -B examples/sdk/replay-retained-revision-host.py
```

<a id="check-a-reviewed-archive-from-package-c"></a>
###### Volver a comprobar un archivo revisado desde Package C

El host Package C comprueba el SHA-256 revisado y obtiene el resultado de apertura en una llamada. Si el archivo cambia, conserva la identidad de los bytes actuales e informa de una evaluación obsoleta antes de analizar el ZIP o leer el material suministrado.

Para continuar desde una evaluación de apertura, pase su `originalIdentity.sha256` como `--expected-archive-sha256`. El receptor comprueba el archivo seleccionado antes de abrir los archivos autorizados, el registro o el inventario. También verifica las dependencias actuales y el PCM del render solicitado.

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --expected-archive-sha256 ARCHIVE_SHA256 --receipt-sha256 RECEIPT_SHA256 --inventory SCAN.json --assess-only
```

El archivo de prueba portable-optional-audio.ostfp contiene un WAV externo opcional en otra pista, después del intervalo del render alternativo. Genéralo con la opción de reproducción portátil del generador de archivos de intercambio y pasa su comprobante al comando de evaluación. El informe localiza el WAV que falta en el manifiesto y comprueba el PCM guardado. Si ese WAV figura como obligatorio, el proyecto no se abre. El receptor de referencia también rechaza cualquier otra región de audio que se solape con el intervalo, aunque empiece después del primer tick.

Repite la opción external-asset para indicar un archivo local autorizado por cada ID del manifiesto. El informe presenta las identidades verificadas por separado de los recursos ausentes y de las vinculaciones pendientes en los documentos. La huella del WAV externo del ejemplo puede coincidir aunque el recurso de Production siga pendiente de vinculación en el anfitrión. Proporcionar el WAV mantiene el intervalo y las muestras PCM verificados del render alternativo.

```sh
python examples/sdk/receive-retained-effect.py portable-optional-audio.ostfp portable-optional-audio-report.json \
  --receipt-sha256 SHA256 --inventory SCAN.json --assess-only \
  --external-asset optional-audio external-audio.wav --external-asset optional-preset external-preset.bin
```

Si un escaneo completo incluye el efecto guardado, solicita expresamente el estado opaco asociado. El informe identifica el audio de origen, su recorte y el intervalo de destino. El anfitrión receptor debe cargar el estado y configurar el enrutamiento de canales. La petición nativa se rechaza si falta el plug-in o si el receptor no puede asignar la automatización o la cadena lateral guardadas. El WAV alternativo se conserva como un render verificado independiente.

```sh
python examples/sdk/receive-retained-effect.py FILTER.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-state-output state.bin
```

Para preparar la automatización escalonada del efecto CLAP de referencia, proporciona un mapa nativo verificado. Asigna la ganancia de entrada guardada al parámetro 0, con un intervalo físico de ganancia lineal de 0 a 2. El informe incluye las posiciones absolutas en fotogramas y los valores físicos y normalizados. El anfitrión comprueba el parámetro activo antes de guardar la envolvente. REAPER cambió la ganancia en los fotogramas 24 000 y 30 000 y reprodujo el mismo PCM24 estéreo después de reabrir. El ejemplo admite automatización escalonada.

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"step"}
```

```text
EVIDENCE/
  source.ostfp  receipt.json  scan.json  dry.wav
  automation-map.json        plan.json
  before.project  before-observation.json  before.wav
  after.project   after-observation.json   after.wav
```

```sh
python examples/sdk/receive-retained-effect.py STEPS.ostfp RECEIPT.json --receipt-sha256 SHA256 --inventory SCAN.json --native-automation-map automation-map.json --native-state-output state.bin
python examples/sdk/check-retained-native-automation-recall.py EVIDENCE
```

Para una ganancia lineal que atraviesa un cambio de tempo, declara interpolación lineal, retención del valor por fotograma y un límite de eventos. El plan conserva segmentos compactos y el adaptador receptor emite un valor por fotograma hasta su límite declarado. La prueba de REAPER necesitó 30 000 eventos. El PCM24 tras reabrir difirió de la referencia en un código como máximo. Los mismos puntos en una envolvente lineal ordinaria produjeron una diferencia mayor y no superaron esta prueba.

Para reproducir un OSTFP guardado de nuevo, añade --saved-archive y --expected-saved-sha256. El ejemplo verifica la identidad nueva y cada miembro frente al original revisado antes de iniciar el host nativo. Debe proporcionarse el preset local y debe coincidir con el estado guardado. La reproducción sin conexión comprueba el PCM con bloques de 256 y 509 cuadros. Los callbacks en vivo se miden por separado en un host real.

En una captura con un preset externo obligatorio, incluye los bytes autorizados en `preset.bin`. Exporta el proyecto guardado inicial como `restored.project` y el estado nativo extraído como `restored-state.bin`. Registra sus SHA-256 en `restored-observation.json` bajo `projectSha256` y `stateSha256`. En las otras dos fases, exporta `before-state.bin` y `after-state.bin` e incluye `stateSha256` en sus observaciones. El estado inicial debe coincidir con la entrada aprobada. La automatización puede actualizar el estado guardado del efecto. Los dos estados posteriores deben coincidir, y se verifican también los puntos de ganancia y el PCM.

Usa `--peer` para comparar una captura Float32 reabierta en otro host con la captura PCM24 del mismo OSTFP, recibo, preset obligatorio y plan de automatización. Cada directorio incluye `host.json` con el `name` y el `binarySha256` del host. Si el host guarda los valores de ganancia en Float32, configura `mixdownEncoding` y `automationValueEncoding` como `float32` en `audio-profile.json`. La reproducción verifica primero el estado, los puntos de ganancia y el PCM de cada host. Tras cuantizar el render Float32, se admite como máximo un código PCM24 de diferencia entre hosts. Los renders antes y después deben ser idénticos para cada host.

```sh
python examples/sdk/check-retained-native-automation-recall.py PCM24_EVIDENCE --peer FLOAT32_EVIDENCE
```

Incluye dos capturas sin conexión para comprobar que la automatización lineal se conserva con otra partición de callbacks. Para cada captura, guarda la traza de reproducción, la salida Float32 entrelazada y el render PCM24. El verificador comprueba el reloj del proyecto y los tamaños de bloque observados, la igualdad exacta de los renders y la ganancia de referencia. Se observaron callbacks de 256 y 480 fotogramas. La seguridad en tiempo real tiene pruebas de aceptación propias.

```text
EVIDENCE/blocks/primary/  trace.json  callback.f32le  render.wav
EVIDENCE/blocks/peer/     trace.json  callback.f32le  render.wav
```

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --native-automation-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```json
{"renderer":{"kind":"clap","id":"org.ostf.portable-dsp.gain-preview"},"sourceParameterId":"input-level","parameterId":0,"unit":"linearGain","minimum":0,"maximum":2,"interpolation":"linear","delivery":"sample-hold-per-frame","maxEvents":30000}
```

La prueba de restauración con ganancia fija comprueba dos anfitriones con el mismo recorte de audio seco y la misma ganancia guardada. Coloca el archivo original, el comprobante y el WAV seco en la raíz de evidencias. Coloca el escaneo, el informe de selección y la observación de cada anfitrión en primary o peer junto con los proyectos guardados, los estados extraídos y los renders. El verificador compara PCM24 y Float32 con la misma ganancia y comprueba cada anfitrión antes y después de reabrir.

```text
source.ostfp  receipt.json  dry.wav
primary/ and peer/:
  scan.json     selection.json    host.json
  before.project  before-state.bin  before.wav
  after.project   after-state.bin   after.wav
```

```sh
python examples/sdk/check-retained-native-recall.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-native-recall-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Para verificar un preset externo obligatorio y una ganancia lineal en la misma transferencia, genere el archivo de prueba `portable-linear-required-preset.ostfp`  mediante `--with-portable-replay` Utilice el comprobante correspondiente y pase `--external-preset`  al receptor de Python y `--supplied-preset`  al verificador de JavaScript. Si falta el preset, se bloquea la previsualización con `SDK.UNRESOLVED_RESOURCE` y un preset distinto produce `SDK.STALE_ARTIFACT` Con los bytes correctos, ambos SDK verifican las 30 000 muestras por canal del PCM conservado. El escaneo del receptor determina si se ofrece el WAV. El preset se verifica como dependencia del proyecto y se conserva para su restauración nativa.

La matriz de adopción conserva ambos informes de rechazo del preset. Durante la repetición, el verificador vuelve a calcular los diagnósticos, comprueba las identidades del archivo y del comprobante y confirma que ninguno de los rechazos produjo un WAV.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-preview
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

La repetición usa los escaneos con y sin el efecto, los informes de selección y del anfitrión, el WAV conservado, ambos proyectos guardados y ambas exportaciones. En Transit también lee el audio copiado a la carpeta del proyecto. En Windows x64, REAPER y Transit colocaron el mismo intervalo entre los fotogramas 12 000 y 41 999 a 48 kHz. Cada anfitrión reprodujo su propia salida al reabrir. REAPER reprodujo el PCM con exactitud y la salida Float32 estéreo de Transit coincidió dentro de la tolerancia al aplicar la ganancia de panoramización mono medida.

Para conservar las dos capturas nativas en la matriz de aceptación, indique ambos directorios. El ejecutor vuelve a crear el material de prueba portátil y verifica su renderizado en Python y JavaScript. Después comprueba y conserva los archivos exactos usados por las dos capturas como resultado separado. La matriz se puede trasladar y volver a comprobar con esos archivos y el material sintético guardado, sin abrir ninguna DAW. Mantenga en local las capturas que contengan rutas absolutas.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --retained-effect-reopen-evidence REAPER_CAPTURE TRANSIT_CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

```sh
python examples/sdk/check-ostfp-handoff.py reference/ostf-5.4.0/examples/05-dsp-fallback.ostfp --export artifacts/handoff-replay --with-portable-replay
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-replay.ostfp artifacts/handoff-replay/portable-replay-report.json artifacts/handoff-replay/measurement.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/measurement.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/measurement.wav artifacts/handoff-replay/measurement.json
```

El informe comprueba la ejecución sin conexión antes de convertir el fragmento de origen a coma flotante. Registra el SHA-256 y el tamaño del archivo revisado, los documentos Production y DSP, el WAV de origen y los recursos entregados. Python y JavaScript comparan los fotogramas, la compensación de latencia y la cola del mismo grafo. Si se prepara una copia estática para la automatización, el informe lo indica y conserva las identidades de los documentos originales.

La comprobación de la distribución repite la exportación tras retirar el preset obligatorio. La nueva evaluación bloquea la ejecución offline y confirma la misma identidad del archivo. Se conserva el WAV anterior y la verificación independiente en JavaScript comprueba las decisiones y las dos identidades de bytes.

Una segunda prueba añade un retardo de siete fotogramas, una compensación de tres y una cola de siete con entrada cero. Genera 48 007 fotogramas brutos y compara 48 000, desde el fotograma 3 hasta el 48 002. El resto de la cola queda fuera del intervalo de ticks guardado. Se rechaza la exportación si la cola declarada no cubre el intervalo alineado.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-delay-replay.ostfp artifacts/handoff-replay/portable-delay-replay-report.json artifacts/handoff-replay/delay.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/delay.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/delay.wav artifacts/handoff-replay/delay.json artifacts/handoff-replay/portable-delay-replay.ostfp
```

El ejemplo usa 120 BPM hasta el tick de origen 480 y 240 BPM a partir de ese punto. A 48 kHz, los ticks 0, 480 y 960 se corresponden con los fotogramas 0, 24 000 y 36 000. Los receptores calculan las posiciones a partir de la partitura y comparan ambos tramos WAV con el intervalo de 36 000 fotogramas. Si los tramos dejan de coincidir, se rechaza el paquete aunque el tempo nuevo y los resúmenes de los documentos sean coherentes.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav --channel source --start-tick 0 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/tempo.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/tempo.wav artifacts/handoff-replay/tempo.json artifacts/handoff-replay/portable-tempo-replay.ostfp
```

<a id="receive-the-fallback-wav-and-an-authorized-external-wav-together"></a>
#### Recibir juntos el WAV alternativo y un WAV externo autorizado

El ejemplo DAWproject coloca el clip alternativo verificado en las muestras 12000 a 41999 a 48 kHz. Recorta las muestras de origen 17 a 6016 del WAV externo autorizado y sitúa ese clip en las muestras 48000 a 53999. El informe identifica los dos archivos integrados y el silencio entre clips. Conserva el OSTFP para mantener el dispositivo, los ajustes y las pistas editables originales.

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --output two-region.dawproject
```

Indica un ejecutable local de Chromium mediante la opción browser para comprobar el ZIP guardado en dos renderizados Web Audio sin conexión, cada uno en un proceso nuevo. Usa la opción renders con dos WAV PCM16 mono exportados desde la muestra cero para comprobar la sesión guardada y la sesión reabierta en la aplicación receptora. Si hay diferencias, se informa de la primera muestra distinta y del clip o intervalo de silencio que la contiene.

Para revisar un DAWproject exportado previamente, pase su ruta con `--verify-project` y proporcione el OSTFP actual, el recibo fijado por hash y el WAV externo autorizado. El receptor genera de nuevo el ZIP de intercambio esperado y compara sus bytes antes de abrir el navegador o evaluar un render suministrado. Una discrepancia devuelve `SDK.STALE_ARTIFACT` En el `/receivingProject` con ambos hashes. La comprobación cubre el ZIP de intercambio exacto que se exportó. El procedimiento de captura siguiente permite comparar la sesión nativa y el audio renderizado por un DAW.

```sh
python examples/sdk/receive-two-region-dawproject.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav \
  --receipt-sha256 SHA256 --asset-id optional-audio --region-id external-region \
  --verify-project two-region.dawproject --browser PATH_TO_CHROMIUM
```

En Windows x64, Transit 0.7.6 abrió el DAWproject directamente, movió el clip externo, deshizo el movimiento y reabrió su sesión nativa en un proceso nuevo. REAPER 7.86 recibió los dos WAV integrados y sus posiciones mediante un adaptador local. Ambos DAW renderizaron 54128 muestras a 48 kHz antes y después de reabrir la sesión. Los dos renders de cada DAW coincidieron con la precisión de su captura. La verificación comprueba los límites guardados, ambos medios y las 6000 muestras de silencio entre clips.

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE
```

Para Transit, conserva los proyectos nativos inicial y reabierto en native junto con sus medios de rutas relativas. La raíz de la captura contiene metadatos del anfitrión, cuatro observaciones de la línea de tiempo y dos WAV estéreo Float32. Para REAPER, conserva los RPP guardado y reabierto, los medios referenciados y dos WAV estéreo PCM24. Renderiza desde la muestra cero a 48 kHz y sin dither. El dispositivo nativo se conserva en el OSTFP original.

Para una reproducción posterior, guarde el informe de captura nativa verificado y su SHA-256 junto con la revisión del anfitrión. Indique `--reviewed-native-report` y `--reviewed-native-report-sha256` para comprobar el informe frente al OSTFP actual y el recibo de transferencia antes de leer los archivos capturados del DAW. Después se comparan las identidades de los proyectos guardados y reabiertos, los recursos y los renders con la revisión. Una revisión obsoleta devuelve `SDK.STALE_ARTIFACT` y conserva la salida existente. La matriz de aceptación aplica la misma comprobación al volver a ejecutar el informe guardado.

Antes de iniciar el anfitrión receptor, ejecute la comprobación con `--assess-only` y proporcione el archivo actual, el recibo, el registro del escaneo y el WAV autorizado. Si la comprobación se supera, devuelve los hashes de la revisión fijada, el archivo actual y el DAWproject derivado. El anfitrión comprueba los clips y recursos de su sesión nativa antes de renderizar.

Añadir `--host-slot primary` o `--host-slot secondary` junto con `--host-executable PATH` para cotejar el ejecutable local con el registro seleccionado antes del arranque. En este ejemplo, la posición primaria corresponde a Transit y la secundaria a REAPER. La comprobación calcula el hash del ejecutable sin ejecutarlo. Si falta el archivo, devuelve `SDK.UNRESOLVED_RESOURCE` y si los bytes no coinciden, devuelve `SDK.STALE_ARTIFACT`.

Para incluir la evidencia de arranque conservada, usa `--native-launch-evidence` al preparar el ZIP de aceptación. El paquete extraído comprueba las identidades del OSTFP, el recibo y el informe nativo antes de aceptar el arranque. Después coteja los proyectos guardados y reabiertos, ambos renders estéreo Float32 de 54.128 fotogramas y el silencio exacto entre clips. También reproduce `SDK.STALE_ARTIFACT` para un OSTFP reempaquetado con exportación y PCM equivalentes y comprueba que las sumas de ambos WAV se mantienen. Las grabaciones provienen de Transit en Windows x64 con su dispositivo de audio nulo. La comprobación del paquete extraído no requiere un DAW ni un dispositivo de audio.

Si la aplicación receptora exporta PCM16 estéreo a 48 kHz con ganancia unitaria, pasa los dos WAV a `receive-two-region-dawproject.py` con `--stereo-renders`. Comprueba ambos canales en la posición original e informa del primer fotograma que difiere y de los canales afectados. Puede haber silencio después del último clip.

En una prueba independiente de Windows x64, LMMS empaquetó los dos WAV verificados como pistas de muestras nativas. Usó referencias relativas e hizo renders PCM estéreo idénticos de 96.000 fotogramas a partir del proyecto original, del paquete reabierto y del paquete trasladado. Los tres intervalos de silencio coincidieron. Ambos clips difirieron de la referencia en las posiciones esperadas. La mejor alineación de la parte interior de cada clip fue un fotograma más tarde, con una diferencia máxima de una unidad PCM16 tras alinear. La comprobación estricta de posición rechazó estos renders.

Prepara una grabación independiente con `--independent-receiver-evidence` junto con las entradas de arranque. El ZIP de aceptación incluye el proyecto nativo con sus medios relativos, los tres WAV y el informe de comparación estricta. La verificación coteja los medios con la exportación derivada del OSTFP y vuelve a calcular tanto la igualdad entre renders como el rechazo de posición sin abrir la aplicación receptora.

Con el consumidor de Package C y los datos de comprobación previa, `--live-package-c` también compara la decisión sobre los recursos externos con el ejemplo receptor de Python. Si falta un WAV opcional, su región queda sin resolver y el render conservado sigue disponible. Proporcionar el WAV revisado resuelve esa región. Si el WAV se modifica, se rechaza en el puntero de su resumen en el Manifest. Un archivo reempaquetado puede superar la verificación de recursos y requerir una revisión de la identidad de sus bytes.

Uso `--instrument-pressure-evidence` para incluir la matriz de pruebas del instrumento. La verificación coteja el preset autorizado, las duraciones de notas de la misma altura, la presión para la primera voz, la segunda voz sin cambios y el PCM digital de tres rutas medidas. La ruta de ganancia de la instancia aislada debe coincidir dentro de la tolerancia con la presión nativa. El control sin entrega debe conservar la diferencia de PCM medida. El proyecto nativo contiene el evento de presión. La verificación usa las capturas digitales de Windows.

Uso `--vst3-native-id-evidence` para incluir la ruta VST3 observada en una sola instancia. La verificación comprueba la duración de ambas notas, Volume en el ID 17, la segunda nota sin cambios y el PCM grabado en el proceso y la salida digital tras reabrir el proyecto. El ejemplo entrega los ID 17 y 23 mediante un adaptador al reloj del anfitrión. Cambiar el tamaño declarado de un ejecutable con el mismo resumen no acredita un anfitrión distinto.

```sh
python examples/sdk/check-two-region-native.py PROJECT.ostfp RECEIPT.json SCAN.json EXTERNAL.wav \
  --receipt-sha256 RECEIPT_SHA256 --reviewed-native-report NATIVE_REVIEW.json \
  --reviewed-native-report-sha256 NATIVE_REVIEW_SHA256 --assess-only
```

En Windows x64, un controlador aplicó la comprobación antes de abrir los proyectos guardado y reabierto en procesos de Transit independientes. Ambos renders sin conexión en el dispositivo nulo coincidieron en 54.128 cuadros estéreo Float32. Se rechazó antes de un tercer inicio un OSTFP reempaquetado que producía el mismo DAWproject y PCM. El WAV generado conservó su hash.

```sh
python examples/sdk/check-sdk-adoption.py MATRIX --two-region-native-evidence CAPTURE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

<a id="verify-the-installed-clap-gain-separately-from-the-retained-render"></a>
##### Verificar por separado la ganancia CLAP instalada y el render alternativo

La captura opcional restored-gain prueba las mismas dos regiones con la ganancia CLAP guardada e instalada en REAPER. La verificación lee el ID, el estado de activación y los bytes de estado del efecto en ambos proyectos. Reconstruye el primer clip desde el WAV seco original con ganancia lineal 0,75 y verifica el clip externo a ganancia unitaria. Ambos renders nativos deben coincidir con esa referencia estéreo PCM24, incluido el silencio entre clips. El WAV alternativo de ganancia, filtro y retardo se compara por separado.

Para repetir la verificación directamente, agrega la opción restored-gain y proporciona la carpeta con el escaneo del efecto instalado, los metadatos del anfitrión, los archivos RPP y WAV guardados y reabiertos, y los medios referenciados. La matriz de adopción incluye esta comprobación si la captura tiene una carpeta restored-gain con rutas de medios relativas.

```sh
python examples/sdk/check-two-region-native.py portable-optional-audio.ostfp \
  portable-optional-audio-report.json SCAN.json external-audio.wav TRANSIT_CAPTURE \
  --receipt-sha256 SHA256 --reaper REAPER_CAPTURE --restored-gain RESTORED_GAIN_CAPTURE
```

<a id="verify-the-restored-gain-during-playback"></a>
###### Verificar la ganancia restaurada durante la reproducción

Coloca el comprobante y ambas trazas en la subcarpeta callbacks de la captura con la ganancia restaurada. La verificación los vincula al proyecto reabierto y al mismo estado CLAP, lee la posición del proyecto de cada bloque en reproducción y compara la salida del efecto con el WAV original a una ganancia de 0,75. Comprueba el silencio fuera del clip y compara la duración de cada callback con su período. En Windows x64, el dispositivo de audio simulado de REAPER produjo el mismo PCM con 256 y 1024 cuadros por callback. El registro cubre la salida del efecto. La salida máster, las asignaciones de memoria y la E/S bloqueante requieren pruebas independientes.

La carpeta callbacks contiene host.json y las subcarpetas 256 y 1024. Cada una incluye la traza original como trace.json y sus muestras estéreo Float32 como callback.f32le. La matriz de adopción conserva y verifica esos archivos junto con la comprobación del estado sin conexión.

El complemento de prueba de ganancia para Windows puede registrar el uso de recursos durante la reproducción posterior a la reapertura. Compile los ejemplos CLAP con la CRT de depuración compartida de MSVC, `PORTABLE_DSP_CLAP_NOTE_TRACE=ON` y `PORTABLE_DSP_CLAP_CALLBACK_ACTIVITY=ON`. Sitio `OSTF_CLAP_CALLBACK_ACTIVITY_MODULE` al binario de prueba cargado, active la captura de tiempos y PCM y ejecute una sola instancia de ganancia observada. El complemento calibra la detección de asignación, liberación y lectura síncrona antes del procesamiento. Las capturas anteriores siguen siendo verificables sin datos de recursos.

El informe cuenta las asignaciones y liberaciones de la CRT de depuración en el hilo de la llamada de audio y los incrementos de E/S de todo el proceso anfitrión durante cada llamada medida. Otros hilos pueden contribuir a los contadores de E/S. Quedan sin medir las esperas bloqueantes, la planificación del dispositivo físico y las asignaciones fuera de la CRT de depuración.

Set `OSTF_CLAP_CALLBACK_QPC_SPANS=1` para registrar los límites QPC de Windows y el identificador de hilo de las mismas llamadas de reproducción. El complemento de prueba realiza una lectura síncrona y una espera breve antes del procesamiento, y registra ambos intervalos QPC en el hilo de activación. La traza independiente del sistema debe incluir ambos controles y cubrir la reproducción sin pérdida de eventos. El verificador acepta intervalos QPC normalizados e indica los fotogramas afectados del proyecto. La captura y decodificación de ETW se realizan externamente.

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py gain-replay.json external-qpc.json --gain-block-frames 256
```

<a id="correlate-independent-observations-with-a-recorded-playback-callback"></a>
###### Correlacionar observaciones independientes con el callback de reproducción grabado

Proporciona el JSON de callbacks CLAP, su PCM estéreo Float32 y una traza externa normalizada de eventos de Windows. La repetición usa los intervalos reales, incluso con distintos tamaños de bloque. Verifica frecuencia QPC, proceso, hilo, cobertura continua, eventos perdidos y ambos controles de calibración antes de atribuir E/S o esperas.

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py CALLBACK.json EXTERNAL.json --playback-pcm CALLBACK.f32
```

El muestreador independiente Wait Chain Traversal se puede compilar con MSVC y Advapi32. Indica el ID de proceso del host de prueba aislado y la duración en milisegundos. La repetición solo atribuye muestras cuya consulta completa cabe dentro de un callback en el mismo hilo. Usa el modo de eventos externos para comprobar la cobertura continua.

Añade `THREAD_ID` tras el ID de proceso y la duración para muestrear solo el hilo de callback identificado en ese mismo host en ejecución. El observador comprueba a qué proceso pertenece el hilo y que siga activo. La reproducción coteja `targetThreadId` con las callbacks seleccionadas y rechaza las filas de otro hilo. El control nativo de abajo crea un hilo bloqueado real en un proceso dedicado y comprueba ambos modos.

```text
cl /std:c++17 /EHsc examples/sdk/tools-editing/windows_callback_wct.cpp /Fe:callback-wct.exe advapi32.lib
python examples/sdk/tools-editing/check_windows_callback_wct.py callback-wct.exe
callback-wct.exe PROCESS_ID DURATION_MS THREAD_ID
callback-wct.exe PROCESS_ID 1850
```

```sh
python examples/sdk/tools-editing/check_sidechain_wait_trace.py callback.json samples.json --playback-pcm callback.f32 --wait-samples
```

En la prueba Windows x64, el observador externo calibró un mutex bloqueado y obtuvo 44 consultas en el proceso anfitrión. Ninguna quedó íntegramente dentro de los 89 callbacks de reproducción. La repetición no atribuye muestras y mantiene pendiente la calificación de tiempo real. Windows Performance Recorder denegó la captura de kernel para esa cuenta, por lo que la prueba carece de eventos independientes de kernel. [Material de muestreo independiente](../../../../examples/sdk/fixtures/retained-preset-independent-wct.zip)

El informe de muestreo agrupa las consultas sin atribución en `unattributedByReason`. `other-thread` indica un hilo sin callbacks seleccionadas. Para los hilos de audio, `outside-playback` indica una consulta completamente fuera del intervalo, `crosses-callback-boundary` indica un solapamiento parcial y `between-callbacks` indica que la consulta no coincide con ninguna callback del mismo hilo dentro del intervalo. Al reproducir la evidencia conservada, 43 consultas corresponden a otros hilos y una queda fuera de la reproducción. Se mantienen el resultado de espera y el requisito de verificación en tiempo real.

<a id="compare-restored-gain-across-two-native-hosts"></a>
###### Compara la ganancia restaurada entre dos anfitriones nativos

Proporcione los proyectos nativos guardados, las exportaciones WAV sin conexión y las trazas de reproducción continua del segundo anfitrión con `--restored-gain-peer`. Coloque esos archivos en `restored-gain-peer/` al ejecutar la matriz de adopción. Use un proceso de reproducción por fase y exporte por separado para distinguir sus llamadas de audio. El verificador comprueba que ambos anfitriones usen el mismo binario y estado de ganancia. Comprueba las rutas de audio y de los archivos, compara la inserción con la referencia muestra por muestra y verifica la exportación máster con ambas regiones en su posición.

Transit reprodujo a 48 kHz con bloques de 480 muestras por canal mediante el dispositivo físico informado por el anfitrión. Ambas fases coincidieron con el PCM de inserción de referencia, y las exportaciones máster coincidieron entre sí. Tras reabrir el proyecto, el contador de otras operaciones de E/S del proceso aumentó dos veces. Quedan sin verificar su origen, las esperas bloqueantes, la salida física y la reproducción del máster.

<a id="compare-sustained-playback-with-the-windows-process-mix"></a>
###### Compara la reproducción continua con la mezcla del proceso de Windows

La captura opcional del máster reabre el proyecto ya verificado del segundo anfitrión. WASAPI registra la mezcla del proceso y otra traza registra la inserción de ganancia. Ejecute por separado el sondeo y la notificación por eventos. Guarde el recibo y, para cada modo, la traza CLAP, las muestras Float32, el reloj de paquetes y el PCM de la mezcla en la carpeta master-loopback del segundo anfitrión. La verificación confirma que las trazas del observador y del complemento corresponden al mismo proceso y reloj. Alinea el primer fotograma audible y usa las marcas de tiempo de los paquetes para comparar los 216 000 fotogramas, incluidos ambos clips y sus silencios.

En Windows x64, Transit coincidió en todos los fotogramas de ambas capturas. Los dos modos registraron 680 paquetes sin indicadores de discontinuidad ni de error de tiempo, y sus marcas de tiempo cubrieron todo el intervalo comparado. La inserción coincidió muestra por muestra y respetó todos los periodos medidos. Se verificó la mezcla del proceso de Windows. La salida física y el origen de las operaciones de E/S del proceso siguen pendientes de verificación.

<a id="diagnose-shared-endpoint-differences-with-the-same-pcm"></a>
###### Diagnostica las diferencias del punto de conexión compartido con el mismo PCM

Un reproductor nativo independiente envía a Windows el máster Float32 exacto. Capture por separado la mezcla del proceso del reproductor y el punto de conexión compartido. Compare este último con la captura aislada del DAW. La carpeta opcional endpoint-diagnostics, dentro de master-loopback, contiene las tres grabaciones y sus recibos. La reproducción de la prueba exige primero que la mezcla del proceso independiente coincida con el máster. Luego informa por separado sobre la señal, los niveles del punto de conexión y de la sesión, las posiciones del dispositivo y la continuidad QPC.

```text
Player: portable_dsp_c_wasapi --sample-rate 48000 --play-reference-pcm MASTER.f32le START_FILE --blocks 520
Process observer: portable_dsp_c_wasapi --capture-process PLAYER_PID capture.f32le 48000 --packet-clock --event-wait --announce-ready
Endpoint observer: portable_dsp_c_wasapi --capture-isolated-endpoint PLAYER_PID capture.f32le 48000
```

En Windows x64, las dos capturas del punto de conexión tuvieron un PCM activo idéntico. Ambas reflejaron un nivel maestro medido de aproximadamente −21,61 dB y ganancia unitaria de sesión. Tras aplicar la escala medida, el error máximo fue de 3,42e-9 a escala completa. Las posiciones del dispositivo fueron continuas durante la señal activa en ambas ejecuciones. La asignación estricta de marcas de tiempo encontró fotogramas solapados. La reproducción exacta en el punto de conexión y la salida física siguen pendientes de verificación.

<a id="replay-with-installed-sdk-packages"></a>
###### Reproduce con los paquetes SDK instalados

Use un directorio con los verificadores y las pruebas, sin el árbol de código fuente del SDK. Instale ambos SDK y sus dependencias en ubicaciones aisladas y pase las rutas al verificador. En el mismo directorio puede ejecutar las consultas de capacidades y las pruebas de grafos DSP sin conexión con los paquetes de TypeScript y Python.

```sh
python -B examples/sdk/check-sdk-adoption.py evidence --verify --npm NODE_INSTALL/node_modules/ostf-sdk-development --python-site PYTHON_INSTALL
```

Los tres casos de elementos ausentes preservan los bytes del archivo y devuelven SDK.INVALID_MANIFEST. La vista previa sigue bloqueada. Un paquete local anterior de TypeScript daba una causa genérica. Los paquetes actuales de TypeScript y Python coinciden en la ruta ausente, el puntero JSON y el identificador del recurso. El informe de diagnóstico registra la identidad de los paquetes y las pruebas por separado de la versión oficial.

<a id="replay-the-detached-adoption-bundle"></a>
###### Repite la aceptación con el paquete independiente

El ZIP contiene los paquetes SDK verificados con sus dependencias sin conexión, las herramientas y los anfitriones de referencia y la evidencia guardada. Extraiga el ZIP en un directorio vacío. El comando incluido verifica los hashes, instala temporalmente los SDK y reproduce las pruebas de capacidades y DSP, las transacciones guardadas de Tools y las comparaciones de audio entre anfitriones. Añada la opción live-tools para volver a ejecutar ambos anfitriones de referencia. Desde el repositorio, use el comando de empaquetado para crear el ZIP a partir de un directorio de verificación aislada ya completada.

```sh
python -B examples/sdk/replay-adoption-bundle.py
python -B examples/sdk/replay-adoption-bundle.py --live-tools
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip
```

Para incluir las grabaciones conservadas de transporte y salida maestra de VST3, indique el directorio reubicado de la matriz que contiene las dos comprobaciones de salto superadas. El paquete incluye sus informes, los datos del host y los scripts de repetición en Python. En otro equipo, el mismo comando comprueba de forma independiente las notas, las formas de onda y los paquetes guardados.

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --host-seek-evidence HOST_SEEK_MATRIX
```

Para incluir la pareja de procesadores estéreo a 44,1 kHz, coloque la prueba generada en `fixture/`, las identidades registradas en `hosts.json`, y cada traza con su PCM correspondiente en `first/` o `peer/`. Uso `callback.json` como nombre de archivo de la traza. El registro identifica la compilación de cada host, el proyecto guardado, la traza y el modo de reproducción, además del módulo CLAP compartido. Ejecute la matriz con los SDK instalados de Python y npm y luego incluya la pareja verificada en el ZIP.

```sh
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX \
  --python-site PYTHON_SITE --npm NPM_PACKAGE --clap-stereo-processor-host-pair HOST_PAIR
python -B examples/sdk/check-sdk-adoption.py STEREO_MATRIX --verify --python-site PYTHON_SITE --npm NPM_PACKAGE
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip \
  --stereo-sidechain-evidence STEREO_MATRIX
```

Cuando el ZIP incluye estas evidencias, la reproducción normal del paquete verifica ambas ventanas capturadas y ejecuta el grafo guardado con los dos SDK incluidos. El registro conserva los modos de dispositivo de audio y de salida por software de Windows.

Para incluir la vista previa de la ABI de paquetes en C para Windows x64, prepare la DLL instalada, el cliente C independiente, la biblioteca de importación, la cabecera, los archivos de prueba OSTFP y los avisos de terceros. El paquete verifica sus hashes de forma predeterminada. Ejecute expresamente el cliente nativo en Windows x64 para comparar cinco casos de recursos externos y dos controles, de recurso opcional ausente e ID duplicado.

```sh
python -B tools/package_adoption_acceptance.py ISOLATED_REPLAY_DIR OSTF-Adoption-Acceptance.zip --package-c-evidence PACKAGE_C_STAGE
python -B examples/sdk/replay-adoption-bundle.py --live-package-c
```

La CI de lectura nativa compila el cliente C independiente con el paquete instalado en otra ubicación de Windows, Linux y macOS. Ejecuta los mismos cinco casos de recursos externos y dos controles en cada entorno. La matriz compara las identidades SHA-256 de los archivos de prueba y registra la revisión de la ABI, la plataforma, la arquitectura y la identidad del cliente en cada ejecución.

Para comprobar el paso de la recuperación del recurso a la revisión de edición, ejecuta la prueba de referencia de Python desde la raíz del repositorio y pásale el consumidor instalado.

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C
```

La prueba crea una copia temporal del paquete de la partitura de demostración con un preset obligatorio. Si falta el preset o su contenido difiere, deben coincidir el código de diagnóstico, el objetivo, el puntero y la causa. Verificar el preset habilita la lectura y deja la edición pendiente de la revisión de dependencias. El host conserva los bytes del archivo y evita generar solicitudes a Tools o entradas de deshacer. La matriz de lectores nativos compara los resultados en los tres sistemas operativos.

Si se proporciona el ejecutable de referencia de JavaScript, la prueba nativa combinada también abre el OSTFP original en JavaScript, repite las comprobaciones de recursos obligatorios y compara el WAV guardado byte por byte con la exportación de Python. Los informes existentes de versión 1 que carecen del par de versiones declaradas conservan las comprobaciones de identidad y decisiones. Si el informe registra el par, debe coincidir.

Usa el mismo comando con el material de entrega exportado y el SHA-256 revisado de su informe para verificar la preescucha conservada tras recuperar el preset. El consumidor de C y el host Python comparan los resultados de un preset ausente, no coincidente y verificado para el mismo archivo. La preescucha debe rechazarse si faltan recursos. Tras verificar, el WAV seleccionado debe coincidir con su suma revisada. Un recibo obsoleto debe conservar un WAV existente. La reproducción en JavaScript verifica el mismo material de forma independiente.

```sh
python -B examples/sdk/tools-editing/check_native_asset_edit_recovery.py PATH_TO_CHECK_OSTFP_PACKAGE_C --retained-handoff HANDOFF_DIR --handoff-report-sha256 REPORT_SHA256
node examples/sdk/check-ostfp-handoff.mjs HANDOFF_DIR
```

Para exportar tras la recuperación, indica el SHA-256 exacto del archivo obtenido en la evaluación anterior. El receptor lo comprueba antes de abrir cualquier recurso indicado por el anfitrión. Un ZIP modificado o la retirada de un preset obligatorio bloquea la exportación y conserva el WAV anterior.

```sh
python -B examples/sdk/ostfp_handoff_preview.py SONG.ostfp RECEIPT.json NEW.wav --channel source --start-tick 0 --duration-ticks 960 --receipt-sha256 RECEIPT_SHA256 --expected-archive-sha256 ARCHIVE_SHA256 --external-preset PRESET.bin
```

Con los ejemplos de reproducción portable, la matriz nativa comprueba un proyecto con automatización lineal al proporcionar, retirar y volver a proporcionar el mismo preset. Tras verificar el recurso, Package C permite continuar con las comprobaciones de cada operación. Los anfitriones de script verifican el procesamiento offline y comparan byte a byte el WAV de 30 000 fotogramas exportado tras la recuperación con el original.

Para un cambio revisado de velocidad de nota, genera una vista previa de la salida Core exacta y conserva su identidad junto con la del archivo original. Cuando el host apruebe el alcance y la vista previa, pasa los datos externos autorizados y la identidad del Score revisado al escritor de la edición.

```ts
const staged = await writeOstfpNoteVelocities(archive, archiveIdentity, limits, target, selection, changes, {
  candidate: true, externalAssets: assets, reviewedScore,
});
```

```python
staged = write_ostfp_note_velocities(
    archive, archive_identity, limits, track_id=track_id, clip_id=clip_id, selected_note_ids=selection,
    changes=changes, candidate=True, external_assets=assets, reviewed_score=reviewed_score,
)
```

Para esta operación, la aplicación debe proporcionar todos los recursos externos declarados. El escritor comprueba el archivo, los recursos y el Score resultante, y devuelve los bytes preparados para la transacción de guardado del host. Se conservan las referencias externas y los bytes de los miembros intactos. Se actualizan las referencias de Production que solo contienen enrutamiento y se rechazan los campos opacos del Manifest o los documentos asociados que requieren otra revisión. Sigue vigente la revisión previa a la propuesta del host de referencia.

Los dos hosts de referencia ofrecen una transacción en dos pasos. Configura el modo preview en el primer archivo de selección. El host registra la partitura de previsualización y su SHA-256 sin escribir un punto de control. Tras revisar la partitura, reutiliza la selección en modo preview-apply y proporciona el hash aprobado y el archivo de propuesta. Usa directorios de salida existentes y separados para los dos comandos.

```sh
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
python examples/sdk/tools-editing/host.py --sqlite SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

```sh
node examples/sdk/tools-editing/host.mjs SONG.ostfp PREVIEW.json PREVIEW_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies
node examples/sdk/tools-editing/host.mjs SONG.ostfp APPLY.json APPLY_OUTPUT --project-sha256 ARCHIVE_HASH --external-asset required-preset=FILE --review-external-dependencies --reviewed-score-sha256 SCORE_HASH --reviewed-proposal PREVIEW_OUTPUT/proposal.json
```

El comando de aplicación usa la propuesta guardada y comprueba que la partitura resultante coincida con el hash aprobado. El host Python protege Guardar y Deshacer mediante la revisión de SQLite. El host JavaScript verifica los bytes exactos del archivo de trabajo bajo el bloqueo de su archivo temporal antes de reemplazarlo. Usa un único protocolo de escritura para ese archivo y la transacción de revisión de la DAW para integrar su proyecto. La prueba de aceptación intercambia propuestas entre los hosts, compara los bytes de los OSTFP guardados, vuelve a abrir la partitura y ejecuta Deshacer. Si cambia la previsualización o hay un guardado concurrente, se conserva el estado más reciente. [Prueba de aceptación](../../../../examples/sdk/tools-editing/test_preflight_project_edit.py)

Una prueba en una DAW de Windows x64 utilizó la salida recuperada del host Python para aplicar la velocidad aprobada a una toma MIDI nativa. La vista previa dejó la toma intacta. Al aplicar el cambio se modificó la velocidad de la nota seleccionada y se conservaron las demás. Los bytes MIDI coincidieron al volver a abrir el proyecto editado. El comando de deshacer nativo restauró los bytes originales y el proyecto restaurado también coincidió al volver a abrirlo. La prueba rechazó un intento obsoleto de deshacer tras una edición concurrente. La transacción OSTFP en SQLite y la edición MIDI nativa se verificaron de forma independiente a través de un puente local.

Para verificar la distribución candidata, ejecute el paquete extraído en Linux indicando el ZIP original y el archivo `verification.json`. El comando compara el ZIP exacto con los archivos extraídos y vincula la repetición con los resúmenes criptográficos de los paquetes npm y Python candidatos. Rechaza un paquete instalado que tiene la misma versión pero bytes distintos.

```sh
python -B examples/sdk/replay-adoption-bundle.py --bind-distribution ACCEPTANCE_ZIP VERIFICATION_JSON > bundle-replay.json
```

Append `--adoption-bundle ACCEPTANCE_ZIP bundle-replay.json` después de los argumentos de edición de `verify_sdk_distribution_matrix.mjs` para conservar el resultado vinculado junto con la repetición de la edición. Esta verificación opcional exige las dos comparaciones de saltos de transporte guardadas y la repetición habitual de capacidades, DSP sin conexión y transacciones Tools conservadas. La compilación de la edición comprueba que el ZIP fuente contiene los scripts de repetición, el empaquetador y sus entradas.

<a id="replay-a-detached-portable-dsp-installation"></a>
###### Repite las pruebas con una instalación independiente de Portable DSP

El ZIP contiene la instalación para la plataforma, la cabecera C, los metadatos CMake, un ejemplo de aplicación y los mismos grafos usados en las pruebas del SDK. La verificación carga la biblioteca, comprueba la ABI y los símbolos exportados, y compara PCM de ganancia, filtro, retardo y cadena lateral a 44,1 y 48 kHz. El consumidor CMake también puede compilar casos que rechazan versiones de ABI antiguas o nuevas, una capacidad o exportación ausente y un identificador de capacidad duplicado. Estas pruebas cubren el procesamiento sin conexión y las verificaciones previas a la carga.

```sh
# Run from the extracted Portable DSP acceptance ZIP.
python -B examples/sdk/replay-portable-dsp-acceptance.py
# Build the ZIP from an installed prefix, from the repository.
python -B tools/package_portable_dsp_acceptance.py INSTALL_PREFIX INSTALLED_LIBRARY Portable-DSP-C-ABI-Acceptance.zip
# Replay the ZIP from a fresh extraction, including both CMake consumer checks.
python -B tools/verify_portable_dsp_acceptance.py Portable-DSP-C-ABI-Acceptance.zip
```

El paquete de conformidad independiente de la ABI de C incluye la prueba temporal del compresor. Con la biblioteca compartida instalada, verifica la salida estéreo a 44,1, 48 y 96 kHz. El anfitrión convierte el ataque de 10 ms y la liberación de 20 ms en fotogramas enteros para cada frecuencia y cambia la curva a los 20 ms. En cada frecuencia, un bloque y los bloques desiguales deben producir los mismos bytes Float32. Una envolvente analítica comprueba cada fotograma. Es una prueba sin conexión de la ABI de C preparada.

```sh
python -B consumer/test_portable_dsp_compressor.py INSTALLED_LIBRARY
```

La vista previa CLAP de cadena lateral tiene ataque cero y liberación de 50 ms. El anfitrión de referencia cambia el umbral a los 20 ms y silencia la entrada de detección a los 30 ms. A 44,1, 48 y 96 kHz compara una llamada con llamadas de tamaños desiguales y verifica cada fotograma estéreo frente a una envolvente analítica. Un comando separado de depuración de Windows mide el uso de memoria dinámica y la E/S dentro de la llamada, con controles positivos.

```sh
python -B examples/sdk/tools-editing/check_clap_sidechain_timing.py CLAP_HOST SIDECHAIN_MODULE
CLAP_HOST SIDECHAIN_MODULE --sidechain-process-check 48000 256
```

Para reproducir la prueba en un anfitrión independiente, importa a 48 kHz los WAV generados de programa estéreo y detector mono desde el fotograma cero del proyecto. Envía el detector solo a la entrada de cadena lateral. Ajusta la relación a 3:1 y un escalón de umbral de -12 a -24 dBFS en el fotograma 10560. Define OSTF_CLAP_NOTE_TRACE_DIR y habilita OSTF_CLAP_CALLBACK_TIMING, OSTF_CLAP_CALLBACK_PCM y OSTF_CLAP_PARAMETER_TRACE. Reproduce hasta el fotograma 14400, reabre la sesión guardada en otro proceso y vuelve a capturar. El verificador lee el transporte y el evento, y compara el PCM Float32 con la liberación analítica después del silencio del detector en el fotograma 11040.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_DIRECTORY
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json
```

Usa --rate 44100 o --rate 96000 al preparar y verificar la prueba a otra frecuencia. Conserva los tiempos en segundos. Se comparan los 150 a 300 ms, el umbral cambia a los 220 ms y el detector queda en silencio a los 230 ms. Para un render sin conexión desde el fotograma cero, pasa el WAV estéreo Float32 con --rendered-wav para comparar el intervalo byte a byte con el PCM de la llamada. La herramienta comprueba la frecuencia medida y rechaza una traza a otra frecuencia.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare FIXTURE_44100 --rate 44100
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 44100 --trace RENDER_TRACE.json --reopened REOPENED_RENDER_TRACE.json --rendered-wav RENDER.wav
```

Usa --peer-trace para comparar otro receptor a la misma frecuencia observada. Los valores de umbral entregados a CLAP deben expresarse en dBFS. Si el anfitrión usa controles normalizados, verifica el valor convertido que recibe el complemento. A 96 kHz, los renderizados sin conexión de los dos anfitriones usaron bloques de 144 y 1024 fotogramas y entregaron el escalón en el fotograma 21120. Los intervalos estéreo de 14 400 fotogramas coincidieron byte a byte. Una reproducción separada con dispositivo silencioso en el segundo anfitrión usó bloques de 512 fotogramas y produjo el mismo PCM.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --rate 96000 --trace FIRST_HOST.json --reopened REOPENED_TRACE.json --peer-trace SECOND_HOST.json
```

Usa --cycles 8 con --rate 48000 para probar ocho segundos de reproducción continua. Repite el cambio de umbral a los 220 ms de cada segundo y restaura -12 dBFS al inicio del siguiente. El detector generado queda en silencio a los 230 ms de cada segundo. Compara el intervalo de llamadas completo desde el fotograma cero, incluida la liberación y el ataque siguiente. El informe enumera los desplazamientos de los eventos, la duración máxima medida y cuántas llamadas superaron el período de su bloque.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --prepare SUSTAINED_FIXTURE --rate 48000 --cycles 8
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace FIRST_TRACE.json --reopened REOPENED_TRACE.json --rate 48000 --cycles 8
```

Proporciona con --wait-samples el JSON de cadenas de espera de Windows, capturado de forma independiente en la misma ejecución. El verificador usa las mismas llamadas seleccionadas para el PCM, contrasta el proceso y la frecuencia QPC y atribuye solo las muestras totalmente comprendidas en una llamada del hilo registrado. Si el PCM alcanza el límite de captura después de detener la reproducción, aún se puede comprobar el intervalo completo de reproducción. Un hueco o una llamada de reproducción incompleta provoca el rechazo.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --wait-samples WINDOWS_WAIT_SAMPLES.json
```

Para verificar la misma reproducción con eventos, pasa mediante --kernel-events las esperas del planificador y las lecturas de archivo normalizadas del núcleo de Windows. El verificador exige ambos controles positivos, cobertura completa de todos los hilos de las llamadas seleccionadas y cero eventos perdidos. Devuelve los fotogramas del proyecto afectados y el SHA-256 de los eventos de entrada. La ejecución general en tiempo real requiere una verificación adicional.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --kernel-events NORMALIZED_KERNEL.json
```

Para una nueva captura, pasa mediante --raw-kernel el JSON emitido por record_windows_kernel_playback.py. El verificador selecciona los intervalos usando el proceso y los límites de la captura y los hilos de las llamadas y de los controles. Usa --observe-thread para incluir un hilo de fondo confirmado del mismo proceso. El resultado conserva el hash de la entrada bruta. Para iniciar una captura del núcleo se requiere una cuenta de Windows autorizada para recopilar eventos del sistema mediante WPR.

```sh
python -B examples/sdk/check-clap-sidechain-automation-capture.py --trace TRACE_WITH_QPC.json --cycles 8 --raw-kernel RAW_KERNEL.json
```

En dos ejecuciones con dispositivo silencioso en Windows x64, las 750 llamadas de cada ejecución duraron menos que sus períodos de bloque y los 384 000 fotogramas PCM estéreo coincidieron después de reabrir. La CRT de depuración observó cero asignaciones y liberaciones en el hilo de la llamada. El proceso anfitrión registró 19 y 45 operaciones de E/S de otro tipo durante los intervalos medidos. Estos contadores abarcan todo el proceso. La atribución a un hilo y el bloqueo requieren mediciones separadas.

Repite las mediciones de 96 kHz desde el ZIP de capturas. Contiene cinco registros de las llamadas de audio y cuatro mezclas Float32. El comando comprueba el resumen del archivo obtenido por separado, las posiciones de los eventos y las ventanas PCM exactas. El registro identifica las compilaciones originales de los anfitriones, el complemento y los proyectos. La repetición usa las observaciones incluidas en el ZIP.

```sh
python -B examples/sdk/replay-clap-sidechain-automation-bundle.py examples/sdk/fixtures/clap-sidechain-automation-captures.zip --expected-sha256 973a44bc2821b0f0e0c1afb248221f06721d2b6db5fc56976a987314b44a995f
```

[ZIP de capturas](../../../../examples/sdk/fixtures/clap-sidechain-automation-captures.zip)

El anfitrión independiente de Windows entregó el escalón en el desplazamiento 48 de un bloque de 144 fotogramas, antes y después de reabrir la sesión. Los 7200 fotogramas estéreo comparados coincidieron byte a byte. Tras reabrir, no se observaron asignaciones ni liberaciones de la CRT de depuración en el hilo de audio, ni operaciones de E/S del proceso en los intervalos DSP medidos. La adquisición de trazas, las esperas del núcleo y las reproducciones más largas requieren pruebas adicionales.

El flujo de distribución del SDK genera y comprueba este ZIP por separado en Linux, macOS y Windows. Cada tarea que termina correctamente sube el ZIP y registra su SHA-256, el inventario verificado del entorno de ejecución y los resultados de CTest. El registro abarca la instalación reubicada de la ABI de C, el PCM sin conexión y los casos de rechazo. Las pruebas en hosts de tiempo real se registran por separado.

La comparación requiere recibos de los tres sistemas operativos para la misma revisión. Verifica que los archivos coincidan con los recibos de reproducción y que concuerden el hash de los datos de prueba, los símbolos C públicos, los identificadores de capacidad, la revisión ABI, el PCM sin conexión y los rechazos. Cada plataforma conserva la arquitectura y el hash de su biblioteca.

Otro anfitrión de referencia en Windows prueba cambios densos de ganancia con una CRT de depuración compartida. A 48 kHz verificó 30 000 muestras por canal para cada tamaño de bloque, 256 y 480. Los controles detectaron actividad de asignación y lectura. En las ventanas medidas, las asignaciones y liberaciones de la CRT de depuración y los incrementos de E/S del proceso fueron cero.

```sh
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 256
portable_dsp_clap_test portable_dsp_gain_clap.clap --gain-dense-process-check 48000 480
```

<a id="export-a-retained-window-placed-later-in-the-score"></a>
#### Exportar un tramo conservado situado más adelante en la partitura

El ejemplo con desplazamiento coloca la alternativa en el Source Tick 240 y conserva el cambio de tempo en el Tick 480. Los archivos de entrada y de audio conservado tienen desplazamientos iniciales distintos y distintos de cero. El receptor lee los tramos guardados antes de renderizar y compara la captura con el tramo conservado. La exportación completa mantiene los bytes WAV originales. Un recorte escribe un nuevo WAV PCM16 con las muestras seleccionadas y conserva el miembro del OSTFP.

```sh
python examples/sdk/ostfp_handoff_preview.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/handoff-replay/offset.wav --channel source --start-tick 240 --duration-ticks 960 --check-portable-render > artifacts/handoff-replay/offset.json
node examples/sdk/check-ostfp-handoff.mjs artifacts/handoff-replay artifacts/handoff-replay/offset.wav artifacts/handoff-replay/offset.json artifacts/handoff-replay/portable-offset-replay.ostfp
```

<a id="check-the-retained-waveform-with-an-independent-windows-media-reader"></a>
#### Comprobar el WAV conservado con un lector multimedia independiente de Windows

El verificador opcional de Windows abre el WAV exportado mediante Media Foundation Source Reader. Requiere PCM16 mono nativo a 48 kHz, desactiva los conversores de formato y recupera el PCM desde el instante cero hasta el final del flujo. La prueba coteja el WAV con su alternativa vinculada al OSTFP, compara los bytes del lector del sistema y registra los límites Tick, el intervalo de tramas del WAV y el intervalo del grafo alineado con la latencia. Mide la lectura de archivos fuera de línea sin abrir un dispositivo de audio. [Lector de origen de Media Foundation](https://learn.microsoft.com/en-us/windows/win32/medfound/processing-media-data-with-the-source-reader)

```bat
cl /nologo /std:c++17 /EHsc /W4 /WX /O2 examples\sdk\windows-media-foundation-wav.cpp /Foartifacts\media-reader.obj /Feartifacts\media-reader.exe mfplat.lib mfreadwrite.lib mfuuid.lib ole32.lib
python examples/sdk/check-retained-wav-native-reader.py artifacts/media-reader.exe artifacts/handoff-replay/portable-tempo-replay.ostfp artifacts/handoff-replay/portable-tempo-replay-report.json artifacts/handoff-replay/tempo.wav artifacts/tempo-media-observation
```

Para un comprobante adjunto obligatorio, indique --expected-archive-sha256 y --receipt-sha256 al verificar el lector nativo. El anfitrión de referencia comprueba el documento adjunto y el audio previsto antes de entregar el WAV verificado al decodificador nativo. La observación registra la identidad del documento revisado. El informe de exportación DAWproject debe identificar el mismo documento aunque coincida el PCM.

Si todas las regiones de audio guardadas de Production de un render conservado están silenciadas, no hay candidato de preescucha, incluso si pertenecen a un Comp inactivo. Un Comp activo sin silencio puede seguir siendo candidato y requerir verificaciones adicionales. Package C, Python y JavaScript coincidieron en los casos probados. El lector de la edición sigue comprobando la selección completa del grupo de tomas.

El informe de apertura de Package C ABI 1 puede incluir retainedAudioCandidates cuando el lector de alcance limitado identifica todas las alternativas de los documentos Production Session y Portable DSP verificados. Las entradas identifican la alternativa, el dispositivo, el grafo, el recurso de audio vinculado y las regiones guardadas. Los identificadores de regiones guardadas incluyen la salida materializada del Comp activo guardado si la pertenencia al grupo de tomas y el estado de silencio son coherentes. El campo puede faltar si la pertenencia queda sin resolver o el perfil es desconocido. Los tiempos de los segmentos del Comp y las selecciones por Visit requieren comprobaciones del lector de la edición. El estado de la operación indica si se puede realizar la preescucha.

La comprobación de apertura puede explicar por qué la pertenencia guardada al grupo de tomas impide mostrar candidatos conservados. Una referencia duplicada devuelve conflicting-region y una región ausente devuelve missing-region. Un Comp activo guardado ausente devuelve missing-active-comp. Un canal que no puede alojar el grupo devuelve invalid-take-group-channel. El hallazgo identifica el miembro Production verificado, el JSON Pointer de la referencia y el ID de la región o del grupo de tomas. La lectura completa y el renderizado conservan sus propias comprobaciones.

Una referencia de región duplicada, una región en otro canal o un indicador de silencio incompatible con la selección guardada devuelve conflicting-region. El diagnóstico señala la referencia o el indicador de silencio de la región.

Si el campo mute de una región de un render conservado falta o no es booleano, C, Python y JavaScript devuelven SDK.INVALID_MANIFEST para el mismo miembro Production, campo e ID de región. La lectura de la edición, la edición, la preescucha y el renderizado se bloquean. La vista general de la partitura verificada y el archivo original siguen disponibles.

En Windows, el host de referencia en Python prepara el OSTFP nuevo en el volumen de destino y lo publica mediante un cambio de nombre que rechaza un archivo existente. El ejemplo JavaScript puede usar el lector Python seleccionado explícitamente para guardar un WAV del mismo modo. Ambos funcionan en exFAT. JavaScript usa un enlace duro si se ejecuta sin lector Python.

<a id="hand-the-retained-region-to-a-dawproject-timeline"></a>
#### Transferir la región conservada a una línea de tiempo DAWproject

En una prueba independiente en Windows x64, Transit 0.7.6 abrió directamente esta exportación con audio nulo. El clip pasó de los fotogramas [12000, 42000) a [0, 30000). Deshacer restauró su posición y un nuevo proceso reabrió el proyecto guardado. A 48 kHz, el audio mono guardado coincidió exactamente con el PCM de referencia. La exportación estéreo difirió como máximo en 1,12e-8 por canal tras aplicar la ganancia esperada de -3 dB.

La exportación actual con comprobante obligatorio se comparó con el DAWproject de dos capturas archivadas de anfitriones receptores en Windows. El WAV, la disposición y el enrutamiento coincidieron al excluir únicamente el atributo de versión de Application. La repetición de las capturas originales confirmó los fotogramas 12000 a 42000 a 48 kHz.

Para un OSTFP con comprobante de referencia obligatorio, pasa --expected-archive-sha256 y --receipt-sha256 a la vista previa y la exportación DAWproject. La revisión identifica el documento conservado en el OSTFP de origen. El DAWproject conserva el mismo audio e intervalo absoluto de fotogramas.

El ejemplo escribe un único clip de audio conservado y verificado en un ZIP DAWproject. Sitúa el clip en segundos, en la trama exacta derivada de Source Tick, e incorpora el WAV PCM16 verificado. El OSTFP original se conserva por separado. El informe enumera la ruta de origen silenciada, los dispositivos y preajustes nativos, y la partitura y el mapa de tempo omitidos. El clip conserva su posición de audio absoluta durante el cambio de tempo.

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-replay.ostfp artifacts/handoff-replay/portable-offset-replay-report.json artifacts/retained-offset.dawproject
```

El caso con desplazamiento y preset obligatorio utiliza la misma posición temporal. Proporciona el preset autorizado y el hash del informe de confianza. Si faltan los bytes del preset o no coinciden, se detiene la exportación. El informe identifica el preset comprobado y el DAWproject contiene el clip conservado y su WAV. Una segunda exportación a la misma ruta conserva el archivo existente.

La prueba de ganancia lineal con preset obligatorio usa las mismas comprobaciones de exportación y recepción. El exportador verifica el PCM tras aplicar la automatización guardada y registra el ID del carril incorporado al audio y la omisión de la automatización editable. Conserva el OSTFP para recuperar el carril original y la referencia al preset. El lector nativo y el verificador de recepción comprueban ambos identificadores.

Revisa la conversión antes de guardarla. La vista previa identifica el clip de destino, su audio, las propiedades conservadas en el OSTFP y la automatización incorporada al render. Cada pérdida incluye una ruta de miembro y un JSON Pointer. Indica el hash de la revisión al exportar para rechazar cambios en las entradas o en la salida revisadas. Guarda la vista previa como conversion-review.json para verificarla junto con las evidencias de recepción.

```sh
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json --external-preset PRESET --preview > conversion-review.json
python examples/sdk/export-retained-dawproject.py SOURCE.ostfp RECEIPT.json OUTPUT.dawproject --external-preset PRESET --review-sha256 REVIEW_SHA256
```

```sh
python examples/sdk/export-retained-dawproject.py artifacts/handoff-replay/portable-offset-required-preset.ostfp artifacts/handoff-replay/portable-offset-required-preset-report.json artifacts/required-offset.dawproject --external-preset artifacts/handoff-replay/external-preset.bin --receipt-sha256 EXPECTED_RECEIPT_SHA256
```

Para probar el DAW receptor, suministra también el preset obligatorio a la verificación con el lector WAV nativo. Pasa el informe de exportación de DAWproject al verificador de recepción. Este compara las identidades del OSTFP de origen, el comprobante de transferencia, el WAV, el PCM y el preset. Así, un OSTFP distinto con el mismo audio no puede aportar la observación de origen para esa captura.

```sh
python examples/sdk/check-retained-wav-native-reader.py READER REQUIRED_OSTFP HANDOFF_RECEIPT WAV SOURCE_OBSERVATION_DIR --external-preset PRESET
python examples/sdk/check-retained-dawproject-capture.py DAWPROJECT TIMELINE_JSON SOURCE_OBSERVATION_DIR/report.json SAVED_PROJECT EXPORT_WAV --export-start-frame 0 --host-build HOST --receiving-timeline RECEIVING_TIMELINE --handoff-report DAWPROJECT_EXPORT_REPORT --float-render-gain-db -3 --float-render-channel left
```

Para repetir sin conexión la prueba de importación directa, reúne las evidencias locales con los nombres indicados. El lector de origen describe el WAV antes de la importación. La línea de tiempo receptora registra la importación, el desplazamiento, la acción de deshacer y la reapertura. El medio guardado es el archivo mono Float32 copiado por el anfitrión. El WAV tras reabrir es la mezcla estéreo Float32 desde el fotograma cero con una ganancia declarada de −3 dB por canal. El verificador regenera el DAWproject y contrasta las observaciones guardadas sin iniciar un anfitrión.

Para una configuración de grabación diferente, proporciona un perfil de audio. La lista recoge la ganancia esperada de cada canal Float32 antes de comparar. Para exigir una coincidencia exacta del PCM mono, utiliza una lista vacía con una mezcla PCM16. El hash original del DAWproject identifica el archivo que se abrió incluso si la repetición normaliza una referencia de pista antigua.

```json
{"mediaEncoding":"pcm16","mixdownEncoding":"float32","gainsDb":[-3]}
```

```text
source.ostfp              preset.bin
receipt.json              handoff.dawproject
export.json               project-timeline.json
source-reader.json        receiving-timeline.json
saved.project             saved-media.wav
reopened.wav              audio-profile.json (optional)
```

```sh
python examples/sdk/check-retained-dawproject-evidence.py EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence EVIDENCE
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

Para verificar la evidencia de recepción desde un OSTFP revisado, especifique los valores previamente comprobados con --expected-archive-sha256 y --receipt-sha256. El verificador regenera el DAWproject desde el original y coteja el audio guardado, las observaciones de Deshacer y reapertura y la mezcla. En esta modalidad source-reader.json es opcional. El informe indica que la comprobación se basa en el OSTFP revisado y el comprobante.

Para incluir evidencias de recepción revisadas en una matriz de adopción, use --retained-dawproject-review ARCHIVE_SHA256 RECEIPT_SHA256 junto con --retained-dawproject-evidence. La matriz guarda ambos resúmenes con el resultado y los vuelve a usar en --verify. Las evidencias existentes que contienen una observación del lector nativo se pueden registrar y verificar con el comando anterior.

Para comparar dos anfitriones, proporciona una segunda captura de recepción. Ambas deben identificar el mismo OSTFP, comprobante, WAV incrustado y arreglo normalizado. El resultado conserva el hash exacto del DAWproject que abrió cada anfitrión, incluso si uno usó la referencia de pista antigua. Guarda cualquier rechazo de esa disposición junto a la captura correcta.

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --retained-dawproject-evidence PRIMARY --retained-dawproject-peer PEER
python examples/sdk/check-sdk-adoption.py MATRIX --verify
```

El informe de exportación registra el SHA-256 y el tamaño en bytes de la partitura, el documento de producción, el grafo DSP, la entrada original, los ajustes del efecto y el WAV conservado. La verificación reconstruye esas identidades a partir del OSTFP original y su comprobante, y comprueba el proyecto guardado y el PCM capturado. Con solo el informe del lector nativo queda pendiente cotejar los elementos del renderizado con el original. La repetición usa la versión del exportador registrada en el DAWproject archivado.

Usa el vínculo guardado para volver a comprobar en otro proceso las pruebas del proyecto receptor. Indica los SHA-256 del archivo y del comprobante que revisaste por separado. El vínculo identifica el guardado nativo exacto, el audio conservado, la mezcla y el origen. Consérvalo junto al proyecto. Revisa cada guardado nativo distinto.

```sh
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding BINDING.json
python examples/sdk/check-retained-dawproject-evidence.py PRIMARY --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --reopen-binding BINDING.json
```

Al sustituir un guardado nativo, indica el directorio de captura y el vínculo anteriores junto con la nueva captura. El receptor comprueba ambos proyectos guardados y el vínculo anterior. Deben coincidir el origen, los elementos del renderizado conservado, la frecuencia de muestreo y el intervalo de fotogramas del clip. Cada mezcla guardada se comprueba según su propio perfil de audio, por lo que los bytes del archivo nativo y los de la mezcla pueden diferir.

```sh
python examples/sdk/check-retained-dawproject-evidence.py NEW --expected-archive-sha256 ARCHIVE_SHA --receipt-sha256 RECEIPT_SHA --save-binding NEW-BINDING.json --previous-save PRIMARY BINDING.json
```

Para editar y volver a guardar en el DAW, registra el clip conservado al abrir el proyecto anterior, después de editarlo y al reabrir el nuevo guardado. Indica native-resave en inputMode de la cronología de recepción e incluye en previousSavedHostProjectSha256 el hash del guardado nativo anterior. Registra las etapas open, edit y reopen en ese orden. Proporciona la evidencia y el vínculo anteriores con el mismo comando de sustitución. El receptor verifica el guardado anterior antes de escribir un vínculo nuevo.

Si un nuevo guardado nativo desplaza el clip conservado, HANDOFF_CLIP_RANGE_CHANGED identifica la etapa y el campo del intervalo de fotogramas. Si el intervalo declarado coincide pero la mezcla reabierta difiere, HANDOFF_RENDER_CHANGED indica el primer fotograma distinto de la cronología. Conserva el vínculo anterior, restaura con Deshacer la posición aprobada y vuelve a guardar y abrir. Proporciona otra vez el vínculo anterior para verificar el nuevo guardado y el audio comparado.

Si el DAW recibe el WAV extraído, indica audio-media en inputMode y anota en inputWaveSha256 el SHA-256 del WAV importado. Registra las etapas import, place, undo, redo y reopen en ese orden. La verificación coteja el WAV importado con el miembro exacto de DAWproject antes de comprobar la posición y la mezcla. Usa el vínculo inicial verificado para ediciones y futuros guardados nativos.

Ejecuta la prueba de aceptación con el SDK de Python instalado y la versión base del repositorio preparada. La prueba crea los datos del proyecto receptor en un directorio temporal. Usa el OSTFP y el PCM originales para comprobar un preajuste obligatorio ausente o incorrecto, la recuperación, el desplazamiento del clip, Deshacer y la reapertura de un vínculo nuevo. Los datos del receptor son ejemplos preparados para la prueba. La validación previa del SDK, el DSP y las comparaciones se ejecutan de verdad.

```sh
python tools/bootstrap_baseline.py
python -B examples/sdk/test_ostfp_handoff_preview.py RetainedPreviewTests.test_retained_binding_replay_recovers_required_preset_and_undo
```

El exportador coloca la referencia a la pista retenida en el nodo Lanes del arreglo y anida dentro la lista de clips. Las comprobaciones de esquema y navegador también leen archivos anteriores con la referencia en Clips. El WAV integrado y el intervalo absoluto del clip son iguales en las dos estructuras.

Si un receptor omite un clip de un intercambio anterior con una sola región, el ejemplo mueve la referencia de pista de Clips a su elemento contenedor Lanes. Primero coteja la entrada con la línea de tiempo guardada y la observación del audio OSTFP. Después escribe un archivo aparte. Conserva el WAV incrustado, los metadatos y la posición del clip. Si el diseño ya es el actual, copia el archivo byte a byte. El DAW receptor de Windows abrió el diseño actualizado, restauró la posición con Deshacer y reprodujo la forma de onda verificada tras guardar y reabrir. Su importador directo eligió 48 kHz aun cuando la sesión anterior usaba 44,1 kHz.

```sh
python examples/sdk/upgrade-retained-dawproject.py LEGACY.dawproject REOPENED.json NATIVE_READER.json UPGRADED.dawproject
```

Vuelva a abrir el archivo con el verificador del ejemplo y los esquemas Project y MetaData oficiales. Se comprueban los límites del clip, la única ruta conservada hacia el master y la identidad del WAV incluido. La importación y reproducción en un DAW compatible requieren una captura aparte. [Formato y esquemas DAWproject](https://github.com/bitwig/dawproject#format-specification)

```powershell
./examples/sdk/check-retained-dawproject.ps1 -Project artifacts/retained-offset.dawproject -ProjectSchema Project.xsd -MetadataSchema MetaData.xsd -ReferenceWave artifacts/handoff-replay/offset.wav -FirstFrame 12000 -EndFrame 42000
```

<a id="render-the-saved-dawproject-clip-in-a-browser"></a>
#### Renderizar el clip guardado de DAWproject en un navegador

La comprobación opcional con Chromium sin interfaz reabre el XML de DAWproject y su WAV. Web Audio decodifica el medio y lo programa por la ruta conservada a la hora del clip. Compara cada muestra tras redondear a PCM16 y comprueba el silencio antes y después. Registra la diferencia Float32 máxima antes de cuantizar. El servidor local solo escucha en la interfaz de bucle local. [Renderizado Web Audio fuera de línea](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/startRendering)

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio
```

La frecuencia de salida opcional permite probar el remuestreo en el navegador receptor. Antes de iniciar el receptor, se comprueban el WAV original de 48 kHz y el hash de su PCM. El ejemplo exige que el inicio coincida con un fotograma entero de salida y redondea el final hacia abajo para incluir solo fotogramas completos. Compara el búfer Float32 remuestreado con el clip colocado y comprueba que haya silencio antes y después. En Windows, Chromium asignó los fotogramas de origen 12000 a 42000 a los de salida 11025 a 38587 a 44,1 kHz. El final se adelantó medio fotograma de salida. Esta es una política de recepción sin conexión. El archivo guardado y su WAV mantienen la frecuencia de origen.

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE artifacts/retained-offset.dawproject artifacts/offset-media-observation/report.json artifacts/offset-web-audio-44100 --output-rate 44100
```

Para comparar otra ruta de recepción, ejecuta el ejemplo de Web Audio con --pcm16-window. Renderiza dos segundos desde el fotograma cero y escribe mixdown.wav y clip.wav en PCM16, con redondeo al más cercano y al par en empates. Con --output-rate 44100, compara con el punto de control original mediante --end-rounding down. En Windows x64 se observó que [12000,42000) a 48 kHz pasó a [11025,38587) sin cola. En el DAW se observó [11025,38588) con 41 fotogramas de cola. Cada comparación verifica la reproducción contra el audio convertido por su receptor.

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json WEB_CAPTURE --output-rate 44100 --pcm16-window
python examples/sdk/check-retained-host-pcm-window.py WINDOW.json WEB_CAPTURE/mixdown.wav --expected-checkpoint-sha256 CHECKPOINT_SHA256 --converted-media WEB_CAPTURE/clip.wav --expected-converted-sha256 CLIP_SHA256 --end-rounding down
```

Para verificar un DAWproject guardado en otro equipo, proporciona los SHA-256 de confianza del proyecto, el informe PCM y el punto de control. El receptor verifica el proyecto antes de abrirlo y compara el PCM sin conexión con la ventana revisada del mismo OSTFP. El resultado se registra en reviewedWindow.

Antes de iniciar el navegador, el receptor comprueba las huellas del informe y del punto de control, la identidad del OSTFP original, la frecuencia de muestreo y los límites del clip. Si hay una discrepancia, devuelve un diagnóstico con el campo afectado y deja sin crear la carpeta de captura. Al comparar el PCM renderizado vuelve a comprobar el informe.

```sh
python examples/sdk/check-retained-dawproject-web-audio.py CHROMIUM_EXECUTABLE PROJECT.dawproject SOURCE_OBSERVATION.json VERIFIED_CAPTURE --output-rate 44100 --pcm16-window --reviewed-window WINDOW.json --expected-project-sha256 PROJECT_SHA256 --expected-window-report-sha256 WINDOW_SHA256 --expected-checkpoint-sha256 CHECKPOINT_SHA256
```

El ejemplo comprueba el OSTFP original y los archivos indicados antes de guardar un OSTFP nuevo. Conserva cada miembro ZIP byte por byte y mantiene las referencias externas en el manifiesto. Envía al host receptor el nuevo opening.originalIdentity.sha256 para una nueva revisión. El receptor aporta sus archivos locales autorizados y repite la comprobación. Un preset incorrecto o un destino ocupado dejan intactos el original y los datos guardados.

```sh
python examples/sdk/repack-reviewed-ostfp.py SOURCE.ostfp SAVED.ostfp --expected-archive-sha256 SOURCE_SHA256 --external-asset required-preset PRESET.bin
```

Añade --native-reader PACKAGE_C_CONSUMER para verificar los mismos bytes guardados y los archivos autorizados con el consumidor de referencia de Package C. El informe muestra la decisión nativa y la de la edición. Si el consumidor nativo exige verificar documentos complementarios, el guardado requiere que el lector de scripts complete la verificación acotada de la misma edición y los mismos recursos. La preescucha, la renderización y el tiempo real tienen comprobaciones propias.

Usa --dawproject para exportar la región de audio externo verificada a un proyecto receptor nuevo. El archivo contiene el recorte autorizado en la posición guardada. El informe incluye los SHA-256 del DAWproject y del WAV recortado. Vuelve a abrir la sesión guardada en otro proceso y usa --render con cada WAV exportado para verificar la posición y el silencio. Conserva el OSTFP original para las demás pistas, dispositivos y ajustes.

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --dawproject RECEIVED.dawproject
```

Transit 0.7.6 en Windows x64 abrió directamente el mismo DAWproject. Al mover y deshacer se restauraron los cuadros 12 000 a 23 999. Las mezclas Float32 inicial y reabierta coincidieron en los 36 000 cuadros. Tras aplicar la ley de panorama, el error máximo por canal frente a la mezcla esperada fue de 2,5e-8.

Antes de reabrir una sesión trasladada, indica su WAV previo a la mezcla con --native-media. El ejemplo compara los valores PCM16 o Float32 mono a 48 kHz con el recorte exacto del audio OSTFP autorizado. Devuelve un diagnóstico por archivo ausente, muestra modificada o recuento de cuadros diferente antes de escribir un nuevo DAWproject.

```sh
python examples/sdk/place-external-ostfp-audio.py SAVED.ostfp ARCHIVE_SHA256 SOURCE.wav PRESET.bin --native-media SAVED_REGION.wav
```

<a id="compare-a-wav-export-from-a-receiving-daw"></a>
#### Comparar un WAV exportado por el DAW receptor

Guarde y vuelva a abrir el proyecto del DAW receptor. Exporte la línea de tiempo como PCM16 mono a 48 kHz con silencio a ambos lados del clip e indique la trama absoluta de inicio. El verificador vincula el DAWproject con el informe de reapertura y la observación del OSTFP original, e indica la primera trama absoluta diferente. Registra el hash del proyecto guardado y el anfitrión declarado por el operador.

```sh
python examples/sdk/check-retained-dawproject-capture.py artifacts/retained-offset.dawproject REOPENED_TIMELINE.json OSTFP_MEDIA_OBSERVATION.json SAVED_DAW_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture"
```

Para comparar una mezcla o pista en coma flotante, exporta un WAV mono IEEE Float32 a 48 kHz. Usa --float-render-gain-db para indicar la ganancia de la ruta en dB, establecida antes de la comparación. El verificador compara la referencia escalada en su posición original con una tolerancia de 1e-7 de escala completa y exige cero fuera del clip. El JSON indica la ganancia, el error máximo, la tolerancia y el primer fotograma que falla. Usa la prueba PCM16 predeterminada para la comparación exacta.

Puedes comprobar una mezcla estéreo Float32 con --float-render-channel left o --float-render-channel right. Ejecuta ambas comparaciones para comprobar los dos canales. Cada resultado identifica el WAV entrelazado original y el canal comprobado.

Para comprobar la reproducción digital continua, abre el proyecto receptor guardado y usa la sonda WASAPI del proceso. Exporta el mismo intervalo como WAV estéreo Float32 y localiza el inicio de la exportación dentro de la captura usando el silencio previo o un ataque reconocible. Indica ese fotograma como tercer argumento de la opción de reproducción. Primero se cotejan ambos canales exportados con el audio conservado y la ganancia de ruta declarada. Después se compara la ventana capturada con la exportación estéreo. La medición abarca la salida del proceso receptor hacia el dispositivo seleccionado. La salida analógica y la seguridad de las llamadas de audio necesitan mediciones separadas.

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le > CAPTURE.json
python examples/sdk/check-retained-dawproject-capture.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT EXPORT.wav --export-start-frame 0 --host-build "Host version, OS and architecture" --float-render-gain-db -3 --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

Para la prueba de frecuencias distintas en el DAW, indica 44100 como último argumento de la sonda de proceso y pasa la captura al verificador correspondiente. La frecuencia de captura debe coincidir con la de la exportación. Una captura continua a 44,1 kHz aún puede diferir del render sin conexión. En Windows, la alineación entera más cercana de las examinadas dejó un error absoluto máximo de unos 0,00116. La comparación informa del primer fotograma diferente. El resultado sin conexión tras guardar, deshacer y reabrir puede verificarse por separado.

Ejecuta el marcador con la misma frecuencia de salida y captura para aislar la ruta de Windows del DAW. En el equipo probado, la salida predeterminada mezclaba a 48 kHz. El marcador de 48 kHz coincidió en los 96 000 fotogramas. Con un cliente a 44,1 kHz, WASAPI informó de conversión en modo compartido. Los datos enviados coincidieron, pero el marcador capturado fue distinto. Si hay una diferencia, la herramienta conserva la captura, identifica la primera muestra diferente y devuelve un error. Este control demuestra que la ruta del sistema puede alterar el PCM. El formato negociado por el DAW requiere otra observación.

```sh
python sdk/portable-dsp/examples/c-api/check_wasapi_marker.py WASAPI_PROBE DSP_DLL MARKER_OUTPUT --sample-rate 44100
```

```sh
WASAPI_PROBE --capture-process PROCESS_ID LOOPBACK.f32le 44100 > CAPTURE.json
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Receiver import" --process-playback LOOPBACK.f32le CAPTURE.json CAPTURE_START_FRAME
```

<a id="check-the-receiving-applications-placement-and-undo"></a>
#### Comprobar colocación y deshacer en la aplicación receptora

Para verificar distintas frecuencias en un DAW, importa el WAV verificado en un proyecto con la frecuencia receptora. Conserva el audio mono Float32 convertido por el DAW, guarda el proyecto nativo y recoge exportaciones estéreo Float32 antes de guardar, después de deshacer y tras reabrir. Usa la ganancia de enrutamiento establecida por el receptor. El ejemplo compara ambos canales con el material convertido, comprueba el silencio alrededor del clip y exige PCM idéntico en las tres etapas. El redondeo del final sigue la política declarada del receptor. La prueba mide la colocación y reproducción del audio convertido. La calidad y la equivalencia entre conversores se miden por separado.

```sh
python examples/sdk/check-retained-rate-conversion.py PROJECT.dawproject REOPENED.json NATIVE_READER.json SAVED_PROJECT CONVERTED.wav BEFORE.wav UNDONE.wav REOPENED.wav --output-rate 44100 --end-rounding up --export-origin 0 --stereo-gain 0.7079457843841379 --host-build "Host version, OS and architecture" --converter "Native rate conversion on import"
```

Si un editor de audio no importa DAWproject, prepare el WAV interno original, un archivo de silencio separado para delimitar la exportación y las posiciones esperadas. Antes de escribir los archivos se comparan el DAWproject y los dos registros de origen. Importe el clip en cero y colóquelo en la aplicación receptora. El JSON documenta el ejercicio. Use las observaciones reales de la aplicación en el registro de la línea de tiempo.

```sh
python examples/sdk/check-retained-dawproject-capture.py --prepare-receiving-media RECEIVING_MEDIA PROJECT.dawproject REOPENED.json NATIVE_READER.json
```

La preparación del material de recepción comprueba la identidad del DAWproject antes de leer el WAV incluido. Un informe de línea de tiempo anterior devuelve un diagnóstico de artefacto desactualizado. Si el informe identifica el archivo suministrado, la ausencia del WAV devuelve un diagnóstico de recurso sin resolver con la ruta del miembro. Ambos rechazos terminan con código 2, escriben JSON en la salida de error y conservan la entrada y el material ya preparado.

Uso `--receiving-timeline RECEIPT.json` permite verificar las observaciones de la aplicación receptora junto con su WAV exportado. Empiece con el clip retenido en cero. Registre la posición al colocarlo, al deshacer, al rehacer y al volver a abrir el proyecto guardado. Exprese cada intervalo en muestras a 48 kHz, con el final excluido. Use los mismos hashes y versión del host que en la comprobación WAV.

```json
{
  "format": "OSTF-RetainedReceivingTimeline-1",
  "hostBuildDeclared": "Host version, OS and architecture",
  "dawprojectSha256": "DAWPROJECT_SHA256",
  "savedHostProjectSha256": "SAVED_PROJECT_SHA256",
  "exportWaveSha256": "EXPORT_WAVE_SHA256",
  "sampleRateHz": 48000,
  "exportFrameRange": [0, 43200],
  "stages": [
    {"stage": "import", "clipFrameRange": [0, 30000]},
    {"stage": "place", "clipFrameRange": [12000, 42000]},
    {"stage": "undo", "clipFrameRange": [0, 30000]},
    {"stage": "redo", "clipFrameRange": [12000, 42000]},
    {"stage": "reopen", "clipFrameRange": [12000, 42000]}
  ]
}
```

El verificador identifica las etapas discrepantes y compara el PCM exportado por separado. El recibo describe lo observado por el host u operador. Conserve por separado la captura o el registro del host al declarar una ejecución independiente.

Si el DAW abre directamente el archivo DAWproject, configura inputMode como dawproject en el registro. Anota el intervalo importado, mueve el clip al fotograma cero y deshaz el movimiento. Guarda la sesión restaurada y vuelve a abrirla. Registra import, move, undo y reopen en ese orden. En este caso se esperan [12000, 42000], [0, 30000], [12000, 42000] y [12000, 42000]. Un registro sin inputMode sigue usando la prueba con un archivo de audio.

<a id="coverage-and-open-work"></a>
## Cobertura y trabajo pendiente

- Consulta de capacidades. El perfil distingue lectura, conservación y edición. Los paquetes instalados de TypeScript y Python coinciden en cuatro negociaciones, tres rechazos de versión u operación y sus ubicaciones de diagnóstico. Queda pendiente un informe unificado de dependencias del anfitrión y aptitud en tiempo real.
- Portable DSP. Los casos sin conexión cubren ganancia, biquad, retardo fijo y sidechain acotado. La ABI C comprueba también reinicio, salto, compensación de latencia y cola. Las capturas CLAP en Windows confirman el PCM y los períodos de callback en las rutas probadas. Sigue pendiente la aptitud en tiempo real de grafos completos en varios formatos y sistemas.
- Tools e instrumentos. Los anfitriones de referencia de Tools verifican descubrimiento, propuestas, guardado, deshacer y reapertura. La vista previa del instrumento conserva IDs de notas superpuestas. Las observaciones nativas VST3 y CLAP se limitan a las rutas registradas. La verificación estricta de AU espera capturas nuevas en macOS. Quedan abiertas la equivalencia general de preajustes y la cobertura de pérdidas entre MIDI 1.0, MPE y MIDI 2.0.
- Transferencia OSTFP. El receptor conserva los bytes originales y comprueba recursos y hashes. El ejemplo de pistas congeladas coteja un preajuste suministrado con el estado nativo revisado y puede usar el WAV revisado en la otra pista. Las capturas independientes de Windows y el ejemplo escrito solo en C cubren sus entradas documentadas. Siguen abiertas la migración general de estados y la sustitución fuera de esos casos.
- Aceptación reproducible. El SDK 1.0.0 publicado tiene evidencia de distribución para Windows, Ubuntu y macOS. La evidencia en desarrollo contiene archivos reproducibles para identidad de bytes, estado musical, PCM sin conexión y comportamiento de llamadas medido por separado. La próxima publicación requiere evidencia del commit candidato exacto. La aptitud completa entre fabricantes sigue pendiente.

[Cobertura y evidencia del SDK](SDK_COVERAGE_PLAN.md) · [Estado del desarrollo](../../../../STATUS.json)

## Audition and adopt MIDI takes

[Ejecutar los dos consumidores de Herramientas](../examples/sdk/tool-session/README.md). Compruebe el descubrimiento por separado de la ejecución, ruta MIDI temporal al instrumento seleccionado y verifique un interruptor Comp guardado con un Undo. Los ejemplos de revisión opcional 1 utilizan los paquetes SDK 1.1.27.
