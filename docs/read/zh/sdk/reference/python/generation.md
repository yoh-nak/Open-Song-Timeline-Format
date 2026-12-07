<a id="python--track-generation-inputs-candidates-and-adoption"></a>
# Python · 跟踪生成输入、候选与采用

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](generation.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/generation.md)



跟踪生成输入、候选与采用

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [adopt_draft_dsp_fallback_replacement](#adopt_draft_dsp_fallback_replacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [adopt_draft_generation_candidate](#adopt_draft_generation_candidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [adopt_draft_render_replacement_candidate](#adopt_draft_render_replacement_candidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [AiConnectionManager](#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [attach_baseline_generation_context](#attach_baseline_generation_context) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [author_baseline_generation_context](#author_baseline_generation_context) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [author_draft_generation_candidate](#author_draft_generation_candidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [author_draft_generation_outcome](#author_draft_generation_outcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [author_draft_generation_request](#author_draft_generation_request) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [BaselineActiveGenerationContextDiagnostic](#baselineactivegenerationcontextdiagnostic) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineActiveGenerationContextValidation](#baselineactivegenerationcontextvalidation) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [BaselineGenerationContext](#baselinegenerationcontext) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [BaselineGenerationContextAttachment](#baselinegenerationcontextattachment) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [BassCandidate](#basscandidate) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassCoreOutput](#basscoreoutput) | 检查已加入贝斯的 Core 及原始输入 | 获取原始输入、更新后的 Core、检查结果和已核对候选。 |
| [BassGeneratedNote](#bassgeneratednote) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassGenerationContext](#bassgenerationcontext) | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 |
| [BassGenerationRequest](#bassgenerationrequest) | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 |
| [BassProvider](#bassprovider) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [BassProviderResult](#bassproviderresult) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [CandidateGenerationInput](#candidategenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [CandidateRenderDependency](#candidaterenderdependency) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [commit_generation_provider_candidate](#commit_generation_provider_candidate) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [commit_generation_provider_job_state](#commit_generation_provider_job_state) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [commit_generation_provider_submit](#commit_generation_provider_submit) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [compare_candidate_frame_duration_limit](#compare_candidate_frame_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compare_candidate_source_duration_limit](#compare_candidate_source_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compare_draft_visit_duration_limit](#compare_draft_visit_duration_limit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [correlate_generation_candidate](#correlate_generation_candidate) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [correlate_generation_offer](#correlate_generation_offer) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [create_generation_exchange_ai_adapter](#create_generation_exchange_ai_adapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [DraftAdoptionCheckpoint](#draftadoptioncheckpoint) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [DraftCandidateRenderDependencies](#draftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [DraftCandidateRenderReplacementVerification](#draftcandidaterenderreplacementverification) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationCandidate](#draftgenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationOutcomeVerification](#draftgenerationoutcomeverification) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [DraftGenerationRequestVerification](#draftgenerationrequestverification) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [generate_bass](#generate_bass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generate_harmony](#generate_harmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generate_melody](#generate_melody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generate_phrase](#generate_phrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generate_rhythm](#generate_rhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [GenerationCancellationReply](#generationcancellationreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [GenerationCandidateBinding](#generationcandidatebinding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [GenerationCandidateCorrelation](#generationcandidatecorrelation) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationCapabilities](#generationcapabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [GenerationClientJob](#generationclientjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationDiagnosticNotice](#generationdiagnosticnotice) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationJobHistory](#generationjobhistory) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [GenerationJobProgress](#generationjobprogress) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationJobSnapshot](#generationjobsnapshot) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationJobUpdate](#generationjobupdate) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [GenerationOfferCorrelation](#generationoffercorrelation) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [GenerationProviderCandidateResult](#generationprovidercandidateresult) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [GenerationProviderCheckpoint](#generationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [GenerationProviderJob](#generationproviderjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationProviderJobStateResult](#generationproviderjobstateresult) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [GenerationProviderSubmitResult](#generationprovidersubmitresult) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [GenerationStatusReply](#generationstatusreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [GenerationSubmission](#generationsubmission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [GenerationSubmissionDecision](#generationsubmissiondecision) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [GenerationSubmissionLedger](#generationsubmissionledger) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [GenerationSubmitBinding](#generationsubmitbinding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [HarmonyCandidate](#harmonycandidate) | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 |
| [HarmonyCoreOutput](#harmonycoreoutput) | 检查生成前后的乐曲 | 获得原始字节、添加和声后的字节、检查结果及候选。 |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 |
| [HarmonyGenerationContext](#harmonygenerationcontext) | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 |
| [HarmonyProvider](#harmonyprovider) | 在同一生成流程使用规则引擎或外部 Provider | 可替换从通用输入返回四个级数的函数。 |
| [HarmonyProviderResult](#harmonyproviderresult) | 标识引擎和候选和弦级数 | 传入引擎 ID、版本和按小节排列的四个级数。 |
| [initialize_draft_adoption](#initialize_draft_adoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [inspect_candidate_generation_input](#inspect_candidate_generation_input) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspect_draft_candidate_render_dependencies](#inspect_draft_candidate_render_dependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspect_edition_generation_context](#inspect_edition_generation_context) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspect_generation_cancellation_reply](#inspect_generation_cancellation_reply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspect_generation_candidate_binding](#inspect_generation_candidate_binding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [inspect_generation_capabilities](#inspect_generation_capabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [inspect_generation_client_job](#inspect_generation_client_job) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [inspect_generation_diagnostic](#inspect_generation_diagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [inspect_generation_job_history](#inspect_generation_job_history) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [inspect_generation_job_state](#inspect_generation_job_state) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [inspect_generation_project_artifact](#inspect_generation_project_artifact) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [inspect_generation_status_reply](#inspect_generation_status_reply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspect_generation_submission](#inspect_generation_submission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspect_generation_submit_binding](#inspect_generation_submit_binding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [materialize_bass_candidate](#materialize_bass_candidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materialize_harmony_candidate](#materialize_harmony_candidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materialize_melody_candidate](#materialize_melody_candidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materialize_phrase_candidate](#materialize_phrase_candidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materialize_rhythm_candidate](#materialize_rhythm_candidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [MelodyCandidate](#melodycandidate) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyCoreOutput](#melodycoreoutput) | 我想同时查看生成结果和原 Core | 获得输入、更新后的 Core、检查结果与已验证的候选。 |
| [MelodyGeneratedNote](#melodygeneratednote) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyGenerationContext](#melodygenerationcontext) | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 |
| [MelodyGenerationRequest](#melodygenerationrequest) | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 |
| [MelodyProvider](#melodyprovider) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MelodyProviderResult](#melodyproviderresult) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MusicalSnapshotProjection](#musicalsnapshotprojection) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [PhraseCandidate](#phrasecandidate) | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 |
| [PhraseCoreOutput](#phrasecoreoutput) | 检查原始数据和合并编辑后的 Core | 获取待保存的 Core、原始输入、检查结果和已核对的乐句。 |
| [PhraseGenerationRequest](#phrasegenerationrequest) | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 |
| [PhraseProviders](#phraseproviders) | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 |
| [project_ostfp_musical_snapshot](#project_ostfp_musical_snapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [read_draft_adoption](#read_draft_adoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [read_generation_provider_submission](#read_generation_provider_submission) | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 |
| [respond_generation_provider_job](#respond_generation_provider_job) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [restore_generation_provider_checkpoint](#restore_generation_provider_checkpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [RhythmCandidate](#rhythmcandidate) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmCoreOutput](#rhythmcoreoutput) | 查看鼓点变更前后与候选核对结果 | 获取原始输入、修改后的 Core、检查结果和已核对候选。 |
| [RhythmGeneratedNote](#rhythmgeneratednote) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmGenerationContext](#rhythmgenerationcontext) | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 |
| [RhythmHit](#rhythmhit) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProvider](#rhythmprovider) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProviderResult](#rhythmproviderresult) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [save_generation_provider_checkpoint](#save_generation_provider_checkpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [validate_baseline_active_generation_context](#validate_baseline_active_generation_context) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validate_generation_candidate](#validate_generation_candidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [verify_draft_candidate_render_replacement](#verify_draft_candidate_render_replacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_draft_generation_note_scope](#verify_draft_generation_note_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verify_draft_generation_outcome](#verify_draft_generation_outcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [verify_draft_generation_package_scope](#verify_draft_generation_package_scope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verify_draft_generation_request](#verify_draft_generation_request) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [verify_draft_render_replacement_package_scope](#verify_draft_render_replacement_package_scope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verify_generation_request_member](#verify_generation_request_member) | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 |

## adopt_draft_dsp_fallback_replacement

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_dsp_fallback_replacement)

**使用场景**　采纳使用 DSP 替代渲染的生成候选。

**可以获得什么**　核对备用素材及其绑定，再继续受支持的采纳操作。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

原子采用验证的移动 DSP 落后替代,并记录其收件。

~~~python
adopt_draft_dsp_fallback_replacement(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, source: bytes, expected: ArtifactIdentity, candidate: bytes, limits: OstfpLimits, alternative_id: str) -> dict[str, object]
~~~

**调用方式** `adopt_draft_dsp_fallback_replacement(storage, namespace, max_bytes, adoption_id, source, expected, candidate, limits, alternative_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) · [操作约定](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adopt_draft_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_generation_candidate)

**使用场景**　将已检查的生成候选采纳到项目中。

**可以获得什么**　核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
adopt_draft_generation_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**调用方式** `adopt_draft_generation_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft_adoption_replay.py#L25)

## adopt_draft_render_replacement_candidate

[EN](../../../../en/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#adopt_draft_render_replacement_candidate)

**使用场景**　将旧渲染替换为已核实的候选。

**可以获得什么**　取得受支持渲染替换的采纳状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

明确的采用与确认单轮替代的包。

~~~python
adopt_draft_render_replacement_candidate(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int, adoption_id: str, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**调用方式** `adopt_draft_render_replacement_candidate(storage, namespace, max_bytes, adoption_id, base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1390)

## AiConnectionManager

[EN](../../../../en/sdk/reference/python/generation.md#aiconnectionmanager) · [JA](../../../../ja/sdk/reference/python/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/python/generation.md#aiconnectionmanager)

**使用场景**　在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。

**可以获得什么**　校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

在单个应用事件循环中管理已授权的 AI 连接。

~~~python
AiConnectionManager
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self) -> None` | — |
| `connect(self, grant: _Grant, transport: _Transport) -> str` | 登记已授权的提供方与范围，并取得绑定调用方的连接 ID。 注册已授权的许可与绑定到相应提供方的适配器。 |
| `disconnect(self, client_id: str, connection_id: str) -> None` | 立即撤销连接。提供方上的任务可能继续运行。 |
| `submit(self, client_id: str, connection_id: str, request: _Request, record_attempt: Callable[[_Attempt], Awaitable[bool]] \| None=None) -> _Job` | 发送获准的数据并检查返回任务的状态。 发送应用已批准披露的不可变字节。 |
| `resume(self, client_id: str, connection_id: str, request: _Request, retained: _Attempt) -> _Job` | 使用新授权的连接恢复已记录的请求，无须发送 Submit。 |
| `status(self, client_id: str, connection_id: str, request_id: str) -> _Job` | 查询同一请求与提供方任务，无须启动新的生成。 通过同一条授权的提供方路径查询已记录的请求。 |
| `cancel(self, client_id: str, connection_id: str, request_id: str) -> _Job` | 请求提供方取消，并确认是否已收到取消结果。 请求取消。只有提供方返回 cancelled 才表示取消已确认。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_ai_connection.py#L80) · [操作约定](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attach_baseline_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#attach_baseline_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#attach_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#attach_baseline_generation_context)

**使用场景**　将已创建的 5.4 生成 Context 随项目交付。

**可以获得什么**　得到包含指定 Context 的包，供其他应用重新读取。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

连接一个新创作的背景和一个独立的ZIP截图到一个 5.4 父母。

~~~python
attach_baseline_generation_context(parent_source: bytes | bytearray, parent_limits: OstfpLimits, snapshot_source: bytes | bytearray, snapshot_limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int, document_path: str, snapshot_path: str, asset_id: str) -> BaselineGenerationContextAttachment
~~~

**调用方式** `attach_baseline_generation_context(parent_source, parent_limits, snapshot_source, snapshot_limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes, document_path=document_path, snapshot_path=snapshot_path, asset_id=asset_id)`

**返回值** `BaselineGenerationContextAttachment`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_baseline_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#author_baseline_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#author_baseline_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#author_baseline_generation_context)

**使用场景**　向 5.4 生成服务明确本次输入的歌曲。

**可以获得什么**　创建绑定到指定歌曲快照的 Context 文档。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

创作新鲜的独特的生成音乐背景为一个封闭的 5.4 音乐截图。

~~~python
author_baseline_generation_context(source: bytes | bytearray, limits: OstfpLimits, *, identifier: str, context_id: str, snapshot_uri: str, max_document_bytes: int) -> BaselineGenerationContext
~~~

**调用方式** `author_baseline_generation_context(source, limits, identifier=identifier, context_id=context_id, snapshot_uri=snapshot_uri, max_document_bytes=max_document_bytes)`

**返回值** `BaselineGenerationContext`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_candidate)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

包装一个提议的分数,并在返回候选人之前检查其笔记范围。

~~~python
author_draft_generation_candidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, proposed_score: bytes | bytearray, *, context_id: str, outcome_id: str, max_document_bytes: int, evidence_ids: dict[str, str] | None=None, archive_expression_reports: tuple[str, ...]=()) -> DraftGenerationCandidate
~~~

**调用方式** `author_draft_generation_candidate(base, limits, request, proposed_score, context_id=context_id, outcome_id=outcome_id, max_document_bytes=max_document_bytes, evidence_ids=evidence_ids, archive_expression_reports=archive_expression_reports)`

**返回值** `DraftGenerationCandidate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1260)

## author_draft_generation_outcome

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_outcome) · [JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_outcome)

**使用场景**　记录生成请求返回了哪个候选结果。

**可以获得什么**　创建 Outcome，或将其与传入的请求及候选资料核对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将验证的请求与一个单独的输出项目和背景联系起来。

~~~python
author_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, max_document_bytes: int, identifier: str) -> dict[str, object]
~~~

**调用方式** `author_draft_generation_outcome(base, output, limits, request, max_document_bytes, identifier)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1490)

## author_draft_generation_request

[EN](../../../../en/sdk/reference/python/generation.md#author_draft_generation_request) · [JA](../../../../ja/sdk/reference/python/generation.md#author_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#author_draft_generation_request)

**使用场景**　为一首歌创建生成请求，并在接收端核对来源。

**可以获得什么**　可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将一个单一的轨道和点数点间隔连接到准确的背景比特。

~~~python
author_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, max_document_bytes: int, *, identifier: str, track_id: str, start_tick: int, duration_ticks: int, instruction: str) -> dict[str, object]
~~~

**调用方式** `author_draft_generation_request(source, limits, context, max_document_bytes, identifier=identifier, track_id=track_id, start_tick=start_tick, duration_ticks=duration_ticks, instruction=instruction)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1312)

## BaselineActiveGenerationContextDiagnostic

[EN](../../../../en/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextdiagnostic)

**使用场景**　核对项目中保存的生成 Context 是否仍对应当前歌曲。

**可以获得什么**　查看有效 Context 的核对结果及问题位置。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
BaselineActiveGenerationContextDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476)

## BaselineActiveGenerationContextValidation

[EN](../../../../en/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [JA](../../../../ja/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation) · [ES](../../../../es/sdk/reference/python/generation.md#baselineactivegenerationcontextvalidation)

**使用场景**　核对项目中保存的生成 Context 是否仍对应当前歌曲。

**可以获得什么**　查看有效 Context 的核对结果及问题位置。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
BaselineActiveGenerationContextValidation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: str` | — |
| `diagnostics: tuple[BaselineActiveGenerationContextDiagnostic, ...]` | — |
| `document_path: str \| None` | — |
| `context_id: str \| None` | — |
| `snapshot_identity: ArtifactIdentity \| None` | — |
| `scope: str` | — |

**使用的** [inspect_edition_generation_context](generation.md#inspect_edition_generation_context) · [validate_baseline_active_generation_context](generation.md#validate_baseline_active_generation_context)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484)

## BaselineGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#baselinegenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontext)

**使用场景**　向 5.4 生成服务明确本次输入的歌曲。

**可以获得什么**　创建绑定到指定歌曲快照的 Context 文档。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
BaselineGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot: ByteSequence` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |

**使用的** [author_baseline_generation_context](generation.md#author_baseline_generation_context)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384)

## BaselineGenerationContextAttachment

[EN](../../../../en/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [JA](../../../../ja/sdk/reference/python/generation.md#baselinegenerationcontextattachment) · [ES](../../../../es/sdk/reference/python/generation.md#baselinegenerationcontextattachment)

**使用场景**　将已创建的 5.4 生成 Context 随项目交付。

**可以获得什么**　得到包含指定 Context 的包，供其他应用重新读取。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
BaselineGenerationContextAttachment
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `snapshot_identity: ArtifactIdentity` | — |
| `inspection: OstfpInspection` | — |

**使用的** [attach_baseline_generation_context](generation.md#attach_baseline_generation_context)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420)

## BassCandidate

[EN](../../../../en/sdk/reference/python/generation.md#basscandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#basscandidate) · [ES](../../../../es/sdk/reference/python/generation.md#basscandidate)

**使用场景**　应用候选前预览贝斯的时间和音高。

**可以获得什么**　查看片段内起点和时长 Tick 以及 MIDI 音高。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
BassCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `request_id: str` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: tuple[BassGeneratedNote, ...]` | — |

**使用的** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L56)

## BassCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#basscoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#basscoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#basscoreoutput)

**使用场景**　检查已加入贝斯的 Core 及原始输入。

**可以获得什么**　获取原始输入、更新后的 Core、检查结果和已核对候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
BassCoreOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: BassCandidate` | — |

**使用的** [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L64)

## BassGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#bassgeneratednote) · [JA](../../../../ja/sdk/reference/python/generation.md#bassgeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#bassgeneratednote)

**使用场景**　应用候选前预览贝斯的时间和音高。

**可以获得什么**　查看片段内起点和时长 Tick 以及 MIDI 音高。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

起点和时长以片段内 Tick 表示的音符。

~~~python
BassGeneratedNote
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L51)

## BassGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#bassgenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#bassgenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#bassgenerationcontext)

**使用场景**　向外部 Provider 提供允许的贝斯音高。

**可以获得什么**　读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
BassGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `bass_pitches: tuple[int, int]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L27)

## BassGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#bassgenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#bassgenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#bassgenerationrequest)

**使用场景**　指定贝斯插入位置与根音。

**可以获得什么**　指定已有轨道、空片段、小节起点和 MIDI 根音。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
BassGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**使用的** [generate_bass](generation.md#generate_bass) · [materialize_bass_candidate](generation.md#materialize_bass_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L16)

## BassProvider

[EN](../../../../en/sdk/reference/python/generation.md#bassprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#bassprovider) · [ES](../../../../es/sdk/reference/python/generation.md#bassprovider)

**使用场景**　由外部生成器选择三个贝斯音符。

**可以获得什么**　标识生成器，并为每个位置返回根音或五度音索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
BassProvider = Callable[[BassGenerationContext], BassProviderResult]
~~~

**使用的** [generate_bass](generation.md#generate_bass)

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L47)

## BassProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#bassproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#bassproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#bassproviderresult)

**使用场景**　由外部生成器选择三个贝斯音符。

**可以获得什么**　标识生成器，并为每个位置返回根音或五度音索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
BassProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L41)

## CandidateGenerationInput

[EN](../../../../en/sdk/reference/python/generation.md#candidategenerationinput) · [JA](../../../../ja/sdk/reference/python/generation.md#candidategenerationinput) · [ES](../../../../es/sdk/reference/python/generation.md#candidategenerationinput)

**使用场景**　确定生成任务输入前，核对文档与歌曲。

**可以获得什么**　检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
CandidateGenerationInput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: OstfpInspection` | — |
| `context_id: str` | — |
| `context_path: str` | — |
| `context: ByteSequence` | — |
| `archive_identity: ArtifactIdentity` | — |
| `context_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**使用的** [inspect_candidate_generation_input](generation.md#inspect_candidate_generation_input)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32)

## CandidateRenderDependency

[EN](../../../../en/sdk/reference/python/generation.md#candidaterenderdependency) · [JA](../../../../ja/sdk/reference/python/generation.md#candidaterenderdependency) · [ES](../../../../es/sdk/reference/python/generation.md#candidaterenderdependency)

**使用场景**　采纳生成的渲染前检查其依赖哪些素材和文档。

**可以获得什么**　列出候选所引用的依赖，据此确定验证输入。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
CandidateRenderDependency
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `render_id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `previous_score_sha256: str` | — |
| `candidate_score_sha256: str` | — |
| `output_asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363)

## commit_generation_provider_candidate

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_candidate)

**使用场景**　将服务返回的生成候选记录到任务。

**可以获得什么**　取得提交结果，并交付关联到请求的候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

委托一个经过验证的候选人和其下一个正在运行的就业状态作为一个审查。

~~~python
commit_generation_provider_candidate(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, publication: bytes | bytearray, result_project: bytes | bytearray, state_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCandidateResult
~~~

**调用方式** `commit_generation_provider_candidate(storage, storage_key, expected_revision, service_namespace, requester, job_id, publication, result_project, state_message_id, max_bytes, max_message_bytes, limits)`

**返回值** `GenerationProviderCandidateResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2657) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## commit_generation_provider_job_state

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_job_state)

**使用场景**　在生成服务中提交进度或结束状态。

**可以获得什么**　取得已提交的状态更新，以供后续查询。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

提供可靠的工人更新。发布和取消使用其专门的操作。

~~~python
commit_generation_provider_job_state(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, job_id: str, message: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderJobStateResult
~~~

**调用方式** `commit_generation_provider_job_state(storage, storage_key, expected_revision, service_namespace, requester, job_id, message, max_bytes, max_message_bytes, limits)`

**返回值** `GenerationProviderJobStateResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2813) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L142)

## commit_generation_provider_submit

[EN](../../../../en/sdk/reference/python/generation.md#commit_generation_provider_submit) · [JA](../../../../ja/sdk/reference/python/generation.md#commit_generation_provider_submit) · [ES](../../../../es/sdk/reference/python/generation.md#commit_generation_provider_submit)

**使用场景**　记录生成服务已受理的请求。

**可以获得什么**　取得已提交的受理结果，供之后查询任务。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

提交批准的提交,在提交其接受或重复回复之前。

~~~python
commit_generation_provider_submit(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, service_namespace: str, requester: str, submit: GenerationSubmitBinding, request_path: str, proposed_job_id: str, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**调用方式** `commit_generation_provider_submit(storage, storage_key, expected_revision, service_namespace, requester, submit, request_path, proposed_job_id, response_message_id, max_bytes, max_message_bytes, limits)`

**返回值** `GenerationProviderSubmitResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2595) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L58)

## compare_candidate_frame_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_frame_duration_limit)

**使用场景**　检查一段演奏是否符合生成请求的时长限制。

**可以获得什么**　可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

比较连接的 PCM 音频的源框与一个字面十数字的报价限制。

~~~python
compare_candidate_frame_duration_limit(archive: bytes | bytearray, limits: OstfpLimits, offer: bytes | bytearray, max_document_bytes: int, *, asset_id: str, start_frame: int, frame_count: int) -> str
~~~

**调用方式** `compare_candidate_frame_duration_limit(archive, limits, offer, max_document_bytes, asset_id=asset_id, start_frame=start_frame, frame_count=frame_count)`

**返回值** `str`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1851) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L461)

## compare_candidate_source_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [JA](../../../../ja/sdk/reference/python/generation.md#compare_candidate_source_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_candidate_source_duration_limit)

**使用场景**　检查一段演奏是否符合生成请求的时长限制。

**可以获得什么**　可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

比较一个候选人得分的源点范围与字面十数报价限制。

~~~python
compare_candidate_source_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, start_tick: int, duration_ticks: int) -> str
~~~

**调用方式** `compare_candidate_source_duration_limit(score, offer, max_document_bytes, start_tick=start_tick, duration_ticks=duration_ticks)`

**返回值** `str`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L415)

## compare_draft_visit_duration_limit

[EN](../../../../en/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [JA](../../../../ja/sdk/reference/python/generation.md#compare_draft_visit_duration_limit) · [ES](../../../../es/sdk/reference/python/generation.md#compare_draft_visit_duration_limit)

**使用场景**　检查一段演奏是否符合生成请求的时长限制。

**可以获得什么**　可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

比较一个草案的最终访问范围与一个报价的字面十数期限。

~~~python
compare_draft_visit_duration_limit(score: bytes | bytearray, offer: bytes | bytearray, max_document_bytes: int, *, performance_plan_id: str, visit_id: str, start_tick: int, duration_ticks: int) -> str
~~~

**调用方式** `compare_draft_visit_duration_limit(score, offer, max_document_bytes, performance_plan_id=performance_plan_id, visit_id=visit_id, start_tick=start_tick, duration_ticks=duration_ticks)`

**返回值** `str`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1869) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L418)

## correlate_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#correlate_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_candidate)

**使用场景**　核对候选编曲是否来自预期的任务。

**可以获得什么**　读取候选标识，检查其与原请求及任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

反对保留的工作,而不发明失踪的照片。

~~~python
correlate_generation_candidate(candidate: GenerationCandidateBinding, job: GenerationJobSnapshot, prior: GenerationCandidateBinding | None=None) -> GenerationCandidateCorrelation
~~~

**调用方式** `correlate_generation_candidate(candidate, job, prior)`

**返回值** `GenerationCandidateCorrelation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2298) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L51)

## correlate_generation_offer

[EN](../../../../en/sdk/reference/python/generation.md#correlate_generation_offer) · [JA](../../../../ja/sdk/reference/python/generation.md#correlate_generation_offer) · [ES](../../../../es/sdk/reference/python/generation.md#correlate_generation_offer)

**使用场景**　检查服务提供的条件是否符合请求。

**可以获得什么**　根据能力匹配结果选择请求接收方。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

确认精确选择的能力,并提供一个对发现证据的报价。

~~~python
correlate_generation_offer(discovery: GenerationCapabilities, submit: GenerationSubmitBinding) -> GenerationOfferCorrelation
~~~

**调用方式** `correlate_generation_offer(discovery, submit)`

**返回值** `GenerationOfferCorrelation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1742) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L42)

## create_generation_exchange_ai_adapter

[EN](../../../../en/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [JA](../../../../ja/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter) · [ES](../../../../es/sdk/reference/python/generation.md#create_generation_exchange_ai_adapter)

**使用场景**　通过共用的 AI 连接发送已批准的 Generation Exchange 请求。

**可以获得什么**　创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

将已授权且固定的 Generation Exchange 1.1 Submit 绑定到适配器。

~~~python
create_generation_exchange_ai_adapter(binding: GenerationSubmitBinding, scope_id: str, max_message_bytes: int, exchange: Callable[[ByteSequence], Awaitable[ByteSequence]], next_message_id: Callable[[], str], recover_submission: Callable[[ByteSequence], Awaitable[ByteSequence | None]] | None=None) -> _Transport
~~~

**调用方式** `create_generation_exchange_ai_adapter(binding, scope_id, max_message_bytes, exchange, next_message_id, recover_submission)`

**返回值** `_Transport`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_ai_adapter.py#L20) · [操作约定](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L90)

## DraftAdoptionCheckpoint

[EN](../../../../en/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#draftadoptioncheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#draftadoptioncheckpoint)

**使用场景**　从初始状态开始跟踪生成候选的采纳过程。

**可以获得什么**　为采纳起点创建检查点，并可在之后读取已存状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
DraftAdoptionCheckpoint
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: str` | — |
| `project: ByteSequence` | — |
| `receipts: tuple[dict[str, object], ...]` | — |

**使用的** [read_draft_adoption](generation.md#read_draft_adoption)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26)

## DraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderdependencies)

**使用场景**　采纳生成的渲染前检查其依赖哪些素材和文档。

**可以获得什么**　列出候选所引用的依赖，据此确定验证输入。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftCandidateRenderDependencies
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `original_score_identity: ArtifactIdentity` | — |
| `candidate_score_identity: ArtifactIdentity` | — |
| `dependencies: tuple[CandidateRenderDependency, ...]` | — |
| `scope: str` | — |

**使用的** [inspect_draft_candidate_render_dependencies](generation.md#inspect_draft_candidate_render_dependencies)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374)

## DraftCandidateRenderReplacementVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [JA](../../../../ja/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidaterenderreplacementverification)

**使用场景**　采纳渲染替换提案前检查其影响。

**可以获得什么**　核对受支持的依赖和包差异，已保存的音频也是检查对象。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

~~~python
DraftCandidateRenderReplacementVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `previous_render_id: str` | — |
| `replacement_render_id: str` | — |
| `document_path: str` | — |
| `score_identity: ArtifactIdentity` | — |
| `previous_asset_id: str` | — |
| `previous_identity: ArtifactIdentity` | — |
| `asset_id: str` | — |
| `output_identity: ArtifactIdentity` | — |
| `source_identity: ArtifactIdentity` | — |
| `candidate_identity: ArtifactIdentity` | — |
| `scope: str` | — |

**使用的** [verify_draft_candidate_render_replacement](generation.md#verify_draft_candidate_render_replacement)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [JA](../../../../ja/sdk/reference/python/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/python/generation.md#draftcandidatereportreissueerror)

**使用场景**　查明为何无法为替换后的候选重新签发报告。

**可以获得什么**　调用方可区分阻碍重新签发的错误。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
DraftCandidateReportReissueError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, document_path: str, fields: tuple[str, ...]) -> None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationartifacts) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationartifacts)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
DraftGenerationArtifacts
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: bytes \| bytearray` | — |
| `context: bytes \| bytearray` | — |

**使用的** [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [author_draft_generation_candidate](generation.md#author_draft_generation_candidate) · [author_draft_generation_outcome](generation.md#author_draft_generation_outcome) · [verify_draft_generation_note_scope](generation.md#verify_draft_generation_note_scope)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127)

## DraftGenerationCandidate

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationcandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationcandidate)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
DraftGenerationCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `candidate: ByteSequence` | — |
| `context: ByteSequence` | — |
| `outcome: ByteSequence` | — |
| `verification: dict[str, object]` | — |

**使用的** [author_draft_generation_candidate](generation.md#author_draft_generation_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355)

## DraftGenerationOutcomeVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationoutcomeverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationoutcomeverification)

**使用场景**　记录生成请求返回了哪个候选结果。

**可以获得什么**　创建 Outcome，或将其与传入的请求及候选资料核对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
DraftGenerationOutcomeVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `verified_request: DraftGenerationRequestVerification` | — |
| `output_project: OstfpInspection` | — |

**使用的** [verify_draft_generation_outcome](generation.md#verify_draft_generation_outcome)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161)

## DraftGenerationRequestVerification

[EN](../../../../en/sdk/reference/python/generation.md#draftgenerationrequestverification) · [JA](../../../../ja/sdk/reference/python/generation.md#draftgenerationrequestverification) · [ES](../../../../es/sdk/reference/python/generation.md#draftgenerationrequestverification)

**使用场景**　为一首歌创建生成请求，并在接收端核对来源。

**可以获得什么**　可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
DraftGenerationRequestVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `project: OstfpInspection` | — |

**使用的** [verify_draft_generation_request](generation.md#verify_draft_generation_request)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98)

## generate_bass

[EN](../../../../en/sdk/reference/python/generation.md#generate_bass) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_bass) · [ES](../../../../es/sdk/reference/python/generation.md#generate_bass)

**使用场景**　在所选片段中提议一小节贝斯。

**可以获得什么**　根据指定根音与和弦五度音获得一个二分音符和两个四分音符。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

为一个固定 3/4、4/4 或 6/8 拍的空 Bass Clip 提议由根音和五度音组成的型。

~~~python
generate_bass(source: bytes, request: BassGenerationRequest, max_byte_length: int, provider: BassProvider | None=None) -> BassCandidate
~~~

**调用方式** `generate_bass(source, request, max_byte_length, provider)`

**返回值** `BassCandidate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L106) · [操作约定](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-bass.py#L21)

## generate_harmony

[EN](../../../../en/sdk/reference/python/generation.md#generate_harmony) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_harmony) · [ES](../../../../es/sdk/reference/python/generation.md#generate_harmony)

**使用场景**　离线为四个空小节提出和弦进行。

**可以获得什么**　在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

用内置配方或调用者的 Provider 提出四个和弦。

~~~python
generate_harmony(source: bytes, request: HarmonyGenerationRequest, max_byte_length: int, provider: HarmonyProvider | None=None) -> HarmonyCandidate
~~~

**调用方式** `generate_harmony(source, request, max_byte_length, provider)`

**返回值** `HarmonyCandidate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L238) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L77)

## generate_melody

[EN](../../../../en/sdk/reference/python/generation.md#generate_melody) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_melody) · [ES](../../../../es/sdk/reference/python/generation.md#generate_melody)

**使用场景**　我想在已有空片段中生成一小节旋律候选。

**可以获得什么**　按所选和弦与音区返回四个四分音符候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

为一个固定 3/4、4/4 或 6/8 拍的空旋律 Clip 的每拍提议一个 Note。

~~~python
generate_melody(source: bytes, request: MelodyGenerationRequest, max_byte_length: int, provider: MelodyProvider | None=None) -> MelodyCandidate
~~~

**调用方式** `generate_melody(source, request, max_byte_length, provider)`

**返回值** `MelodyCandidate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L267) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.py#L24)

## generate_phrase

[EN](../../../../en/sdk/reference/python/generation.md#generate_phrase) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_phrase) · [ES](../../../../es/sdk/reference/python/generation.md#generate_phrase)

**使用场景**　在同一小节中提议三个声部。

**可以获得什么**　获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

在同一现有小节中生成旋律、贝斯和节奏候选。

~~~python
generate_phrase(source: bytes, request: PhraseGenerationRequest, max_byte_length: int, providers: PhraseProviders | None=None) -> PhraseCandidate
~~~

**调用方式** `generate_phrase(source, request, max_byte_length, providers)`

**返回值** `PhraseCandidate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L69) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L108)

## generate_rhythm

[EN](../../../../en/sdk/reference/python/generation.md#generate_rhythm) · [JA](../../../../ja/sdk/reference/python/generation.md#generate_rhythm) · [ES](../../../../es/sdk/reference/python/generation.md#generate_rhythm)

**使用场景**　用选定鼓组生成一小节节奏。

**可以获得什么**　指定底鼓、军鼓和镲片槽位并获得候选音符。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

使用鼓组内明确指定的三个槽位提议一小节节奏。

~~~python
generate_rhythm(source: bytes, request: RhythmGenerationRequest, max_byte_length: int, provider: RhythmProvider | None=None) -> RhythmCandidate
~~~

**调用方式** `generate_rhythm(source, request, max_byte_length, provider)`

**返回值** `RhythmCandidate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L162) · [操作约定](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-rhythm.py#L21)

## GenerationCancellationReply

[EN](../../../../en/sdk/reference/python/generation.md#generationcancellationreply) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcancellationreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationcancellationreply)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationCancellationReply
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_request: ByteSequence` | — |
| `disposition: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**使用的** [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2212)

## GenerationCandidateBinding

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatebinding) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatebinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatebinding)

**使用场景**　核对候选编曲是否来自预期的任务。

**可以获得什么**　读取候选标识，检查其与原请求及任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationCandidateBinding
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `artifact: GenerationProjectArtifactInspection` | — |
| `published_at_sequence: int` | — |
| `candidate_id: str` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `base_context_bytes: ByteSequence` | — |
| `output_context_bytes: ByteSequence` | — |
| `base_context: OstfpInspection` | — |
| `output_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `base_context_status: str` | — |
| `output_selections: tuple[GenerationOutputSelection, ...]` | — |
| `missing_required_output_ids: tuple[object, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**使用的** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [validate_generation_candidate](generation.md#validate_generation_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336)

## GenerationCandidateCorrelation

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatecorrelation) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatecorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatecorrelation)

**使用场景**　核对候选编曲是否来自预期的任务。

**可以获得什么**　读取候选标识，检查其与原请求及任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationCandidateCorrelation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: str` | — |
| `candidate: GenerationCandidateBinding` | — |
| `job: GenerationJobSnapshot` | — |

**使用的** [correlate_generation_candidate](generation.md#correlate_generation_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2292)

## GenerationCandidateDiagnostic

[EN](../../../../en/sdk/reference/python/generation.md#generationcandidatediagnostic) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#generationcandidatediagnostic)

**使用场景**　向用户显示生成失败或候选问题。

**可以获得什么**　读取通知或候选关联的诊断，与相应任务或候选一起展示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationCandidateDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `severity: str` | — |
| `status: str` | — |
| `output_id: object` | — |
| `requirement_id: object` | — |
| `pointer: str \| None` | — |
| `evidence_index: int \| None` | — |

**使用的** [validate_generation_candidate](generation.md#validate_generation_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1394)

## GenerationCapabilities

[EN](../../../../en/sdk/reference/python/generation.md#generationcapabilities) · [JA](../../../../ja/sdk/reference/python/generation.md#generationcapabilities) · [ES](../../../../es/sdk/reference/python/generation.md#generationcapabilities)

**使用场景**　选择可接收生成请求的服务。

**可以获得什么**　读取服务商声明的功能和支持条件。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationCapabilities
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_request: ByteSequence` | — |
| `original_reply: ByteSequence` | — |
| `coverage: str` | — |
| `capability_ids: tuple[str, ...]` | — |

**使用的** [correlate_generation_offer](generation.md#correlate_generation_offer) · [inspect_generation_capabilities](generation.md#inspect_generation_capabilities)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1650)

## GenerationClientJob

[EN](../../../../en/sdk/reference/python/generation.md#generationclientjob) · [JA](../../../../ja/sdk/reference/python/generation.md#generationclientjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationclientjob)

**使用场景**　从客户端或生成服务跟踪任务。

**可以获得什么**　处理状态和回复时保持请求与任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationClientJob
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `history: GenerationJobHistory` | — |
| `diagnostics: tuple[GenerationDiagnosticNotice, ...]` | — |

**使用的** [inspect_generation_client_job](generation.md#inspect_generation_client_job)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2444)

## GenerationDiagnosticNotice

[EN](../../../../en/sdk/reference/python/generation.md#generationdiagnosticnotice) · [JA](../../../../ja/sdk/reference/python/generation.md#generationdiagnosticnotice) · [ES](../../../../es/sdk/reference/python/generation.md#generationdiagnosticnotice)

**使用场景**　向用户显示生成失败或候选问题。

**可以获得什么**　读取通知或候选关联的诊断，与相应任务或候选一起展示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationDiagnosticNotice
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `job_id: str \| None` | — |
| `request_sha256: str \| None` | — |
| `diagnostics: tuple[GenerationWireDiagnostic, ...]` | — |

**使用的** [inspect_generation_diagnostic](generation.md#inspect_generation_diagnostic)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2392)

## GenerationJobHistory

[EN](../../../../en/sdk/reference/python/generation.md#generationjobhistory) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobhistory) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobhistory)

**使用场景**　追踪生成任务的状态变更。

**可以获得什么**　按记录查看状态转换、中途更新和最终结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationJobHistory
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `current: GenerationJobSnapshot` | — |
| `snapshots: tuple[GenerationJobSnapshot, ...]` | — |
| `candidates: tuple[GenerationCandidateCorrelation, ...]` | — |
| `missing_publication_ids: tuple[str, ...]` | — |

**使用的** [inspect_generation_job_history](generation.md#inspect_generation_job_history)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2325)

## GenerationJobProgress

[EN](../../../../en/sdk/reference/python/generation.md#generationjobprogress) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobprogress) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobprogress)

**使用场景**　在耗时的生成任务中显示进度。

**可以获得什么**　读取任务状态、进度与更新信息以供显示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationJobProgress
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `phase_id: str` | — |
| `completed_units: int` | — |
| `total_units: int` | — |
| `unit: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1447)

## GenerationJobSnapshot

[EN](../../../../en/sdk/reference/python/generation.md#generationjobsnapshot) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobsnapshot) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobsnapshot)

**使用场景**　在耗时的生成任务中显示进度。

**可以获得什么**　读取任务状态、进度与更新信息以供显示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationJobSnapshot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `job_id: str` | — |
| `request_id: str` | — |
| `request_sha256: str` | — |
| `sequence: int` | — |
| `state: str` | — |
| `cancellation_requested: bool` | — |
| `candidate_ids: tuple[str, ...]` | — |
| `progress: GenerationJobProgress \| None` | — |

**使用的** [correlate_generation_candidate](generation.md#correlate_generation_candidate) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_client_job](generation.md#inspect_generation_client_job) · [inspect_generation_job_history](generation.md#inspect_generation_job_history) · [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1455)

## GenerationJobUpdate

[EN](../../../../en/sdk/reference/python/generation.md#generationjobupdate) · [JA](../../../../ja/sdk/reference/python/generation.md#generationjobupdate) · [ES](../../../../es/sdk/reference/python/generation.md#generationjobupdate)

**使用场景**　在耗时的生成任务中显示进度。

**可以获得什么**　读取任务状态、进度与更新信息以供显示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationJobUpdate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**使用的** [inspect_generation_job_state](generation.md#inspect_generation_job_state)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1475)

## GenerationOfferCorrelation

[EN](../../../../en/sdk/reference/python/generation.md#generationoffercorrelation) · [JA](../../../../ja/sdk/reference/python/generation.md#generationoffercorrelation) · [ES](../../../../es/sdk/reference/python/generation.md#generationoffercorrelation)

**使用场景**　检查服务提供的条件是否符合请求。

**可以获得什么**　根据能力匹配结果选择请求接收方。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationOfferCorrelation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `capability_id: object` | — |
| `offer_id: object` | — |
| `status: str` | — |
| `findings: tuple[GenerationOfferFinding, ...]` | — |
| `resource_ids: tuple[str, ...]` | — |

**使用的** [correlate_generation_offer](generation.md#correlate_generation_offer)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1665)

## GenerationProjectArtifactInspection

[EN](../../../../en/sdk/reference/python/generation.md#generationprojectartifactinspection) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/python/generation.md#generationprojectartifactinspection)

**使用场景**　检查生成交换引用的项目资料。

**可以获得什么**　检查传入资料，以便与候选或请求中的引用比对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationProjectArtifactInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `archive_identity: ArtifactIdentity` | — |
| `project: OstfpInspection` | — |

**使用的** [inspect_generation_project_artifact](generation.md#inspect_generation_project_artifact) · [verify_generation_request_member](generation.md#verify_generation_request_member)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39)

## GenerationProviderCandidateResult

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidercandidateresult) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercandidateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercandidateresult)

**使用场景**　将服务返回的生成候选记录到任务。

**可以获得什么**　取得提交结果，并交付关联到请求的候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationProviderCandidateResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `publication: ByteSequence \| None` | — |
| `job_state: ByteSequence \| None` | — |

**使用的** [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2649)

## GenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprovidercheckpoint) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidercheckpoint)

**使用场景**　生成服务中断后恢复受理状态和任务。

**可以获得什么**　保存检查点，重启时恢复服务记录。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationProviderCheckpoint
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `ledger: GenerationSubmissionLedger` | — |
| `jobs: tuple[GenerationProviderJob, ...]` | — |

**使用的** [restore_generation_provider_checkpoint](generation.md#restore_generation_provider_checkpoint)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472)

## GenerationProviderJob

[EN](../../../../en/sdk/reference/python/generation.md#generationproviderjob) · [JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjob)

**使用场景**　从客户端或生成服务跟踪任务。

**可以获得什么**　处理状态和回复时保持请求与任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationProviderJob
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requester: str` | — |
| `request_path: str` | — |
| `submit: GenerationSubmitBinding` | — |
| `history: GenerationJobHistory` | — |

**使用的** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2464)

## GenerationProviderJobStateResult

[EN](../../../../en/sdk/reference/python/generation.md#generationproviderjobstateresult) · [JA](../../../../ja/sdk/reference/python/generation.md#generationproviderjobstateresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationproviderjobstateresult)

**使用场景**　在生成服务中提交进度或结束状态。

**可以获得什么**　取得已提交的状态更新，以供后续查询。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationProviderJobStateResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `job_state: ByteSequence \| None` | — |

**使用的** [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2806)

## GenerationProviderSubmitResult

[EN](../../../../en/sdk/reference/python/generation.md#generationprovidersubmitresult) · [JA](../../../../ja/sdk/reference/python/generation.md#generationprovidersubmitresult) · [ES](../../../../es/sdk/reference/python/generation.md#generationprovidersubmitresult)

**使用场景**　记录生成服务已受理的请求。

**可以获得什么**　取得已提交的受理结果，供之后查询任务。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationProviderSubmitResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `state: str` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |
| `response: ByteSequence \| None` | — |

**使用的** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [respond_generation_provider_job](generation.md#respond_generation_provider_job)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2588)

## GenerationStatusReply

[EN](../../../../en/sdk/reference/python/generation.md#generationstatusreply) · [JA](../../../../ja/sdk/reference/python/generation.md#generationstatusreply) · [ES](../../../../es/sdk/reference/python/generation.md#generationstatusreply)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationStatusReply
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original_request: ByteSequence` | — |
| `reply_binding: str` | — |
| `status: str` | — |
| `current: GenerationJobSnapshot` | — |
| `received: GenerationJobSnapshot` | — |

**使用的** [inspect_generation_status_reply](generation.md#inspect_generation_status_reply)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2254)

## GenerationSubmission

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmission) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmission) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmission)

**使用场景**　检查已提交的生成请求引用了哪些内容。

**可以获得什么**　追踪提交内容及请求标识，发现与其他请求混淆的情况。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationSubmission
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `disposition: str` | — |
| `job: GenerationJobSnapshot \| None` | — |

**使用的** [inspect_generation_submission](generation.md#inspect_generation_submission)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1468)

## GenerationSubmissionDecision

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmissiondecision) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissiondecision) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissiondecision)

**使用场景**　处理重复发送的生成请求。

**可以获得什么**　根据受理历史及判定，将本次提交与先前提交关联起来。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationSubmissionDecision
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `disposition: str` | — |
| `job_id: str \| None` | — |
| `code: str \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1492)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmissionledger) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmissionledger)

**使用场景**　处理重复发送的生成请求。

**可以获得什么**　根据受理历史及判定，将本次提交与先前提交关联起来。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

在一个服务名称空间中授权地批准的提交的本地列表。

~~~python
GenerationSubmissionLedger
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, service_namespace: str) -> None` | — |
| `service_namespace: str (property)` | — |
| `register(self, requester: str, submit: GenerationSubmitBinding, new_job_id: str) -> GenerationSubmissionDecision` | 注册认证客户的生成请求,并确定是否重复接收或新工作。 注册已批准的提交,以便由主机验证的身份。 |
| `expire(self, job_id: str) -> None` | 指定生產工作作為期限結束。 |
| `mark_state_lost(self) -> None` | 收到工作存储状态失去的记录。 |
| `active_job_ids(self) -> tuple[str, ...]` | 在接收簿中列出目前有效的职位ID。 |
| `verify_advances_from(self, previous: 'GenerationSubmissionLedger') -> None` | 从旧的图书馆到现有的图书馆的变化是否与历史相结合。 |
| `verify_retained_job(self, requester: str, submit: GenerationSubmitBinding, job_id: str) -> None` | 保留的工作是否正确地与客户提交内容相连。 |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | 将现有记录作为检查点提取并保存为重新打开。 |
| `@classmethod restore(cls, service_namespace: str, source: bytes \| bytearray, max_bytes: int) -> 'GenerationSubmissionLedger'` | 在指定名称空间中阅读保存的检查点,然后重新启动跟踪。 |

**使用的** [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1498) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## GenerationSubmitBinding

[EN](../../../../en/sdk/reference/python/generation.md#generationsubmitbinding) · [JA](../../../../ja/sdk/reference/python/generation.md#generationsubmitbinding) · [ES](../../../../es/sdk/reference/python/generation.md#generationsubmitbinding)

**使用场景**　检查已提交的生成请求引用了哪些内容。

**可以获得什么**　追踪提交内容及请求标识，发现与其他请求混淆的情况。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
GenerationSubmitBinding
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `request_bytes: ByteSequence` | — |
| `request_identity: ArtifactIdentity` | — |
| `project: GenerationProjectArtifactInspection` | — |
| `base_context: OstfpInspection` | — |
| `active_context_status: str` | — |
| `scope_anchors: tuple[GenerationScopeAnchor, ...]` | — |
| `resource_bindings: tuple[GenerationResourceBinding, ...]` | — |

**使用的** [commit_generation_provider_submit](generation.md#commit_generation_provider_submit) · [correlate_generation_offer](generation.md#correlate_generation_offer) · [create_generation_exchange_ai_adapter](generation.md#create_generation_exchange_ai_adapter) · [inspect_generation_cancellation_reply](generation.md#inspect_generation_cancellation_reply) · [inspect_generation_candidate_binding](generation.md#inspect_generation_candidate_binding)

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95)

## HarmonyCandidate

[EN](../../../../en/sdk/reference/python/generation.md#harmonycandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonycandidate) · [ES](../../../../es/sdk/reference/python/generation.md#harmonycandidate)

**使用场景**　修改乐曲前审核和弦。

**可以获得什么**　获得与明确基础乐曲和请求对应的候选和弦。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
HarmonyCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `request_id: str` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: tuple[HarmonyGeneratedChord, ...]` | — |

**使用的** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L79)

## HarmonyCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#harmonycoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonycoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#harmonycoreoutput)

**使用场景**　检查生成前后的乐曲。

**可以获得什么**　获得原始字节、添加和声后的字节、检查结果及候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
HarmonyCoreOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: HarmonyCandidate` | — |

**使用的** [materialize_harmony_candidate](generation.md#materialize_harmony_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L87)

## HarmonyGeneratedChord

[EN](../../../../en/sdk/reference/python/generation.md#harmonygeneratedchord) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonygeneratedchord) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygeneratedchord)

**使用场景**　显示和弦名称与保存位置。

**可以获得什么**　读取 Core 格式的 ID、开始位置、时长、根音和音程。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
HarmonyGeneratedChord
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `label: str` | — |
| `root: tuple[str, int]` | — |
| `intervals: tuple[int, ...]` | — |
| `as_dict(self) -> dict[str, object]` | 将工作识别信息转换为与其他材料相匹配的词典。 使用既有 JSON 字段名返回 Core 和弦。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L64)

## HarmonyGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#harmonygenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonygenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygenerationcontext)

**使用场景**　让 Provider 核对请求的调性、拍号、小节位置和终止式。

**可以获得什么**　提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
HarmonyGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `key: str` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `ticks_per_bar: int` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |
| `meter: Literal['3/4', '4/4', '6/8'] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L41)

## HarmonyGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#harmonygenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonygenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#harmonygenerationrequest)

**使用场景**　指定调性、起点、保护区间和终止方式。

**可以获得什么**　请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
HarmonyGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `start_tick: int` | — |
| `key: str` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |
| `ending: Literal['tonic', 'dominant', 'plagal'] \| None` | — |
| `mode: Literal['major', 'minor', 'harmonic-minor'] \| None` | — |
| `seed: int \| None` | — |

**使用的** [generate_harmony](generation.md#generate_harmony) · [materialize_harmony_candidate](generation.md#materialize_harmony_candidate) · [materialize_ostfp_harmony_candidate](archive.md#materialize_ostfp_harmony_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L30)

## HarmonyProvider

[EN](../../../../en/sdk/reference/python/generation.md#harmonyprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonyprovider) · [ES](../../../../es/sdk/reference/python/generation.md#harmonyprovider)

**使用场景**　在同一生成流程使用规则引擎或外部 Provider。

**可以获得什么**　可替换从通用输入返回四个级数的函数。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
HarmonyProvider = Callable[[HarmonyGenerationContext], HarmonyProviderResult]
~~~

**使用的** [generate_harmony](generation.md#generate_harmony)

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L60) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#harmonyproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#harmonyproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#harmonyproviderresult)

**使用场景**　标识引擎和候选和弦级数。

**可以获得什么**　传入引擎 ID、版本和按小节排列的四个级数。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
HarmonyProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `degrees: tuple[int, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L54)

## initialize_draft_adoption

[EN](../../../../en/sdk/reference/python/generation.md#initialize_draft_adoption) · [JA](../../../../ja/sdk/reference/python/generation.md#initialize_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#initialize_draft_adoption)

**使用场景**　从初始状态开始跟踪生成候选的采纳过程。

**可以获得什么**　为采纳起点创建检查点，并可在之后读取已存状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
initialize_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, project: bytes | bytearray, limits: OstfpLimits, max_bytes: int)
~~~

**调用方式** `initialize_draft_adoption(storage, namespace, project, limits, max_bytes)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1258)

## inspect_candidate_generation_input

[EN](../../../../en/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_candidate_generation_input) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_candidate_generation_input)

**使用场景**　确定生成任务输入前，核对文档与歌曲。

**可以获得什么**　检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查活跃的候选人世代背景,并点击所审查的准确包。

~~~python
inspect_candidate_generation_input(source: bytes | bytearray, limits: OstfpLimits, context_id: str, expected_archive: ArtifactIdentity | None=None) -> CandidateGenerationInput
~~~

**调用方式** `inspect_candidate_generation_input(source, limits, context_id, expected_archive)`

**返回值** `CandidateGenerationInput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) · [操作约定](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspect_draft_candidate_render_dependencies

[EN](../../../../en/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_draft_candidate_render_dependencies)

**使用场景**　采纳生成的渲染前检查其依赖哪些素材和文档。

**可以获得什么**　列出候选所引用的依赖，据此确定验证输入。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

检查员拯救了Render依赖于一个提议的分数,而没有包装一个候选人。

~~~python
inspect_draft_candidate_render_dependencies(source: bytes | bytearray, limits: OstfpLimits, proposed_score: bytes | bytearray) -> DraftCandidateRenderDependencies
~~~

**调用方式** `inspect_draft_candidate_render_dependencies(source, limits, proposed_score)`

**返回值** `DraftCandidateRenderDependencies`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## inspect_edition_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#inspect_edition_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_edition_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_edition_generation_context)

**使用场景**　确定生成任务输入前，核对文档与歌曲。

**可以获得什么**　检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

查看完整版《世代》文档所宣布的无历史音乐截图。

~~~python
inspect_edition_generation_context(project: OstfpInspection, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**调用方式** `inspect_edition_generation_context(project, snapshot_limits)`

**返回值** `BaselineActiveGenerationContextValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) · [操作约定](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspect_generation_cancellation_reply

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_cancellation_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_cancellation_reply)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

与取消认证相连,而无需预测终端结果。

~~~python
inspect_generation_cancellation_reply(cancel_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationCancellationReply
~~~

**调用方式** `inspect_generation_cancellation_reply(cancel_request, reply, max_message_bytes, submit, previous)`

**返回值** `GenerationCancellationReply`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2220) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L129)

## inspect_generation_candidate_binding

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_candidate_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_candidate_binding)

**使用场景**　核对候选编曲是否来自预期的任务。

**可以获得什么**　读取候选标识，检查其与原请求及任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

与候选人通知相关联,并解决其存储的背景资源。

~~~python
inspect_generation_candidate_binding(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str, project_source: bytes | bytearray, limits: OstfpLimits) -> GenerationCandidateBinding
~~~

**调用方式** `inspect_generation_candidate_binding(message, max_message_bytes, submit, expected_job_id, project_source, limits)`

**返回值** `GenerationCandidateBinding`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1338) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L46)

## inspect_generation_capabilities

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_capabilities) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_capabilities) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_capabilities)

**使用场景**　选择可接收生成请求的服务。

**可以获得什么**　读取服务商声明的功能和支持条件。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

阅读一个明确的发现交换,并保持其准确的请求和答案。

~~~python
inspect_generation_capabilities(request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int) -> GenerationCapabilities
~~~

**调用方式** `inspect_generation_capabilities(request, reply, max_message_bytes)`

**返回值** `GenerationCapabilities`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1707) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L41)

## inspect_generation_client_job

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_client_job) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_client_job) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_client_job)

**使用场景**　从客户端或生成服务跟踪任务。

**可以获得什么**　处理状态和回复时保持请求与任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将本地提供的工作证据合并,而不使用诊断作为国家过渡。

~~~python
inspect_generation_client_job(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...], diagnostic_messages: tuple[bytes | bytearray, ...], max_diagnostic_bytes: int) -> GenerationClientJob
~~~

**调用方式** `inspect_generation_client_job(submit, snapshots, publications, diagnostic_messages, max_diagnostic_bytes)`

**返回值** `GenerationClientJob`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2449) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L54)

## inspect_generation_diagnostic

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_diagnostic) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_diagnostic)

**使用场景**　向用户显示生成失败或候选问题。

**可以获得什么**　读取通知或候选关联的诊断，与相应任务或候选一起展示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

阅读一个电线诊断,并将发送者实际提供的每个身份连接。

~~~python
inspect_generation_diagnostic(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, expected_job_id: str | None=None, expected_reply_to: str | None=None) -> GenerationDiagnosticNotice
~~~

**调用方式** `inspect_generation_diagnostic(message, max_message_bytes, submit, expected_job_id, expected_reply_to)`

**返回值** `GenerationDiagnosticNotice`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2401) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_job_history

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_job_history) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_history) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_history)

**使用场景**　追踪生成任务的状态变更。

**可以获得什么**　按记录查看状态转换、中途更新和最终结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

验证可用的历史,而不合成缺失的序列。

~~~python
inspect_generation_job_history(submit: GenerationSubmitBinding, snapshots: tuple[GenerationJobSnapshot, ...], publications: tuple[GenerationCandidateBinding, ...]=()) -> GenerationJobHistory
~~~

**调用方式** `inspect_generation_job_history(submit, snapshots, publications)`

**返回值** `GenerationJobHistory`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2332) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L140)

