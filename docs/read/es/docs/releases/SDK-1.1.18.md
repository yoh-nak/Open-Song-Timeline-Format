# OSTF SDK 1.1.18

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.18.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.18.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.18.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.18.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.18.md)



SDK 1.1.18 es una versión compatible para OSTF 6.0.0. Conserva las nueve operaciones estables del SDK 1.0 y las revisiones ABI nativas existentes.

Al abrir un OSTFP, los lectores de C, Python y JavaScript indican el ID del recurso y su posición en el manifiesto si la declaración de autorización es inválida, si un ID está duplicado o en conflicto, o si un SHA-256 tiene un formato inválido. Una discrepancia con un hash válido y la falta de un recurso obligatorio producen diagnósticos distintos. El anfitrión puede revisar un archivo corregido, entregar los bytes requeridos y volver a comprobar las operaciones.

Las pruebas en Windows compararon ocho declaraciones inválidas, cuatro estados de preset opcional y una recuperación mixta. Verificaron la conservación exacta del archivo y de la partitura, el rechazo de una identidad obsoleta y el rechazo de hashes inválidos por el cliente C existente.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los ocho archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.18) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49874943241) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.18.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.18/OSTFP-external-asset-acceptance.json)

[Guía de adopción](../SDK_ADOPTION.md) · [Alcance del SDK](../../../../../sdk/SCOPE.json) · [Referencia de API](../../sdk/API_REFERENCE.md) · [Registro de publicación del SDK 1.1.17](../../../../releases/receipts/SDK-1.1.17.json)
