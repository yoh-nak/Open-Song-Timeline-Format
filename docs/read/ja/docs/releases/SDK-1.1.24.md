# OSTF SDK 1.1.24

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.24.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.24.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.24.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.24.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.24.md)



SDK 1.1.24はOSTF 6.0.0に対応する正式版です。SDK 1.0の安定した9操作と既存のネイティブABIの版を維持します。

OSTFPのプレビューでは、必須素材を照合してから再梱包し、新しいアーカイブの識別情報を確認してからネイティブ再生します。参照例では、移動後の音声を承認済みの切り出し区間と照合し、独立した2ホストのコールバックを同じ参照PCMと比較できます。

PythonとTypeScriptの記譜プレビューでは、終止小節と小節線、反復と括弧、Fine・Codaを伴うD.C.・D.S.の跳躍、音符単位の強弱・アーティキュレーション・ヘアピン・スラー・装飾音・休止を扱います。

装飾音とは別に、前打音の並びを基準音に結び付けて保持できます。

Windows x64の2つの独立ホストで、初回と再読込後のステレオFloat32全48,000フレームが一致しました。照合対象は試験した機器と経路です。ブロッキングの有無と2台目のホストからの物理出力は未検証です。

タグの対象コミットでWindows・Ubuntu・macOSの配布試験とネイティブ受入試験が通過しました。公開した6点を再取得し、バイト長とSHA-256の一致を確認しました。

[GitHub リリース](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.24) · [配布CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50171695083) · [公開証跡](../../../../releases/receipts/SDK-1.1.24.json)

[採用ガイド](../SDK_ADOPTION.md) · [SDK 範囲](../../../../../sdk/SCOPE.json) · [SDK 1.1.23の公開照合記録](../../../../releases/receipts/SDK-1.1.23.json)
