# Integrar una sola operación de audio

[![English](../../images/nav/lang-en.svg)](../en/audio.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/audio.md) [![Español](../../images/nav/lang-es.svg)](audio.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/audio.md)

Estos seis diseños utilizan motores de audio externos. Las formas de onda son esquemáticas. El SDK 0.1.0 lee y conserva los recursos y comprueba los vínculos, planes de edición y renderizaciones guardadas que admite. Evalúa la calidad y la separación con el motor elegido.

[![Partitura y voz](../../images/nav/score-es.svg)](score.md) [![Sesiones e IA](../../images/nav/sessions-es.svg)](sessions.md)

## Elegir una tarea

- [Afinar una sola nota de un acorde grabado](#pitch)
- [Quitar ruido y reconstruir el hueco](#repair)
- [Estimar pistas de instrumentos desde una mezcla](#stems)
- [Editar altura, armónicos, formantes, consonantes y aire](#timbre)
- [Alargar el sonido conservando altura y ataque](#warp)
- [Sintetizar canto con letra, altura, pronunciación y expresión](#singing)

Instala el archivo npm o el wheel del SDK 0.1.0. Ejecuta los ejemplos desde la raíz de esta copia del repositorio. Usa un módulo ES de Node.js para JavaScript. [Instalar el SDK](score.md#setup)

Comprueba identidad, hash, longitud y rango de frames. Envía al motor solo la operación que admite. Conserva el original e informa de objetivos sin resolver o funciones incompatibles. Vincula la salida como recurso nuevo y escúchala antes de aceptarla. Puedes comprobar el proyecto guardado con la CLI.

```sh
ostf-validate --audio-model --auto my-project.ostfp
```

[Audio Model · Validator](../../../examples/sdk/ostfp-audio-model.md)

Los fragmentos JSON usan Audio Model 1.0. Al integrarlos, vincula los ID de ejemplo con objetos, análisis y recursos reales del proyecto.

<a name="pitch"></a>

## Afinar una sola nota de un acorde grabado

La conservación del timbre depende del material y de la separación que consiga el motor.

![El E4 estimado sube 100 cents hasta F4 entre C4 y G4.](../../images/workflows/pitch.svg)

*El E4 estimado sube 100 cents hasta F4 entre C4 y G4.*

**Implementación**　El analizador polifónico identifica hipótesis, intervalo y grado de aislamiento. Selecciona la máscara o forma de onda disponible. Aplica `pitch-shift` con `targetObjectId` y `cents: 100`. Compara la renderización externa con el original al mismo nivel. Escucha posibles filtraciones y alteraciones del ataque.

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

![El motor estima el sonido del intervalo perdido a partir de ambos lados.](../../images/workflows/repair.svg)

*El motor estima el sonido del intervalo perdido a partir de ambos lados.*

**Implementación**　Selecciona el objeto de ruido y su intervalo en frames de origen o su máscara espectral. El restaurador externo usa el contexto para generar una forma de onda independiente. Vincúlala con `replace` y `replacementRepresentationId`. Comprueba las uniones y la continuidad del ambiente.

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

![La mezcla se descompone en estimaciones percusivas y sostenidas.](../../images/workflows/stems.svg)

*La mezcla se descompone en estimaciones percusivas y sostenidas.*

**Implementación**　Registra el análisis `source-separation`. Asigna a cada salida un objeto `kind: stem`, procedencia estimada, hipótesis y recurso de audio vinculado. Alinea los frames, comprueba las filtraciones y escucha la recombinación. La procedencia de una toma aislada requiere evidencia de grabación.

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

![Las regiones sonoras y sordas se tratan con controles separados.](../../images/workflows/timbre.svg)

*Las regiones sonoras y sordas se tratan con controles separados.*

**Implementación**　Un motor estima regiones, envolvente armónica y respiración. Usa `pitch-curve` y `formant-shift` cuando estén disponibles. Describe controles especializados de armónicos y aire con `engine-operation`, su identificador de función y sus parámetros. Entrega también el audio aceptado a los lectores que carezcan del motor.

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

![Se fija el ataque y se mueve el extremo de 24000 a 36000 frames.](../../images/workflows/warp.svg)

*Se fija el ataque y se mueve el extremo de 24000 a 36000 frames.*

**Implementación**　Crea anclas monótonas entre frames de origen y desplazamientos de salida. Fija inicio y ataque, mueve el final e indica `pitchPolicy: preserve` en `time-warp`. Un motor externo genera el audio. Verifica duración, altura, posición y definición del transitorio frente al original.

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

<a name="singing"></a>

## Sintetizar canto con letra, altura, pronunciación y expresión

La misma melodía puede probarse con distintas voces o intenciones.

![Tres vocales alineadas con tres notas se envían al motor de canto.](../../images/workflows/singing.svg)

*Tres vocales alineadas con tres notas se envían al motor de canto.*

**Implementación**　Resuelve voz, notas y unidades de letra; convierte ticks a tiempo con el mapa de tempo. Relaciona el alfabeto fonético con el diccionario del motor y envía las dinámicas admitidas. Vincula el audio generado al Score y registra voz y configuración. Escucha dicción, respiraciones y fraseo. La naturalidad depende del sintetizador externo.

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf) · [ostfp-audio-model.md](../../../examples/sdk/ostfp-audio-model.md)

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

[![Índice de API](../../images/nav/api-es.svg)](../../../sdk/API_REFERENCE.md) [![Descargar](../../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
