# OSTF SDK 1.1.12

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.12.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.12.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.12.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.12.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.12.md)



SDK 1.1.12 es una actualización de mantenimiento para OSTF 6.0.0. Conserva las nueve operaciones estables de SDK 1.0 y las dos revisiones de la ABI C.

Los receptores de referencia fijan el OSTFP y el recibo revisado, vuelven a comprobar los presets obligatorios después de retirarlos o restaurarlos y conservan los WAV ya exportados cuando se rechaza el intento.

El ejemplo de DSP offline vincula la disposición de fotogramas y las identidades de los medios al grafo revisado. Package C, Python y JavaScript comparan las decisiones de apertura. Las sesiones guardadas de REAPER y Transit reproducen el mismo audio alternativo de 30 000 fotogramas y sus renders tras la reapertura.

El ZIP de recuperación DAW usa el wheel público de Python de SDK 1.1.11 para la comprobación sin conexión. Los controles de SDK 1.1.12 usan los paquetes candidatos nuevos.

El commit etiquetado superó la distribución y la aceptación nativa en Windows, Ubuntu y macOS. Las seis descargas públicas coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.12) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49723141801) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.12.json)

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)
