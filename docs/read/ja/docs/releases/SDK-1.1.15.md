# OSTF SDK 1.1.15

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.15.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.15.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.15.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.15.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.15.md)



SDK 1.1.15はOSTF 6.0.0向けの互換パッチです。SDK 1.0で安定化した9操作、OSTFスキーマ、2つのネイティブC ABIの版を引き継ぎます。

Package C ABI 1に、確認済みのアーカイブのSHA-256を照合し、同じバイト列をその場で開く任意のプレビューAPIを追加します。承認が古い場合はZIPを解析したり素材を確認したりする前に開封を止め、原本をそのまま保全できます。

C、Python、JavaScriptは必須プリセットの欠落、同じ長さでのハッシュ不一致、古い開封承認、壊れたZIP、未対応のManifest宣言、埋め込みスコアの不一致を区別します。診断は実際のメンバーと項目を示します。埋め込みスコアの診断は前のC版から変わる場合があります。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入が通過しました。公開配布物7点のサイズとSHA-256は検証結果と一致しました。

WindowsでJavaScript CLIから新規出力するには、ハードリンクに対応したファイルシステムが必要です。1.1.15の配布物ではNTFSへの保存が成功し、exFATではリンクの作成が拒否されました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.15) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49766046306) · [公開証跡](../../../../releases/receipts/SDK-1.1.15.json)

[採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [API 参照](../../sdk/API_REFERENCE.md) · [SDK 1.1.14公開証跡](../../../../releases/receipts/SDK-1.1.14.json)
