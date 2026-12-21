# Open Song Timeline Format (OSTF)

[![English](../images/nav/lang-en.svg)](../../README.md) [![日本語](../images/nav/lang-ja.svg)](../../README.ja.md) [![Español](../images/nav/lang-es.svg)](es.md) [![简体中文](../images/nav/lang-zh.svg)](zh.md)

[![在 Buy Me a Coffee 支持开发](../images/buy-me-a-coffee.svg)](https://buymeacoffee.com/yohsukenak) [![联系与反馈](../images/nav/contact-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/issues)

Open Song Timeline Format（OSTF）是一个开放标准，用来在 DAW 和音乐工具之间交换歌曲时间线、音符、和声、歌词、演奏与制作信息。本仓库维护正式规范、模式、SDK、验证与转换工具以及示例。

[![OSTF 全景图](../images/nav/overview-zh.svg)](../OVERVIEW.zh.md) [![文件结构与运行](../images/nav/structure-zh.svg)](../OVERVIEW.zh.md#file-structure) [![SDK 功能目录与支持情况](../images/nav/features-zh.svg)](../../sdk/features/README.zh.md) [![API 参考](../images/nav/api-zh.svg)](../../sdk/reference/README.zh.md) [![ABI 参考](../images/nav/abi-zh.svg)](../../sdk/abi/README.zh.md) [![文档目录](../images/nav/library-zh.svg)](../read/zh/README.md)

## 正式规范与示范曲

[![阅读 OSTF 6.0.0 规范](../images/nav/standard-zh.svg)](../read/zh/spec/6.0/SPECIFICATION.md) [![规范阅读指南](../images/nav/reading-zh.svg)](../read/zh/docs/SPECIFICATION.md) [![规范文档（ZIP）](../images/nav/bundle-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/ostf-v6.0.0/OSTF-6.0.0-specification.zip)

[![示例乐曲与工程](../images/nav/songs-zh.svg)](../read/zh/examples/README.md) [![试听 Daybreak](../images/nav/listen-zh.svg)](../../examples/sdk/workshop/song/base.wav)

*A path into the chorus*

[![.ostf · A path into the chorus](../images/nav/scorefile-zh.svg)](../../examples/6.0/a-path-into-the-chorus.ostf) [![.ostfp · A path into the chorus](../images/nav/projectfile-zh.svg)](../../examples/6.0/a-path-into-the-chorus.ostfp)

**OSTF 6.0.0 和 TypeScript／JavaScript、Python SDK 1.1.26 已在 GitHub Releases 正式发布。**

[![下载](../images/nav/download-zh.svg)](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.26) [![发行说明](../images/nav/notes-zh.svg)](../read/zh/docs/releases/SDK-1.1.26.md)

[读取提前进入的辅音](../guides/zh/score.md#phoneme-window)

可以先在自己的应用中显示一份四小节和弦谱。 [按用途选功能](../guides/zh/start.md#choose)

[![选择 SDK](../images/nav/choose-sdk-zh.svg)](../OVERVIEW.zh.md#choose-sdk) [![安装 SDK](../images/nav/install-zh.svg)](../guides/zh/start.md) [![用 AI 开发](../images/nav/build-zh.svg)](../guides/zh/build.md)

## 按用途阅读图解

作曲者发来四小节 Am、F、C、G，歌手叠录了人声，异地的编曲者只想在最后的 G 和弦上试一段贝斯加花。三个人可以使用不同的应用。只要能交换和弦位置、人声原始录音和允许改动的小节，就能接着做同一首歌。

![四小节共用和弦谱与人声录音，只选中第 4 小节的贝斯来试奏加花。](../images/workflows/band-zh.svg)

[![只发送和弦谱](../images/nav/chords-zh.svg)](../guides/zh/score.md#lite) [![在同一拍重新加入](../images/nav/cue-zh.svg)](../guides/zh/sessions.md#session) [![让 AI 只改一轨](../images/nav/arrange-zh.svg)](../guides/zh/sessions.md#arrange) [![从一句描述开始作曲](../images/nav/compose-zh.svg)](../guides/zh/sessions.md#compose)

[![乐谱与歌声](../images/nav/score-zh.svg)](../guides/zh/score.md) [![协作与 AI](../images/nav/sessions-zh.svg)](../guides/zh/sessions.md) [![音频编辑](../images/nav/audio-zh.svg)](../guides/zh/audio.md) [![动手试听](../images/nav/lab-zh.svg)](../guides/zh/workshop.md)

通过钢琴卷帘示例，可以比较跨小节的音符与 SDK 0.5.0 中反复演奏时实际发声的音符。

[![SDK 0.2.0 · 读取选区内的音符](../images/nav/window-zh.svg)](../guides/zh/score.md#note-window) [![在钢琴卷帘中查看第二次演奏](../images/nav/repeat-zh.svg)](../guides/zh/score.md#visit-parts)

如需咨询、提议修改规范或报告问题，请使用 GitHub Issues。帖子公开，可使用日语或英语。

## 开发状态

| 组件 | 当前状态 |
|---|---|
| OSTF 6.0 规范 | 正式版定义 Core、项目打包及 19 个格式族的兼容规则。 [规范版本与文件标识](../OVERVIEW.zh.md#edition-and-file-versions) |
| TypeScript 与 Python SDK | 1.1.7 可读取 Score 与 OSTFP 项目、保留原始字节、解析素材引用，并在指定范围内编辑、保存和迁移。C++ 和 Rust 为预览版。 |
| Validator 与 Converter | 两个语言版本的命令行工具均可对支持的文档组合执行验证、提取与迁移。 |
| OSTF Tools | 可选的互操作契约仍在开发中。已在 Windows 最小主机中用测试模块验证 VST3 发现流程。 |

规范与 SDK 分别管理版本。可按版本和操作查阅实际支持范围。 [SDK 支持范围](../read/zh/docs/SDK_COVERAGE_PLAN.md)

## 规范与开发资料

下载并解压 `OSTF-6.0.0-specification.zip`，打开 `reference/index.html` 即可离线查阅字段、约束与模式间的引用。

- [6.0.0 规范正文](../read/zh/spec/6.0/SPECIFICATION.md) · [迁移与兼容（日语）](../read/zh/spec/6.0/COMPATIBILITY_AND_MIGRATION.md) · [架构](../read/zh/spec/6.0/ARCHITECTURE.md) · [设计决策](../read/zh/spec/6.0/DECISIONS.md)
- [安装 SDK](../read/zh/sdk/README.md) · [API 索引](../read/zh/sdk/PUBLIC_API_INDEX.md) · [使用示例](../../examples/sdk/)
- [使用 AI 助手开发 DAW 和工具（日语）](../read/zh/docs/AI_DEVELOPMENT_GUIDE.ja.md) · [OSTF Tools 草案（日语）](../read/zh/spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [继承的规范资料](../read/zh/docs/SCHEMA_AND_DOCUMENTATION.md) · [开发记录（日语）](../read/zh/docs/PROGRESS.md) · [开发计划（日语）](../read/zh/docs/DEVELOPMENT_PLAN.ja.md)

## 许可证

规范、模式和规范示例采用 CC0 1.0；SDK 与开发工具采用 MIT。 [LICENSE-POLICY.md](../read/zh/LICENSE-POLICY.md) · [NOTICE.md](../read/zh/NOTICE.md)
