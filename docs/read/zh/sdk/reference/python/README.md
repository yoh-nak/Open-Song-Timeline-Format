# Python API

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

选择公开名称，查看操作约定与示例。

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area) · [A–Z](#公開名一覧--az)

<a id="トラックを選んで読む--select-a-track"></a>
## 选择一个轨道

~~~python
from pathlib import Path
from ostf_sdk import read_core_note_window

score = Path("examples/sdk/core-note-window/selection.ostf").read_bytes()
notes = read_core_note_window(score, 360, 600, 65536, 2000, track_id="rhythm")
print([(n.id, n.sound_slot_id) for n in notes])  # [('pickup', None), ('hit', 'brush')]
~~~

与Pitch相同的笔记 `pitch`是 percussion 的插槽。 `sound_slot_id` 我会阅读。[区域搜索](score.md#read_core_note_window) · [入口 score](../../../../../../examples/sdk/core-note-window/selection.ostf)

<a id="目的から探す--by-task"></a>
## 按用途查找

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [read_core_phoneme_window](score.md#read_core_phoneme_window) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [read_core_lyric_window](score.md#read_core_lyric_window) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [read_core_note_window](score.md#read_core_note_window) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [read_core_visit_note_window](score.md#read_core_visit_note_window) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [read_lite_note_window](migrate.md#read_lite_note_window) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [write_draft_core_note_splits](tools.md#write_draft_core_note_splits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [render_portable_dsp_serial](audio.md#render_portable_dsp_serial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sample_expression_source_lane](audio.md#sample_expression_source_lane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [expand_lite](migrate.md#expand_lite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [inspect_score_performance_plan_route](sessions.md#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [open_project](archive.md#open_project) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [generate_harmony](generation.md#generate_harmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

| 主题 | API |
|---|---|
| [发现工具并提出编辑建议](tools.md) | 54 |
| [交换更改并保存事务](exchange.md) | 54 |
| [检查与恢复会话](sessions.md) | 15 |
| [跟踪生成输入、候选与采用](generation.md) | 129 |
| [解释演奏表情与处理音频](audio.md) | 6 |
| [检查能力与可复现性](evidence.md) | 22 |
| [读取 Lite 并转换格式](migrate.md) | 106 |
| [打开工程并解析资源](archive.md) | 165 |
| [读取乐谱、音符、时间与编辑历史](score.md) | 79 |
| [保留原始字节并查看诊断](bytes.md) | 6 |


<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Lite

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#lite)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [collapse_to_lite](migrate.md#collapse_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [ConversionResult](migrate.md#conversionresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_core_to_lite](migrate.md#convert_core_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_lite_to_core](migrate.md#convert_lite_to_core) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [expand_lite](migrate.md#expand_lite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expand_lite_bytes](migrate.md#expand_lite_bytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [LiteCollapseError](migrate.md#litecollapseerror) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseIssue](migrate.md#litecollapseissue) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseReason](migrate.md#litecollapsereason) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteConversionLocations](migrate.md#liteconversionlocations) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteCoreConversion](migrate.md#litecoreconversion) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteExpansion](migrate.md#liteexpansion) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [LiteOmittedSongField](migrate.md#liteomittedsongfield) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [LiteWindowNote](migrate.md#litewindownote) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [project_core_to_lite](migrate.md#project_core_to_lite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [read_lite_note_window](migrate.md#read_lite_note_window) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |

### Core

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [add_core_subtitle](score.md#add_core_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [BassCandidate](generation.md#basscandidate) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassCoreOutput](generation.md#basscoreoutput) | 检查已加入贝斯的 Core 及原始输入 | 获取原始输入、更新后的 Core、检查结果和已核对候选。 |
| [BassGeneratedNote](generation.md#bassgeneratednote) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassGenerationContext](generation.md#bassgenerationcontext) | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 |
| [BassGenerationRequest](generation.md#bassgenerationrequest) | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 |
| [BassProvider](generation.md#bassprovider) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [BassProviderResult](generation.md#bassproviderresult) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [collapse_to_lite](migrate.md#collapse_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [ConversionResult](migrate.md#conversionresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_core_to_lite](migrate.md#convert_core_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_lite_to_core](migrate.md#convert_lite_to_core) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [CoreInspection](score.md#coreinspection) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [CoreInterchangeInspection](score.md#coreinterchangeinspection) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [CoreLyricWindow](score.md#corelyricwindow) | 将所选唱段连同歌词发送给另一个编辑器。 | 获取音符（含无歌词音符）、对齐组以及按单元 ID 索引的歌词文本。 |
| [CoreMeterPoint](score.md#coremeterpoint) | ▁我想展示一组拍打和拍打 | 得到原始的Tick,刺激和保存的push组。 |
| [CoreMigrationSource](score.md#coremigrationsource) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [CoreNotePlacement](score.md#corenoteplacement) | 指定音高以及在全曲中的起止位置 | 指定 MIDI 音高、整数源 Tick 范围和音符 ID。 |
| [CoreResourceStructureDiagnostic](score.md#coreresourcestructurediagnostic) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [CoreResourceStructureInspection](score.md#coreresourcestructureinspection) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [CoreSongReferenceInspection](score.md#coresongreferenceinspection) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [CoreSourceFramePosition](archive.md#coresourceframeposition) | 查看接近半帧的音频事件最终放在哪一帧 | 保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。 |
| [CoreSourceTickPosition](archive.md#coresourcetickposition) | 找出音频事件对应的精确 Tick | 返回音频帧，并以分子和分母字符串表示精确源 Tick。 |
| [CoreSpecialTrackReferenceInspection](score.md#corespecialtrackreferenceinspection) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [CoreTakeGroupInspection](score.md#coretakegroupinspection) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [CoreTempoMeterMap](score.md#coretempometermap) | ▁我想在同一个时间轴上 列出节奏和点 | 读取PPQ,两个独立的地图以及每个度量的起始和长度. |
| [CoreTempoPoint](score.md#coretempopoint) | ▁我想得到保存的节点的 BPM▁不出错 | 原试题和季度试题 notesBPMget 默认分钟数。 |
| [CoreTitleEditPreview](score.md#coretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [CoreVisitNote](score.md#corevisitnote) | 区分同一谱面音符的多次演奏。 | 用 Visit ID 和演奏位置区分各次出现，并通过 note 追溯原片段、音符 ID 及编辑前区间。 |
| [CoreVocalReferenceInspection](score.md#corevocalreferenceinspection) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [CoreWindowAlignment](score.md#corewindowalignment) | 显示一个音节在哪几个音符上延唱。 | 获取原始音符及单元 ID 列表，包括区间外的音符，并读取可选的声部 ID。 |
| [CoreWindowMidiEvent](score.md#corewindowmidievent) | 按类型查看同时发生的操作，核对作者写入的通道及目标音符。 | 获得源 tick、片段内偏移、该类型的原始数值及已写入的通道、顺序与目标音符 ID。 |
| [CoreWindowNote](score.md#corewindownote) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [CoreWindowPhoneme](score.md#corewindowphoneme) | 把作者写入的音素及原始时刻交给其他编辑器。 | 读取符号、音标体系、单元 ID、可选音符 ID、时间及指定的同刻顺序。 |
| [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [DraftCoreBaselineProjection](migrate.md#draftcorebaselineprojection) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [DraftCoreNoteSplitOutput](tools.md#draftcorenotesplitoutput) | 分割音符后，在保存前对比编辑前后的独立乐谱。 | 查看分割前原件、分割后输出及重新读取的检查结果。 |
| [DraftCoreVelocityOutput](tools.md#draftcorevelocityoutput) | 保存独立乐谱前复核力度编辑结果。 | 可查看原件与更新字节，以及重新读取新乐谱的检查结果。 |
| [DraftScaleContext](tools.md#draftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [DraftTimeMapEvaluation](score.md#drafttimemapevaluation) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [DraftVelocityChange](tools.md#draftvelocitychange) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [encode_draft_scale_context](tools.md#encode_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [expand_lite](migrate.md#expand_lite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expand_lite_bytes](migrate.md#expand_lite_bytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [export_notation_multi_measure_rests](score.md#export_notation_multi_measure_rests) | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 |
| [generate_bass](generation.md#generate_bass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generate_harmony](generation.md#generate_harmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generate_melody](generation.md#generate_melody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generate_phrase](generation.md#generate_phrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generate_rhythm](generation.md#generate_rhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [HarmonyCandidate](generation.md#harmonycandidate) | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 |
| [HarmonyCoreOutput](generation.md#harmonycoreoutput) | 检查生成前后的乐曲 | 获得原始字节、添加和声后的字节、检查结果及候选。 |
| [HarmonyGeneratedChord](generation.md#harmonygeneratedchord) | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 |
| [HarmonyGenerationContext](generation.md#harmonygenerationcontext) | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 |
| [HarmonyGenerationRequest](generation.md#harmonygenerationrequest) | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 |
| [inspect_core](score.md#inspect_core) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [inspect_core_migration_source](score.md#inspect_core_migration_source) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [inspect_draft_core_comp_note_links](tools.md#inspect_draft_core_comp_note_links) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [inspect_native_core_candidate](score.md#inspect_native_core_candidate) | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 |
| [inspect_native_core_draft](score.md#inspect_native_core_draft) | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspect_score_performance_plan_route](sessions.md#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [interpret_expression_velocity](audio.md#interpret_expression_velocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [LiteConversionLocations](migrate.md#liteconversionlocations) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteCoreConversion](migrate.md#litecoreconversion) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteExpansion](migrate.md#liteexpansion) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [LiteOmittedSongField](migrate.md#liteomittedsongfield) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [materialize_bass_candidate](generation.md#materialize_bass_candidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materialize_melody_candidate](generation.md#materialize_melody_candidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [materialize_phrase_candidate](generation.md#materialize_phrase_candidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [MelodyCandidate](generation.md#melodycandidate) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyCoreOutput](generation.md#melodycoreoutput) | 我想同时查看生成结果和原 Core | 获得输入、更新后的 Core、检查结果与已验证的候选。 |
| [MelodyGeneratedNote](generation.md#melodygeneratednote) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyGenerationContext](generation.md#melodygenerationcontext) | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 |
| [MelodyGenerationRequest](generation.md#melodygenerationrequest) | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 |
| [MelodyProvider](generation.md#melodyprovider) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MelodyProviderResult](generation.md#melodyproviderresult) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [migrate_core_with_supplied_resources](migrate.md#migrate_core_with_supplied_resources) | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 |
| [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [MusicXmlInitialTempoPreview](migrate.md#musicxmlinitialtempopreview) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [MusicXmlOstfpRepeatPreview](migrate.md#musicxmlostfprepeatpreview) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [MusicXmlRepeatPreview](migrate.md#musicxmlrepeatpreview) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 |
| [NativeCoreMigration](migrate.md#nativecoremigration) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [open_project](archive.md#open_project) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpCoreResourceStructureDiagnostic](archive.md#ostfpcoreresourcestructurediagnostic) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpCoreResourceStructureInspection](archive.md#ostfpcoreresourcestructureinspection) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitGate](archive.md#ostfpfixedvisitgate) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitMidiEvent](archive.md#ostfpfixedvisitmidievent) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryState](archive.md#ostfpmidientrystate) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 |
| [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditScope](archive.md#ostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [package_score](archive.md#package_score) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [parse_draft_note_splits](tools.md#parse_draft_note_splits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parse_draft_scale_additions](tools.md#parse_draft_scale_additions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [PhraseCandidate](generation.md#phrasecandidate) | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 |
| [PhraseCoreOutput](generation.md#phrasecoreoutput) | 检查原始数据和合并编辑后的 Core | 获取待保存的 Core、原始输入、检查结果和已核对的乐句。 |
| [PhraseGenerationRequest](generation.md#phrasegenerationrequest) | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 |
| [PhraseProviders](generation.md#phraseproviders) | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 |
| [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [plan_transport_block](score.md#plan_transport_block) | ▁我要指定回放块的读取部分,包括站点,搜索和回放. | ▁它不依赖于音频设备,你可以得到回放部分和以下位置. |
| [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_core_title_edit](score.md#preview_core_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [project_core_to_lite](migrate.md#project_core_to_lite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [project_ostfp_to_score](migrate.md#project_ostfp_to_score) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [read_core_lyric_window](score.md#read_core_lyric_window) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [read_core_midi_event_window](score.md#read_core_midi_event_window) | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 |
| [read_core_note_window](score.md#read_core_note_window) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [read_core_phoneme_window](score.md#read_core_phoneme_window) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [read_core_source_frame_positions](archive.md#read_core_source_frame_positions) | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 |
| [read_core_source_tick_positions](archive.md#read_core_source_tick_positions) | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 |
| [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map) | ▁我想在歌曲的中间 展示DAW的时间和刺激标记 | ▁您可以获得所有核心节奏点并使用原始源滴答来刺激点. |
| [read_core_visit_note_window](score.md#read_core_visit_note_window) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [read_draft_scale_context](tools.md#read_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [read_notation_multi_measure_rests](score.md#read_notation_multi_measure_rests) | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 |
| [remove_core_subtitle](score.md#remove_core_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [remove_ostfp_score_subtitle](archive.md#remove_ostfp_score_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replace_candidate_core_title](score.md#replace_candidate_core_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_candidate_score_title](archive.md#replace_candidate_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_core_subtitle](score.md#replace_core_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_core_title](score.md#replace_core_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replace_minimal_ostfp_score_title](archive.md#replace_minimal_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_score_subtitle](archive.md#replace_ostfp_score_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_ostfp_score_title](archive.md#replace_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [resolve_draft_core_comp_output_notes](tools.md#resolve_draft_core_comp_output_notes) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [resolve_draft_core_velocity_comp_spans](tools.md#resolve_draft_core_velocity_comp_spans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolve_draft_velocity_comp_spans](tools.md#resolve_draft_velocity_comp_spans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolve_draft_velocity_owner_notes](tools.md#resolve_draft_velocity_owner_notes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolve_draft_velocity_owner_spans](tools.md#resolve_draft_velocity_owner_spans) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolve_draft_velocity_scope](tools.md#resolve_draft_velocity_scope) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolve_draft_velocity_target_range](tools.md#resolve_draft_velocity_target_range) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [RhythmCandidate](generation.md#rhythmcandidate) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmCoreOutput](generation.md#rhythmcoreoutput) | 查看鼓点变更前后与候选核对结果 | 获取原始输入、修改后的 Core、检查结果和已核对候选。 |
| [RhythmGeneratedNote](generation.md#rhythmgeneratednote) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmGenerationContext](generation.md#rhythmgenerationcontext) | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 |
| [RhythmGenerationRequest](generation.md#rhythmgenerationrequest) | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 |
| [RhythmHit](generation.md#rhythmhit) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProvider](generation.md#rhythmprovider) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProviderResult](generation.md#rhythmproviderresult) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [ScoreProjection](migrate.md#scoreprojection) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [set_candidate_core_subtitle](score.md#set_candidate_core_subtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [set_candidate_score_subtitle](archive.md#set_candidate_score_subtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [stage_core_midi_event_values](score.md#stage_core_midi_event_values) | ▁我想在不显示屏幕的情况下编辑选定的 MIDI 事件值 |▁在已审查的核心分数中分阶段选定 MIDI 值 。|
| [stage_core_note_edits](score.md#stage_core_note_edits) | ▁我要移动,拉伸, 并删除上面的音符▁在同一个剪辑。 | 原作的识别和选取可以确认,并可获得被保存的候选人. |
| [stage_core_note_placements](score.md#stage_core_note_placements) | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 |
| [stage_draft_note_splits](tools.md#stage_draft_note_splits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stage_draft_scale_additions](tools.md#stage_draft_scale_additions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 |
| [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat) | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 |
| [stage_notation_beams](score.md#stage_notation_beams) | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 |
| [stage_notation_courtesy_accidentals](score.md#stage_notation_courtesy_accidentals) | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 |
| [stage_notation_ending](score.md#stage_notation_ending) | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 |
| [stage_notation_grace_notes](score.md#stage_notation_grace_notes) | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 |
| [stage_notation_jump](score.md#stage_notation_jump) | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 |
| [stage_notation_marks](score.md#stage_notation_marks) | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 |
| [stage_notation_melody](score.md#stage_notation_melody) | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 |
| [stage_notation_multi_measure_rests](score.md#stage_notation_multi_measure_rests) | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 |
| [stage_notation_phrasing](score.md#stage_notation_phrasing) | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 |
| [stage_notation_repeats](score.md#stage_notation_repeats) | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 |
| [stage_notation_rests](score.md#stage_notation_rests) | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 |
| [stage_notation_spelling](score.md#stage_notation_spelling) | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 |
| [stage_notation_splits](score.md#stage_notation_splits) | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 |
| [stage_notation_transposition](score.md#stage_notation_transposition) | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 |
| [stage_piano_score](score.md#stage_piano_score) | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 |
| [TransportBlock](score.md#transportblock) | ▁我想得到回放的处理结果 | ▁您可以检查读取区和无声帧的数量,以及下面的回放状态. |
| [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validate_core_interchange](score.md#validate_core_interchange) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [validate_core_resource_structure](score.md#validate_core_resource_structure) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [validate_core_song_references](score.md#validate_core_song_references) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [validate_core_special_track_references](score.md#validate_core_special_track_references) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [validate_core_take_groups](score.md#validate_core_take_groups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validate_core_vocal_references](score.md#validate_core_vocal_references) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_draft_core_note_splits](tools.md#write_draft_core_note_splits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [write_draft_core_scale_additions](tools.md#write_draft_core_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_ostfp_note_splits](archive.md#write_ostfp_note_splits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [write_ostfp_scale_additions](archive.md#write_ostfp_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

### OSTFP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [append_candidate_history_snapshot_and_reissue_evidence](archive.md#append_candidate_history_snapshot_and_reissue_evidence) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [attach_baseline_generation_context](generation.md#attach_baseline_generation_context) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [attach_draft_package_evidence](archive.md#attach_draft_package_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [author_migrated_generation_context](migrate.md#author_migrated_generation_context) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [author_migrated_generation_request](migrate.md#author_migrated_generation_request) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [BaselineActiveGenerationContextDiagnostic](generation.md#baselineactivegenerationcontextdiagnostic) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineActiveGenerationContextValidation](generation.md#baselineactivegenerationcontextvalidation) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineAudioRenderProjectionValidation](migrate.md#baselineaudiorenderprojectionvalidation) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselineAudioRenderProjectionVerification](migrate.md#baselineaudiorenderprojectionverification) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselineGenerationContextAttachment](generation.md#baselinegenerationcontextattachment) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [BaselineProjectionProvenance](migrate.md#baselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [BoundInventoryInspection](exchange.md#boundinventoryinspection) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [CandidateAudioRenderMigrationVerification](migrate.md#candidateaudiorendermigrationverification) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [CandidateOstfpMigration](migrate.md#candidateostfpmigration) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationValidation](migrate.md#draftaudiorendermigrationvalidation) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationVerification](migrate.md#draftaudiorendermigrationverification) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceInspection](migrate.md#draftaudiorenderprovenanceinspection) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftBoundTrackFreeze](archive.md#draftboundtrackfreeze) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftHistoryProjectInspection](migrate.md#drafthistoryprojectinspection) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [DraftHistorySnapshotInspection](migrate.md#drafthistorysnapshotinspection) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [DraftOstfpBaselineCompanionBlocker](migrate.md#draftostfpbaselinecompanionblocker) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [DraftOstfpBaselineCompanionInspection](migrate.md#draftostfpbaselinecompanioninspection) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [DraftOstfpBaselineProjection](migrate.md#draftostfpbaselineprojection) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [DraftOstfpBlockedCompanion](migrate.md#draftostfpblockedcompanion) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [DraftOstfpBlockedCompanionExtraction](migrate.md#draftostfpblockedcompanionextraction) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSelection](tools.md#draftostfpscaleselection) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSnapshot](tools.md#draftostfpscalesnapshot) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpTrackFreezeInspection](archive.md#draftostfptrackfreezeinspection) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftTrackFreezeStaging](archive.md#drafttrackfreezestaging) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [DraftTrackUnfreezeAllStaging](archive.md#drafttrackunfreezeallstaging) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [DraftTrackUnfreezeStaging](archive.md#drafttrackunfreezestaging) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [EditionOstfpValidationReport](archive.md#editionostfpvalidationreport) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions) | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 |
| [FullProjectInventory](exchange.md#fullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [HistoricalGenerationCandidate](migrate.md#historicalgenerationcandidate) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationContext](migrate.md#historicalgenerationcontext) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationRequest](migrate.md#historicalgenerationrequest) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [insert_ostfp_device_automation_point](archive.md#insert_ostfp_device_automation_point) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspect_bound_inventory](exchange.md#inspect_bound_inventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspect_draft_history_project](migrate.md#inspect_draft_history_project) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspect_edition_ostfp](archive.md#inspect_edition_ostfp) | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 |
| [inspect_migrated_generation_lineage](migrate.md#inspect_migrated_generation_lineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [inspect_native_ostfp_candidate](archive.md#inspect_native_ostfp_candidate) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspect_native_ostfp_draft](archive.md#inspect_native_ostfp_draft) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspect_ostfp](archive.md#inspect_ostfp) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [inspect_ostfp_host_inventory](archive.md#inspect_ostfp_host_inventory) | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 |
| [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspect_supplied_ostfp_external_asset](archive.md#inspect_supplied_ostfp_external_asset) | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 |
| [InventoryBindingEvidence](exchange.md#inventorybindingevidence) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [make_full_project_inventory](exchange.md#make_full_project_inventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [matches_migration_history_member](migrate.md#matches_migration_history_member) | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [MigratedGenerationContext](migrate.md#migratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [MigratedGenerationRequest](migrate.md#migratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [MusicalSnapshotProjection](generation.md#musicalsnapshotprojection) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [MusicXmlOstfpRepeatPreview](migrate.md#musicxmlostfprepeatpreview) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [NativeHistoryEntry](score.md#nativehistoryentry) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [NativeHistoryValidation](score.md#nativehistoryvalidation) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [NativeOstfpMigration](migrate.md#nativeostfpmigration) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [NativeOstfpMigrationPlan](migrate.md#nativeostfpmigrationplan) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [open_project](archive.md#open_project) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpCoreResourceStructureDiagnostic](archive.md#ostfpcoreresourcestructurediagnostic) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpCoreResourceStructureInspection](archive.md#ostfpcoreresourcestructureinspection) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpDocumentBytes](archive.md#ostfpdocumentbytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [OstfpFitAudioRegionFrame](archive.md#ostfpfitaudioregionframe) | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 |
| [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitGate](archive.md#ostfpfixedvisitgate) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitMidiEvent](archive.md#ostfpfixedvisitmidievent) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpGenerationReissuePlan](migrate.md#ostfpgenerationreissueplan) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [OstfpInspection](archive.md#ostfpinspection) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [OstfpInterchangeOriginal](archive.md#ostfpinterchangeoriginal) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [OstfpLimits](archive.md#ostfplimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpManifestAssetStructureInspection](archive.md#ostfpmanifestassetstructureinspection) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [OstfpManifestStructureInspection](archive.md#ostfpmanifeststructureinspection) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryState](archive.md#ostfpmidientrystate) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMigrationEvidence](migrate.md#ostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceBinding](migrate.md#ostfpmigrationevidencebinding) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceExtraction](migrate.md#ostfpmigrationevidenceextraction) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceResource](migrate.md#ostfpmigrationevidenceresource) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationSource](archive.md#ostfpmigrationsource) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [OstfpNativeAudioRegionPlacement](archive.md#ostfpnativeaudioregionplacement) | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 |
| [OstfpNativeSidechainBindingStatus](archive.md#ostfpnativesidechainbindingstatus) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeSidechainPort](archive.md#ostfpnativesidechainport) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpProductionHostExtension](archive.md#ostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [OstfpProductionSidechain](archive.md#ostfpproductionsidechain) | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 |
| [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpResourceStructureInspection](archive.md#ostfpresourcestructureinspection) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpValidationReport](archive.md#ostfpvalidationreport) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditScope](archive.md#ostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [package_score](archive.md#package_score) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [preflight_edition_ostfp](archive.md#preflight_edition_ostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [ProductionWaveEvidenceReview](archive.md#productionwaveevidencereview) | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 |
| [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [project_ostfp_to_score](migrate.md#project_ostfp_to_score) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [ProjectTransferInventory](exchange.md#projecttransferinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [recompute_packaged_observation](evidence.md#recompute_packaged_observation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [record_packaged_equality_observation](evidence.md#record_packaged_equality_observation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [remove_candidate_production_host_extension](archive.md#remove_candidate_production_host_extension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [remove_ostfp_device_automation_point](archive.md#remove_ostfp_device_automation_point) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [remove_ostfp_score_subtitle](archive.md#remove_ostfp_score_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replace_candidate_package_title_and_reissue_evidence](archive.md#replace_candidate_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_candidate_production_host_extension](archive.md#replace_candidate_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replace_draft_package_title_and_reissue_evidence](archive.md#replace_draft_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replace_minimal_ostfp_score_title](archive.md#replace_minimal_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_device_automation_point](archive.md#replace_ostfp_device_automation_point) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replace_ostfp_plugin_state](archive.md#replace_ostfp_plugin_state) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replace_ostfp_score_subtitle](archive.md#replace_ostfp_score_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_ostfp_score_title](archive.md#replace_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_sidechain_gain](archive.md#replace_ostfp_sidechain_gain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restore_draft_migration_source](migrate.md#restore_draft_migration_source) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [RestoredDraftMigrationSource](migrate.md#restoreddraftmigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [ScoreProjection](migrate.md#scoreprojection) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stage_draft_track_rerender](archive.md#stage_draft_track_rerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [transfer_reviewed_production_host_extension](archive.md#transfer_reviewed_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [UnboundOstfpResource](archive.md#unboundostfpresource) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
| [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [validate_edition_ostfp](archive.md#validate_edition_ostfp) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [validate_native_ostfp_history](score.md#validate_native_ostfp_history) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [validate_ostfp](archive.md#validate_ostfp) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verify_packaged_pcm_audit](evidence.md#verify_packaged_pcm_audit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_packaged_pcm_audit_origins](evidence.md#verify_packaged_pcm_audit_origins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_ostfp_note_splits](archive.md#write_ostfp_note_splits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [write_ostfp_scale_additions](archive.md#write_ostfp_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

### Production

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#production)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [BaselineAudioRenderProjectionValidation](migrate.md#baselineaudiorenderprojectionvalidation) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselineAudioRenderProjectionVerification](migrate.md#baselineaudiorenderprojectionverification) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [CandidateAudioCompRenderReference](archive.md#candidateaudiocomprenderreference) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [CandidateAudioCompSelectionInspection](archive.md#candidateaudiocompselectioninspection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [CandidateAudioRenderMigrationVerification](migrate.md#candidateaudiorendermigrationverification) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [CandidateRenderDependency](generation.md#candidaterenderdependency) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelValidation](archive.md#draftaudiomodelvalidation) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationValidation](migrate.md#draftaudiorendermigrationvalidation) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationVerification](migrate.md#draftaudiorendermigrationverification) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceInspection](migrate.md#draftaudiorenderprovenanceinspection) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftBoundTrackFreeze](archive.md#draftboundtrackfreeze) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftCandidateRenderDependencies](generation.md#draftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [DraftCandidateRenderReplacementVerification](generation.md#draftcandidaterenderreplacementverification) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [DraftDspFallbackReplacement](audio.md#draftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [DraftOstfpTrackFreezeInspection](archive.md#draftostfptrackfreezeinspection) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftTrackFreezeInspection](archive.md#drafttrackfreezeinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeRecordInspection](archive.md#drafttrackfreezerecordinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeStaging](archive.md#drafttrackfreezestaging) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [DraftTrackUnfreezeAllStaging](archive.md#drafttrackunfreezeallstaging) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [DraftTrackUnfreezeStaging](archive.md#drafttrackunfreezestaging) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [insert_ostfp_device_automation_point](archive.md#insert_ostfp_device_automation_point) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioTakeGroupValidation](archive.md#ostfpaudiotakegroupvalidation) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [OstfpAudioVisitGroup](archive.md#ostfpaudiovisitgroup) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAutomationValue](archive.md#ostfpautomationvalue) | 显示播放光标位置应使用的参数值。 | 将控制轨、控制目标、值的来源及求值结果对应起来。 |
| [OstfpFitAudioRegionFrame](archive.md#ostfpfitaudioregionframe) | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 |
| [OstfpFitPhase](archive.md#ostfpfitphase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpFrameFraction](archive.md#ostfpframefraction) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 |
| [OstfpNativeAudioRegionPlacement](archive.md#ostfpnativeaudioregionplacement) | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 |
| [OstfpNativePhase](archive.md#ostfpnativephase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpNativeSidechainBindingStatus](archive.md#ostfpnativesidechainbindingstatus) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeSidechainPort](archive.md#ostfpnativesidechainport) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 |
| [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackDeviceState](archive.md#ostfpplaybackdevicestate) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackNativeState](archive.md#ostfpplaybacknativestate) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpProductionHostExtension](archive.md#ostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [OstfpProductionRoute](archive.md#ostfpproductionroute) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingIssue](archive.md#ostfpproductionroutingissue) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionSidechain](archive.md#ostfpproductionsidechain) | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 |
| [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpSoloInspection](archive.md#ostfpsoloinspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [ProductionWaveEvidenceReview](archive.md#productionwaveevidencereview) | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 |
| [remove_candidate_production_host_extension](archive.md#remove_candidate_production_host_extension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [remove_ostfp_device_automation_point](archive.md#remove_ostfp_device_automation_point) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [replace_candidate_production_host_extension](archive.md#replace_candidate_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replace_ostfp_device_automation_point](archive.md#replace_ostfp_device_automation_point) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replace_ostfp_plugin_state](archive.md#replace_ostfp_plugin_state) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replace_ostfp_sidechain_gain](archive.md#replace_ostfp_sidechain_gain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stage_draft_track_rerender](archive.md#stage_draft_track_rerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [transfer_reviewed_production_host_extension](archive.md#transfer_reviewed_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validate_draft_audio_model](archive.md#validate_draft_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [verify_draft_render_replacement_package_scope](generation.md#verify_draft_render_replacement_package_scope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [write_candidate_audio_comp_selection](archive.md#write_candidate_audio_comp_selection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [write_ostfp_audio_comp_selection](archive.md#write_ostfp_audio_comp_selection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |

<a id="expression--dsp"></a>
### 表达和DSP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sound)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [DraftDspFallbackReplacement](audio.md#draftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [interpret_expression_velocity](audio.md#interpret_expression_velocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [preflight_portable_dsp_serial](audio.md#preflight_portable_dsp_serial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [render_portable_dsp_serial](audio.md#render_portable_dsp_serial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sample_expression_source_lane](audio.md#sample_expression_source_lane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attach_draft_session_snapshot](sessions.md#attach_draft_session_snapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [author_draft_session_snapshot](sessions.md#author_draft_session_snapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [BaselinePreparedSession](sessions.md#baselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [BaselinePreparedSessionProjectionVerification](migrate.md#baselinepreparedsessionprojectionverification) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [commit_baseline_session_state_event](sessions.md#commit_baseline_session_state_event) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [DraftSessionSnapshotVerification](sessions.md#draftsessionsnapshotverification) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |
| [initialize_baseline_session_history](sessions.md#initialize_baseline_session_history) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [inspect_baseline_session_state_event](sessions.md#inspect_baseline_session_state_event) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [project_draft_session_lifecycle_to_baseline](sessions.md#project_draft_session_lifecycle_to_baseline) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [read_baseline_session_history](sessions.md#read_baseline_session_history) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [verify_baseline_session_state_history](sessions.md#verify_baseline_session_state_history) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verify_draft_session_lifecycle](sessions.md#verify_draft_session_lifecycle) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |

<a id="efficient-exchange"></a>
### 有效交换

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#exchange)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [assemble_efficient_blob](exchange.md#assemble_efficient_blob) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [BoundInventoryInspection](exchange.md#boundinventoryinspection) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientBlobChunk](exchange.md#efficientblobchunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [EfficientBlobRequest](exchange.md#efficientblobrequest) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCommitHost](exchange.md#efficientcommithost) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [EfficientCommitRequest](exchange.md#efficientcommitrequest) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [EfficientCommitResult](exchange.md#efficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [EfficientFragmentRequest](exchange.md#efficientfragmentrequest) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [EfficientFragmentResponse](exchange.md#efficientfragmentresponse) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [EfficientProposalInspection](exchange.md#efficientproposalinspection) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [EfficientProposalResources](exchange.md#efficientproposalresources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientProposalStatus](exchange.md#efficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [EfficientStatusDiagnostic](exchange.md#efficientstatusdiagnostic) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [EfficientTransactionRequest](exchange.md#efficienttransactionrequest) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [FragmentSelector](exchange.md#fragmentselector) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [FullProjectInventory](exchange.md#fullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [inspect_bound_inventory](exchange.md#inspect_bound_inventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 |
| [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [InventoryBindingEvidence](exchange.md#inventorybindingevidence) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [InventoryMember](exchange.md#inventorymember) | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 |
| [InventoryMemberAvailability](exchange.md#inventorymemberavailability) | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 |
| [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [make_efficient_commit_result](exchange.md#make_efficient_commit_result) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [make_efficient_proposal](exchange.md#make_efficient_proposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [make_full_project_inventory](exchange.md#make_full_project_inventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [ProjectTransferInventory](exchange.md#projecttransferinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [read_blob_range](exchange.md#read_blob_range) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [reconstruct_efficient_blob_recipe](exchange.md#reconstruct_efficient_blob_recipe) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 |
| [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk) | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 |
| [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |

### Generation

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#generation)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [AiConnectionManager](generation.md#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [attach_baseline_generation_context](generation.md#attach_baseline_generation_context) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [author_baseline_generation_context](generation.md#author_baseline_generation_context) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [author_draft_generation_request](generation.md#author_draft_generation_request) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [author_migrated_generation_context](migrate.md#author_migrated_generation_context) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [author_migrated_generation_request](migrate.md#author_migrated_generation_request) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [BaselineActiveGenerationContextDiagnostic](generation.md#baselineactivegenerationcontextdiagnostic) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineActiveGenerationContextValidation](generation.md#baselineactivegenerationcontextvalidation) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineGenerationContext](generation.md#baselinegenerationcontext) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [BaselineGenerationContextAttachment](generation.md#baselinegenerationcontextattachment) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [BassCandidate](generation.md#basscandidate) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassCoreOutput](generation.md#basscoreoutput) | 检查已加入贝斯的 Core 及原始输入 | 获取原始输入、更新后的 Core、检查结果和已核对候选。 |
| [BassGeneratedNote](generation.md#bassgeneratednote) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassGenerationContext](generation.md#bassgenerationcontext) | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 |
| [BassGenerationRequest](generation.md#bassgenerationrequest) | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 |
| [BassProvider](generation.md#bassprovider) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [BassProviderResult](generation.md#bassproviderresult) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [CandidateGenerationInput](generation.md#candidategenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [CandidateRenderDependency](generation.md#candidaterenderdependency) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [compare_candidate_frame_duration_limit](generation.md#compare_candidate_frame_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compare_candidate_source_duration_limit](generation.md#compare_candidate_source_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compare_draft_visit_duration_limit](generation.md#compare_draft_visit_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [correlate_generation_candidate](generation.md#correlate_generation_candidate) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [correlate_generation_offer](generation.md#correlate_generation_offer) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [DraftAdoptionCheckpoint](generation.md#draftadoptioncheckpoint) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [DraftCandidateRenderDependencies](generation.md#draftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [DraftCandidateRenderReplacementVerification](generation.md#draftcandidaterenderreplacementverification) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 |
| [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationCandidate](generation.md#draftgenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationOutcomeVerification](generation.md#draftgenerationoutcomeverification) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [DraftGenerationRequestVerification](generation.md#draftgenerationrequestverification) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [generate_bass](generation.md#generate_bass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generate_harmony](generation.md#generate_harmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generate_melody](generation.md#generate_melody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generate_phrase](generation.md#generate_phrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generate_rhythm](generation.md#generate_rhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [GenerationCancellationReply](generation.md#generationcancellationreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [GenerationCandidateBinding](generation.md#generationcandidatebinding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [GenerationCandidateCorrelation](generation.md#generationcandidatecorrelation) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationCapabilities](generation.md#generationcapabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [GenerationClientJob](generation.md#generationclientjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationDiagnosticNotice](generation.md#generationdiagnosticnotice) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationJobHistory](generation.md#generationjobhistory) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [GenerationJobProgress](generation.md#generationjobprogress) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationJobSnapshot](generation.md#generationjobsnapshot) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationJobUpdate](generation.md#generationjobupdate) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationOfferCorrelation](generation.md#generationoffercorrelation) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [GenerationProviderCandidateResult](generation.md#generationprovidercandidateresult) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [GenerationProviderCheckpoint](generation.md#generationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [GenerationProviderJob](generation.md#generationproviderjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationProviderJobStateResult](generation.md#generationproviderjobstateresult) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [GenerationProviderSubmitResult](generation.md#generationprovidersubmitresult) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [GenerationStatusReply](generation.md#generationstatusreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [GenerationSubmission](generation.md#generationsubmission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [GenerationSubmissionDecision](generation.md#generationsubmissiondecision) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [GenerationSubmitBinding](generation.md#generationsubmitbinding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [HarmonyCandidate](generation.md#harmonycandidate) | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 |
| [HarmonyCoreOutput](generation.md#harmonycoreoutput) | 检查生成前后的乐曲 | 获得原始字节、添加和声后的字节、检查结果及候选。 |
| [HarmonyGeneratedChord](generation.md#harmonygeneratedchord) | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 |
| [HarmonyGenerationContext](generation.md#harmonygenerationcontext) | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 |
| [HarmonyGenerationRequest](generation.md#harmonygenerationrequest) | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 |
| [HarmonyProvider](generation.md#harmonyprovider) | 在同一生成流程使用规则引擎或外部 Provider | 可替换从通用输入返回四个级数的函数。 |
| [HarmonyProviderResult](generation.md#harmonyproviderresult) | 标识引擎和候选和弦级数 | 传入引擎 ID、版本和按小节排列的四个级数。 |
| [HistoricalGenerationCandidate](migrate.md#historicalgenerationcandidate) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationContext](migrate.md#historicalgenerationcontext) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationRequest](migrate.md#historicalgenerationrequest) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [initialize_draft_adoption](generation.md#initialize_draft_adoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [inspect_generation_capabilities](generation.md#inspect_generation_capabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [inspect_generation_client_job](generation.md#inspect_generation_client_job) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [inspect_generation_job_history](generation.md#inspect_generation_job_history) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [inspect_generation_job_state](generation.md#inspect_generation_job_state) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [inspect_generation_status_reply](generation.md#inspect_generation_status_reply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspect_generation_submission](generation.md#inspect_generation_submission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspect_generation_submit_binding](generation.md#inspect_generation_submit_binding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspect_migrated_generation_lineage](migrate.md#inspect_migrated_generation_lineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [materialize_bass_candidate](generation.md#materialize_bass_candidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materialize_melody_candidate](generation.md#materialize_melody_candidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [materialize_phrase_candidate](generation.md#materialize_phrase_candidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [MelodyCandidate](generation.md#melodycandidate) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyCoreOutput](generation.md#melodycoreoutput) | 我想同时查看生成结果和原 Core | 获得输入、更新后的 Core、检查结果与已验证的候选。 |
| [MelodyGeneratedNote](generation.md#melodygeneratednote) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyGenerationContext](generation.md#melodygenerationcontext) | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 |
| [MelodyGenerationRequest](generation.md#melodygenerationrequest) | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 |
| [MelodyProvider](generation.md#melodyprovider) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MelodyProviderResult](generation.md#melodyproviderresult) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MigratedGenerationContext](migrate.md#migratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [MigratedGenerationRequest](migrate.md#migratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [MusicalSnapshotProjection](generation.md#musicalsnapshotprojection) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [OstfpGenerationReissuePlan](migrate.md#ostfpgenerationreissueplan) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [PhraseCandidate](generation.md#phrasecandidate) | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 |
| [PhraseCoreOutput](generation.md#phrasecoreoutput) | 检查原始数据和合并编辑后的 Core | 获取待保存的 Core、原始输入、检查结果和已核对的乐句。 |
| [PhraseGenerationRequest](generation.md#phrasegenerationrequest) | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 |
| [PhraseProviders](generation.md#phraseproviders) | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 |
| [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [read_draft_adoption](generation.md#read_draft_adoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [read_generation_provider_submission](generation.md#read_generation_provider_submission) | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 |
| [respond_generation_provider_job](generation.md#respond_generation_provider_job) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [RhythmCandidate](generation.md#rhythmcandidate) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmCoreOutput](generation.md#rhythmcoreoutput) | 查看鼓点变更前后与候选核对结果 | 获取原始输入、修改后的 Core、检查结果和已核对候选。 |
| [RhythmGeneratedNote](generation.md#rhythmgeneratednote) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmGenerationContext](generation.md#rhythmgenerationcontext) | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 |
| [RhythmGenerationRequest](generation.md#rhythmgenerationrequest) | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 |
| [RhythmHit](generation.md#rhythmhit) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProvider](generation.md#rhythmprovider) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProviderResult](generation.md#rhythmproviderresult) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validate_generation_candidate](generation.md#validate_generation_candidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [verify_draft_generation_package_scope](generation.md#verify_draft_generation_package_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verify_draft_generation_request](generation.md#verify_draft_generation_request) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [verify_draft_render_replacement_package_scope](generation.md#verify_draft_render_replacement_package_scope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_generation_request_member](generation.md#verify_generation_request_member) | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 |

<a id="ostf-tools"></a>
### OSTF 工具

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#tools)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](tools.md#draft_vst3_tool_discovery_id) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [DraftGlobalMixBatchPreview](tools.md#draftglobalmixbatchpreview) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [DraftGlobalMixInventory](tools.md#draftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [DraftGlobalMixParameterQuery](tools.md#draftglobalmixparameterquery) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftGlobalMixParameterSelection](tools.md#draftglobalmixparameterselection) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSelection](tools.md#draftostfpscaleselection) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSnapshot](tools.md#draftostfpscalesnapshot) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftScaleContext](tools.md#draftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [DraftToolParameter](tools.md#drafttoolparameter) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterBlock](tools.md#drafttoolparameterblock) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftToolParameterCatalog](tools.md#drafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterDecision](tools.md#drafttoolparameterdecision) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftVelocityChange](tools.md#draftvelocitychange) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [encode_draft_scale_context](tools.md#encode_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [negotiate_draft_tool](tools.md#negotiate_draft_tool) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [parse_draft_note_splits](tools.md#parse_draft_note_splits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parse_draft_scale_additions](tools.md#parse_draft_scale_additions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parse_draft_tool_description](tools.md#parse_draft_tool_description) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [ProjectSyncClient](tools.md#projectsyncclient) | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 |
| [ProjectSyncHost](tools.md#projectsynchost) | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 |
| [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) | 希望在外界的 Harmony 等,以相同的修改重新阅读。 | 接收订阅ID和修改相关的阅读专用视图。 |
| [read_draft_scale_context](tools.md#read_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [stage_core_midi_event_values](score.md#stage_core_midi_event_values) | ▁我想在不显示屏幕的情况下编辑选定的 MIDI 事件值 |▁在已审查的核心分数中分阶段选定 MIDI 值 。|
| [stage_draft_note_splits](tools.md#stage_draft_note_splits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stage_draft_scale_additions](tools.md#stage_draft_scale_additions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [ToolAgreement](tools.md#toolagreement) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolCapabilities](tools.md#toolcapabilities) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolOperation](tools.md#tooloperation) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolProposalRequest](tools.md#toolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |

<a id="daw-extensions"></a>
### DAW 扩展

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#daw-extensions)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [AiConnectionManager](generation.md#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [ExternalOstfSession](sessions.md#externalostfsession) | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 |

<a id="profiles--evidence"></a>
### 能力声明与验证记录

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#assurance)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attach_draft_package_evidence](archive.md#attach_draft_package_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [author_draft_evidence](evidence.md#author_draft_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [BaselineProjectionProvenance](migrate.md#baselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [check_implementation_offer](evidence.md#check_implementation_offer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [describe_capabilities](evidence.md#describe_capabilities) | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 |
| [DraftEvidenceVerification](evidence.md#draftevidenceverification) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [inspect_implementation_profile](evidence.md#inspect_implementation_profile) | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 |
| [inspect_implementation_profile_evidence](evidence.md#inspect_implementation_profile_evidence) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [inspect_packaged_observation_availability](evidence.md#inspect_packaged_observation_availability) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [MigratedReproducibilitySubject](migrate.md#migratedreproducibilitysubject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [OstfpMigrationEvidence](migrate.md#ostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceBinding](migrate.md#ostfpmigrationevidencebinding) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceExtraction](migrate.md#ostfpmigrationevidenceextraction) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceResource](migrate.md#ostfpmigrationevidenceresource) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [PCM_WAVE_S16LE_DECODER](evidence.md#pcm_wave_s16le_decoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [PCM_WAVE_S24LE_DECODER](evidence.md#pcm_wave_s24le_decoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 |
| [recompute_implementation_observation_equality](evidence.md#recompute_implementation_observation_equality) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [recompute_implementation_observation_pcm](evidence.md#recompute_implementation_observation_pcm) | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 |
| [recompute_packaged_observation](evidence.md#recompute_packaged_observation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [record_packaged_equality_observation](evidence.md#record_packaged_equality_observation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [replace_candidate_package_title_and_reissue_evidence](archive.md#replace_candidate_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_draft_package_title_and_reissue_evidence](archive.md#replace_draft_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [select_offer](evidence.md#select_offer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [validate_reproducibility_graph](evidence.md#validate_reproducibility_graph) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [verify_draft_evidence](evidence.md#verify_draft_evidence) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [verify_implementation_observation_bindings](evidence.md#verify_implementation_observation_bindings) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [verify_packaged_pcm_audit](evidence.md#verify_packaged_pcm_audit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_packaged_pcm_audit_origins](evidence.md#verify_packaged_pcm_audit_origins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_pcm_audit_record](evidence.md#verify_pcm_audit_record) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [verify_pcm_audit_scope](evidence.md#verify_pcm_audit_scope) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ArtifactIdentity](bytes.md#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [Diagnostic](bytes.md#diagnostic) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [identify_bytes](bytes.md#identify_bytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [SDK_VERSION](bytes.md#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](bytes.md#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |

<a id="公開名一覧--az"></a>
## 公开名称索引

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [add_candidate_production_host_extension](archive.md#add_candidate_production_host_extension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [add_core_subtitle](score.md#add_core_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [add_ostfp_score_subtitle](archive.md#add_ostfp_score_subtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [AiConnectionManager](generation.md#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [append_candidate_history_snapshot_and_reissue_evidence](archive.md#append_candidate_history_snapshot_and_reissue_evidence) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [ArtifactIdentity](bytes.md#artifactidentity) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [assemble_efficient_blob](exchange.md#assemble_efficient_blob) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [assess_ostfp_native_restore](archive.md#assess_ostfp_native_restore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [attach_baseline_generation_context](generation.md#attach_baseline_generation_context) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [attach_draft_package_evidence](archive.md#attach_draft_package_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [attach_draft_session_snapshot](sessions.md#attach_draft_session_snapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [author_baseline_generation_context](generation.md#author_baseline_generation_context) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [author_draft_evidence](evidence.md#author_draft_evidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [author_draft_generation_request](generation.md#author_draft_generation_request) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [author_draft_session_snapshot](sessions.md#author_draft_session_snapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [author_migrated_generation_context](migrate.md#author_migrated_generation_context) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [author_migrated_generation_request](migrate.md#author_migrated_generation_request) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [BaselineActiveGenerationContextDiagnostic](generation.md#baselineactivegenerationcontextdiagnostic) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineActiveGenerationContextValidation](generation.md#baselineactivegenerationcontextvalidation) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineAudioRenderProjectionValidation](migrate.md#baselineaudiorenderprojectionvalidation) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselineAudioRenderProjectionVerification](migrate.md#baselineaudiorenderprojectionverification) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselineGenerationContext](generation.md#baselinegenerationcontext) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [BaselineGenerationContextAttachment](generation.md#baselinegenerationcontextattachment) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [BaselinePreparedSession](sessions.md#baselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [BaselinePreparedSessionProjection](migrate.md#baselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [BaselinePreparedSessionProjectionVerification](migrate.md#baselinepreparedsessionprojectionverification) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [BaselineProjectionProvenance](migrate.md#baselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [BassCandidate](generation.md#basscandidate) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassCoreOutput](generation.md#basscoreoutput) | 检查已加入贝斯的 Core 及原始输入 | 获取原始输入、更新后的 Core、检查结果和已核对候选。 |
| [BassGeneratedNote](generation.md#bassgeneratednote) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassGenerationContext](generation.md#bassgenerationcontext) | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 |
| [BassGenerationRequest](generation.md#bassgenerationrequest) | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 |
| [BassProvider](generation.md#bassprovider) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [BassProviderResult](generation.md#bassproviderresult) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [bind_ostfp_production_wave](archive.md#bind_ostfp_production_wave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [BoundInventoryInspection](exchange.md#boundinventoryinspection) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [CandidateAudioCompRenderReference](archive.md#candidateaudiocomprenderreference) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [CandidateAudioCompSelectionInspection](archive.md#candidateaudiocompselectioninspection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [CandidateAudioRenderMigrationVerification](migrate.md#candidateaudiorendermigrationverification) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [CandidateGenerationInput](generation.md#candidategenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [CandidateOstfpMigration](migrate.md#candidateostfpmigration) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [CandidateRenderDependency](generation.md#candidaterenderdependency) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [check_implementation_offer](evidence.md#check_implementation_offer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [clear_ostfp_audio_visit_comp_selection](archive.md#clear_ostfp_audio_visit_comp_selection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [collapse_to_lite](migrate.md#collapse_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [commit_baseline_session_state_event](sessions.md#commit_baseline_session_state_event) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [compare_candidate_frame_duration_limit](generation.md#compare_candidate_frame_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compare_candidate_source_duration_limit](generation.md#compare_candidate_source_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compare_draft_visit_duration_limit](generation.md#compare_draft_visit_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [ConversionResult](migrate.md#conversionresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_core_to_lite](migrate.md#convert_core_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_lite_to_core](migrate.md#convert_lite_to_core) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [CoreInspection](score.md#coreinspection) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [CoreInterchangeInspection](score.md#coreinterchangeinspection) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [CoreLyricWindow](score.md#corelyricwindow) | 将所选唱段连同歌词发送给另一个编辑器。 | 获取音符（含无歌词音符）、对齐组以及按单元 ID 索引的歌词文本。 |
| [CoreMeterPoint](score.md#coremeterpoint) | ▁我想展示一组拍打和拍打 | 得到原始的Tick,刺激和保存的push组。 |
| [CoreMigrationSource](score.md#coremigrationsource) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [CoreNotePlacement](score.md#corenoteplacement) | 指定音高以及在全曲中的起止位置 | 指定 MIDI 音高、整数源 Tick 范围和音符 ID。 |
| [CoreResourceStructureDiagnostic](score.md#coreresourcestructurediagnostic) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [CoreResourceStructureInspection](score.md#coreresourcestructureinspection) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [CoreSongReferenceInspection](score.md#coresongreferenceinspection) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [CoreSourceFramePosition](archive.md#coresourceframeposition) | 查看接近半帧的音频事件最终放在哪一帧 | 保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。 |
| [CoreSourceTickPosition](archive.md#coresourcetickposition) | 找出音频事件对应的精确 Tick | 返回音频帧，并以分子和分母字符串表示精确源 Tick。 |
| [CoreSpecialTrackReferenceInspection](score.md#corespecialtrackreferenceinspection) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [CoreSubtitleEditPreview](score.md#coresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [CoreSubtitlePresenceEditPreview](score.md#coresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [CoreTakeGroupDiagnostic](score.md#coretakegroupdiagnostic) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [CoreTakeGroupInspection](score.md#coretakegroupinspection) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [CoreTempoMeterMap](score.md#coretempometermap) | ▁我想在同一个时间轴上 列出节奏和点 | 读取PPQ,两个独立的地图以及每个度量的起始和长度. |
| [CoreTempoPoint](score.md#coretempopoint) | ▁我想得到保存的节点的 BPM▁不出错 | 原试题和季度试题 notesBPMget 默认分钟数。 |
| [CoreTitleEditPreview](score.md#coretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [CoreVisitNote](score.md#corevisitnote) | 区分同一谱面音符的多次演奏。 | 用 Visit ID 和演奏位置区分各次出现，并通过 note 追溯原片段、音符 ID 及编辑前区间。 |
| [CoreVocalReferenceInspection](score.md#corevocalreferenceinspection) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [CoreWindowAlignment](score.md#corewindowalignment) | 显示一个音节在哪几个音符上延唱。 | 获取原始音符及单元 ID 列表，包括区间外的音符，并读取可选的声部 ID。 |
| [CoreWindowMidiEvent](score.md#corewindowmidievent) | 按类型查看同时发生的操作，核对作者写入的通道及目标音符。 | 获得源 tick、片段内偏移、该类型的原始数值及已写入的通道、顺序与目标音符 ID。 |
| [CoreWindowNote](score.md#corewindownote) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [CoreWindowPhoneme](score.md#corewindowphoneme) | 把作者写入的音素及原始时刻交给其他编辑器。 | 读取符号、音标体系、单元 ID、可选音符 ID、时间及指定的同刻顺序。 |
| [correlate_generation_candidate](generation.md#correlate_generation_candidate) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [correlate_generation_offer](generation.md#correlate_generation_offer) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [describe_capabilities](evidence.md#describe_capabilities) | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 |
| [Diagnostic](bytes.md#diagnostic) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](tools.md#draft_vst3_tool_discovery_id) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [DraftAdoptionCheckpoint](generation.md#draftadoptioncheckpoint) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [DraftAudioModelDeferredRender](archive.md#draftaudiomodeldeferredrender) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelDiagnostic](archive.md#draftaudiomodeldiagnostic) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioModelValidation](archive.md#draftaudiomodelvalidation) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [DraftAudioRenderMigrationDiagnostic](migrate.md#draftaudiorendermigrationdiagnostic) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationValidation](migrate.md#draftaudiorendermigrationvalidation) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationVerification](migrate.md#draftaudiorendermigrationverification) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderProvenanceDiagnostic](migrate.md#draftaudiorenderprovenancediagnostic) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceHop](migrate.md#draftaudiorenderprovenancehop) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceInspection](migrate.md#draftaudiorenderprovenanceinspection) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceLimits](migrate.md#draftaudiorenderprovenancelimits) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftBoundTrackFreeze](archive.md#draftboundtrackfreeze) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftCandidateRenderDependencies](generation.md#draftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [DraftCandidateRenderReplacementVerification](generation.md#draftcandidaterenderreplacementverification) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 |
| [DraftClipVelocityEdit](tools.md#draftclipvelocityedit) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [DraftCoreBaselineProjection](migrate.md#draftcorebaselineprojection) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [DraftCoreNoteSplitOutput](tools.md#draftcorenotesplitoutput) | 分割音符后，在保存前对比编辑前后的独立乐谱。 | 查看分割前原件、分割后输出及重新读取的检查结果。 |
| [DraftCoreVelocityOutput](tools.md#draftcorevelocityoutput) | 保存独立乐谱前复核力度编辑结果。 | 可查看原件与更新字节，以及重新读取新乐谱的检查结果。 |
| [DraftDspFallbackReplacement](audio.md#draftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [DraftEvidenceVerification](evidence.md#draftevidenceverification) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [DraftGenerationArtifacts](generation.md#draftgenerationartifacts) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationCandidate](generation.md#draftgenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationOutcomeVerification](generation.md#draftgenerationoutcomeverification) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [DraftGenerationRequestVerification](generation.md#draftgenerationrequestverification) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [DraftGlobalMixBatchPreview](tools.md#draftglobalmixbatchpreview) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [DraftGlobalMixInventory](tools.md#draftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [DraftGlobalMixParameterQuery](tools.md#draftglobalmixparameterquery) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftGlobalMixParameterSelection](tools.md#draftglobalmixparameterselection) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftHistoryProjectInspection](migrate.md#drafthistoryprojectinspection) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [DraftHistorySnapshotInspection](migrate.md#drafthistorysnapshotinspection) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [DraftOstfpBaselineCompanionBlocker](migrate.md#draftostfpbaselinecompanionblocker) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [DraftOstfpBaselineCompanionInspection](migrate.md#draftostfpbaselinecompanioninspection) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [DraftOstfpBaselineProjection](migrate.md#draftostfpbaselineprojection) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [DraftOstfpBlockedCompanion](migrate.md#draftostfpblockedcompanion) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [DraftOstfpBlockedCompanionExtraction](migrate.md#draftostfpblockedcompanionextraction) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSelection](tools.md#draftostfpscaleselection) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSnapshot](tools.md#draftostfpscalesnapshot) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpTrackFreezeInspection](archive.md#draftostfptrackfreezeinspection) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [DraftScaleContext](tools.md#draftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [DraftSessionSnapshotVerification](sessions.md#draftsessionsnapshotverification) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |
| [DraftTimeMapEvaluation](score.md#drafttimemapevaluation) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [DraftToolParameter](tools.md#drafttoolparameter) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterBlock](tools.md#drafttoolparameterblock) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftToolParameterCatalog](tools.md#drafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterDecision](tools.md#drafttoolparameterdecision) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftTrackFreezeInspection](archive.md#drafttrackfreezeinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeRecordInspection](archive.md#drafttrackfreezerecordinspection) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [DraftTrackFreezeStaging](archive.md#drafttrackfreezestaging) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [DraftTrackUnfreezeAllStaging](archive.md#drafttrackunfreezeallstaging) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [DraftTrackUnfreezeStaging](archive.md#drafttrackunfreezestaging) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [DraftVelocityChange](tools.md#draftvelocitychange) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [EditionOstfpValidationReport](archive.md#editionostfpvalidationreport) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [EfficientBlobChunk](exchange.md#efficientblobchunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [EfficientBlobRequest](exchange.md#efficientblobrequest) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [EfficientCheckpointRecord](exchange.md#efficientcheckpointrecord) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCheckpointStorage](exchange.md#efficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCheckpointWrite](exchange.md#efficientcheckpointwrite) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCommitHost](exchange.md#efficientcommithost) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [EfficientCommitReceipt](exchange.md#efficientcommitreceipt) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [EfficientCommitRequest](exchange.md#efficientcommitrequest) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [EfficientCommitResult](exchange.md#efficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [EfficientFragmentRequest](exchange.md#efficientfragmentrequest) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [EfficientFragmentResponse](exchange.md#efficientfragmentresponse) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [EfficientInventoryRequest](exchange.md#efficientinventoryrequest) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [EfficientProposalInspection](exchange.md#efficientproposalinspection) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [EfficientProposalResources](exchange.md#efficientproposalresources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientProposalStatus](exchange.md#efficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [EfficientStatusDiagnostic](exchange.md#efficientstatusdiagnostic) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [EfficientTransactionRequest](exchange.md#efficienttransactionrequest) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [EfficientTransactionSnapshot](exchange.md#efficienttransactionsnapshot) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [encode_draft_scale_context](tools.md#encode_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [evaluate_draft_core_time_map](score.md#evaluate_draft_core_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluate_draft_ostfp_time_map](score.md#evaluate_draft_ostfp_time_map) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [expand_lite](migrate.md#expand_lite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expand_lite_bytes](migrate.md#expand_lite_bytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [export_notation_multi_measure_rests](score.md#export_notation_multi_measure_rests) | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 |
| [ExternalOstfSession](sessions.md#externalostfsession) | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 |
| [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [extract_ostfp_interchange_original](archive.md#extract_ostfp_interchange_original) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions) | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 |
| [FragmentSelector](exchange.md#fragmentselector) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [FullProjectInventory](exchange.md#fullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [generate_bass](generation.md#generate_bass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generate_harmony](generation.md#generate_harmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generate_melody](generation.md#generate_melody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generate_phrase](generation.md#generate_phrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generate_rhythm](generation.md#generate_rhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [GenerationCancellationReply](generation.md#generationcancellationreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [GenerationCandidateBinding](generation.md#generationcandidatebinding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [GenerationCandidateCorrelation](generation.md#generationcandidatecorrelation) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [GenerationCandidateDiagnostic](generation.md#generationcandidatediagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationCapabilities](generation.md#generationcapabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [GenerationClientJob](generation.md#generationclientjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationDiagnosticNotice](generation.md#generationdiagnosticnotice) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationJobHistory](generation.md#generationjobhistory) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [GenerationJobProgress](generation.md#generationjobprogress) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationJobSnapshot](generation.md#generationjobsnapshot) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationJobUpdate](generation.md#generationjobupdate) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationOfferCorrelation](generation.md#generationoffercorrelation) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [GenerationProjectArtifactInspection](generation.md#generationprojectartifactinspection) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [GenerationProviderCandidateResult](generation.md#generationprovidercandidateresult) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [GenerationProviderCheckpoint](generation.md#generationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [GenerationProviderJob](generation.md#generationproviderjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationProviderJobStateResult](generation.md#generationproviderjobstateresult) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [GenerationProviderSubmitResult](generation.md#generationprovidersubmitresult) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [GenerationStatusReply](generation.md#generationstatusreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [GenerationSubmission](generation.md#generationsubmission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [GenerationSubmissionDecision](generation.md#generationsubmissiondecision) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [GenerationSubmitBinding](generation.md#generationsubmitbinding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [HarmonyCandidate](generation.md#harmonycandidate) | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 |
| [HarmonyCoreOutput](generation.md#harmonycoreoutput) | 检查生成前后的乐曲 | 获得原始字节、添加和声后的字节、检查结果及候选。 |
| [HarmonyGeneratedChord](generation.md#harmonygeneratedchord) | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 |
| [HarmonyGenerationContext](generation.md#harmonygenerationcontext) | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 |
| [HarmonyGenerationRequest](generation.md#harmonygenerationrequest) | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 |
| [HarmonyProvider](generation.md#harmonyprovider) | 在同一生成流程使用规则引擎或外部 Provider | 可替换从通用输入返回四个级数的函数。 |
| [HarmonyProviderResult](generation.md#harmonyproviderresult) | 标识引擎和候选和弦级数 | 传入引擎 ID、版本和按小节排列的四个级数。 |
| [HistoricalGenerationCandidate](migrate.md#historicalgenerationcandidate) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationContext](migrate.md#historicalgenerationcontext) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationRequest](migrate.md#historicalgenerationrequest) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [identify_bytes](bytes.md#identify_bytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [initialize_baseline_session_history](sessions.md#initialize_baseline_session_history) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [initialize_draft_adoption](generation.md#initialize_draft_adoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [insert_ostfp_device_automation_point](archive.md#insert_ostfp_device_automation_point) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspect_baseline_session_state_event](sessions.md#inspect_baseline_session_state_event) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [inspect_bound_inventory](exchange.md#inspect_bound_inventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspect_candidate_audio_comp_selection](archive.md#inspect_candidate_audio_comp_selection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspect_core](score.md#inspect_core) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [inspect_core_migration_source](score.md#inspect_core_migration_source) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspect_draft_core_comp_note_links](tools.md#inspect_draft_core_comp_note_links) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [inspect_draft_history_project](migrate.md#inspect_draft_history_project) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [inspect_draft_ostfp_track_freezes](archive.md#inspect_draft_ostfp_track_freezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspect_draft_track_freezes](archive.md#inspect_draft_track_freezes) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspect_edition_ostfp](archive.md#inspect_edition_ostfp) | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 |
| [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 |
| [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [inspect_generation_capabilities](generation.md#inspect_generation_capabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [inspect_generation_client_job](generation.md#inspect_generation_client_job) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [inspect_generation_job_history](generation.md#inspect_generation_job_history) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [inspect_generation_job_state](generation.md#inspect_generation_job_state) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [inspect_generation_status_reply](generation.md#inspect_generation_status_reply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspect_generation_submission](generation.md#inspect_generation_submission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspect_generation_submit_binding](generation.md#inspect_generation_submit_binding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspect_implementation_profile](evidence.md#inspect_implementation_profile) | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 |
| [inspect_implementation_profile_evidence](evidence.md#inspect_implementation_profile_evidence) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [inspect_migrated_generation_lineage](migrate.md#inspect_migrated_generation_lineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [inspect_native_core_candidate](score.md#inspect_native_core_candidate) | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 |
| [inspect_native_core_draft](score.md#inspect_native_core_draft) | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 |
| [inspect_native_ostfp_candidate](archive.md#inspect_native_ostfp_candidate) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspect_native_ostfp_draft](archive.md#inspect_native_ostfp_draft) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspect_ostfp](archive.md#inspect_ostfp) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [inspect_ostfp_audio_comp_selection](archive.md#inspect_ostfp_audio_comp_selection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspect_ostfp_host_inventory](archive.md#inspect_ostfp_host_inventory) | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 |
| [inspect_ostfp_migration_source](archive.md#inspect_ostfp_migration_source) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [inspect_ostfp_prefix](archive.md#inspect_ostfp_prefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspect_ostfp_production_host_extension](archive.md#inspect_ostfp_production_host_extension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [inspect_ostfp_tools_edit_scope](archive.md#inspect_ostfp_tools_edit_scope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspect_ostfp_velocity_edit_scope](archive.md#inspect_ostfp_velocity_edit_scope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspect_packaged_observation_availability](evidence.md#inspect_packaged_observation_availability) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [inspect_score_performance_plan_route](sessions.md#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspect_supplied_core_resource](score.md#inspect_supplied_core_resource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [inspect_supplied_ostfp_external_asset](archive.md#inspect_supplied_ostfp_external_asset) | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 |
| [interpret_expression_velocity](audio.md#interpret_expression_velocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [InventoryBindingEvidence](exchange.md#inventorybindingevidence) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [InventoryMember](exchange.md#inventorymember) | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 |
| [InventoryMemberAvailability](exchange.md#inventorymemberavailability) | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 |
| [LiteCollapseError](migrate.md#litecollapseerror) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseIssue](migrate.md#litecollapseissue) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseReason](migrate.md#litecollapsereason) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteConversionLocations](migrate.md#liteconversionlocations) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteCoreConversion](migrate.md#litecoreconversion) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteExpansion](migrate.md#liteexpansion) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [LiteOmittedSongField](migrate.md#liteomittedsongfield) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [LiteWindowNote](migrate.md#litewindownote) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [make_efficient_commit_result](exchange.md#make_efficient_commit_result) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [make_efficient_proposal](exchange.md#make_efficient_proposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [make_full_project_inventory](exchange.md#make_full_project_inventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [matches_migration_history_member](migrate.md#matches_migration_history_member) | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 |
| [materialize_bass_candidate](generation.md#materialize_bass_candidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materialize_melody_candidate](generation.md#materialize_melody_candidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [materialize_phrase_candidate](generation.md#materialize_phrase_candidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [MelodyCandidate](generation.md#melodycandidate) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyCoreOutput](generation.md#melodycoreoutput) | 我想同时查看生成结果和原 Core | 获得输入、更新后的 Core、检查结果与已验证的候选。 |
| [MelodyGeneratedNote](generation.md#melodygeneratednote) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyGenerationContext](generation.md#melodygenerationcontext) | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 |
| [MelodyGenerationRequest](generation.md#melodygenerationrequest) | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 |
| [MelodyProvider](generation.md#melodyprovider) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MelodyProviderResult](generation.md#melodyproviderresult) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [migrate_core_with_supplied_resources](migrate.md#migrate_core_with_supplied_resources) | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 |
| [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [MigratedGenerationContext](migrate.md#migratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [MigratedGenerationRequest](migrate.md#migratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [MigratedReproducibilitySubject](migrate.md#migratedreproducibilitysubject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [MusicalSnapshotProjection](generation.md#musicalsnapshotprojection) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [MusicXmlInitialTempoPreview](migrate.md#musicxmlinitialtempopreview) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [MusicXmlOstfpRepeatPreview](migrate.md#musicxmlostfprepeatpreview) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [MusicXmlRepeatPreview](migrate.md#musicxmlrepeatpreview) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 |
| [NativeCoreMigration](migrate.md#nativecoremigration) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [NativeHistoryEntry](score.md#nativehistoryentry) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [NativeHistoryValidation](score.md#nativehistoryvalidation) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [NativeOstfpMigration](migrate.md#nativeostfpmigration) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [NativeOstfpMigrationPlan](migrate.md#nativeostfpmigrationplan) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [negotiate_draft_tool](tools.md#negotiate_draft_tool) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [open_project](archive.md#open_project) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpAudioCropCheck](archive.md#ostfpaudiocropcheck) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioSelectionDiagnostic](archive.md#ostfpaudioselectiondiagnostic) | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 |
| [OstfpAudioTakeGroupValidation](archive.md#ostfpaudiotakegroupvalidation) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [OstfpAudioVisitGroup](archive.md#ostfpaudiovisitgroup) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitInspection](archive.md#ostfpaudiovisitinspection) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSegment](archive.md#ostfpaudiovisitsegment) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAudioVisitSlice](archive.md#ostfpaudiovisitslice) | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 |
| [OstfpAutomationValue](archive.md#ostfpautomationvalue) | 显示播放光标位置应使用的参数值。 | 将控制轨、控制目标、值的来源及求值结果对应起来。 |
| [OstfpCoreResourceStructureDiagnostic](archive.md#ostfpcoreresourcestructurediagnostic) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpCoreResourceStructureInspection](archive.md#ostfpcoreresourcestructureinspection) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [OstfpDocumentBytes](archive.md#ostfpdocumentbytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [OstfpFitAudioRegionFrame](archive.md#ostfpfitaudioregionframe) | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 |
| [OstfpFitPhase](archive.md#ostfpfitphase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpFixedVisitEvents](archive.md#ostfpfixedvisitevents) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitGate](archive.md#ostfpfixedvisitgate) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFixedVisitMidiEvent](archive.md#ostfpfixedvisitmidievent) | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 |
| [OstfpFrameFraction](archive.md#ostfpframefraction) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpGenerationReissuePlan](migrate.md#ostfpgenerationreissueplan) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [OstfpInspection](archive.md#ostfpinspection) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [OstfpInterchangeOriginal](archive.md#ostfpinterchangeoriginal) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [OstfpLimits](archive.md#ostfplimits) | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 |
| [OstfpLiveAudioInspection](archive.md#ostfpliveaudioinspection) | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 |
| [OstfpManifestAssetStructureInspection](archive.md#ostfpmanifestassetstructureinspection) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [OstfpManifestStructureInspection](archive.md#ostfpmanifeststructureinspection) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [OstfpMidiEntryOrder](archive.md#ostfpmidientryorder) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryProgram](archive.md#ostfpmidientryprogram) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryState](archive.md#ostfpmidientrystate) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMidiEntryWarning](archive.md#ostfpmidientrywarning) | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 |
| [OstfpMigrationEvidence](migrate.md#ostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceBinding](migrate.md#ostfpmigrationevidencebinding) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceExtraction](migrate.md#ostfpmigrationevidenceextraction) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceResource](migrate.md#ostfpmigrationevidenceresource) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationSource](archive.md#ostfpmigrationsource) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [OstfpNativeAudioRegionPlacement](archive.md#ostfpnativeaudioregionplacement) | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 |
| [OstfpNativePhase](archive.md#ostfpnativephase) | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 |
| [OstfpNativeSidechainBindingStatus](archive.md#ostfpnativesidechainbindingstatus) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeSidechainPort](archive.md#ostfpnativesidechainport) | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 |
| [OstfpNativeStateInspection](archive.md#ostfpnativestateinspection) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlanSourceTick](archive.md#ostfpplansourcetick) | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 |
| [OstfpPlaybackAtInspection](archive.md#ostfpplaybackatinspection) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackAtRegion](archive.md#ostfpplaybackatregion) | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 |
| [OstfpPlaybackDeviceState](archive.md#ostfpplaybackdevicestate) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpPlaybackInspection](archive.md#ostfpplaybackinspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackNativeState](archive.md#ostfpplaybacknativestate) | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 |
| [OstfpPlaybackRegionInspection](archive.md#ostfpplaybackregioninspection) | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 |
| [OstfpPlaybackRouteAt](archive.md#ostfpplaybackrouteat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPlaybackRoutingAt](archive.md#ostfpplaybackroutingat) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpPortableDeviceInspection](archive.md#ostfpportabledeviceinspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPortableRoutingInspection](archive.md#ostfpportableroutinginspection) | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 |
| [OstfpPrefixInspection](archive.md#ostfpprefixinspection) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [OstfpProductionDeviceSlot](archive.md#ostfpproductiondeviceslot) | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 |
| [OstfpProductionHostExtension](archive.md#ostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [OstfpProductionRoute](archive.md#ostfpproductionroute) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingInspection](archive.md#ostfpproductionroutinginspection) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionRoutingIssue](archive.md#ostfpproductionroutingissue) | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 |
| [OstfpProductionSidechain](archive.md#ostfpproductionsidechain) | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 |
| [OstfpRenderAlternativeInspection](archive.md#ostfprenderalternativeinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpResourceMetadataIssue](archive.md#ostfpresourcemetadataissue) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpResourceStructureInspection](archive.md#ostfpresourcestructureinspection) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [OstfpResourceUseInspection](archive.md#ostfpresourceuseinspection) | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 |
| [OstfpScoreSubtitleEditPreview](archive.md#ostfpscoresubtitleeditpreview) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [OstfpScoreSubtitlePresenceEditPreview](archive.md#ostfpscoresubtitlepresenceeditpreview) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [OstfpScoreTitleEditPreview](archive.md#ostfpscoretitleeditpreview) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpScoreTitleImpact](archive.md#ostfpscoretitleimpact) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [OstfpSidechainInspection](archive.md#ostfpsidechaininspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpSoloInspection](archive.md#ostfpsoloinspection) | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 |
| [OstfpStoredRenderersInspection](archive.md#ostfpstoredrenderersinspection) | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 |
| [OstfpValidationReport](archive.md#ostfpvalidationreport) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [OstfpVelocityEditReview](archive.md#ostfpvelocityeditreview) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVelocityEditScope](archive.md#ostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [OstfpVisitPlaybackInspection](archive.md#ostfpvisitplaybackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [OstfpVisitScoreTrackInspection](archive.md#ostfpvisitscoretrackinspection) | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 |
| [package_score](archive.md#package_score) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [parse_draft_note_splits](tools.md#parse_draft_note_splits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parse_draft_scale_additions](tools.md#parse_draft_scale_additions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parse_draft_tool_description](tools.md#parse_draft_tool_description) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [PCM_WAVE_S16LE_DECODER](evidence.md#pcm_wave_s16le_decoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [PCM_WAVE_S24LE_DECODER](evidence.md#pcm_wave_s24le_decoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 |
| [PhraseCandidate](generation.md#phrasecandidate) | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 |
| [PhraseCoreOutput](generation.md#phrasecoreoutput) | 检查原始数据和合并编辑后的 Core | 获取待保存的 Core、原始输入、检查结果和已核对的乐句。 |
| [PhraseGenerationRequest](generation.md#phrasegenerationrequest) | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 |
| [PhraseProviders](generation.md#phraseproviders) | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 |
| [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [plan_transport_block](score.md#plan_transport_block) | ▁我要指定回放块的读取部分,包括站点,搜索和回放. | ▁它不依赖于音频设备,你可以得到回放部分和以下位置. |
| [preflight_edition_ostfp](archive.md#preflight_edition_ostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [preflight_portable_dsp_serial](audio.md#preflight_portable_dsp_serial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [preview_core_subtitle_addition](score.md#preview_core_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_core_subtitle_edit](score.md#preview_core_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_core_subtitle_removal](score.md#preview_core_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_core_title_edit](score.md#preview_core_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [preview_ostfp_score_subtitle_addition](archive.md#preview_ostfp_score_subtitle_addition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [preview_ostfp_score_subtitle_edit](archive.md#preview_ostfp_score_subtitle_edit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [preview_ostfp_score_subtitle_removal](archive.md#preview_ostfp_score_subtitle_removal) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [preview_ostfp_score_title_edit](archive.md#preview_ostfp_score_title_edit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [ProductionWaveEvidenceReview](archive.md#productionwaveevidencereview) | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 |
| [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [project_core_to_lite](migrate.md#project_core_to_lite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [project_draft_session_lifecycle_to_baseline](sessions.md#project_draft_session_lifecycle_to_baseline) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [project_ostfp_to_score](migrate.md#project_ostfp_to_score) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [ProjectSyncClient](tools.md#projectsyncclient) | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 |
| [ProjectSyncHost](tools.md#projectsynchost) | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 |
| [ProjectSyncSnapshot](tools.md#projectsyncsnapshot) | 希望在外界的 Harmony 等,以相同的修改重新阅读。 | 接收订阅ID和修改相关的阅读专用视图。 |
| [ProjectTransferInventory](exchange.md#projecttransferinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [read_baseline_session_history](sessions.md#read_baseline_session_history) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [read_blob_range](exchange.md#read_blob_range) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [read_core_lyric_window](score.md#read_core_lyric_window) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [read_core_midi_event_window](score.md#read_core_midi_event_window) | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 |
| [read_core_note_window](score.md#read_core_note_window) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [read_core_phoneme_window](score.md#read_core_phoneme_window) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [read_core_source_frame_positions](archive.md#read_core_source_frame_positions) | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 |
| [read_core_source_tick_positions](archive.md#read_core_source_tick_positions) | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 |
| [read_core_tempo_meter_map](score.md#read_core_tempo_meter_map) | ▁我想在歌曲的中间 展示DAW的时间和刺激标记 | ▁您可以获得所有核心节奏点并使用原始源滴答来刺激点. |
| [read_core_visit_note_window](score.md#read_core_visit_note_window) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [read_draft_adoption](generation.md#read_draft_adoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [read_draft_scale_context](tools.md#read_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [read_generation_provider_submission](generation.md#read_generation_provider_submission) | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 |
| [read_lite_note_window](migrate.md#read_lite_note_window) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [read_notation_multi_measure_rests](score.md#read_notation_multi_measure_rests) | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 |
| [read_ostfp_document_bytes](archive.md#read_ostfp_document_bytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [recompute_implementation_observation_equality](evidence.md#recompute_implementation_observation_equality) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [recompute_implementation_observation_pcm](evidence.md#recompute_implementation_observation_pcm) | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 |
| [recompute_packaged_observation](evidence.md#recompute_packaged_observation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [reconstruct_efficient_blob_recipe](exchange.md#reconstruct_efficient_blob_recipe) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [record_packaged_equality_observation](evidence.md#record_packaged_equality_observation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [remove_candidate_production_host_extension](archive.md#remove_candidate_production_host_extension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [remove_core_subtitle](score.md#remove_core_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [remove_ostfp_device_automation_point](archive.md#remove_ostfp_device_automation_point) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [remove_ostfp_score_subtitle](archive.md#remove_ostfp_score_subtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [render_portable_dsp_serial](audio.md#render_portable_dsp_serial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [replace_candidate_core_title](score.md#replace_candidate_core_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_candidate_package_title_and_reissue_evidence](archive.md#replace_candidate_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_candidate_production_host_extension](archive.md#replace_candidate_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replace_candidate_score_title](archive.md#replace_candidate_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_core_subtitle](score.md#replace_core_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_core_title](score.md#replace_core_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_draft_package_title_and_reissue_evidence](archive.md#replace_draft_package_title_and_reissue_evidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replace_draft_score_title_and_reissue_evidence](archive.md#replace_draft_score_title_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replace_minimal_ostfp_score_title](archive.md#replace_minimal_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_device_automation_point](archive.md#replace_ostfp_device_automation_point) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replace_ostfp_plugin_state](archive.md#replace_ostfp_plugin_state) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replace_ostfp_score_subtitle](archive.md#replace_ostfp_score_subtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replace_ostfp_score_title](archive.md#replace_ostfp_score_title) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replace_ostfp_sidechain_gain](archive.md#replace_ostfp_sidechain_gain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [resolve_draft_core_comp_output_notes](tools.md#resolve_draft_core_comp_output_notes) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [resolve_draft_core_velocity_comp_spans](tools.md#resolve_draft_core_velocity_comp_spans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolve_draft_velocity_comp_spans](tools.md#resolve_draft_velocity_comp_spans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolve_draft_velocity_owner_notes](tools.md#resolve_draft_velocity_owner_notes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolve_draft_velocity_owner_spans](tools.md#resolve_draft_velocity_owner_spans) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolve_draft_velocity_scope](tools.md#resolve_draft_velocity_scope) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolve_draft_velocity_target_range](tools.md#resolve_draft_velocity_target_range) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 |
| [respond_generation_provider_job](generation.md#respond_generation_provider_job) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restore_draft_migration_source](migrate.md#restore_draft_migration_source) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk) | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 |
| [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [RestoredDraftMigrationSource](migrate.md#restoreddraftmigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [RhythmCandidate](generation.md#rhythmcandidate) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmCoreOutput](generation.md#rhythmcoreoutput) | 查看鼓点变更前后与候选核对结果 | 获取原始输入、修改后的 Core、检查结果和已核对候选。 |
| [RhythmGeneratedNote](generation.md#rhythmgeneratednote) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmGenerationContext](generation.md#rhythmgenerationcontext) | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 |
| [RhythmGenerationRequest](generation.md#rhythmgenerationrequest) | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 |
| [RhythmHit](generation.md#rhythmhit) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProvider](generation.md#rhythmprovider) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProviderResult](generation.md#rhythmproviderresult) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [sample_expression_source_lane](audio.md#sample_expression_source_lane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [ScoreProjection](migrate.md#scoreprojection) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [SDK_VERSION](bytes.md#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](bytes.md#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [select_offer](evidence.md#select_offer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [set_candidate_core_subtitle](score.md#set_candidate_core_subtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [set_candidate_score_subtitle](archive.md#set_candidate_score_subtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [set_draft_score_subtitle_and_reissue_evidence](archive.md#set_draft_score_subtitle_and_reissue_evidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [stage_core_midi_event_values](score.md#stage_core_midi_event_values) | ▁我想在不显示屏幕的情况下编辑选定的 MIDI 事件值 |▁在已审查的核心分数中分阶段选定 MIDI 值 。|
| [stage_core_note_edits](score.md#stage_core_note_edits) | ▁我要移动,拉伸, 并删除上面的音符▁在同一个剪辑。 | 原作的识别和选取可以确认,并可获得被保存的候选人. |
| [stage_core_note_placements](score.md#stage_core_note_placements) | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 |
| [stage_draft_note_splits](tools.md#stage_draft_note_splits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stage_draft_scale_additions](tools.md#stage_draft_scale_additions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [stage_draft_track_freeze](archive.md#stage_draft_track_freeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stage_draft_track_rerender](archive.md#stage_draft_track_rerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stage_draft_track_unfreeze](archive.md#stage_draft_track_unfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stage_draft_track_unfreeze_all](archive.md#stage_draft_track_unfreeze_all) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 |
| [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat) | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 |
| [stage_notation_beams](score.md#stage_notation_beams) | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 |
| [stage_notation_courtesy_accidentals](score.md#stage_notation_courtesy_accidentals) | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 |
| [stage_notation_ending](score.md#stage_notation_ending) | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 |
| [stage_notation_grace_notes](score.md#stage_notation_grace_notes) | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 |
| [stage_notation_jump](score.md#stage_notation_jump) | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 |
| [stage_notation_marks](score.md#stage_notation_marks) | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 |
| [stage_notation_melody](score.md#stage_notation_melody) | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 |
| [stage_notation_multi_measure_rests](score.md#stage_notation_multi_measure_rests) | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 |
| [stage_notation_phrasing](score.md#stage_notation_phrasing) | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 |
| [stage_notation_repeats](score.md#stage_notation_repeats) | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 |
| [stage_notation_rests](score.md#stage_notation_rests) | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 |
| [stage_notation_spelling](score.md#stage_notation_spelling) | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 |
| [stage_notation_splits](score.md#stage_notation_splits) | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 |
| [stage_notation_transposition](score.md#stage_notation_transposition) | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 |
| [stage_ostfp_audio_visit_comp_selection](archive.md#stage_ostfp_audio_visit_comp_selection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stage_ostfp_native_audio_region_crop](archive.md#stage_ostfp_native_audio_region_crop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stage_ostfp_native_audio_region_move](archive.md#stage_ostfp_native_audio_region_move) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [stage_piano_score](score.md#stage_piano_score) | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 |
| [ToolAgreement](tools.md#toolagreement) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolCapabilities](tools.md#toolcapabilities) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolOperation](tools.md#tooloperation) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolProposalRequest](tools.md#toolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [transfer_reviewed_production_host_extension](archive.md#transfer_reviewed_production_host_extension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [TransportBlock](score.md#transportblock) | ▁我想得到回放的处理结果 | ▁您可以检查读取区和无声帧的数量,以及下面的回放状态. |
| [UnboundOstfpResource](archive.md#unboundostfpresource) | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 |
| [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validate_candidate_audio_model](archive.md#validate_candidate_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_candidate_audio_take_groups](archive.md#validate_candidate_audio_take_groups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validate_candidate_core_take_groups](score.md#validate_candidate_core_take_groups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validate_core_interchange](score.md#validate_core_interchange) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [validate_core_resource_structure](score.md#validate_core_resource_structure) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [validate_core_song_references](score.md#validate_core_song_references) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [validate_core_special_track_references](score.md#validate_core_special_track_references) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [validate_core_take_groups](score.md#validate_core_take_groups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validate_core_vocal_references](score.md#validate_core_vocal_references) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [validate_draft_audio_model](archive.md#validate_draft_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [validate_edition_ostfp](archive.md#validate_edition_ostfp) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [validate_generation_candidate](generation.md#validate_generation_candidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [validate_native_ostfp_history](score.md#validate_native_ostfp_history) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [validate_ostfp](archive.md#validate_ostfp) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [validate_ostfp_audio_model](archive.md#validate_ostfp_audio_model) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validate_ostfp_audio_take_groups](archive.md#validate_ostfp_audio_take_groups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validate_ostfp_core_resource_structure](archive.md#validate_ostfp_core_resource_structure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [validate_ostfp_manifest_asset_structure](archive.md#validate_ostfp_manifest_asset_structure) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [validate_ostfp_manifest_structure](archive.md#validate_ostfp_manifest_structure) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [validate_ostfp_resource_structure](archive.md#validate_ostfp_resource_structure) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [validate_reproducibility_graph](evidence.md#validate_reproducibility_graph) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [verify_baseline_session_state_history](sessions.md#verify_baseline_session_state_history) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_draft_dsp_fallback_replacement](audio.md#verify_draft_dsp_fallback_replacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [verify_draft_evidence](evidence.md#verify_draft_evidence) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [verify_draft_generation_package_scope](generation.md#verify_draft_generation_package_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verify_draft_generation_request](generation.md#verify_draft_generation_request) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [verify_draft_render_replacement_package_scope](generation.md#verify_draft_render_replacement_package_scope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_draft_session_lifecycle](sessions.md#verify_draft_session_lifecycle) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |
| [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [verify_generation_request_member](generation.md#verify_generation_request_member) | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 |
| [verify_implementation_observation_bindings](evidence.md#verify_implementation_observation_bindings) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [verify_packaged_pcm_audit](evidence.md#verify_packaged_pcm_audit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_packaged_pcm_audit_origins](evidence.md#verify_packaged_pcm_audit_origins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verify_pcm_audit_record](evidence.md#verify_pcm_audit_record) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [verify_pcm_audit_scope](evidence.md#verify_pcm_audit_scope) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [write_candidate_audio_comp_selection](archive.md#write_candidate_audio_comp_selection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_draft_core_note_splits](tools.md#write_draft_core_note_splits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [write_draft_core_scale_additions](tools.md#write_draft_core_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [write_ostfp_audio_comp_selection](archive.md#write_ostfp_audio_comp_selection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_ostfp_note_splits](archive.md#write_ostfp_note_splits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [write_ostfp_scale_additions](archive.md#write_ostfp_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
