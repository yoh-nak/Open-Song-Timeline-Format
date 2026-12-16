# OSTF SDK 1.1.13

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.13.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.13.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.13.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.13.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.13.md)



SDK 1.1.13 是面向 OSTF 6.0.0 的兼容补丁，延续 SDK 1.0 的九项稳定操作和两个 C ABI 版本。

附带的验收素材重放两款独立 Windows DAW 的主输出捕获。它验证恢复、撤回和新进程中的重新打开。第二款宿主还记录在原本有声音的区域中的启用事件。

已校准的回调跟踪分别记录回调线程的 Debug CRT 分配和释放计数，以及进程级 I/O 计数。测试播放窗口内未见计数增加。物理输出和阻塞等待需要独立测量。

带标签的提交在 Windows、Ubuntu 和 macOS 上通过了分发与原生验收。6 个公开下载文件的大小和 SHA-256 与已验证记录一致。

[GitHub 发布](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.13) · [发行 CI](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/49734225156) · [发布记录](../../../../releases/receipts/SDK-1.1.13.json)

[验收素材](../../../../../examples/sdk/fixtures/retained-preset-host-acceptance.zip) · [采用指南](../SDK_ADOPTION.md) · [SDK 范围](../../../../../sdk/SCOPE.json) · [API 参考](../../../../../sdk/reference/README.zh.md)
