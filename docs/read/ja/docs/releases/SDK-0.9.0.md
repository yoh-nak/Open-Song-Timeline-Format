<a id="sdk-090-release-candidate"></a>
# SDK 0.9.0 リリース候補

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.9.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](SDK-0.9.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.9.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/docs/releases/SDK-0.9.0.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../releases/SDK-0.9.0.md)



デコード済みのモノラル・ステレオ音声のピークを抑えるには、既存の直列DSPレンダラーに、グラフのサンプルレートとインターリーブ形式のfloat64leフレームを渡します。倍率、処理音の振幅上限、原音との混合比をグラフで指定できます。呼び出し側は処理済みのフレームを受け取ります。数値エラーが起きた場合は直前までの完全なフレームを取得できます。

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-hard-clip`

既存の呼び出しと楽曲ファイルは同じシグネチャと形式で利用できます。追加した対応宣言はPortable DSP 1.0および1.1の固定ハードクリップを対象とし、ホストは既存のゲイン・ディレイの対応宣言と個別に選べます。オートメーション、tanhによる飽和処理、リアルタイム実行の保証は対象外です。C++とRustは引き続きプレビューです。

[PCM](../../../../guides/ja/audio.md#hard-clip) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../../examples/sdk/render-hard-clip.py)
