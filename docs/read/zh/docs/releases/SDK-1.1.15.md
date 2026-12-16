# OSTF SDK 1.1.15

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-1.1.15.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-1.1.15.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-1.1.15.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-1.1.15.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-1.1.15.md)



SDK 1.1.15 是 OSTF 6.0.0 的兼容补丁候选版。它保留 SDK 1.0 的九项稳定操作、OSTF 模式和两种原生 C ABI 修订版本。

Package C ABI 1 新增可选的预览入口，在一次调用中校验已审阅归档的 SHA-256 并打开同一份捕获字节。审阅过期时，仍可逐字节保留原始归档，并在解析 ZIP 或检查素材之前阻止打开。

C、Python 和 JavaScript 可区分预设缺失、字节长度相同但哈希不同、审阅过期、ZIP 损坏、不支持的清单声明和嵌入乐谱不一致。诊断指出实际的成员路径和字段。嵌入乐谱的诊断可能与上一 C 版本有所不同。

开发基线已通过 Windows 参考重放、已发布的 1.1.14 C 客户端重放及四种语言的文档检查。候选版将在 Windows、Ubuntu 和 macOS 上验证分发，并将隔离安装的软件包与已发布的 1.1.14 产物比较。

[采用指南](../SDK_ADOPTION.md) · [SDK 范围](../../../../../sdk/SCOPE.json) · [API 参考](../../sdk/API_REFERENCE.md) · [SDK 1.1.14 发布记录](../../../../releases/receipts/SDK-1.1.14.json)
