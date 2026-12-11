# OSTF SDK 0.13.2

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.13.2.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.13.2.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.13.2.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.13.2.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.13.2.md)



此维护版使用 OSTF 6.0.0，并保留 SDK 0.13.1 的 JavaScript、TypeScript 和 Python 公开入口。

兼容性检查按导出名称和入口报告 TypeScript 声明变化，并核对 Python 公开方法的默认值。安装测试还覆盖九项稳定性候选操作。

可选的 Project Sync 审计将宿主事务日志与跟踪及已保存的 OSTFP 文件进行对照。Windows 参考宿主使用原生 VST3 验证日志。独立 DAW 验证与 SDK 1.0 稳定接口仍待完成。

C++ 和 Rust 读取器及 OSTF Tools 草案集成仍为预览。

[SDK 范围](../../../../../sdk/SCOPE.json) · [Installation](../../../../guides/zh/start.md) · [API 参考](../../../../../sdk/reference/README.zh.md) · [OSTF 6.0 规范](../../spec/6.0/SPECIFICATION.md) · [许可政策](../../LICENSE-POLICY.md)
