# OSTF JSON構造の全項目図

[![English](../../nav/lang-en.svg)](../README.md) [![日本語](../../nav/lang-ja.svg)](../ja/README.md) [![Español](../../nav/lang-es.svg)](../es/README.md) [![简体中文](../../nav/lang-zh.svg)](../zh/README.md)

番号をたどるとオブジェクト、配列、共通定義のつながりを読めます。矢印は参照先のファイル名と項目番号を示します。JSONのキー・制約値・参照パスは原文表記です。

図中の説明・タイトル・コメントは機械翻訳を含む参考訳です。原文は同じ項目の [EN] に併記しています。

[JSONスキーマの参照関係](schema-map.md) · [OSTF Tools草案のJSONメッセージ](tools-messages.md)

## 形式の系統別に網羅範囲を確認

形式の系統は規格の一覧に準拠します。OSTFPはZIPコンテナーで、収録文書や素材を確認するJSONはManifestです。OSTF Toolsなどには実行時のメッセージもあります。

図はスキーマで定義した全項目とTools草案のJSONメッセージを示します。任意の拡張データ、音声などのバイナリ、将来設計だけの形式には列挙できる共通JSON項目がありません。

| 形式の系統 | 現行規格の参照先 | 5.4の固定参照先 |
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

## スキーマ内のJSONの入口

- [OSTF-Plugin-Context](ostf-plugin-context-1.4.md)
- [OSTF-Generation-Exchange](ostf-generation-exchange-1.1.md)
- [OSTF-Implementation-Profile](ostf-implementation-profile-1.0.md)
- [OSTF-Lite](ostf-lite-1.0.md)
- [OSTF-Lite-Conversion-Report](ostf-lite-1.0.md) · **[61]** /$defs/ConversionReport
- [OSTF-Efficient-Exchange](ostf-efficient-exchange-1.0.md)
- [OSTF-Transfer-Inventory](ostf-efficient-exchange-1.0.md) · **[84]** /$defs/Inventory

## OSTF 6.0のスキーマ

| スキーマ | 項目数 | 全項目図 |
|---|---:|---|
| audio-model | 526 | [全項目図](audio-model.md) |
| core | 1659 | [全項目図](core.md) |
| distributed-session | 185 | [全項目図](distributed-session.md) |
| evidence | 13 | [全項目図](evidence.md) |
| expression | 176 | [全項目図](expression.md) |
| generative-music | 587 | [全項目図](generative-music.md) |
| migration-history | 15 | [全項目図](migration-history.md) |
| ostfp-manifest | 200 | [全項目図](ostfp-manifest.md) |
| package-evidence | 17 | [全項目図](package-evidence.md) |
| portable-dsp | 292 | [全項目図](portable-dsp.md) |
| production | 480 | [全項目図](production.md) |
| reproducibility | 310 | [全項目図](reproducibility.md) |
| session-snapshot | 21 | [全項目図](session-snapshot.md) |

## 固定した5.4配布版の継承・旧版スキーマ

