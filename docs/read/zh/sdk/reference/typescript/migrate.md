<a id="typescript--read-lite-and-convert-formats"></a>
# TypeScript · 读取 Lite 并转换格式

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](migrate.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/migrate.md)



读取 Lite 并转换格式

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [appendCandidateHistorySnapshot](#appendcandidatehistorysnapshot) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [authorBaselineProjectionProvenance](#authorbaselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [authorMigratedGenerationContext](#authormigratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [authorMigratedGenerationRequest](#authormigratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [authorMigratedReproducibilitySubject](#authormigratedreproducibilitysubject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [BaselineAudioRenderReplayOptions](#baselineaudiorenderreplayoptions) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [collapseToLite](#collapsetolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [ConversionResult](#conversionresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convertCoreToLite](#convertcoretolite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convertCoreToLiteResult](#convertcoretoliteresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convertLiteToCore](#convertlitetocore) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convertOstfpToLite](#convertostfptolite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convertOstfpToLiteResult](#convertostfptoliteresult) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftOstfpBaselineProjectionOptions](#draftostfpbaselineprojectionoptions) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [expandLite](#expandlite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expandLiteBytes](#expandlitebytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [extractDraftOstfpBaselineBlockedCompanions](#extractdraftostfpbaselineblockedcompanions) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [extractOstfpMigrationEvidence](#extractostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [extractOstfpMigrationReviewCompanions](#extractostfpmigrationreviewcompanions) | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 |
| [inspectDraftAudioRenderProvenance](#inspectdraftaudiorenderprovenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspectDraftHistoryProject](#inspectdrafthistoryproject) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [inspectDraftHistorySnapshot](#inspectdrafthistorysnapshot) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [inspectDraftOstfpBaselineCompanions](#inspectdraftostfpbaselinecompanions) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [inspectMigratedGenerationLineage](#inspectmigratedgenerationlineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [LiteCollapseError](#litecollapseerror) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseIssue](#litecollapseissue) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseReason](#litecollapsereason) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteConversionLocations](#liteconversionlocations) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteOmittedSongField](#liteomittedsongfield) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [LiteWindowNote](#litewindownote) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [matchesMigrationHistoryMember](#matchesmigrationhistorymember) | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 |
| [migrateCoreToNativeDraft](#migratecoretonativedraft) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [migrateCoreWithSuppliedResources](#migratecorewithsuppliedresources) | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 |
| [MigratedGenerationSelection](#migratedgenerationselection) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [migrateDraftCoreToCandidate](#migratedraftcoretocandidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrateDraftOstfpToCandidate](#migratedraftostfptocandidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrateOstfpToNativeDraft](#migrateostfptonativedraft) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [MusicXmlOstfpRepeatOptions](#musicxmlostfprepeatoptions) | 请求审阅反复中的录音 | 指定目标 Performance Plan 及是否审阅录音。 |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [MusicXmlOstfpRepeatResult](#musicxmlostfprepeatresult) | 查看 OSTFP 反复候选及变更成员 | 获取候选项目包、变更成员及输入和输出的标识。 |
| [MusicXmlOstfpRepeatStageOptions](#musicxmlostfprepeatstageoptions) | 应用已确认的 OSTFP 反复预览 | 指定目标计划及格式省略策略。 |
| [MusicXmlRepeatOptions](#musicxmlrepeatoptions) | 指定加入 Core 的 Performance Plan ID。 | 为候选指定 ID，并匹配相同的已保存计划。 |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [MusicXmlRepeatResult](#musicxmlrepeatresult) | 查看反复导入结果与转换损失。 | 查看完整、部分或拒绝结果以及输入和输出标识。 |
| [MusicXmlRepeatStageOptions](#musicxmlrepeatstageoptions) | 指定已审阅的反复及允许省略的格式。 | 根据预览和省略政策核对暂存候选。 |
| [MusicXmlTempoError](#musicxmltempoerror) | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 |
| [MusicXmlTempoOptions](#musicxmltempooptions) | 将印刷速度标记映射到起始小节 | 指定对应的起始小节和新速度标记的 ID。 |
| [MusicXmlTempoResult](#musicxmltemporesult) | 显示起始速度导入是完整还是部分转换 | 区分完整、部分和拒绝结果，并查看候选与省略位置。 |
| [MusicXmlTempoStageOptions](#musicxmltempostageoptions) | 检查审阅后原始 XML 或 Core 是否变更 | 用两个 SHA-256 与省略策略在应用前检查候选。 |
| [planNativeOstfpMigration](#plannativeostfpmigration) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [planOstfpGenerationReissue](#planostfpgenerationreissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [previewMusicXmlInitialTempo](#previewmusicxmlinitialtempo) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [previewMusicXmlOstfpRepeat](#previewmusicxmlostfprepeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [previewMusicXmlRepeat](#previewmusicxmlrepeat) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [projectCandidateCoreToBaseline](#projectcandidatecoretobaseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [projectCandidateOstfpToBaseline](#projectcandidateostfptobaseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [projectCoreToLite](#projectcoretolite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [projectDraftCoreToBaseline](#projectdraftcoretobaseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [projectDraftOstfpToBaseline](#projectdraftostfptobaseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [projectOstfpToLite](#projectostfptolite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [projectOstfpToScore](#projectostfptoscore) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [readLiteNoteWindow](#readlitenotewindow) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [restoreCandidateHistorySnapshot](#restorecandidatehistorysnapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restoreCandidateMigrationSource](#restorecandidatemigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restoreDraftHistorySnapshot](#restoredrafthistorysnapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restoreDraftMigrationSource](#restoredraftmigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [stageMusicXmlInitialTempo](#stagemusicxmlinitialtempo) | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 |
| [stageMusicXmlOstfpRepeat](#stagemusicxmlostfprepeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stageMusicXmlRepeat](#stagemusicxmlrepeat) | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 |
| [validateBaselineAudioRenderProjections](#validatebaselineaudiorenderprojections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validateDraftAudioRenderMigrations](#validatedraftaudiorendermigrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validateDraftAudioRenderScoreEdits](#validatedraftaudiorenderscoreedits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verifyBaselineAudioRenderProjection](#verifybaselineaudiorenderprojection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verifyBaselinePreparedSessionProjection](#verifybaselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [verifyCandidateAudioRenderMigration](#verifycandidateaudiorendermigration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verifyDraftAudioRenderMigration](#verifydraftaudiorendermigration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verifyDraftAudioRenderScoreEdit](#verifydraftaudiorenderscoreedit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |

## appendCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#appendcandidatehistorysnapshot)

**使用场景**　保存可恢复当前项目的检查点。

**可以获得什么**　将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

加入入口候选人 ZIP 本身作为一个名为检查点。

~~~typescript
appendCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, path: string): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**调用方式** `await appendCandidateHistorySnapshot(source, limits, historyId, path)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; historyId: string; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L369) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## authorBaselineProjectionProvenance

[EN](../../../../en/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authorbaselineprojectionprovenance)

**使用场景**　向第三方说明 5.4 投影资料的来源。

**可以获得什么**　重现投影后，创建记录其与原始字节对应关系的外部报告。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编写一个外部 5.4 位准确的起源报告后重新播放投影。

~~~typescript
authorBaselineProjectionProvenance(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, input: { id: string; draftUri: string; baselineUri: string; maxDocumentBytes: number; preparedSession?: BaselinePreparedSessionProjection; maxArchivedEvidenceBytes?: number }): Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>
~~~

**调用方式** `await authorBaselineProjectionProvenance(baselineSource, baselineLimits, draftSource, draftLimits, input)`

**返回值** `Promise<Readonly<{ report: ByteSequence; reportIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<...>; scoreIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1191) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4574)

## authorMigratedGenerationContext

[EN](../../../../en/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authormigratedgenerationcontext)

**使用场景**　将迁移后的歌曲用作新生成请求的输入。

**可以获得什么**　创建已同旧快照核对的新 Context。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

移民一个验证的历史音乐截图和作者一个新的外部草案背景。

~~~typescript
authorMigratedGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits, input: { sourceContextId: string; contextId: string; maxDocumentBytes: number }): Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...
~~~

**调用方式** `await authorMigratedGenerationContext(source, limits, snapshotLimits, input)`

**返回值** `Promise<Readonly<{ historical: HistoricalGenerationContext; migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { ...; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: ByteSequence;...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L151) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../examples/sdk/generation_from_history.mjs#L26)

## authorMigratedGenerationRequest

[EN](../../../../en/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authormigratedgenerationrequest)

**使用场景**　为迁移后的 Context 签发生成请求。

**可以获得什么**　分别保留新 Request 及其与旧请求的谱系关联。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

作者从已验证的移民背景的新请求,并单独返回线路。

~~~typescript
authorMigratedGenerationRequest(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, selection: MigratedGenerationSelection, input: DraftGenerationInput): Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>
~~~

**调用方式** `await authorMigratedGenerationRequest(source, limits, draft, draftLimits, context, maxDocumentBytes, selection, input)`

**返回值** `Promise<Readonly<{ lineage: Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>; binding: Readonly<...>; request: ByteSequence; requestIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L236) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../examples/sdk/generation_from_history.mjs#L34)

## authorMigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject) · [ES](../../../../es/sdk/reference/typescript/migrate.md#authormigratedreproducibilitysubject)

**使用场景**　文件换版后继承其可复现性记录。

**可以获得什么**　在历史中保留旧观测，对新对象签发标为尚未验证的声明。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

保留历史上的基本观察,作者对移民主题提出了一个未知的说法。

~~~typescript
authorMigratedReproducibilitySubject(source: Uint8Array, limits: OstfpLimits, input: { documentPath: string; claimId: string; maxDocumentBytes: number }): Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...
~~~

**调用方式** `await authorMigratedReproducibilitySubject(source, limits, input)`

**返回值** `Promise<Readonly<{ migration: Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: ...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L767) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L919)

## BaselineAudioRenderReplayOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#baselineaudiorenderreplayoptions)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
BaselineAudioRenderReplayOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `candidateSource?: boolean` | — |

**使用的** [validateBaselineAudioRenderProjections](migrate.md#validatebaselineaudiorenderprojections) · [verifyBaselineAudioRenderProjection](migrate.md#verifybaselineaudiorenderprojection)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1095)

## BaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#baselinepreparedsessionprojection)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
BaselinePreparedSessionProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `participants: readonly BaselineSessionParticipant[]` | — |
| `maxDocumentBytes: number` | — |

**使用的** [authorBaselineProjectionProvenance](migrate.md#authorbaselineprojectionprovenance) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L873) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## collapseToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#collapsetolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#collapsetolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#collapsetolite)

**使用场景**　把常规乐谱转成较小的 Lite 文件来分享。

**可以获得什么**　仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

单独的核心 JSON 值仅会崩溃,如果重新扩展完全重复。

~~~typescript
collapseToLite(value: unknown, maxEvents: number): Record<string, unknown>
~~~

**调用方式** `collapseToLite(value, maxEvents)`

**返回值** `Record<string, unknown>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L548) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage)

## ConversionResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#conversionresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#conversionresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#conversionresult)

**使用场景**　在应用中显示 Core 到 Lite 的转换结果。

**可以获得什么**　区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

Lite 转换结果及现有转换报告。

~~~typescript
type ConversionResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: ReturnType<typeof completedReport> } | { readonly status: "rejected"; readonly candidate?: never; readonly report: Readonly<Record<string, unknown>> }
~~~

**使用的** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[声明](../../../../../../sdk/typescript/src/lite.ts#L726) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convertCoreToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertcoretolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertcoretolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertcoretolite)

**使用场景**　把常规乐谱转成较小的 Lite 文件来分享。

**可以获得什么**　仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

将单独的核心比特转换为Lite,仅在准确的逻辑旋转验证后。

~~~typescript
convertCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**调用方式** `await convertCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**返回值** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L38) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5555)

## convertCoreToLiteResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertcoretoliteresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertcoretoliteresult)

**使用场景**　在应用中显示 Core 到 Lite 的转换结果。

**可以获得什么**　区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

返回 Core 乐曲的 Lite 候选或结构性拒绝报告。

~~~typescript
convertCoreToLiteResult(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**调用方式** `await convertCoreToLiteResult(source, maxInputBytes, maxOutputBytes, maxEvents, locations, omitSongFields)`

**返回值** `Promise<ConversionResult>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L732) · [操作约定](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [调用示例](../../../../../../examples/sdk/lite-projection/result.mjs#L26)

## convertLiteToCore

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertlitetocore) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertlitetocore) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertlitetocore)

**使用场景**　把 Lite 歌曲作为 Core 文件交给其他 DAW。

**可以获得什么**　识别原始 Lite 与转换结果，并保存 Core 的输出字节。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

序列化一个Lite扩展,并确定两个准确的对象。

~~~typescript
convertLiteToCore(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**调用方式** `await convertLiteToCore(source, maxInputBytes, maxOutputBytes, maxEvents, locations)`

**返回值** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L27) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5521)

## convertOstfpToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertostfptolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertostfptolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertostfptolite)

**使用场景**　检查是否能将包内乐谱作为 Lite 交付。

**可以获得什么**　明确指定外层包的处理后尝试转换，同时保留原项目标识。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过零以保留项目身份,或者明确识别可分配的拖拉机。

~~~typescript
convertOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations?: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>
~~~

**调用方式** `await convertOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations)`

**返回值** `Promise<IdentifiedConversion & { readonly report?: ReturnType<typeof completedReport>; }>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L125) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5656)

## convertOstfpToLiteResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#convertostfptoliteresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#convertostfptoliteresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#convertostfptoliteresult)

**使用场景**　查看 OSTFP 转换为 Lite 时无法保留的内容。

**可以获得什么**　获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回项目归档的 Lite 候选或结构性拒绝报告。

~~~typescript
convertOstfpToLiteResult(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string | null, maxOutputBytes: number, maxEvents: number, locations: LiteConversionLocations, omitSongFields?: readonly LiteOmittedSongField[]): Promise<ConversionResult>
~~~

**调用方式** `await convertOstfpToLiteResult(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, locations, omitSongFields)`

**返回值** `Promise<ConversionResult>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L742) · [操作约定](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [调用示例](../../../../../../examples/sdk/lite-projection/result.mjs#L40)

## DraftAudioRenderMigrationDiagnostic

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorendermigrationdiagnostic)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
DraftAudioRenderMigrationDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `documentPath: string` | — |
| `pointer: string` | — |

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1084)

## DraftAudioRenderProvenanceDiagnostic

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancediagnostic)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
DraftAudioRenderProvenanceDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `hopIndex: number` | — |
| `renderId: string` | — |

**使用的** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1467)

## DraftAudioRenderProvenanceHop

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancehop)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
DraftAudioRenderProvenanceHop
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: "score-edit" \| "migration"` | — |

**使用的** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1463)

## DraftAudioRenderProvenanceLimits

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftaudiorenderprovenancelimits)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
DraftAudioRenderProvenanceLimits
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `historyLimits: OstfpLimits` | — |
| `maxHops: number` | — |
| `maxTotalArchiveBytes: number` | — |
| `maxTotalExpandedBytes: number` | — |

**使用的** [inspectDraftAudioRenderProvenance](migrate.md#inspectdraftaudiorenderprovenance)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1456)

## DraftOstfpBaselineProjectionOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#draftostfpbaselineprojectionoptions)

**使用场景**　让 5.4 应用能打开受支持的制作项目。

**可以获得什么**　得到重新绑定了有效成员引用的 5.4 项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
DraftOstfpBaselineProjectionOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `preparedSession?: BaselinePreparedSessionProjection` | — |
| `maxArchivedEvidenceBytes?: number` | — |

**使用的** [projectCandidateOstfpToBaseline](migrate.md#projectcandidateostfptobaseline) · [projectDraftOstfpToBaseline](migrate.md#projectdraftostfptobaseline) · [verifyBaselinePreparedSessionProjection](migrate.md#verifybaselinepreparedsessionprojection)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L878)

## expandLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#expandlite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#expandlite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#expandlite)

**使用场景**　将用小节和和弦名编写的 Lite 歌曲展开成乐谱。

**可以获得什么**　得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

![将 4 bar 的 chord progression 放在 score 上的tick 上。](../../../../../images/api/zh/chord-chart.svg)

将 Lite 的四个小节展开为 Core 后，Am、F、C、G 各占一小节，均长 3840 tick。用各段的起点和长度即可在谱面上显示和弦名称。

将 JSON 逻辑值扩展到新鲜的 Core 5.4.0 在呼叫器选择的输出事件限制下。

~~~typescript
expandLite(value: unknown, maxEvents: number): { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }
~~~

**调用方式** `expandLite(value, maxEvents)`

**返回值** `{ format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { at: number; bpm: number; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources: never[]; }`

[声明](../../../../../../sdk/typescript/src/lite.ts#L415) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage)

## expandLiteBytes

[EN](../../../../en/sdk/reference/typescript/migrate.md#expandlitebytes) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#expandlitebytes) · [ES](../../../../es/sdk/reference/typescript/migrate.md#expandlitebytes)

**使用场景**　将用小节和和弦名编写的 Lite 歌曲展开成乐谱。

**可以获得什么**　得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

扩展有限的Lite UTF-8字节,同时保留原始字体。

~~~typescript
expandLiteBytes(source: Uint8Array, maxByteLength: number, maxEvents: number): { original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...
~~~

**调用方式** `expandLiteBytes(source, maxByteLength, maxEvents)`

**返回值** `{ original: ByteSequence; core: { format: string; version: string; ppq: number; song: Record<string, unknown>; timeline: { sections: { id: string; name: string; start: number; duration: number; }[]; tempoChanges: { ...; }[]; meterChanges: { ...; }[]; duration: number; barOrigin: number; }; ... 4 more ...; resources:...`

[声明](../../../../../../sdk/typescript/src/lite.ts#L8) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/first-chart/chart.mjs#L7)

## extractDraftOstfpBaselineBlockedCompanions

[EN](../../../../en/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#extractdraftostfpbaselineblockedcompanions)

**使用场景**　以原始状态保留无法投影到 5.4 的附属文档。

**可以获得什么**　取出无法投影的成员和原始 ZIP 标识。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

保留被阻止的伴侣比特与其准确的来源ZIP身份相结合。

~~~typescript
extractDraftOstfpBaselineBlockedCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**调用方式** `await extractDraftOstfpBaselineBlockedCompanions(source, limits, maxExtractedBytes)`

**返回值** `Promise<Readonly<{ scope: "draft-ostfp-baseline-blocked-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L820) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4632)

## extractOstfpMigrationEvidence

[EN](../../../../en/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence) · [ES](../../../../es/sdk/reference/typescript/migrate.md#extractostfpmigrationevidence)

**使用场景**　确定哪些既有证据需随迁移重新签发。

**可以获得什么**　核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

阅读准确的基线证据成员,需要明确的回报移民草案。

~~~typescript
extractOstfpMigrationEvidence(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...
~~~

**调用方式** `await extractOstfpMigrationEvidence(source, limits)`

**返回值** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; evidence:...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L47) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L900)

## extractOstfpMigrationReviewCompanions

[EN](../../../../en/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#extractostfpmigrationreviewcompanions)

**使用场景**　保留迁移后需要人工复核的附属资料。

**可以获得什么**　在重新绑定引用前，按原始字节提取相应的 5.4 成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

提取准确的基线成员需要审查之前草案重新连接。

~~~typescript
extractOstfpMigrationReviewCompanions(source: Uint8Array, limits: OstfpLimits, maxExtractedBytes: number): Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>
~~~

**调用方式** `await extractOstfpMigrationReviewCompanions(source, limits, maxExtractedBytes)`

**返回值** `Promise<Readonly<{ scope: "ostfp-migration-review-companion-extraction"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; entries: readonly Readonly<...>[]; extractedBytes: number; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L833) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2577)

## inspectDraftAudioRenderProvenance

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdraftaudiorenderprovenance)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在独立和累积历史限制下跟随一个雷达的宣布链条。

~~~typescript
inspectDraftAudioRenderProvenance(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, limits: DraftAudioRenderProvenanceLimits): Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>
~~~

**调用方式** `await inspectDraftAudioRenderProvenance(draft, renderId, limits)`

**返回值** `Promise<Readonly<{ status: "baseline" | "unlinked" | "incomplete"; hops: readonly DraftAudioRenderProvenanceHop[]; renderId: string; historyArchiveBytes: number; historyExpandedBytes: number; diagnostic: DraftAudioRenderProvenanceDiagnostic | null; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1473) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4234)

## inspectDraftHistoryProject

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdrafthistoryproject)

**使用场景**　打开项目历史中保存的 5.4 资料。

**可以获得什么**　可为历史 ZIP 另设大小上限并检查内容。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

明确开放一个历史基础项目在独立的ZIP限制下。

~~~typescript
inspectDraftHistoryProject(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>
~~~

**调用方式** `await inspectDraftHistoryProject(draft, historyId, limits)`

**返回值** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: Readonly<{ original: ByteSequence; archiveIdentity: Readonly<...>; ... 9 more ...; blockers: readonly Readonly<...>[]; }>; evidenceProfiles: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L316) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3882)

## inspectDraftHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdrafthistorysnapshot)

**使用场景**　从历史中重新打开编辑前的草案项目。

**可以获得什么**　指定所需快照并检查其中内容。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

明确地在独立的 ZIP 限制下打开一个记录的预编制草案项目。

~~~typescript
inspectDraftHistorySnapshot(draft: OstfpInspection<"6.0.0-draft.1">, historyId: string, limits: OstfpLimits): Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>
~~~

**调用方式** `await inspectDraftHistorySnapshot(draft, historyId, limits)`

**返回值** `Promise<Readonly<{ entry: Readonly<{ id: string; path: string; kind: string; formatVersion: string; sha256: string; byteLength: number; }>; project: OstfpWithExternalAssets<"6.0.0-draft.1">; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L353) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4049)

## inspectDraftOstfpBaselineCompanions

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectdraftostfpbaselinecompanions)

**使用场景**　降到 5.4 前检查哪些附属文档可随之迁移。

**可以获得什么**　识别阻碍投影的文档及原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查伴侣兼容性,而不构建基线包。

~~~typescript
inspectDraftOstfpBaselineCompanions(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/documents/${number}`; }>[]; }>>
~~~

**调用方式** `await inspectDraftOstfpBaselineCompanions(source, limits)`

**返回值** ``Promise<Readonly<{ scope: "draft-ostfp-baseline-companions"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; blockers: readonly Readonly<{ code: "generation-subject-reissue-required" | ... 2 more ... | "unsupported-companion"; ... 4 more ...; pointer: `/ 文件 / 美元{号}`; }>[]; }>>``

[声明](../../../../../../sdk/typescript/src/conversion.ts#L815) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4596)

## inspectMigratedGenerationLineage

[EN](../../../../en/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage) · [ES](../../../../es/sdk/reference/typescript/migrate.md#inspectmigratedgenerationlineage)

**使用场景**　追溯当前生成 Context 源自哪个请求和候选。

**可以获得什么**　将选中的历史候选与新 Context 的依据关联起来。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

将新草案与一个明确选择的历史候选人相结合。

~~~typescript
inspectMigratedGenerationLineage(source: Uint8Array, limits: OstfpLimits, draft: Uint8Array, draftLimits: OstfpLimits, context: Uint8Array, maxContextBytes: number, selection: MigratedGenerationSelection): Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>
~~~

**调用方式** `await inspectMigratedGenerationLineage(source, limits, draft, draftLimits, context, maxContextBytes, selection)`

**返回值** `Promise<Readonly<{ historical: Readonly<{ packageIdentity: Readonly<ArtifactIdentity>; documentIdentity: Readonly<ArtifactIdentity>; documentPath: string; ... 4 more ...; snapshotIdentity: ArtifactIdentity; }>; fresh: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L174) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L992)

## LiteCollapseError

[EN](../../../../en/sdk/reference/typescript/migrate.md#litecollapseerror) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapseerror) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litecollapseerror)

**使用场景**　向作者解释乐谱中哪些部分无法转为 Lite。

**可以获得什么**　查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~typescript
LiteCollapseError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `issues: readonly LiteCollapseIssue[]` | — |
| `report?: Readonly<Record<string, unknown>>` | — |
| `constructor(readonly pointer: string, readonly reason: LiteCollapseReason, readonly documentPath?: string, issues: readonly LiteCollapseIssue[] = [{ pointer, reason }], readonly truncated = false): LiteCollapseError` | — |

[声明](../../../../../../sdk/typescript/src/lite.ts#L522) · [操作约定](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[EN](../../../../en/sdk/reference/typescript/migrate.md#litecollapseissue) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapseissue) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litecollapseissue)

**使用场景**　向作者解释乐谱中哪些部分无法转为 Lite。

**可以获得什么**　查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~typescript
LiteCollapseIssue
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pointer: string` | — |
| `reason: LiteCollapseReason` | — |
| `documentPath?: string` | — |

[声明](../../../../../../sdk/typescript/src/lite.ts#L514)

## LiteCollapseReason

[EN](../../../../en/sdk/reference/typescript/migrate.md#litecollapsereason) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litecollapsereason) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litecollapsereason)

**使用场景**　向作者解释乐谱中哪些部分无法转为 Lite。

**可以获得什么**　查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~typescript
type LiteCollapseReason = "outside-subset" | "source-member" | "missing-member" | "array-length" | "different-value"
~~~

[声明](../../../../../../sdk/typescript/src/lite.ts#L512)

## LiteConversionLocations

[EN](../../../../en/sdk/reference/typescript/migrate.md#liteconversionlocations) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#liteconversionlocations) · [ES](../../../../es/sdk/reference/typescript/migrate.md#liteconversionlocations)

**使用场景**　把 Lite 歌曲作为 Core 文件交给其他 DAW。

**可以获得什么**　识别原始 Lite 与转换结果，并保存 Core 的输出字节。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
LiteConversionLocations
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sourceUri: string` | — |
| `outputUri: string` | — |

**使用的** [convertCoreToLite](migrate.md#convertcoretolite) · [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertLiteToCore](migrate.md#convertlitetocore) · [convertOstfpToLite](migrate.md#convertostfptolite) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult)

[声明](../../../../../../sdk/typescript/src/lite.ts#L14) · [操作约定](../../API_REFERENCE.md#lite-expansion)

## LiteOmittedSongField

[EN](../../../../en/sdk/reference/typescript/migrate.md#liteomittedsongfield) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#liteomittedsongfield) · [ES](../../../../es/sdk/reference/typescript/migrate.md#liteomittedsongfield)

**使用场景**　以 Lite 交换时允许省略部分歌曲信息。

**可以获得什么**　可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type LiteOmittedSongField = "subtitle" | "description" | "languages"
~~~

**使用的** [convertCoreToLiteResult](migrate.md#convertcoretoliteresult) · [convertOstfpToLiteResult](migrate.md#convertostfptoliteresult) · [projectCoreToLite](migrate.md#projectcoretolite) · [projectOstfpToLite](migrate.md#projectostfptolite)

[声明](../../../../../../sdk/typescript/src/lite.ts#L49)

## LiteWindowNote

[EN](../../../../en/sdk/reference/typescript/migrate.md#litewindownote) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#litewindownote) · [ES](../../../../es/sdk/reference/typescript/migrate.md#litewindownote)

**使用场景**　只读取与 Lite 乐谱当前所示小节相交的旋律音符。

**可以获得什么**　取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~typescript
LiteWindowNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

**使用的** [readLiteNoteWindow](migrate.md#readlitenotewindow)

[声明](../../../../../../sdk/typescript/src/lite-note-window.ts#L4)

## matchesMigrationHistoryMember

[EN](../../../../en/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember) · [ES](../../../../es/sdk/reference/typescript/migrate.md#matchesmigrationhistorymember)

**使用场景**　核对提取的历史文件是否就是记录的原件。

**可以获得什么**　比较声明标识与实际字节，判断是否一致。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

比较已被限制的历史成员与其确切身份。

~~~typescript
matchesMigrationHistoryMember(member: ByteSequence, expected: ArtifactIdentity): Promise<boolean>
~~~

**调用方式** `await matchesMigrationHistoryMember(member, expected)`

**返回值** `Promise<boolean>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L417) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5190)

## migrateCoreToNativeDraft

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratecoretonativedraft) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratecoretonativedraft) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratecoretonativedraft)

**使用场景**　将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。

**可以获得什么**　识别并保留迁移后的 Core 和原始 5.4 资料。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

5.4 核心的独立转移,并返回两个准确的对象。

~~~typescript
migrateCoreToNativeDraft(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**调用方式** `await migrateCoreToNativeDraft(source, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L478) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L822)

## migrateCoreWithSuppliedResources

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratecorewithsuppliedresources)

**使用场景**　连同本地录音迁移旧歌曲文件

**可以获得什么**　按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![核对两个时长相同的 WAV](../../../../../images/workshop/zh/recording-identity.svg)

两段 Daybreak 录音均长 15 秒。第四小节不同，只有原始录音匹配保存的哈希。

由宿主提供每个已声明素材的字节，将独立的 5.4 歌曲文件迁移到 6.0。

~~~typescript
migrateCoreWithSuppliedResources(source: Uint8Array, suppliedResources: ReadonlyMap<string, Uint8Array>, maxScoreBytes: number, maxResourceBytes: number, maxTotalResourceBytes: number): Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>
~~~

**调用方式** `await migrateCoreWithSuppliedResources(source, suppliedResources, maxScoreBytes, maxResourceBytes, maxTotalResourceBytes)`

**返回值** `Promise<Readonly<{ migration: Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<...>; inspection: CoreInspection<...>; }>; resources: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L423) · [操作约定](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [调用示例](../../../../../../examples/sdk/workshop/upgrade-with-media.mjs#L7)

## MigratedGenerationSelection

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratedgenerationselection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedgenerationselection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratedgenerationselection)

**使用场景**　追溯当前生成 Context 源自哪个请求和候选。

**可以获得什么**　将选中的历史候选与新 Context 的依据关联起来。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
MigratedGenerationSelection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `candidateId: string` | — |
| `contextRole: "base" \| "output"` | — |
| `snapshotLimits: OstfpLimits` | — |

**使用的** [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest) · [inspectMigratedGenerationLineage](migrate.md#inspectmigratedgenerationlineage)

[声明](../../../../../../sdk/typescript/src/conversion.ts#L182)

## migrateDraftCoreToCandidate

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratedraftcoretocandidate)

**使用场景**　将草案格式的乐谱或项目包迁移到后续候选格式。

**可以获得什么**　在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将一个单独的设计核心转换为验证基线兼容的子组。

~~~typescript
migrateDraftCoreToCandidate(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**调用方式** `await migrateDraftCoreToCandidate(source, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L508) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L823)

## migrateDraftOstfpToCandidate

[EN](../../../../en/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migratedraftostfptocandidate)

**使用场景**　将草案格式的乐谱或项目包迁移到后续候选格式。

**可以获得什么**　在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

转换一个破碎的 OSTFP 草案,保留其原始 ZIP 和未改变的会员字节。

~~~typescript
migrateDraftOstfpToCandidate(source: Uint8Array, limits: OstfpLimits, options: { readonly reissueAudioRenders?: boolean } = {}): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>
~~~

**调用方式** `await migrateDraftOstfpToCandidate(source, limits, options)`

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: OstfpWithExternalAssets<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L636) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L18)

## migrateOstfpToNativeDraft

[EN](../../../../en/sdk/reference/typescript/migrate.md#migrateostfptonativedraft) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#migrateostfptonativedraft) · [ES](../../../../es/sdk/reference/typescript/migrate.md#migrateostfptonativedraft)

**使用场景**　从 5.4 项目创建草案格式的包。

**可以获得什么**　取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

写下并重新打开一个合格的基线包的草案1迁移。

~~~typescript
migrateOstfpToNativeDraft(source: Uint8Array, limits: OstfpLimits, options: OstfpMigrationOptions = {}): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...
~~~

**调用方式** `await migrateOstfpToNativeDraft(source, limits, options)`

**返回值** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; output: B...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L559) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L17)

## MusicXmlInitialTempoPreview

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlinitialtempopreview)

**使用场景**　在导入 Core 前审阅 MusicXML 起始速度。

**可以获得什么**　查看播放速度、印刷速度、两个文件标识和省略元素的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

审阅数据和两个起始速度输入的确切标识。

~~~typescript
type MusicXmlInitialTempoPreview = ReturnType<typeof preview> & { readonly baseSha256: string; readonly sourceSha256: string; }
~~~

**使用的** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[声明](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L33)

## MusicXmlOstfpRepeatOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatoptions)

**使用场景**　请求审阅反复中的录音

**可以获得什么**　指定目标 Performance Plan 及是否审阅录音。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

指定有限计划，并可选择审阅原生录音的源帧。

~~~typescript
MusicXmlOstfpRepeatOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `reviewRecordings?: boolean` | — |

**使用的** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L34)

## MusicXmlOstfpRepeatPreview

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatpreview)

**使用场景**　将 MusicXML 反复导入 OSTFP 前进行检查。

**可以获得什么**　核对小节映射、Visit 顺序及变更成员。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

查看有限反复、归档的精确标识及拟变更成员。

~~~typescript
type MusicXmlOstfpRepeatPreview = Omit<MusicXmlRepeatPreview, "kind"> & { readonly kind: "MusicXMLRepeatPackagePreview"; readonly packageSha256: string; readonly changedMembers: readonly string[]; readonly recordingReview?: Awaited<ReturnType<typeof reviewNativeRecordings>>; }
~~~

**使用的** [previewMusicXmlOstfpRepeat](migrate.md#previewmusicxmlostfprepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L26)

## MusicXmlOstfpRepeatResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatresult)

**使用场景**　查看 OSTFP 反复候选及变更成员

**可以获得什么**　获取候选项目包、变更成员及输入和输出的标识。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

暂存的项目包，或列出拟省略内容的严格拒绝结果。

~~~typescript
type MusicXmlOstfpRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: PackageReport & { readonly output: PackageIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: PackageReport }
~~~

**使用的** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L52)

## MusicXmlOstfpRepeatStageOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlostfprepeatstageoptions)

**使用场景**　应用已确认的 OSTFP 反复预览

**可以获得什么**　指定目标计划及格式省略策略。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

传入已审阅的项目包预览，并决定是否省略不支持的格式。

~~~typescript
MusicXmlOstfpRepeatStageOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `accepted: MusicXmlOstfpRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**使用的** [stageMusicXmlOstfpRepeat](migrate.md#stagemusicxmlostfprepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L39)

## MusicXmlRepeatOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatoptions)

**使用场景**　指定加入 Core 的 Performance Plan ID。

**可以获得什么**　为候选指定 ID，并匹配相同的已保存计划。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

指定已有 Core Score 中有限 Performance Plan 的标识。

~~~typescript
MusicXmlRepeatOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `planId: string` | — |

**使用的** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L13)

## MusicXmlRepeatPreview

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatpreview)

**使用场景**　导入现有 Core 前先核对 MusicXML 反复。

**可以获得什么**　核对小节映射、Visit 顺序及三项输入的 SHA-256。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查有限 Visit 和 XML、Core、小节映射的准确标识。

~~~typescript
type MusicXmlRepeatPreview = ReturnType<typeof planRepeat> & { readonly sourceSha256: string; readonly baseSha256: string; readonly mappingSha256: string; }
~~~

**使用的** [previewMusicXmlRepeat](migrate.md#previewmusicxmlrepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L24) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlRepeatResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatresult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatresult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatresult)

**使用场景**　查看反复导入结果与转换损失。

**可以获得什么**　查看完整、部分或拒绝结果以及输入和输出标识。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

暂存的反复候选，或含格式省略的严格模式拒绝结果。

~~~typescript
type MusicXmlRepeatResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: RepeatReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: RepeatReport }
~~~

**使用的** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L40)

## MusicXmlRepeatStageOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmlrepeatstageoptions)

**使用场景**　指定已审阅的反复及允许省略的格式。

**可以获得什么**　根据预览和省略政策核对暂存候选。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

提供准确的预览，并明确是否省略不支持的格式。

~~~typescript
MusicXmlRepeatStageOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `accepted: MusicXmlRepeatPreview` | — |
| `allowOmissions?: boolean` | — |

**使用的** [stageMusicXmlRepeat](migrate.md#stagemusicxmlrepeat)

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L18)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltempoerror) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempoerror) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltempoerror)

**使用场景**　确定 MusicXML 速度导入失败的原因。

**可以获得什么**　通过代码区分无效输入、预览后的变更和速度冲突。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

MusicXML 起始速度操作的诊断。

~~~typescript
MusicXmlTempoError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(readonly code: string, message: string): MusicXmlTempoError` | — |

[声明](../../../../../../sdk/typescript/src/musicxml-tempo.ts#L13) · [操作约定](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## MusicXmlTempoOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltempooptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempooptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltempooptions)

**使用场景**　将印刷速度标记映射到起始小节。

**可以获得什么**　指定对应的起始小节和新速度标记的 ID。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

用于映射或插入印刷起始速度标记的 Notation ID。

~~~typescript
MusicXmlTempoOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `measureId?: string` | — |
| `markId?: string` | — |

**使用的** [previewMusicXmlInitialTempo](migrate.md#previewmusicxmlinitialtempo)

[声明](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L20)

## MusicXmlTempoResult

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltemporesult) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltemporesult) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltemporesult)

**使用场景**　显示起始速度导入是完整还是部分转换。

**可以获得什么**　区分完整、部分和拒绝结果，并查看候选与省略位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

起始速度候选，或附省略位置的严格拒绝。

~~~typescript
type MusicXmlTempoResult = | { readonly status: "complete" | "partial"; readonly candidate: ByteSequence; readonly report: TempoReport & { readonly output: CoreIdentity } } | { readonly status: "rejected"; readonly candidate?: never; readonly report: TempoReport }
~~~

**使用的** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[声明](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L48)

## MusicXmlTempoStageOptions

[EN](../../../../en/sdk/reference/typescript/migrate.md#musicxmltempostageoptions) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#musicxmltempostageoptions) · [ES](../../../../es/sdk/reference/typescript/migrate.md#musicxmltempostageoptions)

**使用场景**　检查审阅后原始 XML 或 Core 是否变更。

**可以获得什么**　用两个 SHA-256 与省略策略在应用前检查候选。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

已审阅的 XML 和 Core 标识及调用方的省略策略。

~~~typescript
MusicXmlTempoStageOptions
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `expectedSourceSha256: string` | — |
| `expectedBaseSha256: string` | — |
| `allowOmissions?: boolean` | — |

**使用的** [stageMusicXmlInitialTempo](migrate.md#stagemusicxmlinitialtempo)

[声明](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L26)

## planNativeOstfpMigration

[EN](../../../../en/sdk/reference/typescript/migrate.md#plannativeostfpmigration) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#plannativeostfpmigration) · [ES](../../../../es/sdk/reference/typescript/migrate.md#plannativeostfpmigration)

**使用场景**　开始迁移前核对 5.4 项目是否满足条件。

**可以获得什么**　在保留原 ZIP 的同时确认迁移资格和支持范围。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

确定对包装原型的可用性,而无需写作或重新链接。

~~~typescript
planNativeOstfpMigration(source: Awaited<ReturnType<typeof inspectOstfpMigrationSource>>, options: OstfpMigrationOptions = {}): Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>
~~~

**调用方式** `planNativeOstfpMigration(source, options)`

**返回值** `Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L28) · [操作约定](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L840)

