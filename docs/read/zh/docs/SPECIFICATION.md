<a id="open-song-timeline-format--specification--規格案内"></a>
# Open Song Timeline Format 规范导读

[![English](../../../images/nav/lang-en.svg)](../../en/docs/SPECIFICATION.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/SPECIFICATION.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/SPECIFICATION.md) [![简体中文](../../../images/nav/lang-zh.svg)](SPECIFICATION.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../SPECIFICATION.md)



[读取提前进入的辅音](../../../guides/zh/score.md#phoneme-window) · [读取所选唱段的音符和歌词](../../../guides/zh/score.md#lyric-window)

[OSTF 全景图](../../../OVERVIEW.zh.md)

**当前正式版本 · [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md)**

OSTF 6.0 包括本版新增或扩展的规则，以及从 OSTF 5.4 继承并保留原意的规则。 [了解 OSTF 6.0 的新增或扩展内容与继承自 5.4 的规则](../../../OVERVIEW.zh.md#edition-and-file-versions)

Core Visit 的演奏顺序以及每条轨道的固定选择或静音，遵循已发布的 6.0.0 决议 D6-104 和继承的 Performance Plan 规则。SDK 0.5.0 的运行示例展示了同一首歌两次演奏的差异。 [规格与演奏图](../../../guides/zh/score.md#visit-parts)

| 目标 | 资料 |
|---|---|
| 阅读规范 | [OSTF 6.0.0](../spec/6.0/SPECIFICATION.md) 说明已采纳的条款、各来源的优先顺序以及实现时的阅读方法。 |
| 离线查阅全部字段 | [下载规范 ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip)，解压后打开 `reference/index.html`，即可浏览各项定义和约束。 |
| 查阅继承的 5.4 规则 | [19 个系列的对照表](../spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [5.4 综合规范](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.md) · [日语手册](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/COMPLETE_MANUAL.ja.md) · [5.4 参数索引](https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/blob/bf01f60a42b16bfe9e5de73fc987dacc7ac054b8/docs/PARAMETER_REFERENCE.md) |
| 打开实际文件 | [歌曲、项目和试听音频](../examples/README.md) |
| 使用 SDK 实现 | [各语言 SDK](../sdk/README.md) · [公开 API](../sdk/API_REFERENCE.md) · [支持的操作](SDK_COVERAGE_PLAN.md) |

离线查阅继承的章节时，请解压[固定版 5.4 分发包](../../../../baseline/OSTF_5.4.0_GitHub_Release.zip)，打开其中的 `docs/SPECIFICATION.md`，并应用 6.0.0 规范列出的修订条款。规范与 SDK 的版本独立管理。

原始 5.4 ZIP 含继承章节。结构与语义的变更以 6.0.0 规范正文为准。各 SDK 支持的操作见覆盖范围表。
