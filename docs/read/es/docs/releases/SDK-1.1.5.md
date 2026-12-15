# OSTF SDK 1.1.5

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.5.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.5.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.5.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.5.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.5.md)



SDK 1.1.5 es una actualización correctiva para OSTF 6.0.0. Conserva las operaciones estables de SDK 1.0.

Los hosts de referencia JavaScript y Python pueden intercambiar una propuesta de velocidad aprobada tras recuperar un preset externo obligatorio. Ambos comprueban el archivo original y la partitura revisada antes de guardar. En la prueba de aceptación producen archivos OSTFP idénticos byte por byte y restauran el archivo original al deshacer. El flujo de edición tras la recuperación sigue en fase preliminar.

La comprobación de aceptación del instrumento puede comparar dos renderizados entre el guardado y la reapertura en un proceso nuevo. En Windows, los 10.240 fotogramas estéreo a 48 kHz coincidieron tras reabrir. El estado del preset se conservó byte por byte.

Las pruebas del host de cadena lateral de Portable DSP procesan 16 bloques consecutivos de entrada con valores subnormales y comprueban la salida y el modo de coma flotante del host. El validador independiente conserva los resultados sin procesar si hay advertencia o error y sigue exigiendo que se superen las comprobaciones originales.

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)

[Versión en GitHub](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.5.json)
