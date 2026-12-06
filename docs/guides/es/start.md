# Instala el SDK de OSTF

[![English](../../images/nav/lang-en.svg)](../en/start.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/start.md) [![Español](../../images/nav/lang-es.svg)](../es/start.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/start.md)

[Elige un SDK para tu aplicación y prueba los ejemplos de C++ y Rust](../../OVERVIEW.es.md#choose-sdk)

Elige Node.js (JavaScript o TypeScript) o Python, instala el SDK 0.12.0 y comprueba la versión del paquete instalado.

[Elegir un paquete](#download) · [Node.js](#node) · [Python](#python) · [Elegir una función](#choose) · [Desarrollar con Codex o Claude Code](build.md)

<a name="download"></a>

## Descarga el paquete del SDK

![El archivo .tgz de Node.js y el .whl de Python. Elige el paquete para tu entorno.](../../images/onboarding/assets-es.svg)

Abre la carpeta de tu aplicación o crea una vacía, por ejemplo `ostf-lab`, para probar el SDK. Descarga en esa carpeta el paquete de tu lenguaje desde la tabla y abre allí la terminal. Déjalo sin descomprimir.

| Entorno | Archivo en Assets |
| --- | --- |
| Node.js 22+ | [`ostf-sdk-development-0.12.0.tgz`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/ostf-sdk-development-0.12.0.tgz) |
| Python 3.11+ | [`ostf_sdk_development-0.12.0-py3-none-any.whl`](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/ostf_sdk_development-0.12.0-py3-none-any.whl) |

Si necesitas un entorno de ejecución, instala el de tu lenguaje. En Windows, si no existe `py` y `python --version` indica 3.11 o posterior, usa `python -m venv .venv` como primer comando de Python. [Node.js](https://nodejs.org/en/download) · [Python](https://www.python.org/downloads/)

[Archivos de la versión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.12.0)

Para comprobar la descarga, compara el hash con el de ese archivo en [SHA256SUMS.txt](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v0.12.0/SHA256SUMS.txt). Usa `Get-FileHash ARCHIVO` en Windows, `shasum -a 256 ARCHIVO` en macOS o `sha256sum ARCHIVO` en Linux.

<a name="node"></a>

## Node.js (JavaScript y TypeScript)

Comprueba con `node --version` que tienes Node.js 22 o posterior. Ejecuta estos comandos en la carpeta nueva. Si tu aplicación ya tiene `package.json`, empieza en la segunda línea. En Windows puedes usar `npm.cmd` si PowerShell no inicia `npm`.

```sh
npm init -y
npm install --offline ./ostf-sdk-development-0.12.0.tgz
node --input-type=module -e "import {SDK_VERSION} from 'ostf-sdk-development'; console.log(SDK_VERSION)"
```

<a name="python"></a>

## Python

Usa Python 3.11 o posterior. Crea un entorno virtual y utiliza su intérprete para instalar y para ejecutar. Estos comandos no requieren activar el entorno.

**Windows · PowerShell**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
.\.venv\Scripts\python.exe -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install --no-index ./ostf_sdk_development-0.12.0-py3-none-any.whl
.venv/bin/python -c "from ostf_sdk import SDK_VERSION; print(SDK_VERSION)"
```

## Comprueba la instalación

![Instalación de los paquetes y comprobación de la versión 0.6.0 en Node.js y Python.](../../images/onboarding/install-output.svg)

Ejemplo de instalación del SDK 0.6.0. Los comandos de esta guía deben mostrar 0.12.0.

El último comando importa el SDK. Si imprime `0.12.0`, la instalación está completa.

[Ejercicio opcional: leer cuatro compases de acordes](score.md#first-chart)

### Si falla un paso

- **Archivo no encontrado.** Comprueba el nombre del paquete descargado y la ruta en el comando de instalación.
- **Error al importar.** En Node.js, comprueba la versión desde la carpeta donde instalaste el paquete. En Python, usa el mismo intérprete de `.venv` que instaló la rueda.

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
