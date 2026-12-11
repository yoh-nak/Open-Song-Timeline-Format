# OSTF SDK 0.15.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.15.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.15.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.15.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.15.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.15.0.md)



このSDKは公開済みのOSTF 6.0.0規格を使用します。

TypeScriptとJavaScriptは明示的な小節対応を使い、単体Core向けに対応範囲内のMusicXML有限反復をプレビューし、保存候補を作れます。共通例でPythonのプレビューと保存候補のバイトを比較します。OSTFPへの反復取り込みはPythonで利用できます。

独立したPortable DSPの使用例では、書き出す前にシェルフ処理とチャンネル別PCMピークを確認できます。書き出し時には入力WAVと処理設定をプレビューと照合できます。任意のローカルMCPアダプターも同じ処理を使います。

配布ワークフローでは候補をSDK 0.14.0と比較します。SDK 1.0の安定API宣言と独立DAWとの相互運用は今後の課題です。ネイティブの文書読取、Portable DSP C ABI、OSTF Tools草案の連携は記載された範囲のプレビューです。

[SDK 範囲](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/ja/start.md) · [API 参照](../../../../../sdk/reference/README.ja.md) · [OSTF 6.0規格](../../spec/6.0/SPECIFICATION.md) · [ライセンス方針](../../LICENSE-POLICY.md)
