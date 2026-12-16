# OSTF SDK 1.1.15

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.15.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.15.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.15.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.15.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.15.md)



SDK 1.1.15 es un candidato a parche compatible para OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0, los esquemas OSTF y las dos revisiones de ABI C nativas.

Package C ABI 1 incorpora una función preliminar opcional que verifica el SHA-256 revisado y abre los mismos bytes capturados en una llamada. Si la revisión ha quedado obsoleta, se puede conservar el archivo original exacto y se bloquea la apertura antes de comprobar el ZIP o los recursos.

C, Python y JavaScript distinguen un preset ausente, un hash distinto con el mismo tamaño, una revisión obsoleta, un ZIP dañado, una declaración de manifiesto no compatible y una discrepancia en la partitura integrada. El diagnóstico identifica el miembro y el campo reales. El diagnóstico de la partitura integrada puede diferir del de la versión C anterior.

La prueba de referencia en Windows, el cliente C público de 1.1.14 y la documentación en cuatro idiomas se verificaron en la revisión base de desarrollo. La distribución de este candidato se comprueba en Windows, Ubuntu y macOS. Los paquetes instalados se comparan con los publicados en 1.1.14.

[Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [API de referencia](../../sdk/API_REFERENCE.md) · [Registro de publicación de SDK 1.1.14](../../../../releases/receipts/SDK-1.1.14.json)
