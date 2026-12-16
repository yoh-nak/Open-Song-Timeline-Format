# OSTF SDK 1.1.11

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.11.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.11.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-1.1.11.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.11.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-1.1.11.md)



El SDK 1.1.11 es un parche para OSTF 6.0.0. Mantiene las nueve operaciones estables del SDK 1.0 y ambas revisiones de la ABI C.

Python y JavaScript pueden comprobar el SHA-256 de un archivo OSTFP revisado antes de abrirlo o inspeccionar recursos externos. El ejemplo de restauración de instrumentos compara las grabaciones conservadas en ambos lenguajes.

Las funciones preliminares de Portable DSP comprueban el grafo offline antes de leer el PCM principal y consultan la configuración y la memoria auxiliar del compresor nativo antes de crear un identificador de la ABI C.

Las pruebas de distribución abarcan Windows, Ubuntu y macOS. Los tiempos del dispositivo y las observaciones de anfitriones independientes tienen alcances separados en la guía de adopción.

El commit etiquetado superó la distribución y la aceptación nativa en Windows, Ubuntu y macOS. Las cinco descargas públicas coincidieron en tamaño y SHA-256 con los resultados verificados.

[GitHub se lanza](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.11) · [CI de distribución](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49710334866) · [Registro de publicación](../../../../releases/receipts/SDK-1.1.11.json)

[SDK alcance](../../../../../sdk/SCOPE.json) · [Guía de adopción](../SDK_ADOPTION.md) · [API de referencia](../../../../../sdk/reference/README.es.md)
