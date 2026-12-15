# OSTF SDK 1.1.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.1.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.1.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.1.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.1.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.1.md)



このパッチ版はOSTF 6.0.0を使用し、SDK 1.0の9つの安定操作を継承します。JavaScriptとPythonの参照ホストは、利用者が必須プリセットと録音ファイルを選んだ後、OSTFPの操作可否を再判定できます。各ホストは指定されたアーカイブのハッシュを照合し、操作ごとに最新の判定を返します。

共通の受入素材で、素材の欠落、変更、復旧、許可の取り消し、古いアーカイブの指定、ローカルファイルの読み込み失敗を確認します。既存のPackage C ABI参照リーダーでも、同じ素材の診断と原本の同一性を照合します。編集、保存済み音声の試聴、オフラインレンダー、リアルタイム処理には、それぞれの検査が必要です。

配布物はNode.js向けのnpmアーカイブ、Python wheel、規格版ソースZIP、検証記録です。公開前にWindows、macOS、Ubuntuの配布検証を完了しました。参照ホストとネイティブ連携には、資料に記載したプレビュー範囲が適用されます。

[SDK 範囲](../../../../../sdk/SCOPE.json) · [採用ガイド](../SDK_ADOPTION.md) · [API 参照](../../../../../sdk/reference/README.ja.md) · [ライセンス方針](../../LICENSE-POLICY.md)

[GitHubリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.1) · [公開証跡](../../../../releases/receipts/SDK-1.1.1.json)
