# OSTF SDK 1.1.4

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.4.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.4.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.4.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.4.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.4.md)



El SDK 1.1.4 conserva las operaciones estables del SDK 1.0 y usa OSTF 6.0.0.

El escritor de velocidad de esta edición puede preparar un Score aprobado tras recuperar recursos externos. Verifica el archivo original, los recursos autorizados y el resultado revisado. El host de referencia de Python demuestra la vista previa, el guardado en SQLite, la reapertura y el deshacer. Rechaza las propuestas modificadas y los guardados concurrentes.

La prueba en una DAW de Windows utilizó un puente del SDK de Python para aplicar la velocidad aprobada al MIDI nativo. Al volver a abrir el proyecto editado y el restaurado con deshacer, ambos conservaron el MIDI esperado. Este flujo de edición tras la recuperación sigue en vista previa.

Gain CLAP activa el vaciado a cero de valores subnormales en x86-64 durante el procesamiento. La prueba del callback verifica las muestras procesadas y que el estado de coma flotante del host se restaure tanto al completar la llamada como al rechazarla. La medición independiente de tiempo se mantiene como una comprobación aparte.

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)

[Versión en GitHub](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.4.json)
