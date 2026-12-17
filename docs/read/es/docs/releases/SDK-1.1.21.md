# OSTF SDK 1.1.21

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.21.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.21.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.21.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.21.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.21.md)



SDK 1.1.21 es una versión compatible para OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0 y las revisiones existentes de la ABI nativa.

Dos hosts de referencia independientes de Windows reabren el mismo OSTFP tras recuperar un preset obligatorio. Se comparan el estado nativo y la automatización de ganancia ordenada por separado del audio conservado. Los renderizados sin conexión a 48 kHz coinciden dentro de un paso de PCM24.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los diez archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.21.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [Material de restauración nativa entre hosts](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

Los ejemplos WAV independientes de Portable DSP añaden transiciones de EQ, ecos estéreo y ping-pong a tempo fijo, eco de cinta, chorus, flanger phaser estéreo, trémolo y panoramización automática. El diagnóstico de esperas de Windows añade observaciones dirigidas y pruebas ETW controladas. La seguridad en tiempo real continuo en hosts independientes sigue sin verificarse.



[Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [API de referencia](../../sdk/API_REFERENCE.md) · [Constancia de publicación de SDK 1.1.20](../../../../releases/receipts/SDK-1.1.20.json)