## planOstfpGenerationReissue

[EN](../../../../en/sdk/reference/typescript/migrate.md#planostfpgenerationreissue) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#planostfpgenerationreissue) · [ES](../../../../es/sdk/reference/typescript/migrate.md#planostfpgenerationreissue)

**使用场景**　准备将旧生成请求或 Context 重新绑定到迁移结果。

**可以获得什么**　核对请求历史与关联资料，选择需重新签发的对象。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

在任何草案证据重新发布之前,检查历史世代背景。

~~~typescript
planOstfpGenerationReissue(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...
~~~

**调用方式** `await planOstfpGenerationReissue(source, limits, snapshotLimits)`

**返回值** `Promise<Readonly<{ plan: Readonly<{ eligible: boolean; blockers: readonly Readonly<Readonly<{ code: string; path: string; } | { code: string; id: string; } | { diagnostic: Readonly<Diagnostic>; pointer?: string; code: string; path: string; } | { ...; }>>[]; ... 7 more ...; reissueAudioRenders: boolean; }>; contexts:...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L86) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../examples/sdk/generation_from_history.mjs#L22)

## previewMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo) · [ES](../../../../es/sdk/reference/typescript/migrate.md#previewmusicxmlinitialtempo)

**使用场景**　在导入 Core 前审阅 MusicXML 起始速度。

**可以获得什么**　查看播放速度、印刷速度、两个文件标识和省略元素的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预览将 MusicXML 4.0 起始速度导入 OSTF Core 6.0.0。

~~~typescript
previewMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoOptions = {}): Promise<MusicXmlInitialTempoPreview>
~~~

**调用方式** `await previewMusicXmlInitialTempo(xml, score, options)`

**返回值** `Promise<MusicXmlInitialTempoPreview>`

[声明](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L181) · [操作约定](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L83)

## previewMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#previewmusicxmlostfprepeat)

**使用场景**　将 MusicXML 反复导入 OSTFP 前进行检查。

**可以获得什么**　核对小节映射、Visit 顺序及变更成员。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在 OSTFP 2.0 中预览 MusicXML 有限反复，并可选择审阅原生录音区间。

~~~typescript
previewMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, reviewRecordings = false }: MusicXmlOstfpRepeatOptions): Promise<MusicXmlOstfpRepeatPreview>
~~~

**调用方式** `await previewMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, reviewRecordings = false })`

**返回值** `Promise<MusicXmlOstfpRepeatPreview>`

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L252)

## previewMusicXmlRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#previewmusicxmlrepeat)

**使用场景**　导入现有 Core 前先核对 MusicXML 反复。

**可以获得什么**　核对小节映射、Visit 顺序及三项输入的 SHA-256。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在 Core 6.0.0 Score 中预览显式映射小节的 MusicXML 有限反复。

~~~typescript
previewMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId }: MusicXmlRepeatOptions): Promise<MusicXmlRepeatPreview>
~~~

**调用方式** `await previewMusicXmlRepeat(xml, score, mapping, { planId })`

**返回值** `Promise<MusicXmlRepeatPreview>`

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L35)

## projectCandidateCoreToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectcandidatecoretobaseline)

**使用场景**　向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。

**可以获得什么**　在回迁可重现原谱的范围内，得到 5.4 Core 投影。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个候选人核心到 5.4 时,仅播放的版本重复了准确的候选人比特。

~~~typescript
projectCandidateCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**调用方式** `await projectCandidateCoreToBaseline(source, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L541) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L821)

## projectCandidateOstfpToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectcandidateostfptobaseline)

**使用场景**　让 5.4 应用能打开受支持的制作项目。

**可以获得什么**　得到重新绑定了有效成员引用的 5.4 项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

与支持的活跃伴侣一起设计一个候选人包到固定 5.4。

~~~typescript
projectCandidateOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**调用方式** `await projectCandidateOstfpToBaseline(source, limits, options)`

**返回值** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L890) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L21)

## projectCoreToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectcoretolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectcoretolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectcoretolite)

**使用场景**　以 Lite 交换时允许省略部分歌曲信息。

**可以获得什么**　可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

项目单独的核心到Lite与明确授权的歌曲数据错误。

~~~typescript
projectCoreToLite(source: Uint8Array, maxInputBytes: number, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**调用方式** `await projectCoreToLite(source, maxInputBytes, maxOutputBytes, maxEvents, omitSongFields, locations)`

**返回值** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L60) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/lite-projection/inspect.mjs#L6)

## projectDraftCoreToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectdraftcoretobaseline)

**使用场景**　向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。

**可以获得什么**　在回迁可重现原谱的范围内，得到 5.4 Core 投影。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

项目独立设计核心,当基线迁移重复准确输入时。

~~~typescript
projectDraftCoreToBaseline(source: Uint8Array, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>
~~~

**调用方式** `await projectDraftCoreToBaseline(source, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; inspection: CoreInspection<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L522) · [操作约定](../../API_REFERENCE.md#standalone-draft-core-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L896)

## projectDraftOstfpToBaseline

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectdraftostfptobaseline)

**使用场景**　让 5.4 应用能打开受支持的制作项目。

**可以获得什么**　得到重新绑定了有效成员引用的 5.4 项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

创建现有活跃的草案会员到一个 5.4 包与新连接的同事。

~~~typescript
projectDraftOstfpToBaseline(source: Uint8Array, limits: OstfpLimits, options: DraftOstfpBaselineProjectionOptions = {}): Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...
~~~

**调用方式** `await projectDraftOstfpToBaseline(source, limits, options)`

**返回值** `Promise<Readonly<{ omittedHistoryIds: readonly string[]; archivedEvidence?: Readonly<{ entries: readonly Readonly<{ blocker: Readonly<{ code: "generation-subject-reissue-required" | "reproducibility-subject-reissue-required" | "distributed-session-state-projection-required" | "unsupported-companion"; ... 4 more ...;...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L884) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1101)

## projectOstfpToLite

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectostfptolite) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectostfptolite) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectostfptolite)

