# OSTF SDK 1.1.24

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.24.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.24.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.24.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.24.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.24.md)



SDK 1.1.24 es una versión compatible con OSTF 6.0.0. Conserva las nueve operaciones estables del SDK 1.0 y las revisiones vigentes de la ABI nativa.

La vista previa de OSTFP verifica los recursos obligatorios antes de volver a empaquetar y comprueba la identidad del nuevo archivo antes de la reproducción nativa. Los ejemplos verifican el audio trasladado frente al recorte autorizado y comparan las trazas de dos hosts independientes con el mismo PCM de referencia.

Las funciones de Notation en vista previa para Python y TypeScript abarcan el compás final y sus barras, las repeticiones y casillas, los saltos D.C. y D.S. con Fine y Coda, y dinámicas, articulaciones, reguladores, ligaduras, adornos y pausas asociados a notas.

La vista previa también conserva el orden de las apoyaturas asociadas a su nota de anclaje.

Las capturas de dos hosts independientes en Windows x64 coincidieron en los 48 000 cuadros estéreo Float32 antes y después de reabrir. La igualdad de muestras corresponde al dispositivo y a la ruta ensayados. Siguen pendientes la comprobación de bloqueos y de la salida física del segundo host.

Las pruebas de distribución y de aceptación nativa pasaron en Windows, Ubuntu y macOS para el commit etiquetado. Las seis descargas públicas coincidieron con sus tamaños y huellas SHA-256 verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.24) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50171695083) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.24.json)

[Guía de adopción](../SDK_ADOPTION.md) · [SDK alcance](../../../../../sdk/SCOPE.json) · [Acta de publicación del SDK 1.1.23](../../../../releases/receipts/SDK-1.1.23.json)
