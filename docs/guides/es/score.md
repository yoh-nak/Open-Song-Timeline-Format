# Intercambiar acordes y datos vocales

[![English](../../images/nav/lang-en.svg)](../en/score.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/score.md) [![Español](../../images/nav/lang-es.svg)](score.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/score.md)

[![Instalar SDK](../../images/nav/install-es.svg)](start.md) [![Crear con IA](../../images/nav/build-es.svg)](build.md)

Un teclado puede leer una progresión Lite de cuatro compases. Un editor de canto puede recibir un Score con fonemas y notas enlazados. Elige la receta que necesites.

Un visor de acordes puede leer solo las etiquetas de Lite. Un editor de pronunciación puede limitarse a resolver notas y sílabas. Ninguno de los dos necesita audio grabado.

[![Sesiones e IA](../../images/nav/sessions-es.svg)](sessions.md) [![Editar audio](../../images/nav/audio-es.svg)](audio.md) [![Taller de escucha](../../images/nav/lab-es.svg)](workshop.md#song)

## Elegir una tarea

- [Compartir cuatro compases de acordes](#lite)
- [Compartir armonía entre piano y guitarra](#harmony)
- [Enviar letra y notas a un editor de voz](#handoff)
- [Leer la letra de un pasaje vocal](#lyric-window)
- [Leer la consonante que precede a una nota](#phoneme-window)
- [Leer los mensajes MIDI durante una nota sostenida](#midi-messages)

<a name="setup"></a>

### Preparar los ejemplos

El ejercicio ilustrado muestra la descarga, el entorno virtual y el resultado en una carpeta independiente llamada `ostf-lab`. Para los ejemplos de este capítulo que usan rutas bajo `examples/sdk/`, sigue las instrucciones de la copia del repositorio que aparecen abajo. [Instalación ilustrada](start.md#download)

Descarga el paquete de tu lenguaje en la raíz de tu copia del repositorio y ejecuta allí el comando correspondiente. Usa Node.js 22 o posterior, o un entorno virtual con Python 3.11 o posterior. [Archivos de la versión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.6.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.6.0-py3-none-any.whl
```

Ejecuta los ejemplos desde la raíz del repositorio. Guarda los ejemplos de JavaScript como módulos ES de Node.js (`.mjs`). La instalación de Python proporciona el comando `ostf-validate` de estas guías.

<a name="note-window"></a>

### Leer las notas de una selección

La selección cruza la barra de compás. Devuelve las notas MIDI 60, 67 y 64 en el orden escrito. La nota 55 termina al inicio y la 72 comienza al final, por lo que ambas quedan fuera. Ejecuta los ejemplos desde la raíz del repositorio. Los tiempos se miden desde el inicio de la canción.

![Tres notas verdes se superponen con el intervalo de 3600 a 4320 ticks.](../../images/api/es/lite-note-window.svg)

```js
import { readFileSync } from 'node:fs';
import { readLiteNoteWindow } from 'ostf-sdk-development';
const data = readFileSync('examples/sdk/note-window/phrase.ostfl');
const notes = readLiteNoteWindow(data, 3600, 4320, 65536, 128);
console.log(notes.map(n => n.pitch));
```

```python
from pathlib import Path
from ostf_sdk import read_lite_note_window
data = Path('examples/sdk/note-window/phrase.ostfl').read_bytes()
notes = read_lite_note_window(data, 3600, 4320, 65536, 128)
print([n.pitch for n in notes])
```

[Lite JSON](../../../examples/sdk/note-window/phrase.ostfl) · [SVG / Python](../../../examples/sdk/note-window/draw.py) · [API](../../read/es/sdk/API_REFERENCE.md#read-a-lite-note-window)

<a name="first-chart"></a>

### Ejercicio opcional: leer cuatro compases de acordes

Después de instalar el SDK, prueba a leer una progresión. Guarda en `ostf-lab` la partitura y el programa de tu lenguaje desde los enlaces siguientes. En las páginas de archivos de GitHub, elige **Download raw file**.

[Partitura Lite](../../../examples/sdk/four-bars.ostfl) · [Ejemplo JavaScript](../../../examples/sdk/first-chart/chart.mjs) · [Ejemplo Python](../../../examples/sdk/first-chart/chart.py)

**Node.js**

```sh
node chart.mjs four-bars.ostfl
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe chart.py four-bars.ostfl
```

**Python · macOS / Linux**

```sh
.venv/bin/python chart.py four-bars.ostfl
```

La última fila debe ser `11520 G`. Si guardaste la partitura en otra carpeta, sustituye `four-bars.ostfl` por la ruta del archivo.

<a name="lite"></a>

## Compartir cuatro compases de acordes

Para ensayar basta con enviar el título, el compás y los cuatro acordes en un archivo Lite.

![Am, F, C y G empiezan en los ticks 0, 3840, 7680 y 11520.](../../images/workflows/es/lite.svg)

*Am, F, C y G empiezan en los ticks 0, 3840, 7680 y 11520.*

**Implementación**　Lee `sections[0].chords`. Si necesitas posiciones, llama a `expandLite` / `expand_lite` con un límite de eventos. Lite 1.0.0 se expande a Core 5.4.0. La migración a 6.0 es un paso explícito. Al reducir a Lite, consulta el informe de pérdidas.

![Cuatro compases Lite → sections\[\].chords → Mostrar las etiquetas en el lector / Expandir a eventos Core con el SDK](../../images/implementation/es/lite.svg)

[Abrir seis compases en Lite y en Core](workshop.md#song)

### Probar · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl").read_bytes()
core = expand_lite_bytes(data, 65536, 128).core
print([(c["start"], c["label"]) for c in core["harmony"]["chords"]])
```

Ambos lenguajes devuelven las mismas cuatro posiciones y etiquetas.

```text
0  Am
3840  F
7680  C
11520  G
```

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl) · [lite-expansion.md](../../read/es/examples/sdk/lite-expansion.md)

### Integrar solo la conversión Lite

Un visor puede leer las etiquetas de `sections[].chords` directamente. Una aplicación que necesita notas o acordes con tiempos puede consultar primero qué conversión Lite declara el SDK instalado.

```python
import json
from ostf_sdk import describe_capabilities

profile = json.loads(describe_capabilities())
offer = next(o for o in profile["offers"] if o["id"] == "standalone-lite")
for claim in profile["claims"]:
    if claim["id"] in offer["claimIds"]:
        print(claim["module"], claim["moduleVersion"], claim["featureIds"])
```

El SDK 0.6.0 imprime `lite 1.0.0 ['lite.expand', 'lite.collapse']`. La declaración cubre Lite y Core independientes. El ejemplo no carga recursos OSTFP ni un motor de canto.

[Probar dos compases en 3/4](../../read/es/examples/sdk/lite-expansion.md) · [practice.ostfl](../../../examples/sdk/practice.ostfl)

<a name="lite-projection"></a>

### Conservar la canción original si se rechaza la exportación Lite

Los cuatro acordes Am, F, C y G caben en Lite. El archivo Core del ensayo también contiene un subtítulo y una lista de idiomas de la canción. Si el músico permite omitir solo el subtítulo, el SDK se detiene en /song/languages. El informe identifica el Core original por URI, longitud y SHA-256, con política allow-loss, estado rejected y sin archivo de salida. Se puede seguir usando el original hasta decidir qué información omitir.

[rehearsal.ostf](../../../examples/sdk/lite-projection/rehearsal.ostf) · [JavaScript](../../../examples/sdk/lite-projection/inspect.mjs) · [Python](../../../examples/sdk/lite-projection/inspect.py)

### Exportar cuatro acordes desde un proyecto que solo contiene el score

El grupo necesita los cuatro acordes del proyecto. Abre el ejemplo y autoriza la omisión del subtítulo y la lista de idiomas. El SDK devuelve la secuencia en Lite e indica en qué parte del score estaban ambos campos. La huella de origen identifica el proyecto entero. Si contiene una grabación o un documento de producción, conserva el proyecto y consulta el informe de rechazo.

![El proyecto conserva el subtítulo y los idiomas del ensayo. Los cuatro acordes figuran en ambos archivos.](../../images/workflows/es/lite-projection.svg)

[rehearsal.ostfp](../../../examples/sdk/lite-projection/rehearsal.ostfp) · [TypeScript](../../../examples/sdk/lite-projection/list-omissions.mts) · [JavaScript](../../../examples/sdk/lite-projection/project.mjs) · [Python](../../../examples/sdk/lite-projection/project.py)

Antes de mostrar la opción de exportar, lee el perfil de capacidades del SDK instalado. Elige la oferta Core para un score independiente y la oferta OSTFP para un proyecto. Ambas tienen un alcance limitado. Comprueba la entrada seleccionada y el informe de conversión antes de compartir los acordes.

| | `offer.id` | `module / action` |
| --- | --- | --- |
| `.ostf` | `core-song-metadata-to-lite` | `lite / convert` |
| `.ostfp` | `project-song-metadata-to-lite` | `lite / convert` |

En un editor JavaScript, el músico puede abrir otra canción durante una conversión a Lite. El informe conserva los URI de entrada y salida del inicio de la exportación, aunque el host los proporcione mediante getters. La huella de origen indica a qué canción corresponde la secuencia resultante.

### Mostrar la duración de una selección en un editor Rust

El archivo usa 960 ticks por negra. El primer pulso a 62,5 BPM dura 0,96 segundos y el siguiente a 125 BPM dura 0,48 segundos. Al seleccionar ambos, la vista previa de Rust devuelve 1,44 segundos. El cálculo utiliza posiciones del score de origen. Las repeticiones del plan tienen posiciones de reproducción propias.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1920
```

```text
1.440000 s
```

![Cada pulso ocupa 960 ticks. El primero a 62,5 BPM dura el doble que el siguiente a 125 BPM.](../../images/workflows/es/selection-time.svg)

[selection_time.rs](../../../sdk/rust/examples/selection_time.rs) · [Core](../../../examples/sdk/decimal-clocks.candidate.ostf)

#### Medir una selección en tramas de audio

A 44.100 Hz el primer pulso de este archivo dura 42.336 tramas y el segundo 21.168. Juntos ocupan 63.504 tramas. El primer tick abarca 441/10 tramas (44,1). El anfitrión puede conservar la fracción hasta que necesite un límite entero para la forma de onda o el búfer.

```sh
cargo run --offline --manifest-path sdk/rust/Cargo.toml --example selection_time -- examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

```text
441/10 frames
```

Para alinear la onda con la versión guardada, pasa los bytes originales de Core a ostfElapsedSourceSampleFrames. A 480 ticks por negra, 120,1 BPM y 44 100 Hz, el primer tick dura exactamente 55125/1201 fotogramas de audio. En Rust, elapsed_sample_frames da la misma fracción. Si el editor C++ ya cambió el tempo en memoria, usa ostfElapsedSampleFrames con ese resumen para medir el valor editado.

```sh
selection_frames examples/sdk/decimal-clocks.candidate.ostf 0 1 44100
```

[selection_frames.cpp](../../../examples/sdk/selection_frames.cpp)


<a name="harmony"></a>

## Compartir armonía entre piano y guitarra

Cada instrumento puede acompañar la misma melodía a su manera y cambiar de acorde en el mismo instante.

![Los acordes se transmiten con su posición. El intérprete elige la disposición de las voces.](../../images/workflows/es/harmony.svg)

*Los acordes se transmiten con su posición. El intérprete elige la disposición de las voces.*

**Implementación**　Lee `id`, `start`, `duration` y `label` de `harmony.chords`, junto con `ppq`, compás y tempo. Conserva las escalas, tonalidades y secciones escritas. Si importa la inversión exacta o el ritmo del acompañamiento, incluye las notas en una pista.

![Armonía y secciones de Core → Leer posición e ID del acorde → La guitarra elige la digitación / Enviar notas para una inversión concreta](../../images/implementation/es/harmony.svg)

[Escuchar la progresión en piano y bajo](workshop.md#song)

[four-bars.ostfl](../../../examples/sdk/four-bars.ostfl)

<a name="handoff"></a>

## Enviar letra y notas a un editor de voz

En el ejemplo la voz entra en el segundo compás con tres vocales. El editor recibe texto, fonemas IPA y alturas.

![La unidad u1 apunta a la nota n1. El inicio de la nota es relativo al clip.](../../images/workflows/es/handoff.svg)

*La unidad u1 apunta a la nota n1. El inicio de la nota es relativo al clip.*

**Implementación**　Abre la partitura con `openProject` / `open_project`. Resuelve `unitIds` y `noteIds` de `lyrics.alignments`. Comprueba la pista y el documento de letra de cada `voiceId`. Transfiere el texto, alfabeto fonético, altura, duración y posición absoluta. Conserva las asociaciones múltiples de los melismas.

![Unidad u1 y fonema AFI a + Nota n1 e inicio del clip → alignment1 enlaza ambos ID → Entregar fonema, altura e inicio al editor vocal](../../images/implementation/es/handoff.svg)

[Comparar tres sílabas con su partitura](workshop.md#voice)

### Probar · Python

```python
import json
from pathlib import Path
from ostf_sdk import OstfpLimits, open_project

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
limits = OstfpLimits(max_archive_bytes=65536, max_members=10, max_expanded_bytes=65536)
score = json.loads(open_project(source, limits).original.copy_bytes())
tempo = score["timeline"]["tempoChanges"]
if len(tempo) != 1 or tempo[0]["at"] != 0:
    raise ValueError("This example requires a constant tempo from tick zero.")
ms_per_tick = 60000 / (tempo[0]["bpm"] * score["ppq"])

lyrics = score["lyrics"]
voice = next(v for v in lyrics["voices"] if v["id"] == "voice1")
track = next(t for t in score["tracks"] if t["id"] == voice["trackId"])
phrases = {p["id"] for p in lyrics["phrases"] if p["documentId"] == voice["documentId"]}
units = {u["id"]: u for u in lyrics["units"] if u["phraseId"] in phrases}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for clip in track["clips"] for n in clip["notes"]}
for link in lyrics["alignments"]:
    if link.get("voiceId") == voice["id"]:
        words = [(units[u]["text"], units[u]["phonetics"]) for u in link["unitIds"]]
        events = [(pitch, round(start * ms_per_tick), round(length * ms_per_tick))
                  for start, length, pitch in (notes[n] for n in link["noteIds"])]
        print(words, events)
```

El tempo del ejemplo es constante. La primera fila contiene あ, el fonema AFI `a`, la nota MIDI 60, el inicio a 2500 ms y una duración de 625 ms. Las unidades de letra y las notas conservan sus grupos, incluso si una sílaba abarca varias notas. Si el tempo cambia, convierte cada tramo con su propio tempo.

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## Más información

[![Índice de API](../../images/nav/api-es.svg)](../../read/es/sdk/API_REFERENCE.md) [![Descargar](../../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.6.0)

[OSTF 6.0.0](../../read/es/spec/6.0/SPECIFICATION.md) · [SDK](../../../sdk/SCOPE.json)

## Leer una selección Core

Selecciona el intervalo [360, 600) en una partitura Core 6.0.0 de dos pistas. La nota del Comp activo ocupa [240, 720) y se incluyen dos notas de ritmo.

![Notas completas e intervalo seleccionado](../../images/api/es/core-note-window.svg)

[JavaScript](../../../examples/sdk/core-note-window/read.mjs) · [Python](../../../examples/sdk/core-note-window/read.py) · [API](../../../sdk/reference/README.es.md)

<a id="visit-note-window"></a>

## Mostrar la toma elegida en cada repetición

Ambas notas empiezan en el tick 240 de la partitura. En la primera pasada suena la nota MIDI 67 del tick 240 al 720 y se sostiene al cruzar el tick 480. En la segunda se elige otra toma. La nota MIDI 60 empieza en el tick 960 de la interpretación y termina en el 1200.

![Notas de las dos pasadas en el tiempo de interpretación](../../images/api/es/visit-notes.svg)

[JavaScript](../../../examples/sdk/visit-note-window/read.mjs) · [Python](../../../examples/sdk/visit-note-window/read.py) · [Core](../../../examples/sdk/visit-note-window/repeat.ostf) · [API](../../read/es/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="visit-parts"></a>

## Silenciar el ritmo en la repetición

La primera pasada contiene una nota de melodía y dos notas rítmicas posibles. La Parte `silent` de la segunda visita silencia el ritmo. La otra toma de la melodía sigue entre los ticks 960 y 1200. El golpe más claro tiene una probabilidad de 0,5.

![Silencio rítmico en la segunda pasada](../../images/api/es/visit-parts.svg)

~~~sh
node examples/sdk/visit-note-window/read.mjs examples/sdk/visit-note-window/rest-on-repeat.ostf
python examples/sdk/visit-note-window/read.py examples/sdk/visit-note-window/rest-on-repeat.ostf
~~~

[Score](../../../examples/sdk/visit-note-window/rest-on-repeat.ostf) · [API](../../read/es/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

<a id="format-exchange"></a>

## Intercambio con MIDI 2.0, DAWproject y MusicXML

<a id="exchange-midi2"></a>

### OSTF y MIDI 2.0 en ambos sentidos

![OSTF y MIDI 2.0 en ambos sentidos](../../images/structure/es/exchange-midi2.svg)

Adaptador propuesto. Convierte los tiempos de Core en Note On/Off y asigna Group y Channel. En la importación, empareja los mensajes y registra pérdidas de resolución o atributos. MIDI Clip File almacena UMP con tiempos.

[MIDI Association · UMP / MIDI 2.0](https://midi.org/midi-2-0-protocol) · [Bit scaling](https://midi.org/midi-2-0-bit-scaling-and-resolution) · [MIDI Clip File / Profiles](https://midi.org/the-state-of-midi-2-0-high-resolution-performance-and-the-rise-of-profiles-update-feb-2026)

<a id="exchange-expression"></a>

### Instrucciones de interpretación

![Instrucciones de interpretación](../../images/structure/es/exchange-expression.svg)

Resuelve visita, voz y nota. Usa velocidad o controles que admita el receptor. Un motor vocal compatible interpreta fonemas, respiración y técnicas. Registra las aproximaciones.

<a id="exchange-dawproject"></a>

### De OSTFP a DAWproject

![De OSTFP a DAWproject](../../images/structure/es/exchange-dawproject.svg)

Mapea pistas y clips a Arrangement. Resuelve canales, envíos, automatización, WAV y estado de plugins mediante el Manifest. Convierte ticks y offsets, valida project.xml y vuelve a abrir el proyecto para comprobarlo.

[DAWproject format](https://github.com/bitwig/dawproject) · [Project.xsd](https://github.com/bitwig/dawproject/blob/main/Project.xsd)

<a id="exchange-musicxml"></a>

### De OSTF a MusicXML

![De OSTF a MusicXML](../../images/structure/es/exchange-musicxml.svg)

Usa Notation para partes, compases, voces, figuras y direcciones. Elige divisions según los tiempos racionales. Conserva el original y registra pérdidas al importar. La conversión del SDK está por verificar.

[MusicXML 4.0 · Notation basics](https://www.w3.org/2021/06/musicxml40/tutorial/notation-basics/)

<a id="exchange-notation-control"></a>

### Signos escritos y reproducción

![Signos escritos y reproducción](../../images/structure/es/exchange-notation-control.svg)

El tempo y las repeticiones comunes se muestran en el carril global. La dinámica puede pertenecer a una parte o voz. La propuesta conserva los signos y resuelve los valores de reproducción sin cambiar el esquema.

El ejemplo de tres compases prueba un crescendo solo para la flauta, dos casillas y un tempo de reproducción explícito. La partitura mantiene negra con puntillo = 90 aunque el archivo indique 108 negras por minuto para la reproducción. [Ejemplo MusicXML y diagrama de reproducción](../../../examples/sdk/musicxml-playback/README.md)

El lector de referencia indica de dónde procede el tempo inicial y emite un diagnóstico si el caso requiere otra interpretación. [Lector de tempo inicial y diagnósticos](../../../examples/sdk/musicxml-playback/README.md#initial-tempo-reader)

La vista previa de importación muestra qué valores se pueden añadir o reutilizar y cuáles entran en conflicto con el Core existente. [Vista previa de importación de tempo](../../../examples/sdk/musicxml-playback/README.md#tempo-import-preview)

Puedes generar un archivo Core candidato tras cotejar ambos archivos originales con los resúmenes SHA-256 de la vista previa. [Generar y volver a leer el candidato Core](../../../examples/sdk/musicxml-playback/README.md#tempo-import-staging)

El anfitrión de referencia conserva el título guardado por otro editor al importar el tempo y recupera los estados guardados al deshacer y rehacer. [Guardado condicional y deshacer](../../../examples/sdk/musicxml-playback/README.md#tempo-import-save)

En un OSTFP con recursos locales y encaminamiento estático, la vista previa indica qué miembros cambian al importar el tempo. [Candidato OSTFP y diagrama de referencias](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp)

El anfitrión de referencia detecta un cambio concurrente en el Manifest y verifica el mismo WAV y encaminamiento tras deshacer o rehacer. [Guardar, deshacer y rehacer un OSTFP](../../../examples/sdk/musicxml-playback/README.md#tempo-import-ostfp-save)

Con un tempo más lento, una región de audio nativa puede empezar más tarde en segundos y conservar los mismos fotogramas de origen. [Comparar el tempo de una región de audio nativa](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo)

Antes de importar el tempo, el informe permite comparar el inicio, el límite de lectura y el silencio al final de la región. [Revisar una grabación antes de importar el tempo](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-review)

Revisa todas las grabaciones del proyecto y registra la aceptación del informe y de los WAV exactos. [Revisar y aceptar varias grabaciones](../../../examples/sdk/musicxml-playback/README.md#multiple-recordings-acceptance)

Comprueba el OSTFP guardado y el audio aislado del DAW después de guardar y deshacer un cambio de tempo. [Verificar una captura de tempo del DAW](../../../examples/sdk/musicxml-playback/README.md#daw-tempo-capture)

Tras aceptar los cambios de tiempo de la grabación, puedes generar un candidato OSTFP que conserva los ticks y el intervalo de fotogramas de origen. [Preparar el candidato con el tempo aceptado](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-candidate) · [Comparar guardado y deshacer en los anfitriones](../../../examples/sdk/musicxml-playback/README.md#native-region-tempo-save)

[MusicXML · Wedge](https://www.w3.org/2021/06/musicxml40/musicxml-reference/examples/wedge-element/) · [MusicXML · Sound](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/sound/)

<a id="exchange-plugin-state"></a>

### Restaurar el estado de plugins

![Restaurar el estado de plugins](../../images/structure/es/exchange-plugin-state.svg)

Production guarda el orden, la identidad y stateAssetId. Manifest enlaza los bytes. Verifica la compatibilidad antes de cargar. Conserva el estado y aplica la política declarada si el plugin falta.

<a id="vocal-arrangement"></a>

## Cómo representa OSTF un arreglo vocal

![Cómo representa OSTF un arreglo vocal](../../images/structure/es/vocal-data-lanes.svg)

La melodía canta «Sa» sobre D4 y F4. El coro tiene notas, letra y expresión propias. `lyrics.units[].text` contiene el texto visible y `lyrics.alignments[]` une letra, notas y voces. Una declaración Chorus agrupa declaraciones Vocal por `memberTrackIds`. Los `phonemeEvents[]` permiten situar la consonante antes de la nota usando ticks relativos al clip.

<a id="vocal-expression-controls"></a>

## Qué describe la expresión vocal

![Qué describe la expresión vocal](../../images/structure/es/vocal-expression-controls.svg)

`pitchCurves[]` guarda cents relativos a la nota. `expressionCurves[]` describe dinámica, aire, tensión, brillo y sonoridad en curvas de 0 a 1. `techniques[]` indica vibrato, legato, falsete o susurro. `breathEvents[]` marca respiraciones. Un motor compatible interpreta los datos. Los ejemplos del SDK leen alineaciones y fonemas temporizados.

[lyric-window](#lyric-window) · [phoneme-window](#phoneme-window)

<a id="vocal-editor-exchange"></a>

## Llevar una canción a Synthesizer V o VOCALOID

![Llevar una canción a Synthesizer V o VOCALOID](../../images/structure/es/vocal-editor-exchange.svg)

Diseño de adaptador. La generación nativa y la prueba de ida y vuelta aún no se han verificado. Synthesizer V Studio 2 Pro admite MIDI o una ruta mediante scripts públicos con grupos de notas, tiempos en blicks, letra y fonemas compatibles. VOCALOID6/7 admite MIDI con ajustes de tempo, compás y codificación. Revisa los fonemas y la expresión antes de guardar `.svp`, `.vpr` (6) o `.vprx` (7) en el editor. Las versiones compatibles de `.vsqx` son una opción de importación del producto. Registra las pérdidas por ID de origen y conserva el original OSTF.

[Synthesizer V Studio 2 Pro](https://sv2.docs.dreamtonics.com/en/project) · [Dreamtonics Note API](https://resource.dreamtonics.com/scripting/Note.html) · [VOCALOID6](https://rsc-net.vocaloid.com/assets/pdf_files/bb/VOCALOID_Reference_Manual_ENG.pdf#page=15) · [VOCALOID7](https://rsc-net.vocaloid.com/assets/pdf_files/cc/VOCALOID_Reference_Manual_ENG.pdf#page=15)

<a id="lyric-window"></a>

## Leer la letra de un pasaje vocal

Un editor de canto puede mostrar qué notas comparten una sílaba en el estribillo. En el ejemplo, «Ah» abarca re4 y fa4. El mi4 siguiente no tiene letra.

![Re4 y fa4 comparten «Ah». Mi4 no tiene letra.](../../images/api/es/lyric-window.svg)

Al seleccionar los ticks 4800–6720 se obtienen fa4 y mi4. La alineación conserva re4 y fa4, de modo que el editor puede mostrar que fa4 prolonga «Ah». Busque el texto por ID de unidad. Las listas de unidades y notas pueden tener longitudes distintas.

Indique los bytes de Core 6.0.0, la pista, el inicio y fin en ticks de origen, el límite de bytes y el presupuesto de recorrido. El inicio se incluye y el fin se excluye. Las notas que se solapan conservan sus límites originales.

```js
const { notes, alignments, unitText } =
  readCoreLyricWindow(score, "lead", 4800, 6720, 65536, 2000);
console.log(notes.map(n => n.id));                  // ["lead.f", "lead.e"]
console.log(unitText[alignments[0].unitIds[0]]);    // "Ah"
```

```python
part = read_core_lyric_window(score, "lead", 4800, 6720, 65536, 2000)
print([n.id for n in part.notes])                  # ['lead.f', 'lead.e']
print(part.unit_text[part.alignments[0].unit_ids[0]])  # Ah
```

La consulta lee la Comp guardada en la línea temporal de origen. No admite Clip Choices. El SDK distingue límites de intervalo erróneos, referencias ausentes y presupuestos agotados. La pronunciación y el audio corresponden al motor de canto.

[chorus.ostf](../../../examples/sdk/lyric-window/chorus.ostf) · [JavaScript / TypeScript](../../../examples/sdk/lyric-window/read.mjs) · [Python](../../../examples/sdk/lyric-window/read.py)

<a id="phoneme-window"></a>

## Leer la consonante que precede a una nota

En «Sa», la cantante inicia la s antes del primer pulso del estribillo. El clip empieza en el tick 3840. La s se adelanta 120 ticks y ocupa 3720–3880. La vocal a ocupa 3880–4440.

![Leer la consonante que precede a una nota](../../images/api/es/phoneme-window.svg)

Seleccione [3800, 3960) para encontrar ambos eventos. Cada fila conserva el intervalo completo, el desplazamiento con signo, el alfabeto, el símbolo, el ID de unidad y los datos opcionales de nota, espacio de nombres y orden. La posición en el score es el inicio del clip más el desplazamiento.

```js
const events = readCorePhonemeWindow(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000);
console.log(events.map(e => [e.symbol, e.startTick]));  // [["s", 3720], ["a", 3880]]
```

```python
events = read_core_phoneme_window(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000)
print([(e.symbol, e.start_tick) for e in events])  # [('s', 3720), ('a', 3880)]
```

Los eventos se ordenan por su inicio. En un mismo tick, todos deben indicar órdenes distintos si alguno los indica. Si todos omiten el orden, se conserva la secuencia del archivo para mostrarla y el orden de pronunciación queda indeterminado. Sin eventos temporizados se recibe una lista vacía, aunque la letra tenga pronunciación escrita.

[phrase.ostf](../../../examples/sdk/phoneme-window/phrase.ostf) · [JavaScript](../../../examples/sdk/phoneme-window/read.mjs) · [Python](../../../examples/sdk/phoneme-window/read.py)

<a name="midi-messages"></a>

### Leer los mensajes MIDI durante una nota sostenida

Este ejemplo requiere la versión candidata 0.7.0 o una compilación de desarrollo posterior.

Con el SDK en desarrollo se pueden dibujar los puntos de control de un clip Core. CC11 controla la expresión, la presión de canal se aplica al canal y la presión polifónica incluye el número de tecla. El centro del bend es 8192. El receptor fija el intervalo de afinación.

![Mensajes MIDI durante un re4 sostenido](../../images/api/es/midi-messages.svg)

Al seleccionar los ticks de origen [4800, 6720) aparecen CC11 a 96, presión de canal a 64, presión sobre re4 a 80 y bend a 10240. El retorno a 8192 está en el límite derecho y entra en la siguiente ventana. La velocidad de ataque sigue en 80.

[Core](../../../examples/sdk/score-expression/hold-the-d.ostf) · [JavaScript](../../../examples/sdk/score-expression/read-midi.mjs) · [Python](../../../examples/sdk/score-expression/read-midi.py)
