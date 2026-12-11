# OSTF SDK 0.14.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.14.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.14.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.14.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.14.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.14.0.md)



このSDKは公開済みのOSTF 6.0.0規格を使用します。

独立したPortable DSP C++ライブラリとプレビューのC ABI 1に、低域・高域シェルフの設計を追加しました。同梱のPython例でPCM WAVを処理でき、任意のローカルMCPアダプターからも呼び出せます。生成したバイクワッド係数は既存のOSTFP直列グラフに保存できます。

配布検査では、安定化候補のTypeScriptとPythonの操作をSDK 0.13.2と比較します。Windows・Ubuntu・macOSの下限ランタイム候補を試し、ネイティブABIの公開シンボルと機能IDを照合します。

SDK 1.0の安定API宣言、独立DAWとの相互運用、追加形式とアダプターへの対応は今後の作業です。C++・Rustの文書読込と草案段階のOSTF Tools連携はプレビューです。

[SDK 範囲](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/ja/start.md) · [API 参照](../../../../../sdk/reference/README.ja.md) · [OSTF 6.0規格](../../spec/6.0/SPECIFICATION.md) · [ライセンス方針](../../LICENSE-POLICY.md)
