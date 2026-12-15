# OSTF SDK 1.1.9

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.9.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.9.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.9.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.9.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.9.md)



SDK 1.1.9 是适用于 OSTF 6.0.0 的补丁候选版本，延续 SDK 1.0 的九项稳定操作和 Package C ABI 1。

Package C 会报告内嵌成员缺失或重复、归档与版本声明损坏，以及保留的 DSP 渲染缺少 Production 校验值。宿主可保留原始归档，并在可用时读取单独验证的乐谱。

恢复必需预设后，Python 与 JavaScript 参考宿主会相互重新打开对方保存的 OSTFP。验收在 Windows、Ubuntu 和 macOS 上核对保存与恢复的归档、预设和附件标识以及第二次编辑。

发布前，候选提交必须通过分发工作流和产物校验。独立 CLAP 验证器仍单独检查处理时间。

[SDK 范围](../../../../../sdk/SCOPE.json) · [采用指南](../SDK_ADOPTION.md) · [API 参考](../../../../../sdk/reference/README.zh.md)
