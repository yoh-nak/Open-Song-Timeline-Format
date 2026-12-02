# OSTF JSON structure diagrams

[![English](../nav/lang-en.svg)](README.md) [![日本語](../nav/lang-ja.svg)](ja/README.md) [![Español](../nav/lang-es.svg)](es/README.md) [![简体中文](../nav/lang-zh.svg)](zh/README.md)

Follow the numbered rows to see how objects, arrays and schema definitions connect. Arrows give the filename and target row. JSON keys, constraint values and reference paths are shown as written.

English prose comes from the source schemas.

[Cross-file schema references](schema-map.md) · [OSTF Tools draft JSON messages](tools-messages.md)

## Coverage by format family

The family table follows the specification inventory. An OSTFP is a ZIP container; its JSON starts at the Manifest. Other areas, such as Tools, also define runtime messages.

These figures show schema-defined fields and the Tools draft JSON messages. Free-form extension payloads, binary media, and formats described only as future designs have no enumerable JSON fields here.

| Format family | Published binding | Pinned 5.4 binding |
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

## JSON entry points within schemas

- [OSTF-Plugin-Context](ostf-plugin-context-1.4.md)
- [OSTF-Generation-Exchange](ostf-generation-exchange-1.1.md)
- [OSTF-Implementation-Profile](ostf-implementation-profile-1.0.md)
- [OSTF-Lite](ostf-lite-1.0.md)
- [OSTF-Lite-Conversion-Report](ostf-lite-1.0.md) · **[61]** /$defs/ConversionReport
- [OSTF-Efficient-Exchange](ostf-efficient-exchange-1.0.md)
- [OSTF-Transfer-Inventory](ostf-efficient-exchange-1.0.md) · **[84]** /$defs/Inventory

## OSTF 6.0 schemas

| Schema | Nodes | Diagram |
|---|---:|---|
| audio-model | 526 | [Diagram](audio-model.md) |
| core | 1659 | [Diagram](core.md) |
| distributed-session | 185 | [Diagram](distributed-session.md) |
| evidence | 13 | [Diagram](evidence.md) |
| expression | 176 | [Diagram](expression.md) |
| generative-music | 587 | [Diagram](generative-music.md) |
| migration-history | 15 | [Diagram](migration-history.md) |
| ostfp-manifest | 200 | [Diagram](ostfp-manifest.md) |
| package-evidence | 17 | [Diagram](package-evidence.md) |
| portable-dsp | 292 | [Diagram](portable-dsp.md) |
| production | 480 | [Diagram](production.md) |
| reproducibility | 310 | [Diagram](reproducibility.md) |
| session-snapshot | 21 | [Diagram](session-snapshot.md) |

## Inherited and historical schemas from the pinned 5.4 archive

