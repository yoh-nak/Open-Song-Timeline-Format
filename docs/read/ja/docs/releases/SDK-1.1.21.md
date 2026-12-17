# OSTF SDK 1.1.21

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.21.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.21.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.21.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.21.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.21.md)



SDK 1.1.21はOSTF 6.0.0向けの正式リリースです。SDK 1.0の安定操作9件と既存のネイティブABI版を引き継ぎます。

Windowsの独立した2つの参照ホストで、必須プリセットの復旧後に同じOSTFPを開き直しました。ネイティブ状態と順序付きゲインオートメーションを、保存済み音声とは別に比較しました。48 kHzで再レンダーした音声の差はPCM24の1段階以内でした。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入が通過しました。公開配布物10点のサイズとSHA-256は検証結果と一致しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [公開証跡](../../../../releases/receipts/SDK-1.1.21.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [オフラインのプリセット復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [独立ホスト間のネイティブ復旧素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

単体のPortable DSP WAVプレビューにEQモーフィング、固定テンポのステレオ／ピンポンエコー、テープエコー、コーラス、フランジャー、ステレオフェイザー、トレモロ、オートパンを追加します。Windowsの待機診断には対象スレッドの観測と制御されたETW試験を追加します。独立ホストでの連続リアルタイム処理の安全性は未検証です。



[採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [API 参照](../../sdk/API_REFERENCE.md) · [SDK 1.1.20の公開証跡](../../../../releases/receipts/SDK-1.1.20.json)
