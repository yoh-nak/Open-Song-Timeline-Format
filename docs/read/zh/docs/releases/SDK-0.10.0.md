<a id="sdk-0100-release-candidate"></a>
# SDK 0.10.0 候选版本

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.10.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.10.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.10.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.10.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.10.0.md)



可对已解码的单声道或立体声音频应用软饱和，使峰值平滑过渡。宿主可查询 serial-dsp-tanh 能力并处理现有的 Portable DSP 图。drive、ceiling 和 mix 均为 1 时，输入振幅 +1 和 −1 分别产生约 +0.761594 和 −0.761594 的输出。

`renderPortableDspSerial` · `render_portable_dsp_serial` · `serial-dsp-tanh`

现有渲染器可处理两个受支持的 Portable DSP 文档版本中的固定设置。tanh 精度按绝对误差判断。如需逐字节复现，可保留渲染样本，或记录并核对实际运行环境。此能力不涵盖自动化和设备实时性能。C++ 和 Rust 预览版可验证宿主选择的录音是否与独立歌曲文件中的引用相符。

[PCM](../../../../guides/zh/audio.md#soft-saturation) · [API](../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [JavaScript](../../../../../examples/sdk/render-tanh.mjs) · [Python](../../../../../examples/sdk/render-tanh.py) · [C++](../../../../../examples/sdk/check_recording.cpp) · [Rust](../../../../../sdk/rust/examples/check_recording.rs)