| Schema | Nodes | Diagram |
|---|---:|---|
| ostf-4.3.0 | 1480 | [Diagram](ostf-4.3.0.md) |
| ostf-5.0.0 | 1480 | [Diagram](ostf-5.0.0.md) |
| ostf-5.1.0 | 1655 | [Diagram](ostf-5.1.0.md) |
| ostf-5.2.0 | 1659 | [Diagram](ostf-5.2.0.md) |
| ostf-5.3.0 | 1659 | [Diagram](ostf-5.3.0.md) |
| ostf-5.4.0 | 1659 | [Diagram](ostf-5.4.0.md) |
| ostf-audio-model-1.0 | 517 | [Diagram](ostf-audio-model-1.0.md) |
| ostf-common-1.0 | 49 | [Diagram](ostf-common-1.0.md) |
| ostf-distributed-session-0.2 | 185 | [Diagram](ostf-distributed-session-0.2.md) |
| ostf-distributed-session-0.3 | 185 | [Diagram](ostf-distributed-session-0.3.md) |
| ostf-distributed-session-0.4 | 185 | [Diagram](ostf-distributed-session-0.4.md) |
| ostf-distributed-session-0.5 | 185 | [Diagram](ostf-distributed-session-0.5.md) |
| ostf-distributed-session-0.6 | 185 | [Diagram](ostf-distributed-session-0.6.md) |
| ostf-distributed-session-0.7 | 185 | [Diagram](ostf-distributed-session-0.7.md) |
| ostf-efficient-exchange-1.0 | 319 | [Diagram](ostf-efficient-exchange-1.0.md) |
| ostf-generation-exchange-1.0 | 234 | [Diagram](ostf-generation-exchange-1.0.md) |
| ostf-generation-exchange-1.1 | 234 | [Diagram](ostf-generation-exchange-1.1.md) |
| ostf-generative-music-1.0 | 587 | [Diagram](ostf-generative-music-1.0.md) |
| ostf-generative-music-1.1 | 587 | [Diagram](ostf-generative-music-1.1.md) |
| ostf-implementation-profile-1.0 | 110 | [Diagram](ostf-implementation-profile-1.0.md) |
| ostf-interchange-1.0 | 96 | [Diagram](ostf-interchange-1.0.md) |
| ostf-lite-1.0 | 93 | [Diagram](ostf-lite-1.0.md) |
| ostf-musical-expression-1.0 | 176 | [Diagram](ostf-musical-expression-1.0.md) |
| ostf-musical-model-1.0 | 97 | [Diagram](ostf-musical-model-1.0.md) |
| ostf-notation-1.0 | 569 | [Diagram](ostf-notation-1.0.md) |
| ostf-package-manifest-1.0 | 61 | [Diagram](ostf-package-manifest-1.0.md) |
| ostf-package-manifest-1.1 | 128 | [Diagram](ostf-package-manifest-1.1.md) |
| ostf-package-manifest-1.2 | 147 | [Diagram](ostf-package-manifest-1.2.md) |
| ostf-package-manifest-1.3 | 210 | [Diagram](ostf-package-manifest-1.3.md) |
| ostf-package-manifest-1.4 | 383 | [Diagram](ostf-package-manifest-1.4.md) |
| ostf-plugin-context-1.0 | 131 | [Diagram](ostf-plugin-context-1.0.md) |
| ostf-plugin-context-1.1 | 163 | [Diagram](ostf-plugin-context-1.1.md) |
| ostf-plugin-context-1.2 | 163 | [Diagram](ostf-plugin-context-1.2.md) |
| ostf-plugin-context-1.3 | 163 | [Diagram](ostf-plugin-context-1.3.md) |
| ostf-plugin-context-1.4 | 163 | [Diagram](ostf-plugin-context-1.4.md) |
| ostf-portable-dsp-1.0 | 292 | [Diagram](ostf-portable-dsp-1.0.md) |
| ostf-production-session-0.2 | 171 | [Diagram](ostf-production-session-0.2.md) |
| ostf-production-session-0.3 | 278 | [Diagram](ostf-production-session-0.3.md) |
| ostf-production-session-0.4 | 460 | [Diagram](ostf-production-session-0.4.md) |
| ostf-production-session-0.5 | 461 | [Diagram](ostf-production-session-0.5.md) |
| ostf-production-session-0.6 | 461 | [Diagram](ostf-production-session-0.6.md) |
| ostf-production-session-0.7 | 480 | [Diagram](ostf-production-session-0.7.md) |
| ostf-reproducibility-1.0 | 310 | [Diagram](ostf-reproducibility-1.0.md) |
| ostf-special-tracks-1.0 | 68 | [Diagram](ostf-special-tracks-1.0.md) |

## Development drafts and their dependencies

Draft 1 diagrams record development history and proposals. Use the published schemas for released data.

| Schema | Nodes | Diagram |
|---|---:|---|
| native-audio-model.draft-1 | 526 | [Diagram](native-audio-model.draft-1.md) |
| native-core.draft-1 | 1659 | [Diagram](native-core.draft-1.md) |
| native-evidence.draft-1 | 29 | [Diagram](native-evidence.draft-1.md) |
| native-expression.draft-1 | 180 | [Diagram](native-expression.draft-1.md) |
| native-generation-outcome.draft-1 | 8 | [Diagram](native-generation-outcome.draft-1.md) |
| native-generation-request.draft-1 | 16 | [Diagram](native-generation-request.draft-1.md) |
| native-migration-history.draft-1 | 15 | [Diagram](native-migration-history.draft-1.md) |
| native-ostfp-manifest.draft-1 | 144 | [Diagram](native-ostfp-manifest.draft-1.md) |
| native-package-evidence.draft-1 | 17 | [Diagram](native-package-evidence.draft-1.md) |
| native-portable-dsp.draft-1 | 299 | [Diagram](native-portable-dsp.draft-1.md) |
| native-production.draft-1 | 480 | [Diagram](native-production.draft-1.md) |
| native-session-event.draft-1 | 45 | [Diagram](native-session-event.draft-1.md) |
| native-session-snapshot.draft-1 | 21 | [Diagram](native-session-snapshot.draft-1.md) |

<details><summary>Regenerate after a schema update</summary>

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs artifacts/schema-layout-new --candidate-public-layout
node tools/build_schema_tree_atlas.mjs artifacts/schema-layout-new artifacts/schema-atlas-new
node tools/build_native_draft_schemas.mjs artifacts/schema-drafts-new
node tools/build_schema_tree_images.mjs artifacts/schema-atlas-new artifacts/schema-drafts-new artifacts/schema-images-new
```

Use fresh output directories, add reader translations for new source prose in the catalogue, and review the updated diagrams before copying them here.

</details>
