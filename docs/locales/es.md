# Open Song Timeline Format (OSTF)

[![English](../images/nav/lang-en.svg)](../../README.md) [![日本語](../images/nav/lang-ja.svg)](../../README.ja.md) [![Español](../images/nav/lang-es.svg)](es.md) [![简体中文](../images/nav/lang-zh.svg)](zh.md)

[![Apoyar el proyecto en Buy Me a Coffee](../images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![Contacto y sugerencias](../images/nav/contact-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

Open Song Timeline Format (OSTF) es un estándar abierto para intercambiar entre herramientas musicales la estructura de una canción, notas, armonía, letra, interpretación y datos de producción. Este repositorio oficial contiene las especificaciones, esquemas, SDK, herramientas de validación y conversión, y ejemplos.

[![Mapa de OSTF](../images/nav/overview-es.svg)](../OVERVIEW.es.md) [![Archivos y ejecución](../images/nav/structure-es.svg)](../OVERVIEW.es.md#file-structure) [![Catálogo de funciones y compatibilidad del SDK](../images/nav/features-es.svg)](../../sdk/features/README.es.md) [![Referencia de API](../images/nav/api-es.svg)](../../sdk/reference/README.es.md) [![Referencia de ABI](../images/nav/abi-es.svg)](../../sdk/abi/README.es.md) [![Documentación](../images/nav/library-es.svg)](../read/es/README.md)

## Especificación y canciones de demostración

[![Leer OSTF 6.0.0](../images/nav/standard-es.svg)](../read/es/spec/6.0/SPECIFICATION.md) [![Guía de lectura](../images/nav/reading-es.svg)](../read/es/docs/SPECIFICATION.md) [![Especificación (ZIP)](../images/nav/bundle-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip)

[![Canciones y proyectos](../images/nav/songs-es.svg)](../read/es/examples/README.md) [![Escuchar Daybreak](../images/nav/listen-es.svg)](../../examples/sdk/workshop/song/base.wav)

*A path into the chorus*

[![.ostf · A path into the chorus](../images/nav/scorefile-es.svg)](../../examples/6.0/a-path-into-the-chorus.ostf) [![.ostfp · A path into the chorus](../images/nav/projectfile-es.svg)](../../examples/6.0/a-path-into-the-chorus.ostfp)

**OSTF 6.0.0 y los SDK de TypeScript/JavaScript y Python 1.1.26 ya están disponibles en GitHub Releases.**

[![Descargar](../images/nav/download-es.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.26) [![Notas de versión](../images/nav/notes-es.svg)](../read/es/docs/releases/SDK-1.1.26.md)

[Leer la consonante que precede a una nota](../guides/es/score.md#phoneme-window)

Empieza mostrando cuatro compases en tu propio proyecto. [Elegir una función](../guides/es/start.md#choose)

[![Elegir un SDK](../images/nav/choose-sdk-es.svg)](../OVERVIEW.es.md#choose-sdk) [![Instalar SDK](../images/nav/install-es.svg)](../guides/es/start.md) [![Crear con IA](../images/nav/build-es.svg)](../guides/es/build.md)

## Guías ilustradas

Una compositora envía cuatro compases de Am, F, C y G. Un cantante graba una toma sobre ellos. Desde otra ciudad, la bajista quiere probar un adorno solo en el último G. Al compartir la posición de los acordes, la toma original y el compás editable, los tres pueden continuar la misma canción en aplicaciones distintas.

![Cuatro compases comparten acordes y voz; solo está seleccionado el bajo del cuarto para probar un adorno.](../images/workflows/band-es.svg)

[![Enviar solo los acordes](../images/nav/chords-es.svg)](../guides/es/score.md#lite) [![Volver al mismo punto](../images/nav/cue-es.svg)](../guides/es/sessions.md#session) [![Pedir una parte a la IA](../images/nav/arrange-es.svg)](../guides/es/sessions.md#arrange) [![Componer desde una idea](../images/nav/compose-es.svg)](../guides/es/sessions.md#compose)

[![Partitura y voz](../images/nav/score-es.svg)](../guides/es/score.md) [![Sesiones e IA](../images/nav/sessions-es.svg)](../guides/es/sessions.md) [![Editar audio](../images/nav/audio-es.svg)](../guides/es/audio.md) [![Taller de escucha](../images/nav/lab-es.svg)](../guides/es/workshop.md)

Compara las notas que cruzan una barra de compás con las que suenan en una repetición en el SDK 0.5.0.

[![SDK 0.2.0 · Leer notas de una selección](../images/nav/window-es.svg)](../guides/es/score.md#note-window) [![Segunda pasada en el piano roll](../images/nav/repeat-es.svg)](../guides/es/score.md#visit-parts)

Las consultas, propuestas y notificaciones de errores se reciben en GitHub Issues. Las publicaciones son públicas. Puedes escribir en inglés o japonés.

## Estado del proyecto

| Componente | Estado |
|---|---|
| Especificación OSTF 6.0 | La edición publicada define Core, el empaquetado de proyectos y la compatibilidad de 19 familias de formatos. [Edición e identificadores de los archivos](../OVERVIEW.es.md#edition-and-file-versions) |
| SDK de TypeScript y Python | La versión 1.1.7 abre Scores y proyectos OSTFP, conserva los bytes originales, resuelve recursos y admite operaciones delimitadas de edición, guardado y migración. C++ y Rust están disponibles como versiones preliminares. |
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
