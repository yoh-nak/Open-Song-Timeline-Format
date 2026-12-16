# OSTF SDK 1.1.14

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.14.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.14.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.14.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.14.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.14.md)



SDK 1.1.14はOSTF 6.0.0向けの互換パッチです。SDK 1.0の安定操作9件とパッケージスキーマ、両方のC ABIの版を引き継ぎます。

受信ホストは、評価済みの復旧WAVやネイティブ状態を、プロジェクト、素材、受信側一覧、出力の各バイト列に結び付けられます。PythonとJavaScriptの参照例は古い承認を出力前に拒否します。

再生の参照ホストは承認とUndoを保存済みプロジェクトの改訂に結び付けます。Windowsの実DAWでは適用時と別プロセスでの再読込時にマスター出力が一致し、DAWのUndoでクリップを取り除くと出力は無音の許容差内に収まりました。

オフラインの参照例は48 kHzと96 kHzで検証しました。独立DAWの収録対象は48 kHzのマスターコールバックです。機器への出力と実行時コールバックの安全性には個別の受入条件を適用します。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入が通過しました。公開配布物7点のサイズとSHA-256は検証結果と一致しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548) · [公開証跡](../../../../releases/receipts/SDK-1.1.14.json)

[実測収録](../../../../../examples/sdk/fixtures/retained-revision-host-pcm.zip) · [採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [API 参照](../../../../../sdk/reference/README.ja.md)
