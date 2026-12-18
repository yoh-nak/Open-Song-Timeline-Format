# OSTF SDK 1.1.25

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.25.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.25.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.25.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.25.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.25.md)



SDK 1.1.25はOSTF 6.0.0に対応する正式版です。SDK 1.0の安定した9操作と既存のネイティブABIの版を維持します。

OSTFPの開封診断は、素材の紐付けの欠落、重複、不整合を報告します。C、Python、JavaScriptでManifestの行と素材IDを返し、別途照合したスコア概要を参照できます。参照ホストでは必須外部素材の復旧と再読込後の再生も試験します。

記譜プレビューでは注意喚起の臨時記号、タイ、休符の分割・結合、長休符を扱います。D6-113はプレビューで試す開発版改訂です。公開済みの規格はOSTF 6.0.0です。

Windowsの参照ホストでは、再生中のシーク後のサイドチェーン音声を照合し、コールバックと待機の測定範囲を報告します。検証対象は試験したホストと経路です。PythonのIPA歌声合成例は内部試作です。

タグが指すコミットでWindows、Ubuntu、macOSの配布検証とネイティブ受入が通過しました。公開した6ファイルを再取得し、長さとSHA-256が記録と一致しました。OSTFPの受入アーカイブには、開封と復旧を再現する入力と期待する診断結果が入っています。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.25) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50201133115) · [公開証跡](../../../../releases/receipts/SDK-1.1.25.json)

[採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [SDK 1.1.24の公開照合記録](../../../../releases/receipts/SDK-1.1.24.json)
