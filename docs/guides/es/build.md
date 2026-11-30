# Crea una herramienta de acordes con Codex o Claude Code

[![English](../../images/nav/lang-en.svg)](../en/build.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/build.md) [![Español](../../images/nav/lang-es.svg)](../es/build.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/build.md)

Ayuda al intérprete a encontrar el compás que quiere ensayar. Crea un lector que muestre el inicio y el final de cada acorde. Elige un asistente y usa la misma entrada, el mismo SDK y los mismos criterios de aceptación.

[Trabajar con Codex](#codex) · [Trabajar con Claude Code](#claude) · [Tarea lista para pegar](#task) · [Comprueba el resultado en tu terminal](#check)

## Prepara el proyecto

[Instala el SDK](start.md) y [lee la partitura de cuatro compases](score.md#first-chart) para preparar la entrada y el programa de ejemplo. Guarda también las dos referencias siguientes en `ostf-lab` como `API_REFERENCE.md` y `SCOPE.json`.

[Instalar el SDK](start.md) · [Referencia de la API](../../read/es/sdk/API_REFERENCE.md) · [Alcance del SDK](../../../sdk/SCOPE.json)

<a name="codex"></a>

## Trabajar con Codex

![Inicia Codex en ostf-lab, señala la API y la partitura Lite y pide añadir el tick final de cada acorde.](../../images/onboarding/codex-es.svg)

Abre una terminal en `ostf-lab`, ejecuta el comando e inicia sesión cuando se te indique. Pega la tarea de abajo. Al revisar la propuesta, localiza la lectura de la ruta como argumento y el cálculo del final mediante `start + duration`. [Instalación e inicio de Codex CLI (oficial)](https://developers.openai.com/codex/cli/)

```sh
codex
```

[Tarea lista para pegar](#task)

<a name="claude"></a>

## Trabajar con Claude Code

![Inicia Claude Code en el proyecto, amplía el lector y compara una copia con otro acorde final.](../../images/onboarding/claude-es.svg)

Ejecuta el comando desde la terminal de `ostf-lab` y sigue las indicaciones de inicio de sesión. Pega la misma tarea. Tras revisar el cambio, pide «Ejecuta el comando con una copia cuyo último G sea Dm y enséñame la línea que cambia». [Instalación e inicio de Claude Code (oficial)](https://code.claude.com/docs/en/quickstart)

```sh
claude
```

<a name="task"></a>

## Tarea lista para pegar

> Lee API_REFERENCE.md, SCOPE.json y el ejemplo chart de esta carpeta. Usa el SDK OSTF 0.5.0 instalado y el mismo lenguaje. Conserva el ejemplo y crea rehearsal.mjs o rehearsal.py. Acepta como argumento un archivo Lite 1.0.0 y expándelo con el SDK. Imprime una línea por acorde con el formato «[inicio,fin) etiqueta» en ticks de la canción. Mantén los límites de 65536 bytes y 128 eventos. Abre la entrada en modo de solo lectura. Ejecuta tres casos: four-bars.ostfl.json, una copia con el último G cambiado a Dm y una entrada inválida. Indica los archivos modificados, los comandos, la salida estándar y los códigos de salida.

<a name="check"></a>

## Comprueba el resultado en tu terminal

Ejecuta el comando correspondiente al lenguaje elegido. El límite derecho de `[inicio,fin)` indica dónde termina el acorde. En el ejemplo hay 960 ticks por negra y 3840 por compás de 4/4.

**Node.js**

```sh
node rehearsal.mjs four-bars.ostfl.json
```

**Python · Windows**

```powershell
.\.venv\Scripts\python.exe rehearsal.py four-bars.ostfl.json
```

**Python · macOS / Linux**

```sh
.venv/bin/python rehearsal.py four-bars.ostfl.json
```

```text
[0,3840) Am
[3840,7680) F
[7680,11520) C
[11520,15360) G
```

<details>
<summary>Comparar con una solución de referencia</summary>

En la copia rehearsal, sustituye la línea de salida dentro del bucle por la de tu lenguaje.

```js
console.log(`[${chord.start},${chord.start + chord.duration}) ${chord.label}`);
```

```python
print(f"[{chord['start']},{chord['start'] + chord['duration']}) {chord['label']}")
```

</details>

| Entrada | Resultado esperado |
| --- | --- |
| Cuatro compases originales | Las cuatro filas de abajo. Los bytes de la entrada se conservan. |
| Copia con `sections[0].chords[3]` igual a `Dm` | Solo la última fila cambia a `[11520,15360) Dm`. |
| Archivo JSON que solo contiene `{}` | Error y código de salida distinto de cero. |

Este lector puede alimentar el visor de acordes de un DAW o complemento de terceros. Para incorporar interpretación o audio, consulta la operación y el ejemplo sonoro correspondientes.

[Elegir una implementación ilustrada](start.md#choose) · [Escuchar las comparaciones](workshop.md) · [Guía para DAW y VST3 (japonés)](../../read/es/docs/AI_DEVELOPMENT_GUIDE.ja.md)
