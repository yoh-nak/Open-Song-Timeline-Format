# OSTF JSON 结构全字段图

[![English](../../nav/lang-en.svg)](../README.md) [![日本語](../../nav/lang-ja.svg)](../ja/README.md) [![Español](../../nav/lang-es.svg)](../es/README.md) [![简体中文](../../nav/lang-zh.svg)](../zh/README.md)

沿着编号可查看对象、数组及架构定义之间的连接。箭头标出目标文件和行号。JSON 键、约束值和引用路径沿用原文。

说明、标题和注释包含辅助机器翻译。原文在同一行内标为 [EN]。

[JSON 架构间的引用关系](schema-map.md) · [OSTF Tools 草案的 JSON 消息](tools-messages.md)

## 按格式系列查阅覆盖范围

格式系列表依据规范清单。OSTFP 是 ZIP 容器，Manifest 是其 JSON 入口。Tools 等领域还定义了运行时消息。

图中列出架构定义的字段及 Tools 草案的 JSON 消息。自由扩展内容、二进制素材和仅处于设计阶段的格式在此没有可枚举的通用 JSON 字段。

| 格式系列 | 现行规范绑定 | 固定的 5.4 绑定 |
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

## 架构中的 JSON 入口

- [OSTF-Plugin-Context](ostf-plugin-context-1.4.md)
- [OSTF-Generation-Exchange](ostf-generation-exchange-1.1.md)
- [OSTF-Implementation-Profile](ostf-implementation-profile-1.0.md)
- [OSTF-Lite](ostf-lite-1.0.md)
- [OSTF-Lite-Conversion-Report](ostf-lite-1.0.md) · **[61]** /$defs/ConversionReport
- [OSTF-Efficient-Exchange](ostf-efficient-exchange-1.0.md)
- [OSTF-Transfer-Inventory](ostf-efficient-exchange-1.0.md) · **[84]** /$defs/Inventory

## OSTF 6.0 架构

| 架构 | 节点数 | 完整字段图 |
|---|---:|---|
| audio-model | 526 | [完整字段图](audio-model.md) |
| core | 1659 | [完整字段图](core.md) |
| distributed-session | 185 | [完整字段图](distributed-session.md) |
| evidence | 13 | [完整字段图](evidence.md) |
| expression | 176 | [完整字段图](expression.md) |
| generative-music | 587 | [完整字段图](generative-music.md) |
| migration-history | 15 | [完整字段图](migration-history.md) |
| ostfp-manifest | 200 | [完整字段图](ostfp-manifest.md) |
| package-evidence | 17 | [完整字段图](package-evidence.md) |
| portable-dsp | 292 | [完整字段图](portable-dsp.md) |
| production | 480 | [完整字段图](production.md) |
| reproducibility | 310 | [完整字段图](reproducibility.md) |
| session-snapshot | 21 | [完整字段图](session-snapshot.md) |

## 固定的 5.4 归档中的继承及历史架构

