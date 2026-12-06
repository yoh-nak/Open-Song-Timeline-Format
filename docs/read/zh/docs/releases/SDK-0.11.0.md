<a id="sdk-0110-release-candidate"></a>
# SDK 0.11.0 候选版

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.11.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.11.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.11.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.11.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.11.0.md)



当宿主需要检查导出的录音与参考音频是否一致时，可使用 JavaScript 或 Python SDK 比较有符号 16 位与紧凑 24 位 PCM WAVE，也可对照项目内的参考音频检查宿主提供的录音。开始前可查询 wave-pcm-comparison 能力。

峰值误差给出最大的样本差。均方根误差也计入响亮片段之后的微弱差异。两种输入均转换到有符号 24 位整数刻度。SDK 精确累加差值的平方，将总和转换为 binary64，除以样本数，取平方根，再除以 8,388,608。将相同的样本对重排不会改变结果。

两份输入的采样率、声道数和所选帧数须一致。立体声与单声道不匹配时，两种 SDK 可交换审计记录，标明证据身份及无法进行数值比较的原因。OSTF 规范仍为 6.0.0，C++ 和 Rust 仍为预览版。

[PCM](../../../../guides/zh/audio.md#pcm-depth) · [JavaScript](../../../../../examples/sdk/pcm-depth/compare-project.mjs) · [Python](../../../../../examples/sdk/pcm-depth/compare-project.py) · [OSTFP](../../../../../examples/sdk/pcm-depth/reference-project.ostfp) · [API](../../sdk/API_REFERENCE.md)
