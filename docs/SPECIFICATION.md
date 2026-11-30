# Open Song Timeline Format — specification / 規格案内

[![English](images/nav/lang-en.svg)](read/en/docs/SPECIFICATION.md) [![日本語](images/nav/lang-ja.svg)](read/ja/docs/SPECIFICATION.md) [![Español](images/nav/lang-es.svg)](read/es/docs/SPECIFICATION.md) [![简体中文](images/nav/lang-zh.svg)](read/zh/docs/SPECIFICATION.md)

[Read the consonant before a note](guides/en/score.md#phoneme-window) · [Read the lyrics for a selected vocal passage](guides/en/score.md#lyric-window)

[図で見るOSTFの全体像 / Ecosystem map](OVERVIEW.md)

**Current published edition / 最新正式版　[OSTF 6.0.0](../spec/6.0/SPECIFICATION.md)**

OSTF 6.0には、この版で追加・拡張した規則と、OSTF 5.4から意味を保って継承した規則が含まれます。 [OSTF 6.0で追加・拡張した機能と、5.4から継承した機能の読み方](OVERVIEW.ja.md#edition-and-file-versions)

CoreのVisitによる演奏順とトラック別の固定・無音は、既刊6.0.0のD6-104と継承するPerformance Planの規則で読めます。SDK 0.5.0の実行例に、同じ曲を2回演奏したときの違いを示しました。 [規格と演奏図](guides/ja/score.md#visit-parts)

| 用途 / Purpose | 読む資料 / Open |
|---|---|
| 規格本文 / Read the standard | [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md) — 6.0採用条項、原典との優先順位、実装時の読み方。 |
| 全項目をオフラインで検索 / Browse schema fields offline | [正式規格ZIP / Download specification](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip) — 展開後の `reference/index.html` から各定義・制約へ進めます。 |
| 5.4から継承する仕様 / Inherited rules | [19系列の対応表 / Compatibility](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [5.4統合規範](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.md) · [日本語マニュアル](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.ja.md) · [5.4パラメーター索引](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/PARAMETER_REFERENCE.md) |
| 実ファイルを開く / Explore songs | [楽曲・プロジェクト・試聴音源 / Sample library](../examples/README.md) |
| SDKで実装する / Use the SDK | [言語別SDK](../sdk/README.md) · [公開API](../sdk/API_REFERENCE.md) · [操作別の対応範囲](SDK_COVERAGE_PLAN.md) |

For offline reading of the inherited chapters, extract the [pinned 5.4 distribution](../baseline/OSTF_5.4.0_GitHub_Release.zip) and open its `docs/SPECIFICATION.md`. Apply the amendments listed in the 6.0.0 specification. The edition and the SDK follow independent version histories.

5.4の継承章は原典ZIPでも読めます。構造・意味の変更箇所は6.0.0本文が指定します。各SDKが対応する操作はSDK対応表で確認できます。
