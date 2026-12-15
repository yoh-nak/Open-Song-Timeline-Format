# OSTF SDK 1.1.5

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.5.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.5.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.5.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.5.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.5.md)



SDK 1.1.5はOSTF 6.0.0向けのパッチリリースです。SDK 1.0の安定操作を引き継ぎます。

JavaScriptとPythonの参照ホストは、必須の外部プリセットを復旧した後に、承認したベロシティ編集案を交換できます。両方とも保存前に原本とレビュー済みスコアを照合します。受入試験では同じバイト列のOSTFPを保存し、Undoで原本を復元します。素材復旧後の編集はプレビュー機能です。

インストラメントの受入検証では、保存前後に別プロセスで取得した2つのレンダーを比較できます。Windowsでは48 kHzのステレオ10,240フレームが再読込後も一致し、プリセット状態のバイト列も保持されました。

Portable DSPサイドチェインのホスト試験は、非正規化数を含む16ブロックを連続処理し、出力と呼び出し元の浮動小数点設定を確認します。独立validatorは警告や失敗時に生の結果を保持します。合格には従来の必須チェックをすべて通過する必要があります。

[SDK 範囲](../../../../../sdk/SCOPE.json) · [採用ガイド](../SDK_ADOPTION.md) · [API 参照](../../../../../sdk/reference/README.ja.md)

[GitHubリリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [公開証跡](../../../../releases/receipts/SDK-1.1.5.json)
