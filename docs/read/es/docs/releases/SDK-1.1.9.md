# OSTF SDK 1.1.9

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.9.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.9.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.9.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.9.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.9.md)



SDK 1.1.9 es una versión de corrección candidata para OSTF 6.0.0. Mantiene las nueve operaciones estables de SDK 1.0 y la ABI 1 de Package C.

Package C señala miembros ausentes o duplicados, archivos y declaraciones de versión dañados, y la falta de la huella Production de un renderizado DSP conservado. El host puede conservar el original y leer la partitura verificada por separado cuando esté disponible.

Los hosts de referencia de Python y JavaScript reabren los OSTFP guardados por el otro tras recuperar el preset obligatorio. La aceptación compara los archivos guardados y restaurados, la identidad del preset y del adjunto y la segunda edición en Windows, Ubuntu y macOS.

La publicación requiere que el commit exacto del candidato supere el flujo de distribución y la verificación de los archivos. El validador CLAP independiente mantiene su comprobación de tiempos.

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)
