# OSTF SDK 1.1.16

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.16.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.16.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.16.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.16.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.16.md)



SDK 1.1.16はOSTF 6.0.0向けの正式リリースです。SDK 1.0の安定操作9件と既存のネイティブABIの改訂番号を引き継ぎます。

Package C ABI 1は、OSTFPの参照を照合したあと、保存済み音声の候補を特定できます。所属とミュートが整合する場合、保存時に採用されたコンプの実体化済み出力を報告します。試聴前に処理対象とデコーダーを別途確認します。未採用コンプの保存リージョンは候補の対象外です。

WindowsのPython ConverterはexFATに新規出力を保存し、既存ファイルを保護します。JavaScript Converterは出力先にハードリンク対応が必要な場合に、その理由を返します。

プレビューには、休符とタイを含む再編集可能な単体の単旋律スコアと、C++で倍音成分と打楽器的成分を分離する独立したオフライン例が含まれます。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入が通過しました。公開配布物7点のサイズとSHA-256は検証結果と一致しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.16) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49821492190) · [公開証跡](../../../../releases/receipts/SDK-1.1.16.json)

[採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [API 参照](../../sdk/API_REFERENCE.md) · [SDK 1.1.15公開照合記録](../../../../releases/receipts/SDK-1.1.15.json)
