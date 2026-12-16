# OSTF SDK 1.1.15

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.15.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.15.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.15.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.15.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.15.md)



SDK 1.1.15 es un parche compatible para OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0, los esquemas OSTF y las dos revisiones de ABI C nativas.

Package C ABI 1 incorpora una función preliminar opcional que verifica el SHA-256 revisado y abre los mismos bytes capturados en una llamada. Si la revisión ha quedado obsoleta, se puede conservar el archivo original exacto y se bloquea la apertura antes de comprobar el ZIP o los recursos.

C, Python y JavaScript distinguen un preset ausente, un hash distinto con el mismo tamaño, una revisión obsoleta, un ZIP dañado, una declaración de manifiesto no compatible y una discrepancia en la partitura integrada. El diagnóstico identifica el miembro y el campo reales. El diagnóstico de la partitura integrada puede diferir del de la versión C anterior.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los siete archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

En Windows, la CLI de JavaScript requiere un destino compatible con enlaces físicos para crear archivos nuevos. La versión 1.1.15 guardó en NTFS. exFAT rechazó el enlace.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.15.json)

[Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [API de referencia](../../sdk/API_REFERENCE.md) · [Registro de publicación de SDK 1.1.14](../../../../releases/receipts/SDK-1.1.14.json)
