# Instala el SDK y lee tus primeros cuatro compases

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

Crea un lector que indique cuándo entran Am, F, C y G. Para probarlo basta con el paquete de un lenguaje y una pequeña partitura Lite.

[Elegir descarga](#download) · [Node.js](#node) · [Python](#python) · [Elegir una función](#choose) · [Desarrollar con Codex o Claude Code](build.md)

<a name="download"></a>

## Guarda el paquete y la partitura en una carpeta

![Desde Assets de GitHub Releases, elige el paquete de Node.js o la rueda de Python y guárdalo junto a la partitura.](../../images/onboarding/assets-es.svg)

Crea una carpeta vacía llamada `ostf-lab` y abre una terminal dentro. En **Assets** de la versión OSTF 6.0.0, descarga el paquete de tu lenguaje sin descomprimirlo. Guarda junto a él `four-bars.ostfl.json` y el ejemplo `chart.mjs` o `chart.py`. En las páginas de archivos de GitHub, usa **Download raw file**.

| Entorno | Archivo en Assets |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.1.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/ostf-sdk-development-0.1.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.1.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/ostf_sdk_development-0.1.0-py3-none-any.whl) |

Si necesitas un entorno de ejecución, instala el de tu lenguaje. En Windows, si no existe `py` y `python --version` indica 3.11 o posterior, usa `python -m venv .venv` como primer comando de Python. [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[Archivos de la versión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/ostf-v6.0.0) · [Partitura Lite](../../../examples/sdk/four-bars.ostfl.json) · [Ejemplo JavaScript](../../../examples/sdk/first-chart/chart.mjs) · [Ejemplo Python](../../../examples/sdk/first-chart/chart.py)

Para comprobar la descarga, compara el hash con el de ese archivo en [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/SHA256SUMS.txt). Usa `Get-FileHash ARCHIVO` en Windows, `shasum -a 256 ARCHIVO` en macOS o `sha256sum ARCHIVO` en Linux.

<a name="node"></a>

## Leer con Node.js (paquete para JavaScript y TypeScript)

Comprueba con `node --version` que tienes Node.js 22 o posterior. Ejecuta estos comandos en la carpeta nueva. Si tu aplicación ya tiene `package.json`, empieza en la segunda línea. En Windows puedes usar `npm.cmd` si PowerShell no inicia `npm`.

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.1.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
node chart.mjs four-bars.ostfl.json
```

<a name="python"></a>

## Leer con Python

Usa Python 3.11 o posterior. Crea un entorno virtual y utiliza su intérprete para instalar y para ejecutar. Estos comandos no requieren activar el entorno.

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
.\.venv\Scripts\python.exe chart.py four-bars.ostfl.json
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.1.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
.venv/bin/python chart.py four-bars.ostfl.json
```

## Comprobar el resultado

![Resultados de instalaciones nuevas. Ambos paquetes dan la versión 0.1.0 y sitúan el último sol en el tick 11520.](../../images/onboarding/install-output.svg)

El comando de versión devuelve `0.1.0`. El ejemplo imprime las cuatro líneas siguientes. La primera columna indica los ticks desde el inicio de la canción. Ambos ejemplos expanden Lite a Core 5.4.0 y leen las posiciones y etiquetas de los acordes.

```text
0 Am
3840 F
7680 C
11520 G
```

[Desarrollar con Codex o Claude Code](build.md) · [Escuchar las comparaciones](workshop.md)

### Si falla un paso

- **Archivo no encontrado.** Comprueba la carpeta actual, los nombres y las extensiones. Si descargaste una página HTML, vuelve a descargar el archivo original con Raw.
- **Error al importar.** Ejecuta el `.mjs` en la carpeta donde instalaste el paquete de Node. Usa para `chart.py` el mismo Python de `.venv` que instaló la rueda.

<a name="choose"></a>

## Elige una función para tu aplicación

![De una idea a una canción compartida](../../images/onboarding/routes-es.svg)

Daybreak es un ejemplo de propuesta completa escrito a mano. Comparte solo la armonía, permite que otra persona arregle el bajo del cuarto compás y envía la toma elegida a un músico remoto.

Cada enlace lleva al caso de uso ilustrado y a su diagrama de implementación. La última columna propone una primera comprobación.

| Qué crear | Datos u operación inicial | Qué comprobar |
| --- | --- | --- |
| [Lector Lite](score.md#lite) | `sections[].chords` | Mostrar Am, F, C y G en cuatro compases. |
| [Compartir armonía y estructura](score.md#harmony) | Secciones, inicio y duración de los acordes | Piano y guitarra cambian en el mismo tick aunque usen distintas disposiciones. |
| [Entrega a un editor vocal](score.md#handoff) | Unidades de letra y AFI ligados a los ID de nota | El do de あ empieza a los 2,500 s y dura 625 ms. |
| [Sesión distribuida](sessions.md#session) | Identidad de la partitura, eventos aceptados y reloj del anfitrión | Reenviar una asignación al reconectar la aplica una vez. El anfitrión sincroniza los relojes. |
| [Coedición](sessions.md#coedit) | Propuestas con la misma base, revisión actual y recibo | Conservar la toma confirmada y presentar la otra para resolver el conflicto. |
| [DAW en la nube](sessions.md#cloud) | Intervalos autorizados y SHA-256 del archivo | Recuperar primero la segunda mitad y abrir el mismo archivo tras verificarlo. |
| [Improvisación automática](sessions.md#adlib) | Acorde actual y pulsos restantes | El adorno sobre G termina dentro del compás y la partitura se conserva. |
| [Arreglo parcial con IA](sessions.md#arrange) | Base, pista, intervalo y propuesta de un generador externo | Escuchar solo el cuarto compás del bajo y conservar la voz y los demás compases. |
| [Composición a partir de una idea](sessions.md#compose) | Descripción breve, compositor externo y propuesta completa | Editar estructura, armonía y melodía si se recibe una partitura. Escuchar la grabación si llega audio. |
| [Afinar una nota de un acorde](audio.md#pitch) | Análisis polifónico, objeto aislado y cambio de tono | Subir mi un semitono y escuchar si se alteran do, sol o el ataque. |
| [Quitar ruido y reparar un hueco](audio.md#repair) | Intervalo original, contexto y sonido de sustitución | Escuchar las uniones y comprobar si se conserva la pronunciación. |
| [Separar instrumentos](audio.md#stems) | Mezcla, separador externo y pistas estimadas | Escuchar cada instrumento y el residuo para detectar filtraciones. |
| [Controlar cinco componentes vocales](audio.md#timbre) | Altura, armónicos, formantes, consonantes y aire | Cambiar un control y comparar el timbre y el intervalo afectado. |
| [Alargar manteniendo altura y ataque](audio.md#warp) | Muestras originales, límites fijos y tramo sostenido | El tono de 440 Hz pasa de 0,5 a 0,75 s y los extremos conservan sus muestras. |
| [Sintetizar canto natural](audio.md#singing) | Letra, altura, pronunciación, dinámica y expresión para el motor vocal | Evaluar la sincronización, dicción y respiración al final de las frases. |

Cada ejemplo indica qué se puede escuchar. Renderizar el plan intercambiado requiere un motor compatible. Las demostraciones de acorde, reparación y voz usan señales sintéticas.
