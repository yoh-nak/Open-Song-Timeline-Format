# Diagramas de estructura JSON de OSTF

[![English](../../nav/lang-en.svg)](../README.md) [![日本語](../../nav/lang-ja.svg)](../ja/README.md) [![Español](../../nav/lang-es.svg)](../es/README.md) [![简体中文](../../nav/lang-zh.svg)](../zh/README.md)

Siga las filas numeradas para relacionar objetos, matrices y definiciones. Las flechas indican el archivo y la fila de destino. Las claves JSON, los valores de las restricciones y las rutas se conservan tal como están escritos.

Las descripciones, los títulos y los comentarios incluyen traducción automática de apoyo. El texto original aparece en la misma fila como [EN].

[Referencias entre esquemas](schema-map.md) · [Mensajes JSON del borrador de OSTF Tools](tools-messages.md)

## Cobertura por familia de formatos

La tabla sigue el inventario de la especificación. OSTFP es un contenedor ZIP y su JSON de entrada es el manifiesto. Otras áreas, como Tools, definen mensajes de ejecución.

Los diagramas muestran los campos definidos por los esquemas y los mensajes JSON del borrador de Tools. Las extensiones libres, los archivos binarios y los diseños futuros carecen aquí de campos JSON enumerables.

| Familia de formatos | Esquema vigente | Esquema fijado de 5.4 |
|---|---|---|
| Core Score | [core](core.md) | [ostf-5.4.0](ostf-5.4.0.md) |
| Production Session | [production](production.md) | [ostf-production-session-0.7](ostf-production-session-0.7.md) |
| Distributed Session | [distributed-session](distributed-session.md) | [ostf-distributed-session-0.7](ostf-distributed-session-0.7.md) |
| OSTFP Manifest | [ostfp-manifest](ostfp-manifest.md) | [ostf-package-manifest-1.4](ostf-package-manifest-1.4.md) |
| Plugin Context | [ostf-plugin-context-1.4](ostf-plugin-context-1.4.md) | [ostf-plugin-context-1.4](ostf-plugin-context-1.4.md) |
| Common primitives | [ostf-common-1.0](ostf-common-1.0.md) | [ostf-common-1.0](ostf-common-1.0.md) |
| Musical Model | [ostf-musical-model-1.0](ostf-musical-model-1.0.md) | [ostf-musical-model-1.0](ostf-musical-model-1.0.md) |
| Notation | [ostf-notation-1.0](ostf-notation-1.0.md) | [ostf-notation-1.0](ostf-notation-1.0.md) |
| Interchange | [ostf-interchange-1.0](ostf-interchange-1.0.md) | [ostf-interchange-1.0](ostf-interchange-1.0.md) |
| Audio Model | [audio-model](audio-model.md) | [ostf-audio-model-1.0](ostf-audio-model-1.0.md) |
| Special Tracks | [ostf-special-tracks-1.0](ostf-special-tracks-1.0.md) | [ostf-special-tracks-1.0](ostf-special-tracks-1.0.md) |
| Generative Music | [generative-music](generative-music.md) | [ostf-generative-music-1.1](ostf-generative-music-1.1.md) |
| Generation Exchange | [ostf-generation-exchange-1.1](ostf-generation-exchange-1.1.md) | [ostf-generation-exchange-1.1](ostf-generation-exchange-1.1.md) |
| Musical Expression | [expression](expression.md) | [ostf-musical-expression-1.0](ostf-musical-expression-1.0.md) |
| Portable DSP | [portable-dsp](portable-dsp.md) | [ostf-portable-dsp-1.0](ostf-portable-dsp-1.0.md) |
| Reproducibility | [reproducibility](reproducibility.md) | [ostf-reproducibility-1.0](ostf-reproducibility-1.0.md) |
| Implementation Profile | [ostf-implementation-profile-1.0](ostf-implementation-profile-1.0.md) | [ostf-implementation-profile-1.0](ostf-implementation-profile-1.0.md) |
| OSTF Lite | [ostf-lite-1.0](ostf-lite-1.0.md) | [ostf-lite-1.0](ostf-lite-1.0.md) |
| Efficient Exchange | [ostf-efficient-exchange-1.0](ostf-efficient-exchange-1.0.md) | [ostf-efficient-exchange-1.0](ostf-efficient-exchange-1.0.md) |

## Puntos de entrada JSON en los esquemas

