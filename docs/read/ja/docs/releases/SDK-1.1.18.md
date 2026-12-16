# OSTF SDK 1.1.18

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.18.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.18.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.18.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.18.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.18.md)



SDK 1.1.18はOSTF 6.0.0に対応する正式リリースです。SDK 1.0の安定した9操作と既存のネイティブABIの版を引き継ぎます。

OSTFPを開く際、C・Python・JavaScriptは不正な承認宣言、IDの重複・衝突、SHA-256の形式違反について、素材IDとManifest内の位置を返します。有効なハッシュとの不一致と、必須素材の欠落はそれぞれ別の診断になります。ホストは修正済みアーカイブを確認して必要な素材を渡し、操作の可否を再検査できます。

Windowsの受入試験では、不正な宣言8件、任意プリセットの4状態、複数の問題が混在する復旧手順を照合しました。アーカイブとスコアのバイト列保持、古いアーカイブ識別情報の拒否、既存Cクライアントによる不正なSHA-256の拒否を確認しました。

タグ付けしたコミットで、Windows・Ubuntu・macOSの配布とネイティブ受入が通過しました。公開配布物8点のサイズとSHA-256は検証結果と一致しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.18) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49874943241) · [公開証跡](../../../../releases/receipts/SDK-1.1.18.json) · [外部素材の受入証跡](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.18/OSTFP-external-asset-acceptance.json)

[導入ガイド](../SDK_ADOPTION.md) · [SDK対応範囲](../../../../../sdk/SCOPE.json) · [APIリファレンス](../../sdk/API_REFERENCE.md) · [SDK 1.1.17公開証跡](../../../../releases/receipts/SDK-1.1.17.json)
