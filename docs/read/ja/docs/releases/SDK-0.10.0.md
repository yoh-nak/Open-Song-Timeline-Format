<a id="sdk-0100-release-candidate"></a>
# SDK 0.10.0 リリース候補

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.10.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.10.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.10.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.10.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.10.0.md)



デコードしたモノラル・ステレオの音声のピークを緩やかに丸められます。ホストはserial-dsp-tanhの対応を確認して既存のPortable DSPグラフを処理します。drive・ceiling・mixがすべて1なら、入力振幅+1と−1に対する出力は約+0.761594と−0.761594です。

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-tanh`

既存のレンダラーで両方の対応DSP文書版の固定設定を処理します。tanhの精度は絶対誤差で判定します。バイト単位で再現するには出力サンプルを保持するか、実行環境を特定して照合してください。オートメーションと実機のリアルタイム性能はこの対応範囲外です。C++・Rustプレビューでは単体スコアが参照する録音をホストが選択して照合できます。

[PCM](../../../../guides/ja/audio.md#soft-saturation) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../../examples/sdk/render-tanh.py) · [C++](../../../../../examples/sdk/check_recording.cpp) · [Rust](../../../../../sdk/rust/examples/check_recording.rs)
