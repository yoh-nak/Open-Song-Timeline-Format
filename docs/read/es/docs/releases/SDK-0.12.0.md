# OSTF SDK 0.12.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.12.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.12.0.md) [![Español](../../../../images/nav/lang-es.svg)](SDK-0.12.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.12.0.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../releases/SDK-0.12.0.md)



Esta distribución incluye un paquete Node.js, una rueda de Python y un archivo de código fuente. La especificación OSTF 6.0 publicada sigue siendo la referencia del formato.

| Área | Qué pueden hacer los desarrolladores |
|---|---|
| Datos de partitura y paquetes | Convierte los datos Lite y Core compatibles, inspecciona fonemas vocales y MIDI, migra los recursos Core suministrados y verifica los datos conservados del proyecto. |
| herramientas OSTF | Negocia capacidades de edición, verifica las propuestas frente a la revisión actual y actualiza las vistas autorizadas después de confirmar los cambios. Las pruebas nativas de referencia se documentan por adaptador y operación. |
| Extensiones de DAW | Lee e intercambia datos OSTF desde extensiones de anfitriones con o sin soporte nativo. Hay flujos separados para intercambiar archivos locales y editar con autorización del anfitrión. |
| Generación musical | Genera candidatos locales de armonía y frases en TypeScript y Python. Revisa y adopta los candidatos mediante ediciones explícitas del proyecto. |
| DSP portátil | Compila el entorno independiente de C++, ejecuta las herramientas autónomas WAV/PCM o intégralo mediante la ABI de C preliminar. También hay un adaptador opcional para herramientas MCP locales. |
| Congelación de pistas | Inspecciona y prepara los datos del borrador de congelación. El anfitrión proporciona el audio renderizado y gestiona su uso, la acción de deshacer y la restauración. |

Consulta [Overview](../../../../OVERVIEW.es.md), [SDK alcance](../../../../../sdk/SCOPE.json), [guía de instalación](../../../../guides/es/start.md)y [Referencias de API](../../../../../sdk/reference/README.es.md). Las interfaces de los SDK de C++ y Rust están en fase de vista previa. Consulta [verificación y limitaciones](../SDK_COVERAGE_PLAN.md) para conocer las operaciones compatibles.
