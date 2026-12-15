# OSTF SDK 1.1.8

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.8.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.8.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.8.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.8.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.8.md)



SDK 1.1.8 es una versión candidata de parche para OSTF 6.0.0. Conserva las nueve operaciones estables del SDK 1.0 y Package C ABI 1.

La evaluación de apertura distingue las versiones declaradas en el Manifest de los documentos verificados. Los hosts C, Python y JavaScript indican dónde falló la selección de recursos o dónde se encontró un canal de Production inválido. Package C conserva el resumen de la partitura verificada si falla otro miembro.

Los hosts independientes de JavaScript y Python vuelven a abrir el mismo OSTFP tras recuperar el preset y el audio. La matriz nativa comprueba que JavaScript reproduce el WAV guardado verificado por Python. Los ejemplos Portable DSP comparan ganancia, filtro y retardo estéreo preparados con varias frecuencias y tamaños de bloque, y registran por separado las observaciones de las llamadas de audio.

La vista previa cubre las rutas de referencia documentadas. Otras configuraciones de canales, formatos de complemento, hosts y políticas de tiempo real requieren evidencia propia de conformidad.

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)
