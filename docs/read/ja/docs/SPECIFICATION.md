<a id="open-song-timeline-format--specification--規格案内"></a>
# Open Song Timeline Format 規格案内

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SPECIFICATION.md) [![日本語](../../../images/nav/lang-ja.svg)](SPECIFICATION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SPECIFICATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/SPECIFICATION.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../SPECIFICATION.md)



[ノートより先に始まる子音を読む](../../../guides/ja/score.md#phoneme-window) · [選んだ区間のノートと歌詞を読む](../../../guides/ja/score.md#lyric-window)

[図で見るOSTFの全体像](../../../OVERVIEW.ja.md)

**最新の正式版 · [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md)**

OSTF 6.0には、この版で追加・拡張した規則と、OSTF 5.4から意味を保って継承した規則が含まれます。 [OSTF 6.0で追加・拡張した機能と、5.4から継承した機能の読み方](../../../OVERVIEW.ja.md#edition-and-file-versions)

CoreのVisitによる演奏順とトラック別の固定・無音は、既刊6.0.0のD6-104と継承するPerformance Planの規則で読めます。SDK 0.5.0の実行例に、同じ曲を2回演奏したときの違いを示しました。 [規格と演奏図](../../../guides/ja/score.md#visit-parts)

| 用途 | 読む資料 |
|---|---|
| 規格本文を読む | [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md)で採用条項、原典との優先順位、実装時の読み方を確認できます。 |
| 全項目をオフラインで調べる | [正式規格ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip)を展開し、`reference/index.html`から各定義・制約を閲覧できます。 |
| 5.4から継承する仕様を読む | [19系列の対応表](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [5.4統合規範](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.md) · [日本語マニュアル](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.ja.md) · [5.4パラメーター索引](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/PARAMETER_REFERENCE.md) |
| 実ファイルを開く | [楽曲・プロジェクト・試聴音源](../examples/README.md) |
| SDKで実装する | [言語別SDK](../sdk/README.md) · [公開API](../sdk/API_REFERENCE.md) · [操作別の対応範囲](SDK_COVERAGE_PLAN.md) |

5.4の継承章をオフラインで読むには、[固定版5.4の配布ZIP](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)を展開して`docs/SPECIFICATION.md`を開きます。6.0.0本文に示された修正条項を適用してください。規格とSDKの版は個別に管理します。

5.4の継承章は原典ZIPでも読めます。構造・意味の変更箇所は6.0.0本文が指定します。各SDKが対応する操作はSDK対応表で確認できます。
