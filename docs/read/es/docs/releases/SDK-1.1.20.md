# OSTF SDK 1.1.20

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.20.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.20.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.20.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.20.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.20.md)



SDK 1.1.20 es una versión compatible para OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0 y las revisiones existentes de la ABI nativa.

Los hosts de referencia vuelven a abrir un OSTFP tras autorizar expresamente un preset externo obligatorio. La prueba CLAP sin conexión usa el mismo archivo en Linux, macOS y Windows. En macOS, la referencia AU comprueba el estado restaurado y el PCM a 44,1 y 48 kHz. Los ejemplos VST3 de Windows comprueban la reapertura y la salida de un host independiente.

Dos hosts WASAPI de Windows produjeron el mismo PCM CLAP en las llamadas de la ruta probada. El segundo también coincidió en la salida del proceso y en la salida digital al aplicar el volumen medido. Quedan por verificar el origen de las esperas, la salida analógica y otros entornos de tiempo real.

El ejemplo WAV independiente de Portable DSP aplica hasta ocho bandas fijas de ecualización paramétrica. La vista previa cubre PCM16 y PCM24 mono y estéreo.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los nueve archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.20.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [Material de recuperación de presets sin conexión](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

[Guía de adopción](../SDK_ADOPTION.md) · [Alcance del SDK](../../../../../sdk/SCOPE.json) · [Referencia de API](../../sdk/API_REFERENCE.md) · [Comprobante de publicación de SDK 1.1.19](../../../../releases/receipts/SDK-1.1.19.json)
