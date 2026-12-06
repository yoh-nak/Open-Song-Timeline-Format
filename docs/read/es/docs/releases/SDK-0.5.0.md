# OSTF SDK 0.5.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.5.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.5.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.5.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.5.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.5.0.md)



Puedes jugar dos veces la misma barra y leer los puntuaciones que te permiten descansar el ritmo solo por segunda vez en TypeScript / JavaScript y Python. La primera es la melodía 1 y la segunda es la melodía 1 de 960-1200 tick. [Descripción y ejecución de ejemplos.](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/ja/score.md#visit-parts)

Uso `readCoreVisitNoteWindow` o `read_core_visit_note_window` para piezas fixas y silenciosas Partes en un solo Core 6.0.0 ordenadoFinite plan. Explicit Parts supera el plan de default. Un default no especificado funciona si cada pista se resuelve en cada Visita. Una parte abierta o un defecto no resuelto devuelve un diagnóstico de formato no soportado para toda la consulta. Los seis argumentos y los registros de notas devueltos son inalterados. Los planes silenciosos ahora pueden devolver una lista vacía. Véase el `core-visit-part-note-window` Capacidad para la integración de versiones SDK múltiples. [Guía Inglés](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/docs/guides/en/score.md#visit-parts) · [Contrato de API](https://github.com/yoh-nak/Open-Song-Timeline-Format/blob/sdk-v0.5.0/sdk/API_REFERENCE.md#read-a-finite-visit-note-window)

- Para Node.js 22+ instalar el archivo descargado con `npm install --offline ./ostf-sdk-development-0.5.0.tgz`.
- Para Python 3.11+ uso `python -m pip install --no-index ./ostf_sdk_development-0.5.0-py3-none-any.whl`.
- La fuente ZIP incluye las especificaciones, los recursos de referencia de campo y API, los manuales ilustrados y las muestras corrientes. La verificación JSON y SHA-256 manifiesto identifica este edificio.

OSTF permanece en 6.0.0. C++ y Rust mantienen sus APIs de previsión. La improvisación en vivo, Clip Choices, la programación de dispositivos externos y los motores DSP adicionales permanecen fuera de la nueva consulta.
