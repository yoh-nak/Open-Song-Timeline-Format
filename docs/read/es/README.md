# Índice de documentación

[![English](../../images/nav/lang-en.svg)](../en/README.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/README.md) [![Español](../../images/nav/lang-es.svg)](README.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/README.md)

## Primeros pasos

- [Primeros pasos en el desarrollo de OSTF](START_HERE.ja.md)
- [Propuesta de Music Generation Engine](../../MUSIC_GENERATION_ENGINE.es.md)
- [Cómo encajan las piezas de OSTF](../../OVERVIEW.es.md)
- [Especificaciones de Open Song Timeline Format](docs/SPECIFICATION.md)
- [Referencia ilustrada de la API de OSTF](../../../sdk/reference/README.es.md)
- [Borrador de conexión y desconexión de IA en OSTF](spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)
- [Interoperabilidad de OSTF para extensiones de DAW](spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## Guías ilustradas

- [Integrar una sola operación de audio](../../guides/es/audio.md)
- [Crea una herramienta de acordes con Codex o Claude Code](../../guides/es/build.md)
- [Usar OSTF en un DAW sin integración OSTF](../../guides/es/external-ostf.md)
- [Intercambiar acordes y datos vocales](../../guides/es/score.md)
- [Crear flujos de colaboración e IA](../../guides/es/sessions.md)
- [Instala el SDK de OSTF](../../guides/es/start.md)
- [Cómo funciona OSTF Tools](../../guides/es/tools.md)
- [Taller OSTF: escuchar, editar y compartir](../../guides/es/workshop.md)

## Especificación y compatibilidad

- [Base de referencia fijada en OSTF 5.4.0](baseline/README.md)
- [Propuesta de arquitectura de OSTF 6.0](spec/6.0/ARCHITECTURE.md)
- [Principios de desarrollo de OSTF 6.0](spec/6.0/CHARTER.md)
- [Compatibilidad y migración](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)
- [Conformidad y control de versiones](spec/6.0/CONFORMANCE_AND_VERSIONING.md)
- [Decisiones de diseño y cuestiones pendientes](spec/6.0/DECISIONS.md)
- [Esquemas de borrador y herencia de 5.4](spec/6.0/DRAFT_SCHEMA_BUNDLE.md)
- [Límites de inspección y conversión en el borrador 6.0](spec/6.0/INSPECTION_AND_CONVERSION.md)
- [Borrador del contrato de migración nativa](spec/6.0/NATIVE_MIGRATION_DRAFT.md)
- [Borrador de interoperabilidad de OSTF Tools](spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF herramientas para la editación de la interoperabilidad](spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
- [Catálogo de parámetros de OSTF Tools](spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)
- [OSTF Tools Sincronización del proyecto](spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)
- [Límites de lectura de paquetes y compatibilidad](spec/6.0/PACKAGE_READER_BOUNDARIES.md)
- [Open Song Timeline Format 6.0](spec/6.0/SPECIFICATION.md)
- [Track congelar y no congelar](spec/6.0/TRACK_FREEZE_DRAFT.md)

## Manuales y contratos del SDK

- [Cobertura del SDK por operación](docs/SDK_COVERAGE_PLAN.md)
- [Arquitectura funcional de API del SDK de OSTF](sdk/API_ARCHITECTURE.ja.md)
- [Contratos de las operaciones del SDK](sdk/API_REFERENCE.md)
- [Manual de desarrollo del SDK](sdk/DEVELOPER_GUIDE.ja.md)
- [Declaraciones públicas del SDK](sdk/PUBLIC_API_INDEX.md)
- [SDK de OSTF](sdk/README.md)
- [SDK de C++ en versión preliminar](sdk/cpp/README.md)
- [Portable DSP para C++](sdk/portable-dsp/README.md)
- [SDK de OSTF para Python](sdk/python/README.md)
- [Vista previa del SDK para Rust](sdk/rust/README.md)
- [SDK de OSTF para TypeScript y JavaScript](sdk/typescript/README.md)

## API por lenguaje de programación

- [API de C++ (preliminar)](sdk/reference/cpp/README.md)
- [API de JavaScript](sdk/reference/javascript/README.md)
- [API de Python](sdk/reference/python/README.md)
- [API de Rust (preliminar)](sdk/reference/rust/README.md)
- [API de TypeScript](sdk/reference/typescript/README.md)

## Canciones y ejemplos

- [Canciones de demostración y archivos de ejemplo](examples/README.md)
- [Cambiar el título de un OSTFP candidato y volver a emitir sus evidencias](examples/sdk/candidate-manifest-evidence.ja.md)
- [Dividir notas en un OSTFP candidato](examples/sdk/candidate-note-split.md)
- [Guardar extensiones del anfitrión en un OSTFP candidato](examples/sdk/candidate-production-host-extension.md)
- [Adoptar una propuesta en el formato de borrador](examples/sdk/draft-adoption.md)
- [Proyectar una partitura independiente de borrador a 5.4](examples/sdk/draft-core-baseline-projection.md)
- [Adoptar una propuesta de notas creada con el SDK](examples/sdk/draft-note-candidate-adoption.md)
- [Inspeccionar una solicitud de inventario de Efficient Exchange 1.0.0](examples/sdk/efficient-inventory-request.md)
- [Expandir una canción Lite 1.0.0](examples/sdk/lite-expansion.md)
- [Diagnosticar una captura OSTF de una DAW](examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)
- [Ejemplo de notación y reproducción de MusicXML](examples/sdk/musicxml-playback/README.md)
- [Validar el Audio Model de un proyecto OSTFP](examples/sdk/ostfp-audio-model.md)
- [Documentos de producción adjuntos en OSTFP 1.4](examples/sdk/ostfp-production-attachment.md)
- [Actualizar las referencias al editar un título en OSTFP](examples/sdk/ostfp-title-rebinding.md)
- [Comparación de las ediciones de OSTF Tools en dos hosts](examples/sdk/tools-editing/README.md)
- [Inspeccionar el estado de congelación de pistas (borrador)](examples/sdk/track-freeze/README.md)
- [Leer los diagnósticos del validador de OSTF y OSTFP](examples/sdk/validator-diagnostics.ja.md)

## Desarrollo y versiones

- [Instrucciones de desarrollo del repositorio](repository-instructions.md)
- [Historial de cambios](CHANGELOG.md)
- [Índice de archivos del kit inicial](FILE_INDEX.md)
- [Ámbito de las licencias](LICENSE-POLICY.md)
- [Avisos](NOTICE.md)
- [Crear DAW y OSTF Tools con asistentes de programación](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [Notas de configuración de Codex y fuentes](docs/CODEX_SETUP_NOTES.md)
- [Plan de desarrollo de OSTF 6.0](docs/DEVELOPMENT_PLAN.ja.md)
- [Diseño de operaciones multiformato de OSTF Tools](docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)
- [Registro de desarrollo y verificación](docs/PROGRESS.md)
- [Versiones de OSTF y política de distribución](docs/RELEASE_POLICY.ja.md)
- [Mantener juntos la especificación y el SDK](docs/REPOSITORY_WORKFLOW.ja.md)
- [Mantenimiento de esquemas y documentación](docs/SCHEMA_AND_DOCUMENTATION.md)
- [Informe sobre el kit de desarrollo inicial de OSTF 6](docs/STARTER_REPORT.md)
- [OSTF 6.0.0 · OSTF SDK 0.1.0](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)
- [Versión candidata del SDK 0.10.0](docs/releases/SDK-0.10.0.md)
- [Versión candidata del SDK 0.11.0](docs/releases/SDK-0.11.0.md)
- [OSTF SDK 0.12.0](docs/releases/SDK-0.12.0.md)
- [OSTF SDK 0.13.0](docs/releases/SDK-0.13.0.md)
- [OSTF SDK 0.13.1](docs/releases/SDK-0.13.1.md)
- [OSTF SDK 0.13.2](docs/releases/SDK-0.13.2.md)
- [OSTF SDK 0.14.0](docs/releases/SDK-0.14.0.md)
- [OSTF SDK 0.15.0](docs/releases/SDK-0.15.0.md)
- [OSTF SDK 0.2.0](docs/releases/SDK-0.2.0.md)
- [OSTF SDK 0.3.0](docs/releases/SDK-0.3.0.md)
- [OSTF SDK 0.4.0](docs/releases/SDK-0.4.0.md)
- [OSTF SDK 0.5.0](docs/releases/SDK-0.5.0.md)
- [OSTF SDK 0.6.0](docs/releases/SDK-0.6.0.md)
- [OSTF SDK 0.7.0](docs/releases/SDK-0.7.0.md)
- [Candidato de publicación del SDK 0.8.0](docs/releases/SDK-0.8.0.md)
- [Versión candidata del SDK 0.9.0](docs/releases/SDK-0.9.0.md)