| 架构 | 节点数 | 完整字段图 |
|---|---:|---|
| ostf-4.3.0 | 1480 | [完整字段图](ostf-4.3.0.md) |
| ostf-5.0.0 | 1480 | [完整字段图](ostf-5.0.0.md) |
| ostf-5.1.0 | 1655 | [完整字段图](ostf-5.1.0.md) |
| ostf-5.2.0 | 1659 | [完整字段图](ostf-5.2.0.md) |
| ostf-5.3.0 | 1659 | [完整字段图](ostf-5.3.0.md) |
| ostf-5.4.0 | 1659 | [完整字段图](ostf-5.4.0.md) |
| ostf-audio-model-1.0 | 517 | [完整字段图](ostf-audio-model-1.0.md) |
| ostf-common-1.0 | 49 | [完整字段图](ostf-common-1.0.md) |
| ostf-distributed-session-0.2 | 185 | [完整字段图](ostf-distributed-session-0.2.md) |
| ostf-distributed-session-0.3 | 185 | [完整字段图](ostf-distributed-session-0.3.md) |
| ostf-distributed-session-0.4 | 185 | [完整字段图](ostf-distributed-session-0.4.md) |
| ostf-distributed-session-0.5 | 185 | [完整字段图](ostf-distributed-session-0.5.md) |
| ostf-distributed-session-0.6 | 185 | [完整字段图](ostf-distributed-session-0.6.md) |
| ostf-distributed-session-0.7 | 185 | [完整字段图](ostf-distributed-session-0.7.md) |
| ostf-efficient-exchange-1.0 | 319 | [完整字段图](ostf-efficient-exchange-1.0.md) |
| ostf-generation-exchange-1.0 | 234 | [完整字段图](ostf-generation-exchange-1.0.md) |
| ostf-generation-exchange-1.1 | 234 | [完整字段图](ostf-generation-exchange-1.1.md) |
| ostf-generative-music-1.0 | 587 | [完整字段图](ostf-generative-music-1.0.md) |
| ostf-generative-music-1.1 | 587 | [完整字段图](ostf-generative-music-1.1.md) |
| ostf-implementation-profile-1.0 | 110 | [完整字段图](ostf-implementation-profile-1.0.md) |
| ostf-interchange-1.0 | 96 | [完整字段图](ostf-interchange-1.0.md) |
| ostf-lite-1.0 | 93 | [完整字段图](ostf-lite-1.0.md) |
| ostf-musical-expression-1.0 | 176 | [完整字段图](ostf-musical-expression-1.0.md) |
| ostf-musical-model-1.0 | 97 | [完整字段图](ostf-musical-model-1.0.md) |
| ostf-notation-1.0 | 569 | [完整字段图](ostf-notation-1.0.md) |
| ostf-package-manifest-1.0 | 61 | [完整字段图](ostf-package-manifest-1.0.md) |
| ostf-package-manifest-1.1 | 128 | [完整字段图](ostf-package-manifest-1.1.md) |
| ostf-package-manifest-1.2 | 147 | [完整字段图](ostf-package-manifest-1.2.md) |
| ostf-package-manifest-1.3 | 210 | [完整字段图](ostf-package-manifest-1.3.md) |
| ostf-package-manifest-1.4 | 383 | [完整字段图](ostf-package-manifest-1.4.md) |
| ostf-plugin-context-1.0 | 131 | [完整字段图](ostf-plugin-context-1.0.md) |
| ostf-plugin-context-1.1 | 163 | [完整字段图](ostf-plugin-context-1.1.md) |
| ostf-plugin-context-1.2 | 163 | [完整字段图](ostf-plugin-context-1.2.md) |
| ostf-plugin-context-1.3 | 163 | [完整字段图](ostf-plugin-context-1.3.md) |
| ostf-plugin-context-1.4 | 163 | [完整字段图](ostf-plugin-context-1.4.md) |
| ostf-portable-dsp-1.0 | 292 | [完整字段图](ostf-portable-dsp-1.0.md) |
| ostf-production-session-0.2 | 171 | [完整字段图](ostf-production-session-0.2.md) |
| ostf-production-session-0.3 | 278 | [完整字段图](ostf-production-session-0.3.md) |
| ostf-production-session-0.4 | 460 | [完整字段图](ostf-production-session-0.4.md) |
| ostf-production-session-0.5 | 461 | [完整字段图](ostf-production-session-0.5.md) |
| ostf-production-session-0.6 | 461 | [完整字段图](ostf-production-session-0.6.md) |
| ostf-production-session-0.7 | 480 | [完整字段图](ostf-production-session-0.7.md) |
| ostf-reproducibility-1.0 | 310 | [完整字段图](ostf-reproducibility-1.0.md) |
| ostf-special-tracks-1.0 | 68 | [完整字段图](ostf-special-tracks-1.0.md) |

## 开发草案及其依赖

Draft 1 图记录开发历史和提案。实现正式版文件时，请查阅已发布的架构。

| 架构 | 节点数 | 完整字段图 |
|---|---:|---|
| native-audio-model.draft-1 | 526 | [完整字段图](native-audio-model.draft-1.md) |
| native-core.draft-1 | 1659 | [完整字段图](native-core.draft-1.md) |
| native-evidence.draft-1 | 29 | [完整字段图](native-evidence.draft-1.md) |
| native-expression.draft-1 | 180 | [完整字段图](native-expression.draft-1.md) |
| native-generation-outcome.draft-1 | 8 | [完整字段图](native-generation-outcome.draft-1.md) |
| native-generation-request.draft-1 | 16 | [完整字段图](native-generation-request.draft-1.md) |
| native-migration-history.draft-1 | 15 | [完整字段图](native-migration-history.draft-1.md) |
| native-ostfp-manifest.draft-1 | 144 | [完整字段图](native-ostfp-manifest.draft-1.md) |
| native-package-evidence.draft-1 | 17 | [完整字段图](native-package-evidence.draft-1.md) |
| native-portable-dsp.draft-1 | 299 | [完整字段图](native-portable-dsp.draft-1.md) |
| native-production.draft-1 | 480 | [完整字段图](native-production.draft-1.md) |
| native-session-event.draft-1 | 45 | [完整字段图](native-session-event.draft-1.md) |
| native-session-snapshot.draft-1 | 21 | [完整字段图](native-session-snapshot.draft-1.md) |

<details><summary>架构更新后重新生成</summary>

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs artifacts/schema-layout-new --candidate-public-layout
node tools/build_schema_tree_atlas.mjs artifacts/schema-layout-new artifacts/schema-atlas-new
node tools/build_native_draft_schemas.mjs artifacts/schema-drafts-new
node tools/build_schema_tree_images.mjs artifacts/schema-atlas-new artifacts/schema-drafts-new artifacts/schema-images-new
```

使用新输出目录，将新增说明加入翻译目录，审核图的变更后再替换此处的文件。

</details>
