# OSTF SDK 1.1.14

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.14.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.14.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.14.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.14.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.14.md)



SDK 1.1.14 es una actualización compatible para OSTF 6.0.0. Conserva las nueve operaciones estables del SDK 1.0, los esquemas de paquetes y ambas revisiones de ABI de C.

Los hosts receptores pueden vincular el WAV conservado o el estado nativo revisado a los bytes del proyecto, del material, del inventario y de la salida. Las referencias Python y JavaScript rechazan las aprobaciones obsoletas antes de guardar.

El host de reproducción de referencia vincula la aprobación y Deshacer a la revisión guardada. La muestra medida en un DAW Windows obtuvo la misma salida del maestro al aplicar y al reabrir en otro proceso. La operación Deshacer del DAW retiró el clip y la salida restante respetó la tolerancia de silencio.

La referencia sin conexión se verificó a 48 y 96 kHz. La captura del DAW independiente cubre la función de audio del maestro a 48 kHz. La salida física y la seguridad de la función en vivo tienen criterios de aceptación separados.

La distribución y la aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Los siete archivos públicos coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.14.json)

[Captura medida](../../../../../examples/sdk/fixtures/retained-revision-host-pcm.zip) · [Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [API de referencia](../../../../../sdk/reference/README.es.md)
