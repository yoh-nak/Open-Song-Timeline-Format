# OSTF SDK 1.1.13

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.13.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.13.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.13.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.13.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.13.md)



El SDK 1.1.13 es un parche compatible con OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0 y ambas revisiones de la ABI de C.

El material incluido repite dos capturas maestras de DAW independientes de Windows. Comprueba restauración, retirada y reapertura en otro proceso. El segundo host registra también un evento de activación dentro de una región que de otro modo sería audible.

La traza calibrada registra por separado las asignaciones y liberaciones del CRT de depuración del hilo de callback y los contadores de E/S del proceso. Los contadores no aumentaron durante las ventanas de prueba. La salida física y las esperas bloqueantes requieren mediciones independientes.

El commit etiquetado superó la distribución y la aceptación nativa en Windows, Ubuntu y macOS. Las seis descargas públicas coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.13.json)

[Material de aceptación](../../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [API de referencia](../../../../../sdk/reference/README.es.md)
