# OSTF SDK 1.1.14

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.14.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.14.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.14.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.14.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.14.md)



SDK 1.1.14 是面向 OSTF 6.0.0 的兼容补丁版本。它延续 SDK 1.0 的九项稳定操作、包模式和两项 C ABI 修订。

接收宿主可将经审核的保留 WAV 或原生状态与项目、素材、清单和输出的实际字节绑定。Python 和 JavaScript 参考接收端在写入之前拒绝过时的批准。

播放参考宿主将批准和撤销与已保存的项目修订绑定。Windows DAW 的实测样本在应用及另一个进程重新打开时，主通道输出完全相同。DAW 自身撤销操作移除了片段，剩余信号在静音容差内。

离线参考已在 48 kHz 和 96 kHz 下验证。独立 DAW 采集覆盖 48 kHz 的主通道回调。物理设备输出和实时回调安全性有独立的验收条件。

带标签的提交在 Windows、Ubuntu 和 macOS 上通过分发及原生验收。7 个公开下载文件的大小和 SHA-256 均与验证记录一致。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.14) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49748253548) · [发布记录](../../../../releases/receipts/SDK-1.1.14.json)

[实测录制](../../../../../examples/sdk/fixtures/retained-revision-host-pcm.zip) · [采用指南](../SDK_ADOPTION.md) · [SDK 范围](../../../../../sdk/SCOPE.json) · [API 参考](../../../../../sdk/reference/README.zh.md)
