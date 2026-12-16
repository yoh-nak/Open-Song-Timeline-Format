# OSTF SDK 1.1.18

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.18.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.18.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.18.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.18.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.18.md)



SDK 1.1.18 是面向 OSTF 6.0.0 的正式版本。它沿用 SDK 1.0 的九项稳定操作及现有原生 ABI 版本。

打开 OSTFP 时，C、Python 和 JavaScript 会为授权声明无效、ID 重复或冲突以及 SHA-256 格式错误报告素材 ID 和清单位置。有效摘要不匹配与缺少必需素材有各自的诊断。宿主可以核对修正后的归档，再提供所需字节并重新检查操作可用性。

Windows 验收对比了八种无效声明、四种可选预设状态及一组混合恢复流程，并确认归档与乐谱的字节保持、过期归档标识遭到拒绝，以及现有 C 客户端拒绝无效摘要。

带标签的提交在 Windows、Ubuntu 和 macOS 上通过分发及原生验收。8 个公开下载文件的大小和 SHA-256 均与验证记录一致。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.18) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49874943241) · [发布记录](../../../../releases/receipts/SDK-1.1.18.json) · [外部素材验收证据](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.18/OSTFP-external-asset-acceptance.json)

[接入指南](../SDK_ADOPTION.md) · [SDK 支持范围](../../../../../sdk/SCOPE.json) · [API 参考](../../sdk/API_REFERENCE.md) · [SDK 1.1.17 发布凭据](../../../../releases/receipts/SDK-1.1.17.json)