| スキーマ | 項目数 | 全項目図 |
|---|---:|---|
| ostf-4.3.0 | 1480 | [全項目図](ostf-4.3.0.md) |
| ostf-5.0.0 | 1480 | [全項目図](ostf-5.0.0.md) |
| ostf-5.1.0 | 1655 | [全項目図](ostf-5.1.0.md) |
| ostf-5.2.0 | 1659 | [全項目図](ostf-5.2.0.md) |
| ostf-5.3.0 | 1659 | [全項目図](ostf-5.3.0.md) |
| ostf-5.4.0 | 1659 | [全項目図](ostf-5.4.0.md) |
| ostf-audio-model-1.0 | 517 | [全項目図](ostf-audio-model-1.0.md) |
| ostf-common-1.0 | 49 | [全項目図](ostf-common-1.0.md) |
| ostf-distributed-session-0.2 | 185 | [全項目図](ostf-distributed-session-0.2.md) |
| ostf-distributed-session-0.3 | 185 | [全項目図](ostf-distributed-session-0.3.md) |
| ostf-distributed-session-0.4 | 185 | [全項目図](ostf-distributed-session-0.4.md) |
| ostf-distributed-session-0.5 | 185 | [全項目図](ostf-distributed-session-0.5.md) |
| ostf-distributed-session-0.6 | 185 | [全項目図](ostf-distributed-session-0.6.md) |
| ostf-distributed-session-0.7 | 185 | [全項目図](ostf-distributed-session-0.7.md) |
| ostf-efficient-exchange-1.0 | 319 | [全項目図](ostf-efficient-exchange-1.0.md) |
| ostf-generation-exchange-1.0 | 234 | [全項目図](ostf-generation-exchange-1.0.md) |
| ostf-generation-exchange-1.1 | 234 | [全項目図](ostf-generation-exchange-1.1.md) |
| ostf-generative-music-1.0 | 587 | [全項目図](ostf-generative-music-1.0.md) |
| ostf-generative-music-1.1 | 587 | [全項目図](ostf-generative-music-1.1.md) |
| ostf-implementation-profile-1.0 | 110 | [全項目図](ostf-implementation-profile-1.0.md) |
| ostf-interchange-1.0 | 96 | [全項目図](ostf-interchange-1.0.md) |
| ostf-lite-1.0 | 93 | [全項目図](ostf-lite-1.0.md) |
| ostf-musical-expression-1.0 | 176 | [全項目図](ostf-musical-expression-1.0.md) |
| ostf-musical-model-1.0 | 97 | [全項目図](ostf-musical-model-1.0.md) |
| ostf-notation-1.0 | 569 | [全項目図](ostf-notation-1.0.md) |
| ostf-package-manifest-1.0 | 61 | [全項目図](ostf-package-manifest-1.0.md) |
| ostf-package-manifest-1.1 | 128 | [全項目図](ostf-package-manifest-1.1.md) |
| ostf-package-manifest-1.2 | 147 | [全項目図](ostf-package-manifest-1.2.md) |
| ostf-package-manifest-1.3 | 210 | [全項目図](ostf-package-manifest-1.3.md) |
| ostf-package-manifest-1.4 | 383 | [全項目図](ostf-package-manifest-1.4.md) |
| ostf-plugin-context-1.0 | 131 | [全項目図](ostf-plugin-context-1.0.md) |
| ostf-plugin-context-1.1 | 163 | [全項目図](ostf-plugin-context-1.1.md) |
| ostf-plugin-context-1.2 | 163 | [全項目図](ostf-plugin-context-1.2.md) |
| ostf-plugin-context-1.3 | 163 | [全項目図](ostf-plugin-context-1.3.md) |
| ostf-plugin-context-1.4 | 163 | [全項目図](ostf-plugin-context-1.4.md) |
| ostf-portable-dsp-1.0 | 292 | [全項目図](ostf-portable-dsp-1.0.md) |
| ostf-production-session-0.2 | 171 | [全項目図](ostf-production-session-0.2.md) |
| ostf-production-session-0.3 | 278 | [全項目図](ostf-production-session-0.3.md) |
| ostf-production-session-0.4 | 460 | [全項目図](ostf-production-session-0.4.md) |
| ostf-production-session-0.5 | 461 | [全項目図](ostf-production-session-0.5.md) |
| ostf-production-session-0.6 | 461 | [全項目図](ostf-production-session-0.6.md) |
| ostf-production-session-0.7 | 480 | [全項目図](ostf-production-session-0.7.md) |
| ostf-reproducibility-1.0 | 310 | [全項目図](ostf-reproducibility-1.0.md) |
| ostf-special-tracks-1.0 | 68 | [全項目図](ostf-special-tracks-1.0.md) |

## 開発草案と参照先

Draft 1の図は開発経緯と提案を示します。正式なファイルの実装には公開版のスキーマを参照してください。

| スキーマ | 項目数 | 全項目図 |
|---|---:|---|
| native-audio-model.draft-1 | 526 | [全項目図](native-audio-model.draft-1.md) |
| native-core.draft-1 | 1659 | [全項目図](native-core.draft-1.md) |
| native-evidence.draft-1 | 29 | [全項目図](native-evidence.draft-1.md) |
| native-expression.draft-1 | 180 | [全項目図](native-expression.draft-1.md) |
| native-generation-outcome.draft-1 | 8 | [全項目図](native-generation-outcome.draft-1.md) |
| native-generation-request.draft-1 | 16 | [全項目図](native-generation-request.draft-1.md) |
| native-migration-history.draft-1 | 15 | [全項目図](native-migration-history.draft-1.md) |
| native-ostfp-manifest.draft-1 | 144 | [全項目図](native-ostfp-manifest.draft-1.md) |
| native-package-evidence.draft-1 | 17 | [全項目図](native-package-evidence.draft-1.md) |
| native-portable-dsp.draft-1 | 299 | [全項目図](native-portable-dsp.draft-1.md) |
| native-production.draft-1 | 480 | [全項目図](native-production.draft-1.md) |
| native-session-event.draft-1 | 45 | [全項目図](native-session-event.draft-1.md) |
| native-session-snapshot.draft-1 | 21 | [全項目図](native-session-snapshot.draft-1.md) |

<details><summary>仕様更新時の再生成手順</summary>

```sh
python tools/bootstrap_baseline.py
node tools/build_native_draft_schemas.mjs artifacts/schema-layout-new --candidate-public-layout
node tools/build_schema_tree_atlas.mjs artifacts/schema-layout-new artifacts/schema-atlas-new
node tools/build_native_draft_schemas.mjs artifacts/schema-drafts-new
node tools/build_schema_tree_images.mjs artifacts/schema-atlas-new artifacts/schema-drafts-new artifacts/schema-images-new
```

新しい出力先を使い、説明文が増えたら翻訳カタログも更新したうえで、図の差分を確認して掲載します。

</details>
