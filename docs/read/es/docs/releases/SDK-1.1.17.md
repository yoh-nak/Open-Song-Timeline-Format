# OSTF SDK 1.1.17

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.17.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.17.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.17.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.17.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.17.md)



SDK 1.1.17 es una versión compatible para OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0 y las revisiones existentes de las ABI nativas.

La vista previa de apertura de OSTFP detecta incoherencias en los miembros del Comp guardado, los canales asignados y los campos de silencio. Cuando están disponibles, los hallazgos incluyen el miembro Production, la ubicación de la referencia y el ID afectado. Las excepciones de documentos adjuntos conservan su campo de ID.

La prueba de aceptación usa el mismo OSTFP para comprobar preajustes opcionales ausentes, no coincidentes, verificados y retirados mediante los lectores de C, Python y JavaScript. Compara la disponibilidad y los diagnósticos y verifica los bytes exactos del archivo original y de la partitura verificada.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los siete archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.17) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49853159393) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.17.json)

[Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [API de referencia](../../sdk/API_REFERENCE.md) · [Registro de publicación del SDK 1.1.16](../../../../releases/receipts/SDK-1.1.16.json)
