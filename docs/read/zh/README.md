# 文档目录

[![English](../../images/nav/lang-en.svg)](../en/README.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/README.md) [![Español](../../images/nav/lang-es.svg)](../es/README.md) [![简体中文](../../images/nav/lang-zh.svg)](README.md)

## 入门

- [开始 OSTF 开发](START_HERE.ja.md)
- [Music Generation Engine 设计提案](../../MUSIC_GENERATION_ENGINE.zh.md)
- [认识 OSTF 的整体结构](../../OVERVIEW.zh.md)
- [Open Song Timeline Format 规范导读](docs/SPECIFICATION.md)
- [OSTF SDK 图解 API 参考](../../../sdk/reference/README.zh.md)
- [OSTF 的 AI 连接与断开草案](spec/6.0/OSTF_AI_CONNECTION_DRAFT.ja.md)
- [DAW 扩展的 OSTF 互操作](spec/6.0/OSTF_DAW_EXTENSION_DRAFT.ja.md)

## 图解手册

- [单独集成一种音频功能](../../guides/zh/audio.md)
- [使用 Codex 或 Claude Code 开发和弦工具](../../guides/zh/build.md)
- [在未集成 OSTF 的 DAW 中使用 OSTF](../../guides/zh/external-ostf.md)
- [传递和弦谱与人声数据](../../guides/zh/score.md)
- [实现协作与 AI 音乐工作流](../../guides/zh/sessions.md)
- [安装 OSTF SDK](../../guides/zh/start.md)
- [OSTF Tools 如何工作](../../guides/zh/tools.md)
- [OSTF 动手听：从和弦谱到可交换的编曲](../../guides/zh/workshop.md)

## 规范与兼容性

- [固定的 OSTF 5.4.0 基准版本](baseline/README.md)
- [OSTF 6.0 架构提案](spec/6.0/ARCHITECTURE.md)
- [OSTF 6.0 开发章程](spec/6.0/CHARTER.md)
- [兼容与迁移](spec/6.0/COMPATIBILITY_AND_MIGRATION.md)
- [符合性与版本管理](spec/6.0/CONFORMANCE_AND_VERSIONING.md)
- [设计决策与待解决的问题](spec/6.0/DECISIONS.md)
- [草案模式及从 5.4 继承的内容](spec/6.0/DRAFT_SCHEMA_BUNDLE.md)
- [6.0 草案中的检查与转换边界](spec/6.0/INSPECTION_AND_CONVERSION.md)
- [原生格式迁移约定草案](spec/6.0/NATIVE_MIGRATION_DRAFT.md)
- [OSTF Tools 互操作草案](spec/6.0/OSTF_TOOLS_DRAFT.ja.md)
- [OSTF 编辑互动性工具](spec/6.0/OSTF_TOOLS_EDITING_PROFILE.md)
- [OSTF Tools 参数目录](spec/6.0/OSTF_TOOLS_PARAMETER_CATALOG.md)
- [OSTF 工具项目同步](spec/6.0/OSTF_TOOLS_PROJECT_SYNC.md)
- [工程包读取与兼容性边界](spec/6.0/PACKAGE_READER_BOUNDARIES.md)
- [Open Song Timeline Format 6.0](spec/6.0/SPECIFICATION.md)
- [跟踪冷却和不冷却](spec/6.0/TRACK_FREEZE_DRAFT.md)

## SDK 手册与操作约定

- [SDK 操作支持范围](docs/SDK_COVERAGE_PLAN.md)
- [OSTF SDK 功能 API 架构](sdk/API_ARCHITECTURE.ja.md)
- [SDK 操作约定](sdk/API_REFERENCE.md)
- [SDK 开发者手册](sdk/DEVELOPER_GUIDE.ja.md)
- [SDK 公开 API 声明](sdk/PUBLIC_API_INDEX.md)
- [OSTF SDK](sdk/README.md)
- [C++ SDK 开发预览版](sdk/cpp/README.md)
- [C++ Portable DSP](sdk/portable-dsp/README.md)
- [Python 版 OSTF SDK](sdk/python/README.md)
- [Rust SDK 预览版](sdk/rust/README.md)
- [TypeScript 和 JavaScript 版 OSTF SDK](sdk/typescript/README.md)

## 各编程语言的 API 参考

- [C++ API（预览）](sdk/reference/cpp/README.md)
- [JavaScript API](sdk/reference/javascript/README.md)
- [Python API](sdk/reference/python/README.md)
- [Rust API（预览）](sdk/reference/rust/README.md)
- [TypeScript API](sdk/reference/typescript/README.md)

