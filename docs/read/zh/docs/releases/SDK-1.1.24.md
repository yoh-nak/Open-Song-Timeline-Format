# OSTF SDK 1.1.24

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.24.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.24.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.24.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.24.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.24.md)



SDK 1.1.24 是兼容 OSTF 6.0.0 的正式版本，保留 SDK 1.0 的九项稳定操作及现有的原生 ABI 版本。

OSTFP 预览在重新打包前校验必需素材，并在原生回放前核对新归档的标识。参考示例还将迁移后的音频与已授权的裁剪区间核对，并使用同一参考 PCM 比较两个独立宿主的回调跟踪。

Python 和 TypeScript 的记谱预览涵盖终止小节和小节线、书面反复与反复房子、带 Fine 和 Coda 的 D.C. 和 D.S. 跳转，以及音符级力度、奏法、力度变化记号、连奏线、装饰音和停顿。

预览还会保留锚定于主音符的倚音顺序。

Windows x64 上两个独立宿主在首次回放和重新打开后，48,000 个立体声 Float32 帧全部匹配。样本一致性适用于实测设备与路由。第二个宿主的阻塞及物理输出仍待验证。

带标签的提交在 Windows、Ubuntu 和 macOS 上通过分发和原生验收。六个公开下载的字节长度及 SHA-256 均通过复核。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.24) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/50171695083) · [发布记录](../../../../releases/receipts/SDK-1.1.24.json)

[采用指南](../SDK_ADOPTION.md) · [SDK 范围](../../../../../sdk/SCOPE.json) · [SDK 1.1.23 发布核验记录](../../../../releases/receipts/SDK-1.1.23.json)
