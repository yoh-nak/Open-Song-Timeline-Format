<a id="sdk-090-release-candidate"></a>
# SDK 0.9.0 候选版

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.9.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.9.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.9.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.9.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.9.0.md)



要控制解码后单声道或立体声音频的峰值，请向现有的串行 DSP 渲染器传入图的采样率和交错 float64le 帧。在图中指定驱动增益、处理信号的幅度上限和干湿比。调用方可取得处理后的帧，出现数值错误时可取得错误之前的完整帧。

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-hard-clip`

现有调用签名和音乐文件格式版本不变。新增能力声明覆盖 Portable DSP 1.0 和 1.1 的固定参数硬削波，主机可以独立于增益与延迟声明进行选择。自动化、tanh 饱和和实时执行保证不在此声明范围内。C++ 和 Rust 仍为预览版。

[PCM](../../../../guides/zh/audio.md#hard-clip) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-hard-clip.mjs) · [Python](../../../../../examples/sdk/render-hard-clip.py)
