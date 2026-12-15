<a id="python--read-lite-and-convert-formats"></a>
# Python · 读取 Lite 并转换格式

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/migrate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/migrate.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/migrate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](migrate.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/migrate.md)



读取 Lite 并转换格式

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [append_candidate_history_snapshot](#append_candidate_history_snapshot) | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 |
| [author_baseline_projection_provenance](#author_baseline_projection_provenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [author_migrated_generation_context](#author_migrated_generation_context) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [author_migrated_generation_request](#author_migrated_generation_request) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [author_migrated_reproducibility_subject](#author_migrated_reproducibility_subject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [BaselineAudioRenderProjectionValidation](#baselineaudiorenderprojectionvalidation) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselineAudioRenderProjectionVerification](#baselineaudiorenderprojectionverification) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [BaselinePreparedSessionProjection](#baselinepreparedsessionprojection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [BaselinePreparedSessionProjectionVerification](#baselinepreparedsessionprojectionverification) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [BaselineProjectionProvenance](#baselineprojectionprovenance) | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 |
| [CandidateAudioRenderMigrationVerification](#candidateaudiorendermigrationverification) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [CandidateOstfpMigration](#candidateostfpmigration) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [collapse_to_lite](#collapse_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [ConversionResult](#conversionresult) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_core_to_lite](#convert_core_to_lite) | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 |
| [convert_core_to_lite_result](#convert_core_to_lite_result) | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 |
| [convert_lite_to_core](#convert_lite_to_core) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [convert_ostfp_to_lite](#convert_ostfp_to_lite) | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 |
| [convert_ostfp_to_lite_result](#convert_ostfp_to_lite_result) | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 |
| [DraftAudioRenderMigrationDiagnostic](#draftaudiorendermigrationdiagnostic) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationValidation](#draftaudiorendermigrationvalidation) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderMigrationVerification](#draftaudiorendermigrationverification) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [DraftAudioRenderProvenanceDiagnostic](#draftaudiorenderprovenancediagnostic) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceHop](#draftaudiorenderprovenancehop) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceInspection](#draftaudiorenderprovenanceinspection) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftAudioRenderProvenanceLimits](#draftaudiorenderprovenancelimits) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [DraftCoreBaselineProjection](#draftcorebaselineprojection) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [DraftHistoryProjectInspection](#drafthistoryprojectinspection) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [DraftHistorySnapshotInspection](#drafthistorysnapshotinspection) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [DraftOstfpBaselineCompanionBlocker](#draftostfpbaselinecompanionblocker) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [DraftOstfpBaselineCompanionInspection](#draftostfpbaselinecompanioninspection) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [DraftOstfpBaselineProjection](#draftostfpbaselineprojection) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [DraftOstfpBlockedCompanion](#draftostfpblockedcompanion) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [DraftOstfpBlockedCompanionExtraction](#draftostfpblockedcompanionextraction) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [expand_lite](#expand_lite) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [expand_lite_bytes](#expand_lite_bytes) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [extract_draft_ostfp_baseline_blocked_companions](#extract_draft_ostfp_baseline_blocked_companions) | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 |
| [extract_ostfp_migration_evidence](#extract_ostfp_migration_evidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [extract_ostfp_migration_review_companions](#extract_ostfp_migration_review_companions) | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 |
| [HistoricalGenerationCandidate](#historicalgenerationcandidate) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationContext](#historicalgenerationcontext) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [HistoricalGenerationRequest](#historicalgenerationrequest) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [inspect_draft_audio_render_provenance](#inspect_draft_audio_render_provenance) | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 |
| [inspect_draft_history_project](#inspect_draft_history_project) | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 |
| [inspect_draft_history_snapshot](#inspect_draft_history_snapshot) | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 |
| [inspect_draft_ostfp_baseline_companions](#inspect_draft_ostfp_baseline_companions) | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 |
| [inspect_migrated_generation_lineage](#inspect_migrated_generation_lineage) | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 |
| [LiteCollapseError](#litecollapseerror) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseIssue](#litecollapseissue) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteCollapseReason](#litecollapsereason) | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 |
| [LiteConversionLocations](#liteconversionlocations) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteCoreConversion](#litecoreconversion) | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 |
| [LiteExpansion](#liteexpansion) | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 |
| [LiteOmittedSongField](#liteomittedsongfield) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [LiteWindowNote](#litewindownote) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [matches_migration_history_member](#matches_migration_history_member) | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 |
| [migrate_core_to_native_draft](#migrate_core_to_native_draft) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [migrate_core_with_supplied_resources](#migrate_core_with_supplied_resources) | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 |
| [migrate_draft_core_to_candidate](#migrate_draft_core_to_candidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrate_draft_ostfp_to_candidate](#migrate_draft_ostfp_to_candidate) | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 |
| [migrate_ostfp_to_native_draft](#migrate_ostfp_to_native_draft) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [MigratedGenerationContext](#migratedgenerationcontext) | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 |
| [MigratedGenerationRequest](#migratedgenerationrequest) | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 |
| [MigratedReproducibilitySubject](#migratedreproducibilitysubject) | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 |
| [MusicXmlInitialTempoPreview](#musicxmlinitialtempopreview) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [MusicXmlOstfpRepeatPreview](#musicxmlostfprepeatpreview) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [MusicXmlRepeatPreview](#musicxmlrepeatpreview) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [MusicXmlTempoError](#musicxmltempoerror) | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 |
| [NativeCoreMigration](#nativecoremigration) | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 |
| [NativeOstfpMigration](#nativeostfpmigration) | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 |
| [NativeOstfpMigrationPlan](#nativeostfpmigrationplan) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [OstfpGenerationReissuePlan](#ostfpgenerationreissueplan) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [OstfpMigrationEvidence](#ostfpmigrationevidence) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceBinding](#ostfpmigrationevidencebinding) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceExtraction](#ostfpmigrationevidenceextraction) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [OstfpMigrationEvidenceResource](#ostfpmigrationevidenceresource) | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 |
| [plan_native_ostfp_migration](#plan_native_ostfp_migration) | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 |
| [plan_ostfp_generation_reissue](#plan_ostfp_generation_reissue) | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 |
| [preview_musicxml_initial_tempo](#preview_musicxml_initial_tempo) | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 |
| [preview_musicxml_ostfp_repeat](#preview_musicxml_ostfp_repeat) | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 |
| [preview_musicxml_repeat](#preview_musicxml_repeat) | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 |
| [project_candidate_core_to_baseline](#project_candidate_core_to_baseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [project_candidate_ostfp_to_baseline](#project_candidate_ostfp_to_baseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [project_core_to_lite](#project_core_to_lite) | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 |
| [project_draft_core_to_baseline](#project_draft_core_to_baseline) | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 |
| [project_draft_ostfp_to_baseline](#project_draft_ostfp_to_baseline) | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 |
| [project_ostfp_to_lite](#project_ostfp_to_lite) | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 |
| [project_ostfp_to_score](#project_ostfp_to_score) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [read_lite_note_window](#read_lite_note_window) | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 |
| [restore_candidate_history_snapshot](#restore_candidate_history_snapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restore_candidate_migration_source](#restore_candidate_migration_source) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [restore_draft_history_snapshot](#restore_draft_history_snapshot) | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 |
| [restore_draft_migration_source](#restore_draft_migration_source) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [RestoredDraftMigrationSource](#restoreddraftmigrationsource) | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 |
| [ScoreProjection](#scoreprojection) | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 |
| [stage_musicxml_initial_tempo](#stage_musicxml_initial_tempo) | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 |
| [stage_musicxml_ostfp_repeat](#stage_musicxml_ostfp_repeat) | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 |
| [stage_musicxml_repeat](#stage_musicxml_repeat) | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 |
| [validate_baseline_audio_render_projections](#validate_baseline_audio_render_projections) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [validate_draft_audio_render_migrations](#validate_draft_audio_render_migrations) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [validate_draft_audio_render_score_edits](#validate_draft_audio_render_score_edits) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |
| [verify_baseline_audio_render_projection](#verify_baseline_audio_render_projection) | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 |
| [verify_baseline_prepared_session_projection](#verify_baseline_prepared_session_projection) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [verify_candidate_audio_render_migration](#verify_candidate_audio_render_migration) | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 |
| [verify_draft_audio_render_migration](#verify_draft_audio_render_migration) | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 |
| [verify_draft_audio_render_score_edit](#verify_draft_audio_render_score_edit) | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 |

## append_candidate_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#append_candidate_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#append_candidate_history_snapshot)

**使用场景**　保存可恢复当前项目的检查点。

**可以获得什么**　将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

加入入口候选人 ZIP 本身作为一个名为检查点。

~~~python
append_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, path: str) -> RestoredDraftMigrationSource
~~~

**调用方式** `append_candidate_history_snapshot(source, limits, history_id, path)`

**返回值** `RestoredDraftMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L484) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## author_baseline_projection_provenance

[EN](../../../../en/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_baseline_projection_provenance) · [ES](../../../../es/sdk/reference/python/migrate.md#author_baseline_projection_provenance)

**使用场景**　向第三方说明 5.4 投影资料的来源。

**可以获得什么**　重现投影后，创建记录其与原始字节对应关系的外部报告。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

编写一个外部 5.4 位准确的起源报告后重新播放投影。

~~~python
author_baseline_projection_provenance(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, identifier: str, draft_uri: str, baseline_uri: str, max_document_bytes: int, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> BaselineProjectionProvenance
~~~

**调用方式** `author_baseline_projection_provenance(baseline_source, baseline_limits, draft_source, draft_limits, identifier=identifier, draft_uri=draft_uri, baseline_uri=baseline_uri, max_document_bytes=max_document_bytes, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**返回值** `BaselineProjectionProvenance`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_migrated_generation_context

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_generation_context) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_generation_context) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_generation_context)

**使用场景**　将迁移后的歌曲用作新生成请求的输入。

**可以获得什么**　创建已同旧快照核对的新 Context。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

移民一个验证的历史音乐截图和作者一个新的外部草案背景。

~~~python
author_migrated_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits, *, source_context_id: str, context_id: str, max_document_bytes: int) -> MigratedGenerationContext
~~~

**调用方式** `author_migrated_generation_context(source, limits, snapshot_limits, source_context_id=source_context_id, context_id=context_id, max_document_bytes=max_document_bytes)`

**返回值** `MigratedGenerationContext`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L263) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1533)

## author_migrated_generation_request

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_generation_request) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_generation_request) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_generation_request)

**使用场景**　为迁移后的 Context 签发生成请求。

**可以获得什么**　分别保留新 Request 及其与旧请求的谱系关联。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

作者从已验证的移民背景的新请求,并单独返回线路。

~~~python
author_migrated_generation_request(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> MigratedGenerationRequest
~~~

**调用方式** `author_migrated_generation_request(source, limits, draft, draft_limits, context, max_document_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**返回值** `MigratedGenerationRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L352) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1567)

## author_migrated_reproducibility_subject

[EN](../../../../en/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [JA](../../../../ja/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject) · [ES](../../../../es/sdk/reference/python/migrate.md#author_migrated_reproducibility_subject)

**使用场景**　文件换版后继承其可复现性记录。

**可以获得什么**　在历史中保留旧观测，对新对象签发标为尚未验证的声明。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

保留历史上的基本观察,作者对移民主题提出了一个未知的说法。

~~~python
author_migrated_reproducibility_subject(source: bytes | bytearray, limits: OstfpLimits, *, document_path: str, claim_id: str, max_document_bytes: int) -> MigratedReproducibilitySubject
~~~

**调用方式** `author_migrated_reproducibility_subject(source, limits, document_path=document_path, claim_id=claim_id, max_document_bytes=max_document_bytes)`

**返回值** `MigratedReproducibilitySubject`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1419)

## BaselineAudioRenderProjectionValidation

[EN](../../../../en/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineaudiorenderprojectionvalidation)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
BaselineAudioRenderProjectionValidation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `verified: tuple[BaselineAudioRenderProjectionVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1642)

## BaselineAudioRenderProjectionVerification

[EN](../../../../en/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineaudiorenderprojectionverification)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
BaselineAudioRenderProjectionVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `render_id: str` | — |
| `source_render_id: str` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `production_path: str` | — |

**使用的** [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1633)

## BaselinePreparedSessionProjection

[EN](../../../../en/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselinepreparedsessionprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#baselinepreparedsessionprojection)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
BaselinePreparedSessionProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `participants: Sequence[dict[str, object]]` | — |
| `max_document_bytes: int` | — |

**使用的** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance) · [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline) · [validate_baseline_audio_render_projections](migrate.md#validate_baseline_audio_render_projections) · [verify_baseline_audio_render_projection](migrate.md#verify_baseline_audio_render_projection)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## BaselinePreparedSessionProjectionVerification

[EN](../../../../en/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification) · [ES](../../../../es/sdk/reference/python/migrate.md#baselinepreparedsessionprojectionverification)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
BaselinePreparedSessionProjectionVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseline_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `session_identity: ArtifactIdentity` | — |
| `source_session_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**使用的** [verify_baseline_prepared_session_projection](migrate.md#verify_baseline_prepared_session_projection)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1731)

## BaselineProjectionProvenance

[EN](../../../../en/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [JA](../../../../ja/sdk/reference/python/migrate.md#baselineprojectionprovenance) · [ES](../../../../es/sdk/reference/python/migrate.md#baselineprojectionprovenance)

**使用场景**　向第三方说明 5.4 投影资料的来源。

**可以获得什么**　重现投影后，创建记录其与原始字节对应关系的外部报告。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
BaselineProjectionProvenance
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `report: ByteSequence` | — |
| `report_identity: ArtifactIdentity` | — |
| `draft_identity: ArtifactIdentity` | — |
| `baseline_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**使用的** [author_baseline_projection_provenance](migrate.md#author_baseline_projection_provenance)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1756)

## CandidateAudioRenderMigrationVerification

[EN](../../../../en/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification) · [ES](../../../../es/sdk/reference/python/migrate.md#candidateaudiorendermigrationverification)

**使用场景**　核实迁移到候选格式的渲染依据。

**可以获得什么**　用历史草案资料重现迁移，与目标 ZIP 逐字节比较。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
CandidateAudioRenderMigrationVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_history_id: str` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**使用的** [verify_candidate_audio_render_migration](migrate.md#verify_candidate_audio_render_migration)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1294)

## CandidateOstfpMigration

[EN](../../../../en/sdk/reference/python/migrate.md#candidateostfpmigration) · [JA](../../../../ja/sdk/reference/python/migrate.md#candidateostfpmigration) · [ES](../../../../es/sdk/reference/python/migrate.md#candidateostfpmigration)

**使用场景**　将草案格式的乐谱或项目包迁移到后续候选格式。

**可以获得什么**　在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
CandidateOstfpMigration
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**使用的** [migrate_draft_ostfp_to_candidate](migrate.md#migrate_draft_ostfp_to_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1172)

## collapse_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#collapse_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#collapse_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#collapse_to_lite)

**使用场景**　把常规乐谱转成较小的 Lite 文件来分享。

**可以获得什么**　仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

单独的核心 JSON 值仅会崩溃,如果重新扩展完全重复。

~~~python
collapse_to_lite(value: object, max_events: int) -> dict[str, object]
~~~

**调用方式** `collapse_to_lite(value, max_events)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L493) · [操作约定](../../API_REFERENCE.md#lite-expansion)

## ConversionResult

[EN](../../../../en/sdk/reference/python/migrate.md#conversionresult) · [JA](../../../../ja/sdk/reference/python/migrate.md#conversionresult) · [ES](../../../../es/sdk/reference/python/migrate.md#conversionresult)

**使用场景**　在应用中显示 Core 到 Lite 的转换结果。

**可以获得什么**　区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

限定范围的转换结果及该操作的专用报告。

~~~python
ConversionResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: Literal['complete', 'partial', 'rejected']` | — |
| `candidate: ByteSequence \| None` | — |
| `report: dict[str, object]` | — |

**使用的** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [stage_musicxml_initial_tempo](migrate.md#stage_musicxml_initial_tempo) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L682) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## convert_core_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#convert_core_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_core_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_core_to_lite)

**使用场景**　把常规乐谱转成较小的 Lite 文件来分享。

**可以获得什么**　仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

将单独的核心比特转换为Lite,经过准确的逻辑旋转验证。

~~~python
convert_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**调用方式** `convert_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**返回值** `LiteCoreConversion`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L53) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4188)

## convert_core_to_lite_result

[EN](../../../../en/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_core_to_lite_result) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_core_to_lite_result)

**使用场景**　在应用中显示 Core 到 Lite 的转换结果。

**可以获得什么**　区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

返回 Core 乐曲的 Lite 候选或结构性拒绝报告。

~~~python
convert_core_to_lite_result(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**调用方式** `convert_core_to_lite_result(source, max_input_bytes, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**返回值** `ConversionResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L690) · [操作约定](../../API_REFERENCE.md#handle-a-core-to-lite-result) · [调用示例](../../../../../../examples/sdk/lite-projection/result.py#L25)

## convert_lite_to_core

[EN](../../../../en/sdk/reference/python/migrate.md#convert_lite_to_core) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_lite_to_core) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_lite_to_core)

**使用场景**　把 Lite 歌曲作为 Core 文件交给其他 DAW。

**可以获得什么**　识别原始 Lite 与转换结果，并保存 Core 的输出字节。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

序列化一个Lite扩展,并确定两个准确的对象。

~~~python
convert_lite_to_core(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**调用方式** `convert_lite_to_core(source, max_input_bytes, max_output_bytes, max_events, locations=locations)`

**返回值** `LiteCoreConversion`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L42) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/workshop/arrange.py#L27)

## convert_ostfp_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_ostfp_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_ostfp_to_lite)

**使用场景**　检查是否能将包内乐谱作为 Lite 交付。

**可以获得什么**　明确指定外层包的处理后尝试转换，同时保留原项目标识。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

没有人可以保留项目身份,或者明确地识别可分配的拖拉机。

~~~python
convert_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, *, locations: LiteConversionLocations | None=None) -> LiteCoreConversion
~~~

**调用方式** `convert_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, locations=locations)`

**返回值** `LiteCoreConversion`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L123) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4343)

## convert_ostfp_to_lite_result

[EN](../../../../en/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [JA](../../../../ja/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result) · [ES](../../../../es/sdk/reference/python/migrate.md#convert_ostfp_to_lite_result)

**使用场景**　查看 OSTFP 转换为 Lite 时无法保留的内容。

**可以获得什么**　获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

返回项目归档的 Lite 候选或结构性拒绝报告。

~~~python
convert_ostfp_to_lite_result(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str | None, max_output_bytes: int, max_events: int, locations: LiteConversionLocations, *, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...] | None=None) -> ConversionResult
~~~

**调用方式** `convert_ostfp_to_lite_result(source, limits, wrapper_project_id, max_output_bytes, max_events, locations, omit_song_fields=omit_song_fields)`

**返回值** `ConversionResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L704) · [操作约定](../../API_REFERENCE.md#handle-an-ostfp-to-lite-result) · [调用示例](../../../../../../examples/sdk/lite-projection/result.py#L39)

## DraftAudioRenderMigrationDiagnostic

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationdiagnostic)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderMigrationDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L565)

## DraftAudioRenderMigrationValidation

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationvalidation)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderMigrationValidation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `verified: tuple[DraftAudioRenderMigrationVerification, ...]` | — |
| `diagnostics: tuple[DraftAudioRenderMigrationDiagnostic, ...]` | — |
| `scope: str` | — |

**使用的** [validate_draft_audio_render_migrations](migrate.md#validate_draft_audio_render_migrations) · [validate_draft_audio_render_score_edits](migrate.md#validate_draft_audio_render_score_edits)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L573)

## DraftAudioRenderMigrationVerification

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorendermigrationverification) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorendermigrationverification)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderMigrationVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `render_id: str` | — |
| `original_render_id: str` | — |
| `source_history_id: str` | — |
| `production_path: str` | — |
| `history_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |

**使用的** [verify_draft_audio_render_migration](migrate.md#verify_draft_audio_render_migration) · [verify_draft_audio_render_score_edit](migrate.md#verify_draft_audio_render_score_edit)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L533)

## DraftAudioRenderProvenanceDiagnostic

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancediagnostic)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderProvenanceDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `hop_index: int` | — |
| `render_id: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L813)

## DraftAudioRenderProvenanceHop

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancehop)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderProvenanceHop
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L808)

## DraftAudioRenderProvenanceInspection

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenanceinspection)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderProvenanceInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: str` | — |
| `hops: tuple[DraftAudioRenderProvenanceHop, ...]` | — |
| `render_id: str` | — |
| `history_archive_bytes: int` | — |
| `history_expanded_bytes: int` | — |
| `diagnostic: DraftAudioRenderProvenanceDiagnostic \| None` | — |

**使用的** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L819)

## DraftAudioRenderProvenanceLimits

[EN](../../../../en/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits) · [ES](../../../../es/sdk/reference/python/migrate.md#draftaudiorenderprovenancelimits)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftAudioRenderProvenanceLimits
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `history_limits: OstfpLimits` | — |
| `max_hops: int` | — |
| `max_total_archive_bytes: int` | — |
| `max_total_expanded_bytes: int` | — |

**使用的** [inspect_draft_audio_render_provenance](migrate.md#inspect_draft_audio_render_provenance)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L800)

## DraftCoreBaselineProjection

[EN](../../../../en/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftcorebaselineprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftcorebaselineprojection)

**使用场景**　向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。

**可以获得什么**　在回迁可重现原谱的范围内，得到 5.4 Core 投影。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
DraftCoreBaselineProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**使用的** [project_candidate_core_to_baseline](migrate.md#project_candidate_core_to_baseline) · [project_draft_core_to_baseline](migrate.md#project_draft_core_to_baseline)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1006)

## DraftHistoryProjectInspection

[EN](../../../../en/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#drafthistoryprojectinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#drafthistoryprojectinspection)

**使用场景**　打开项目历史中保存的 5.4 资料。

**可以获得什么**　可为历史 ZIP 另设大小上限并检查内容。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftHistoryProjectInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpMigrationSource` | — |
| `evidence_profiles: tuple[MigrationProfileDeclaration, ...]` | — |

**使用的** [inspect_draft_history_project](migrate.md#inspect_draft_history_project)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L410)

## DraftHistorySnapshotInspection

[EN](../../../../en/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#drafthistorysnapshotinspection) · [ES](../../../../es/sdk/reference/python/migrate.md#drafthistorysnapshotinspection)

**使用场景**　从历史中重新打开编辑前的草案项目。

**可以获得什么**　指定所需快照并检查其中内容。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftHistorySnapshotInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `entry: NativeHistoryEntry` | — |
| `project: OstfpInspection` | — |

**使用的** [inspect_draft_history_snapshot](migrate.md#inspect_draft_history_snapshot)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L461)

## DraftOstfpBaselineCompanionBlocker

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselinecompanionblocker)

**使用场景**　降到 5.4 前检查哪些附属文档可随之迁移。

**可以获得什么**　识别阻碍投影的文档及原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpBaselineCompanionBlocker
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `path: str` | — |
| `role: str` | — |
| `version: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

**使用的** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1380)

## DraftOstfpBaselineCompanionInspection

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselinecompanioninspection)

**使用场景**　降到 5.4 前检查哪些附属文档可随之迁移。

**可以获得什么**　识别阻碍投影的文档及原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpBaselineCompanionInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `blockers: tuple[DraftOstfpBaselineCompanionBlocker, ...]` | — |
| `scope: str` | — |

**使用的** [inspect_draft_ostfp_baseline_companions](migrate.md#inspect_draft_ostfp_baseline_companions)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1390)

## DraftOstfpBaselineProjection

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpbaselineprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpbaselineprojection)

**使用场景**　让 5.4 应用能打开受支持的制作项目。

**可以获得什么**　得到重新绑定了有效成员引用的 5.4 项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpBaselineProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |
| `omitted_history_ids: tuple[str, ...]` | — |
| `prepared_session: BaselinePreparedSession \| None` | — |
| `archived_evidence: tuple['DraftOstfpBlockedCompanion', ...]` | — |

**使用的** [project_candidate_ostfp_to_baseline](migrate.md#project_candidate_ostfp_to_baseline) · [project_draft_ostfp_to_baseline](migrate.md#project_draft_ostfp_to_baseline)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1368)

## DraftOstfpBlockedCompanion

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpblockedcompanion) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpblockedcompanion)

**使用场景**　以原始状态保留无法投影到 5.4 的附属文档。

**可以获得什么**　取出无法投影的成员和原始 ZIP 标识。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpBlockedCompanion
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `blocker: _CompanionBlocker` | — |
| `bytes: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1432)

## DraftOstfpBlockedCompanionExtraction

[EN](../../../../en/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [JA](../../../../ja/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction) · [ES](../../../../es/sdk/reference/python/migrate.md#draftostfpblockedcompanionextraction)

**使用场景**　以原始状态保留无法投影到 5.4 的附属文档。

**可以获得什么**　取出无法投影的成员和原始 ZIP 标识。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpBlockedCompanionExtraction
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `entries: tuple[DraftOstfpBlockedCompanion[_CompanionBlocker], ...]` | — |
| `extracted_bytes: int` | — |
| `scope: str` | — |

**使用的** [extract_draft_ostfp_baseline_blocked_companions](migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [extract_ostfp_migration_review_companions](migrate.md#extract_ostfp_migration_review_companions)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1439)

## expand_lite

[EN](../../../../en/sdk/reference/python/migrate.md#expand_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#expand_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#expand_lite)

**使用场景**　将用小节和和弦名编写的 Lite 歌曲展开成乐谱。

**可以获得什么**　得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

![将 4 bar 的 chord progression 放在 score 上的tick 上。](../../../../../images/api/zh/chord-chart.svg)

将 Lite 的四个小节展开为 Core 后，Am、F、C、G 各占一小节，均长 3840 tick。用各段的起点和长度即可在谱面上显示和弦名称。

将 JSON 逻辑值扩展到呼叫器选择的输出事件限制之下。

~~~python
expand_lite(value: object, max_events: int) -> dict[str, object]
~~~

**调用方式** `expand_lite(value, max_events)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L355) · [操作约定](../../API_REFERENCE.md#lite-expansion)

## expand_lite_bytes

[EN](../../../../en/sdk/reference/python/migrate.md#expand_lite_bytes) · [JA](../../../../ja/sdk/reference/python/migrate.md#expand_lite_bytes) · [ES](../../../../es/sdk/reference/python/migrate.md#expand_lite_bytes)

**使用场景**　将用小节和和弦名编写的 Lite 歌曲展开成乐谱。

**可以获得什么**　得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

扩展有限的Lite UTF-8字节,同时保留原始字体。

~~~python
expand_lite_bytes(source: bytes | bytearray, max_byte_length: int, max_events: int) -> LiteExpansion
~~~

**调用方式** `expand_lite_bytes(source, max_byte_length, max_events)`

**返回值** `LiteExpansion`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L21) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/first-chart/chart.py#L11)

## extract_draft_ostfp_baseline_blocked_companions

[EN](../../../../en/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [JA](../../../../ja/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_draft_ostfp_baseline_blocked_companions)

**使用场景**　以原始状态保留无法投影到 5.4 的附属文档。

**可以获得什么**　取出无法投影的成员和原始 ZIP 标识。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

保留被阻止的伴侣比特与其准确的来源ZIP身份相结合。

~~~python
extract_draft_ostfp_baseline_blocked_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]
~~~

**调用方式** `extract_draft_ostfp_baseline_blocked_companions(source, limits, max_extracted_bytes)`

**返回值** `DraftOstfpBlockedCompanionExtraction[DraftOstfpBaselineCompanionBlocker]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## extract_ostfp_migration_evidence

[EN](../../../../en/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [JA](../../../../ja/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_ostfp_migration_evidence)

**使用场景**　确定哪些既有证据需随迁移重新签发。

**可以获得什么**　核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

阅读准确的基线证据成员,需要明确的回报移民草案。

~~~python
extract_ostfp_migration_evidence(source: bytes | bytearray, limits: OstfpLimits) -> OstfpMigrationEvidenceExtraction
~~~

**调用方式** `extract_ostfp_migration_evidence(source, limits)`

**返回值** `OstfpMigrationEvidenceExtraction`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L107) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1397)

## extract_ostfp_migration_review_companions

[EN](../../../../en/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [JA](../../../../ja/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#extract_ostfp_migration_review_companions)

**使用场景**　保留迁移后需要人工复核的附属资料。

**可以获得什么**　在重新绑定引用前，按原始字节提取相应的 5.4 成员。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

提取准确的基线成员需要审查之前草案重新连接。

~~~python
extract_ostfp_migration_review_companions(source: bytes | bytearray, limits: OstfpLimits, max_extracted_bytes: int) -> DraftOstfpBlockedCompanionExtraction[MigrationBlocker]
~~~

**调用方式** `extract_ostfp_migration_review_companions(source, limits, max_extracted_bytes)`

**返回值** `DraftOstfpBlockedCompanionExtraction[MigrationBlocker]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L3428)

## HistoricalGenerationCandidate

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationcandidate) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationcandidate)

**使用场景**　追溯当前生成 Context 源自哪个请求和候选。

**可以获得什么**　将选中的历史候选与新 Context 的依据关联起来。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
HistoricalGenerationCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `candidate_id: str` | — |
| `request_id: str \| None` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `output: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L156)

## HistoricalGenerationContext

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationcontext) · [JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationcontext) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationcontext)

**使用场景**　追溯当前生成 Context 源自哪个请求和候选。

**可以获得什么**　将选中的历史候选与新 Context 的依据关联起来。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
HistoricalGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `context_id: str` | — |
| `was_active: bool` | — |
| `project_resource_id: str` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L138)

## HistoricalGenerationRequest

[EN](../../../../en/sdk/reference/python/migrate.md#historicalgenerationrequest) · [JA](../../../../ja/sdk/reference/python/migrate.md#historicalgenerationrequest) · [ES](../../../../es/sdk/reference/python/migrate.md#historicalgenerationrequest)

**使用场景**　追溯当前生成 Context 源自哪个请求和候选。

**可以获得什么**　将选中的历史候选与新 Context 的依据关联起来。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
HistoricalGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `request_id: str` | — |
| `base: HistoricalGenerationContext \| None` | — |
| `diagnostic: Diagnostic \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L148)

## inspect_draft_audio_render_provenance

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_audio_render_provenance)

**使用场景**　追溯多次迁移后的音频渲染来源。

**可以获得什么**　在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在独立和累积历史限制下跟随一个雷达的宣布链条。

~~~python
inspect_draft_audio_render_provenance(draft: OstfpInspection, render_id: str, limits: DraftAudioRenderProvenanceLimits) -> DraftAudioRenderProvenanceInspection
~~~

**调用方式** `inspect_draft_audio_render_provenance(draft, render_id, limits)`

**返回值** `DraftAudioRenderProvenanceInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L828) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_project

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_history_project) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_history_project) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_history_project)

**使用场景**　打开项目历史中保存的 5.4 资料。

**可以获得什么**　可为历史 ZIP 另设大小上限并检查内容。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

明确开放一个历史基础项目在独立的ZIP限制下。

~~~python
inspect_draft_history_project(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistoryProjectInspection
~~~

**调用方式** `inspect_draft_history_project(draft, history_id, limits)`

**返回值** `DraftHistoryProjectInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L416) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_history_snapshot)

**使用场景**　从历史中重新打开编辑前的草案项目。

**可以获得什么**　指定所需快照并检查其中内容。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

明确地在独立的 ZIP 限制下打开一个记录的预编制草案项目。

~~~python
inspect_draft_history_snapshot(draft: OstfpInspection, history_id: str, limits: OstfpLimits) -> DraftHistorySnapshotInspection
~~~

**调用方式** `inspect_draft_history_snapshot(draft, history_id, limits)`

**返回值** `DraftHistorySnapshotInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L466) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_draft_ostfp_baseline_companions

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_draft_ostfp_baseline_companions)

**使用场景**　降到 5.4 前检查哪些附属文档可随之迁移。

**可以获得什么**　识别阻碍投影的文档及原因。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

检查伴侣兼容性,而不构建基线包。

~~~python
inspect_draft_ostfp_baseline_companions(source: bytes | bytearray, limits: OstfpLimits) -> DraftOstfpBaselineCompanionInspection
~~~

**调用方式** `inspect_draft_ostfp_baseline_companions(source, limits)`

**返回值** `DraftOstfpBaselineCompanionInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_migrated_generation_lineage

[EN](../../../../en/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [JA](../../../../ja/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage) · [ES](../../../../es/sdk/reference/python/migrate.md#inspect_migrated_generation_lineage)

**使用场景**　追溯当前生成 Context 源自哪个请求和候选。

**可以获得什么**　将选中的历史候选与新 Context 的依据关联起来。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

将新草案与一个明确选择的历史候选人相结合。

~~~python
inspect_migrated_generation_lineage(source: bytes | bytearray, limits: OstfpLimits, draft: bytes | bytearray, draft_limits: OstfpLimits, context: bytes | bytearray, max_context_bytes: int, *, candidate_id: str, context_role: str, snapshot_limits: OstfpLimits) -> dict[str, object]
~~~

**调用方式** `inspect_migrated_generation_lineage(source, limits, draft, draft_limits, context, max_context_bytes, candidate_id=candidate_id, context_role=context_role, snapshot_limits=snapshot_limits)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L289) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1545)

## LiteCollapseError

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapseerror) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecollapseerror) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapseerror)

**使用场景**　向作者解释乐谱中哪些部分无法转为 Lite。

**可以获得什么**　查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~python
LiteCollapseError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, pointer: str, reason: LiteCollapseReason, document_path: str \| None=None, issues: tuple[LiteCollapseIssue, ...] \| None=None, truncated: bool=False) -> None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L472) · [操作约定](../../API_REFERENCE.md#lite-expansion)

## LiteCollapseIssue

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapseissue) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecollapseissue) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapseissue)

**使用场景**　向作者解释乐谱中哪些部分无法转为 Lite。

**可以获得什么**　查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~python
LiteCollapseIssue
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `pointer: str` | — |
| `reason: LiteCollapseReason` | — |
| `document_path: str \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L463)

## LiteCollapseReason

[EN](../../../../en/sdk/reference/python/migrate.md#litecollapsereason) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecollapsereason) · [ES](../../../../es/sdk/reference/python/migrate.md#litecollapsereason)

**使用场景**　向作者解释乐谱中哪些部分无法转为 Lite。

**可以获得什么**　查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~python
LiteCollapseReason = Literal['outside-subset', 'source-member', 'missing-member', 'array-length', 'different-value']
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L459)

## LiteConversionLocations

[EN](../../../../en/sdk/reference/python/migrate.md#liteconversionlocations) · [JA](../../../../ja/sdk/reference/python/migrate.md#liteconversionlocations) · [ES](../../../../es/sdk/reference/python/migrate.md#liteconversionlocations)

**使用场景**　把 Lite 歌曲作为 Core 文件交给其他 DAW。

**可以获得什么**　识别原始 Lite 与转换结果，并保存 Core 的输出字节。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
LiteConversionLocations
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `source_uri: str` | — |
| `output_uri: str` | — |

**使用的** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result)

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L28) · [操作约定](../../API_REFERENCE.md#lite-expansion)

## LiteCoreConversion

[EN](../../../../en/sdk/reference/python/migrate.md#litecoreconversion) · [JA](../../../../ja/sdk/reference/python/migrate.md#litecoreconversion) · [ES](../../../../es/sdk/reference/python/migrate.md#litecoreconversion)

**使用场景**　把 Lite 歌曲作为 Core 文件交给其他 DAW。

**可以获得什么**　识别原始 Lite 与转换结果，并保存 Core 的输出字节。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
LiteCoreConversion
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `source_identity: ArtifactIdentity` | — |
| `output_identity: ArtifactIdentity` | — |
| `report: dict[str, object] \| None` | — |

**使用的** [convert_core_to_lite](migrate.md#convert_core_to_lite) · [convert_lite_to_core](migrate.md#convert_lite_to_core) · [convert_ostfp_to_lite](migrate.md#convert_ostfp_to_lite) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L34)

## LiteExpansion

[EN](../../../../en/sdk/reference/python/migrate.md#liteexpansion) · [JA](../../../../ja/sdk/reference/python/migrate.md#liteexpansion) · [ES](../../../../es/sdk/reference/python/migrate.md#liteexpansion)

**使用场景**　将用小节和和弦名编写的 Lite 歌曲展开成乐谱。

**可以获得什么**　得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
LiteExpansion
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `core: dict[str, object]` | — |

**使用的** [expand_lite_bytes](migrate.md#expand_lite_bytes)

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L16)

## LiteOmittedSongField

[EN](../../../../en/sdk/reference/python/migrate.md#liteomittedsongfield) · [JA](../../../../ja/sdk/reference/python/migrate.md#liteomittedsongfield) · [ES](../../../../es/sdk/reference/python/migrate.md#liteomittedsongfield)

**使用场景**　以 Lite 交换时允许省略部分歌曲信息。

**可以获得什么**　可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
LiteOmittedSongField = Literal['subtitle', 'description', 'languages']
~~~

**使用的** [convert_core_to_lite_result](migrate.md#convert_core_to_lite_result) · [convert_ostfp_to_lite_result](migrate.md#convert_ostfp_to_lite_result) · [project_core_to_lite](migrate.md#project_core_to_lite) · [project_ostfp_to_lite](migrate.md#project_ostfp_to_lite)

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L65)

## LiteWindowNote

[EN](../../../../en/sdk/reference/python/migrate.md#litewindownote) · [JA](../../../../ja/sdk/reference/python/migrate.md#litewindownote) · [ES](../../../../es/sdk/reference/python/migrate.md#litewindownote)

**使用场景**　只读取与 Lite 乐谱当前所示小节相交的旋律音符。

**可以获得什么**　取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

~~~python
LiteWindowNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |

**使用的** [read_lite_note_window](migrate.md#read_lite_note_window)

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8)

## matches_migration_history_member

[EN](../../../../en/sdk/reference/python/migrate.md#matches_migration_history_member) · [JA](../../../../ja/sdk/reference/python/migrate.md#matches_migration_history_member) · [ES](../../../../es/sdk/reference/python/migrate.md#matches_migration_history_member)

**使用场景**　核对提取的历史文件是否就是记录的原件。

**可以获得什么**　比较声明标识与实际字节，判断是否一致。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

比较已被限制的历史成员与其确切身份。

~~~python
matches_migration_history_member(member: ByteSequence, expected: ArtifactIdentity) -> bool
~~~

**调用方式** `matches_migration_history_member(member, expected)`

**返回值** `bool`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L403) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## migrate_core_to_native_draft

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_core_to_native_draft) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_core_to_native_draft)

**使用场景**　将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。

**可以获得什么**　识别并保留迁移后的 Core 和原始 5.4 资料。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

5.4 核心的独立转移,并返回两个准确的对象。

~~~python
migrate_core_to_native_draft(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**调用方式** `migrate_core_to_native_draft(source, max_byte_length)`

**返回值** `NativeCoreMigration`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L962) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/workshop/arrange.py#L28)

## migrate_core_with_supplied_resources

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_core_with_supplied_resources)

**使用场景**　连同本地录音迁移旧歌曲文件

**可以获得什么**　按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![核对两个时长相同的 WAV](../../../../../images/workshop/zh/recording-identity.svg)

两段 Daybreak 录音均长 15 秒。第四小节不同，只有原始录音匹配保存的哈希。

由宿主提供每个已声明素材的字节，将独立的 5.4 歌曲文件迁移到 6.0。

~~~python
migrate_core_with_supplied_resources(source: bytes | bytearray, supplied_resources: dict[str, bytes | bytearray], max_score_bytes: int, max_resource_bytes: int, max_total_resource_bytes: int) -> dict[str, object]
~~~

**调用方式** `migrate_core_with_supplied_resources(source, supplied_resources, max_score_bytes, max_resource_bytes, max_total_resource_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L916) · [操作约定](../../API_REFERENCE.md#migrate-a-standalone-score-with-its-recordings) · [调用示例](../../../../../../examples/sdk/workshop/upgrade-with-media.py#L9)

## migrate_draft_core_to_candidate

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_draft_core_to_candidate)

**使用场景**　将草案格式的乐谱或项目包迁移到后续候选格式。

**可以获得什么**　在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将一个单独的设计核心转换为验证基线兼容的子组。

~~~python
migrate_draft_core_to_candidate(source: bytes | bytearray, max_byte_length: int) -> NativeCoreMigration
~~~

**调用方式** `migrate_draft_core_to_candidate(source, max_byte_length)`

**返回值** `NativeCoreMigration`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L990) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [调用示例](../../../../../../examples/sdk/workshop/arrange.py#L29)

## migrate_draft_ostfp_to_candidate

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_draft_ostfp_to_candidate)

**使用场景**　将草案格式的乐谱或项目包迁移到后续候选格式。

**可以获得什么**　在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

转换一个破碎的 OSTFP 草案,保留其原始 ZIP 和未改变的会员字节。

~~~python
migrate_draft_ostfp_to_candidate(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False) -> CandidateOstfpMigration
~~~

**调用方式** `migrate_draft_ostfp_to_candidate(source, limits, reissue_audio_renders=reissue_audio_renders)`

**返回值** `CandidateOstfpMigration`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.py#L487)

## migrate_ostfp_to_native_draft

[EN](../../../../en/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [JA](../../../../ja/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft) · [ES](../../../../es/sdk/reference/python/migrate.md#migrate_ostfp_to_native_draft)

**使用场景**　从 5.4 项目创建草案格式的包。

**可以获得什么**　取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

写下并重新打开一个合格的基线包的草案1迁移。

~~~python
migrate_ostfp_to_native_draft(source: bytes | bytearray, limits: OstfpLimits, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigration
~~~

**调用方式** `migrate_ostfp_to_native_draft(source, limits, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**返回值** `NativeOstfpMigration`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/check-ostfp-handoff.py#L486)

## MigratedGenerationContext

[EN](../../../../en/sdk/reference/python/migrate.md#migratedgenerationcontext) · [JA](../../../../ja/sdk/reference/python/migrate.md#migratedgenerationcontext) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedgenerationcontext)

**使用场景**　将迁移后的歌曲用作新生成请求的输入。

**可以获得什么**　创建已同旧快照核对的新 Context。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
MigratedGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `historical: HistoricalGenerationContext` | — |
| `migration: 'NativeOstfpMigration'` | — |
| `context: ByteSequence` | — |
| `context_identity: ArtifactIdentity` | — |

**使用的** [author_migrated_generation_context](migrate.md#author_migrated_generation_context)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L256)

## MigratedGenerationRequest

[EN](../../../../en/sdk/reference/python/migrate.md#migratedgenerationrequest) · [JA](../../../../ja/sdk/reference/python/migrate.md#migratedgenerationrequest) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedgenerationrequest)

**使用场景**　为迁移后的 Context 签发生成请求。

**可以获得什么**　分别保留新 Request 及其与旧请求的谱系关联。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
MigratedGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `lineage: dict[str, object]` | — |
| `binding: dict[str, object]` | — |
| `request: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |

**使用的** [author_migrated_generation_request](migrate.md#author_migrated_generation_request)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L345)

## MigratedReproducibilitySubject

[EN](../../../../en/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [JA](../../../../ja/sdk/reference/python/migrate.md#migratedreproducibilitysubject) · [ES](../../../../es/sdk/reference/python/migrate.md#migratedreproducibilitysubject)

**使用场景**　文件换版后继承其可复现性记录。

**可以获得什么**　在历史中保留旧观测，对新对象签发标为尚未验证的声明。

**所属规范领域**　[能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
MigratedReproducibilitySubject
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `migration: NativeOstfpMigration` | — |
| `evidence: ByteSequence` | — |
| `evidence_identity: ArtifactIdentity` | — |
| `historical_document_identity: ArtifactIdentity` | — |

**使用的** [author_migrated_reproducibility_subject](migrate.md#author_migrated_reproducibility_subject)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1320)

## MusicXmlInitialTempoPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlinitialtempopreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlinitialtempopreview)

**使用场景**　在导入 Core 前审阅 MusicXML 起始速度。

**可以获得什么**　查看播放速度、印刷速度、两个文件标识和省略元素的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

审阅数据和两个起始速度输入的确切标识。

~~~python
MusicXmlInitialTempoPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseSha256: str` | — |
| `sourceSha256: str` | — |
| `source: dict[str, object]` | — |
| `diagnostics: list[dict[str, object]]` | — |
| `playback: dict[str, object]` | — |
| `notation: dict[str, object]` | — |

**使用的** [preview_musicxml_initial_tempo](migrate.md#preview_musicxml_initial_tempo)

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L20)

## MusicXmlOstfpRepeatPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlostfprepeatpreview)

**使用场景**　将 MusicXML 反复导入 OSTFP 前进行检查。

**可以获得什么**　核对小节映射、Visit 顺序及变更成员。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查有限播放顺序、归档及将使用的录音。

~~~python
MusicXmlOstfpRepeatPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: Literal['MusicXMLRepeatPackagePreview']` | — |
| `packageSha256: str` | — |
| `changedMembers: list[str]` | — |
| `recordingReview: NotRequired[dict[str, list[dict[str, object]]]]` | — |

**使用的** [preview_musicxml_ostfp_repeat](migrate.md#preview_musicxml_ostfp_repeat) · [stage_musicxml_ostfp_repeat](migrate.md#stage_musicxml_ostfp_repeat)

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L21)

## MusicXmlRepeatPreview

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmlrepeatpreview) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmlrepeatpreview)

**使用场景**　导入现有 Core 前先核对 MusicXML 反复。

**可以获得什么**　核对小节映射、Visit 顺序及三项输入的 SHA-256。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

核对拟议的有限演奏计划，以及对应的 XML、Core 和小节映射输入。

~~~python
MusicXmlRepeatPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kind: Literal['MusicXMLRepeatImportPreview']` | — |

**使用的** [preview_musicxml_repeat](migrate.md#preview_musicxml_repeat) · [stage_musicxml_repeat](migrate.md#stage_musicxml_repeat)

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L31) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml)

## MusicXmlTempoError

[EN](../../../../en/sdk/reference/python/migrate.md#musicxmltempoerror) · [JA](../../../../ja/sdk/reference/python/migrate.md#musicxmltempoerror) · [ES](../../../../es/sdk/reference/python/migrate.md#musicxmltempoerror)

**使用场景**　确定 MusicXML 速度导入失败的原因。

**可以获得什么**　通过代码区分无效输入、预览后的变更和速度冲突。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

MusicXML 起始速度操作的诊断。

~~~python
MusicXmlTempoError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `__init__(self, code: str, message: str) -> None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml.py#L18) · [操作约定](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml)

## NativeCoreMigration

[EN](../../../../en/sdk/reference/python/migrate.md#nativecoremigration) · [JA](../../../../ja/sdk/reference/python/migrate.md#nativecoremigration) · [ES](../../../../es/sdk/reference/python/migrate.md#nativecoremigration)

**使用场景**　将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。

**可以获得什么**　识别并保留迁移后的 Core 和原始 5.4 资料。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
NativeCoreMigration
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: CoreInspection` | — |

**使用的** [migrate_core_to_native_draft](migrate.md#migrate_core_to_native_draft) · [migrate_draft_core_to_candidate](migrate.md#migrate_draft_core_to_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L908)

## NativeOstfpMigration

[EN](../../../../en/sdk/reference/python/migrate.md#nativeostfpmigration) · [JA](../../../../ja/sdk/reference/python/migrate.md#nativeostfpmigration) · [ES](../../../../es/sdk/reference/python/migrate.md#nativeostfpmigration)

**使用场景**　从 5.4 项目创建草案格式的包。

**可以获得什么**　取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
NativeOstfpMigration
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**使用的** [migrate_ostfp_to_native_draft](migrate.md#migrate_ostfp_to_native_draft)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1048)

## NativeOstfpMigrationPlan

[EN](../../../../en/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [JA](../../../../ja/sdk/reference/python/migrate.md#nativeostfpmigrationplan) · [ES](../../../../es/sdk/reference/python/migrate.md#nativeostfpmigrationplan)

**使用场景**　开始迁移前核对 5.4 项目是否满足条件。

**可以获得什么**　在保留原 ZIP 的同时确认迁移资格和支持范围。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
NativeOstfpMigrationPlan
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `history_identity: ArtifactIdentity` | — |
| `eligible: bool` | — |
| `blockers: tuple[MigrationBlocker, ...]` | — |
| `reissue_audio_renders: bool` | — |
| `archive_reproducibility_path: str \| None` | — |
| `archive_generation_path: str \| None` | — |
| `archive_optional_supplement_path: str \| None` | — |
| `target_score_version: str` | — |
| `target_package_version: str` | — |

**使用的** [plan_native_ostfp_migration](migrate.md#plan_native_ostfp_migration)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L39)

## OstfpGenerationReissuePlan

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpgenerationreissueplan) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpgenerationreissueplan)

**使用场景**　准备将旧生成请求或 Context 重新绑定到迁移结果。

**可以获得什么**　核对请求历史与关联资料，选择需重新签发的对象。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
OstfpGenerationReissuePlan
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `contexts: tuple[HistoricalGenerationContext, ...]` | — |
| `requests: tuple[HistoricalGenerationRequest, ...]` | — |
| `candidates: tuple[HistoricalGenerationCandidate, ...]` | — |

**使用的** [plan_ostfp_generation_reissue](migrate.md#plan_ostfp_generation_reissue)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L166)

## OstfpMigrationEvidence

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidence) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidence)

**使用场景**　确定哪些既有证据需随迁移重新签发。

**可以获得什么**　核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
OstfpMigrationEvidence
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `path: str` | — |
| `original: ByteSequence` | — |
| `identity: ArtifactIdentity` | — |
| `resources: tuple[OstfpMigrationEvidenceResource, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L94)

## OstfpMigrationEvidenceBinding

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidencebinding)

**使用场景**　确定哪些既有证据需随迁移重新签发。

**可以获得什么**　核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
OstfpMigrationEvidenceBinding
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `asset_id: str` | — |
| `asset_path: str` | — |
| `original: ByteSequence` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L75)

## OstfpMigrationEvidenceExtraction

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidenceextraction)

**使用场景**　确定哪些既有证据需随迁移重新签发。

**可以获得什么**　核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
OstfpMigrationEvidenceExtraction
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `plan: NativeOstfpMigrationPlan` | — |
| `evidence: tuple[OstfpMigrationEvidence, ...]` | — |

**使用的** [extract_ostfp_migration_evidence](migrate.md#extract_ostfp_migration_evidence)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L102)

## OstfpMigrationEvidenceResource

[EN](../../../../en/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [JA](../../../../ja/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource) · [ES](../../../../es/sdk/reference/python/migrate.md#ostfpmigrationevidenceresource)

**使用场景**　确定哪些既有证据需随迁移重新签发。

**可以获得什么**　核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [能力声明与验证记录](../../../../../OVERVIEW.zh.md#assurance)

~~~python
OstfpMigrationEvidenceResource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `resource_id: str` | — |
| `resource_kind: str` | — |
| `kind: str` | — |
| `uri: str` | — |
| `identity: ArtifactIdentity` | — |
| `media_type: str` | — |
| `dependencies: tuple[str, ...]` | — |
| `binding: OstfpMigrationEvidenceBinding \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L82)

## plan_native_ostfp_migration

[EN](../../../../en/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [JA](../../../../ja/sdk/reference/python/migrate.md#plan_native_ostfp_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#plan_native_ostfp_migration)

**使用场景**　开始迁移前核对 5.4 项目是否满足条件。

**可以获得什么**　在保留原 ZIP 的同时确认迁移资格和支持范围。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

确定对包装原型的可用性,而无需写作或重新链接。

~~~python
plan_native_ostfp_migration(source: OstfpMigrationSource, *, reissue_audio_renders: bool=False, archive_reproducibility_path: str | None=None, archive_generation_path: str | None=None, archive_optional_supplement_path: str | None=None) -> NativeOstfpMigrationPlan
~~~

**调用方式** `plan_native_ostfp_migration(source, reissue_audio_renders=reissue_audio_renders, archive_reproducibility_path=archive_reproducibility_path, archive_generation_path=archive_generation_path, archive_optional_supplement_path=archive_optional_supplement_path)`

**返回值** `NativeOstfpMigrationPlan`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L52) · [操作约定](../../API_REFERENCE.md#candidate-midi-take-group-validation) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L834)

## plan_ostfp_generation_reissue

[EN](../../../../en/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [JA](../../../../ja/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue) · [ES](../../../../es/sdk/reference/python/migrate.md#plan_ostfp_generation_reissue)

**使用场景**　准备将旧生成请求或 Context 重新绑定到迁移结果。

**可以获得什么**　核对请求历史与关联资料，选择需重新签发的对象。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project) · [生成](../../../../../OVERVIEW.zh.md#generation)

在任何草案证据重新发布之前,检查历史世代背景。

~~~python
plan_ostfp_generation_reissue(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> OstfpGenerationReissuePlan
~~~

**调用方式** `plan_ostfp_generation_reissue(source, limits, snapshot_limits)`

**返回值** `OstfpGenerationReissuePlan`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L191) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1417)

## preview_musicxml_initial_tempo

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_initial_tempo)

**使用场景**　在导入 Core 前审阅 MusicXML 起始速度。

**可以获得什么**　查看播放速度、印刷速度、两个文件标识和省略元素的位置。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

预览将 MusicXML 4.0 起始速度导入 OSTF Core 6.0.0。

~~~python
preview_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, measure_id: str | None=None, mark_id: str | None=None) -> MusicXmlInitialTempoPreview
~~~

**调用方式** `preview_musicxml_initial_tempo(xml, score, measure_id=measure_id, mark_id=mark_id)`

**返回值** `MusicXmlInitialTempoPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L41) · [操作约定](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L39)

## preview_musicxml_ostfp_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_ostfp_repeat)

**使用场景**　将 MusicXML 反复导入 OSTFP 前进行检查。

**可以获得什么**　核对小节映射、Visit 顺序及变更成员。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

批准前预览反复及 OSTFP 成员的变更。

~~~python
preview_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, review_recordings: bool=False) -> MusicXmlOstfpRepeatPreview
~~~

**调用方式** `preview_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, review_recordings=review_recordings)`

**返回值** `MusicXmlOstfpRepeatPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L116) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp)

## preview_musicxml_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#preview_musicxml_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#preview_musicxml_repeat)

**使用场景**　导入现有 Core 前先核对 MusicXML 反复。

**可以获得什么**　核对小节映射、Visit 顺序及三项输入的 SHA-256。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

按 MusicXML、Notation 与 Core 中的确切小节范围核对一段有限的反复。

~~~python
preview_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str) -> MusicXmlRepeatPreview
~~~

**调用方式** `preview_musicxml_repeat(xml, score, mapping, plan_id=plan_id)`

**返回值** `MusicXmlRepeatPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L188) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/test_stage_repeat_plan.py#L77)

## project_candidate_core_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_candidate_core_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_candidate_core_to_baseline)

**使用场景**　向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。

**可以获得什么**　在回迁可重现原谱的范围内，得到 5.4 Core 投影。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个候选人核心到 5.4 时,仅播放的版本重复了准确的候选人比特。

~~~python
project_candidate_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**调用方式** `project_candidate_core_to_baseline(source, max_byte_length)`

**返回值** `DraftCoreBaselineProjection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L814)

## project_candidate_ostfp_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_candidate_ostfp_to_baseline)

**使用场景**　让 5.4 应用能打开受支持的制作项目。

**可以获得什么**　得到重新绑定了有效成员引用的 5.4 项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

与支持的活跃伴侣一起设计一个候选人包到固定 5.4。

~~~python
project_candidate_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**调用方式** `project_candidate_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**返回值** `DraftOstfpBaselineProjection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L1684)

## project_core_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#project_core_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_core_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#project_core_to_lite)

**使用场景**　以 Lite 交换时允许省略部分歌曲信息。

**可以获得什么**　可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core)

项目单独的核心到Lite与明确授权的歌曲数据错误。

~~~python
project_core_to_lite(source: bytes | bytearray, max_input_bytes: int, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**调用方式** `project_core_to_lite(source, max_input_bytes, max_output_bytes, max_events, omit_song_fields, locations)`

**返回值** `LiteCoreConversion`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L68) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/lite-projection/inspect.py#L9)

## project_draft_core_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_draft_core_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_draft_core_to_baseline)

**使用场景**　向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。

**可以获得什么**　在回迁可重现原谱的范围内，得到 5.4 Core 投影。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

项目单独设计核心,当基线迁移重复准确输入时。

~~~python
project_draft_core_to_baseline(source: bytes | bytearray, max_byte_length: int) -> DraftCoreBaselineProjection
~~~

**调用方式** `project_draft_core_to_baseline(source, max_byte_length)`

**返回值** `DraftCoreBaselineProjection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) · [操作约定](../../API_REFERENCE.md#standalone-draft-core-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1392)

## project_draft_ostfp_to_baseline

[EN](../../../../en/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline) · [ES](../../../../es/sdk/reference/python/migrate.md#project_draft_ostfp_to_baseline)

**使用场景**　让 5.4 应用能打开受支持的制作项目。

**可以获得什么**　得到重新绑定了有效成员引用的 5.4 项目包。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

项目活跃成员进入新连接的 5.4 OSTFP。

~~~python
project_draft_ostfp_to_baseline(source: bytes | bytearray, limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None) -> DraftOstfpBaselineProjection
~~~

**调用方式** `project_draft_ostfp_to_baseline(source, limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**返回值** `DraftOstfpBaselineProjection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1691)

## project_ostfp_to_lite

[EN](../../../../en/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_ostfp_to_lite) · [ES](../../../../es/sdk/reference/python/migrate.md#project_ostfp_to_lite)

**使用场景**　将仅含 Score 的项目导出为乐队使用的 Lite 文件。

**可以获得什么**　只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite) · [Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

将仅封装 Score 的项目导出为 Lite，并在归档的 Score 成员中定位获准省略的字段。

~~~python
project_ostfp_to_lite(source: bytes | bytearray, limits: OstfpLimits, wrapper_project_id: str, max_output_bytes: int, max_events: int, omit_song_fields: list[LiteOmittedSongField] | tuple[LiteOmittedSongField, ...], locations: LiteConversionLocations) -> LiteCoreConversion
~~~

**调用方式** `project_ostfp_to_lite(source, limits, wrapper_project_id, max_output_bytes, max_events, omit_song_fields, locations)`

**返回值** `LiteCoreConversion`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite.py#L131) · [操作约定](../../API_REFERENCE.md#lite-expansion) · [调用示例](../../../../../../examples/sdk/lite-projection/project.py#L8)

## project_ostfp_to_score

[EN](../../../../en/sdk/reference/python/migrate.md#project_ostfp_to_score) · [JA](../../../../ja/sdk/reference/python/migrate.md#project_ostfp_to_score) · [ES](../../../../es/sdk/reference/python/migrate.md#project_ostfp_to_score)

**使用场景**　只将含素材项目中的乐谱交给另一应用。

**可以获得什么**　提取当前乐谱，同时单独保留原始 OSTFP。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

设计现有分数并单独保存原始包。

~~~python
project_ostfp_to_score(package_view: OstfpInspection) -> ScoreProjection
~~~

**调用方式** `project_ostfp_to_score(package_view)`

**返回值** `ScoreProjection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) · [操作约定](../../API_REFERENCE.md#manifest-and-member-inspection-scoped-validation-and-projection) · [调用示例](../../../../../../examples/sdk/inspect_ostfp.py#L26)

## read_lite_note_window

[EN](../../../../en/sdk/reference/python/migrate.md#read_lite_note_window) · [JA](../../../../ja/sdk/reference/python/migrate.md#read_lite_note_window) · [ES](../../../../es/sdk/reference/python/migrate.md#read_lite_note_window)

**使用场景**　只读取与 Lite 乐谱当前所示小节相交的旋律音符。

**可以获得什么**　取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。

**所属规范领域**　[Lite](../../../../../OVERVIEW.zh.md#lite)

![Lite score 选择的范围和跨界旋律的笔记](../../../../../images/api/zh/lite-note-window.svg)

横条表示各音符发声的区间。选区横跨小节线。对于每个与选区相交的音符，都可以读取其原始起点和时长。

阅读完整的笔记门在960-PPQ歌曲坐标中交叉(start_tick, end_tick)。

~~~python
read_lite_note_window(source: bytes | bytearray, start_tick: int, end_tick: int, max_input_bytes: int, max_events: int) -> list[LiteWindowNote]
~~~

**调用方式** `read_lite_note_window(source, start_tick, end_tick, max_input_bytes, max_events)`

**返回值** `list[LiteWindowNote]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) · [操作约定](../../API_REFERENCE.md#read-a-lite-note-window) · [调用示例](../../../../../../examples/sdk/note-window/draw.py#L9)

## restore_candidate_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_candidate_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_candidate_history_snapshot)

**使用场景**　取回先前编辑时的项目。

**可以获得什么**　读取指定历史成员中保存的原始 ZIP 字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

恢复选定的项目历史成员的准确比特。

~~~python
restore_candidate_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**调用方式** `restore_candidate_history_snapshot(source, limits, history_id, history_limits)`

**返回值** `RestoredDraftMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L507) · [操作约定](../../API_REFERENCE.md#candidate-ostfp-history-snapshot)

## restore_candidate_migration_source

[EN](../../../../en/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_candidate_migration_source) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_candidate_migration_source)

**使用场景**　从迁移结果中找回原来的 5.4 项目。

**可以获得什么**　提取迁移时保留的原始数据，还原迁移前的文件。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

从一个候选人包中返回准确的基线移民来源。

~~~python
restore_candidate_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**调用方式** `restore_candidate_migration_source(source, limits, history_limits)`

**返回值** `RestoredDraftMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L443) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L3457)

## restore_draft_history_snapshot

[EN](../../../../en/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_draft_history_snapshot) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_draft_history_snapshot)

**使用场景**　取回先前编辑时的项目。

**可以获得什么**　读取指定历史成员中保存的原始 ZIP 字节。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回所选择的项目草案历史成员,而无需重新播放或应用。

~~~python
restore_draft_history_snapshot(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**调用方式** `restore_draft_history_snapshot(source, limits, history_id, history_limits)`

**返回值** `RestoredDraftMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L474) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## restore_draft_migration_source

[EN](../../../../en/sdk/reference/python/migrate.md#restore_draft_migration_source) · [JA](../../../../ja/sdk/reference/python/migrate.md#restore_draft_migration_source) · [ES](../../../../es/sdk/reference/python/migrate.md#restore_draft_migration_source)

**使用场景**　从迁移结果中找回原来的 5.4 项目。

**可以获得什么**　提取迁移时保留的原始数据，还原迁移前的文件。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

返回准确的基因移民来源,独立限制和重新检查。

~~~python
restore_draft_migration_source(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> RestoredDraftMigrationSource
~~~

**调用方式** `restore_draft_migration_source(source, limits, history_limits)`

**返回值** `RestoredDraftMigrationSource`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L436) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1432)

## RestoredDraftMigrationSource

[EN](../../../../en/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [JA](../../../../ja/sdk/reference/python/migrate.md#restoreddraftmigrationsource) · [ES](../../../../es/sdk/reference/python/migrate.md#restoreddraftmigrationsource)

**使用场景**　从迁移结果中找回原来的 5.4 项目。

**可以获得什么**　提取迁移时保留的原始数据，还原迁移前的文件。

**所属规范领域**　[OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
RestoredDraftMigrationSource
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `history_id: str` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |

**使用的** [append_candidate_history_snapshot](migrate.md#append_candidate_history_snapshot) · [restore_candidate_history_snapshot](migrate.md#restore_candidate_history_snapshot) · [restore_candidate_migration_source](migrate.md#restore_candidate_migration_source) · [restore_draft_history_snapshot](migrate.md#restore_draft_history_snapshot) · [restore_draft_migration_source](migrate.md#restore_draft_migration_source)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L429)

## ScoreProjection

[EN](../../../../en/sdk/reference/python/migrate.md#scoreprojection) · [JA](../../../../ja/sdk/reference/python/migrate.md#scoreprojection) · [ES](../../../../es/sdk/reference/python/migrate.md#scoreprojection)

**使用场景**　只将含素材项目中的乐谱交给另一应用。

**可以获得什么**　提取当前乐谱，同时单独保留原始 OSTFP。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
ScoreProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_package: ByteSequence` | — |
| `output: ByteSequence` | — |
| `omitted_member_paths: tuple[str, ...]` | — |
| `unresolved_external_asset_ids: tuple[str, ...]` | — |
| `direction: str` | — |

**使用的** [project_ostfp_to_score](migrate.md#project_ostfp_to_score)

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1346)

## stage_musicxml_initial_tempo

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_initial_tempo)

**使用场景**　从已审阅的 MusicXML 生成包含起始速度的 Core 候选。

**可以获得什么**　核对两个输入，并根据省略策略返回候选和转换报告。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

生成已审阅的起始速度候选，默认拒绝已报告的省略。

~~~python
stage_musicxml_initial_tempo(xml: bytes | bytearray, score: bytes | bytearray, *, expected_source_sha256: str, expected_base_sha256: str, measure_id: str | None=None, mark_id: str | None=None, allow_omissions: bool=False) -> ConversionResult
~~~

**调用方式** `stage_musicxml_initial_tempo(xml, score, expected_source_sha256=expected_source_sha256, expected_base_sha256=expected_base_sha256, measure_id=measure_id, mark_id=mark_id, allow_omissions=allow_omissions)`

**返回值** `ConversionResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L249) · [操作约定](../../API_REFERENCE.md#import-an-opening-tempo-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/emit_tempo_conversion_cases.py#L40)

## stage_musicxml_ostfp_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_ostfp_repeat)

**使用场景**　将已审查的 MusicXML 反复应用到 OSTFP。

**可以获得什么**　记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

生成包含已批准反复的候选文件，保持输入 OSTFP 原样。

~~~python
stage_musicxml_ostfp_repeat(xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlOstfpRepeatPreview, review_recordings: bool=False, allow_omissions: bool=False) -> ConversionResult
~~~

**调用方式** `stage_musicxml_ostfp_repeat(xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings, allow_omissions=allow_omissions)`

**返回值** `ConversionResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L126) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-into-ostfp) · [调用示例](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L44)

## stage_musicxml_repeat

[EN](../../../../en/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [JA](../../../../ja/sdk/reference/python/migrate.md#stage_musicxml_repeat) · [ES](../../../../es/sdk/reference/python/migrate.md#stage_musicxml_repeat)

**使用场景**　将已审核的 MusicXML 反复应用到 Core 播放顺序。

**可以获得什么**　核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

生成已接受的反复计划，并报告输入与候选结果的标识。

~~~python
stage_musicxml_repeat(xml: bytes | bytearray, score: bytes | bytearray, mapping: bytes | bytearray, *, plan_id: str, accepted: MusicXmlRepeatPreview, allow_omissions: bool=False) -> ConversionResult
~~~

**调用方式** `stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted, allow_omissions=allow_omissions)`

**返回值** `ConversionResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L196) · [操作约定](../../API_REFERENCE.md#import-one-finite-repeat-from-musicxml) · [调用示例](../../../../../../examples/sdk/musicxml-playback/emit_repeat_conversion_cases.py#L26)

## validate_baseline_audio_render_projections

[EN](../../../../en/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [JA](../../../../ja/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_baseline_audio_render_projections)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

审计宣布了Render投标,提供的草案的一次复制。

~~~python
validate_baseline_audio_render_projections(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionValidation
~~~

**调用方式** `validate_baseline_audio_render_projections(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**返回值** `BaselineAudioRenderProjectionValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## validate_draft_audio_render_migrations

[EN](../../../../en/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [JA](../../../../ja/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_draft_audio_render_migrations)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

审查所有被宣布的移民声明与一个有限的阅读来源历史。

~~~python
validate_draft_audio_render_migrations(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**调用方式** `validate_draft_audio_render_migrations(source, limits, history_limits)`

**返回值** `DraftAudioRenderMigrationValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L754) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## validate_draft_audio_render_score_edits

[EN](../../../../en/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [JA](../../../../ja/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits) · [ES](../../../../es/sdk/reference/python/migrate.md#validate_draft_audio_render_score_edits)

**使用场景**　检查乐谱元数据编辑后重新签发的渲染记录。

**可以获得什么**　可针对单个对象或全部记录核对其与编辑前快照的联系。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

审计声明得分的转换数据提供一个有限的阅读预编历史。

~~~python
validate_draft_audio_render_score_edits(source: bytes | bytearray, limits: OstfpLimits, history_limits: OstfpLimits) -> DraftAudioRenderMigrationValidation
~~~

**调用方式** `validate_draft_audio_render_score_edits(source, limits, history_limits)`

**返回值** `DraftAudioRenderMigrationValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L762) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_baseline_audio_render_projection

[EN](../../../../en/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_baseline_audio_render_projection)

**使用场景**　重放并核对投影到 5.4 的渲染记录。

**可以获得什么**　重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个选择的基线Render和所有通过投影播放的会员。

~~~python
verify_baseline_audio_render_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, render_id: str, draft_source: bytes | bytearray, draft_limits: OstfpLimits, *, prepared_session: BaselinePreparedSessionProjection | None=None, max_archived_evidence_bytes: int | None=None, candidate_source: bool=False) -> BaselineAudioRenderProjectionVerification
~~~

**调用方式** `verify_baseline_audio_render_projection(baseline_source, baseline_limits, render_id, draft_source, draft_limits, prepared_session=prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes, candidate_source=candidate_source)`

**返回值** `BaselineAudioRenderProjectionVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1708)

## verify_baseline_prepared_session_projection

[EN](../../../../en/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_baseline_prepared_session_projection)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

重演一个基线准备的会议,使用独立供应的参与者<unk>。

~~~python
verify_baseline_prepared_session_projection(baseline_source: bytes | bytearray, baseline_limits: OstfpLimits, draft_source: bytes | bytearray, draft_limits: OstfpLimits, prepared_session: BaselinePreparedSessionProjection, *, max_archived_evidence_bytes: int | None=None) -> BaselinePreparedSessionProjectionVerification
~~~

**调用方式** `verify_baseline_prepared_session_projection(baseline_source, baseline_limits, draft_source, draft_limits, prepared_session, max_archived_evidence_bytes=max_archived_evidence_bytes)`

**返回值** `BaselinePreparedSessionProjectionVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_candidate_audio_render_migration

[EN](../../../../en/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_candidate_audio_render_migration)

**使用场景**　核实迁移到候选格式的渲染依据。

**可以获得什么**　用历史草案资料重现迁移，与目标 ZIP 逐字节比较。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

通过重新播放选定的存档草案,确认准确的候选人ZIP字节。

~~~python
verify_candidate_audio_render_migration(source: bytes | bytearray, limits: OstfpLimits, history_id: str, history_limits: OstfpLimits) -> CandidateAudioRenderMigrationVerification
~~~

**调用方式** `verify_candidate_audio_render_migration(source, limits, history_id, history_limits)`

**返回值** `CandidateAudioRenderMigrationVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) · [操作约定](../../API_REFERENCE.md#extract-baseline-companions-for-migration-review)

## verify_draft_audio_render_migration

[EN](../../../../en/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_draft_audio_render_migration) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_draft_audio_render_migration)

**使用场景**　核对从 5.4 迁移的渲染是否仍对应正确素材。

**可以获得什么**　可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个反对准确的历史项目,并检查了活跃链接。

~~~python
verify_draft_audio_render_migration(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**调用方式** `verify_draft_audio_render_migration(draft, render_id, history_limits)`

**返回值** `DraftAudioRenderMigrationVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L724) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_audio_render_score_edit

[EN](../../../../en/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [JA](../../../../ja/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit) · [ES](../../../../es/sdk/reference/python/migrate.md#verify_draft_audio_render_score_edit)

**使用场景**　检查乐谱元数据编辑后重新签发的渲染记录。

**可以获得什么**　可针对单个对象或全部记录核对其与编辑前快照的联系。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查一个 Score 数据显示反对其有限的预编辑截图。

~~~python
verify_draft_audio_render_score_edit(draft: OstfpInspection, render_id: str, history_limits: OstfpLimits) -> DraftAudioRenderMigrationVerification
~~~

**调用方式** `verify_draft_audio_render_score_edit(draft, render_id, history_limits)`

**返回值** `DraftAudioRenderMigrationVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_conversion.py#L732) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