## 歌曲与示例

- [演示歌曲与示例文件](examples/README.md)
- [修改候选 OSTFP 标题并重新生成验证记录](examples/sdk/candidate-manifest-evidence.ja.md)
- [拆分候选 OSTFP 中的音符](examples/sdk/candidate-note-split.md)
- [在候选 OSTFP 中保存宿主扩展](examples/sdk/candidate-production-host-extension.md)
- [在草案格式中采用候选结果](examples/sdk/draft-adoption.md)
- [将独立草案乐谱投影到 5.4](examples/sdk/draft-core-baseline-projection.md)
- [采用由 SDK 创建的音符候选结果](examples/sdk/draft-note-candidate-adoption.md)
- [检查 Efficient Exchange 1.0.0 清单请求](examples/sdk/efficient-inventory-request.md)
- [展开 Lite 1.0.0 歌曲](examples/sdk/lite-expansion.md)
- [诊断 DAW 的 OSTF 采集数据](examples/sdk/musicxml-playback/DAW_DIAGNOSTICS.md)
- [MusicXML 记谱与播放示例](examples/sdk/musicxml-playback/README.md)
- [验证 OSTFP 工程中的 Audio Model](examples/sdk/ostfp-audio-model.md)
- [OSTFP 1.4 的制作附件](examples/sdk/ostfp-production-attachment.md)
- [更新 OSTFP 曲名修改后的引用](examples/sdk/ostfp-title-rebinding.md)
- [比较 OSTF 工具编辑器在两个主机](examples/sdk/tools-editing/README.md)
- [检查轨道冻结状态（草案）](examples/sdk/track-freeze/README.md)
- [阅读 OSTF 和 OSTFP 验证器诊断](examples/sdk/validator-diagnostics.ja.md)

## 开发与发布

- [仓库开发指南](repository-instructions.md)
- [变更日志](CHANGELOG.md)
- [初始开发套件文件索引](FILE_INDEX.md)
- [许可适用范围](LICENSE-POLICY.md)
- [声明](NOTICE.md)
- [使用编程助手开发 DAW 和 OSTF Tools](docs/AI_DEVELOPMENT_GUIDE.ja.md)
- [Codex 设置说明与来源](docs/CODEX_SETUP_NOTES.md)
- [OSTF 6.0 开发计划](docs/DEVELOPMENT_PLAN.ja.md)
- [OSTF Tools 多格式插件操作设计](docs/OSTF_TOOLS_MULTIFORMAT_DESIGN.ja.md)
- [开发与验证记录](docs/PROGRESS.md)
- [OSTF 发布状态与分发政策](docs/RELEASE_POLICY.ja.md)
- [统一维护规范与 SDK](docs/REPOSITORY_WORKFLOW.ja.md)
- [模式与文档的维护](docs/SCHEMA_AND_DOCUMENTATION.md)
- [OSTF 6 初始开发套件报告](docs/STARTER_REPORT.md)
- [OSTF 6.0.0 · OSTF SDK 0.1.0](docs/releases/OSTF-6.0.0-SDK-0.1.0.md)
- [SDK 0.10.0 候选版本](docs/releases/SDK-0.10.0.md)
- [SDK 0.11.0 候选版](docs/releases/SDK-0.11.0.md)
- [OSTF SDK 0.12.0](docs/releases/SDK-0.12.0.md)
- [OSTF SDK 0.13.0](docs/releases/SDK-0.13.0.md)
- [OSTF SDK 0.13.1](docs/releases/SDK-0.13.1.md)
- [OSTF SDK 0.13.2](docs/releases/SDK-0.13.2.md)
- [OSTF SDK 0.14.0](docs/releases/SDK-0.14.0.md)
- [OSTF SDK 0.15.0](docs/releases/SDK-0.15.0.md)
- [OSTF SDK 0.2.0](docs/releases/SDK-0.2.0.md)
- [OSTF SDK 0.3.0](docs/releases/SDK-0.3.0.md)
- [OSTF SDK 0.4.0](docs/releases/SDK-0.4.0.md)
- [OSTF SDK 0.5.0](docs/releases/SDK-0.5.0.md)
- [OSTF SDK 0.6.0](docs/releases/SDK-0.6.0.md)
- [OSTF SDK 0.7.0](docs/releases/SDK-0.7.0.md)
- [SDK 0.8.0 发布候选](docs/releases/SDK-0.8.0.md)
- [SDK 0.9.0 候选版](docs/releases/SDK-0.9.0.md)
