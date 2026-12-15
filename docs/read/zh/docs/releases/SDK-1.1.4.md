# OSTF SDK 1.1.4

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.4.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.4.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.4.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.4.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.4.md)



SDK 1.1.4 延续 SDK 1.0 的稳定操作，并使用 OSTF 6.0.0。

当前版本的力度写入接口可在外部素材恢复后暂存已批准的 Score。它会验证原始归档、授权素材和审核结果。Python 参考宿主演示预览、SQLite 保存、重新打开和撤销，并拒绝已修改的提案或并发保存。

Windows DAW 测试通过 Python SDK 桥接将已批准的力度应用到原生 MIDI。编辑后和撤销后的项目重新打开后都保留了预期的 MIDI。恢复后的编辑流程仍为预览功能。

Gain CLAP 在 x86-64 的处理范围内将次正规数清零。回调测试验证处理后的采样，以及成功和出错时宿主浮点状态的恢复。独立的耗时测量继续单独进行。

[SDK 范围](../../../../../sdk/SCOPE.json) · [采用指南](../SDK_ADOPTION.md) · [API 参考](../../../../../sdk/reference/README.zh.md)

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.4) · [发布记录](../../../../releases/receipts/SDK-1.1.4.json)