## inspect_generation_job_state

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_job_state) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_job_state) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_job_state)

**使用场景**　在耗时的生成任务中显示进度。

**可以获得什么**　读取任务状态、进度与更新信息以供显示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

保持最高的职位状态,并区分钢材交付与重演。

~~~python
inspect_generation_job_state(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationJobUpdate
~~~

**调用方式** `inspect_generation_job_state(message, max_message_bytes, submit, previous)`

**返回值** `GenerationJobUpdate`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L52)

## inspect_generation_project_artifact

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_project_artifact) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_project_artifact)

**使用场景**　检查生成交换引用的项目资料。

**可以获得什么**　检查传入资料，以便与候选或请求中的引用比对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

从提交或候选人出版物检查项目Artifact描述器。

~~~python
inspect_generation_project_artifact(descriptor: object, source: bytes | bytearray, limits: OstfpLimits) -> GenerationProjectArtifactInspection
~~~

**调用方式** `inspect_generation_project_artifact(descriptor, source, limits)`

**返回值** `GenerationProjectArtifactInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspect_generation_status_reply

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_status_reply) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_status_reply) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_status_reply)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将查询答案与其实际请求和保留的完整截图相关联。

~~~python
inspect_generation_status_reply(status_request: bytes | bytearray, reply: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding, previous: GenerationJobSnapshot) -> GenerationStatusReply
~~~

**调用方式** `inspect_generation_status_reply(status_request, reply, max_message_bytes, submit, previous)`

**返回值** `GenerationStatusReply`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2262) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L116)

## inspect_generation_submission

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_submission) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submission) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submission)

**使用场景**　检查已提交的生成请求引用了哪些内容。

**可以获得什么**　追踪提交内容及请求标识，发现与其他请求混淆的情况。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

与准确的提交相连,重新播放或拒绝提交。

~~~python
inspect_generation_submission(message: bytes | bytearray, max_message_bytes: int, submit: GenerationSubmitBinding) -> GenerationSubmission
~~~

**调用方式** `inspect_generation_submission(message, max_message_bytes, submit)`

**返回值** `GenerationSubmission`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2128) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L35)

## inspect_generation_submit_binding

[EN](../../../../en/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [JA](../../../../ja/sdk/reference/python/generation.md#inspect_generation_submit_binding) · [ES](../../../../es/sdk/reference/python/generation.md#inspect_generation_submit_binding)

**使用场景**　检查已提交的生成请求引用了哪些内容。

**可以获得什么**　追踪提交内容及请求标识，发现与其他请求混淆的情况。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

查看冷冻提交比特和独立获得的请求项目。

~~~python
inspect_generation_submit_binding(message: bytes | bytearray, max_message_bytes: int, max_request_bytes: int, project_source: bytes | bytearray, limits: OstfpLimits, request_path: str) -> GenerationSubmitBinding
~~~

**调用方式** `inspect_generation_submit_binding(message, max_message_bytes, max_request_bytes, project_source, limits, request_path)`

**返回值** `GenerationSubmitBinding`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L37)

## materialize_bass_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_bass_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_bass_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_bass_candidate)

**使用场景**　核对贝斯候选并创建独立 Core。

**可以获得什么**　核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

核对候选，并返回已向指定片段插入音符的独立 Core。

~~~python
materialize_bass_candidate(source: bytes, request: BassGenerationRequest, candidate: BassCandidate, max_byte_length: int) -> BassCoreOutput
~~~

**调用方式** `materialize_bass_candidate(source, request, candidate, max_byte_length)`

**返回值** `BassCoreOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L126) · [操作约定](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-bass.py#L22)

## materialize_harmony_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_harmony_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_harmony_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_harmony_candidate)

**使用场景**　对照基础乐曲核验候选，创建供审核的 Core。

**可以获得什么**　验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

核验经授权的候选，返回供审核的独立 Core。

~~~python
materialize_harmony_candidate(source: bytes, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, max_byte_length: int) -> HarmonyCoreOutput
~~~

**调用方式** `materialize_harmony_candidate(source, request, candidate, max_byte_length)`

**返回值** `HarmonyCoreOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_music_generation.py#L251) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L87)

## materialize_melody_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_melody_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_melody_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_melody_candidate)

**使用场景**　我想验证旋律候选并生成可审查的 Core。

**可以获得什么**　核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

重新核对候选，返回只插入选定范围音符的独立 Core。

~~~python
materialize_melody_candidate(source: bytes, request: MelodyGenerationRequest, candidate: MelodyCandidate, max_byte_length: int) -> MelodyCoreOutput
~~~

**调用方式** `materialize_melody_candidate(source, request, candidate, max_byte_length)`

**返回值** `MelodyCoreOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L291) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.py#L37)