**使用场景**　将仅含 Score 的项目导出为乐队使用的 Lite 文件。

**可以获得什么**　只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

将仅封装 Score 的项目导出为 Lite，并在归档的 Score 成员中定位获准省略的字段。

~~~typescript
projectOstfpToLite(source: Uint8Array, limits: OstfpLimits, wrapperProjectId: string, maxOutputBytes: number, maxEvents: number, omitSongFields: readonly LiteOmittedSongField[], locations: LiteConversionLocations): Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>
~~~

**调用方式** `await projectOstfpToLite(source, limits, wrapperProjectId, maxOutputBytes, maxEvents, omitSongFields, locations)`

**返回值** `Promise<IdentifiedConversion & { readonly report: ReturnType<typeof completedReport>; }>`

[声明](../../../../../../sdk/typescript/src/lite.ts#L135) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/lite-projection/project.mjs#L6)

## projectOstfpToScore

[EN](../../../../en/sdk/reference/typescript/migrate.md#projectostfptoscore) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#projectostfptoscore) · [ES](../../../../es/sdk/reference/typescript/migrate.md#projectostfptoscore)

**使用场景**　只将含素材项目中的乐谱交给另一应用。

**可以获得什么**　提取当前乐谱，同时单独保留原始 OSTFP。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

明确设计一个包到其现有分数;保留包单独。

~~~typescript
projectOstfpToScore(packageView: OstfpInspection): Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>
~~~

**调用方式** `projectOstfpToScore(packageView)`

**返回值** `Readonly<{ direction: "OSTFP 1.4.0 / Core 5.4.0 -> Core 5.4.0"; originalPackage: ByteSequence; output: ByteSequence; omittedMemberPaths: readonly string[]; unresolvedExternalAssetIds: readonly string[]; }>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1542) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../examples/sdk/inspect_ostfp.mjs#L19)

## readLiteNoteWindow

[EN](../../../../en/sdk/reference/typescript/migrate.md#readlitenotewindow) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#readlitenotewindow) · [ES](../../../../es/sdk/reference/typescript/migrate.md#readlitenotewindow)

**使用场景**　只读取与 Lite 乐谱当前所示小节相交的旋律音符。

**可以获得什么**　取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

![Lite score 选择的范围和跨界旋律的笔记](../../../../../images/api/zh/lite-note-window.svg)

横条表示各音符发声的区间。选区横跨小节线。对于每个与选区相交的音符，都可以读取其原始起点和时长。

阅读完整的笔记门在960-PPQ歌曲坐标中交叉(startTick, endTick)。

~~~typescript
readLiteNoteWindow(source: Uint8Array, startTick: number, endTick: number, maxInputBytes: number, maxEvents: number): LiteWindowNote[]
~~~

**调用方式** `readLiteNoteWindow(source, startTick, endTick, maxInputBytes, maxEvents)`

**返回值** `LiteWindowNote[]`

[声明](../../../../../../sdk/typescript/src/lite-note-window.ts#L14) · [操作约定](../../API_REFERENCE.md#read-a-lite-note-window) · [调用示例](../../../../../../examples/sdk/note-window/read.mjs#L4)

## restoreCandidateHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restorecandidatehistorysnapshot)

**使用场景**　取回先前编辑时的项目。

**可以获得什么**　读取指定历史成员中保存的原始 ZIP 字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

恢复选定的项目历史成员的准确比特。

~~~typescript
restoreCandidateHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**调用方式** `await restoreCandidateHistorySnapshot(source, limits, historyId, historyLimits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L393) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot) · [调用示例](../../../../../../examples/sdk/tools-editing/bind-production-wave.mjs#L15)

## restoreCandidateMigrationSource

[EN](../../../../en/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restorecandidatemigrationsource)

**使用场景**　从迁移结果中找回原来的 5.4 项目。

**可以获得什么**　提取迁移时保留的原始数据，还原迁移前的文件。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

从一个候选人包中返回准确的基线移民来源。

~~~typescript
restoreCandidateMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**调用方式** `await restoreCandidateMigrationSource(source, limits, historyLimits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L337) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/candidate_migration_roundtrip.mjs#L22)

## restoreDraftHistorySnapshot

[EN](../../../../en/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restoredrafthistorysnapshot)

**使用场景**　取回先前编辑时的项目。

**可以获得什么**　读取指定历史成员中保存的原始 ZIP 字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回所选择的项目草案历史成员,而无需重新播放或应用。

~~~typescript
restoreDraftHistorySnapshot(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>
~~~

**调用方式** `await restoreDraftHistorySnapshot(source, limits, historyId, historyLimits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<{ sha256: string; byteLength: number; }>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L359) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restoreDraftMigrationSource

[EN](../../../../en/sdk/reference/typescript/migrate.md#restoredraftmigrationsource) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#restoredraftmigrationsource) · [ES](../../../../es/sdk/reference/typescript/migrate.md#restoredraftmigrationsource)

**使用场景**　从迁移结果中找回原来的 5.4 项目。

**可以获得什么**　提取迁移时保留的原始数据，还原迁移前的文件。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回准确的基因移民来源,独立限制和重新检查。

~~~typescript
restoreDraftMigrationSource(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**调用方式** `await restoreDraftMigrationSource(source, limits, historyLimits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; historyId: string; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L331) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../examples/sdk/generation_from_history.mjs#L18)

## stageMusicXmlInitialTempo

[EN](../../../../en/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo) · [ES](../../../../es/sdk/reference/typescript/migrate.md#stagemusicxmlinitialtempo)

**使用场景**　从已审阅的 MusicXML 生成包含起始速度的 Core 候选。

**可以获得什么**　核对两个输入，并根据省略策略返回候选和转换报告。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

生成已审阅的起始速度候选，默认拒绝已报告的省略。

~~~typescript
stageMusicXmlInitialTempo(xml: Uint8Array, score: Uint8Array, options: MusicXmlTempoStageOptions): Promise<MusicXmlTempoResult>
~~~

**调用方式** `await stageMusicXmlInitialTempo(xml, score, options)`

**返回值** `Promise<MusicXmlTempoResult>`

[声明](../../../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L191) · [操作约定](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_tempo_conversion_cases.mjs#L86)

## stageMusicXmlOstfpRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#stagemusicxmlostfprepeat)

**使用场景**　将已审查的 MusicXML 反复应用到 OSTFP。

**可以获得什么**　记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

暂存已审阅的 OSTFP 反复，重新绑定变更后的 Score 和附属文档并保留素材。

~~~typescript
stageMusicXmlOstfpRepeat(xml: Uint8Array, packageBytes: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false, reviewRecordings = false }: MusicXmlOstfpRepeatStageOptions): Promise<MusicXmlOstfpRepeatResult>
~~~

**调用方式** `await stageMusicXmlOstfpRepeat(xml, packageBytes, mapping, { planId, accepted, allowOmissions = false, reviewRecordings = false })`

**返回值** `Promise<MusicXmlOstfpRepeatResult>`

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L254)

## stageMusicXmlRepeat

[EN](../../../../en/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat) · [ES](../../../../es/sdk/reference/typescript/migrate.md#stagemusicxmlrepeat)

**使用场景**　将已审核的 MusicXML 反复应用到 Core 播放顺序。

**可以获得什么**　核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

核对三项输入和拟省略的格式，并暂存已接受的反复计划。

~~~typescript
stageMusicXmlRepeat(xml: Uint8Array, score: Uint8Array, mapping: Uint8Array, { planId, accepted, allowOmissions = false }: MusicXmlRepeatStageOptions): Promise<MusicXmlRepeatResult>
~~~

**调用方式** `await stageMusicXmlRepeat(xml, score, mapping, { planId, accepted, allowOmissions = false })`

**返回值** `Promise<MusicXmlRepeatResult>`

[声明](../../../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/check_repeat_conversion_cases.mjs#L39)

## validateBaselineAudioRenderProjections

[EN](../../../../en/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections) · [ES](../../../../es/sdk/reference/typescript/migrate.md#validatebaselineaudiorenderprojections)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

审计宣布基线Render投影与提供的草案的一次重复。

~~~typescript
validateBaselineAudioRenderProjections(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>
~~~

**调用方式** `await validateBaselineAudioRenderProjections(baselineSource, baselineLimits, draftSource, draftLimits, options)`

**返回值** `Promise<Readonly<{ scope: "baseline-audio-render-projections"; verified: readonly Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>[]; diagnostics: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1110) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3852)

## validateDraftAudioRenderMigrations

[EN](../../../../en/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations) · [ES](../../../../es/sdk/reference/typescript/migrate.md#validatedraftaudiorendermigrations)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

审查所有声明的移民声明,单一有限阅读的来源历史。

~~~typescript
validateDraftAudioRenderMigrations(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...
~~~

**调用方式** `await validateDraftAudioRenderMigrations(source, limits, historyLimits)`

**返回值** `Promise<Readonly<{ scope: "draft-audio-render-migrations"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAud...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1407) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4180)

## validateDraftAudioRenderScoreEdits

[EN](../../../../en/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits) · [ES](../../../../es/sdk/reference/typescript/migrate.md#validatedraftaudiorenderscoreedits)

**使用场景**　检查乐谱元数据编辑后重新签发的渲染记录。

**可以获得什么**　可针对单个对象或全部记录核对其与编辑前快照的联系。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

审计声明得分的转换数据提供一个有限的阅读预编历史。

~~~typescript
validateDraftAudioRenderScoreEdits(source: Uint8Array, limits: OstfpLimits, historyLimits: OstfpLimits): Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...
~~~

**调用方式** `await validateDraftAudioRenderScoreEdits(source, limits, historyLimits)`

**返回值** `Promise<Readonly<{ scope: "draft-audio-render-score-edits"; verified: readonly Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>[]; diagnostics: readonly DraftAu...`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1412) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4165)

## verifyBaselineAudioRenderProjection

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifybaselineaudiorenderprojection)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查选定的基线Render和所有由投影重复的会员。

~~~typescript
verifyBaselineAudioRenderProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, renderId: string, draftSource: Uint8Array, draftLimits: OstfpLimits, options: BaselineAudioRenderReplayOptions = {}): Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>
~~~

**调用方式** `await verifyBaselineAudioRenderProjection(baselineSource, baselineLimits, renderId, draftSource, draftLimits, options)`

**返回值** `Promise<Readonly<{ draftIdentity: Readonly<ArtifactIdentity>; baselineIdentity: Readonly<ArtifactIdentity>; productionPath: string; renderId: string; sourceRenderId: string; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1100) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1116)

## verifyBaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifybaselinepreparedsessionprojection)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

重演一个基线准备的会议,使用独立供应的参与者<unk>。

~~~typescript
verifyBaselinePreparedSessionProjection(baselineSource: Uint8Array, baselineLimits: OstfpLimits, draftSource: Uint8Array, draftLimits: OstfpLimits, preparedSession: BaselinePreparedSessionProjection, options: Pick<DraftOstfpBaselineProjectionOptions, "maxArchivedEvidenceBytes"> = {}): Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**调用方式** `await verifyBaselinePreparedSessionProjection(baselineSource, baselineLimits, draftSource, draftLimits, preparedSession, options)`

**返回值** `Promise<Readonly<{ baselineIdentity: Readonly<ArtifactIdentity>; draftIdentity: Readonly<ArtifactIdentity>; sessionIdentity: Readonly<ArtifactIdentity>; sourceSessionIdentity: Readonly<...>; scoreIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1176) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4141)

## verifyCandidateAudioRenderMigration

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifycandidateaudiorendermigration)

**使用场景**　核实迁移到候选格式的渲染依据。

**可以获得什么**　用历史草案资料重现迁移，与目标 ZIP 逐字节比较。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过重新播放选定的存档草案,确认准确的候选人ZIP字节。

~~~typescript
verifyCandidateAudioRenderMigration(source: Uint8Array, limits: OstfpLimits, historyId: string, historyLimits: OstfpLimits): Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>
~~~

**调用方式** `await verifyCandidateAudioRenderMigration(source, limits, historyId, historyLimits)`

**返回值** `Promise<Readonly<{ sourceHistoryId: string; sourceIdentity: Readonly<ArtifactIdentity>; outputIdentity: Readonly<ArtifactIdentity>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L745) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3810)

## verifyDraftAudioRenderMigration

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifydraftaudiorendermigration)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过检查两个档案的连接和准确的迁移转换来验证一个回报。

~~~typescript
verifyDraftAudioRenderMigration(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**调用方式** `await verifyDraftAudioRenderMigration(draft, renderId, historyLimits)`

**返回值** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1375) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3893)

## verifyDraftAudioRenderScoreEdit

[EN](../../../../en/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit) · [JA](../../../../ja/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit) · [ES](../../../../es/sdk/reference/typescript/migrate.md#verifydraftaudiorenderscoreedit)

**使用场景**　检查乐谱元数据编辑后重新签发的渲染记录。

**可以获得什么**　可针对单个对象或全部记录核对其与编辑前快照的联系。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个 Score 数据显示反对其有限的预编辑截图。

~~~typescript
verifyDraftAudioRenderScoreEdit(draft: OstfpInspection<"6.0.0-draft.1">, renderId: string, historyLimits: OstfpLimits): Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>
~~~

**调用方式** `await verifyDraftAudioRenderScoreEdit(draft, renderId, historyLimits)`

**返回值** `Promise<Readonly<{ renderId: string; originalRenderId: string; sourceHistoryId: string; productionPath: string; historyIdentity: Readonly<{ sha256: string; byteLength: number; }>; outputIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/conversion.ts#L1380) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4063)
