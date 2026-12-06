# OSTF SDK 0.4.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.4.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.4.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.4.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.4.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.4.0.md)



Repetir la misma frase para ver cuántas veces se puede tocar el sonido de la toma. La primera melodia de la muestra es MIDI 67, la segunda es MIDI 60. El resultado de cada uno de los resultados se inicia con 240 tick. La posición inicial del juego es de 240 y 960 tick.

Uso `readCoreVisitNoteWindow` en TypeScript o JavaScript, o `read_core_visit_note_window` en Python, para las puertas de notas elegibles que se abren sobre una ventana de rendimiento semi-abierta. Cada evento lleva un ID de Visit, la nota de puntuación original y el intervalo de rendimiento real hasta un corte duro. Queries utiliza el Comp salvado o una expresión expresa per-Visit, incluyendo silencio. Las secciones continuas dentro de un Visit conservan una puerta mantenida.

- [Tamaño, diagrama y uso](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/en/score.md#visit-note-window) · [japonés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/guides/ja/score.md#visit-note-window)
- [Mapa del ecosistema OSTF: Lite, Core, OSTFP, Tools y áreas de API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/docs/OVERVIEW.md). Todos los cinco idiomas indican las entradas públicas de grupo por los documentos o contratos de la OSTF que manejan.
- [Ejemplos Runnable](https://github.com/yoh-nak/Open-Song-Timeline-Format/tree/sdk-v0.4.0/examples/sdk/visit-note-window) · [API referencia por lenguaje](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.4.0/sdk/reference/README.md)
- Descarga los archivos de esta edición. Para Node.js 22+ y Run `npm install --offline ./ostf-sdk-development-0.4.0.tgz`. Para Python 3.11+ y Run `python -m pip install --no-index ./ostf_sdk_development-0.4.0-py3-none-any.whl`.
- La fuente ZIP incluye las especificaciones, ejemplos, diagramas, API y recursos de referencia de campo. La verificación JSON identifica los paquetes de compromiso y distribución probados. Compare las descargas con `SHA256SUMS.txt`.

Esta es una actualización de SDK adicional para OSTF 6.0.0. Los llamadores de fuente-tick existentes pueden mantener su API actual. La nueva consulta apoya el standalone Core 6.0.0, un plan finito fijo ordenado y partes de visita vacías. Las notas condicionales conservan su probabilidad. Las elecciones de clip, la realización en vivo, la programación del dispositivo MIDI, los DSP adicionales y los motores de audio externos siguen trabajando separadamente. C++ y Rust mantienen sus superficies de preview anteriores.
