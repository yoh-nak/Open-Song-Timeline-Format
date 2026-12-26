<a id="python--read-scores-notes-timing-and-history"></a>
# Python · 读取乐谱、音符、时间与编辑历史

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](score.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/score.md)



读取乐谱、音符、时间与编辑历史

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [add_core_subtitle](#add_core_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [CoreInspection](#coreinspection) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [CoreInterchangeInspection](#coreinterchangeinspection) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [CoreLyricWindow](#corelyricwindow) | 将所选唱段连同歌词发送给另一个编辑器。 | 获取音符（含无歌词音符）、对齐组以及按单元 ID 索引的歌词文本。 |
| [CoreMeterPoint](#coremeterpoint) | ▁我想展示一组拍打和拍打 | 得到原始的Tick,刺激和保存的push组。 |
| [CoreMigrationSource](#coremigrationsource) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [CoreNotePlacement](#corenoteplacement) | 指定音高以及在全曲中的起止位置 | 指定 MIDI 音高、整数源 Tick 范围和音符 ID。 |
| [CoreResourceStructureDiagnostic](#coreresourcestructurediagnostic) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [CoreResourceStructureInspection](#coreresourcestructureinspection) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [CoreSongReferenceInspection](#coresongreferenceinspection) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [CoreSpecialTrackReferenceInspection](#corespecialtrackreferenceinspection) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [CoreSubtitleEditPreview](#coresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [CoreSubtitlePresenceEditPreview](#coresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [CoreTakeGroupDiagnostic](#coretakegroupdiagnostic) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [CoreTakeGroupInspection](#coretakegroupinspection) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [CoreTempoMeterMap](#coretempometermap) | ▁我想在同一个时间轴上 列出节奏和点 | 读取PPQ,两个独立的地图以及每个度量的起始和长度. |
| [CoreTempoPoint](#coretempopoint) | ▁我想得到保存的节点的 BPM▁不出错 | 原试题和季度试题 notesBPMget 默认分钟数。 |
| [CoreTitleEditPreview](#coretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [CoreVisitNote](#corevisitnote) | 区分同一谱面音符的多次演奏。 | 用 Visit ID 和演奏位置区分各次出现，并通过 note 追溯原片段、音符 ID 及编辑前区间。 |
| [CoreVocalReferenceInspection](#corevocalreferenceinspection) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [CoreWindowAlignment](#corewindowalignment) | 显示一个音节在哪几个音符上延唱。 | 获取原始音符及单元 ID 列表，包括区间外的音符，并读取可选的声部 ID。 |
| [CoreWindowMidiEvent](#corewindowmidievent) | 按类型查看同时发生的操作，核对作者写入的通道及目标音符。 | 获得源 tick、片段内偏移、该类型的原始数值及已写入的通道、顺序与目标音符 ID。 |
| [CoreWindowNote](#corewindownote) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [CoreWindowPhoneme](#corewindowphoneme) | 把作者写入的音素及原始时刻交给其他编辑器。 | 读取符号、音标体系、单元 ID、可选音符 ID、时间及指定的同刻顺序。 |
| [DraftTimeMapEvaluation](#drafttimemapevaluation) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluate_draft_core_time_map](#evaluate_draft_core_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluate_draft_ostfp_time_map](#evaluate_draft_ostfp_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [export_notation_multi_measure_rests](#export_notation_multi_measure_rests) | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 |
| [inspect_core](#inspect_core) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [inspect_core_migration_source](#inspect_core_migration_source) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [inspect_native_core_candidate](#inspect_native_core_candidate) | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 |
| [inspect_native_core_draft](#inspect_native_core_draft) | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 |
| [inspect_supplied_core_resource](#inspect_supplied_core_resource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [NativeHistoryEntry](#nativehistoryentry) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [NativeHistoryValidation](#nativehistoryvalidation) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [plan_transport_block](#plan_transport_block) | ▁我要指定回放块的读取部分,包括站点,搜索和回放. | ▁它不依赖于音频设备,你可以得到回放部分和以下位置. |
| [preview_core_subtitle_addition](#preview_core_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_core_subtitle_edit](#preview_core_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_core_subtitle_removal](#preview_core_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_core_title_edit](#preview_core_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [read_core_lyric_window](#read_core_lyric_window) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [read_core_midi_event_window](#read_core_midi_event_window) | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 |
| [read_core_note_window](#read_core_note_window) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [read_core_phoneme_window](#read_core_phoneme_window) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [read_core_tempo_meter_map](#read_core_tempo_meter_map) | ▁我想在歌曲的中间 展示DAW的时间和刺激标记 | ▁您可以获得所有核心节奏点并使用原始源滴答来刺激点. |
| [read_core_visit_note_window](#read_core_visit_note_window) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [read_notation_multi_measure_rests](#read_notation_multi_measure_rests) | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 |
| [remove_core_subtitle](#remove_core_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replace_candidate_core_title](#replace_candidate_core_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_core_subtitle](#replace_core_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_core_title](#replace_core_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [set_candidate_core_subtitle](#set_candidate_core_subtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [stage_core_midi_event_values](#stage_core_midi_event_values) | ▁我想在不显示屏幕的情况下编辑选定的 MIDI 事件值 |▁在已审查的核心分数中分阶段选定 MIDI 值 。|
| [stage_core_note_edits](#stage_core_note_edits) | ▁我要移动,拉伸, 并删除上面的音符▁在同一个剪辑。 | 原作的识别和选取可以确认,并可获得被保存的候选人. |
| [stage_core_note_placements](#stage_core_note_placements) | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 |
| [stage_notation_beams](#stage_notation_beams) | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 |
| [stage_notation_courtesy_accidentals](#stage_notation_courtesy_accidentals) | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 |
| [stage_notation_ending](#stage_notation_ending) | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 |
| [stage_notation_grace_notes](#stage_notation_grace_notes) | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 |
| [stage_notation_jump](#stage_notation_jump) | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 |
| [stage_notation_marks](#stage_notation_marks) | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 |
| [stage_notation_melody](#stage_notation_melody) | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 |
| [stage_notation_multi_measure_rests](#stage_notation_multi_measure_rests) | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 |
| [stage_notation_phrasing](#stage_notation_phrasing) | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 |
| [stage_notation_repeats](#stage_notation_repeats) | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 |
| [stage_notation_rests](#stage_notation_rests) | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 |
| [stage_notation_spelling](#stage_notation_spelling) | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 |
| [stage_notation_splits](#stage_notation_splits) | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 |
| [stage_notation_transposition](#stage_notation_transposition) | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 |
| [stage_piano_score](#stage_piano_score) | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 |
| [TransportBlock](#transportblock) | ▁我想得到回放的处理结果 | ▁您可以检查读取区和无声帧的数量,以及下面的回放状态. |
| [validate_candidate_core_take_groups](#validate_candidate_core_take_groups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validate_core_interchange](#validate_core_interchange) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [validate_core_resource_structure](#validate_core_resource_structure) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [validate_core_song_references](#validate_core_song_references) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [validate_core_special_track_references](#validate_core_special_track_references) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [validate_core_take_groups](#validate_core_take_groups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validate_core_vocal_references](#validate_core_vocal_references) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [validate_native_ostfp_history](#validate_native_ostfp_history) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |

## add_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#add_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#add_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#add_core_subtitle)

**使用场景**　为尚未设置副标题的乐谱添加副标题。

**可以获得什么**　得到添加了副标题的乐谱或项目字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

如果歌曲尚未设置副标题，就添加一个原文副标题。

~~~python
add_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**调用方式** `add_core_subtitle(source, expected, subtitle, max_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L275) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## CoreInspection

[EN](../../../../en/sdk/reference/python/score.md#coreinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coreinspection) · [ES](../../../../es/sdk/reference/python/score.md#coreinspection)

**使用场景**　显示独立乐谱的基本信息，同时保留原始数据。

**可以获得什么**　读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `format: str` | — |
| `version: str` | — |
| `title: str` | — |
| `ppq: int` | — |

**使用的** [inspect_core](score.md#inspect_core) · [inspect_native_core_candidate](score.md#inspect_native_core_candidate) · [inspect_native_core_draft](score.md#inspect_native_core_draft) · [open_project](archive.md#open_project)

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L20) · [操作约定](../../API_REFERENCE.md#open-a-score-or-project)

## CoreInterchangeInspection

[EN](../../../../en/sdk/reference/python/score.md#coreinterchangeinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coreinterchangeinspection) · [ES](../../../../es/sdk/reference/python/score.md#coreinterchangeinspection)

**使用场景**　检查乐谱中记录的外部格式来源资料与目标。

**可以获得什么**　检查原资料引用、摘要与目标，识别所需资源及待处理目标。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreInterchangeInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `core: CoreInspection` | — |
| `required_resource_ids: tuple[str, ...]` | — |
| `deferred_targets: tuple[str, ...]` | — |

**使用的** [validate_core_interchange](score.md#validate_core_interchange)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L17)

## CoreLyricWindow

[EN](../../../../en/sdk/reference/python/score.md#corelyricwindow) · [JA](../../../../ja/sdk/reference/python/score.md#corelyricwindow) · [ES](../../../../es/sdk/reference/python/score.md#corelyricwindow)

**使用场景**　将所选唱段连同歌词发送给另一个编辑器。

**可以获得什么**　获取音符（含无歌词音符）、对齐组以及按单元 ID 索引的歌词文本。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

区间内的音符、包含这些音符的完整对齐组及歌词单元的原文。

~~~python
CoreLyricWindow
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `notes: list[CoreWindowNote]` | — |
| `alignments: list[CoreWindowAlignment]` | — |
| `unit_text: dict[str, str]` | — |

**使用的** [read_core_lyric_window](score.md#read_core_lyric_window)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2026)

## CoreMeterPoint

[EN](../../../../en/sdk/reference/python/score.md#coremeterpoint) · [JA](../../../../ja/sdk/reference/python/score.md#coremeterpoint) · [ES](../../../../es/sdk/reference/python/score.md#coremeterpoint)

**使用场景**　▁我想展示一群刺激和刺激。

**可以获得什么**　得到原始的Tick,刺激和保存的push组。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

出处滴答、时间签名和可选作者分母单元组。

~~~python
CoreMeterPoint
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_tick: int` | — |
| `numerator: int` | — |
| `denominator: int` | — |
| `beat_groups: tuple[int, ...] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L21) · [操作约定](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreMigrationSource

[EN](../../../../en/sdk/reference/python/score.md#coremigrationsource) · [JA](../../../../ja/sdk/reference/python/score.md#coremigrationsource) · [ES](../../../../es/sdk/reference/python/score.md#coremigrationsource)

**使用场景**　迁移旧版 Score 前查找阻碍项。

**可以获得什么**　可查看原件、版本、素材声明及阻碍迁移的条目。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreMigrationSource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `format: str` | — |
| `version: str` | — |
| `inventory_status: str` | — |
| `inspection: CoreInspection \| None` | — |
| `song_reference_diagnostic: Diagnostic \| None` | — |
| `resources: tuple[CoreMigrationResource, ...]` | — |
| `blockers: tuple[CoreMigrationBlocker, ...]` | — |
| `special_track_diagnostic: Diagnostic \| None` | — |

**使用的** [inspect_core_migration_source](score.md#inspect_core_migration_source)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L756)

## CoreNotePlacement

[EN](../../../../en/sdk/reference/python/score.md#corenoteplacement) · [JA](../../../../ja/sdk/reference/python/score.md#corenoteplacement) · [ES](../../../../es/sdk/reference/python/score.md#corenoteplacement)

**使用场景**　指定音高以及在全曲中的起止位置。

**可以获得什么**　指定 MIDI 音高、整数源 Tick 范围和音符 ID。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

调用方指定 ID 和整数源 Tick 边界的有音高音符。

~~~python
CoreNotePlacement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick_exclusive: int` | — |
| `pitch: int` | — |

**使用的** [stage_core_note_placements](score.md#stage_core_note_placements) · [stage_notation_melody](score.md#stage_notation_melody) · [stage_piano_score](score.md#stage_piano_score)

[声明](../../../../../../sdk/python/src/ostf_sdk/_note_staging.py#L13) · [操作约定](../../API_REFERENCE.md#native-melody-editing)

## CoreResourceStructureDiagnostic

[EN](../../../../en/sdk/reference/python/score.md#coreresourcestructurediagnostic) · [JA](../../../../ja/sdk/reference/python/score.md#coreresourcestructurediagnostic) · [ES](../../../../es/sdk/reference/python/score.md#coreresourcestructurediagnostic)

**使用场景**　向用户标明独立乐谱中资源声明的问题位置。

**可以获得什么**　检查目标资源条目，通过诊断位置追踪结构问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreResourceStructureDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pointer: str` | — |
| `keyword: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L231)

## CoreResourceStructureInspection

[EN](../../../../en/sdk/reference/python/score.md#coreresourcestructureinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coreresourcestructureinspection) · [ES](../../../../es/sdk/reference/python/score.md#coreresourcestructureinspection)

**使用场景**　向用户标明独立乐谱中资源声明的问题位置。

**可以获得什么**　检查目标资源条目，通过诊断位置追踪结构问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreResourceStructureInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreResourceStructureDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_core_resource_structure](score.md#validate_core_resource_structure)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L237)

## CoreSongReferenceInspection

[EN](../../../../en/sdk/reference/python/score.md#coresongreferenceinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coresongreferenceinspection) · [ES](../../../../es/sdk/reference/python/score.md#coresongreferenceinspection)

**使用场景**　核对歌曲信息引用的旋律轨道或歌词文档。

**可以获得什么**　查看受检的 Song 引用能否解析。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreSongReferenceInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**使用的** [validate_core_song_references](score.md#validate_core_song_references)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L32)

## CoreSpecialTrackReferenceInspection

[EN](../../../../en/sdk/reference/python/score.md#corespecialtrackreferenceinspection) · [JA](../../../../ja/sdk/reference/python/score.md#corespecialtrackreferenceinspection) · [ES](../../../../es/sdk/reference/python/score.md#corespecialtrackreferenceinspection)

**使用场景**　打开专用轨道前核对其引用。

**可以获得什么**　检查引用能否解析到对应声部、文档等目标。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreSpecialTrackReferenceInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `core: CoreInspection` | — |
| `scope: str` | — |

**使用的** [validate_core_special_track_references](score.md#validate_core_special_track_references)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L92)

## CoreSubtitleEditPreview

[EN](../../../../en/sdk/reference/python/score.md#coresubtitleeditpreview) · [JA](../../../../ja/sdk/reference/python/score.md#coresubtitleeditpreview) · [ES](../../../../es/sdk/reference/python/score.md#coresubtitleeditpreview)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreSubtitleEditPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str` | — |
| `next_subtitle: str` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**使用的** [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit)

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L213)

## CoreSubtitlePresenceEditPreview

[EN](../../../../en/sdk/reference/python/score.md#coresubtitlepresenceeditpreview) · [JA](../../../../ja/sdk/reference/python/score.md#coresubtitlepresenceeditpreview) · [ES](../../../../es/sdk/reference/python/score.md#coresubtitlepresenceeditpreview)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreSubtitlePresenceEditPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_subtitle: str \| None` | — |
| `next_subtitle: str \| None` | — |
| `changed_pointers: tuple[Literal['/song/subtitle'], ...]` | — |

**使用的** [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) · [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal)

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L222)

## CoreTakeGroupDiagnostic

[EN](../../../../en/sdk/reference/python/score.md#coretakegroupdiagnostic) · [JA](../../../../ja/sdk/reference/python/score.md#coretakegroupdiagnostic) · [ES](../../../../es/sdk/reference/python/score.md#coretakegroupdiagnostic)

**使用场景**　切换录音片段前核对各条 take 与保存的 comp。

**可以获得什么**　按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreTakeGroupDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: Literal['invalid-id', 'duplicate-id', 'unresolved-track', 'unresolved-active-comp'] \| TakeSelectionDiagnosticCode \| TakeGroupReferenceCode \| TakeIntervalCode \| VisitOverrideCode \| ClipChoiceDiagnosticCode` | — |
| `pointer: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1526)

## CoreTakeGroupInspection

[EN](../../../../en/sdk/reference/python/score.md#coretakegroupinspection) · [JA](../../../../ja/sdk/reference/python/score.md#coretakegroupinspection) · [ES](../../../../es/sdk/reference/python/score.md#coretakegroupinspection)

**使用场景**　切换录音片段前核对各条 take 与保存的 comp。

**可以获得什么**　按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreTakeGroupInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `core: CoreInspection` | — |
| `diagnostics: tuple[CoreTakeGroupDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) · [validate_core_take_groups](score.md#validate_core_take_groups)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1532)

## CoreTempoMeterMap

[EN](../../../../en/sdk/reference/python/score.md#coretempometermap) · [JA](../../../../ja/sdk/reference/python/score.md#coretempometermap) · [ES](../../../../es/sdk/reference/python/score.md#coretempometermap)

**使用场景**　▁我要列出同一时间轴上的节奏和点。

**可以获得什么**　读取PPQ,两个独立的地图以及每个度量的起始和长度.

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

▁两个独立地图在一个原始的分数滴答钟上.

~~~python
CoreTempoMeterMap
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `ppq: int` | — |
| `duration_ticks: int \| None` | — |
| `bar_origin: int \| None` | — |
| `tempos: tuple[CoreTempoPoint, ...]` | — |
| `meters: tuple[CoreMeterPoint, ...]` | — |

**使用的** [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map)

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L31) · [操作约定](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTempoPoint

[EN](../../../../en/sdk/reference/python/score.md#coretempopoint) · [JA](../../../../ja/sdk/reference/python/score.md#coretempopoint) · [ES](../../../../es/sdk/reference/python/score.md#coretempopoint)

**使用场景**　▁我想得到保存的节点的 BPM 没有任何错误。

**可以获得什么**　原试题和季度试题 notesBPMget 默认分钟数。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

来源出价和准确减少的季度笔记BPM分数。

~~~python
CoreTempoPoint
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_tick: int` | — |
| `bpm_numerator: str` | — |
| `bpm_denominator: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L12) · [操作约定](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map)

## CoreTitleEditPreview

[EN](../../../../en/sdk/reference/python/score.md#coretitleeditpreview) · [JA](../../../../ja/sdk/reference/python/score.md#coretitleeditpreview) · [ES](../../../../es/sdk/reference/python/score.md#coretitleeditpreview)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreTitleEditPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_identity: ArtifactIdentity` | — |
| `result_identity: ArtifactIdentity` | — |
| `previous_title: str` | — |
| `next_title: str` | — |
| `changed_pointers: tuple[Literal['/song/title'], ...]` | — |

**使用的** [preview_core_title_edit](score.md#preview_core_title_edit)

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L157)

## CoreVisitNote

[EN](../../../../en/sdk/reference/python/score.md#corevisitnote) · [JA](../../../../ja/sdk/reference/python/score.md#corevisitnote) · [ES](../../../../es/sdk/reference/python/score.md#corevisitnote)

**使用场景**　在钢琴卷帘中区分同一原始音符的多次演奏。

**可以获得什么**　用 Visit ID 和演奏位置区分各次出现，并通过 note 追溯原片段、音符 ID 及编辑前区间。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![第二次陪伴休息2 track的演奏区](../../../../../images/api/zh/visit-parts.svg)

首次演奏包含节奏声部的两个音符。第二次该声部休止，只保留旋律。

作者笔记在一个终点访问中出现。源笔记保持其完整的门。

~~~python
CoreVisitNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `visit_id: str` | — |
| `note: CoreWindowNote` | — |
| `performance_start_tick: int` | — |
| `performance_end_tick: int` | — |

**使用的** [read_core_visit_note_window](score.md#read_core_visit_note_window)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1926) · [操作约定](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreVocalReferenceInspection

[EN](../../../../en/sdk/reference/python/score.md#corevocalreferenceinspection) · [JA](../../../../ja/sdk/reference/python/score.md#corevocalreferenceinspection) · [ES](../../../../es/sdk/reference/python/score.md#corevocalreferenceinspection)

**使用场景**　向歌声软件交付数据前，核对歌词、声部与音符。

**可以获得什么**　确定受检歌唱引用是否与乐谱内相应目标一致。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreVocalReferenceInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `core: CoreInspection` | — |
| `document_ids: tuple[str, ...]` | — |
| `voice_ids: tuple[str, ...]` | — |
| `scope: str` | — |

**使用的** [validate_core_vocal_references](score.md#validate_core_vocal_references)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L72)

## CoreWindowAlignment

[EN](../../../../en/sdk/reference/python/score.md#corewindowalignment) · [JA](../../../../ja/sdk/reference/python/score.md#corewindowalignment) · [ES](../../../../es/sdk/reference/python/score.md#corewindowalignment)

**使用场景**　显示一个音节在哪几个音符上延唱。

**可以获得什么**　获取原始音符及单元 ID 列表，包括区间外的音符，并读取可选的声部 ID。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![两个音符共用一个音节](../../../../../images/api/zh/lyric-window.svg)

D4 和 F4 共用“Ah”，E4 没有歌词。

原始歌词对齐组。即使跨越边界，也按保存顺序保留所有 ID。

~~~python
CoreWindowAlignment
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `unit_ids: tuple[str, ...]` | — |
| `note_ids: tuple[str, ...]` | — |
| `voice_id: str \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2016)

## CoreWindowMidiEvent

[EN](../../../../en/sdk/reference/python/score.md#corewindowmidievent) · [JA](../../../../ja/sdk/reference/python/score.md#corewindowmidievent) · [ES](../../../../es/sdk/reference/python/score.md#corewindowmidievent)

**使用场景**　按类型查看同时发生的操作，核对作者写入的通道及目标音符。

**可以获得什么**　获得源 tick、片段内偏移、该类型的原始数值及已写入的通道、顺序与目标音符 ID。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![持续 D4 期间的 MIDI 消息](../../../../../images/api/zh/midi-messages.svg)

起音力度为 80。持续发声期间 CC11 从 48 升至 96，通道和 D4 分别收到压力消息，弯音由 10240 回到中点 8192。

一条已保存的控制点及其消息的原始 MIDI 数值。

~~~python
CoreWindowMidiEvent
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `type: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `order: int \| None` | — |
| `channel: int \| None` | — |
| `target_note_id: str \| None` | — |
| `controller: int \| None` | — |
| `value: int \| None` | — |
| `program: int \| None` | — |
| `value14: int \| None` | — |
| `pitch: int \| None` | — |

**使用的** [read_core_midi_event_window](score.md#read_core_midi_event_window)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2150)

## CoreWindowNote

[EN](../../../../en/sdk/reference/python/score.md#corewindownote) · [JA](../../../../ja/sdk/reference/python/score.md#corewindownote) · [ES](../../../../es/sdk/reference/python/score.md#corewindownote)

**使用场景**　从已保存的 take 读取钢琴卷帘选区里正在发声的音符。

**可以获得什么**　读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
CoreWindowNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int \| None` | — |
| `sound_slot_id: str \| None` | — |
| `velocity: int \| None` | — |
| `probability: float` | — |

**使用的** [read_core_note_window](score.md#read_core_note_window)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1827) · [操作约定](../../API_REFERENCE.md#read-a-finite-visit-note-window)

## CoreWindowPhoneme

[EN](../../../../en/sdk/reference/python/score.md#corewindowphoneme) · [JA](../../../../ja/sdk/reference/python/score.md#corewindowphoneme) · [ES](../../../../es/sdk/reference/python/score.md#corewindowphoneme)

**使用场景**　把作者写入的音素及原始时刻交给其他编辑器。

**可以获得什么**　读取符号、音标体系、单元 ID、可选音符 ID、时间及指定的同刻顺序。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![读取提前进入的辅音](../../../../../images/api/zh/phoneme-window.svg)

歌手在副歌强拍前发出“Sa”的辅音。片段始于 3840 tick。s 提前 120 tick，从 3720 延续到 3880。元音 a 的区间是 3880–4440。

已写入的音素事件，包含原始片段偏移和完整的源时间区间。

~~~python
CoreWindowPhoneme
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `unit_id: str` | — |
| `alphabet: str` | — |
| `symbol: str` | — |
| `clip_offset_tick: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `note_id: str \| None` | — |
| `namespace: str \| None` | — |
| `order: int \| None` | — |

**使用的** [read_core_phoneme_window](score.md#read_core_phoneme_window)

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2074)

## DraftTimeMapEvaluation

[EN](../../../../en/sdk/reference/python/score.md#drafttimemapevaluation) · [JA](../../../../ja/sdk/reference/python/score.md#drafttimemapevaluation) · [ES](../../../../es/sdk/reference/python/score.md#drafttimemapevaluation)

**使用场景**　将草案乐谱或项目中的位置换算到另一时间坐标。

**可以获得什么**　计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
DraftTimeMapEvaluation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `map_id: str` | — |
| `from_clock_id: str` | — |
| `to_clock_id: str` | — |
| `coordinate: Fraction` | — |

**使用的** [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) · [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15)

## evaluate_draft_core_time_map

[EN](../../../../en/sdk/reference/python/score.md#evaluate_draft_core_time_map) · [JA](../../../../ja/sdk/reference/python/score.md#evaluate_draft_core_time_map) · [ES](../../../../es/sdk/reference/python/score.md#evaluate_draft_core_time_map)

**使用场景**　将草案乐谱或项目中的位置换算到另一时间坐标。

**可以获得什么**　计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

评估一个确认的单独草案,评分的非音频地图。

~~~python
evaluate_draft_core_time_map(source: bytes | bytearray, max_byte_length: int, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**调用方式** `evaluate_draft_core_time_map(source, max_byte_length, map_id, numerator, denominator)`

**返回值** `DraftTimeMapEvaluation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## evaluate_draft_ostfp_time_map

[EN](../../../../en/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map) · [JA](../../../../ja/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map) · [ES](../../../../es/sdk/reference/python/score.md#evaluate_draft_ostfp_time_map)

**使用场景**　将草案乐谱或项目中的位置换算到另一时间坐标。

**可以获得什么**　计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

评估包的验证生产所有权背景的地图。

~~~python
evaluate_draft_ostfp_time_map(source: bytes | bytearray, limits: OstfpLimits, map_id: str, numerator: int, denominator: int) -> DraftTimeMapEvaluation
~~~

**调用方式** `evaluate_draft_ostfp_time_map(source, limits, map_id, numerator, denominator)`

**返回值** `DraftTimeMapEvaluation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## export_notation_multi_measure_rests

[EN](../../../../en/sdk/reference/python/score.md#export_notation_multi_measure_rests) · [JA](../../../../ja/sdk/reference/python/score.md#export_notation_multi_measure_rests) · [ES](../../../../es/sdk/reference/python/score.md#export_notation_multi_measure_rests)

**使用场景**　导出前检查多小节休止符。

**可以获得什么**　返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

为所选版本导出多小节休止符并报告显示损失。

~~~python
export_notation_multi_measure_rests(source: bytes | bytearray, target: str, allow_display_loss: bool=False) -> tuple[ByteSequence | None, tuple[str, ...]]
~~~

**调用方式** `export_notation_multi_measure_rests(source, target, allow_display_loss)`

**返回值** `tuple[ByteSequence | None, tuple[str, ...]]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1393) · [操作约定](../../API_REFERENCE.md#multi-measure-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/multi-rests.py#L25)

## inspect_core

[EN](../../../../en/sdk/reference/python/score.md#inspect_core) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_core) · [ES](../../../../es/sdk/reference/python/score.md#inspect_core)

**使用场景**　显示独立乐谱的基本信息，同时保留原始数据。

**可以获得什么**　读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查核心代数据并保留准确的比特,或升级 SdkError。

~~~python
inspect_core(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**调用方式** `inspect_core(source, max_byte_length)`

**返回值** `CoreInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L28) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../examples/sdk/preserve_core.py#L16)

## inspect_core_migration_source

[EN](../../../../en/sdk/reference/python/score.md#inspect_core_migration_source) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_core_migration_source) · [ES](../../../../es/sdk/reference/python/score.md#inspect_core_migration_source)

**使用场景**　迁移旧版 Score 前查找阻碍项。

**可以获得什么**　可查看原件、版本、素材声明及阻碍迁移的条目。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

保留单独的核心字节,并检查版本、资源和支持的参考。

~~~python
inspect_core_migration_source(source: bytes | bytearray, max_byte_length: int) -> CoreMigrationSource
~~~

**调用方式** `inspect_core_migration_source(source, max_byte_length)`

**返回值** `CoreMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L769) · [操作约定](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L893)

## inspect_native_core_candidate

[EN](../../../../en/sdk/reference/python/score.md#inspect_native_core_candidate) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_native_core_candidate) · [ES](../../../../es/sdk/reference/python/score.md#inspect_native_core_candidate)

**使用场景**　按 Core 6.0.0 指定版本读取独立乐谱。

**可以获得什么**　核对版本头和支持范围，取得原始字节及基本信息。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查候选人的核心数据和歌曲参考,保持准确的输入比特。

~~~python
inspect_native_core_candidate(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**调用方式** `inspect_native_core_candidate(source, max_byte_length)`

**返回值** `CoreInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L193) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_tempo_save.py#L37)

## inspect_native_core_draft

[EN](../../../../en/sdk/reference/python/score.md#inspect_native_core_draft) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_native_core_draft) · [ES](../../../../es/sdk/reference/python/score.md#inspect_native_core_draft)

**使用场景**　打开早期实验版 Core 文档。

**可以获得什么**　通过对应草案标识的读取入口取得原件及乐谱概览。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查草案的核心数据和歌曲参考,保持准确的输入比特。

~~~python
inspect_native_core_draft(source: bytes | bytearray, max_byte_length: int) -> CoreInspection
~~~

**调用方式** `inspect_native_core_draft(source, max_byte_length)`

**返回值** `CoreInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L188) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L3730)

## inspect_supplied_core_resource

[EN](../../../../en/sdk/reference/python/score.md#inspect_supplied_core_resource) · [JA](../../../../ja/sdk/reference/python/score.md#inspect_supplied_core_resource) · [ES](../../../../es/sdk/reference/python/score.md#inspect_supplied_core_resource)

**使用场景**　按 ID 检查收到的文件是否匹配独立 Core 资源。

**可以获得什么**　读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![核对两个时长相同的 WAV](../../../../../images/workshop/zh/recording-identity.svg)

两段 Daybreak 录音均长 15 秒。第四小节不同，只有原始录音匹配保存的哈希。

将宿主提供的字节与独立 Core 资源核对，并保留原 URI。

~~~python
inspect_supplied_core_resource(source: bytes | bytearray, resource_id: str, supplied: bytes | bytearray, max_score_bytes: int, max_resource_bytes: int) -> dict[str, object]
~~~

**调用方式** `inspect_supplied_core_resource(source, resource_id, supplied, max_score_bytes, max_resource_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L253) · [操作约定](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [调用示例](../../../../../../examples/sdk/workshop/inspect-resource.py#L7)

## NativeHistoryEntry

[EN](../../../../en/sdk/reference/python/score.md#nativehistoryentry) · [JA](../../../../ja/sdk/reference/python/score.md#nativehistoryentry) · [ES](../../../../es/sdk/reference/python/score.md#nativehistoryentry)

**使用场景**　检查包内保存的变更历史。

**可以获得什么**　核对历史条目与保存对象的对应，发现不一致。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
NativeHistoryEntry
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `path: str` | — |
| `kind: str` | — |
| `format_version: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L17)

## NativeHistoryValidation

[EN](../../../../en/sdk/reference/python/score.md#nativehistoryvalidation) · [JA](../../../../ja/sdk/reference/python/score.md#nativehistoryvalidation) · [ES](../../../../es/sdk/reference/python/score.md#nativehistoryvalidation)

**使用场景**　检查包内保存的变更历史。

**可以获得什么**　核对历史条目与保存对象的对应，发现不一致。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
NativeHistoryValidation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `entries: tuple[NativeHistoryEntry, ...]` | — |
| `source_history_id: str \| None` | — |

**使用的** [validate_native_ostfp_history](score.md#validate_native_ostfp_history)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L27)

## plan_transport_block

[EN](../../../../en/sdk/reference/python/score.md#plan_transport_block) · [JA](../../../../ja/sdk/reference/python/score.md#plan_transport_block) · [ES](../../../../es/sdk/reference/python/score.md#plan_transport_block)

**使用场景**　▁我要指定回放块的读取部分,包括站点,搜索和回放.

**可以获得什么**　▁它不依赖于音频设备,你可以得到回放部分和以下位置.

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

计划一个从主机选中的回放框开始的有限块 。

~~~python
plan_transport_block(position_frame: int, total_frames: int, block_frames: int, *, playing: bool, loop: tuple[int, int] | None=None, max_spans: int) -> TransportBlock
~~~

**调用方式** `plan_transport_block(position_frame, total_frames, block_frames, playing=playing, loop=loop, max_spans=max_spans)`

**返回值** `TransportBlock`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_transport.py#L18) · [操作约定](../../API_REFERENCE.md#plan-a-playback-frame-block) · [调用示例](../../../../../../examples/sdk/check_transport_block.py#L42)

## preview_core_subtitle_addition

[EN](../../../../en/sdk/reference/python/score.md#preview_core_subtitle_addition) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_addition) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_subtitle_addition)

**使用场景**　向歌曲添加首个副标题前预览修改。

**可以获得什么**　取得新增副标题的预览，并与原件标识比对。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

提前插入一个缺失的字幕。

~~~python
preview_core_subtitle_addition(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**调用方式** `preview_core_subtitle_addition(source, subtitle, max_byte_length)`

**返回值** `CoreSubtitlePresenceEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L237) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_edit

[EN](../../../../en/sdk/reference/python/score.md#preview_core_subtitle_edit) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_edit) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_subtitle_edit)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预览替换现有独立核心子标题。

~~~python
preview_core_subtitle_edit(source: bytes | bytearray, subtitle: str, max_byte_length: int) -> CoreSubtitleEditPreview
~~~

**调用方式** `preview_core_subtitle_edit(source, subtitle, max_byte_length)`

**返回值** `CoreSubtitleEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L230) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_subtitle_removal

[EN](../../../../en/sdk/reference/python/score.md#preview_core_subtitle_removal) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_subtitle_removal) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_subtitle_removal)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预览删除现有标题。

~~~python
preview_core_subtitle_removal(source: bytes | bytearray, max_byte_length: int) -> CoreSubtitlePresenceEditPreview
~~~

**调用方式** `preview_core_subtitle_removal(source, max_byte_length)`

**返回值** `CoreSubtitlePresenceEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L246) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## preview_core_title_edit

[EN](../../../../en/sdk/reference/python/score.md#preview_core_title_edit) · [JA](../../../../ja/sdk/reference/python/score.md#preview_core_title_edit) · [ES](../../../../es/sdk/reference/python/score.md#preview_core_title_edit)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预测一个标题编辑会产生的准确单独核心字节。

~~~python
preview_core_title_edit(source: bytes | bytearray, title: str, max_byte_length: int) -> CoreTitleEditPreview
~~~

**调用方式** `preview_core_title_edit(source, title, max_byte_length)`

**返回值** `CoreTitleEditPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L165) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## read_core_lyric_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_lyric_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_lyric_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_lyric_window)

**使用场景**　在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。

**可以获得什么**　读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![两个音符共用一个音节](../../../../../images/api/zh/lyric-window.svg)

D4 和 F4 共用“Ah”，E4 没有歌词。

读取指定轨道在源时间轴半开区间内的已保存音符及其歌词组。

~~~python
read_core_lyric_window(source: bytes | bytearray, track_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> CoreLyricWindow
~~~

**调用方式** `read_core_lyric_window(source, track_id, start_tick, end_tick, max_input_bytes, max_checks)`

**返回值** `CoreLyricWindow`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2034) · [操作约定](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [调用示例](../../../../../../examples/sdk/lyric-window/read.py#L5)

## read_core_midi_event_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_midi_event_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_midi_event_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_midi_event_window)

**使用场景**　在控制器轨中显示所选片段的 CC、触后和弯音控制点。

**可以获得什么**　获得选区内各条操作的原始 MIDI 值与源位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![持续 D4 期间的 MIDI 消息](../../../../../images/api/zh/midi-messages.svg)

起音力度为 80。持续发声期间 CC11 从 48 升至 96，通道和 D4 分别收到压力消息，弯音由 10240 回到中点 8192。

读取指定片段中源位置位于 [start_tick, end_tick) 的 MIDI 消息。

~~~python
read_core_midi_event_window(source: bytes | bytearray, track_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowMidiEvent]
~~~

**调用方式** `read_core_midi_event_window(source, track_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**返回值** `list[CoreWindowMidiEvent]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2177) · [操作约定](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [调用示例](../../../../../../examples/sdk/check-clap-note-adoption.py#L24)

## read_core_note_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_note_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_note_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_note_window)

**使用场景**　从已保存的 take 读取钢琴卷帘选区里正在发声的音符。

**可以获得什么**　读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![钢琴滚的选择范围重复的旋律和 percussion](../../../../../images/api/zh/core-note-window.svg)

阴影区域选中 360～600 tick。即使音符在 360 tick 之前开始、延续到选区内，读取时仍会得到其原始起点和时长。

在源时钟中,在轨道/剪辑/笔记顺序中阅读可选保存的评分。

~~~python
read_core_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int, track_id: str | None=None, clip_id: str | None=None) -> list[CoreWindowNote]
~~~

**调用方式** `read_core_note_window(source, start_tick, end_tick, max_input_bytes, max_checks, track_id, clip_id)`

**返回值** `list[CoreWindowNote]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1839) · [操作约定](../../API_REFERENCE.md#read-a-core-note-window) · [调用示例](../../../../../../examples/sdk/check-mpe-adoption.py#L72)

## read_core_phoneme_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_phoneme_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_phoneme_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_phoneme_window)

**使用场景**　在歌唱编辑器中显示提前发出的辅音。

**可以获得什么**　获取各音素的完整区间、片段偏移和歌词单元。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![读取提前进入的辅音](../../../../../images/api/zh/phoneme-window.svg)

歌手在副歌强拍前发出“Sa”的辅音。片段始于 3840 tick。s 提前 120 tick，从 3720 延续到 3880。元音 a 的区间是 3880–4440。

按源时间轴的半开区间读取指定声部和片段中的定时音素。

~~~python
read_core_phoneme_window(source: bytes | bytearray, voice_id: str, clip_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreWindowPhoneme]
~~~

**调用方式** `read_core_phoneme_window(source, voice_id, clip_id, start_tick, end_tick, max_input_bytes, max_checks)`

**返回值** `list[CoreWindowPhoneme]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L2089) · [操作约定](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [调用示例](../../../../../../examples/sdk/phoneme-window/check_candidates.py#L54)

## read_core_tempo_meter_map

[EN](../../../../en/sdk/reference/python/score.md#read_core_tempo_meter_map) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_tempo_meter_map) · [ES](../../../../es/sdk/reference/python/score.md#read_core_tempo_meter_map)

**使用场景**　▁我想展示DAW的节奏 并刺激标记▁直到歌曲的中段。

**可以获得什么**　▁您可以获得所有核心节奏点并使用原始源滴答来刺激点.

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

读取命令的步节和仪表,以Core 5.4或6.0分来写出.

~~~python
read_core_tempo_meter_map(source: bytes | bytearray, max_input_bytes: int, max_points: int) -> CoreTempoMeterMap
~~~

**调用方式** `read_core_tempo_meter_map(source, max_input_bytes, max_points)`

**返回值** `CoreTempoMeterMap`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L45) · [操作约定](../../API_REFERENCE.md#read-the-core-tempo-and-meter-map) · [调用示例](../../../../../../examples/sdk/check_core_tempo_meter_map.py#L41)

## read_core_visit_note_window

[EN](../../../../en/sdk/reference/python/score.md#read_core_visit_note_window) · [JA](../../../../ja/sdk/reference/python/score.md#read_core_visit_note_window) · [ES](../../../../es/sdk/reference/python/score.md#read_core_visit_note_window)

**使用场景**　按演奏顺序显示同一小节第二遍选中的 take 的音符。

**可以获得什么**　对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![兩個演奏中採用的 take 和 發音區](../../../../../images/api/zh/visit-notes.svg)

谱面上同一位置首次演奏 MIDI 音高 67，第二次换用另一条录次的音高 60。横轴表示播放顺序。第二次的音符在该 Visit 的末尾截断。

在解决的终端计划中找到一扇半开放性能窗口的固定轨道门。

~~~python
read_core_visit_note_window(source: bytes | bytearray, plan_id: str, start_tick: int, end_tick: int, max_input_bytes: int, max_checks: int) -> list[CoreVisitNote]
~~~

**调用方式** `read_core_visit_note_window(source, plan_id, start_tick, end_tick, max_input_bytes, max_checks)`

**返回值** `list[CoreVisitNote]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1934) · [操作约定](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [调用示例](../../../../../../examples/sdk/check-clap-note-adoption.py#L22)

## read_notation_multi_measure_rests

[EN](../../../../en/sdk/reference/python/score.md#read_notation_multi_measure_rests) · [JA](../../../../ja/sdk/reference/python/score.md#read_notation_multi_measure_rests) · [ES](../../../../es/sdk/reference/python/score.md#read_notation_multi_measure_rests)

**使用场景**　获取多小节休止符显示范围。

**可以获得什么**　按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按记谱顺序读取已验证的多小节休止符显示范围。

~~~python
read_notation_multi_measure_rests(source: bytes | bytearray, include_suggestions: bool=False) -> tuple[tuple[int, int], ...]
~~~

**调用方式** `read_notation_multi_measure_rests(source, include_suggestions)`

**返回值** `tuple[tuple[int, int], ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1386) · [操作约定](../../API_REFERENCE.md#multi-measure-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.py#L83)

## remove_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#remove_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#remove_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#remove_core_subtitle)

**使用场景**　删除已保存的副标题。

**可以获得什么**　得到已移除副标题字段的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

删除现有原始语言字幕。

~~~python
remove_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int) -> ByteSequence
~~~

**调用方式** `remove_core_subtitle(source, expected, max_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L282) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_candidate_core_title

[EN](../../../../en/sdk/reference/python/score.md#replace_candidate_core_title) · [JA](../../../../ja/sdk/reference/python/score.md#replace_candidate_core_title) · [ES](../../../../es/sdk/reference/python/score.md#replace_candidate_core_title)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个候选人核心修订,只有 /song/title 标志变更。

~~~python
replace_candidate_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**调用方式** `replace_candidate_core_title(source, expected, title, max_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L197) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/daw-extensions/shared_session.py#L28)

## replace_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#replace_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#replace_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#replace_core_subtitle)

**使用场景**　修正已有副标题的文字。

**可以获得什么**　得到已替换目标副标题的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将现有原始语言字幕替换为独立核心。

~~~python
replace_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str, max_byte_length: int) -> ByteSequence
~~~

**调用方式** `replace_core_subtitle(source, expected, subtitle, max_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L268) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replace_core_title

[EN](../../../../en/sdk/reference/python/score.md#replace_core_title) · [JA](../../../../ja/sdk/reference/python/score.md#replace_core_title) · [ES](../../../../es/sdk/reference/python/score.md#replace_core_title)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个单独的核心修订,只有 /song/title 标志变更。

~~~python
replace_core_title(source: bytes | bytearray, expected: ArtifactIdentity, title: str, max_byte_length: int) -> ByteSequence
~~~

**调用方式** `replace_core_title(source, expected, title, max_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L190) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## set_candidate_core_subtitle

[EN](../../../../en/sdk/reference/python/score.md#set_candidate_core_subtitle) · [JA](../../../../ja/sdk/reference/python/score.md#set_candidate_core_subtitle) · [ES](../../../../es/sdk/reference/python/score.md#set_candidate_core_subtitle)

**使用场景**　为独立 6.0 乐谱或受支持的项目包设置副标题。

**可以获得什么**　取得单独的编辑输出，保留原始输入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置一个单独的候选人核心的字幕,或者用无删除它。

~~~python
set_candidate_core_subtitle(source: bytes | bytearray, expected: ArtifactIdentity, subtitle: str | None, max_byte_length: int) -> ByteSequence
~~~

**调用方式** `set_candidate_core_subtitle(source, expected, subtitle, max_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core.py#L204) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stage_core_midi_event_values

[EN](../../../../en/sdk/reference/python/score.md#stage_core_midi_event_values) · [JA](../../../../ja/sdk/reference/python/score.md#stage_core_midi_event_values) · [ES](../../../../es/sdk/reference/python/score.md#stage_core_midi_event_values)

**使用场景**　▁我想在不显示屏幕的情况下编辑选定的 MIDI 事件值 。

**可以获得什么**▁在已审查的核心分数中分阶段选定 MIDI 值 。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

阶段 MIDI 值作为事件 ID 更改为( 之前, 之后) 复选的配对 。

~~~python
stage_core_midi_event_values(source: bytes | bytearray, changes: Mapping[str, tuple[int, int]], *, track_id: str, clip_id: str, start_tick: int, end_tick: int, selected_event_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**调用方式** `stage_core_midi_event_values(source, changes, track_id=track_id, clip_id=clip_id, start_tick=start_tick, end_tick=end_tick, selected_event_ids=selected_event_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_midi_edit.py#L20) · [操作约定](../../API_REFERENCE.md#stage-existing-core-midi-event-values) · [调用示例](../../../../../../examples/sdk/tools-editing/check_headless_midi_edit.py#L81)

## stage_core_note_edits

[EN](../../../../en/sdk/reference/python/score.md#stage_core_note_edits) · [JA](../../../../ja/sdk/reference/python/score.md#stage_core_note_edits) · [ES](../../../../es/sdk/reference/python/score.md#stage_core_note_edits)

**使用场景**　▁我要移动,拉伸, 并删除上面的音符▁在同一个剪辑。

**可以获得什么**　原作的识别和选取可以确认,并可获得被保存的候选人.

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

阶段选中的笔记在一个独立的 Core Clip 中 。 源勾对取代了闸口,无删除.

~~~python
stage_core_note_edits(source: bytes | bytearray, changes: Mapping[str, tuple[int, int] | None], *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**调用方式** `stage_core_note_edits(source, changes, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_note_edit.py#L41) · [操作约定](../../API_REFERENCE.md#stage-direct-core-note-edits) · [调用示例](../../../../../../examples/sdk/tools-editing/check_direct_note_edits.py#L48)

## stage_core_note_placements

[EN](../../../../en/sdk/reference/python/score.md#stage_core_note_placements) · [JA](../../../../ja/sdk/reference/python/score.md#stage_core_note_placements) · [ES](../../../../es/sdk/reference/python/score.md#stage_core_note_placements)

**使用场景**　在空旋律片段中暂存已确认的音高和时间。

**可以获得什么**　核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在一个启用的空旋律片段中暂存最多 64 个互不重叠的有音高音符。

~~~python
stage_core_note_placements(source: bytes | bytearray, notes: Sequence[CoreNotePlacement], *, track_id: str, clip_id: str, expected_sha256: str, max_input_bytes: int, max_checks: int) -> ByteSequence
~~~

**调用方式** `stage_core_note_placements(source, notes, track_id=track_id, clip_id=clip_id, expected_sha256=expected_sha256, max_input_bytes=max_input_bytes, max_checks=max_checks)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_note_staging.py#L22) · [调用示例](../../../../../../examples/sdk/preview-audio-note-alignment.py#L116)

## stage_notation_beams

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_beams) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_beams) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_beams)

**使用场景**　按拍组合符杠，并在指定音符前断开。

**可以获得什么**　逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按四分音符拍或附点四分音符拍组合符杠，可在指定记谱事件前断开。

~~~python
stage_notation_beams(source: bytes | bytearray, break_before: Sequence[str]=()) -> ByteSequence
~~~

**调用方式** `stage_notation_beams(source, break_before)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1283) · [操作约定](../../API_REFERENCE.md#beams-by-beat) · [调用示例](../../../../../../examples/sdk/notation-melody/beams.py#L14)

## stage_notation_courtesy_accidentals

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_courtesy_accidentals) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_courtesy_accidentals) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_courtesy_accidentals)

**使用场景**　为主音或倚音添加提示性临时记号。

**可以获得什么**　返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换主音和倚音的提示性临时记号，音高保持不变。

~~~python
stage_notation_courtesy_accidentals(source: bytes | bytearray, courtesy: Sequence[tuple[str, str, str] | tuple[str, str, str, int] | tuple[str, str, str, int, int]]) -> ByteSequence
~~~

**调用方式** `stage_notation_courtesy_accidentals(source, courtesy)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1351) · [操作约定](../../API_REFERENCE.md#courtesy-accidentals) · [调用示例](../../../../../../examples/sdk/notation-melody/courtesy.py#L16)

## stage_notation_ending

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_ending) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_ending) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_ending)

**使用场景**　缩短末小节以补足弱起，并添加终止线。

**可以获得什么**　更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置末小节时长和右侧小节线。零表示恢复当前拍号的完整时长。

~~~python
stage_notation_ending(source: bytes | bytearray, final_bar_ticks: int, right_barline: str='light-heavy') -> ByteSequence
~~~

**调用方式** `stage_notation_ending(source, final_bar_ticks, right_barline)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1294) · [操作约定](../../API_REFERENCE.md#closing-measures-and-barlines) · [调用示例](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py#L50)

## stage_notation_grace_notes

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_grace_notes) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_grace_notes) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_grace_notes)

**使用场景**　在主音前后排列倚音并指定斜线和显示时值。

**可以获得什么**　返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按顺序替换倚音，不移动或缩短主音。

~~~python
stage_notation_grace_notes(source: bytes | bytearray, graces: Sequence[tuple[str, str, str, int, str, bool]]) -> ByteSequence
~~~

**调用方式** `stage_notation_grace_notes(source, graces)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1342) · [操作约定](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [调用示例](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L513)

## stage_notation_jump

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_jump) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_jump) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_jump)

**使用场景**　返回曲首或 Segno，再于 Fine 结束或跳至 Coda。

**可以获得什么**　返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置一次 D.C. 或 D.S. 返回，可选 Fine 或 Coda。零清除跳转。

~~~python
stage_notation_jump(source: bytes | bytearray, jump_after: int, return_stop: int=0, segno: int | None=None, coda: int | None=None) -> ByteSequence
~~~

**调用方式** `stage_notation_jump(source, jump_after, return_stop, segno, coda)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1312) · [操作约定](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [调用示例](../../../../../../examples/sdk/notation-melody/jump.py#L17)

## stage_notation_marks

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_marks) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_marks) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_marks)

**使用场景**　为音符添加力度记号和演奏法，并标示力度变化。

**可以获得什么**　更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按音符 ID 替换力度记号、演奏法和渐强渐弱线，保持演奏音符不变。

~~~python
stage_notation_marks(source: bytes | bytearray, marks: Sequence[tuple[str, str]], hairpins: Sequence[tuple[str, str, str]]) -> ByteSequence
~~~

**调用方式** `stage_notation_marks(source, marks, hairpins)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1324) · [操作约定](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.py#L86)

## stage_notation_melody

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_melody) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_melody) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_melody)

**使用场景**　输入跨小节的旋律并保存演奏与乐谱。

**可以获得什么**　按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建 可按小节指定拍号的旋律，或在与先前输出完全一致的乐谱中替换完整音符列表。PPQ 为 480，采用八分音符或附点十六分音符网格。可选用和弦、下声部以及拍内三连音或五连音。

~~~python
stage_notation_melody(measure_count: int, notes: Sequence[CoreNotePlacement], source: bytes | bytearray | None=None, *, allow_chords: bool=False, lower_voice: Sequence[CoreNotePlacement] | None=None, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**调用方式** `stage_notation_melody(measure_count, notes, source, allow_chords=allow_chords, lower_voice=lower_voice, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1234) · [操作约定](../../API_REFERENCE.md#native-melody-editing) · [调用示例](../../../../../../examples/sdk/notation-melody/edit.py#L16)

## stage_notation_multi_measure_rests

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_multi_measure_rests) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_multi_measure_rests) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_multi_measure_rests)

**使用场景**　将连续休止小节合并为多小节休止符。

**可以获得什么**　返回含休止符显示范围的候选乐谱，保留小节和播放位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换多小节休止符显示范围，保留小节和播放内容。

~~~python
stage_notation_multi_measure_rests(source: bytes | bytearray, ranges: Sequence[tuple[int, int]]) -> ByteSequence
~~~

**调用方式** `stage_notation_multi_measure_rests(source, ranges)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1378) · [操作约定](../../API_REFERENCE.md#multi-measure-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.py#L85)

## stage_notation_phrasing

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_phrasing) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_phrasing) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_phrasing)

**使用场景**　用连奏线标示乐句，并添加颤音或延长记号。

**可以获得什么**　更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换连奏线、装饰音、延长记号、换气与休止记号，保留力度记号及演奏音符。

~~~python
stage_notation_phrasing(source: bytes | bytearray, symbols: Sequence[tuple[str, str]], slurs: Sequence[tuple[str, str, str, str]]) -> ByteSequence
~~~

**调用方式** `stage_notation_phrasing(source, symbols, slurs)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1333) · [操作约定](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [调用示例](../../../../../../examples/sdk/notation-melody/phrasing.py#L17)

## stage_notation_repeats

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_repeats) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_repeats) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_repeats)

**使用场景**　写入反复记号及第一、第二结尾并按指定顺序演奏。

**可以获得什么**　返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换反复记号及有限演奏计划。空列表清除反复并保留跳转。

~~~python
stage_notation_repeats(source: bytes | bytearray, repeats: Sequence[tuple[int, int, int] | tuple[int, int, int, int, int]]) -> ByteSequence
~~~

**调用方式** `stage_notation_repeats(source, repeats)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1303) · [操作约定](../../API_REFERENCE.md#repeats-and-alternate-endings) · [调用示例](../../../../../../examples/sdk/notation-melody/repeats.py#L17)

## stage_notation_rests

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_rests) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_rests) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_rests)

**使用场景**　按声部拆分或合并休止符。

**可以获得什么**　返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换记谱休止符分组，保持播放音符不变。

~~~python
stage_notation_rests(source: bytes | bytearray, rests: Sequence[tuple[str, int, int, int]]) -> ByteSequence
~~~

**调用方式** `stage_notation_rests(source, rests)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1370) · [操作约定](../../API_REFERENCE.md#musicxml-interchange-documented-develop-profile) · [调用示例](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L31)

## stage_notation_spelling

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_spelling) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_spelling) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_spelling)

**使用场景**　在保持播放不变的情况下按小节编辑调号和音名拼写。

**可以获得什么**　根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

保留所有播放音符，仅替换乐谱上显示的调号和音高拼写。

~~~python
stage_notation_spelling(source: bytes | bytearray, keys: Sequence[tuple[int, int]], names: Sequence[tuple[str, str]]) -> ByteSequence
~~~

**调用方式** `stage_notation_spelling(source, keys, names)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1259) · [操作约定](../../API_REFERENCE.md#key-signatures-and-spelling) · [调用示例](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L228)

## stage_notation_splits

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_splits) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_splits) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_splits)

**使用场景**　保持播放不变，将记谱音符拆分并用延音线连接。

**可以获得什么**　返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换手动拆分位置，保持播放音符不变。

~~~python
stage_notation_splits(source: bytes | bytearray, splits: Sequence[tuple[str, int]]) -> ByteSequence
~~~

**调用方式** `stage_notation_splits(source, splits)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1361) · [操作约定](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [调用示例](../../../../../../examples/sdk/notation-melody/move_staff.py#L510)

## stage_notation_transposition

[EN](../../../../en/sdk/reference/python/score.md#stage_notation_transposition) · [JA](../../../../ja/sdk/reference/python/score.md#stage_notation_transposition) · [ES](../../../../es/sdk/reference/python/score.md#stage_notation_transposition)

**使用场景**　在保持实际发声音高的情况下制作移调乐器声部。

**可以获得什么**　设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置记谱音到实际发声音的绝对音程。保留 Core 的音高和音符时间。

~~~python
stage_notation_transposition(source: bytes | bytearray, diatonic: int, chromatic: int, octave_change: int=0) -> ByteSequence
~~~

**调用方式** `stage_notation_transposition(source, diatonic, chromatic, octave_change)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1267) · [操作约定](../../API_REFERENCE.md#transposing-instruments) · [调用示例](../../../../../../examples/sdk/notation-melody/check_rest_split.py#L278)

## stage_piano_score

[EN](../../../../en/sdk/reference/python/score.md#stage_piano_score) · [JA](../../../../ja/sdk/reference/python/score.md#stage_piano_score) · [ES](../../../../es/sdk/reference/python/score.md#stage_piano_score)

**使用场景**　在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表。

**可以获得什么**　将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

写入包含高音和低音谱表的钢琴声部。跨谱表音符 ID 只改变显示谱表。支持附点音值以及拍内三连音或五连音。

~~~python
stage_piano_score(measure_count: int, right: Sequence[CoreNotePlacement], left: Sequence[CoreNotePlacement], cross_staff_note_ids: Sequence[str], source: bytes | bytearray | None=None, *, dotted: bool | None=None, tuplets: Sequence[tuple[str, int, int]] | None=None, meters: Sequence[tuple[int, int, int] | tuple[int, int, int, Sequence[int]]] | None=None, pickup_ticks: int | None=None) -> ByteSequence
~~~

**调用方式** `stage_piano_score(measure_count, right, left, cross_staff_note_ids, source, dotted=dotted, tuplets=tuplets, meters=meters, pickup_ticks=pickup_ticks)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1244) · [操作约定](../../API_REFERENCE.md#piano-grand-staff) · [调用示例](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py#L22)

## TransportBlock

[EN](../../../../en/sdk/reference/python/score.md#transportblock) · [JA](../../../../ja/sdk/reference/python/score.md#transportblock) · [ES](../../../../es/sdk/reference/python/score.md#transportblock)

**使用场景**　▁我想得到回放的处理结果。

**可以获得什么**　▁您可以检查读取区和无声帧的数量,以及下面的回放状态.

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

▁回放跨度(起起放帧,起放帧计数),然后是沉默和下一个状态.

~~~python
TransportBlock
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `spans: tuple[tuple[int, int], ...]` | — |
| `silence_frames: int` | — |
| `next_frame: int` | — |
| `playing: bool` | — |

**使用的** [plan_transport_block](score.md#plan_transport_block)

[声明](../../../../../../sdk/python/src/ostf_sdk/_core_transport.py#L9) · [操作约定](../../API_REFERENCE.md#plan-a-playback-frame-block)

## validate_candidate_core_take_groups

[EN](../../../../en/sdk/reference/python/score.md#validate_candidate_core_take_groups) · [JA](../../../../ja/sdk/reference/python/score.md#validate_candidate_core_take_groups) · [ES](../../../../es/sdk/reference/python/score.md#validate_candidate_core_take_groups)

**使用场景**　切换录音片段前核对各条 take 与保存的 comp。

**可以获得什么**　按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在候选人核心分数中验证继承的Take Group和Clip Choice分数。

~~~python
validate_candidate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**调用方式** `validate_candidate_core_take_groups(source, max_byte_length, max_checks)`

**返回值** `CoreTakeGroupInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1617) · [操作约定](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [调用示例](../../../../../../examples/sdk/tool-session/session.py#L76)

## validate_core_interchange

[EN](../../../../en/sdk/reference/python/score.md#validate_core_interchange) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_interchange) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_interchange)

**使用场景**　检查乐谱中记录的外部格式来源资料与目标。

**可以获得什么**　检查原资料引用、摘要与目标，识别所需资源及待处理目标。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证交换参考和未经开源 URI 的声明消化。

~~~python
validate_core_interchange(source: bytes | bytearray, max_byte_length: int) -> CoreInterchangeInspection
~~~

**调用方式** `validate_core_interchange(source, max_byte_length)`

**返回值** `CoreInterchangeInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L23) · [操作约定](../../API_REFERENCE.md#interchange元資料の参照) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1036)

## validate_core_resource_structure

[EN](../../../../en/sdk/reference/python/score.md#validate_core_resource_structure) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_resource_structure) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_resource_structure)

**使用场景**　向用户标明独立乐谱中资源声明的问题位置。

**可以获得什么**　检查目标资源条目，通过诊断位置追踪结构问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

报告对基于核心 5.4 资源行的结构发现。

~~~python
validate_core_resource_structure(source: bytes | bytearray, max_byte_length: int) -> CoreResourceStructureInspection
~~~

**调用方式** `validate_core_resource_structure(source, max_byte_length)`

**返回值** `CoreResourceStructureInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L276) · [操作约定](../../API_REFERENCE.md#core-54-資源行の構造診断) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L928)

## validate_core_song_references

[EN](../../../../en/sdk/reference/python/score.md#validate_core_song_references) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_song_references) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_song_references)

**使用场景**　核对歌曲信息引用的旋律轨道或歌词文档。

**可以获得什么**　查看受检的 Song 引用能否解析。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证核心歌曲到旋律和歌曲到歌曲文档参考。

~~~python
validate_core_song_references(source: bytes | bytearray, max_byte_length: int) -> CoreSongReferenceInspection
~~~

**调用方式** `validate_core_song_references(source, max_byte_length)`

**返回值** `CoreSongReferenceInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L63) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../examples/sdk/inspect_ostfp.py#L23)

## validate_core_special_track_references

[EN](../../../../en/sdk/reference/python/score.md#validate_core_special_track_references) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_special_track_references) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_special_track_references)

**使用场景**　打开专用轨道前核对其引用。

**可以获得什么**　检查引用能否解析到对应声部、文档等目标。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在基线核心中验证本地特殊轨道目标。

~~~python
validate_core_special_track_references(source: bytes | bytearray, max_byte_length: int) -> CoreSpecialTrackReferenceInspection
~~~

**调用方式** `validate_core_special_track_references(source, max_byte_length)`

**返回值** `CoreSpecialTrackReferenceInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L97) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L3488)

## validate_core_take_groups

[EN](../../../../en/sdk/reference/python/score.md#validate_core_take_groups) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_take_groups) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_take_groups)

**使用场景**　切换录音片段前核对各条 take 与保存的 comp。

**可以获得什么**　按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证组 ID、所有者参考、本地 Comp ID 和保存选项在 OSTF 5.4 分数中。

~~~python
validate_core_take_groups(source: bytes | bytearray, max_byte_length: int, max_checks: int) -> CoreTakeGroupInspection
~~~

**调用方式** `validate_core_take_groups(source, max_byte_length, max_checks)`

**返回值** `CoreTakeGroupInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L1611) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validate_core_vocal_references

[EN](../../../../en/sdk/reference/python/score.md#validate_core_vocal_references) · [JA](../../../../ja/sdk/reference/python/score.md#validate_core_vocal_references) · [ES](../../../../es/sdk/reference/python/score.md#validate_core_vocal_references)

**使用场景**　向歌声软件交付数据前，核对歌词、声部与音符。

**可以获得什么**　确定受检歌唱引用是否与乐谱内相应目标一致。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

认证核心语音和语音参考,独立于特殊轨道。

~~~python
validate_core_vocal_references(source: bytes | bytearray, max_byte_length: int) -> CoreVocalReferenceInspection
~~~

**调用方式** `validate_core_vocal_references(source, max_byte_length)`

**返回值** `CoreVocalReferenceInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_validation.py#L79) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../examples/sdk/offline-singing/accent_host.py#L24)

## validate_native_ostfp_history

[EN](../../../../en/sdk/reference/python/score.md#validate_native_ostfp_history) · [JA](../../../../ja/sdk/reference/python/score.md#validate_native_ostfp_history) · [ES](../../../../es/sdk/reference/python/score.md#validate_native_ostfp_history)

**使用场景**　检查包内保存的变更历史。

**可以获得什么**　核对历史条目与保存对象的对应，发现不一致。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

对限制会员和解决的活跃路径进行历史字段验证。

~~~python
validate_native_ostfp_history(manifest: object, members: Mapping[str, ByteSequence], active_paths: Sequence[str]) -> NativeHistoryValidation
~~~

**调用方式** `validate_native_ostfp_history(manifest, members, active_paths)`

**返回值** `NativeHistoryValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_history.py#L42) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
