# OSTF SDK 1.1.20

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.20.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-1.1.20.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.20.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-1.1.20.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-1.1.20.md)



SDK 1.1.20はOSTF 6.0.0向けの公開候補です。SDK 1.0の安定操作9件と既存のネイティブABI版を引き継ぎます。

参照ホストは、必須の外部プリセットを明示的に許可してからOSTFPを開き直します。CLAPのオフライン試験ではLinux・macOS・Windowsで同じ原本を使います。macOSのAU参照ホストでは44.1 kHzと48 kHzで復元した状態とPCMを照合します。WindowsのVST3例では原本の再読込と独立ホストの出力を検証します。

2つのWindows WASAPIホストで、試験したCLAP経路のコールバックPCMが一致しました。2つ目ではプロセス出力とデバイス音量を反映したデジタル出力も一致しました。待機の発生元、アナログ出力、ほかのリアルタイム環境は未検証です。

単体のPortable DSP WAVサンプルは、固定のパラメトリックEQを最大8バンド適用します。プレビューの対象はモノラルとステレオのPCM16・PCM24です。公開には、この候補コミットのWindows・Ubuntu・macOSでの配布と互換性の検証が必要です。

[導入ガイド](../SDK_ADOPTION.md) · [SDK対応範囲](../../../../../sdk/SCOPE.json) · [APIリファレンス](../../sdk/API_REFERENCE.md) · [SDK 1.1.19の公開証跡](../../../../releases/receipts/SDK-1.1.19.json)
