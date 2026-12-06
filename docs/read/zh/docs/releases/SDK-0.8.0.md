<a id="sdk-080-release-candidate"></a>
# SDK 0.8.0 发布候选

[![English](../../../../images/nav/lang-en.svg)](../../../en/docs/releases/SDK-0.8.0.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/docs/releases/SDK-0.8.0.md) [![Español](../../../../images/nav/lang-es.svg)](../../../es/docs/releases/SDK-0.8.0.md) [![简体中文](../../../../images/nav/lang-zh.svg)](SDK-0.8.0.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../releases/SDK-0.8.0.md)



此开发版本为 TypeScript/JavaScript 和 Python SDK 添加三项操作。应用可以继续使用现有 OSTF 文件。已发布的规范为 OSTF 6.0.0。

在源时间轴上读取所选片段区间内记录的控制器、触后和弯音等事件。

`readCoreMidiEventWindow` · `read_core_midi_event_window` · `CoreWindowMidiEvent` · [MIDI](../../../../guides/zh/score.md#midi-messages)

将收到的文件与 Core 中的素材 ID 核对。有已保存的哈希时可以确认录音；没有哈希时返回所提供文件的标识。

`inspectSuppliedCoreResource` · `inspect_supplied_core_resource` · [Daybreak](../../../../OVERVIEW.zh.md#standalone-media)

编辑器打开旧歌曲时，可以把原录音保留在新文件旁边。此开发版 API 对转换器支持的独立 Core 5.4.0 歌曲返回 Core 6.0.0。

`migrateCoreWithSuppliedResources` · `migrate_core_with_supplied_resources` · [Core 5.4 → 6.0](../../sdk/API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings)

C++ 和 Rust 继续作为预览版。录音和工程示例使用本地文件。网络、媒体解码和实时 MIDI 播放由宿主实现。

[有效交换](../../../../guides/zh/workshop.md#exchange) · [SDK API](../../../../../sdk/reference/README.zh.md)
