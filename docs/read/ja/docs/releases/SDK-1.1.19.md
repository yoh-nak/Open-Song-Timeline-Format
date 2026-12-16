# OSTF SDK 1.1.19

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.19.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.19.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.19.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.19.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.19.md)



SDK 1.1.19はOSTF 6.0.0に対応する公開候補です。SDK 1.0の安定した9操作と既存のネイティブABIの版を引き継ぎます。

OSTFPの受け取り例は、ネイティブの保存状態と代替音声の受け渡し可否を個別に確認します。状態復元の失敗が報告された場合は、照合済みWAVを受け渡せます。CLAPの参照例は、保存順に静的ゲインを検証し、審査済みの外部プリセットを各デバイスの状態と照合します。独立ホストのWAVはプロジェクト上の配置を含めて確認します。

ネイティブ圧縮器は、検出エンベロープが下限以下のときにゲインを再利用します。Windowsの参照試験で、変更前後の共通ステレオ素材のPCMが一致することを確認し、コールバック時間も別に測定しました。

正式公開は、同じ候補コミットでWindows、Ubuntu、macOSの配布と互換性の結果を照合してから行います。

[導入ガイド](../SDK_ADOPTION.md) · [SDK対応範囲](../../../../../sdk/SCOPE.json) · [APIリファレンス](../../sdk/API_REFERENCE.md) · [SDK 1.1.18公開証跡](../../../../releases/receipts/SDK-1.1.18.json)
