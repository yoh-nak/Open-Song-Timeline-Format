# OSTF SDK 0.13.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.13.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.13.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.13.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.13.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.13.0.md)



Esta edición del SDK se basa en la especificación publicada de OSTF 6.0. Incluye un paquete de Node.js, un wheel de Python y un archivo de código fuente de la edición.

| Área | Ámbito |
| --- | --- |
| Interfaces públicas | Ocho puntos de entrada funcionales ofrecen las API existentes de JavaScript, TypeScript y Python. Se conservan las importaciones desde la raíz. |
| MusicXML | JavaScript y Python previsualizan y preparan un tempo inicial compatible. Python prepara la reproducción con repeticiones para Core y OSTFP mediante un mapa explícito de compases. Los informes de conversión identifican la información omitida. |
| herramientas OSTF | Project Sync actualiza las vistas autorizadas tras una edición. Los anfitriones de referencia del borrador prueban el descubrimiento, la conexión, la aprobación de ediciones, el guardado, la reapertura y Deshacer. |
| DSP portátil | El entorno independiente, la API de C y los ejemplos sirven a aplicaciones de audio sin proyectos OSTF. Los adaptadores nativos tienen el alcance preliminar indicado en sus documentos. |
| Lectores nativos | C++ y Rust siguen en fase preliminar. Sus pruebas de paquetes y casos de referencia cubren las operaciones detalladas en el alcance del SDK. |

Consulta [guía de instalación](../../../../guides/es/start.md), [SDK alcance](../../../../../sdk/SCOPE.json), [Referencias de API](../../../../../sdk/reference/README.es.md)y [compatibilidad y cobertura](../SDK_COVERAGE_PLAN.md). El [especificación del formato](../../spec/6.0/SPECIFICATION.md) y [referencia de esquemas](../../../../OVERVIEW.es.md) describen los datos que intercambian las aplicaciones. Consulta [licensing](../../../../../LICENSE) Y el [avisos de terceros de TypeScript](../../../../../sdk/typescript/THIRD-PARTY-NOTICES) para la redistribución.

El siguiente ciclo continuará las pruebas en DAW independientes y la revisión de las API preliminares para el SDK 1.0. La publicación de esta edición requiere las comprobaciones de distribución del commit de lanzamiento.
