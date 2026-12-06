# OSTF SDK 0.12.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.12.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.12.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.12.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.12.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.12.0.md)



本次 SDK 分发包含 Node.js 软件包、Python wheel 和源代码归档。已发布的 OSTF 6.0 规范是格式基准。

| 领域 | 开发者可以做什么 |
|---|---|
| 乐曲数据和工程包 | 转换受支持的 Lite 和 Core 数据，检查歌声音素和 MIDI，迁移提供的 Core 资源，并验证保留的工程数据。 |
| `OSTF Tools` | 协商编辑能力，依据当前工程修订验证提案，并在提交后刷新授权视图。原生参考实现的验证按适配器和操作记录。 |
| DAW 扩展 | 在原生支持或不支持 OSTF 的宿主扩展中读取和交换 OSTF 数据。本地文件交换与宿主授权编辑各有操作流程。 |
| 音乐生成 | 在 TypeScript 和 Python 中本地生成和声及乐句候选，审核后通过明确的工程编辑采纳候选。 |
| `Portable DSP` | 构建独立的 C++ 运行时，运行独立的 WAV/PCM 工具，或通过预览版 C ABI 集成。还可选择使用本地 MCP 工具适配器。 |
| 轨道冻结 | 检查并准备轨道冻结草案数据。宿主提供渲染音频，控制其使用、撤销及恢复。 |

参阅 [Overview](../../../../OVERVIEW.zh.md), [SDK 范围](../../../../../sdk/SCOPE.json), [安装指南](../../../../guides/zh/start.md),和 [API 参考](../../../../../sdk/reference/README.zh.md)。C++ 和 Rust SDK 接口处于预览阶段。请查看 [验证范围和限制](../SDK_COVERAGE_PLAN.md) ，了解具体支持的操作。
