# OSTF SDK 1.1.20

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.20.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.20.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.20.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.20.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.20.md)



SDK 1.1.20 是面向 OSTF 6.0.0 的正式版本，沿用 SDK 1.0 的九项稳定操作和现有原生 ABI 版本。

参考宿主在显式授权必需的外部预设后重新打开 OSTFP。CLAP 离线测试在 Linux、macOS 和 Windows 上使用同一个归档。macOS 的 AU 参考宿主在 44.1 kHz 和 48 kHz 校验恢复的状态及 PCM。Windows 的 VST3 示例验证重新打开原始归档及独立宿主的输出。

两个 Windows WASAPI 宿主在经验证的 CLAP 路由上产生了相符的回调 PCM。第二个宿主还验证了进程输出以及按观测音量校正的数字端点 PCM。等待归因、模拟输出及其他实时环境仍待验证。

独立的 Portable DSP WAV 示例可应用最多八段固定参数均衡。预览范围为单声道或立体声 PCM16 和 PCM24。

带标签的提交在 Windows、Ubuntu 和 macOS 上通过分发及原生验收。9 个公开下载文件的大小和 SHA-256 均与验证记录一致。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.20) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49936672818) · [发布记录](../../../../releases/receipts/SDK-1.1.20.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.20/OSTFP-offline-preset-acceptance.zip)

[采用指南](../SDK_ADOPTION.md) · [SDK 范围](../../../../../sdk/SCOPE.json) · [API 参考](../../sdk/API_REFERENCE.md) · [SDK 1.1.19 发布记录](../../../../releases/receipts/SDK-1.1.19.json)