- [OSTF-Plugin-Context](ostf-plugin-context-1.4.md)
- [OSTF-Generation-Exchange](ostf-generation-exchange-1.1.md)
- [OSTF-Implementation-Profile](ostf-implementation-profile-1.0.md)
- [OSTF-Lite](ostf-lite-1.0.md)
- [OSTF-Lite-Conversion-Report](ostf-lite-1.0.md) · **[61]** /$defs/ConversionReport
- [OSTF-Efficient-Exchange](ostf-efficient-exchange-1.0.md)
- [OSTF-Transfer-Inventory](ostf-efficient-exchange-1.0.md) · **[84]** /$defs/Inventory

## Esquemas de OSTF 6.0

| Esquema | Nodos | Diagrama |
|---|---:|---|
| audio-model | 526 | [Diagrama](audio-model.md) |
| core | 1659 | [Diagrama](core.md) |
| distributed-session | 185 | [Diagrama](distributed-session.md) |
| evidence | 13 | [Diagrama](evidence.md) |
| expression | 176 | [Diagrama](expression.md) |
| generative-music | 587 | [Diagrama](generative-music.md) |
| migration-history | 15 | [Diagrama](migration-history.md) |
| ostfp-manifest | 200 | [Diagrama](ostfp-manifest.md) |
| package-evidence | 17 | [Diagrama](package-evidence.md) |
| portable-dsp | 292 | [Diagrama](portable-dsp.md) |
| production | 480 | [Diagrama](production.md) |
| reproducibility | 310 | [Diagrama](reproducibility.md) |
| session-snapshot | 21 | [Diagrama](session-snapshot.md) |

## Esquemas heredados e históricos del archivo 5.4 fijado

| Esquema | Nodos | Diagrama |
|---|---:|---|
| ostf-4.3.0 | 1480 | [Diagrama](ostf-4.3.0.md) |
| ostf-5.0.0 | 1480 | [Diagrama](ostf-5.0.0.md) |
| ostf-5.1.0 | 1655 | [Diagrama](ostf-5.1.0.md) |
| ostf-5.2.0 | 1659 | [Diagrama](ostf-5.2.0.md) |
| ostf-5.3.0 | 1659 | [Diagrama](ostf-5.3.0.md) |
| ostf-5.4.0 | 1659 | [Diagrama](ostf-5.4.0.md) |
| ostf-audio-model-1.0 | 517 | [Diagrama](ostf-audio-model-1.0.md) |
| ostf-common-1.0 | 49 | [Diagrama](ostf-common-1.0.md) |
| ostf-distributed-session-0.2 | 185 | [Diagrama](ostf-distributed-session-0.2.md) |
| ostf-distributed-session-0.3 | 185 | [Diagrama](ostf-distributed-session-0.3.md) |
| ostf-distributed-session-0.4 | 185 | [Diagrama](ostf-distributed-session-0.4.md) |
| ostf-distributed-session-0.5 | 185 | [Diagrama](ostf-distributed-session-0.5.md) |
| ostf-distributed-session-0.6 | 185 | [Diagrama](ostf-distributed-session-0.6.md) |
| ostf-distributed-session-0.7 | 185 | [Diagrama](ostf-distributed-session-0.7.md) |
| ostf-efficient-exchange-1.0 | 319 | [Diagrama](ostf-efficient-exchange-1.0.md) |
| ostf-generation-exchange-1.0 | 234 | [Diagrama](ostf-generation-exchange-1.0.md) |
| ostf-generation-exchange-1.1 | 234 | [Diagrama](ostf-generation-exchange-1.1.md) |
| ostf-generative-music-1.0 | 587 | [Diagrama](ostf-generative-music-1.0.md) |
| ostf-generative-music-1.1 | 587 | [Diagrama](ostf-generative-music-1.1.md) |
| ostf-implementation-profile-1.0 | 110 | [Diagrama](ostf-implementation-profile-1.0.md) |
| ostf-interchange-1.0 | 96 | [Diagrama](ostf-interchange-1.0.md) |
| ostf-lite-1.0 | 93 | [Diagrama](ostf-lite-1.0.md) |
| ostf-musical-expression-1.0 | 176 | [Diagrama](ostf-musical-expression-1.0.md) |
| ostf-musical-model-1.0 | 97 | [Diagrama](ostf-musical-model-1.0.md) |
| ostf-notation-1.0 | 569 | [Diagrama](ostf-notation-1.0.md) |
| ostf-package-manifest-1.0 | 61 | [Diagrama](ostf-package-manifest-1.0.md) |
| ostf-package-manifest-1.1 | 128 | [Diagrama](ostf-package-manifest-1.1.md) |
| ostf-package-manifest-1.2 | 147 | [Diagrama](ostf-package-manifest-1.2.md) |
| ostf-package-manifest-1.3 | 210 | [Diagrama](ostf-package-manifest-1.3.md) |
| ostf-package-manifest-1.4 | 383 | [Diagrama](ostf-package-manifest-1.4.md) |
| ostf-plugin-context-1.0 | 131 | [Diagrama](ostf-plugin-context-1.0.md) |
| ostf-plugin-context-1.1 | 163 | [Diagrama](ostf-plugin-context-1.1.md) |
| ostf-plugin-context-1.2 | 163 | [Diagrama](ostf-plugin-context-1.2.md) |
| ostf-plugin-context-1.3 | 163 | [Diagrama](ostf-plugin-context-1.3.md) |
| ostf-plugin-context-1.4 | 163 | [Diagrama](ostf-plugin-context-1.4.md) |
| ostf-portable-dsp-1.0 | 292 | [Diagrama](ostf-portable-dsp-1.0.md) |
| ostf-production-session-0.2 | 171 | [Diagrama](ostf-production-session-0.2.md) |
| ostf-production-session-0.3 | 278 | [Diagrama](ostf-production-session-0.3.md) |
| ostf-production-session-0.4 | 460 | [Diagrama](ostf-production-session-0.4.md) |
| ostf-production-session-0.5 | 461 | [Diagrama](ostf-production-session-0.5.md) |
| ostf-production-session-0.6 | 461 | [Diagrama](ostf-production-session-0.6.md) |
| ostf-production-session-0.7 | 480 | [Diagrama](ostf-production-session-0.7.md) |
| ostf-reproducibility-1.0 | 310 | [Diagrama](ostf-reproducibility-1.0.md) |
| ostf-special-tracks-1.0 | 68 | [Diagrama](ostf-special-tracks-1.0.md) |

