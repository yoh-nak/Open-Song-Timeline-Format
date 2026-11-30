# Open Song Timeline Format (OSTF)

[![English](../images/nav/lang-en.svg)](../../README.md) [![日本語](../images/nav/lang-ja.svg)](../../README.ja.md) [![Español](../images/nav/lang-es.svg)](es.md) [![简体中文](../images/nav/lang-zh.svg)](zh.md)

[Mapa de OSTF · Lite, Core, OSTFP y Tools](../OVERVIEW.es.md)

[Toda la documentación en español](../read/es/README.md)

**[Referencia visual de API por lenguaje](../../sdk/reference/README.es.md)** · TypeScript / JavaScript / Python / C++ / Rust

## Especificación y canciones de demostración

**[Leer OSTF 6.0.0](../read/es/spec/6.0/SPECIFICATION.md)** · [Guía de lectura](../read/es/docs/SPECIFICATION.md) · [Especificación (ZIP)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip) · [Canciones y proyectos](../read/es/examples/README.md) · [Escuchar Daybreak](../../examples/sdk/workshop/song/base.wav)

[.ostf · A path into the chorus](../../examples/6.0/a-path-into-the-chorus.ostf) · [.ostfp · A path into the chorus](../../examples/6.0/a-path-into-the-chorus.ostfp)

**OSTF 6.0.0 y los SDK de TypeScript/JavaScript y Python 0.5.0 ya están disponibles en GitHub Releases.**

[![Descargar](../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v0.5.0) [![Notas de versión](../images/nav/notes-es.svg)](../read/es/docs/releases/SDK-0.5.0.md)

[SDK 0.2.0 · Leer notas de una selección](../guides/es/score.md#note-window)

Open Song Timeline Format (OSTF) es un estándar abierto para intercambiar entre herramientas musicales la estructura de una canción, notas, armonía, letra, interpretación y datos de producción. Este repositorio oficial contiene las especificaciones, esquemas, SDK, herramientas de validación y conversión, y ejemplos.

Empieza mostrando cuatro compases en tu propio proyecto. [Elegir una función](../guides/es/start.md#choose)

[![Instalar SDK](../images/nav/install-es.svg)](../guides/es/start.md) [![Crear con IA](../images/nav/build-es.svg)](../guides/es/build.md)

## Guías ilustradas

Una compositora envía cuatro compases de Am, F, C y G. Un cantante graba una toma sobre ellos. Desde otra ciudad, la bajista quiere probar un adorno solo en el último G. Al compartir la posición de los acordes, la toma original y el compás editable, los tres pueden continuar la misma canción en aplicaciones distintas.

![Cuatro compases comparten acordes y voz; solo está seleccionado el bajo del cuarto para probar un adorno.](../images/workflows/band-es.svg)

[Enviar solo los acordes](../guides/es/score.md#lite) · [Volver al mismo punto](../guides/es/sessions.md#session) · [Pedir una parte a la IA](../guides/es/sessions.md#arrange) · [Componer desde una idea](../guides/es/sessions.md#compose)

[![Partitura y voz](../images/nav/score-es.svg)](../guides/es/score.md) [![Sesiones e IA](../images/nav/sessions-es.svg)](../guides/es/sessions.md) [![Editar audio](../images/nav/audio-es.svg)](../guides/es/audio.md) [![Índice de API](../images/nav/api-es.svg)](../read/es/sdk/API_REFERENCE.md) [![Taller de escucha](../images/nav/lab-es.svg)](../guides/es/workshop.md)

[![Apoyar el proyecto en Buy Me a Coffee](../images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![Contacto y sugerencias](../images/nav/contact-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

Las consultas, propuestas y notificaciones de errores se reciben en GitHub Issues. Las publicaciones son públicas. Puedes escribir en inglés o japonés.

## Estado del proyecto

| Componente | Estado |
|---|---|
| Especificación OSTF 6.0 | Core 6.0.0 y Manifest 2.0.0 incorporan las reglas de compatibilidad de 19 familias y un catálogo de esquemas que se puede consultar sin conexión. |
| SDK de TypeScript y Python | La versión 0.5.0 abre Scores y proyectos OSTFP, conserva los bytes originales, resuelve recursos y admite operaciones delimitadas de edición, guardado y migración. C++ y Rust están disponibles como versiones preliminares. |
| Validator y Converter | Las dos CLI permiten validar, extraer y migrar las combinaciones de documentos admitidas. |
| OSTF Tools | El contrato opcional de interoperabilidad está en desarrollo. Se ha verificado la detección VST3 con un módulo de prueba en un anfitrión mínimo de Windows. |

La especificación y el SDK tienen versiones independientes. Consulta la cobertura de cada operación. [Cobertura del SDK](../read/es/docs/SDK_COVERAGE_PLAN.md)

## Especificación y recursos

Descarga `OSTF-6.0.0-specification.zip`, extráelo y abre `reference/index.html` para consultar los campos y sus referencias sin conexión.

- [Especificación 6.0.0](../read/es/spec/6.0/SPECIFICATION.md) · [Migración y compatibilidad (japonés)](../read/es/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [Arquitectura](../read/es/spec/6.0/ARCHITECTURE.md) · [Decisiones de diseño](../read/es/spec/6.0/DECISIONS.md)
- [Instalación del SDK](../read/es/sdk/README.md) · [Índice de la API](../read/es/sdk/PUBLIC_API_INDEX.md) · [Ejemplos](../../examples/sdk/)
- [Crear DAW y herramientas con asistentes de IA (japonés)](../read/es/docs/AI_DEVELOPMENT_GUIDE.ja.md) · [Borrador de OSTF Tools (japonés)](../read/es/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [Documentación heredada](../read/es/docs/SCHEMA_AND_DOCUMENTATION.md) · [Registro de desarrollo (japonés)](../read/es/docs/PROGRESS.md) · [Plan de desarrollo (japonés)](../read/es/docs/DEVELOPMENT_PLAN.ja.md)

## Licencias

Las especificaciones, esquemas y ejemplos de especificación se distribuyen bajo CC0 1.0. Los SDK y las herramientas de desarrollo se distribuyen bajo MIT. [LICENSE-POLICY.md](../read/es/LICENSE-POLICY.md) · [NOTICE.md](../read/es/NOTICE.md)
