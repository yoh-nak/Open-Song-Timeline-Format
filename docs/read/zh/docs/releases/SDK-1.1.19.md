# OSTF SDK 1.1.19

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.19.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.19.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.19.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.19.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.19.md)



SDK 1.1.19 是面向 OSTF 6.0.0 的候选版本。它沿用 SDK 1.0 的九项稳定操作及现有原生 ABI 版本。

OSTFP 接收示例分别检查原生保存状态和保留音频的交付。报告状态恢复失败后，可交付已核验的 WAV。CLAP 示例按保存的设备顺序验证静态增益，将已审查的外部预设与单个设备匹配，并根据项目预计位置核验独立宿主导出的 WAV。

原生压缩器在低于检测下限时复用增益。Windows 参考测试确认变更前后的共用立体声素材 PCM 一致，并单独测量了回调耗时。

正式发布前，需要核对同一候选提交在 Windows、Ubuntu 和 macOS 上的分发及兼容性结果。

[接入指南](../SDK_ADOPTION.md) · [SDK 支持范围](../../../../../sdk/SCOPE.json) · [API 参考](../../sdk/API_REFERENCE.md) · [SDK 1.1.18 发布凭据](../../../../releases/receipts/SDK-1.1.18.json)
