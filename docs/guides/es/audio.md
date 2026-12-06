# Integrar una sola operación de audio

[![English](../../images/nav/lang-en.svg)](../en/audio.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/audio.md) [![Español](../../images/nav/lang-es.svg)](audio.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/audio.md)

[![Instalar SDK](../../images/nav/install-es.svg)](start.md) [![Crear con IA](../../images/nav/build-es.svg)](build.md)

Estos seis diseños utilizan motores de audio externos. Las formas de onda son esquemáticas. El SDK 0.6.0 lee y conserva los recursos y comprueba los vínculos, planes de edición y renderizaciones guardadas que admite. Evalúa la calidad y la separación con el motor elegido.

Una aplicación de práctica que baja la batería puede implementar solo la separación de pistas y la escucha. La síntesis vocal y la edición de altura son independientes. Tras cada ilustración encontrarás el diagrama de integración de esa operación.

[![Partitura y voz](../../images/nav/score-es.svg)](score.md) [![Sesiones e IA](../../images/nav/sessions-es.svg)](sessions.md) [![Taller de escucha](../../images/nav/lab-es.svg)](workshop.md#sound)

## Elegir una tarea

- [Afinar una sola nota de un acorde grabado](#pitch)
- [Quitar ruido y reconstruir el hueco](#repair)
- [Estimar pistas de instrumentos desde una mezcla](#stems)
- [Editar altura, armónicos, formantes, consonantes y aire](#timbre)
- [Alargar el sonido conservando altura y ataque](#warp)
- [Sintetizar canto con letra, altura, pronunciación y expresión](#singing)

Usa el SDK 0.6.0 publicado para los ejemplos de inspección de recursos. La saturación suave requiere serial-dsp-tanh (versión candidata 0.10.0) y la comparación de 16/24 bits requiere wave-pcm-comparison (en desarrollo para 0.11.0). Ejecuta los ejemplos JavaScript como módulos ES de Node.js. [Instalar el SDK](score.md#setup)

Comprueba identidad, hash, longitud y rango de frames. Envía al motor solo la operación que admite. Conserva el original e informa de objetivos sin resolver o funciones incompatibles. Vincula la salida como recurso nuevo y escúchala antes de aceptarla. Puedes comprobar el proyecto guardado con la CLI.

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../read/es/examples/sdk/ostfp-audio-model.md)

Los fragmentos JSON usan Audio Model 1.0. Al integrarlos, vincula los ID de ejemplo con objetos, análisis y recursos reales del proyecto.

<a name="hard-clip"></a>

## Probar un recorte duro con muestras estéreo

![Amplitud de entrada, señal recortada y salida mezclada](../../images/workshop/hard-clip.svg)

El eje horizontal representa la amplitud de entrada de un canal. La línea discontinua muestra solo el efecto. Una muestra de 0.75 se duplica a 1.5 y se recorta a 0.5. Al mezclarla a partes iguales con la señal original se obtiene 0.625 en la línea continua. El otro canal se procesa de forma independiente.

El SDK en desarrollo produce la curva mostrada. Consulta la oferta de recorte duro antes de elegir este grafo. En el SDK 0.8.0, al intentar renderizarlo se indica que el grafo no es compatible.

Capacidad · `serial-dsp-hard-clip`

[Proyecto](../../../examples/sdk/serial-hard-clip.ostfp) · [Grafo](../../../examples/sdk/serial-hard-clip.dsp.json) · [Vectores de prueba](../../../sdk/fixtures/serial-hard-clip.json) · [JavaScript](../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../examples/sdk/render-hard-clip.py)

<a name="pcm-depth"></a>

## Comparar una toma de 24 bits con su referencia

![La última muestra del canal derecho difiere en un paso de cuantización](../../images/workshop/es/pcm-depth.svg)

Cada columna representa un canal de un cuadro estéreo. La figura muestra la referencia de 16 bits en la escala de la toma de 24 bits. En el cuadro 1 ambos canales izquierdos valen 256. A la derecha, −1 en la referencia equivale a −256 en esta escala, mientras que la toma contiene −255. La diferencia máxima es un paso de 24 bits, es decir, 1/8 388 608 de amplitud normalizada.

Ejecuta un ejemplo con el SDK en desarrollo. Carga los dos WAV por ID, verifica sus hashes y compara los dos cuadros. La salida «unmet 2 1» indica que se superó el umbral de error cero, que se compararon dos cuadros y que la diferencia máxima fue de un paso en la escala de 24 bits. Para obtener la raíz del promedio de los cuadrados sobre todos los cuadros y canales, elige RMS.

[JavaScript](../../../examples/sdk/pcm-depth/compare.mjs) · [Python](../../../examples/sdk/pcm-depth/compare.py) · [report.json](../../../examples/sdk/pcm-depth/report.json)

Para comparar una toma con la referencia guardada en el proyecto, abre reference-project.ostfp. El manifiesto vincula la referencia con audio/reference-16.wav. Entrega solo la toma con el ID de recurso subject. Ambos ejemplos muestran «subject unmet 2 1». La primera palabra identifica la grabación entregada por el anfitrión. La diferencia de pico sigue siendo la de la figura.

[reference-project.ostfp](../../../examples/sdk/pcm-depth/reference-project.ostfp) · [JavaScript](../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../examples/sdk/pcm-depth/compare-project.py)

![Dos muestras por cuadro estéreo, una por cuadro mono](../../images/workshop/es/pcm-channel-mismatch.svg)

¿Y si la toma es estéreo y la referencia mono? Los archivos de la figura usan el mismo reloj. Los números son muestras en sus respectivas profundidades. Una muestra mono no define los canales izquierdo y derecho por separado. El SDK informa de los dos recuentos y se detiene antes de medir el pico. Guarda el diagnóstico como auditoría si otro músico necesita comprobar el proyecto, el informe y las grabaciones exactos. El registro conserva el motivo por el que no se pudo comparar.

El error de pico indica la mayor diferencia. El RMS también incluye diferencias pequeñas después de un pasaje fuerte. Ambos decodificadores usan una escala entera común de 24 bits con signo. Para el RMS, el SDK suma exactamente los cuadrados, convierte la suma a binary64, divide por el número de muestras, extrae la raíz y divide por 8 388 608. Cambiar el orden de los pares conserva el resultado.

<a name="soft-saturation"></a>

## Cómo redondea un pico la saturación suave

![Amplitudes de salida y entrada para tanh y recorte duro](../../images/workshop/tanh.svg)

Sigue la curva verde desde una entrada de 1 hasta una salida de aproximadamente 0,761594. El recorte duro de la línea discontinua alcanza su techo en 1. La curva suave ya se dobla antes de ese nivel y se acerca al techo de forma gradual. Una trama estéreo con +1 y −1 sigue la misma curva con signos opuestos.

El ejemplo usa drive, ceiling y mix iguales a 1. Elige el grafo soft y pasa muestras ya decodificadas a 48 kHz. Ambos ejemplos imprimen las amplitudes con seis decimales. Antes de renderizar, comprueba que el SDK de desarrollo ofrece serial-dsp-tanh.

```text
0.761594 -0.761594
```

[OSTFP](../../../examples/sdk/serial-tanh.ostfp) · [JSON](../../../examples/sdk/serial-tanh.dsp.json) · [JavaScript](../../../examples/sdk/render-tanh.mjs) · [Python](../../../examples/sdk/render-tanh.py)

Para comprobar otra implementación, recorre la entrada izquierda de −8 a +8 en pasos de 1/128 e invierte el signo en la derecha. Compara cada muestra de salida con la tanh de su entrada. En Windows, el error máximo entre las 4098 muestras fue de aproximadamente 1,39 × 10⁻¹⁶ en JavaScript y 7,04 × 10⁻¹⁷ en Python. Ambos resultados reprodujeron la curva dentro de la tolerancia absoluta de 2⁻⁴⁸, con hashes PCM diferentes.

<a name="biquad"></a>

## Comprueba un biquad con un impulso

![Respuesta de un biquad a dos tramas de entrada y cuatro tramas de cola.](../../images/workshop/biquad-impulse.svg)

Pasa dos tramas, `1` y `0`, al grafo mono a 48 kHz. Con `includeTail`, el SDK procesa cuatro tramas adicionales con entrada cero. Ambos ejemplos imprimen `[0.25, 0.625, 0.5, 0.09375, -0.078125, -0.0625]`. Cada canal empieza con su propio historial en cero.

El SDK de desarrollo ofrece `serial-dsp-biquad`. El grafo requiere cinco coeficientes normalizados finitos y un denominador estable. Consulta el contrato de coeficientes y errores antes de procesar grafos de usuario.

[OSTFP](../../../examples/sdk/serial-biquad.ostfp) · [JSON del grafo](../../../examples/sdk/serial-biquad.dsp.json) · [JavaScript](../../../examples/sdk/render-biquad.mjs) · [Python](../../../examples/sdk/render-biquad.py)

Una cadena de ganancia `0.5` → biquad → retardo de una trama desplaza el inicio de la respuesta una trama. El caso de prueba usa cinco tramas de cola para incluir el retardo. Para siete tramas mono se necesitan límites de `7` tramas, `21` muestras de nodo y `1` muestra de retardo. [JSON](../../../sdk/fixtures/serial-biquad.json)

<a name="inline-fir"></a>

## Aplica una respuesta al impulso de tres coeficientes

![Un impulso seguido de dos tramas en cero produce los tres coeficientes en orden.](../../images/workshop/inline-fir-impulse.svg)

Envía al grafo `fir` una muestra mono de amplitud `1` a 48 kHz. El grafo guarda `[0.5, 0.25, -0.125]` en `kernel.coefficients`. Con `includeTail`, las dos tramas con entrada cero muestran los tres coeficientes en la salida. El ejemplo usa límites de trabajo de `9` e historial de `3`.

[OSTFP](../../../examples/sdk/serial-inline-fir.ostfp) · [JSON del grafo](../../../examples/sdk/serial-inline-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-inline-fir.mjs) · [Python](../../../examples/sdk/render-inline-fir.py)

<a name="resource-fir"></a>

## Sigue la referencia a coeficientes binarios

![El kernel nombra un recurso, el manifiesto lo vincula a un activo y el activo señala el archivo binario.](../../images/workshop/resource-fir-binding.svg)

Los mismos tres coeficientes pueden guardarse en el paquete. En este ejemplo, `kernel.resourceId` es `response`. El manifiesto lo vincula a `response-binary64`, que identifica `dsp/response.f64le` y su hash. Tres coeficientes binary64 ocupan exactamente 24 bytes. Pasa `examples/sdk/serial-resource-fir.ostfp` a cualquiera de los ejemplos para obtener la misma respuesta.

[OSTFP](../../../examples/sdk/serial-resource-fir.ostfp) · [JSON del grafo con recurso](../../../examples/sdk/serial-resource-fir.dsp.json)

<a name="wav-fir"></a>

## Usa un intervalo WAV como kernel FIR

![Las tramas 1 y 2 del WAV PCM16 vinculado se usan como coeficientes FIR.](../../images/workshop/wav-fir-window.svg)

Ambos grafos eligen dos tramas desde la trama `1`. `mono-shared` usa la misma respuesta para ambos lados. `parallel` toma las respuestas izquierda y derecha de los canales correspondientes. El decodificador divide los valores PCM16 con signo entre 32768 y conserva los niveles de las muestras seleccionadas.

[OSTFP](../../../examples/sdk/serial-wav-fir.ostfp) · [JSON del grafo](../../../examples/sdk/serial-wav-fir.dsp.json) · [JavaScript](../../../examples/sdk/render-wav-fir.mjs) · [Python](../../../examples/sdk/render-wav-fir.py)

<a name="wav-fir-projection"></a>

### Comparar un candidato con su proyección a 5.4

Ejecuta los comandos desde la raíz del repositorio con el SDK instalado. El ejemplo migra un proyecto FIR que usa un WAV y escribe una copia compatible con 5.4. Conserva el OSTFP candidato para consultar el historial que se declara omitido.

```sh
ostf-convert migrate-draft examples/sdk/serial-wav-fir.ostfp fir-draft.ostfp
ostf-convert migrate-candidate fir-draft.ostfp fir-candidate.ostfp
ostf-convert project-candidate fir-candidate.ostfp fir-compatible.ostfp
node examples/sdk/render-wav-fir.mjs --candidate fir-candidate.ostfp
python examples/sdk/render-wav-fir.py --candidate fir-candidate.ostfp
```

Ejecuta el mismo ejemplo con `examples/sdk/serial-wav-fir.ostfp` y `fir-compatible.ostfp`, sin `--candidate`. Las dos implementaciones deben imprimir las mismas cuatro muestras Float64 por grafo, incluida la cola. El ejemplo ejecuta grafos FIR en serie. Un proyecto puede guardar grafos que requieran otro motor de renderizado.

<a name="wav24-fir"></a>

## Compara respuestas FIR de PCM16 y PCM24

El valor PCM16 `16384` y el PCM24 `4194304` se decodifican como amplitud `0.5`. El OSTFP contiene `parallel` en PCM16 y `parallel-pcm24` con el intervalo PCM24 equivalente. Pasa el mismo impulso a ambos para comparar sus salidas.

El grafo `extrema-pcm24` usa WAV extensible con todos los bits válidos. El máximo positivo es `8388607 / 8388608`, el mínimo negativo es `-1` y el último coeficiente por canal es un paso con signo sobre o bajo cero. El ejemplo comprueba la extensión de signo de tres bytes.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav24-fir.ostfp parallel parallel-pcm24 extrema-pcm24
```

[OSTFP](../../../examples/sdk/serial-wav24-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav24-fir.dsp.json)

<a name="wav32-fir"></a>

## Lee PCM32 con signo como coeficientes FIR

Los grafos `parallel`, `parallel-pcm24` y `parallel-pcm32` usan las mismas amplitudes con tres anchos enteros. El intervalo `extrema-pcm32` incluye los extremos con signo y muestras a un paso de cero. El decodificador divide PCM32 entre `2147483648`. Los WAV con 24 bits válidos en 32 almacenados se rechazan.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav32-fir.ostfp parallel parallel-pcm24 parallel-pcm32 extrema-pcm32
```

[OSTFP](../../../examples/sdk/serial-wav32-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav32-fir.dsp.json)

<a name="float32-fir"></a>

## Usa una respuesta al impulso WAV Float32

Los grafos Float32 leen directamente cada muestra seleccionada. Se admiten el formato IEEE clásico y el subtipo extensible. En el ejemplo clásico, el primer coeficiente izquierdo es `1.5` y la primera salida izquierda también es `1.5` al recibir `1`. Una muestra no finita en el intervalo detiene la operación antes de la convolución.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav-float-fir.ostfp parallel-f32 extensible-f32
```

[OSTFP](../../../examples/sdk/serial-wav-float-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav-float-fir.dsp.json)

<a name="pcm8-fir"></a>

## Usa una respuesta WAV PCM8 sin signo

El ejemplo selecciona los bytes `0`, `128` y `255` de un WAV mono y aplica `-1`, `0` y `127 / 128` a ambos canales. El byte de relleno RIFF tras el bloque de datos de cinco bytes queda fuera del intervalo de coeficientes.

```sh
python examples/sdk/render-wav-fir.py examples/sdk/serial-wav8-fir.ostfp pcm8-shared
```

[OSTFP](../../../examples/sdk/serial-wav8-fir.ostfp) · [JSON](../../../examples/sdk/serial-wav8-fir.dsp.json)

<a name="sample-peak-limiter"></a>

## Aplicar la misma ganancia de limitación a ambos canales

El techo de muestra es 0 dBFS, la anticipación es cero y la recuperación dura un fotograma. Primero el canal izquierdo activa la reducción. En el siguiente fotograma la ganancia común se acerca a 1. Después el canal derecho provoca una reducción mayor. La figura muestra valores redondeados.

![Tres pares de entrada y salida estéreo con una ganancia común para ambos canales en cada fotograma.](../../images/workshop/linked-sample-peak.svg)

```sh
node examples/sdk/render-limiter.mjs
python examples/sdk/render-limiter.py
```

[OSTFP](../../../examples/sdk/serial-limiter.ostfp) · [JSON](../../../examples/sdk/serial-limiter.dsp.json)

### Seguir la salida retardada del limitador

Con dos fotogramas de anticipación, el fotograma de salida bruto 2 emite el fotograma de entrada 0. El pico de 4 en el canal derecho de la entrada 1 ya reduce ambos canales de la entrada 0 por un factor de 0,25. Los dos primeros fotogramas brutos son silencio. Con includeTail, los dos fotogramas finales declarados reciben ceros y emiten las dos parejas pendientes. Resta compensationFrames al número de fotograma bruto para colocar la salida en la línea de tiempo.

![El pico del fotograma 1 atenúa el par del fotograma 0, emitido en la salida bruta 2. Los dos últimos pares se emiten en la cola.](../../images/workshop/limiter-lookahead.svg)

```sh
node examples/sdk/render-limiter.mjs --lookahead
python examples/sdk/render-limiter.py --lookahead
```

<a name="linked-compressor"></a>

## Controlar la dinámica estéreo con un compresor enlazado

Con un umbral de 0 dBFS y una relación de 2:1, una muestra izquierda de 4 aplica la mitad de la ganancia a ambos canales. En el fotograma siguiente manda la muestra derecha. Cada fotograma conserva el balance entre canales. El ejemplo usa ataque, recuperación, codo y compensación a cero. Un codo suave cambia gradualmente la reducción cerca del umbral. Un ataque o una recuperación más largos suavizan la amplitud detectada con el tiempo.

![La muestra de mayor amplitud determina una ganancia común. El par (4, −2) se convierte en (2, −1).](../../../sdk/portable-dsp/examples/standalone/linked-compressor.svg)

```sh
node examples/sdk/render-compressor.mjs
python examples/sdk/render-compressor.py
```

[OSTFP](../../../examples/sdk/serial-compressor.ostfp) · [JSON](../../../examples/sdk/serial-compressor.dsp.json)

<a name="pitch"></a>

## Afinar una sola nota de un acorde grabado

La conservación del timbre depende del material y de la separación que consiga el motor.

![El E4 estimado sube 100 cents hasta F4 entre C4 y G4.](../../images/workflows/es/pitch.svg)

*El E4 estimado sube 100 cents hasta F4 entre C4 y G4.*

**Implementación**　El analizador polifónico identifica hipótesis, intervalo y grado de aislamiento. Selecciona la máscara o forma de onda disponible. Aplica `pitch-shift` con `targetObjectId` y `cents: 100`. Compara la renderización externa con el original al mismo nivel. Escucha posibles filtraciones y alteraciones del ataque.

![Seleccionar el E4 estimado en el acorde → Transportar 100 cents el componente separado → Comparar C4, G4 y ataque al mismo nivel / Conservar el original si falla el aislamiento](../../images/implementation/es/pitch.svg)

[Escuchar el acorde antes y después](workshop.md#sound)

`$defs/Operation`

```json
{
  "id": "retune-e",
  "kind": "pitch-shift",
  "targetObjectId": "estimated-e4",
  "coordinateSpace": "original-source-frames",
  "cents": 100
}
```

<a name="repair"></a>

## Quitar ruido y reconstruir el hueco

Un clic detrás de una voz puede coincidir con una consonante que interesa conservar.

![El motor estima el sonido del intervalo perdido a partir de ambos lados.](../../images/workflows/es/repair.svg)

*El motor estima el sonido del intervalo perdido a partir de ambos lados.*

**Implementación**　Selecciona el objeto de ruido y su intervalo en frames de origen o su máscara espectral. El restaurador externo usa el contexto para generar una forma de onda independiente. Vincúlala con `replace` y `replacementRepresentationId`. Comprueba las uniones y la continuidad del ambiente.

![Marcar el clic que se quiere quitar + Escuchar la consonante y el ambiente a ambos lados → El reparador estima la onda del intervalo → Vincular el parche y escuchar bordes y voz](../../images/implementation/es/repair.svg)

[Escuchar el hueco y su reparación](workshop.md#sound)

`$defs/Operation`

```json
{
  "id": "patch-click",
  "kind": "replace",
  "targetObjectId": "click",
  "coordinateSpace": "original-source-frames",
  "replacementRepresentationId": "patch-wave"
}
```

<a name="stems"></a>

## Estimar pistas de instrumentos desde una mezcla

Una aplicación de práctica puede ofrecer una batería más baja sin disponer de las pistas originales.

![La mezcla se descompone en estimaciones percusivas y sostenidas.](../../images/workflows/es/stems.svg)

*La mezcla se descompone en estimaciones percusivas y sostenidas.*

**Implementación**　Registra el análisis `source-separation`. Asigna a cada salida un objeto `kind: stem`, procedencia estimada, hipótesis y recurso de audio vinculado. Alinea los frames, comprueba las filtraciones y escucha la recombinación. La procedencia de una toma aislada requiere evidencia de grabación.

![Mezcla original y frame inicial → El separador devuelve estimaciones alineadas → Escuchar solo la percusión estimada / Recombinar las pistas y comprobar filtraciones](../../images/implementation/es/stems.svg)

[Escuchar por separado el tono central y el residuo](workshop.md#sound)

`$defs/Object`

```json
{
  "id": "drums",
  "kind": "stem",
  "sourceRange": {
    "sourceId": "mix",
    "startFrame": 0,
    "frameCount": 48000
  },
  "provenance": "estimated",
  "isolation": "estimated",
  "analysisId": "separate-1",
  "hypothesisId": "drums-h1"
}
```

<a name="timbre"></a>

## Editar altura, armónicos, formantes, consonantes y aire

Se puede aclarar una vocal y conservar la consonante inicial y la respiración final.

![Las regiones sonoras y sordas se tratan con controles separados.](../../images/workflows/es/timbre.svg)

*Las regiones sonoras y sordas se tratan con controles separados.*

**Implementación**　Un motor estima regiones, envolvente armónica y respiración. Usa `pitch-curve` y `formant-shift` cuando estén disponibles. Describe controles especializados de armónicos y aire con `engine-operation`, su identificador de función y sus parámetros. Entrega también el audio aceptado a los lectores que carezcan del motor.

![Análisis vocal y regiones de consonante, vocal y aire → Elegir controles por región admitidos por el motor → Ajustar F0, armónicos y formantes de la vocal / Ajustar consonante o aire y comparar la dicción](../../images/implementation/es/timbre.svg)

[Probar los cinco controles de voz](workshop.md#voice)

| Control | Entrada al motor | Qué escuchar al modificar solo ese control |
|---|---|---|
| Altura | Curva de frecuencia fundamental (F0) en tramos sonoros | Que se conserven el color de la vocal y la posición de la consonante |
| Armónicos | Nivel de cada armónico de un tramo sonoro | Que cambie el timbre manteniendo la F0 |
| Formantes | Picos de resonancia vocálica y desplazamiento solicitado | Que las vocales sigan siendo distinguibles a la misma altura |
| Consonantes | Intervalo consonántico y ganancia de su componente | La definición de /s/ y el inicio de la vocal siguiente |
| Respiración | Componente de aire estimado y ganancia | Que se conserven el final de la vocal y la reverberación |

`$defs/Operation`

```json
{
  "id": "breath-level",
  "kind": "engine-operation",
  "targetObjectId": "breath",
  "coordinateSpace": "original-source-frames",
  "feature": "org.example.voice.breath-gain",
  "parametersAssetId": "breath-parameters",
  "engine": {
    "id": "org.example.voice",
    "version": "1.0.0"
  }
}
```

<a name="warp"></a>

## Alargar el sonido conservando altura y ataque

El golpe inicial queda en el pulso y la cola de la frase se alarga.

![Se fija el ataque y se mueve el extremo de 24000 a 36000 frames.](../../images/workflows/es/warp.svg)

*Se fija el ataque y se mueve el extremo de 24000 a 36000 frames.*

**Implementación**　Crea anclas monótonas entre frames de origen y desplazamientos de salida. Fija inicio y ataque, mueve el final e indica `pitchPolicy: preserve` en `time-warp`. Un motor externo genera el audio. Verifica duración, altura, posición y definición del transitorio frente al original.

![Fijar el inicio y el ataque + Mover el extremo de 24000 a 36000 frames → Pasar anclas y política de altura al motor → Comparar duración, afinación y ataque con la fuente](../../images/implementation/es/warp.svg)

`$defs/Operation`

```json
{
  "id": "extend-tail",
  "kind": "time-warp",
  "targetObjectId": "sustain",
  "coordinateSpace": "original-source-frames",
  "anchors": [
    {
      "sourceFrame": 0,
      "outputOffsetFrame": 0
    },
    {
      "sourceFrame": 12000,
      "outputOffsetFrame": 12000
    },
    {
      "sourceFrame": 24000,
      "outputOffsetFrame": 36000
    }
  ],
  "pitchPolicy": "preserve"
}
```

### Escuchar la misma nota con dos duraciones

Escucha los WAV uno tras otro. Es el mismo la de 440 Hz, con un cuarto de segundo más entre el ataque y la caída final. La figura muestra los niveles de los archivos en ventanas de 5 ms.

[Original (0,50 s)](../../../examples/sdk/anchored-sustain/source.wav) · [Alargado (0,75 s)](../../../examples/sdk/anchored-sustain/extended.wav) · [Ejemplo Python para reproducir los WAV](../../../examples/sdk/anchored_sustain.py)

![Las envolventes RMS arrancan juntas; la caída final pasa de cerca de 500 ms a cerca de 750 ms.](../../images/workflows/es/sustain-envelope.svg)

Para esta nota sintética se insertaron dos copias de un intervalo de 55 ciclos en fase. Los primeros y los últimos 12000 frames coinciden exactamente con el PCM original. Para voz o acordes reales se necesita un motor adecuado y una comprobación del tono y del ataque.

<a name="singing"></a>

## Sintetizar canto con letra, altura, pronunciación y expresión

La misma melodía puede probarse con distintas voces o intenciones.

![Tres vocales alineadas con tres notas se envían al motor de canto.](../../images/workflows/es/singing.svg)

*Tres vocales alineadas con tres notas se envían al motor de canto.*

**Implementación**　Resuelve voz, notas y unidades de letra; convierte ticks a tiempo con el mapa de tempo. Relaciona el alfabeto fonético con el diccionario del motor y envía las dinámicas admitidas. Vincula el audio generado al Score y registra voz y configuración. Escucha dicción, respiraciones y fraseo. La naturalidad depende del sintetizador externo.

![Letra, fonemas y notas enlazados + Tempo, dinámica y expresión admitidas → Adaptar el diccionario y sintetizar con el motor vocal → Vincular al Score y escuchar dicción y respiraciones](../../images/implementation/es/singing.svg)

[Escuchar tres sílabas a partir de su partitura](workshop.md#voice)

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../read/es/examples/sdk/ostfp-audio-model.md)

## Probar un procesador incluido en el SDK

Envía un frame estéreo a 48 kHz al grafo incluido. Duplica el nivel, invierte la polaridad y retrasa la señal dos frames.

```python
import struct
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project, render_portable_dsp_serial

limits = OstfpLimits(max_archive_bytes=1_000_000, max_members=25,
                     max_expanded_bytes=1_000_000)
project = open_project(Path("examples/sdk/serial-delay.ostfp").read_bytes(), limits)
result = render_portable_dsp_serial(
    project, "delayed-inversion", struct.pack("<2d", 1.0, -0.5),
    dict(sampleRateHz=48000, channels=2, includeTail=True,
         maxFrames=3, maxNodeSamples=12, maxDelaySamples=4))
print(result["status"], struct.unpack("<6d", result["output"].copy_bytes()))
```

`complete (0.0, 0.0, 0.0, 0.0, -2.0, 1.0)`

[serial-delay.ostfp](../../../examples/sdk/serial-delay.ostfp) · [Graph JSON](../../../examples/sdk/serial-delay.dsp.json)

## Más información

[![Índice de API](../../images/nav/api-es.svg)](../../read/es/sdk/API_REFERENCE.md) [![Descargar](../../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/es/spec/6.0/SPECIFICATION.md) · [Cobertura del SDK en esta rama](../../../sdk/SCOPE.json)
