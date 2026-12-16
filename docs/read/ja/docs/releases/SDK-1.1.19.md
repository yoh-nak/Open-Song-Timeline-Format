# OSTF SDK 1.1.19

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.19.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.19.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.19.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.19.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.19.md)



SDK 1.1.19はOSTF 6.0.0に対応する正式リリースです。SDK 1.0の安定した9操作と既存のネイティブABIの版を引き継ぎます。

OSTFPの受け取り例は、ネイティブの保存状態と代替音声の受け渡し可否を個別に確認します。状態復元の失敗が報告された場合は、照合済みWAVを受け渡せます。CLAPの参照例は、保存順に静的ゲインを検証し、審査済みの外部プリセットを各デバイスの状態と照合します。独立ホストのWAVはプロジェクト上の配置を含めて確認します。

ネイティブ圧縮器は、検出エンベロープが下限以下のときにゲインを再利用します。Windowsの参照試験で、変更前後の共通ステレオ素材のPCMが一致することを確認し、コールバック時間も別に測定しました。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入が通過しました。公開配布物8点のサイズとSHA-256は検証結果と一致しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.19) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49907170452) · [公開証跡](../../../../releases/receipts/SDK-1.1.19.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.19/OSTFP-external-asset-acceptance.json)

[導入ガイド](../SDK_ADOPTION.md) · [SDK対応範囲](../../../../../sdk/SCOPE.json) · [APIリファレンス](../../sdk/API_REFERENCE.md) · [SDK 1.1.18公開証跡](../../../../releases/receipts/SDK-1.1.18.json)
