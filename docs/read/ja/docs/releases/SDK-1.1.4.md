# OSTF SDK 1.1.4

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.4.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.4.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.4.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.4.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.4.md)



SDK 1.1.4はSDK 1.0の安定操作を引き継ぎ、OSTF 6.0.0を使用します。

対象版のベロシティ書き込みAPIは、外部素材の復旧後に承認したスコアを保存候補として生成できます。元のアーカイブ、利用を許可された素材、レビュー済みの結果を照合します。Python参照ホストの例でプレビュー、SQLiteへの保存、再読込、Undoを確認できます。提案の変更や競合する保存は拒否します。

WindowsのDAW試験ではPython SDKへのブリッジを使い、承認したベロシティをDAW内のMIDIへ適用しました。編集後とUndo後のプロジェクトは、再読込してもそれぞれのMIDIを保持しました。この素材復旧後の編集手順はプレビューです。

Gain CLAPはx86-64で処理中のサブノーマル値をゼロとして扱います。コールバック試験では処理後のサンプルと、成功時・エラー時のホスト側の浮動小数点設定の復元を確認します。独立検証器での時間測定は別に行います。

[SDK 範囲](../../../../../sdk/SCOPE.json) · [採用ガイド](../SDK_ADOPTION.md) · [API 参照](../../../../../sdk/reference/README.ja.md)

[GitHubリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [公開証跡](../../../../releases/receipts/SDK-1.1.4.json)
