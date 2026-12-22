# OSTF SDK 图解 API 参考

[![English](../../docs/images/nav/lang-en.svg)](README.md) [![日本語](../../docs/images/nav/lang-ja.svg)](README.ja.md) [![Español](../../docs/images/nav/lang-es.svg)](README.es.md) [![简体中文](../../docs/images/nav/lang-zh.svg)](README.zh.md)

[功能 API 分组与 SDK 1.0 计划](../../docs/read/zh/sdk/API_ARCHITECTURE.ja.md)

[按应用用途选择 SDK，并运行 C++ 和 Rust 示例](../../docs/OVERVIEW.zh.md#choose-sdk)

从音乐任务或编程语言开始选择 API。每个条目都说明适用场景、可得到的结果和调用方式。全景图展示各项操作对应的 OSTF 领域。 [OSTF 全景图](../../docs/OVERVIEW.zh.md)

<a id="lite-stable-scope"></a>

## OSTF Lite 的稳定范围

SDK 1.0 契约覆盖 TypeScript、JavaScript 和 Python 中从 Lite 1.0.0 到 Core 5.4.0 的展开，以及约定范围内从 Core 和 OSTFP 到 Lite 的转换。内容标识为 Lite 的旧 `.ostfl.json` 文件也能展开，同时保留原始字节。迁移至 Core 6.0 是独立步骤。

保存前请检查结果。`complete` 提供无省略的候选，`partial` 提供仅包含已授权省略的候选，`rejected` 提供无候选的报告。每个 SDK 的报告可用于核对其实际输出字节。

[展开契约](../API_REFERENCE.md#lite-expansion) · [Core 转换结果](../API_REFERENCE.md#core-to-lite-result) · [OSTFP 转换结果](../API_REFERENCE.md#ostfp-to-lite-result)

## 按编程语言查找

| 编程语言 | 收录范围 |
|---|---|
| [TypeScript](../../docs/read/zh/sdk/reference/typescript/README.md) | 公开函数、类、类型、常量及 SQLite 子路径。 |
| [JavaScript](../../docs/read/zh/sdk/reference/javascript/README.md) | 运行时可导入的 ES 模块导出。 |
| [Python](../../docs/read/zh/sdk/reference/python/README.md) | `ostf_sdk.__all__` 中的名称及公开类声明的成员。 |
| [C++](../../docs/read/zh/sdk/reference/cpp/README.md) | 预览版公开头文件，含可选的 VST3 发现草案。 |
| [Rust](../../docs/read/zh/sdk/reference/rust/README.md) | 预览版 crate 的公开项、重新导出项及固有方法。 |

<a id="how-to-use-the-reference"></a>

## 按任务查找 API

| API | 使用场景 |
|---|---|
| [read_core_note_window](../../docs/read/zh/sdk/reference/python/score.md#read_core_note_window) | 查找选区内正在发声的音符 |
| [read_core_visit_note_window](../../docs/read/zh/sdk/reference/python/score.md#read_core_visit_note_window) | 查找反复时采用的录制片段 |
| [writeDraftCoreNoteSplits](../../docs/read/zh/sdk/reference/typescript/tools.md#writedraftcorenotesplits) | 将一个持续音拆为两次发音并留出休止 |
| [writeDraftCoreNoteVelocities](../../docs/read/zh/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) | 只修改选中音符的力度 |
| [sample_expression_source_lane](../../docs/read/zh/sdk/reference/python/audio.md#sample_expression_source_lane) | 读取表情曲线的采样值 |
| [interpret_expression_velocity](../../docs/read/zh/sdk/reference/python/audio.md#interpret_expression_velocity) | 根据表情提出 MIDI 力度建议 |
| [ostfElapsedScoreSeconds](../../docs/read/zh/sdk/reference/cpp/archive.md#ostfelapsedscoreseconds) | 把跨越速度变化的两拍换算成秒 |
| [OstfHarmonySpan](../../docs/read/zh/sdk/reference/cpp/archive.md#ostfharmonyspan) | 在时间线上显示和弦区间 |
| [expand_lite](../../docs/read/zh/sdk/reference/python/migrate.md#expand_lite) | 把 Lite 和弦谱展开为乐谱 |
| [render_portable_dsp_serial](../../docs/read/zh/sdk/reference/python/audio.md#render_portable_dsp_serial) | 在 PCM 上应用受支持的增益和延迟操作 |

<a id="譜面の選択範囲を読む例"></a>

## 选区中有哪些音符在发声？

在 480 PPQ 的钢琴卷帘中选择从 360 tick 到 600 tick 的区间，不含终点。旋律音在选区前开始，在选区后结束；结果保留原始起点和时长。最后一个节奏事件使用打击乐槽位 `brush`，没有指定音高。

![与选区重叠的旋律音和打击乐](../../docs/images/api/zh/core-note-window.svg)

[TypeScript](../../docs/read/zh/sdk/reference/typescript/score.md#readcorenotewindow) · [JavaScript](../../docs/read/zh/sdk/reference/javascript/score.md#readcorenotewindow) · [Python](../../docs/read/zh/sdk/reference/python/score.md#read_core_note_window) · [反复时让一条轨道休止](../../docs/guides/zh/score.md#visit-parts)

`Draft` 和 `Candidate` 是公开名称的一部分。支持的版本、限制和诊断见各项操作的约定。

[各项操作约定](../../docs/read/zh/sdk/API_REFERENCE.md) · [安装 SDK](../../docs/guides/zh/start.md) · [支持范围](../../docs/read/zh/docs/SDK_COVERAGE_PLAN.md) · [规范与字段](../../docs/read/zh/docs/SPECIFICATION.md)