## materialize_phrase_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_phrase_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_phrase_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_phrase_candidate)

**使用场景**　在一次编辑中将三个已审阅声部应用到 Score。

**可以获得什么**　基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

基于原始 Core 验证三个候选，然后返回一个合并后的 Core。

~~~python
materialize_phrase_candidate(source: bytes, request: PhraseGenerationRequest, candidate: PhraseCandidate, max_byte_length: int) -> PhraseCoreOutput
~~~

**调用方式** `materialize_phrase_candidate(source, request, candidate, max_byte_length)`

**返回值** `PhraseCoreOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L89) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.py#L116)

## materialize_rhythm_candidate

[EN](../../../../en/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#materialize_rhythm_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#materialize_rhythm_candidate)

**使用场景**　核对节奏候选并应用于选定片段。

**可以获得什么**　核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

核对节奏候选，并返回已编辑选定片段的独立 Core。

~~~python
materialize_rhythm_candidate(source: bytes, request: RhythmGenerationRequest, candidate: RhythmCandidate, max_byte_length: int) -> RhythmCoreOutput
~~~

**调用方式** `materialize_rhythm_candidate(source, request, candidate, max_byte_length)`

**返回值** `RhythmCoreOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L183) · [操作约定](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-rhythm.py#L22)

## MelodyCandidate

[EN](../../../../en/sdk/reference/python/generation.md#melodycandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#melodycandidate) · [ES](../../../../es/sdk/reference/python/generation.md#melodycandidate)

**使用场景**　我想在应用旋律之前查看音符位置与音高。

**可以获得什么**　查看采用片段内 Tick 和 MIDI 音高的音符候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `request_id: str` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: tuple[MelodyGeneratedNote, ...]` | — |

**使用的** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L71)

## MelodyCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#melodycoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#melodycoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#melodycoreoutput)

**使用场景**　我想同时查看生成结果和原 Core。

**可以获得什么**　获得输入、更新后的 Core、检查结果与已验证的候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyCoreOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: MelodyCandidate` | — |

**使用的** [materialize_melody_candidate](generation.md#materialize_melody_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L79)

## MelodyGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#melodygeneratednote) · [JA](../../../../ja/sdk/reference/python/generation.md#melodygeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#melodygeneratednote)

**使用场景**　我想在应用旋律之前查看音符位置与音高。

**可以获得什么**　查看采用片段内 Tick 和 MIDI 音高的音符候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyGeneratedNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `pitch: int` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | 将工作识别信息转换为与其他材料相匹配的词典。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L56)

## MelodyGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#melodygenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#melodygenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#melodygenerationcontext)

**使用场景**　我想让生成器读取源身份和允许的音高。

**可以获得什么**　获得位置、三个允许的音高、PPQ 和源 Core 身份。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `chord_pitches: tuple[int, ...]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |
| `beat_ticks: int \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L32)

## MelodyGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#melodygenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#melodygenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#melodygenerationrequest)

**使用场景**　我想指定旋律的片段、位置和音区。

**可以获得什么**　传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `root_pitch: int` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**使用的** [generate_melody](generation.md#generate_melody) · [materialize_melody_candidate](generation.md#materialize_melody_candidate) · [materialize_ostfp_melody_candidate](archive.md#materialize_ostfp_melody_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L21)

## MelodyProvider

[EN](../../../../en/sdk/reference/python/generation.md#melodyprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#melodyprovider) · [ES](../../../../es/sdk/reference/python/generation.md#melodyprovider)

**使用场景**　我想让自定义生成器选择小节中的四个音符。

**可以获得什么**　返回四个允许的音高索引和生成器身份。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyProvider = Callable[[MelodyGenerationContext], MelodyProviderResult]
~~~

**使用的** [generate_melody](generation.md#generate_melody)

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L52)

## MelodyProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#melodyproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#melodyproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#melodyproviderresult)

**使用场景**　我想让自定义生成器选择小节中的四个音符。

**可以获得什么**　返回四个允许的音高索引和生成器身份。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
MelodyProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `pitch_indices: tuple[int, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L46)

## MusicalSnapshotProjection

[EN](../../../../en/sdk/reference/python/generation.md#musicalsnapshotprojection) · [JA](../../../../ja/sdk/reference/python/generation.md#musicalsnapshotprojection) · [ES](../../../../es/sdk/reference/python/generation.md#musicalsnapshotprojection)

**使用场景**　把当前制作状态中的音乐数据交给 AI。

**可以获得什么**　取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
MusicalSnapshotProjection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `snapshot: OstfpInspection` | — |
| `omitted_member_paths: tuple[str, ...]` | — |

**使用的** [project_ostfp_musical_snapshot](generation.md#project_ostfp_musical_snapshot)

[声明](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11)

## PhraseCandidate

[EN](../../../../en/sdk/reference/python/generation.md#phrasecandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#phrasecandidate) · [ES](../../../../es/sdk/reference/python/generation.md#phrasecandidate)

**使用场景**　应用前比较三个候选。

**可以获得什么**　查看原始 Core 标识和各声部候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
PhraseCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `request_id: str` | — |
| `base_identity: ArtifactIdentity` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**使用的** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L33)

## PhraseCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#phrasecoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#phrasecoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#phrasecoreoutput)

**使用场景**　检查原始数据和合并编辑后的 Core。

**可以获得什么**　获取待保存的 Core、原始输入、检查结果和已核对的乐句。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
PhraseCoreOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: PhraseCandidate` | — |

**使用的** [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L42)

## PhraseGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#phrasegenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#phrasegenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#phrasegenerationrequest)

**使用场景**　为同一小节选择三个生成目标。

**可以获得什么**　合并不同轨道上的旋律、贝斯与节奏请求。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
PhraseGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**使用的** [generate_phrase](generation.md#generate_phrase) · [materialize_ostfp_phrase_candidate](archive.md#materialize_ostfp_phrase_candidate) · [materialize_phrase_candidate](generation.md#materialize_phrase_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L18)

## PhraseProviders

[EN](../../../../en/sdk/reference/python/generation.md#phraseproviders) · [JA](../../../../ja/sdk/reference/python/generation.md#phraseproviders) · [ES](../../../../es/sdk/reference/python/generation.md#phraseproviders)

**使用场景**　仅替换一个声部的生成器。

**可以获得什么**　只为所选声部提供 Provider，其他声部使用内置生成器。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
PhraseProviders
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `melody: MelodyProvider \| None` | — |
| `bass: BassProvider \| None` | — |
| `rhythm: RhythmProvider \| None` | — |

**使用的** [generate_phrase](generation.md#generate_phrase)

[声明](../../../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L26)

## project_ostfp_musical_snapshot

[EN](../../../../en/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [JA](../../../../ja/sdk/reference/python/generation.md#project_ostfp_musical_snapshot) · [ES](../../../../es/sdk/reference/python/generation.md#project_ostfp_musical_snapshot)

**使用场景**　把当前制作状态中的音乐数据交给 AI。

**可以获得什么**　取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

保持得分,并支持活跃的音乐所有者,包括历史也使用的资产。

~~~python
project_ostfp_musical_snapshot(source: bytes | bytearray, limits: OstfpLimits) -> MusicalSnapshotProjection
~~~

**调用方式** `project_ostfp_musical_snapshot(source, limits)`

**返回值** `MusicalSnapshotProjection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4129)

## read_draft_adoption

[EN](../../../../en/sdk/reference/python/generation.md#read_draft_adoption) · [JA](../../../../ja/sdk/reference/python/generation.md#read_draft_adoption) · [ES](../../../../es/sdk/reference/python/generation.md#read_draft_adoption)

**使用场景**　从初始状态开始跟踪生成候选的采纳过程。

**可以获得什么**　为采纳起点创建检查点，并可在之后读取已存状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~python
read_draft_adoption(storage: EfficientCheckpointStorage, namespace: str, max_bytes: int) -> DraftAdoptionCheckpoint | None
~~~

**调用方式** `read_draft_adoption(storage, namespace, max_bytes)`

**返回值** `DraftAdoptionCheckpoint | None`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft_adoption_replay.py#L28)

## read_generation_provider_submission

[EN](../../../../en/sdk/reference/python/generation.md#read_generation_provider_submission) · [JA](../../../../ja/sdk/reference/python/generation.md#read_generation_provider_submission) · [ES](../../../../es/sdk/reference/python/generation.md#read_generation_provider_submission)

**使用场景**　恢复提供方已接受生成请求后丢失的回复。

**可以获得什么**　读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

恢复已认证请求者保留的 Submission，无须创建新任务。

~~~python
read_generation_provider_submission(storage: EfficientCheckpointStorage, storage_key: str, service_namespace: str, requester: str, original_submit: bytes | bytearray, response_message_id: str, max_bytes: int, max_message_bytes: int, limits: OstfpLimits, *, authorize: Callable[[], bool] | None=None) -> ByteSequence | None
~~~

**调用方式** `read_generation_provider_submission(storage, storage_key, service_namespace, requester, original_submit, response_message_id, max_bytes, max_message_bytes, limits, authorize=authorize)`

**返回值** `ByteSequence | None`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2861) · [操作约定](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L79)

## respond_generation_provider_job

[EN](../../../../en/sdk/reference/python/generation.md#respond_generation_provider_job) · [JA](../../../../ja/sdk/reference/python/generation.md#respond_generation_provider_job) · [ES](../../../../es/sdk/reference/python/generation.md#respond_generation_provider_job)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

回复工作控制请求,使用验证主机的请求范围。

~~~python
respond_generation_provider_job(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str, service_namespace: str, requester: str, message: bytes | bytearray, response_message_id: str, allow_cancel: bool, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderSubmitResult
~~~

**调用方式** `respond_generation_provider_job(storage, storage_key, expected_revision, service_namespace, requester, message, response_message_id, allow_cancel, max_bytes, max_message_bytes, limits)`

**返回值** `GenerationProviderSubmitResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2723) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L63)

## restore_generation_provider_checkpoint

[EN](../../../../en/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#restore_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#restore_generation_provider_checkpoint)

**使用场景**　生成服务中断后恢复受理状态和任务。

**可以获得什么**　保存检查点，重启时恢复服务记录。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

恢复并在联合供应商检查点恢复原始邮件和档案。

~~~python
restore_generation_provider_checkpoint(service_namespace: str, source: bytes | bytearray, max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> GenerationProviderCheckpoint
~~~

**调用方式** `restore_generation_provider_checkpoint(service_namespace, source, max_bytes, max_message_bytes, limits)`

**返回值** `GenerationProviderCheckpoint`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2483) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L150)

## RhythmCandidate

[EN](../../../../en/sdk/reference/python/generation.md#rhythmcandidate) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmcandidate) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmcandidate)

**使用场景**　应用前预览鼓点位置和音色槽位。

**可以获得什么**　查看候选音符的起点、时长和 Sound Slot ID。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `request_id: str` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: tuple[RhythmGeneratedNote, ...]` | — |

**使用的** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L76)

## RhythmCoreOutput

[EN](../../../../en/sdk/reference/python/generation.md#rhythmcoreoutput) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmcoreoutput) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmcoreoutput)

**使用场景**　查看鼓点变更前后与候选核对结果。

**可以获得什么**　获取原始输入、修改后的 Core、检查结果和已核对候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmCoreOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |
| `candidate: RhythmCandidate` | — |

**使用的** [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L84)

## RhythmGeneratedNote

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgeneratednote) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmgeneratednote) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgeneratednote)

**使用场景**　应用前预览鼓点位置和音色槽位。

**可以获得什么**　查看候选音符的起点、时长和 Sound Slot ID。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmGeneratedNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `start: int` | — |
| `duration: int` | — |
| `sound_slot_id: str` | — |
| `velocity: int \| None` | — |
| `as_dict(self) -> dict[str, object]` | 将工作识别信息转换为与其他材料相匹配的词典。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L61)

## RhythmGenerationContext

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgenerationcontext) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmgenerationcontext) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgenerationcontext)

**使用场景**　向外部 Provider 提供节奏选区和音色槽位。

**可以获得什么**　传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `base_identity: ArtifactIdentity` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `clip_start_tick: int` | — |
| `ppq: int` | — |
| `kit_id: str` | — |
| `slot_ids: tuple[str, str, str]` | — |
| `beats_per_bar: int \| None` | — |
| `meter: Literal['6/8'] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L30)

## RhythmGenerationRequest

[EN](../../../../en/sdk/reference/python/generation.md#rhythmgenerationrequest) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmgenerationrequest) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmgenerationrequest)

**使用场景**　选择鼓点片段、小节、鼓组与槽位。

**可以获得什么**　传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `track_id: str` | — |
| `clip_id: str` | — |
| `start_tick: int` | — |
| `kit_id: str` | — |
| `kick_slot_id: str` | — |
| `snare_slot_id: str` | — |
| `hat_slot_id: str` | — |
| `velocity: int \| None` | — |
| `protected_ranges: tuple[tuple[int, int], ...]` | — |

**使用的** [generate_rhythm](generation.md#generate_rhythm) · [materialize_rhythm_candidate](generation.md#materialize_rhythm_candidate)

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L16)

## RhythmHit

[EN](../../../../en/sdk/reference/python/generation.md#rhythmhit) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmhit) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmhit)

**使用场景**　使用另一个生成器选择鼓组击打位置。

**可以获得什么**　为每次击打返回八分音符位置和槽位索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

选择一个八分音符位置与三个角色中的槽位索引。

~~~python
RhythmHit
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `step: int` | — |
| `slot_index: int` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L44)

## RhythmProvider

[EN](../../../../en/sdk/reference/python/generation.md#rhythmprovider) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmprovider) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmprovider)

**使用场景**　使用另一个生成器选择鼓组击打位置。

**可以获得什么**　为每次击打返回八分音符位置和槽位索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmProvider = Callable[[RhythmGenerationContext], RhythmProviderResult]
~~~

**使用的** [generate_rhythm](generation.md#generate_rhythm)

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L57)

## RhythmProviderResult

[EN](../../../../en/sdk/reference/python/generation.md#rhythmproviderresult) · [JA](../../../../ja/sdk/reference/python/generation.md#rhythmproviderresult) · [ES](../../../../es/sdk/reference/python/generation.md#rhythmproviderresult)

**使用场景**　使用另一个生成器选择鼓组击打位置。

**可以获得什么**　为每次击打返回八分音符位置和槽位索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~python
RhythmProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engine_id: str` | — |
| `engine_version: str` | — |
| `hits: tuple[RhythmHit, ...]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L51)

## save_generation_provider_checkpoint

[EN](../../../../en/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [JA](../../../../ja/sdk/reference/python/generation.md#save_generation_provider_checkpoint) · [ES](../../../../es/sdk/reference/python/generation.md#save_generation_provider_checkpoint)

**使用场景**　生成服务中断后恢复受理状态和任务。

**可以获得什么**　保存检查点，重启时恢复服务记录。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

验证和原子发布一个完整的供应商检查点。

~~~python
save_generation_provider_checkpoint(storage: EfficientCheckpointStorage, storage_key: str, expected_revision: str | None, ledger: GenerationSubmissionLedger, jobs: tuple[GenerationProviderJob, ...], max_bytes: int, max_message_bytes: int, limits: OstfpLimits) -> EfficientCheckpointWrite
~~~

**调用方式** `save_generation_provider_checkpoint(storage, storage_key, expected_revision, ledger, jobs, max_bytes, max_message_bytes, limits)`

**返回值** `EfficientCheckpointWrite`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2531) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation_ai.py#L154)

## validate_baseline_active_generation_context

[EN](../../../../en/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [JA](../../../../ja/sdk/reference/python/generation.md#validate_baseline_active_generation_context) · [ES](../../../../es/sdk/reference/python/generation.md#validate_baseline_active_generation_context)

**使用场景**　核对项目中保存的生成 Context 是否仍对应当前歌曲。

**可以获得什么**　查看有效 Context 的核对结果及问题位置。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

验证所选择的活跃背景,而不需要交换请求。

~~~python
validate_baseline_active_generation_context(source: bytes | bytearray, limits: OstfpLimits, snapshot_limits: OstfpLimits) -> BaselineActiveGenerationContextValidation
~~~

**调用方式** `validate_baseline_active_generation_context(source, limits, snapshot_limits)`

**返回值** `BaselineActiveGenerationContextValidation`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L961)

## validate_generation_candidate

[EN](../../../../en/sdk/reference/python/generation.md#validate_generation_candidate) · [JA](../../../../ja/sdk/reference/python/generation.md#validate_generation_candidate) · [ES](../../../../es/sdk/reference/python/generation.md#validate_generation_candidate)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

报告本地诊断,同时保留候选人及其原始证据。

~~~python
validate_generation_candidate(binding: GenerationCandidateBinding) -> tuple[GenerationCandidateDiagnostic, ...]
~~~

**调用方式** `validate_generation_candidate(binding)`

**返回值** `tuple[GenerationCandidateDiagnostic, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1404) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_generation_exchange.py#L50)

## verify_draft_candidate_render_replacement

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_candidate_render_replacement)

**使用场景**　采纳渲染替换提案前检查其影响。

**可以获得什么**　核对受支持的依赖和包差异，已保存的音频也是检查对象。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

检查独立交付的替代承包,而不接受一个笔记单独的候选人。

~~~python
verify_draft_candidate_render_replacement(source: bytes | bytearray, source_limits: OstfpLimits, candidate: bytes | bytearray, candidate_limits: OstfpLimits, proposed_score: bytes | bytearray, previous_render_id: str, replacement_render_id: str) -> DraftCandidateRenderReplacementVerification
~~~

**调用方式** `verify_draft_candidate_render_replacement(source, source_limits, candidate, candidate_limits, proposed_score, previous_render_id, replacement_render_id)`

**返回值** `DraftCandidateRenderReplacementVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_draft_generation_note_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_note_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_note_scope)

**使用场景**　采纳局部编曲前核对改动是否限于允许范围。

**可以获得什么**　检查音符范围或包差异，以判断是否采纳候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查分数仅在准确结果验证后注意差异。

~~~python
verify_draft_generation_note_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**调用方式** `verify_draft_generation_note_scope(base, output, limits, request, outcome, max_document_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## verify_draft_generation_outcome

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_outcome) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_outcome)

**使用场景**　记录生成请求返回了哪个候选结果。

**可以获得什么**　创建 Outcome，或将其与传入的请求及候选资料核对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查获得的结果,没有申请或接受候选人。

~~~python
verify_draft_generation_outcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> DraftGenerationOutcomeVerification
~~~

**调用方式** `verify_draft_generation_outcome(base, output, limits, request, outcome, max_document_bytes)`

**返回值** `DraftGenerationOutcomeVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1522)

## verify_draft_generation_package_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_package_scope)

**使用场景**　采纳局部编曲前核对改动是否限于允许范围。

**可以获得什么**　检查音符范围或包差异，以判断是否采纳候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查一个有限的包装德尔塔,包括准确的依赖性消化更新。

~~~python
verify_draft_generation_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int) -> dict[str, object]
~~~

**调用方式** `verify_draft_generation_package_scope(base, output, limits, request, outcome, max_document_bytes)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1545)

## verify_draft_generation_request

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_generation_request) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_generation_request) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_generation_request)

**使用场景**　为一首歌创建生成请求，并在接收端核对来源。

**可以获得什么**　可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查与供应的背景和ZIP的外部发电请求。

~~~python
verify_draft_generation_request(source: bytes | bytearray, limits: OstfpLimits, context: bytes | bytearray, request: bytes | bytearray, max_document_bytes: int) -> DraftGenerationRequestVerification
~~~

**调用方式** `verify_draft_generation_request(source, limits, context, request, max_document_bytes)`

**返回值** `DraftGenerationRequestVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L1247)

## verify_draft_render_replacement_package_scope

[EN](../../../../en/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope) · [ES](../../../../es/sdk/reference/python/generation.md#verify_draft_render_replacement_package_scope)

**使用场景**　采纳渲染替换提案前检查其影响。

**可以获得什么**　核对受支持的依赖和包差异，已保存的音频也是检查对象。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

检查一个单个替代 Render 包 Delta 和准确的链接生成结果。

~~~python
verify_draft_render_replacement_package_scope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: bytes | bytearray, outcome: bytes | bytearray, max_document_bytes: int, previous_render_id: str, replacement_render_id: str) -> dict[str, object]
~~~

**调用方式** `verify_draft_render_replacement_package_scope(base, output, limits, request, outcome, max_document_bytes, previous_render_id, replacement_render_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## verify_generation_request_member

[EN](../../../../en/sdk/reference/python/generation.md#verify_generation_request_member) · [JA](../../../../ja/sdk/reference/python/generation.md#verify_generation_request_member) · [ES](../../../../es/sdk/reference/python/generation.md#verify_generation_request_member)

**使用场景**　核对另行收到的生成请求与包中所存的请求是否相同。

**可以获得什么**　按明确指定的成员路径比对 Request 字节。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

在呼叫者选择的包成员路径上进行准确的请求比特。

~~~python
verify_generation_request_member(artifact: GenerationProjectArtifactInspection, path: str, request_sha256: object, request_byte_length: object) -> ByteSequence
~~~

**调用方式** `verify_generation_request_member(artifact, path, request_sha256, request_byte_length)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
