# OSTF SDK 1.1.10

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.10.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.10.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.10.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.10.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.10.md)



SDK 1.1.10 es un parche candidato para OSTF 6.0.0. Conserva las nueve operaciones estables del SDK 1.0 y Package C ABI 1.

Package C, Python y JavaScript pueden leer el mismo resumen verificado de la partitura aunque un recurso externo ausente o incorrecto impida abrir todo el OSTFP.

Las comprobaciones del audio conservado detectan referencias Production ausentes o incorrectas, intervalos no válidos y casos que requieren revisión. La restauración de instrumentos puede exigir el SHA-256 del OSTFP revisado previamente.

Para publicar se necesitan pruebas de distribución y aceptación nativa del mismo commit en Windows, macOS y Ubuntu.

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)
