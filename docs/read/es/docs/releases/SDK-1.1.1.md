# OSTF SDK 1.1.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.1.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.1.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.1.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.1.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.1.md)



Este parche utiliza OSTF 6.0.0 y conserva las nueve operaciones estables del SDK 1.0. Los anfitriones de referencia de JavaScript y Python pueden reevaluar las capacidades de un OSTFP después de que el usuario elija el preajuste y la grabación requeridos. Cada anfitrión verifica el hash del archivo seleccionado y devuelve una decisión actualizada para cada operación.

El caso de aceptación compartido cubre archivos ausentes, cambiados y recuperados, autorización revocada, selección de archivo obsoleta y un archivo local ilegible. El lector de referencia Package C ABI comprueba los mismos diagnósticos de recursos y la identidad del archivo original. La edición, la preescucha del audio conservado, el renderizado sin conexión y el procesamiento en tiempo real conservan sus comprobaciones específicas.

La versión incluye el archivo npm para Node.js, el wheel de Python, el ZIP de fuentes de la edición y los registros de verificación. La distribución se verificó en Windows, macOS y Ubuntu antes de la publicación. Los anfitriones de referencia y la integración nativa conservan el alcance de vista previa documentado.

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md) · [Política de licencias](../../LICENSE-POLICY.md)

[Versión en GitHub](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.1.json)
