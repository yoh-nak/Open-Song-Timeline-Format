# OSTF SDK 1.1.5

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.5.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.5.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.5.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.5.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.5.md)



SDK 1.1.5 是 OSTF 6.0.0 的补丁版本，延续 SDK 1.0 的稳定操作。

恢复必需的外部预设后，JavaScript 和 Python 参考宿主可以交换已批准的力度提案。两个宿主都会在保存前核验原始归档与已审核的乐谱。验收测试生成的 OSTFP 字节完全一致，撤销时可恢复原始归档。素材恢复后的编辑仍为预览功能。

乐器验收检查可以比较保存时和新进程重新打开后的两次渲染。Windows 实测中，重开后的 48 kHz 立体声 10,240 个采样帧全部相同。预设状态也逐字节保留。

Portable DSP 侧链宿主测试连续处理 16 个包含次正规值的输入块，并检查输出与调用方的浮点模式。独立验证器在警告或失败时保留原始结果，仍要求通过原来的必需检查。

[SDK 范围](../../../../../sdk/SCOPE.json) · [采用指南](../SDK_ADOPTION.md) · [API 参考](../../../../../sdk/reference/README.zh.md)

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.5) · [发布记录](../../../../releases/receipts/SDK-1.1.5.json)