## Borradores de desarrollo y sus dependencias

Los diagramas Draft 1 documentan propuestas e historial. Para datos de una edición publicada, consulte sus esquemas oficiales.

| Esquema | Nodos | Diagrama |
|---|---:|---|
| native-audio-model.draft-1 | 526 | [Diagrama](native-audio-model.draft-1.md) |
| native-core.draft-1 | 1659 | [Diagrama](native-core.draft-1.md) |
| native-evidence.draft-1 | 29 | [Diagrama](native-evidence.draft-1.md) |
| native-expression.draft-1 | 180 | [Diagrama](native-expression.draft-1.md) |
| native-generation-outcome.draft-1 | 8 | [Diagrama](native-generation-outcome.draft-1.md) |
| native-generation-request.draft-1 | 16 | [Diagrama](native-generation-request.draft-1.md) |
| native-migration-history.draft-1 | 15 | [Diagrama](native-migration-history.draft-1.md) |
| native-ostfp-manifest.draft-1 | 144 | [Diagrama](native-ostfp-manifest.draft-1.md) |
| native-package-evidence.draft-1 | 17 | [Diagrama](native-package-evidence.draft-1.md) |
| native-portable-dsp.draft-1 | 299 | [Diagrama](native-portable-dsp.draft-1.md) |
| native-production.draft-1 | 480 | [Diagrama](native-production.draft-1.md) |
| native-session-event.draft-1 | 45 | [Diagrama](native-session-event.draft-1.md) |
| native-session-snapshot.draft-1 | 21 | [Diagrama](native-session-snapshot.draft-1.md) |

<details><summary>Regenerar al actualizar un esquema</summary>

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs artifacts/schema-layout-new --candidate-public-layout
node tools/build_schema_tree_atlas.mjs artifacts/schema-layout-new artifacts/schema-atlas-new
node tools/build_native_draft_schemas.mjs artifacts/schema-drafts-new
node tools/build_schema_tree_images.mjs artifacts/schema-atlas-new artifacts/schema-drafts-new artifacts/schema-images-new
```

Use directorios nuevos, añada al catálogo las traducciones de los textos nuevos y revise los diagramas antes de copiarlos aquí.

</details>
