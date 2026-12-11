# OSTF SDK 0.13.0

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.13.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.13.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.13.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.13.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.13.0.md)



本 SDK 版本以已发布的 OSTF 6.0 规范为目标，包含 Node.js 包、Python wheel 和本版源码归档。

| 领域 | 适用范围 |
| --- | --- |
| 公开接口 | 八个功能入口提供现有 JavaScript、TypeScript 和 Python API，根入口也可继续使用。 |
| MusicXML | JavaScript 和 Python 支持预览和暂存兼容的开头速度。Python 可用明确的小节映射为 Core 和 OSTFP 准备重复播放。转换报告列出省略的信息。 |
| OSTF 工具 | Project Sync 在编辑后刷新获准的视图。草案参考宿主验证发现、连接、编辑批准、保存、重新打开和撤销。 |
| 移动 DSP | 独立运行时、C API 和示例可用于不支持 OSTF 项目的音频应用。原生适配器的预览范围见各自文档。 |
| 原生读取器 | C++ 和 Rust 仍处于预览阶段。软件包与测试用例覆盖 SDK 范围中列出的操作。 |

参阅 [安装指南](../../../../guides/zh/start.md), [SDK 范围](../../../../../sdk/SCOPE.json), [API 参考](../../../../../sdk/reference/README.zh.md),和 [兼容性和覆盖范围](../SDK_COVERAGE_PLAN.md)中。 [格式规范](../../spec/6.0/SPECIFICATION.md) 和 [架构参考](../../../../OVERVIEW.zh.md) 说明应用交换的数据。再分发前请查看 [licensing](../../../../../LICENSE) 和The [TypeScript 第三方声明](../../../../../sdk/typescript/THIRD-PARTY-NOTICES) 。

下一阶段将继续独立 DAW 验收与 SDK 1.0 预览 API 审查。正式发布本 SDK 版本需要通过发布提交的分发验证。
