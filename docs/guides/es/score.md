# Intercambiar acordes y datos vocales

[![English](../../images/nav/lang-en.svg)](../en/score.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/score.md) [![Español](../../images/nav/lang-es.svg)](score.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/score.md)

Un teclado puede leer una progresión Lite de cuatro compases. Un editor de canto puede recibir un Score con fonemas y notas enlazados. Elige la receta que necesites.

[![Sesiones e IA](../../images/nav/sessions-es.svg)](sessions.md) [![Editar audio](../../images/nav/audio-es.svg)](audio.md)

## Elegir una tarea

- [Compartir cuatro compases de acordes](#lite)
- [Compartir armonía entre piano y guitarra](#harmony)
- [Enviar letra y notas a un editor de voz](#handoff)

<a name="setup"></a>

### Preparar los ejemplos

Descarga el paquete de tu lenguaje en la raíz de tu copia del repositorio y ejecuta allí el comando correspondiente. Usa Node.js 22 o posterior, o un entorno virtual con Python 3.11 o posterior. [Archivos de la versión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

**JavaScript / TypeScript**

```sh
npm install --offline ./ostf-sdk-development-0.1.0.tgz
```

**Python**

```sh
python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
```

Ejecuta los ejemplos desde la raíz del repositorio. Guarda los ejemplos de JavaScript como módulos ES de Node.js (`.mjs`). La instalación de Python proporciona el comando `ostf-validate` de estas guías.

<a name="lite"></a>

## Compartir cuatro compases de acordes

Para ensayar basta con enviar el título, el compás y los cuatro acordes en un archivo Lite.

![Am, F, C y G empiezan en los ticks 0, 3840, 7680 y 11520.](../../images/workflows/lite.svg)

*Am, F, C y G empiezan en los ticks 0, 3840, 7680 y 11520.*

**Implementación**　Lee `sections[0].chords`. Si necesitas posiciones, llama a `expandLite` / `expand_lite` con un límite de eventos. Lite 1.0.0 se expande a Core 5.4.0. La migración a 6.0 es un paso explícito. Al reducir a Lite, consulta el informe de pérdidas.

### Probar · JavaScript / Python

```js
import { readFile } from "node:fs/promises";
import { expandLiteBytes } from "ostf-sdk-development";

const bytes = await readFile("examples/sdk/four-bars.ostfl.json");
const { core } = expandLiteBytes(bytes, 65536, 128);
console.log(core.harmony.chords.map(({ start, label }) => [start, label]));
```

```python
from pathlib import Path
from ostf_sdk import expand_lite_bytes

data = Path("examples/sdk/four-bars.ostfl.json").read_bytes()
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

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json) · [lite-expansion.md](../../../examples/sdk/lite-expansion.md)

<a name="harmony"></a>

## Compartir armonía entre piano y guitarra

Cada instrumento puede acompañar la misma melodía a su manera y cambiar de acorde en el mismo instante.

![Los acordes se transmiten con su posición. El intérprete elige la disposición de las voces.](../../images/workflows/harmony.svg)

*Los acordes se transmiten con su posición. El intérprete elige la disposición de las voces.*

**Implementación**　Lee `id`, `start`, `duration` y `label` de `harmony.chords`, junto con `ppq`, compás y tempo. Conserva las escalas, tonalidades y secciones escritas. Si importa la inversión exacta o el ritmo del acompañamiento, incluye las notas en una pista.

[four-bars.ostfl.json](../../../examples/sdk/four-bars.ostfl.json)

<a name="handoff"></a>

## Enviar letra y notas a un editor de voz

En el ejemplo la voz entra en el segundo compás con tres vocales. El editor recibe texto, fonemas IPA y alturas.

![La unidad u1 apunta a la nota n1. El inicio de la nota es relativo al clip.](../../images/workflows/handoff.svg)

*La unidad u1 apunta a la nota n1. El inicio de la nota es relativo al clip.*

**Implementación**　Abre la partitura con `openProject` / `open_project`. Resuelve `unitIds` y `noteIds` de `lyrics.alignments`. Comprueba la pista y el documento de letra de cada `voiceId`. Transfiere el texto, alfabeto fonético, altura, duración y posición absoluta. Conserva las asociaciones múltiples de los melismas.

### Probar · Python

```python
import json
from pathlib import Path
from ostf_sdk import inspect_native_core_candidate

source = Path("examples/sdk/three-vowels.ostf").read_bytes()
handle = inspect_native_core_candidate(source, 65536)
score = json.loads(handle.original.copy_bytes())
units = {u["id"]: u for u in score["lyrics"]["units"]}
notes = {n["id"]: (clip["start"] + n["start"], n["duration"], n["pitch"])
         for track in score["tracks"] for clip in track["clips"] for n in clip["notes"]}
for link in score["lyrics"]["alignments"]:
    print([units[u]["phonetics"][0]["symbols"] for u in link["unitIds"]],
          [notes[n] for n in link["noteIds"]])
```

La primera fila contiene la vocal `a`, el tick absoluto 3840, duración de 960 ticks y altura MIDI 60. Son datos de entrada para el editor.

[three-vowels.ostf](../../../examples/sdk/three-vowels.ostf)

## Más información

[![Índice de API](../../images/nav/api-es.svg)](../../../sdk/API_REFERENCE.md) [![Descargar](../../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0)

[OSTF 6.0.0](../../../spec/6.0/SPECIFICATION.md) · [SDK 0.1.0](../../../sdk/SCOPE.json)
