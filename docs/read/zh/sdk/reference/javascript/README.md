# JavaScript API

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/README.md)



[所有 SDK 编程语言](../../../../../../sdk/reference/README.zh.md)

ES modules · Node.js 22+. 此列表包含在运行时可进口的名称。类型信息可在相应的TypeScript页面上查看。

[OSTF 全景图](../../../../../OVERVIEW.zh.md) · [按规范领域查找](#by-area) · [A–Z](#公開名一覧--az)

<a id="譜面の選択範囲を読む--read-a-score-selection"></a>
## 阅读评分选择

~~~js
import { readFile } from "node:fs/promises";
import { readCoreNoteWindow } from "ostf-sdk-development";
const score = await readFile("examples/sdk/core-note-window/selection.ostf");
const notes = readCoreNoteWindow(score, 360, 600, 65536, 2000);
console.log(notes.map(n => n.id)); // ["second-out-note", "pickup", "hit"]
~~~

从里波迪特里的路线运行。SDK 返回的开始和结束是原始笔记的位置。[区域搜索](score.md#readcorenotewindow) · [入口 score](../../../../../../examples/sdk/core-note-window/selection.ostf)

<a id="目的から探す--by-task"></a>
## 按用途查找

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [readCorePhonemeWindow](score.md#readcorephonemewindow) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [readCoreLyricWindow](score.md#readcorelyricwindow) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [readCoreNoteWindow](score.md#readcorenotewindow) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [readLiteNoteWindow](migrate.md#readlitenotewindow) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [renderPortableDspSerial](audio.md#renderportabledspserial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [expandLite](migrate.md#expandlite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [openProject](archive.md#openproject) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [generateHarmony](generation.md#generateharmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |

<a id="分野別の全項目--all-entries-by-topic"></a>
### 按主题列出所有条目

| 主题 | API |
|---|---|
| [发现工具并提出编辑建议](tools.md) | 35 |
| [交换更改并保存事务](exchange.md) | 30 |
| [检查与恢复会话](sessions.md) | 13 |
| [跟踪生成输入、候选与采用](generation.md) | 60 |
| [解释演奏表情与处理音频](audio.md) | 5 |
| [检查能力与可复现性](evidence.md) | 21 |
| [读取 Lite 并转换格式](migrate.md) | 57 |
| [打开工程并解析资源](archive.md) | 81 |
| [读取乐谱、音符、时间与编辑历史](score.md) | 48 |
| [保留原始字节并查看诊断](bytes.md) | 4 |


<a id="by-area"></a>
## 按领域

您可以在 API 处理的文件和相互操作合同中查找。各个主题,如转换等,各个主题都将被列入。

### Lite

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#lite)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [collapseToLite](migrate.md#collapsetolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convertCoreToLite](migrate.md#convertcoretolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convertLiteToCore](migrate.md#convertlitetocore) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convertOstfpToLite](migrate.md#convertostfptolite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [expandLite](migrate.md#expandlite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expandLiteBytes](migrate.md#expandlitebytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [LiteCollapseError](migrate.md#litecollapseerror) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [projectCoreToLite](migrate.md#projectcoretolite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [projectOstfpToLite](migrate.md#projectostfptolite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [readLiteNoteWindow](migrate.md#readlitenotewindow) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |

### Core

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#core)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [addCoreSubtitle](score.md#addcoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [collapseToLite](migrate.md#collapsetolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convertCoreToLite](migrate.md#convertcoretolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convertLiteToCore](migrate.md#convertlitetocore) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [encodeDraftScaleContext](tools.md#encodedraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [expandLite](migrate.md#expandlite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expandLiteBytes](migrate.md#expandlitebytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [exportNotationMultiMeasureRests](score.md#exportnotationmultimeasurerests) | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 |
| [generateBass](generation.md#generatebass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generateHarmony](generation.md#generateharmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generateMelody](generation.md#generatemelody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generatePhrase](generation.md#generatephrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generateRhythm](generation.md#generaterhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [inspectCore](score.md#inspectcore) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 |
| [inspectNativeCoreDraft](score.md#inspectnativecoredraft) | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [materializeBassCandidate](generation.md#materializebasscandidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materializeMelodyCandidate](generation.md#materializemelodycandidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [materializePhraseCandidate](generation.md#materializephrasecandidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materializeRhythmCandidate](generation.md#materializerhythmcandidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 |
| [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 |
| [openProject](archive.md#openproject) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [packageScore](archive.md#packagescore) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [parseDraftNoteSplits](tools.md#parsedraftnotesplits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewCoreTitleEdit](score.md#previewcoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [projectCoreToLite](migrate.md#projectcoretolite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [projectOstfpToLite](migrate.md#projectostfptolite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [projectOstfpToScore](migrate.md#projectostfptoscore) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [readCoreLyricWindow](score.md#readcorelyricwindow) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [readCoreMidiEventWindow](score.md#readcoremidieventwindow) | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 |
| [readCoreNoteWindow](score.md#readcorenotewindow) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [readCorePhonemeWindow](score.md#readcorephonemewindow) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [readCoreSourceFramePositions](archive.md#readcoresourceframepositions) | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 |
| [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions) | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 |
| [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [readDraftScaleContext](tools.md#readdraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [readNotationMultiMeasureRests](score.md#readnotationmultimeasurerests) | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 |
| [removeCoreSubtitle](score.md#removecoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceCoreSubtitle](score.md#replacecoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceCoreTitle](score.md#replacecoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [stageCoreNotePlacements](score.md#stagecorenoteplacements) | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 |
| [stageDraftNoteSplits](tools.md#stagedraftnotesplits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo) | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 |
| [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat) | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 |
| [stageNotationBeams](score.md#stagenotationbeams) | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 |
| [stageNotationCourtesyAccidentals](score.md#stagenotationcourtesyaccidentals) | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 |
| [stageNotationEnding](score.md#stagenotationending) | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 |
| [stageNotationGraceNotes](score.md#stagenotationgracenotes) | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 |
| [stageNotationJump](score.md#stagenotationjump) | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 |
| [stageNotationMarks](score.md#stagenotationmarks) | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 |
| [stageNotationMelody](score.md#stagenotationmelody) | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 |
| [stageNotationMultiMeasureRests](score.md#stagenotationmultimeasurerests) | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 |
| [stageNotationPhrasing](score.md#stagenotationphrasing) | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 |
| [stageNotationRepeats](score.md#stagenotationrepeats) | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 |
| [stageNotationRests](score.md#stagenotationrests) | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 |
| [stageNotationSpelling](score.md#stagenotationspelling) | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 |
| [stageNotationSplits](score.md#stagenotationsplits) | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 |
| [stageNotationTransposition](score.md#stagenotationtransposition) | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 |
| [stagePianoScore](score.md#stagepianoscore) | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 |
| [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validateCoreInterchange](score.md#validatecoreinterchange) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [validateCoreResourceStructure](score.md#validatecoreresourcestructure) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [validateCoreSongReferences](score.md#validatecoresongreferences) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [validateCoreTakeGroups](score.md#validatecoretakegroups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validateCoreVocalReferences](score.md#validatecorevocalreferences) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

### OSTFP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#project)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [bindOstfpProductionWave](archive.md#bindostfpproductionwave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [convertOstfpToLite](migrate.md#convertostfptolite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 |
| [insertOstfpDeviceAutomationPoint](archive.md#insertostfpdeviceautomationpoint) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspectBoundInventory](exchange.md#inspectboundinventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspectEditionOstfp](archive.md#inspecteditionostfp) | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 |
| [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspectOstfp](archive.md#inspectostfp) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 |
| [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 |
| [makeFullProjectInventory](exchange.md#makefullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [openProject](archive.md#openproject) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [packageScore](archive.md#packagescore) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [preflightEditionOstfp](archive.md#preflighteditionostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [projectOstfpToLite](migrate.md#projectostfptolite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [projectOstfpToScore](migrate.md#projectostfptoscore) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [recomputePackagedObservation](evidence.md#recomputepackagedobservation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [removeOstfpDeviceAutomationPoint](archive.md#removeostfpdeviceautomationpoint) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpDeviceAutomationPoint](archive.md#replaceostfpdeviceautomationpoint) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replaceOstfpPluginState](archive.md#replaceostfppluginstate) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpSidechainGain](archive.md#replaceostfpsidechaingain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stageDraftTrackRerender](archive.md#stagedrafttrackrerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [validateEditionOstfp](archive.md#validateeditionostfp) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [validateNativeOstfpHistory](score.md#validatenativeostfphistory) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [validateOstfp](archive.md#validateostfp) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

### Production

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#production)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [bindOstfpProductionWave](archive.md#bindostfpproductionwave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [insertOstfpDeviceAutomationPoint](archive.md#insertostfpdeviceautomationpoint) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [removeOstfpDeviceAutomationPoint](archive.md#removeostfpdeviceautomationpoint) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replaceOstfpDeviceAutomationPoint](archive.md#replaceostfpdeviceautomationpoint) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replaceOstfpPluginState](archive.md#replaceostfppluginstate) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replaceOstfpSidechainGain](archive.md#replaceostfpsidechaingain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stageDraftTrackRerender](archive.md#stagedrafttrackrerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validateDraftAudioModel](archive.md#validatedraftaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |

<a id="expression--dsp"></a>
### 表达和DSP

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sound)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [preflightPortableDspSerial](audio.md#preflightportabledspserial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [renderPortableDspSerial](audio.md#renderportabledspserial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |

<a id="distributed-session"></a>
### 分布式会议

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#session)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |

<a id="efficient-exchange"></a>
### 有效交换

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#exchange)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [assembleEfficientBlob](exchange.md#assembleefficientblob) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientCommitHost](exchange.md#efficientcommithost) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [inspectBoundInventory](exchange.md#inspectboundinventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 |
| [inspectEfficientProposal](exchange.md#inspectefficientproposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [makeEfficientProposal](exchange.md#makeefficientproposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [makeFullProjectInventory](exchange.md#makefullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [readBlobRange](exchange.md#readblobrange) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [resolveEfficientFragment](exchange.md#resolveefficientfragment) | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 |
| [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 |
| [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |

### Generation

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#generation)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [AiConnectionManager](generation.md#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [correlateGenerationCandidate](generation.md#correlategenerationcandidate) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [correlateGenerationOffer](generation.md#correlategenerationoffer) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 |
| [generateBass](generation.md#generatebass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generateHarmony](generation.md#generateharmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generateMelody](generation.md#generatemelody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generatePhrase](generation.md#generatephrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generateRhythm](generation.md#generaterhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [initializeDraftAdoption](generation.md#initializedraftadoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [inspectGenerationJobState](generation.md#inspectgenerationjobstate) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [materializeBassCandidate](generation.md#materializebasscandidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materializeMelodyCandidate](generation.md#materializemelodycandidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [materializePhraseCandidate](generation.md#materializephrasecandidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materializeRhythmCandidate](generation.md#materializerhythmcandidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [readDraftAdoption](generation.md#readdraftadoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [readGenerationProviderSubmission](generation.md#readgenerationprovidersubmission) | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 |
| [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validateGenerationCandidate](generation.md#validategenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 |

<a id="ostf-tools"></a>
### OSTF 工具

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#tools)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftVelocityHost](tools.md#draftvelocityhost) | 在宿主中管理力度编辑的预览、提交与撤销。 | 让提案绑定到相应项目及修订号，覆盖从选择到撤销的流程。 |
| [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [encodeDraftScaleContext](tools.md#encodedraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [negotiateDraftTool](tools.md#negotiatedrafttool) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [parseDraftNoteSplits](tools.md#parsedraftnotesplits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parseDraftToolDescription](tools.md#parsedrafttooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [ProjectSyncClient](tools.md#projectsyncclient) | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 |
| [ProjectSyncHost](tools.md#projectsynchost) | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 |
| [readDraftScaleContext](tools.md#readdraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [stageDraftNoteSplits](tools.md#stagedraftnotesplits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |

<a id="daw-extensions"></a>
### DAW 扩展

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#daw-extensions)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [AiConnectionManager](generation.md#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [ExternalOstfSession](sessions.md#externalostfsession) | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 |

<a id="profiles--evidence"></a>
### 能力声明与验证记录

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#assurance)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [authorDraftEvidence](evidence.md#authordraftevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [checkImplementationOffer](evidence.md#checkimplementationoffer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [describeCapabilities](evidence.md#describecapabilities) | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 |
| [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [inspectImplementationProfile](evidence.md#inspectimplementationprofile) | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 |
| [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 |
| [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 |
| [recomputePackagedObservation](evidence.md#recomputepackagedobservation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [selectOffer](evidence.md#selectoffer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [verifyDraftEvidence](evidence.md#verifydraftevidence) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [verifyPcmAuditScope](evidence.md#verifypcmauditscope) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |

<a id="sdk-utilities"></a>
### SDK 通用功能

[查看该领域在全景图中的位置](../../../../../OVERVIEW.zh.md#sdk)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [identifyBytes](bytes.md#identifybytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [SDK_VERSION](bytes.md#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](bytes.md#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |

<a id="公開名一覧--az"></a>
## 公开名称索引

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [addCandidateProductionHostExtension](archive.md#addcandidateproductionhostextension) | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 |
| [addCoreSubtitle](score.md#addcoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [addOstfpScoreSubtitle](archive.md#addostfpscoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [advanceEfficientProposalStatus](exchange.md#advanceefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [AiConnectionManager](generation.md#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [appendCandidateHistorySnapshot](migrate.md#appendcandidatehistorysnapshot) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [appendCandidateHistorySnapshotAndReissueEvidence](archive.md#appendcandidatehistorysnapshotandreissueevidence) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [assembleEfficientBlob](exchange.md#assembleefficientblob) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [assessOstfpNativeRestore](archive.md#assessostfpnativerestore) | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 |
| [attachBaselineGenerationContext](generation.md#attachbaselinegenerationcontext) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [attachDraftPackageEvidence](archive.md#attachdraftpackageevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [attachDraftSessionSnapshot](sessions.md#attachdraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [AudioModelPlaybackError](archive.md#audiomodelplaybackerror) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [authorBaselineGenerationContext](generation.md#authorbaselinegenerationcontext) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [authorDraftEvidence](evidence.md#authordraftevidence) | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 |
| [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [authorMigratedGenerationContext](migrate.md#authormigratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [authorMigratedReproducibilitySubject](migrate.md#authormigratedreproducibilitysubject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [bindOstfpProductionWave](archive.md#bindostfpproductionwave) | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 |
| [ByteSequence](bytes.md#bytesequence) | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 |
| [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [checkEfficientProposalResources](exchange.md#checkefficientproposalresources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [checkImplementationOffer](evidence.md#checkimplementationoffer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [clearOstfpAudioVisitCompSelection](archive.md#clearostfpaudiovisitcompselection) | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 |
| [collapseToLite](migrate.md#collapsetolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [commitGenerationProviderJobState](generation.md#commitgenerationproviderjobstate) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [commitGenerationProviderSubmit](generation.md#commitgenerationprovidersubmit) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [compareCandidateFrameDurationLimit](generation.md#comparecandidateframedurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compareCandidateSourceDurationLimit](generation.md#comparecandidatesourcedurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compareDraftVisitDurationLimit](generation.md#comparedraftvisitdurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [convertCoreToLite](migrate.md#convertcoretolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convertLiteToCore](migrate.md#convertlitetocore) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convertOstfpToLite](migrate.md#convertostfptolite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [correlateGenerationCandidate](generation.md#correlategenerationcandidate) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [correlateGenerationOffer](generation.md#correlategenerationoffer) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [createGenerationExchangeAiAdapter](generation.md#creategenerationexchangeaiadapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [describeCapabilities](evidence.md#describecapabilities) | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 |
| [DraftCandidateReportReissueError](generation.md#draftcandidatereportreissueerror) | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 |
| [DraftOstfpScaleHost](tools.md#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftVelocityHost](tools.md#draftvelocityhost) | 在宿主中管理力度编辑的预览、提交与撤销。 | 让提案绑定到相应项目及修订号，覆盖从选择到撤销的流程。 |
| [draftVst3ToolDiscoveryId](tools.md#draftvst3tooldiscoveryid) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [EfficientCommitHost](exchange.md#efficientcommithost) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [EfficientTransactionStore](exchange.md#efficienttransactionstore) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [encodeDraftScaleContext](tools.md#encodedraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [evaluateDraftCoreTimeMap](score.md#evaluatedraftcoretimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluateDraftOstfpTimeMap](score.md#evaluatedraftostfptimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [expandLite](migrate.md#expandlite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expandLiteBytes](migrate.md#expandlitebytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [exportNotationMultiMeasureRests](score.md#exportnotationmultimeasurerests) | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 |
| [ExternalOstfSession](sessions.md#externalostfsession) | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 |
| [extractDraftOstfpBaselineBlockedCompanions](migrate.md#extractdraftostfpbaselineblockedcompanions) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [extractOstfpInterchangeOriginal](archive.md#extractostfpinterchangeoriginal) | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 |
| [extractOstfpMigrationEvidence](migrate.md#extractostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [extractOstfpMigrationReviewCompanions](migrate.md#extractostfpmigrationreviewcompanions) | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 |
| [generateBass](generation.md#generatebass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generateHarmony](generation.md#generateharmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generateMelody](generation.md#generatemelody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generatePhrase](generation.md#generatephrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generateRhythm](generation.md#generaterhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [GenerationSubmissionLedger](generation.md#generationsubmissionledger) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [identifyBytes](bytes.md#identifybytes) | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 |
| [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [initializeDraftAdoption](generation.md#initializedraftadoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [insertOstfpDeviceAutomationPoint](archive.md#insertostfpdeviceautomationpoint) | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 |
| [inspectBaselineSessionStateEvent](sessions.md#inspectbaselinesessionstateevent) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [inspectBoundInventory](exchange.md#inspectboundinventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspectCandidateAudioCompSelection](archive.md#inspectcandidateaudiocompselection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspectCandidateGenerationInput](generation.md#inspectcandidategenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspectCore](score.md#inspectcore) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [inspectCoreMigrationSource](score.md#inspectcoremigrationsource) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspectDraftCandidateRenderDependencies](generation.md#inspectdraftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspectDraftCoreCompNoteLinks](tools.md#inspectdraftcorecompnotelinks) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [inspectDraftHistoryProject](migrate.md#inspectdrafthistoryproject) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [inspectDraftHistorySnapshot](migrate.md#inspectdrafthistorysnapshot) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [inspectDraftOstfpBaselineCompanions](migrate.md#inspectdraftostfpbaselinecompanions) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [inspectDraftOstfpTrackFreezes](archive.md#inspectdraftostfptrackfreezes) | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 |
| [inspectDraftTrackFreezes](archive.md#inspectdrafttrackfreezes) | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 |
| [inspectEditionGenerationContext](generation.md#inspecteditiongenerationcontext) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspectEditionOstfp](archive.md#inspecteditionostfp) | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 |
| [inspectEfficientBlobChunk](exchange.md#inspectefficientblobchunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [inspectEfficientBlobRequest](exchange.md#inspectefficientblobrequest) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [inspectEfficientCommitRequest](exchange.md#inspectefficientcommitrequest) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [inspectEfficientCommitResult](exchange.md#inspectefficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [inspectEfficientFragmentRequest](exchange.md#inspectefficientfragmentrequest) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [inspectEfficientFragmentResponse](exchange.md#inspectefficientfragmentresponse) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [inspectEfficientInventoryResponse](exchange.md#inspectefficientinventoryresponse) | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 |
| [inspectEfficientProposal](exchange.md#inspectefficientproposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [inspectEfficientProposalStatus](exchange.md#inspectefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [inspectEfficientTransactionRequest](exchange.md#inspectefficienttransactionrequest) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [inspectGenerationCancellationReply](generation.md#inspectgenerationcancellationreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspectGenerationCandidateBinding](generation.md#inspectgenerationcandidatebinding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [inspectGenerationCapabilities](generation.md#inspectgenerationcapabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [inspectGenerationClientJob](generation.md#inspectgenerationclientjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [inspectGenerationDiagnostic](generation.md#inspectgenerationdiagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [inspectGenerationJobHistory](generation.md#inspectgenerationjobhistory) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [inspectGenerationJobState](generation.md#inspectgenerationjobstate) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [inspectGenerationStatusReply](generation.md#inspectgenerationstatusreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspectGenerationSubmission](generation.md#inspectgenerationsubmission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspectImplementationProfile](evidence.md#inspectimplementationprofile) | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 |
| [inspectImplementationProfileEvidence](evidence.md#inspectimplementationprofileevidence) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [inspectNativeCoreCandidate](score.md#inspectnativecorecandidate) | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 |
| [inspectNativeCoreDraft](score.md#inspectnativecoredraft) | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 |
| [inspectNativeOstfpCandidate](archive.md#inspectnativeostfpcandidate) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspectNativeOstfpDraft](archive.md#inspectnativeostfpdraft) | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 |
| [inspectOstfp](archive.md#inspectostfp) | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 |
| [inspectOstfpAudioCompSelection](archive.md#inspectostfpaudiocompselection) | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 |
| [inspectOstfpHostInventory](archive.md#inspectostfphostinventory) | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 |
| [inspectOstfpMigrationSource](archive.md#inspectostfpmigrationsource) | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 |
| [inspectOstfpPrefix](archive.md#inspectostfpprefix) | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 |
| [inspectOstfpProductionHostExtension](archive.md#inspectostfpproductionhostextension) | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 |
| [inspectOstfpToolsEditScope](archive.md#inspectostfptoolseditscope) | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 |
| [inspectOstfpVelocityEditScope](archive.md#inspectostfpvelocityeditscope) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [inspectPackagedObservationAvailability](evidence.md#inspectpackagedobservationavailability) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [inspectScorePerformancePlanRoute](sessions.md#inspectscoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [inspectSuppliedCoreResource](score.md#inspectsuppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [inspectSuppliedOstfpExternalAsset](archive.md#inspectsuppliedostfpexternalasset) | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 |
| [interpretExpressionVelocity](audio.md#interpretexpressionvelocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [LiteCollapseError](migrate.md#litecollapseerror) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [makeEfficientBlobChunk](exchange.md#makeefficientblobchunk) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [makeEfficientCommitResult](exchange.md#makeefficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [makeEfficientProposal](exchange.md#makeefficientproposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [makeFullProjectInventory](exchange.md#makefullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [makeMusicalSnapshotInventory](exchange.md#makemusicalsnapshotinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [matchesMigrationHistoryMember](migrate.md#matchesmigrationhistorymember) | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 |
| [materializeBassCandidate](generation.md#materializebasscandidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materializeMelodyCandidate](generation.md#materializemelodycandidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate) | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 |
| [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate) | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 |
| [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 |
| [materializePhraseCandidate](generation.md#materializephrasecandidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materializeRhythmCandidate](generation.md#materializerhythmcandidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [migrateCoreToNativeDraft](migrate.md#migratecoretonativedraft) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [migrateCoreWithSuppliedResources](migrate.md#migratecorewithsuppliedresources) | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 |
| [migrateDraftCoreToCandidate](migrate.md#migratedraftcoretocandidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrateDraftOstfpToCandidate](migrate.md#migratedraftostfptocandidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrateOstfpToNativeDraft](migrate.md#migrateostfptonativedraft) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [MusicXmlTempoError](migrate.md#musicxmltempoerror) | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 |
| [negotiateDraftTool](tools.md#negotiatedrafttool) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [openProject](archive.md#openproject) | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 |
| [OstfpVelocityEditReviewError](archive.md#ostfpvelocityeditreviewerror) | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 |
| [packageScore](archive.md#packagescore) | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 |
| [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [parseDraftNoteSplits](tools.md#parsedraftnotesplits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parseDraftToolDescription](tools.md#parsedrafttooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [PcmComparisonUnavailableError](evidence.md#pcmcomparisonunavailableerror) | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 |
| [pcmWaveS16leDecoder](evidence.md#pcmwaves16ledecoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [pcmWaveS24leDecoder](evidence.md#pcmwaves24ledecoder) | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 |
| [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [planNativeOstfpMigration](migrate.md#plannativeostfpmigration) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [planOstfpGenerationReissue](migrate.md#planostfpgenerationreissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [preflightEditionOstfp](archive.md#preflighteditionostfp) | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 |
| [preflightPortableDspSerial](audio.md#preflightportabledspserial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [previewCoreSubtitleAddition](score.md#previewcoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewCoreSubtitleEdit](score.md#previewcoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewCoreSubtitleRemoval](score.md#previewcoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewCoreTitleEdit](score.md#previewcoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [previewOstfpScoreSubtitleAddition](archive.md#previewostfpscoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewOstfpScoreSubtitleEdit](archive.md#previewostfpscoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewOstfpScoreSubtitleRemoval](archive.md#previewostfpscoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewOstfpScoreTitleEdit](archive.md#previewostfpscoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [projectCandidateCoreToBaseline](migrate.md#projectcandidatecoretobaseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [projectCoreToLite](migrate.md#projectcoretolite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [projectDraftCoreToBaseline](migrate.md#projectdraftcoretobaseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [projectOstfpMusicalSnapshot](generation.md#projectostfpmusicalsnapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [projectOstfpToLite](migrate.md#projectostfptolite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [projectOstfpToScore](migrate.md#projectostfptoscore) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [ProjectSyncClient](tools.md#projectsyncclient) | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 |
| [ProjectSyncHost](tools.md#projectsynchost) | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 |
| [readBaselineSessionHistory](sessions.md#readbaselinesessionhistory) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [readBlobRange](exchange.md#readblobrange) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [readCoreLyricWindow](score.md#readcorelyricwindow) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [readCoreMidiEventWindow](score.md#readcoremidieventwindow) | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 |
| [readCoreNoteWindow](score.md#readcorenotewindow) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [readCorePhonemeWindow](score.md#readcorephonemewindow) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [readCoreSourceFramePositions](archive.md#readcoresourceframepositions) | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 |
| [readCoreSourceTickPositions](archive.md#readcoresourcetickpositions) | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 |
| [readCoreVisitNoteWindow](score.md#readcorevisitnotewindow) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [readDraftAdoption](generation.md#readdraftadoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [readDraftScaleContext](tools.md#readdraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [readGenerationProviderSubmission](generation.md#readgenerationprovidersubmission) | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 |
| [readLiteNoteWindow](migrate.md#readlitenotewindow) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [readNotationMultiMeasureRests](score.md#readnotationmultimeasurerests) | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 |
| [readOstfpDocumentBytes](archive.md#readostfpdocumentbytes) | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 |
| [recomputeImplementationObservationEquality](evidence.md#recomputeimplementationobservationequality) | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 |
| [recomputeImplementationObservationPcm](evidence.md#recomputeimplementationobservationpcm) | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 |
| [recomputePackagedObservation](evidence.md#recomputepackagedobservation) | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 |
| [reconstructEfficientBlobRecipe](exchange.md#reconstructefficientblobrecipe) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [recordPackagedEqualityObservation](evidence.md#recordpackagedequalityobservation) | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 |
| [removeCandidateProductionHostExtension](archive.md#removecandidateproductionhostextension) | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 |
| [removeCoreSubtitle](score.md#removecoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [removeOstfpDeviceAutomationPoint](archive.md#removeostfpdeviceautomationpoint) | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 |
| [removeOstfpScoreSubtitle](archive.md#removeostfpscoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [renderPortableDspSerial](audio.md#renderportabledspserial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [replaceCandidateCoreTitle](score.md#replacecandidatecoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceCandidatePackageTitleAndReissueEvidence](archive.md#replacecandidatepackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceCandidateProductionHostExtension](archive.md#replacecandidateproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [replaceCandidateScoreTitle](archive.md#replacecandidatescoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceCoreSubtitle](score.md#replacecoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceCoreTitle](score.md#replacecoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceDraftPackageTitleAndReissueEvidence](archive.md#replacedraftpackagetitleandreissueevidence) | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 |
| [replaceDraftScoreTitleAndReissueEvidence](archive.md#replacedraftscoretitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [replaceMinimalOstfpScoreTitle](archive.md#replaceminimalostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpDeviceAutomationPoint](archive.md#replaceostfpdeviceautomationpoint) | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 |
| [replaceOstfpPluginState](archive.md#replaceostfppluginstate) | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 |
| [replaceOstfpScoreSubtitle](archive.md#replaceostfpscoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceOstfpScoreTitle](archive.md#replaceostfpscoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceOstfpSidechainGain](archive.md#replaceostfpsidechaingain) | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 |
| [resolveDraftCoreCompOutputNotes](tools.md#resolvedraftcorecompoutputnotes) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolveDraftVelocityTargetRange](tools.md#resolvedraftvelocitytargetrange) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolveEfficientFragment](exchange.md#resolveefficientfragment) | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 |
| [respondGenerationProviderJob](generation.md#respondgenerationproviderjob) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [restoreCandidateHistorySnapshot](migrate.md#restorecandidatehistorysnapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restoreCandidateMigrationSource](migrate.md#restorecandidatemigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restoreDraftHistorySnapshot](migrate.md#restoredrafthistorysnapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restoreDraftMigrationSource](migrate.md#restoredraftmigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restoreEfficientBlobChunk](exchange.md#restoreefficientblobchunk) | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 |
| [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [sampleExpressionSourceLane](audio.md#sampleexpressionsourcelane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [SDK_VERSION](bytes.md#sdk_version) | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 |
| [SdkError](bytes.md#sdkerror) | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 |
| [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [selectOffer](evidence.md#selectoffer) | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 |
| [setCandidateCoreSubtitle](score.md#setcandidatecoresubtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [setCandidateScoreSubtitle](archive.md#setcandidatescoresubtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [setDraftScoreSubtitleAndReissueEvidence](archive.md#setdraftscoresubtitleandreissueevidence) | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 |
| [SqliteEfficientCheckpointStorage](exchange.md#sqliteefficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [stageCoreNotePlacements](score.md#stagecorenoteplacements) | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 |
| [stageDraftNoteSplits](tools.md#stagedraftnotesplits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [stageDraftTrackFreeze](archive.md#stagedrafttrackfreeze) | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 |
| [stageDraftTrackRerender](archive.md#stagedrafttrackrerender) | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 |
| [stageDraftTrackUnfreeze](archive.md#stagedrafttrackunfreeze) | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 |
| [stageDraftTrackUnfreezeAll](archive.md#stagedrafttrackunfreezeall) | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 |
| [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo) | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 |
| [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat) | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 |
| [stageNotationBeams](score.md#stagenotationbeams) | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 |
| [stageNotationCourtesyAccidentals](score.md#stagenotationcourtesyaccidentals) | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 |
| [stageNotationEnding](score.md#stagenotationending) | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 |
| [stageNotationGraceNotes](score.md#stagenotationgracenotes) | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 |
| [stageNotationJump](score.md#stagenotationjump) | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 |
| [stageNotationMarks](score.md#stagenotationmarks) | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 |
| [stageNotationMelody](score.md#stagenotationmelody) | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 |
| [stageNotationMultiMeasureRests](score.md#stagenotationmultimeasurerests) | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 |
| [stageNotationPhrasing](score.md#stagenotationphrasing) | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 |
| [stageNotationRepeats](score.md#stagenotationrepeats) | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 |
| [stageNotationRests](score.md#stagenotationrests) | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 |
| [stageNotationSpelling](score.md#stagenotationspelling) | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 |
| [stageNotationSplits](score.md#stagenotationsplits) | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 |
| [stageNotationTransposition](score.md#stagenotationtransposition) | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 |
| [stageOstfpAudioVisitCompSelection](archive.md#stageostfpaudiovisitcompselection) | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 |
| [stageOstfpNativeAudioRegionCrop](archive.md#stageostfpnativeaudioregioncrop) | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 |
| [stageOstfpNativeAudioRegionMove](archive.md#stageostfpnativeaudioregionmove) | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 |
| [stagePianoScore](score.md#stagepianoscore) | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 |
| [transferReviewedProductionHostExtension](archive.md#transferreviewedproductionhostextension) | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 |
| [validateBaselineActiveGenerationContext](generation.md#validatebaselineactivegenerationcontext) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validateCandidateAudioModel](archive.md#validatecandidateaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateCandidateAudioTakeGroups](archive.md#validatecandidateaudiotakegroups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validateCandidateCoreTakeGroups](score.md#validatecandidatecoretakegroups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validateCoreInterchange](score.md#validatecoreinterchange) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [validateCoreResourceStructure](score.md#validatecoreresourcestructure) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [validateCoreSongReferences](score.md#validatecoresongreferences) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [validateCoreSpecialTrackReferences](score.md#validatecorespecialtrackreferences) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [validateCoreTakeGroups](score.md#validatecoretakegroups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validateCoreVocalReferences](score.md#validatecorevocalreferences) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [validateDraftAudioModel](archive.md#validatedraftaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateDraftAudioRenderMigrations](migrate.md#validatedraftaudiorendermigrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validateDraftAudioRenderScoreEdits](migrate.md#validatedraftaudiorenderscoreedits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [validateEditionOstfp](archive.md#validateeditionostfp) | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 |
| [validateGenerationCandidate](generation.md#validategenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [validateNativeOstfpHistory](score.md#validatenativeostfphistory) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |
| [validateOstfp](archive.md#validateostfp) | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 |
| [validateOstfpAudioModel](archive.md#validateostfpaudiomodel) | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 |
| [validateOstfpAudioTakeGroups](archive.md#validateostfpaudiotakegroups) | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 |
| [validateOstfpCoreResourceStructure](archive.md#validateostfpcoreresourcestructure) | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 |
| [validateOstfpManifestAssetStructure](archive.md#validateostfpmanifestassetstructure) | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 |
| [validateOstfpManifestStructure](archive.md#validateostfpmanifeststructure) | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 |
| [validateOstfpResourceStructure](archive.md#validateostfpresourcestructure) | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 |
| [validateReproducibilityGraph](evidence.md#validatereproducibilitygraph) | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 |
| [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [verifyBaselineSessionStateHistory](sessions.md#verifybaselinesessionstatehistory) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verifyCandidateAudioRenderMigration](migrate.md#verifycandidateaudiorendermigration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verifyDraftAudioRenderMigration](migrate.md#verifydraftaudiorendermigration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verifyDraftAudioRenderScoreEdit](migrate.md#verifydraftaudiorenderscoreedit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verifyDraftCandidateRenderReplacement](generation.md#verifydraftcandidaterenderreplacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyDraftDspFallbackReplacement](audio.md#verifydraftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |
| [verifyDraftEvidence](evidence.md#verifydraftevidence) | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 |
| [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verifyDraftGenerationOutcome](generation.md#verifydraftgenerationoutcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [verifyDraftGenerationPackageScope](generation.md#verifydraftgenerationpackagescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verifyDraftGenerationRequest](generation.md#verifydraftgenerationrequest) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [verifyDraftRenderReplacementPackageScope](generation.md#verifydraftrenderreplacementpackagescope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verifyDraftSessionSnapshot](sessions.md#verifydraftsessionsnapshot) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |
| [verifyEfficientFragmentValues](exchange.md#verifyefficientfragmentvalues) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember) | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 |
| [verifyImplementationObservationBindings](evidence.md#verifyimplementationobservationbindings) | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 |
| [verifyPackagedPcmAudit](evidence.md#verifypackagedpcmaudit) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPackagedPcmAuditOrigins](evidence.md#verifypackagedpcmauditorigins) | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 |
| [verifyPcmAuditRecord](evidence.md#verifypcmauditrecord) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [verifyPcmAuditScope](evidence.md#verifypcmauditscope) | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 |
| [writeCandidateAudioCompSelection](archive.md#writecandidateaudiocompselection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeDraftCoreNoteSplits](tools.md#writedraftcorenotesplits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [writeDraftCoreScaleAdditions](tools.md#writedraftcorescaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [writeOstfpAudioCompSelection](archive.md#writeostfpaudiocompselection) | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 |
| [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeOstfpNoteSplits](archive.md#writeostfpnotesplits) | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 |
| [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities) | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 |
| [writeOstfpScaleAdditions](archive.md#writeostfpscaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
