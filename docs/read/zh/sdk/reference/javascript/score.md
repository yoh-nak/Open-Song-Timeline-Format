<a id="javascript--read-scores-notes-timing-and-history"></a>
# JavaScript · 读取乐谱、音符、时间与编辑历史

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/score.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/score.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/score.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](score.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/score.md)



读取乐谱、音符、时间与编辑历史

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [addCoreSubtitle](#addcoresubtitle) | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 |
| [evaluateDraftCoreTimeMap](#evaluatedraftcoretimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [evaluateDraftOstfpTimeMap](#evaluatedraftostfptimemap) | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 |
| [exportNotationMultiMeasureRests](#exportnotationmultimeasurerests) | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 |
| [inspectCore](#inspectcore) | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 |
| [inspectCoreMigrationSource](#inspectcoremigrationsource) | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 |
| [inspectNativeCoreCandidate](#inspectnativecorecandidate) | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 |
| [inspectNativeCoreDraft](#inspectnativecoredraft) | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 |
| [inspectSuppliedCoreResource](#inspectsuppliedcoreresource) | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 |
| [previewCoreSubtitleAddition](#previewcoresubtitleaddition) | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 |
| [previewCoreSubtitleEdit](#previewcoresubtitleedit) | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 |
| [previewCoreSubtitleRemoval](#previewcoresubtitleremoval) | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 |
| [previewCoreTitleEdit](#previewcoretitleedit) | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 |
| [readCoreLyricWindow](#readcorelyricwindow) | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 |
| [readCoreMidiEventWindow](#readcoremidieventwindow) | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 |
| [readCoreNoteWindow](#readcorenotewindow) | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 |
| [readCorePhonemeWindow](#readcorephonemewindow) | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 |
| [readCoreVisitNoteWindow](#readcorevisitnotewindow) | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 |
| [readNotationMultiMeasureRests](#readnotationmultimeasurerests) | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 |
| [removeCoreSubtitle](#removecoresubtitle) | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 |
| [replaceCandidateCoreTitle](#replacecandidatecoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [replaceCoreSubtitle](#replacecoresubtitle) | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 |
| [replaceCoreTitle](#replacecoretitle) | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 |
| [setCandidateCoreSubtitle](#setcandidatecoresubtitle) | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 |
| [stageCoreNotePlacements](#stagecorenoteplacements) | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 |
| [stageNotationBeams](#stagenotationbeams) | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 |
| [stageNotationCourtesyAccidentals](#stagenotationcourtesyaccidentals) | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 |
| [stageNotationEnding](#stagenotationending) | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 |
| [stageNotationGraceNotes](#stagenotationgracenotes) | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 |
| [stageNotationJump](#stagenotationjump) | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 |
| [stageNotationMarks](#stagenotationmarks) | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 |
| [stageNotationMelody](#stagenotationmelody) | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 |
| [stageNotationMultiMeasureRests](#stagenotationmultimeasurerests) | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 |
| [stageNotationPhrasing](#stagenotationphrasing) | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 |
| [stageNotationRepeats](#stagenotationrepeats) | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 |
| [stageNotationRests](#stagenotationrests) | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 |
| [stageNotationSpelling](#stagenotationspelling) | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 |
| [stageNotationSplits](#stagenotationsplits) | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 |
| [stageNotationTransposition](#stagenotationtransposition) | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 |
| [stagePianoScore](#stagepianoscore) | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 |
| [validateCandidateCoreTakeGroups](#validatecandidatecoretakegroups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validateCoreInterchange](#validatecoreinterchange) | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 |
| [validateCoreResourceStructure](#validatecoreresourcestructure) | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 |
| [validateCoreSongReferences](#validatecoresongreferences) | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 |
| [validateCoreSpecialTrackReferences](#validatecorespecialtrackreferences) | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 |
| [validateCoreTakeGroups](#validatecoretakegroups) | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 |
| [validateCoreVocalReferences](#validatecorevocalreferences) | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 |
| [validateNativeOstfpHistory](#validatenativeostfphistory) | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 |

## addCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#addcoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#addcoresubtitle) · [ES](../../../../es/sdk/reference/javascript/score.md#addcoresubtitle)

**使用场景**　为尚未设置副标题的乐谱添加副标题。

**可以获得什么**　得到添加了副标题的乐谱或项目字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

如果歌曲尚未设置副标题，就添加一个原文副标题。

~~~js
await addCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/core.ts#L270) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## evaluateDraftCoreTimeMap

[EN](../../../../en/sdk/reference/javascript/score.md#evaluatedraftcoretimemap) · [JA](../../../../ja/sdk/reference/javascript/score.md#evaluatedraftcoretimemap) · [ES](../../../../es/sdk/reference/javascript/score.md#evaluatedraftcoretimemap)

**使用场景**　将草案乐谱或项目中的位置换算到另一时间坐标。

**可以获得什么**　计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

评估一个确认的单独草案,评分的非音频地图。

~~~js
evaluateDraftCoreTimeMap(source, maxByteLength, mapId, input)
~~~

**返回值** `Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>`

[声明](../../../../../../sdk/typescript/src/native-time-map.ts#L52) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4368)

## evaluateDraftOstfpTimeMap

[EN](../../../../en/sdk/reference/javascript/score.md#evaluatedraftostfptimemap) · [JA](../../../../ja/sdk/reference/javascript/score.md#evaluatedraftostfptimemap) · [ES](../../../../es/sdk/reference/javascript/score.md#evaluatedraftostfptimemap)

**使用场景**　将草案乐谱或项目中的位置换算到另一时间坐标。

**可以获得什么**　计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

评估包的验证生产所有权背景的地图。

~~~js
await evaluateDraftOstfpTimeMap(source, limits, mapId, input)
~~~

**返回值** `Promise<Readonly<{ mapId: string; fromClockId: string; toClockId: string; coordinate: Readonly<{ numerator: bigint; denominator: bigint; }>; }>>`

[声明](../../../../../../sdk/typescript/src/native-time-map.ts#L57) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4408)

## exportNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/javascript/score.md#exportnotationmultimeasurerests) · [JA](../../../../ja/sdk/reference/javascript/score.md#exportnotationmultimeasurerests) · [ES](../../../../es/sdk/reference/javascript/score.md#exportnotationmultimeasurerests)

**使用场景**　导出前检查多小节休止符。

**可以获得什么**　返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

为所选版本导出多小节休止符并报告显示损失。

~~~js
exportNotationMultiMeasureRests(source, target, allowDisplayLoss)
~~~

**返回值** `readonly [ByteSequence | null, readonly string[]]`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1202) · [操作约定](../../API_REFERENCE.md#multi-measure-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/multi-rests.mjs#L18)

## inspectCore

[EN](../../../../en/sdk/reference/javascript/score.md#inspectcore) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectcore) · [ES](../../../../es/sdk/reference/javascript/score.md#inspectcore)

**使用场景**　显示独立乐谱的基本信息，同时保留原始数据。

**可以获得什么**　读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查核心甲数据并保留准确的比特。这是对有限检查的失败。

~~~js
inspectCore(source, maxByteLength)
~~~

**返回值** `CoreInspection`

[声明](../../../../../../sdk/typescript/src/core.ts#L25) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection) · [调用示例](../../../../../../examples/sdk/preserve_core.mjs#L10)

## inspectCoreMigrationSource

[EN](../../../../en/sdk/reference/javascript/score.md#inspectcoremigrationsource) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectcoremigrationsource) · [ES](../../../../es/sdk/reference/javascript/score.md#inspectcoremigrationsource)

**使用场景**　迁移旧版 Score 前查找阻碍项。

**可以获得什么**　可查看原件、版本、素材声明及阻碍迁移的条目。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

保留单独的核心字节,并检查版本、资源和支持的参考。

~~~js
await inspectCoreMigrationSource(source, maxByteLength)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; identity: Readonly<ArtifactIdentity>; format: "OSTF"; version: string; inventoryStatus: "declared-only" | "core-metadata"; ... 4 more ...; blockers: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L618) · [操作约定](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L833)

## inspectNativeCoreCandidate

[EN](../../../../en/sdk/reference/javascript/score.md#inspectnativecorecandidate) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectnativecorecandidate) · [ES](../../../../es/sdk/reference/javascript/score.md#inspectnativecorecandidate)

**使用场景**　按 Core 6.0.0 指定版本读取独立乐谱。

**可以获得什么**　核对版本头和支持范围，取得原始字节及基本信息。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查候选人的核心数据和歌曲参考,保持准确的输入比特。

~~~js
inspectNativeCoreCandidate(source, maxByteLength)
~~~

**返回值** `CoreInspection<"6.0.0">`

[声明](../../../../../../sdk/typescript/src/validation.ts#L163) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [调用示例](../../../../../../examples/sdk/check_candidate_score_roundtrip.mjs#L57)

## inspectNativeCoreDraft

[EN](../../../../en/sdk/reference/javascript/score.md#inspectnativecoredraft) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectnativecoredraft) · [ES](../../../../es/sdk/reference/javascript/score.md#inspectnativecoredraft)

**使用场景**　打开早期实验版 Core 文档。

**可以获得什么**　通过对应草案标识的读取入口取得原件及乐谱概览。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查草案的核心金属数据和歌曲参考,保持准确的输入比特。

~~~js
inspectNativeCoreDraft(source, maxByteLength)
~~~

**返回值** `CoreInspection<"6.0.0-draft.1">`

[声明](../../../../../../sdk/typescript/src/validation.ts#L159) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4325)

## inspectSuppliedCoreResource

[EN](../../../../en/sdk/reference/javascript/score.md#inspectsuppliedcoreresource) · [JA](../../../../ja/sdk/reference/javascript/score.md#inspectsuppliedcoreresource) · [ES](../../../../es/sdk/reference/javascript/score.md#inspectsuppliedcoreresource)

**使用场景**　按 ID 检查收到的文件是否匹配独立 Core 资源。

**可以获得什么**　读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![核对两个时长相同的 WAV](../../../../../images/workshop/zh/recording-identity.svg)

两段 Daybreak 录音均长 15 秒。第四小节不同，只有原始录音匹配保存的哈希。

将宿主提供的字节与独立 Core 资源核对，并保留原 URI。

~~~js
await inspectSuppliedCoreResource(source, resourceId, supplied, maxScoreBytes, maxResourceBytes)
~~~

**返回值** `Promise<Readonly<{ resourceId: string; uri: string; kind: string; declaredSha256: string | null; scoreIdentity: Readonly<ArtifactIdentity>; identity: Readonly<ArtifactIdentity>; bytes: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L208) · [操作约定](../../API_REFERENCE.md#check-a-supplied-core-resource-by-id) · [调用示例](../../../../../../examples/sdk/workshop/inspect-resource.mjs#L6)

## previewCoreSubtitleAddition

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoresubtitleaddition) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoresubtitleaddition) · [ES](../../../../es/sdk/reference/javascript/score.md#previewcoresubtitleaddition)

**使用场景**　向歌曲添加首个副标题前预览修改。

**可以获得什么**　取得新增副标题的预览，并与原件标识比对。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

提前插入一个缺失的字幕。

~~~js
await previewCoreSubtitleAddition(source, subtitle, maxByteLength)
~~~

**返回值** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[声明](../../../../../../sdk/typescript/src/core.ts#L229) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleEdit

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoresubtitleedit) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoresubtitleedit) · [ES](../../../../es/sdk/reference/javascript/score.md#previewcoresubtitleedit)

**使用场景**　预览替换已有副标题的效果。

**可以获得什么**　可将原文与替换后的副标题对照查看。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预览替换现有独立核心子标题。

~~~js
await previewCoreSubtitleEdit(source, subtitle, maxByteLength)
~~~

**返回值** `Promise<Readonly<CoreSubtitleEditPreview>>`

[声明](../../../../../../sdk/typescript/src/core.ts#L222) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreSubtitleRemoval

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoresubtitleremoval) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoresubtitleremoval) · [ES](../../../../es/sdk/reference/javascript/score.md#previewcoresubtitleremoval)

**使用场景**　预览添加或删除乐谱副标题的效果。

**可以获得什么**　可对照变更前后的副标题字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预览删除现有标题。

~~~js
await previewCoreSubtitleRemoval(source, maxByteLength)
~~~

**返回值** `Promise<Readonly<CoreSubtitlePresenceEditPreview>>`

[声明](../../../../../../sdk/typescript/src/core.ts#L237) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## previewCoreTitleEdit

[EN](../../../../en/sdk/reference/javascript/score.md#previewcoretitleedit) · [JA](../../../../ja/sdk/reference/javascript/score.md#previewcoretitleedit) · [ES](../../../../es/sdk/reference/javascript/score.md#previewcoretitleedit)

**使用场景**　提交曲名修改前比较其影响。

**可以获得什么**　核对变更前后的标识。处理项目包时也可检查对相关文档的影响。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预测一个标题编辑会产生的准确单独核心字节。

~~~js
await previewCoreTitleEdit(source, title, maxByteLength)
~~~

**返回值** `Promise<Readonly<CoreTitleEditPreview>>`

[声明](../../../../../../sdk/typescript/src/core.ts#L158) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## readCoreLyricWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorelyricwindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorelyricwindow) · [ES](../../../../es/sdk/reference/javascript/score.md#readcorelyricwindow)

**使用场景**　在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。

**可以获得什么**　读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![两个音符共用一个音节](../../../../../images/api/zh/lyric-window.svg)

D4 和 F4 共用“Ah”，E4 没有歌词。

读取指定轨道在源时间轴半开区间内的已保存音符及其歌词组。

~~~js
readCoreLyricWindow(source, trackId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**返回值** `CoreLyricWindow`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1811) · [操作约定](../../API_REFERENCE.md#read-the-lyrics-for-a-selected-vocal-passage) · [调用示例](../../../../../../examples/sdk/daw-extensions/read-sync.mjs#L17)

## readCoreMidiEventWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcoremidieventwindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcoremidieventwindow) · [ES](../../../../es/sdk/reference/javascript/score.md#readcoremidieventwindow)

**使用场景**　在控制器轨中显示所选片段的 CC、触后和弯音控制点。

**可以获得什么**　获得选区内各条操作的原始 MIDI 值与源位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![持续 D4 期间的 MIDI 消息](../../../../../images/api/zh/midi-messages.svg)

起音力度为 80。持续发声期间 CC11 从 48 升至 96，通道和 D4 分别收到压力消息，弯音由 10240 回到中点 8192。

读取指定片段中源位置位于 [startTick, endTick) 的 MIDI 消息。

~~~js
readCoreMidiEventWindow(source, trackId, clipId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**返回值** `CoreWindowMidiEvent[]`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1941) · [操作约定](../../API_REFERENCE.md#read-the-midi-messages-under-a-held-note) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L23)

## readCoreNoteWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorenotewindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorenotewindow) · [ES](../../../../es/sdk/reference/javascript/score.md#readcorenotewindow)

**使用场景**　从已保存的 take 读取钢琴卷帘选区里正在发声的音符。

**可以获得什么**　读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![钢琴滚的选择范围重复的旋律和 percussion](../../../../../images/api/zh/core-note-window.svg)

阴影区域选中 360～600 tick。即使音符在 360 tick 之前开始、延续到选区内，读取时仍会得到其原始起点和时长。

在源时钟中,在轨道/剪辑/笔记顺序中阅读可选保存的评分。

~~~js
readCoreNoteWindow(source, startTick, endTick, maxInputBytes, maxChecks, trackId, clipId)
~~~

**返回值** `CoreWindowNote[]`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1621) · [操作约定](../../API_REFERENCE.md#read-a-core-note-window) · [调用示例](../../../../../../examples/sdk/core-note-window/read.mjs#L4)

## readCorePhonemeWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorephonemewindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorephonemewindow) · [ES](../../../../es/sdk/reference/javascript/score.md#readcorephonemewindow)

**使用场景**　在歌唱编辑器中显示提前发出的辅音。

**可以获得什么**　获取各音素的完整区间、片段偏移和歌词单元。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![读取提前进入的辅音](../../../../../images/api/zh/phoneme-window.svg)

歌手在副歌强拍前发出“Sa”的辅音。片段始于 3840 tick。s 提前 120 tick，从 3720 延续到 3880。元音 a 的区间是 3880–4440。

按源时间轴的半开区间读取指定声部和片段中的定时音素。

~~~js
readCorePhonemeWindow(source, voiceId, clipId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**返回值** `CoreWindowPhoneme[]`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1867) · [操作约定](../../API_REFERENCE.md#read-the-consonant-before-a-note) · [调用示例](../../../../../../examples/sdk/phoneme-window/read.mjs#L5)

## readCoreVisitNoteWindow

[EN](../../../../en/sdk/reference/javascript/score.md#readcorevisitnotewindow) · [JA](../../../../ja/sdk/reference/javascript/score.md#readcorevisitnotewindow) · [ES](../../../../es/sdk/reference/javascript/score.md#readcorevisitnotewindow)

**使用场景**　按演奏顺序显示同一小节第二遍选中的 take 的音符。

**可以获得什么**　对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![兩個演奏中採用的 take 和 發音區](../../../../../images/api/zh/visit-notes.svg)

谱面上同一位置首次演奏 MIDI 音高 67，第二次换用另一条录次的音高 60。横轴表示播放顺序。第二次的音符在该 Visit 的末尾截断。

在解决的终端计划中找到一扇半开放性能窗口的固定轨道门。

~~~js
readCoreVisitNoteWindow(source, planId, startTick, endTick, maxInputBytes, maxChecks)
~~~

**返回值** `CoreVisitNote[]`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1715) · [操作约定](../../API_REFERENCE.md#read-a-finite-visit-note-window) · [调用示例](../../../../../../examples/sdk/check-instrument-adoption.mjs#L22)

## readNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/javascript/score.md#readnotationmultimeasurerests) · [JA](../../../../ja/sdk/reference/javascript/score.md#readnotationmultimeasurerests) · [ES](../../../../es/sdk/reference/javascript/score.md#readnotationmultimeasurerests)

**使用场景**　获取多小节休止符显示范围。

**可以获得什么**　按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按记谱顺序读取已验证的多小节休止符显示范围。

~~~js
readNotationMultiMeasureRests(source, includeSuggestions)
~~~

**返回值** `readonly (readonly [startMeasure: number, endMeasureExclusive: number])[]`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1181) · [操作约定](../../API_REFERENCE.md#multi-measure-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L21)

## removeCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#removecoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#removecoresubtitle) · [ES](../../../../es/sdk/reference/javascript/score.md#removecoresubtitle)

**使用场景**　删除已保存的副标题。

**可以获得什么**　得到已移除副标题字段的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

删除现有原始语言字幕。

~~~js
await removeCoreSubtitle(source, expected, maxByteLength)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/core.ts#L277) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCandidateCoreTitle

[EN](../../../../en/sdk/reference/javascript/score.md#replacecandidatecoretitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#replacecandidatecoretitle) · [ES](../../../../es/sdk/reference/javascript/score.md#replacecandidatecoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个候选人核心修订,只有 /song/title 标志变更。

~~~js
await replaceCandidateCoreTitle(source, expected, title, maxByteLength)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/core.ts#L194) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/daw-extensions/shared-session-processes.mjs#L38)

## replaceCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#replacecoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#replacecoresubtitle) · [ES](../../../../es/sdk/reference/javascript/score.md#replacecoresubtitle)

**使用场景**　修正已有副标题的文字。

**可以获得什么**　得到已替换目标副标题的输出。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将现有原始语言字幕替换为独立核心。

~~~js
await replaceCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/core.ts#L263) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## replaceCoreTitle

[EN](../../../../en/sdk/reference/javascript/score.md#replacecoretitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#replacecoretitle) · [ES](../../../../es/sdk/reference/javascript/score.md#replacecoretitle)

**使用场景**　修改并保存乐谱里的曲名。

**可以获得什么**　得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个单独的核心修订,只有 /song/title 标志变更。

~~~js
await replaceCoreTitle(source, expected, title, maxByteLength)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/core.ts#L187) · [操作约定](../../API_REFERENCE.md#core-and-ostfp-inspection)

## setCandidateCoreSubtitle

[EN](../../../../en/sdk/reference/javascript/score.md#setcandidatecoresubtitle) · [JA](../../../../ja/sdk/reference/javascript/score.md#setcandidatecoresubtitle) · [ES](../../../../es/sdk/reference/javascript/score.md#setcandidatecoresubtitle)

**使用场景**　为独立 6.0 乐谱或受支持的项目包设置副标题。

**可以获得什么**　取得单独的编辑输出，保留原始输入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置单独候选人核心的字幕,或者用零删除它。

~~~js
await setCandidateCoreSubtitle(source, expected, subtitle, maxByteLength)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/core.ts#L201) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## stageCoreNotePlacements

[EN](../../../../en/sdk/reference/javascript/score.md#stagecorenoteplacements) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagecorenoteplacements) · [ES](../../../../es/sdk/reference/javascript/score.md#stagecorenoteplacements)

**使用场景**　在空旋律片段中暂存已确认的音高和时间。

**可以获得什么**　核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在一个启用的空旋律片段中暂存最多 64 个互不重叠的有音高音符。

~~~js
await stageCoreNotePlacements(source, notes, options)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/note-staging.ts#L32) · [调用示例](../../../../../../examples/sdk/preview-audio-note-alignment.mjs#L134)

## stageNotationBeams

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationbeams) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationbeams) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationbeams)

**使用场景**　按拍组合符杠，并在指定音符前断开。

**可以获得什么**　逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按四分音符拍或附点四分音符拍组合符杠，可在指定记谱事件前断开。

~~~js
stageNotationBeams(source, breakBefore)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1080) · [操作约定](../../API_REFERENCE.md#beams-by-beat) · [调用示例](../../../../../../examples/sdk/notation-melody/beams.mjs#L11)

## stageNotationCourtesyAccidentals

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationcourtesyaccidentals) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationcourtesyaccidentals) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationcourtesyaccidentals)

**使用场景**　为主音或倚音添加提示性临时记号。

**可以获得什么**　返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换主音和倚音的提示性临时记号，音高保持不变。

~~~js
stageNotationCourtesyAccidentals(source, courtesy)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1146) · [操作约定](../../API_REFERENCE.md#courtesy-accidentals) · [调用示例](../../../../../../examples/sdk/notation-melody/courtesy.mjs#L9)

## stageNotationEnding

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationending) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationending) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationending)

**使用场景**　缩短末小节以补足弱起，并添加终止线。

**可以获得什么**　更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置末小节时长和右侧小节线。零表示恢复当前拍号的完整时长。

~~~js
stageNotationEnding(source, finalBarTicks, rightBarline)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1090) · [操作约定](../../API_REFERENCE.md#closing-measures-and-barlines) · [调用示例](../../../../../../examples/sdk/notation-melody/ending.mjs#L13)

## stageNotationGraceNotes

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationgracenotes) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationgracenotes) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationgracenotes)

**使用场景**　在主音前后排列倚音并指定斜线和显示时值。

**可以获得什么**　返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按顺序替换倚音，不移动或缩短主音。

~~~js
stageNotationGraceNotes(source, graces)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1137) · [操作约定](../../API_REFERENCE.md#grace-notes-before-and-after-a-note) · [调用示例](../../../../../../examples/sdk/notation-melody/grace.mjs#L10)

## stageNotationJump

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationjump) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationjump) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationjump)

**使用场景**　返回曲首或 Segno，再于 Fine 结束或跳至 Coda。

**可以获得什么**　返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置一次 D.C. 或 D.S. 返回，可选 Fine 或 Coda。零清除跳转。

~~~js
stageNotationJump(source, jumpAfter, returnStop, segno, coda)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1109) · [操作约定](../../API_REFERENCE.md#dc-ds-fine-and-coda) · [调用示例](../../../../../../examples/sdk/notation-melody/jump.mjs#L12)

## stageNotationMarks

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationmarks) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationmarks) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationmarks)

**使用场景**　为音符添加力度记号和演奏法，并标示力度变化。

**可以获得什么**　更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按音符 ID 替换力度记号、演奏法和渐强渐弱线，保持演奏音符不变。

~~~js
stageNotationMarks(source, marks, hairpins)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1119) · [操作约定](../../API_REFERENCE.md#dynamics-articulations-and-hairpins) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L22)

## stageNotationMelody

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationmelody) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationmelody) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationmelody)

**使用场景**　输入跨小节的旋律并保存演奏与乐谱。

**可以获得什么**　按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建 可按小节指定拍号的旋律，或在与先前输出完全一致的乐谱中替换完整音符列表。PPQ 为 480，采用八分音符或附点十六分音符网格。可选用和弦、下声部以及拍内三连音或五连音。

~~~js
stageNotationMelody(measureCount, notes, source, allowChords, lowerVoice, dotted, tuplets, meters, pickupTicks)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1033) · [操作约定](../../API_REFERENCE.md#native-melody-editing) · [调用示例](../../../../../../examples/sdk/notation-melody/beams.mjs#L10)

## stageNotationMultiMeasureRests

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationmultimeasurerests) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationmultimeasurerests) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationmultimeasurerests)

**使用场景**　将连续休止小节合并为多小节休止符。

**可以获得什么**　返回含休止符显示范围的候选乐谱，保留小节和播放位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换多小节休止符显示范围，保留小节和播放内容。

~~~js
stageNotationMultiMeasureRests(source, ranges)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1173) · [操作约定](../../API_REFERENCE.md#multi-measure-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L12)

## stageNotationPhrasing

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationphrasing) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationphrasing) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationphrasing)

**使用场景**　用连奏线标示乐句，并添加颤音或延长记号。

**可以获得什么**　更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换连奏线、装饰音、延长记号、换气与休止记号，保留力度记号及演奏音符。

~~~js
stageNotationPhrasing(source, symbols, slurs)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1128) · [操作约定](../../API_REFERENCE.md#slurs-ornaments-and-pauses) · [调用示例](../../../../../../examples/sdk/notation-melody/phrasing.mjs#L10)

## stageNotationRepeats

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationrepeats) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationrepeats) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationrepeats)

**使用场景**　写入反复记号及第一、第二结尾并按指定顺序演奏。

**可以获得什么**　返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换反复记号及有限演奏计划。空列表清除反复并保留跳转。

~~~js
stageNotationRepeats(source, repeats)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1099) · [操作约定](../../API_REFERENCE.md#repeats-and-alternate-endings) · [调用示例](../../../../../../examples/sdk/notation-melody/compatibility.mjs#L11)

## stageNotationRests

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationrests) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationrests) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationrests)

**使用场景**　按声部拆分或合并休止符。

**可以获得什么**　返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换记谱休止符分组，保持播放音符不变。

~~~js
stageNotationRests(source, rests)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1165) · [操作约定](../../API_REFERENCE.md#split-and-combine-rests) · [调用示例](../../../../../../examples/sdk/notation-melody/rests.mjs#L10)

## stageNotationSpelling

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationspelling) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationspelling) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationspelling)

**使用场景**　在保持播放不变的情况下按小节编辑调号和音名拼写。

**可以获得什么**　根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

保留所有播放音符，仅替换乐谱上显示的调号和音高拼写。

~~~js
stageNotationSpelling(source, keys, names)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1055) · [操作约定](../../API_REFERENCE.md#key-signatures-and-spelling) · [调用示例](../../../../../../examples/sdk/notation-melody/spelling.mjs#L13)

## stageNotationSplits

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationsplits) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationsplits) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationsplits)

**使用场景**　保持播放不变，将记谱音符拆分并用延音线连接。

**可以获得什么**　返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

替换手动拆分位置，保持播放音符不变。

~~~js
stageNotationSplits(source, splits)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1157) · [操作约定](../../API_REFERENCE.md#split-a-written-note-without-another-attack) · [调用示例](../../../../../../examples/sdk/notation-melody/splits.mjs#L9)

## stageNotationTransposition

[EN](../../../../en/sdk/reference/javascript/score.md#stagenotationtransposition) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagenotationtransposition) · [ES](../../../../es/sdk/reference/javascript/score.md#stagenotationtransposition)

**使用场景**　在保持实际发声音高的情况下制作移调乐器声部。

**可以获得什么**　设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

设置记谱音到实际发声音的绝对音程。保留 Core 的音高和音符时间。

~~~js
stageNotationTransposition(source, diatonic, chromatic, octaveChange)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1064) · [操作约定](../../API_REFERENCE.md#transposing-instruments) · [调用示例](../../../../../../examples/sdk/notation-melody/transpose.mjs#L13)

## stagePianoScore

[EN](../../../../en/sdk/reference/javascript/score.md#stagepianoscore) · [JA](../../../../ja/sdk/reference/javascript/score.md#stagepianoscore) · [ES](../../../../es/sdk/reference/javascript/score.md#stagepianoscore)

**使用场景**　在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表。

**可以获得什么**　将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

写入包含高音和低音谱表的钢琴声部。跨谱表音符 ID 只改变显示谱表。支持附点音值以及拍内三连音或五连音。

~~~js
stagePianoScore(measureCount, right, left, crossStaffNoteIds, source, dotted, tuplets, meters, pickupTicks)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/notation-melody.ts#L1042) · [操作约定](../../API_REFERENCE.md#piano-grand-staff) · [调用示例](../../../../../../examples/sdk/notation-melody/piano.mjs#L18)

## validateCandidateCoreTakeGroups

[EN](../../../../en/sdk/reference/javascript/score.md#validatecandidatecoretakegroups) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecandidatecoretakegroups) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecandidatecoretakegroups)

**使用场景**　切换录音片段前核对各条 take 与保存的 comp。

**可以获得什么**　按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在候选人核心分数中验证继承的Take Group和Clip Choice分数。

~~~js
validateCandidateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**返回值** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"6.0.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1402) · [操作约定](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L164)

## validateCoreInterchange

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoreinterchange) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoreinterchange) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecoreinterchange)

**使用场景**　检查乐谱中记录的外部格式来源资料与目标。

**可以获得什么**　检查原资料引用、摘要与目标，识别所需资源及待处理目标。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证交换参考和未经开源 URI 的声明消化。

~~~js
validateCoreInterchange(source, maxByteLength)
~~~

**返回值** `Readonly<{ core: CoreInspection<"5.4.0">; requiredResourceIds: readonly string[]; deferredTargets: readonly string[]; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L10) · [操作约定](../../API_REFERENCE.md#interchange元資料の参照) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1284)

## validateCoreResourceStructure

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoreresourcestructure) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoreresourcestructure) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecoreresourcestructure)

**使用场景**　向用户标明独立乐谱中资源声明的问题位置。

**可以获得什么**　检查目标资源条目，通过诊断位置追踪结构问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

报告对基于核心 5.4 资源行的结构发现。

~~~js
validateCoreResourceStructure(source, maxByteLength)
~~~

**返回值** `Readonly<{ scope: "core-resource-structure"; core: CoreInspection<"5.4.0">; diagnostics: readonly Readonly<{ pointer: string; keyword: string; }>[]; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L230) · [操作约定](../../API_REFERENCE.md#core-54-資源行の構造診断) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1183)

## validateCoreSongReferences

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoresongreferences) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoresongreferences) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecoresongreferences)

**使用场景**　核对歌曲信息引用的旋律轨道或歌词文档。

**可以获得什么**　查看受检的 Song 引用能否解析。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证核心歌曲到旋律和歌曲到歌曲文档参考。

~~~js
validateCoreSongReferences(source, maxByteLength)
~~~

**返回值** `Readonly<{ scope: "core-song-references"; core: CoreInspection<"5.4.0">; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L47) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../examples/sdk/inspect_ostfp.mjs#L17)

## validateCoreSpecialTrackReferences

[EN](../../../../en/sdk/reference/javascript/score.md#validatecorespecialtrackreferences) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecorespecialtrackreferences) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecorespecialtrackreferences)

**使用场景**　打开专用轨道前核对其引用。

**可以获得什么**　检查引用能否解析到对应声部、文档等目标。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在基线核心中验证特殊轨道声明的本地目标。

~~~js
validateCoreSpecialTrackReferences(source, maxByteLength)
~~~

**返回值** `Readonly<{ scope: "core-special-track-references"; core: CoreInspection<"5.4.0">; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L69) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2551)

## validateCoreTakeGroups

[EN](../../../../en/sdk/reference/javascript/score.md#validatecoretakegroups) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecoretakegroups) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecoretakegroups)

**使用场景**　切换录音片段前核对各条 take 与保存的 comp。

**可以获得什么**　按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

验证组 ID、所有者参考、本地 Comp ID 和保存选项在 OSTF 5.4 分数中。

~~~js
validateCoreTakeGroups(source, maxByteLength, maxChecks)
~~~

**返回值** `Readonly<{ scope: "core-take-group-identities"; core: CoreInspection<"5.4.0">; diagnostics: readonly CoreTakeGroupDiagnostic[]; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L1396) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection)

## validateCoreVocalReferences

[EN](../../../../en/sdk/reference/javascript/score.md#validatecorevocalreferences) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatecorevocalreferences) · [ES](../../../../es/sdk/reference/javascript/score.md#validatecorevocalreferences)

**使用场景**　向歌声软件交付数据前，核对歌词、声部与音符。

**可以获得什么**　确定受检歌唱引用是否与乐谱内相应目标一致。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

认证核心语音和语音参考,独立于特殊轨道。

~~~js
validateCoreVocalReferences(source, maxByteLength)
~~~

**返回值** `Readonly<{ scope: "core-vocal-references"; core: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; documentIds: readonly string[]; voiceIds: readonly string[]; }>`

[声明](../../../../../../sdk/typescript/src/validation.ts#L55) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2529)

## validateNativeOstfpHistory

[EN](../../../../en/sdk/reference/javascript/score.md#validatenativeostfphistory) · [JA](../../../../ja/sdk/reference/javascript/score.md#validatenativeostfphistory) · [ES](../../../../es/sdk/reference/javascript/score.md#validatenativeostfphistory)

**使用场景**　检查包内保存的变更历史。

**可以获得什么**　核对历史条目与保存对象的对应，发现不一致。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

对 ZIP 成员和以前解决的活跃路径进行本地历史领域的验证。

~~~js
await validateNativeOstfpHistory(manifest, members, activePaths)
~~~

**返回值** `Promise<Readonly<{ entries: readonly Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>[]; sourceHistoryId: string | null; }>>`

[声明](../../../../../../sdk/typescript/src/native-history.ts#L20) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4459)
