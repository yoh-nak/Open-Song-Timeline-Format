<a id="open-song-timeline-format-sdk-for-typescript-and-javascript"></a>
# SDK de OSTF para TypeScript y JavaScript

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/typescript/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/typescript/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/typescript/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/typescript/README.md)



[Leer puntos de control MIDI guardados](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#midi-messages) · [Tiempos de los fonemas](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/docs/guides/en/score.md#phoneme-window)

[Leer la letra de un pasaje vocal](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.15.0/docs/guides/en/score.md#lyric-window)

[El lenguaje ilustrado de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.15.0/sdk/reference/typescript/README.md)

El Node.js SDK **0.15.0** se distribuye como archivo npm en GitHub Releases. Lee partituras Core y paquetes OSTFP, conserva los bytes originales y ofrece edición, validación y conversión de alcance definido. El anfitrión puede consultar las operaciones de Lite, Expression, Portable DSP y Reproducibility que admite el SDK. [Descargar el SDK 0.15.0](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.15.0) · [Especificaciones y alcance de SDK](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.15.0)

Para mostrar barras repetidas en orden de rendimiento, llame `readCoreVisitNoteWindow`. Cada resultado mantiene su nota de fuente y la puerta se escucha en ese paso. [El ejemplo trabajado](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.15.0/examples/sdk/visit-note-window) Una pista ahora puede descansar explícitamente en sólo un paso. [Exemplos de Per-track](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.15.0/docs/guides/en/score.md#visit-parts)

<a id="install-and-inspect-the-local-package"></a>
## Instalar y inspeccionar el paquete local

Instala el archivo descargado desde el directorio de tu aplicación. npm obtiene las dependencias del analizador MusicXML si faltan en la caché local.

```sh
npm install ./ostf-sdk-development-0.15.0.tgz
```

Para probar un paquete construido desde develop, usa su nombre real en el comando de instalación. Consulta la versión y las capacidades del SDK instalado con el ejemplo siguiente. El enlace de descarga anterior abre la versión publicada.

Ese ejemplo es como un módulo. Impresiona la versión SDK y los ID de oferta declarados por el enlace instalado.

```js
import { SDK_VERSION, describeCapabilities } from "ostf-sdk-development";

const profile = JSON.parse(new TextDecoder().decode(describeCapabilities()));
console.log(SDK_VERSION, profile.offers.map(offer => offer.id));
```

Para validar una puntuación standalone, correr `npx --no-install ostf-validate --auto-core song.ostf`. El informe JSON identifica los controles ejecutados. Cada edición o conversión tiene sus propios ingresos, presupuestos y diagnósticos apoyados. Las declaraciones de TypeScript están incluidas en el archivo. [API de referencia](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/develop/sdk/API_REFERENCE.md) · [Examples](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/develop/examples/sdk)

<a id="build-from-source"></a>
## Construido desde la fuente

En la raíz del repositorio, correr `python tools/bootstrap_baseline.py` para preparar las entradas de prueba fijas. En `sdk/typescript`y Run `npm ci`, `npm run typecheck`, `npm run build` y `npm test`. El archivo de lock pins TypeScript 5.9.3. El paquete está dirigido a Node.js 22 y más tarde. El almacenamiento opcional de SQLite requiere un tiempo de trabajo con `node:sqlite`. La ejecución del navegador no está identificada.

El SDK está bajo la licencia MIT. Ver `LICENSE` y `UNICODE-LICENSE` para las notificaciones incluidas.

[SDK 0.2.0 ejemplo de ventana de nota y piano roll](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.15.0/docs/guides/en/score.md#note-window)
