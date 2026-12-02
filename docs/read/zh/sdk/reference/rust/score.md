<a id="rust--preview--read-scores-notes-timing-and-history"></a>
# Rust（预览） · 读取乐谱、音符、时间与编辑历史

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/rust/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/rust/score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/rust/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](score.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/rust/score.md)



读取乐谱、音符、时间与编辑历史

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [elapsed_sample_frames](#elapsed_sample_frames) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [elapsed_score_seconds](#elapsed_score_seconds) | 显示所选乐段的演奏时长。 | 返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。 |
| [inspect_score_overview](#inspect_score_overview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [SampleFrameFraction](#sampleframefraction) | 将乐谱区间换算为缓冲区长度。 | 以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。 |
| [ScoreClipOverview](#scoreclipoverview) | 在编曲界面放置片段并列出其中音符。 | 查看片段标识、起点、长度及所含音符。 |
| [ScoreKeyChangeOverview](#scorekeychangeoverview) | 在时间线显示歌曲中途的转调。 | 查看各变更位置与从该处生效的调。 |
| [ScoreKeyOverview](#scorekeyoverview) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [ScoreKeyState](#scorekeystate) | 查看歌曲的调性是否已确定。 | 区分显式声明的状态，使用已提供的主音和调式。 |
| [ScoreMeterOverview](#scoremeteroverview) | 随拍号变化绘制拍和小节参考线。 | 取得生效位置及拍号的分子和分母。 |
| [ScoreNoteOverview](#scorenoteoverview) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [ScoreNoteTarget](#scorenotetarget) | 分别在钢琴卷帘与打击乐轨上绘制音符。 | 读取音符位置、时长和发音目标，区分音高与打击乐声音槽。 |
| [ScoreOverview](#scoreoverview) | 用 Rust 打开乐谱并列出曲式与各轨音符。 | 利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。 |
| [ScorePerformancePlanRoute](#scoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [ScoreSectionOverview](#scoresectionoverview) | 在时间线上显示前奏、副歌等区段。 | 按区段 ID、名称、起点和长度确定标签及范围。 |
| [ScoreSpecialTrackOverview](#scorespecialtrackoverview) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [ScoreSpecialTrackTarget](#scorespecialtracktarget) | 区分歌词、声部等专用轨道和普通音符轨道。 | 识别专用轨道类型以及它引用的文档、声部或轨道。 |
| [ScoreTempoOverview](#scoretempooverview) | 在速度轨上放置速度切换点。 | 读取生效 tick 和从该处起的 BPM。 |
| [ScoreTrackOverview](#scoretrackoverview) | 从轨道列表中查找某个声部所属的片段。 | 一并读取轨道 ID、名称及所属片段。 |
| [ScoreVisitPart](#scorevisitpart) | 检查仅在第二遍反复时更改演奏指令的声部。 | 读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。 |
| [SuppliedCoreResource](#suppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |

## elapsed_sample_frames

[EN](../../../../en/sdk/reference/rust/score.md#elapsed_sample_frames) · [JA](../../../../ja/sdk/reference/rust/score.md#elapsed_sample_frames) · [ES](../../../../es/sdk/reference/rust/score.md#elapsed_sample_frames)

**使用场景**　将乐谱区间换算为音频缓冲区长度。

**可以获得什么**　以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![44.1 kHz 下两拍的音频帧数](../../../../../images/workflows/zh/selection-time.svg)

在 44,100 Hz 下，此文件的第一拍占 42,336 帧，第二拍占 21,168 帧，共计 63,504 帧。仅选择第一个 tick 得到 441/10 帧（44.1 帧）。宿主可以保留分数，直到需要确定波形或缓冲区的整数边界。

按指定采样率和原始十进制 BPM 计算源 tick 半开区间的音频帧数，返回最简分数，舍入方式由宿主选择。

~~~rust
pub fn elapsed_sample_frames( score: &ByteSequence, start_tick: u64, end_tick: u64, sample_rate_hz: u32, ) -> Result<SampleFrameFraction, ByteError>
~~~

**返回值** `Result<SampleFrameFraction, ByteError>`

[声明](../../../../../../sdk/rust/src/score_frames.rs#L68) · [操作约定](../../API_REFERENCE.md#match-an-audio-boundary-to-the-tempo-saved-in-the-score) · [调用示例](../../../../../../sdk/rust/examples/selection_time.rs#L26)

## elapsed_score_seconds

[EN](../../../../en/sdk/reference/rust/score.md#elapsed_score_seconds) · [JA](../../../../ja/sdk/reference/rust/score.md#elapsed_score_seconds) · [ES](../../../../es/sdk/reference/rust/score.md#elapsed_score_seconds)

**使用场景**　显示所选乐段的演奏时长。

**可以获得什么**　返回两个乐谱 tick 之间的秒数，并计入速度变化。在 480 PPQ 下，一拍 120 BPM 加一拍 60 BPM 共 1.5 秒。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![相同 480 tick 的 2 區域 tempo 改變前後的秒數與比較](../../../../../images/api/zh/tempo.svg)

在 120 BPM 时一拍为 0.5 秒，在 60 BPM 时一拍为 1 秒。选区内两拍的总播放时长为 1.5 秒。

按每个源 tick 的有效速度计算选区 [start_tick, end_tick) 的秒数。此时钟不计演奏计划中的重复。

~~~rust
pub fn elapsed_score_seconds(score: &ScoreOverview, start_tick: u64, end_tick: u64) -> Result<f64, ByteError>
~~~

**返回值** `Result<f64, ByteError>`

[声明](../../../../../../sdk/rust/src/score.rs#L280) · [操作约定](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor) · [调用示例](../../../../../../sdk/rust/examples/selection_time.rs#L30)

## inspect_score_overview

[EN](../../../../en/sdk/reference/rust/score.md#inspect_score_overview) · [JA](../../../../ja/sdk/reference/rust/score.md#inspect_score_overview) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_score_overview)

**使用场景**　用 Rust 打开乐谱并列出曲式与各轨音符。

**可以获得什么**　利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

阅读显示的有限分数投影。提供的原始比特保留。

~~~rust
pub fn inspect_score_overview(score: &ByteSequence) -> Result<ScoreOverview, ByteError>
~~~

**返回值** `Result<ScoreOverview, ByteError>`

[声明](../../../../../../sdk/rust/src/score.rs#L274) · [调用示例](../../../../../../sdk/rust/examples/selection_time.rs#L29)

## inspect_score_performance_plan_route

[EN](../../../../en/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [JA](../../../../ja/sdk/reference/rust/score.md#inspect_score_performance_plan_route) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_score_performance_plan_route)

**使用场景**　查看有反复和跳转的歌曲中各小节的演奏顺序。

**可以获得什么**　根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查一个最终计划从准确的单独 5.4 或候选人 6.0 分比比特。它检查时间,订单和跟踪参考,而无需应用播放。

~~~rust
pub fn inspect_score_performance_plan_route(score: &ByteSequence, plan_id: &str) -> Result<ScorePerformancePlanRoute, ByteError>
~~~

**返回值** `Result<ScorePerformancePlanRoute, ByteError>`

[声明](../../../../../../sdk/rust/src/score.rs#L27) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_supplied_core_resource

[EN](../../../../en/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [JA](../../../../ja/sdk/reference/rust/score.md#inspect_supplied_core_resource) · [ES](../../../../es/sdk/reference/rust/score.md#inspect_supplied_core_resource)

**使用场景**　按 ID 检查收到的文件是否匹配独立 Core 资源。

**可以获得什么**　读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![核对两个时长相同的 WAV](../../../../../images/workshop/zh/recording-identity.svg)

两段 Daybreak 录音均长 15 秒。第四小节不同，只有原始录音匹配保存的哈希。

根据 Core 5.4.0 或 6.0.0 的资源 ID 核对宿主选定的字节。两个快照均保留原始字节，声明中的 URI 原样返回。调用方决定是否及如何获取文件。核对过程不解码音频。

~~~rust
pub fn inspect_supplied_core_resource( score: &ByteSequence, resource_id: &str, supplied: &ByteSequence, ) -> Result<SuppliedCoreResource, ByteError>
~~~

**返回值** `Result<SuppliedCoreResource, ByteError>`

[声明](../../../../../../sdk/rust/src/score_resource.rs#L23) · [操作约定](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [调用示例](../../../../../../sdk/rust/examples/check_recording.rs#L34)

## SampleFrameFraction

[EN](../../../../en/sdk/reference/rust/score.md#sampleframefraction) · [JA](../../../../ja/sdk/reference/rust/score.md#sampleframefraction) · [ES](../../../../es/sdk/reference/rust/score.md#sampleframefraction)

**使用场景**　将乐谱区间换算为音频缓冲区长度。

**可以获得什么**　以既约分数取得指定采样率下的经过帧数，由宿主决定舍入方式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

宿主选择整数边界之前，以音频帧数表示的时长。

~~~rust
pub struct SampleFrameFraction
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `numerator: u64` | — |
| `denominator: u64` | — |

**使用的** [elapsed_sample_frames](score.md#elapsed_sample_frames)

[声明](../../../../../../sdk/rust/src/score_frames.rs#L7)

## ScoreClipOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoreclipoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoreclipoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoreclipoverview)

**使用场景**　在编曲界面放置片段并列出其中音符。

**可以获得什么**　查看片段标识、起点、长度及所含音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreClipOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: String` | — |
| `name: Option<String>` | — |
| `enabled: bool` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `note_count: usize` | — |
| `notes: Vec<ScoreNoteOverview>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L244)

## ScoreKeyChangeOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorekeychangeoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorekeychangeoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeychangeoverview)

**使用场景**　在时间线显示歌曲中途的转调。

**可以获得什么**　查看各变更位置与从该处生效的调。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreKeyChangeOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: String` | — |
| `at_tick: u64` | — |
| `key: ScoreKeyOverview` | — |
| `label: Option<String>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L192)

## ScoreKeyOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorekeyoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorekeyoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeyoverview)

**使用场景**　查看歌曲的调性是否已确定。

**可以获得什么**　区分显式声明的状态，使用已提供的主音和调式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreKeyOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `state: ScoreKeyState` | — |
| `label: Option<String>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L186)

## ScoreKeyState

[EN](../../../../en/sdk/reference/rust/score.md#scorekeystate) · [JA](../../../../ja/sdk/reference/rust/score.md#scorekeystate) · [ES](../../../../es/sdk/reference/rust/score.md#scorekeystate)

**使用场景**　查看歌曲的调性是否已确定。

**可以获得什么**　区分显式声明的状态，使用已提供的主音和调式。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub enum ScoreKeyState
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `Tonal { step: char, alter: i8, mode: String }` | — |
| `Atonal` | — |
| `Unspecified` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L179)

## ScoreMeterOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoremeteroverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoremeteroverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoremeteroverview)

**使用场景**　随拍号变化绘制拍和小节参考线。

**可以获得什么**　取得生效位置及拍号的分子和分母。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreMeterOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `at_tick: u64` | — |
| `numerator: u8` | — |
| `denominator: u8` | — |
| `beat_groups: Option<Vec<u8>>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L220)

## ScoreNoteOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorenoteoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorenoteoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorenoteoverview)

**使用场景**　分别在钢琴卷帘与打击乐轨上绘制音符。

**可以获得什么**　读取音符位置、时长和发音目标，区分音高与打击乐声音槽。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreNoteOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: String` | — |
| `relative_start_tick: i64` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `target: ScoreNoteTarget` | — |
| `velocity: Option<u8>` | — |
| `enabled: bool` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L261)

## ScoreNoteTarget

[EN](../../../../en/sdk/reference/rust/score.md#scorenotetarget) · [JA](../../../../ja/sdk/reference/rust/score.md#scorenotetarget) · [ES](../../../../es/sdk/reference/rust/score.md#scorenotetarget)

**使用场景**　分别在钢琴卷帘与打击乐轨上绘制音符。

**可以获得什么**　读取音符位置、时长和发音目标，区分音高与打击乐声音槽。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub enum ScoreNoteTarget
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `Pitch(u8)` | — |
| `SoundSlot(String)` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L255)

## ScoreOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoreoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoreoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoreoverview)

**使用场景**　用 Rust 打开乐谱并列出曲式与各轨音符。

**可以获得什么**　利用曲名、PPQ、速度、拍号、区段、轨道和片段概要构建视图。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `version: String` | — |
| `title: String` | — |
| `primary_melody_track_id: Option<String>` | — |
| `melody_track_ids: Option<Vec<String>>` | — |
| `primary_lyric_document_id: Option<String>` | — |
| `special_tracks: Vec<ScoreSpecialTrackOverview>` | — |
| `ppq: u32` | — |
| `tempos: Vec<ScoreTempoOverview>` | — |
| `meters: Vec<ScoreMeterOverview>` | — |
| `sections: Vec<ScoreSectionOverview>` | — |
| `initial_key: Option<ScoreKeyOverview>` | — |
| `key_changes: Vec<ScoreKeyChangeOverview>` | — |
| `duration_ticks: Option<u64>` | — |
| `bar_origin_tick: Option<u64>` | — |
| `tracks: Vec<ScoreTrackOverview>` | — |

**使用的** [elapsed_score_seconds](score.md#elapsed_score_seconds) · [inspect_score_overview](score.md#inspect_score_overview)

[声明](../../../../../../sdk/rust/src/score.rs#L160) · [操作约定](../../API_REFERENCE.md#show-the-duration-of-a-selection-in-a-rust-editor)

## ScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/rust/score.md#scoreperformanceplanroute) · [JA](../../../../ja/sdk/reference/rust/score.md#scoreperformanceplanroute) · [ES](../../../../es/sdk/reference/rust/score.md#scoreperformanceplanroute)

**使用场景**　查看有反复和跳转的歌曲中各小节的演奏顺序。

**可以获得什么**　根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

订购的Finite Score 计划的时间路线,没有会议 anchor。

~~~rust
pub struct ScorePerformancePlanRoute
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `plan_id: String` | — |
| `default_realization: String` | — |
| `visits: Vec<OstfpPreparedVisit>` | — |
| `visit_segments: Vec<Vec<OstfpPreparedSegment>>` | — |
| `visit_parts: Vec<Vec<ScoreVisitPart>>` | — |

**使用的** [inspect_score_performance_plan_route](score.md#inspect_score_performance_plan_route)

[声明](../../../../../../sdk/rust/src/score.rs#L8)

## ScoreSectionOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoresectionoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoresectionoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoresectionoverview)

**使用场景**　在时间线上显示前奏、副歌等区段。

**可以获得什么**　按区段 ID、名称、起点和长度确定标签及范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreSectionOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `start_tick: u64` | — |
| `duration_ticks: u64` | — |
| `role: Option<String>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L228)

## ScoreSpecialTrackOverview

[EN](../../../../en/sdk/reference/rust/score.md#scorespecialtrackoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scorespecialtrackoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scorespecialtrackoverview)

**使用场景**　区分歌词、声部等专用轨道和普通音符轨道。

**可以获得什么**　识别专用轨道类型以及它引用的文档、声部或轨道。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreSpecialTrackOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `target: ScoreSpecialTrackTarget` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L200)

## ScoreSpecialTrackTarget

[EN](../../../../en/sdk/reference/rust/score.md#scorespecialtracktarget) · [JA](../../../../ja/sdk/reference/rust/score.md#scorespecialtracktarget) · [ES](../../../../es/sdk/reference/rust/score.md#scorespecialtracktarget)

**使用场景**　区分歌词、声部等专用轨道和普通音符轨道。

**可以获得什么**　识别专用轨道类型以及它引用的文档、声部或轨道。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub enum ScoreSpecialTrackTarget
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `Lyrics { document_id: String, voice_ids: Option<Vec<String>> }` | — |
| `Vocal { voice_id: String, track_id: String, document_id: String }` | — |
| `Chorus { member_track_ids: Vec<String> }` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L207)

## ScoreTempoOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoretempooverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoretempooverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoretempooverview)

**使用场景**　在速度轨上放置速度切换点。

**可以获得什么**　读取生效 tick 和从该处起的 BPM。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreTempoOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `at_tick: u64` | — |
| `bpm: f64` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L214)

## ScoreTrackOverview

[EN](../../../../en/sdk/reference/rust/score.md#scoretrackoverview) · [JA](../../../../ja/sdk/reference/rust/score.md#scoretrackoverview) · [ES](../../../../es/sdk/reference/rust/score.md#scoretrackoverview)

**使用场景**　从轨道列表中查找某个声部所属的片段。

**可以获得什么**　一并读取轨道 ID、名称及所属片段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~rust
pub struct ScoreTrackOverview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: String` | — |
| `name: String` | — |
| `clips: Vec<ScoreClipOverview>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L237)

## ScoreVisitPart

[EN](../../../../en/sdk/reference/rust/score.md#scorevisitpart) · [JA](../../../../ja/sdk/reference/rust/score.md#scorevisitpart) · [ES](../../../../es/sdk/reference/rust/score.md#scorevisitpart)

**使用场景**　检查仅在第二遍反复时更改演奏指令的声部。

**可以获得什么**　读取该 Visit 的目标轨道、演奏方式、已指定的角色及被替代的指令。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

一个作者创作的轨道实现和一个最终访问的选项角色。

~~~rust
pub struct ScoreVisitPart
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: String` | — |
| `realization: String` | — |
| `role: Option<String>` | — |
| `replaces_direction_ids: Option<Vec<String>>` | — |

[声明](../../../../../../sdk/rust/src/score.rs#L18)

## SuppliedCoreResource

[EN](../../../../en/sdk/reference/rust/score.md#suppliedcoreresource) · [JA](../../../../ja/sdk/reference/rust/score.md#suppliedcoreresource) · [ES](../../../../es/sdk/reference/rust/score.md#suppliedcoreresource)

**使用场景**　按 ID 检查收到的文件是否匹配独立 Core 资源。

**可以获得什么**　读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

为独立歌曲文件明确选定的录音或其他文件的标识信息。

~~~rust
pub struct SuppliedCoreResource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `resource_id: String` | — |
| `kind: String` | — |
| `uri: String` | — |
| `declared_sha256: Option<[u8; 32]>` | — |
| `score_sha256: [u8; 32]` | — |
| `score_byte_length: u64` | — |
| `resource_sha256: [u8; 32]` | — |
| `resource_byte_length: u64` | — |

**使用的** [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource)

[声明](../../../../../../sdk/rust/src/score_resource.rs#L8)
