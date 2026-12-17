# OSTF SDK 1.1.21

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.21.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.21.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.21.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.21.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.21.md)



SDK 1.1.21 是面向 OSTF 6.0.0 的正式版本，沿用 SDK 1.0 的九项稳定操作和现有原生 ABI 版本。

两个独立的 Windows 参考宿主在恢复必需预设后重新打开同一个 OSTFP。测试分别比较原生状态、有序增益自动化和保留音频。以 48 kHz 重新离线渲染的结果相差不超过一个 PCM24 量化单位。

带标签的提交在 Windows、Ubuntu 和 macOS 上通过分发及原生验收。10 个公开下载文件的大小和 SHA-256 均与验证记录一致。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.21) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49956295107) · [发布记录](../../../../releases/receipts/SDK-1.1.21.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-external-asset-acceptance.json) · [离线预设恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-offline-preset-acceptance.zip) · [跨宿主原生状态恢复素材](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.21/OSTFP-cross-host-native-recall.zip)

独立的 Portable DSP WAV 预览新增均衡过渡、固定速度的立体声与乒乓回声、磁带回声、合唱、镶边、立体声移相、颤音和自动声像效果。Windows 等待诊断新增目标线程观察和受控 ETW 测试。独立宿主中的连续实时安全性仍待验证。



[采用指南](../SDK_ADOPTION.md) · [SDK 范围](../../../../../sdk/SCOPE.json) · [API 参考](../../sdk/API_REFERENCE.md) · [SDK 1.1.20 发布凭证](../../../../releases/receipts/SDK-1.1.20.json)
