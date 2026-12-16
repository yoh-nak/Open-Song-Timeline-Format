# OSTF SDK 1.1.19

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.19.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.19.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.19.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.19.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.19.md)



SDK 1.1.19 es una versión compatible para OSTF 6.0.0. Conserva las nueve operaciones estables del SDK 1.0 y las revisiones ABI nativas existentes.

Los ejemplos de recepción OSTFP comprueban por separado la entrega del estado nativo y del audio conservado. Un fallo de restauración puede habilitar la entrega de un WAV verificado. El ejemplo CLAP comprueba la ganancia estática en el orden guardado, coteja los presets externos revisados con cada dispositivo y compara el WAV de otro anfitrión con la posición esperada del proyecto.

El compresor nativo reutiliza la ganancia por debajo del mínimo del detector. En Windows, las pruebas de referencia confirmaron que el PCM del ejemplo estéreo coincide antes y después del cambio, y midieron por separado los tiempos de callback.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los ocho archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.19.json) · [Evidencia de aceptación de recursos externos](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

[Guía de adopción](../SDK_ADOPTION.md) · [Alcance del SDK](../../../../../sdk/SCOPE.json) · [Referencia de API](../../sdk/API_REFERENCE.md) · [Registro de publicación del SDK 1.1.18](../../../../releases/receipts/SDK-1.1.18.json)
