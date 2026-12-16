# OSTF SDK 1.1.9

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.9.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.9.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.9.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.9.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.9.md)



SDK 1.1.9 是面向 OSTF 6.0.0 的补丁版本。继续支持 SDK 1.0 的 9 项稳定操作和 Package C ABI 1。

Package C 会报告内嵌成员缺失或重复、归档与版本声明损坏，以及保留的 DSP 渲染缺少 Production 校验值。宿主可保留原始归档，并在可用时读取单独验证的乐谱。

恢复必需预设后，Python 与 JavaScript 参考宿主会相互重新打开对方保存的 OSTFP。验收在 Windows、Ubuntu 和 macOS 上核对保存与恢复的归档、预设和附件标识以及第二次编辑。

带标签的提交通过了 Windows、macOS 和 Ubuntu 的发行和原生验收测试。5 份下载文件的大小及 SHA-256 均与记录一致。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.9) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49662079058) · [发布记录](../../../../releases/receipts/SDK-1.1.9.json)

[SDK 范围](../../../../../sdk/SCOPE.json) · [采用指南](../SDK_ADOPTION.md) · [API 参考](../../../../../sdk/reference/README.zh.md)
