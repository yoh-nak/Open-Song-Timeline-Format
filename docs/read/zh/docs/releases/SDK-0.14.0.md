# OSTF SDK 0.14.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.14.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.14.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.14.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.14.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.14.0.md)



此 SDK 使用已发布的 OSTF 6.0.0 规范。

Portable DSP 在独立 C++ 库和预览版 C ABI 1 中加入低架和高架滤波设计。随附的 Python 示例可处理 PCM WAV，并通过可选的本地 MCP 适配器提供相关操作。现有 OSTFP 串行图可保存生成的双二阶滤波器系数。

分发检查将候选 TypeScript 和 Python 操作与 SDK 0.13.2 比较，在 Windows、Ubuntu 和 macOS 上测试候选最低运行时，并核对原生 ABI 的导出符号和功能 ID。

SDK 1.0 稳定 API 声明、独立 DAW 互操作及扩展格式和适配器支持仍待完成。C++ 和 Rust 文档读取器以及 OSTF Tools 草案集成仍为预览。

[SDK 范围](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/zh/start.md) · [API 参考](../../../../../sdk/reference/README.zh.md) · [OSTF 6.0 规范](../../spec/6.0/SPECIFICATION.md) · [许可政策](../../LICENSE-POLICY.md)
