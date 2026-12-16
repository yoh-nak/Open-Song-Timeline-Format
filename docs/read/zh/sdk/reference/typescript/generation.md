<a id="typescript--track-generation-inputs-candidates-and-adoption"></a>
# TypeScript · 跟踪生成输入、候选与采用

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/generation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/generation.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/generation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](generation.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/generation.md)



跟踪生成输入、候选与采用

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [adoptDraftDspFallbackReplacement](#adoptdraftdspfallbackreplacement) | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 |
| [adoptDraftGenerationCandidate](#adoptdraftgenerationcandidate) | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 |
| [adoptDraftRenderReplacementCandidate](#adoptdraftrenderreplacementcandidate) | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 |
| [AiConnectionManager](#aiconnectionmanager) | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 |
| [attachBaselineGenerationContext](#attachbaselinegenerationcontext) | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 |
| [authorBaselineGenerationContext](#authorbaselinegenerationcontext) | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 |
| [authorDraftGenerationCandidate](#authordraftgenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [authorDraftGenerationOutcome](#authordraftgenerationoutcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [authorDraftGenerationRequest](#authordraftgenerationrequest) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [BassCandidate](#basscandidate) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassGeneratedNote](#bassgeneratednote) | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 |
| [BassGenerationContext](#bassgenerationcontext) | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 |
| [BassGenerationRequest](#bassgenerationrequest) | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 |
| [BassProvider](#bassprovider) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [BassProviderResult](#bassproviderresult) | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 |
| [commitGenerationProviderCandidate](#commitgenerationprovidercandidate) | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 |
| [commitGenerationProviderJobState](#commitgenerationproviderjobstate) | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 |
| [commitGenerationProviderSubmit](#commitgenerationprovidersubmit) | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 |
| [compareCandidateFrameDurationLimit](#comparecandidateframedurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compareCandidateSourceDurationLimit](#comparecandidatesourcedurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [compareDraftVisitDurationLimit](#comparedraftvisitdurationlimit) | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 |
| [correlateGenerationCandidate](#correlategenerationcandidate) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [correlateGenerationOffer](#correlategenerationoffer) | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 |
| [createGenerationExchangeAiAdapter](#creategenerationexchangeaiadapter) | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 |
| [DraftCandidateReportReissueError](#draftcandidatereportreissueerror) | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 |
| [DraftGenerationArtifacts](#draftgenerationartifacts) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [DraftGenerationInput](#draftgenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [generateBass](#generatebass) | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 |
| [generateHarmony](#generateharmony) | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 |
| [generateMelody](#generatemelody) | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 |
| [generatePhrase](#generatephrase) | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 |
| [generateRhythm](#generaterhythm) | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 |
| [GenerationCandidateDiagnostic](#generationcandidatediagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [GenerationProjectArtifactInspection](#generationprojectartifactinspection) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [GenerationProviderJob](#generationproviderjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [GenerationSubmissionLedger](#generationsubmissionledger) | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 |
| [HarmonyCandidate](#harmonycandidate) | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 |
| [HarmonyGeneratedChord](#harmonygeneratedchord) | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 |
| [HarmonyGenerationContext](#harmonygenerationcontext) | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 |
| [HarmonyGenerationRequest](#harmonygenerationrequest) | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 |
| [HarmonyProvider](#harmonyprovider) | 在同一生成流程使用规则引擎或外部 Provider | 可替换从通用输入返回四个级数的函数。 |
| [HarmonyProviderResult](#harmonyproviderresult) | 标识引擎和候选和弦级数 | 传入引擎 ID、版本和按小节排列的四个级数。 |
| [initializeDraftAdoption](#initializedraftadoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [inspectCandidateGenerationInput](#inspectcandidategenerationinput) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspectDraftCandidateRenderDependencies](#inspectdraftcandidaterenderdependencies) | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 |
| [inspectEditionGenerationContext](#inspecteditiongenerationcontext) | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 |
| [inspectGenerationCancellationReply](#inspectgenerationcancellationreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspectGenerationCandidateBinding](#inspectgenerationcandidatebinding) | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 |
| [inspectGenerationCapabilities](#inspectgenerationcapabilities) | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 |
| [inspectGenerationClientJob](#inspectgenerationclientjob) | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 |
| [inspectGenerationDiagnostic](#inspectgenerationdiagnostic) | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 |
| [inspectGenerationJobHistory](#inspectgenerationjobhistory) | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 |
| [inspectGenerationJobState](#inspectgenerationjobstate) | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 |
| [inspectGenerationProjectArtifact](#inspectgenerationprojectartifact) | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 |
| [inspectGenerationStatusReply](#inspectgenerationstatusreply) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [inspectGenerationSubmission](#inspectgenerationsubmission) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [inspectGenerationSubmitBinding](#inspectgenerationsubmitbinding) | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 |
| [materializeBassCandidate](#materializebasscandidate) | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 |
| [materializeHarmonyCandidate](#materializeharmonycandidate) | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 |
| [materializeMelodyCandidate](#materializemelodycandidate) | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 |
| [materializePhraseCandidate](#materializephrasecandidate) | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 |
| [materializeRhythmCandidate](#materializerhythmcandidate) | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 |
| [MelodyCandidate](#melodycandidate) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyGeneratedNote](#melodygeneratednote) | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 |
| [MelodyGenerationContext](#melodygenerationcontext) | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 |
| [MelodyGenerationRequest](#melodygenerationrequest) | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 |
| [MelodyProvider](#melodyprovider) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [MelodyProviderResult](#melodyproviderresult) | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 |
| [PhraseCandidate](#phrasecandidate) | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 |
| [PhraseGenerationRequest](#phrasegenerationrequest) | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 |
| [PhraseProviders](#phraseproviders) | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 |
| [projectOstfpMusicalSnapshot](#projectostfpmusicalsnapshot) | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 |
| [readDraftAdoption](#readdraftadoption) | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 |
| [readGenerationProviderSubmission](#readgenerationprovidersubmission) | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 |
| [respondGenerationProviderJob](#respondgenerationproviderjob) | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 |
| [restoreGenerationProviderCheckpoint](#restoregenerationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [RhythmCandidate](#rhythmcandidate) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmGeneratedNote](#rhythmgeneratednote) | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 |
| [RhythmGenerationContext](#rhythmgenerationcontext) | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 |
| [RhythmGenerationRequest](#rhythmgenerationrequest) | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 |
| [RhythmHit](#rhythmhit) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProvider](#rhythmprovider) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [RhythmProviderResult](#rhythmproviderresult) | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 |
| [saveGenerationProviderCheckpoint](#savegenerationprovidercheckpoint) | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 |
| [validateBaselineActiveGenerationContext](#validatebaselineactivegenerationcontext) | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 |
| [validateGenerationCandidate](#validategenerationcandidate) | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 |
| [verifyDraftCandidateRenderReplacement](#verifydraftcandidaterenderreplacement) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyDraftGenerationNoteScope](#verifydraftgenerationnotescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verifyDraftGenerationOutcome](#verifydraftgenerationoutcome) | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 |
| [verifyDraftGenerationPackageScope](#verifydraftgenerationpackagescope) | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 |
| [verifyDraftGenerationRequest](#verifydraftgenerationrequest) | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 |
| [verifyDraftRenderReplacementPackageScope](#verifydraftrenderreplacementpackagescope) | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 |
| [verifyGenerationRequestMember](#verifygenerationrequestmember) | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 |

## adoptDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftdspfallbackreplacement)

**使用场景**　采纳使用 DSP 替代渲染的生成候选。

**可以获得什么**　核对备用素材及其绑定，再继续受支持的采纳操作。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

原子采用验证的移动 DSP 落后替代,并记录其收件。

~~~typescript
adoptDraftDspFallbackReplacement(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**调用方式** `await adoptDraftDspFallbackReplacement(storage, namespace, maxBytes, adoptionId, source, expected, candidate, limits, alternativeId)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/native-adoption.ts#L91) · [操作约定](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)

## adoptDraftGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftgenerationcandidate)

**使用场景**　将已检查的生成候选采纳到项目中。

**可以获得什么**　核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~typescript
adoptDraftGenerationCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**调用方式** `await adoptDraftGenerationCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/native-adoption.ts#L60) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft-adoption.mjs#L52)

## adoptDraftRenderReplacementCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#adoptdraftrenderreplacementcandidate)

**使用场景**　将旧渲染替换为已核实的候选。

**可以获得什么**　取得受支持渲染替换的采纳状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

明确的采用与确认单轮替代的包。

~~~typescript
adoptDraftRenderReplacementCandidate(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, adoptionId: string, base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>
~~~

**调用方式** `await adoptDraftRenderReplacementCandidate(storage, namespace, maxBytes, adoptionId, base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "adopted"; receipt: AdoptionReceipt; replayed: true; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/native-adoption.ts#L75) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L1127)

## AiConnectionManager

[EN](../../../../en/sdk/reference/typescript/generation.md#aiconnectionmanager) · [JA](../../../../ja/sdk/reference/typescript/generation.md#aiconnectionmanager) · [ES](../../../../es/sdk/reference/typescript/generation.md#aiconnectionmanager)

**使用场景**　在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。

**可以获得什么**　校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

在受信任的应用中管理 AI 适配器的连接。网络与凭据由集成方处理。

~~~typescript
AiConnectionManager
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `connect(grant: Grant, transport: Transport): string` | 登记已授权的提供方与范围，并取得绑定调用方的连接 ID。 注册已授权、已协商的许可及已绑定到提供方的适配器。 |
| `disconnect(clientId: string, connectionId: string): void` | 立即撤销授权。提供方上的任务可能继续运行。 |
| `submit(clientId: string, connectionId: string, request: ApprovedRequest, recordAttempt?: (attempt: Attempt) => Promise<boolean>): Promise<Job>` | 发送获准的数据并检查返回任务的状态。 发送应用已批准披露的不可变字节。 |
| `resume(clientId: string, connectionId: string, request: ApprovedRequest, retained: Attempt): Promise<Job>` | 使用新授权的连接只读查询提供方，恢复已记录的请求。 |
| `status(clientId: string, connectionId: string, requestId: string): Promise<Job>` | 查询同一请求与提供方任务，无须启动新的生成。 用同一客户端、连接路径和范围的有效授权查询已有任务。 |
| `cancel(clientId: string, connectionId: string, requestId: string): Promise<Job>` | 请求提供方取消，并确认是否已收到取消结果。 请求取消。只有提供方返回 cancelled 才表示取消已确认。 |

[声明](../../../../../../sdk/typescript/src/ai-connection.ts#L33) · [操作约定](../../API_REFERENCE.md#manage-a-shared-ai-connection)

## attachBaselineGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#attachbaselinegenerationcontext)

**使用场景**　将已创建的 5.4 生成 Context 随项目交付。

**可以获得什么**　得到包含指定 Context 的包，供其他应用重新读取。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

连接一个新创作的背景和一个独立的ZIP截图到一个 5.4 父母。

~~~typescript
attachBaselineGenerationContext(parentSource: Uint8Array, parentLimits: OstfpLimits, snapshotSource: Uint8Array, snapshotLimits: OstfpLimits, input: BaselineGenerationContextInput & { readonly documentPath: string; readonly snapshotPath: string; readonly assetId: string }): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>
~~~

**调用方式** `await attachBaselineGenerationContext(parentSource, parentLimits, snapshotSource, snapshotLimits, input)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshotIdentity: Readonly<ArtifactIdentity>; inspection: OpenedOstfp<...>; }>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L287) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3661)

## authorBaselineGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#authorbaselinegenerationcontext)

**使用场景**　向 5.4 生成服务明确本次输入的歌曲。

**可以获得什么**　创建绑定到指定歌曲快照的 Context 文档。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

创作新鲜的独特的生成音乐背景为一个封闭的 5.4 音乐截图。

~~~typescript
authorBaselineGenerationContext(source: Uint8Array, limits: OstfpLimits, input: BaselineGenerationContextInput): Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>
~~~

**调用方式** `await authorBaselineGenerationContext(source, limits, input)`

**返回值** `Promise<Readonly<{ output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; snapshot: ByteSequence; snapshotIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L259) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3641)

## authorDraftGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationcandidate)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

包装一个提议的分数,并在返回候选人之前检查其笔记范围。

~~~typescript
authorDraftGenerationCandidate(base: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, proposedScore: Uint8Array, input: { contextId: string; outcomeId: string; maxDocumentBytes: number; evidenceIds?: Partial<Record<PackageEvidenceRole, string>>; archiveExpressionReports?: readonly string[] }): Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>
~~~

**调用方式** `await authorDraftGenerationCandidate(base, limits, request, proposedScore, input)`

**返回值** `Promise<Readonly<{ candidate: ByteSequence; context: ByteSequence; outcome: ByteSequence; verification: Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<...>[]; ... 4 more ...; candidateIdentity: Readonly<...>; }>; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L520) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../examples/sdk/generation_from_history.mjs#L48)

## authorDraftGenerationOutcome

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationoutcome) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationoutcome)

**使用场景**　记录生成请求返回了哪个候选结果。

**可以获得什么**　创建 Outcome，或将其与传入的请求及候选资料核对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将验证的请求与一个单独的输出项目和背景联系起来。

~~~typescript
authorDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, maxDocumentBytes: number, id: string): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>
~~~

**调用方式** `await authorDraftGenerationOutcome(base, output, limits, request, maxDocumentBytes, id)`

**返回值** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L114) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft-adoption.mjs#L42)

## authorDraftGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#authordraftgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#authordraftgenerationrequest)

**使用场景**　为一首歌创建生成请求，并在接收端核对来源。

**可以获得什么**　可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将一个单一的轨道和点数点间隔连接到准确的背景比特。

~~~typescript
authorDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, maxDocumentBytes: number, input: DraftGenerationInput): Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>
~~~

**调用方式** `await authorDraftGenerationRequest(source, limits, context, maxDocumentBytes, input)`

**返回值** `Promise<Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L54) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft-adoption.mjs#L40)

## BassCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#basscandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#basscandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#basscandidate)

**使用场景**　应用候选前预览贝斯的时间和音高。

**可以获得什么**　查看片段内起点和时长 Tick 以及 MIDI 音高。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
BassCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requestId: string` | — |
| `context: BassGenerationContext` | — |
| `provider: BassProviderResult` | — |
| `notes: readonly BassGeneratedNote[]` | — |

**使用的** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L35)

## BassGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgeneratednote) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassgeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgeneratednote)

**使用场景**　应用候选前预览贝斯的时间和音高。

**可以获得什么**　查看片段内起点和时长 Tick 以及 MIDI 音高。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

起点和时长以片段内 Tick 表示的音符。

~~~typescript
type BassGeneratedNote = MelodyGeneratedNote
~~~

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L8)

## BassGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgenerationcontext)

**使用场景**　向外部 Provider 提供允许的贝斯音高。

**可以获得什么**　读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
BassGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `bassPitches: readonly [number, number]` | 指定根音音区内的根音和所写五度音。 |
| `beatsPerBar?: 2 \| 3` | 6/8 拍有两个附点四分音符拍，3/4 拍有三个四分音符拍。省略时使用四个四分音符拍。 |
| `meter?: "6/8"` | — |
| `beatTicks?: number` | 在 6/8 拍下，用 Source Tick 表示附点四分音符的时值。其他情况使用 ppq。 |

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L10)

## BassGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#bassgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassgenerationrequest)

**使用场景**　指定贝斯插入位置与根音。

**可以获得什么**　指定已有轨道、空片段、小节起点和 MIDI 根音。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type BassGenerationRequest = MelodyGenerationRequest
~~~

**使用的** [generateBass](generation.md#generatebass) · [materializeBassCandidate](generation.md#materializebasscandidate)

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L7)

## BassProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#bassprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassprovider)

**使用场景**　由外部生成器选择三个贝斯音符。

**可以获得什么**　标识生成器，并为每个位置返回根音或五度音索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type BassProvider = (context: BassGenerationContext) => BassProviderResult | Promise<BassProviderResult>
~~~

**使用的** [generateBass](generation.md#generatebass)

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L33)

## BassProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#bassproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#bassproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#bassproviderresult)

**使用场景**　由外部生成器选择三个贝斯音符。

**可以获得什么**　标识生成器，并为每个位置返回根音或五度音索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
BassProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | 每个音符槽对应 bassPitches 中的一个索引。固定 3/4 和 6/8 拍的小节使用两个槽。 |

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L26)

## commitGenerationProviderCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationprovidercandidate)

**使用场景**　将服务返回的生成候选记录到任务。

**可以获得什么**　取得提交结果，并交付关联到请求的候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

委托一个经过验证的候选人和其下一个正在运行的就业状态作为一个审查。

~~~typescript
commitGenerationProviderCandidate(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, publication: Uint8Array, resultProject: Uint8Array, stateMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>
~~~

**调用方式** `await commitGenerationProviderCandidate(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, publication, resultProject, stateMessageId, maxBytes, maxMessageBytes, limits)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "replayed"; revision: string; publication: ByteSequence; jobState: ByteSequence; }> | Readonly<...> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2249) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L240)

## commitGenerationProviderJobState

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationproviderjobstate)

**使用场景**　在生成服务中提交进度或结束状态。

**可以获得什么**　取得已提交的状态更新，以供后续查询。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

提供可靠的工人更新。出版和取消旗帜使用其专门的操作。

~~~typescript
commitGenerationProviderJobState(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, jobId: string, message: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>
~~~

**调用方式** `await commitGenerationProviderJobState(storage, storageKey, expectedRevision, serviceNamespace, requester, jobId, message, maxBytes, maxMessageBytes, limits)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; jobState: ByteSequence; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2356) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L266)

## commitGenerationProviderSubmit

[EN](../../../../en/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit) · [ES](../../../../es/sdk/reference/typescript/generation.md#commitgenerationprovidersubmit)

**使用场景**　记录生成服务已受理的请求。

**可以获得什么**　取得已提交的受理结果，供之后查询任务。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

提交批准的提交,在提交其接受或重复回复之前。

~~~typescript
commitGenerationProviderSubmit(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, serviceNamespace: string, requester: string, submit: InspectedSubmit, requestPath: string, proposedJobId: string, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>
~~~

**调用方式** `await commitGenerationProviderSubmit(storage, storageKey, expectedRevision, serviceNamespace, requester, submit, requestPath, proposedJobId, responseMessageId, maxBytes, maxMessageBytes, limits)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "rejected"; response: ByteSequence; }> | Readonly<{ ...; }>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2197) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L132)

## compareCandidateFrameDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparecandidateframedurationlimit)

**使用场景**　检查一段演奏是否符合生成请求的时长限制。

**可以获得什么**　可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将连接的 PCM 源的框架时钟中的范围与字面报价限制进行比较。

~~~typescript
compareCandidateFrameDurationLimit(archive: Uint8Array, limits: OstfpLimits, offer: Uint8Array, maxDocumentBytes: number, selection: { assetId: string; startFrame: number; frameCount: number }): Promise<"within-limit" | "incompatible">
~~~

**调用方式** `await compareCandidateFrameDurationLimit(archive, limits, offer, maxDocumentBytes, selection)`

**返回值** `Promise<"within-limit" | "incompatible">`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1461) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L153)

## compareCandidateSourceDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparecandidatesourcedurationlimit)

**使用场景**　检查一段演奏是否符合生成请求的时长限制。

**可以获得什么**　可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

比较一个候选人得分的源点范围与字面十数报价限制。

~~~typescript
compareCandidateSourceDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**调用方式** `compareCandidateSourceDurationLimit(score, offer, maxDocumentBytes, selection)`

**返回值** `"within-limit" | "incompatible"`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1436) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L80)

## compareDraftVisitDurationLimit

[EN](../../../../en/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit) · [ES](../../../../es/sdk/reference/typescript/generation.md#comparedraftvisitdurationlimit)

**使用场景**　检查一段演奏是否符合生成请求的时长限制。

**可以获得什么**　可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

比较一个草案的最终访问范围与一个报价的字面十数期限。

~~~typescript
compareDraftVisitDurationLimit(score: Uint8Array, offer: Uint8Array, maxDocumentBytes: number, selection: { performancePlanId: string; visitId: string; startTick: number; durationTicks: number }): "within-limit" | "incompatible"
~~~

**调用方式** `compareDraftVisitDurationLimit(score, offer, maxDocumentBytes, selection)`

**返回值** `"within-limit" | "incompatible"`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1477) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L82)

## correlateGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#correlategenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#correlategenerationcandidate)

**使用场景**　核对候选编曲是否来自预期的任务。

**可以获得什么**　读取候选标识，检查其与原请求及任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

反对保留的工作,而不发明失踪的照片。

~~~typescript
correlateGenerationCandidate(candidate: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>, job: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>, prior?: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...
~~~

**调用方式** `correlateGenerationCandidate(candidate, job, prior)`

**返回值** `Readonly<{ status: "awaiting-job-state"; candidate: Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; ... 7 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequired: bo...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1952) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L42)

## correlateGenerationOffer

[EN](../../../../en/sdk/reference/typescript/generation.md#correlategenerationoffer) · [JA](../../../../ja/sdk/reference/typescript/generation.md#correlategenerationoffer) · [ES](../../../../es/sdk/reference/typescript/generation.md#correlategenerationoffer)

**使用场景**　检查服务提供的条件是否符合请求。

**可以获得什么**　根据能力匹配结果选择请求接收方。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

确认精确选择的能力,并提供一个对发现证据的报价。

~~~typescript
correlateGenerationOffer(discovery: ReturnType<typeof inspectGenerationCapabilities>, submit: InspectedSubmit): Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>
~~~

**调用方式** `correlateGenerationOffer(discovery, submit)`

**返回值** `Readonly<{ status: string; findings: readonly Readonly<{ pointer: string; required: boolean; status: "incompatible" | "unconfirmed"; }>[]; resourceIds: readonly string[]; capabilityId: unknown; offerId: unknown; }>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1333) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L33)

## createGenerationExchangeAiAdapter

[EN](../../../../en/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [JA](../../../../ja/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter) · [ES](../../../../es/sdk/reference/typescript/generation.md#creategenerationexchangeaiadapter)

**使用场景**　通过共用的 AI 连接发送已批准的 Generation Exchange 请求。

**可以获得什么**　创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

将已授权且固定的 Generation Exchange 1.1 Submit 绑定到 AI 连接适配器。

~~~typescript
createGenerationExchangeAiAdapter(binding: Binding, scopeId: string, maxMessageBytes: number, exchange: (message: ByteSequence) => Promise<ByteSequence>, nextMessageId: () => string, recoverSubmission?: (original: ByteSequence) => Promise<ByteSequence | undefined>): Transport
~~~

**调用方式** `createGenerationExchangeAiAdapter(binding, scopeId, maxMessageBytes, exchange, nextMessageId, recoverSubmission)`

**返回值** `Transport`

[声明](../../../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) · [操作约定](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L142)

## DraftCandidateReportReissueError

[EN](../../../../en/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [JA](../../../../ja/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftcandidatereportreissueerror)

**使用场景**　查明为何无法为替换后的候选重新签发报告。

**可以获得什么**　调用方可区分阻碍重新签发的错误。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
DraftCandidateReportReissueError
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `documentPath: string` | — |
| `fields: readonly string[]` | — |
| `constructor(documentPath: string, fields: readonly string[]): DraftCandidateReportReissueError` | — |

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L507) · [操作约定](../../API_REFERENCE.md#ostfp-interchange原本の抽出)

## DraftGenerationArtifacts

[EN](../../../../en/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [JA](../../../../ja/sdk/reference/typescript/generation.md#draftgenerationartifacts) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftgenerationartifacts)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
DraftGenerationArtifacts
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: Uint8Array` | — |
| `context: Uint8Array` | — |

**使用的** [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [authorDraftGenerationCandidate](generation.md#authordraftgenerationcandidate) · [authorDraftGenerationOutcome](generation.md#authordraftgenerationoutcome) · [verifyDraftGenerationNoteScope](generation.md#verifydraftgenerationnotescope)

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L109)

## DraftGenerationInput

[EN](../../../../en/sdk/reference/typescript/generation.md#draftgenerationinput) · [JA](../../../../ja/sdk/reference/typescript/generation.md#draftgenerationinput) · [ES](../../../../es/sdk/reference/typescript/generation.md#draftgenerationinput)

**使用场景**　确定生成任务输入前，核对文档与歌曲。

**可以获得什么**　检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
DraftGenerationInput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `startTick: number` | — |
| `durationTicks: number` | — |
| `instruction: string` | — |

**使用的** [authorDraftGenerationRequest](generation.md#authordraftgenerationrequest) · [authorMigratedGenerationRequest](migrate.md#authormigratedgenerationrequest)

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L11)

## generateBass

[EN](../../../../en/sdk/reference/typescript/generation.md#generatebass) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generatebass) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatebass)

**使用场景**　在所选片段中提议一小节贝斯。

**可以获得什么**　根据指定根音与和弦五度音获得一个二分音符和两个四分音符。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

为一个3/4、4/4 或 6/8 拍的空 Bass Clip 提议由根音和五度音组成的型。

~~~typescript
generateBass(source: Uint8Array, request: BassGenerationRequest, maxByteLength: number, provider?: BassProvider): Promise<BassCandidate>
~~~

**调用方式** `await generateBass(source, request, maxByteLength, provider)`

**返回值** `Promise<BassCandidate>`

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L79) · [操作约定](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-bass.mjs#L18)

## generateHarmony

[EN](../../../../en/sdk/reference/typescript/generation.md#generateharmony) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generateharmony) · [ES](../../../../es/sdk/reference/typescript/generation.md#generateharmony)

**使用场景**　离线为四个空小节提出和弦进行。

**可以获得什么**　在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

从独立 Core 出发，用内置配方或注入的 Provider 提出四个和弦。

~~~typescript
generateHarmony(source: Uint8Array, request: HarmonyGenerationRequest, maxByteLength: number, provider?: HarmonyProvider): Promise<HarmonyCandidate>
~~~

**调用方式** `await generateHarmony(source, request, maxByteLength, provider)`

**返回值** `Promise<HarmonyCandidate>`

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L238) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L114)

## generateMelody

[EN](../../../../en/sdk/reference/typescript/generation.md#generatemelody) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generatemelody) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatemelody)

**使用场景**　我想在已有空片段中生成一小节旋律候选。

**可以获得什么**　按所选和弦与音区返回四个四分音符候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

为一个现有的3/4、4/4 或 6/8 拍的空旋律 Clip 的每拍提议一个 Note。

~~~typescript
generateMelody(source: Uint8Array, request: MelodyGenerationRequest, maxByteLength: number, provider?: MelodyProvider): Promise<MelodyCandidate>
~~~

**调用方式** `await generateMelody(source, request, maxByteLength, provider)`

**返回值** `Promise<MelodyCandidate>`

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L250) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.mjs#L20)

## generatePhrase

[EN](../../../../en/sdk/reference/typescript/generation.md#generatephrase) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generatephrase) · [ES](../../../../es/sdk/reference/typescript/generation.md#generatephrase)

**使用场景**　在同一小节中提议三个声部。

**可以获得什么**　获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

在同一现有小节中生成旋律、贝斯和节奏候选。

~~~typescript
generatePhrase(source: Uint8Array, request: PhraseGenerationRequest, maxByteLength: number, providers?: PhraseProviders): Promise<PhraseCandidate>
~~~

**调用方式** `await generatePhrase(source, request, maxByteLength, providers)`

**返回值** `Promise<PhraseCandidate>`

[声明](../../../../../../sdk/typescript/src/phrase-generation.ts#L62) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L158)

## generateRhythm

[EN](../../../../en/sdk/reference/typescript/generation.md#generaterhythm) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generaterhythm) · [ES](../../../../es/sdk/reference/typescript/generation.md#generaterhythm)

**使用场景**　用选定鼓组生成一小节节奏。

**可以获得什么**　指定底鼓、军鼓和镲片槽位并获得候选音符。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

使用鼓组内明确指定的三个槽位提议一小节节奏。

~~~typescript
generateRhythm(source: Uint8Array, request: RhythmGenerationRequest, maxByteLength: number, provider?: RhythmProvider): Promise<RhythmCandidate>
~~~

**调用方式** `await generateRhythm(source, request, maxByteLength, provider)`

**返回值** `Promise<RhythmCandidate>`

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L134) · [操作约定](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-rhythm.mjs#L22)

## GenerationCandidateDiagnostic

[EN](../../../../en/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationcandidatediagnostic) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationcandidatediagnostic)

**使用场景**　向用户显示生成失败或候选问题。

**可以获得什么**　读取通知或候选关联的诊断，与相应任务或候选一起展示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
GenerationCandidateDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: "missing-required-output" \| "context-projection" \| "resource-binding" \| "output-selection" \| "output-coverage" \| "audio-dependency" \| "score-dependency"` | — |
| `severity: "error" \| "warning"` | — |
| `status: string` | — |
| `outputId?: unknown` | — |
| `requirementId?: unknown` | — |
| `pointer?: string` | — |
| `evidenceIndex?: number` | — |

**使用的** [validateGenerationCandidate](generation.md#validategenerationcandidate)

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1097)

## GenerationProjectArtifactInspection

[EN](../../../../en/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationprojectartifactinspection) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationprojectartifactinspection)

**使用场景**　检查生成交换引用的项目资料。

**可以获得什么**　检查传入资料，以便与候选或请求中的引用比对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
GenerationProjectArtifactInspection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `archiveIdentity: Readonly<ArtifactIdentity>` | — |
| `project: OstfpInspection` | — |

**使用的** [inspectGenerationProjectArtifact](generation.md#inspectgenerationprojectartifact) · [inspectGenerationSubmitBinding](generation.md#inspectgenerationsubmitbinding) · [verifyGenerationRequestMember](generation.md#verifygenerationrequestmember)

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L23)

## GenerationProviderJob

[EN](../../../../en/sdk/reference/typescript/generation.md#generationproviderjob) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationproviderjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationproviderjob)

**使用场景**　从客户端或生成服务跟踪任务。

**可以获得什么**　处理状态和回复时保持请求与任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
GenerationProviderJob
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requester: string` | — |
| `requestPath: string` | — |
| `submit: InspectedSubmit` | — |
| `history: GenerationHistory` | — |

**使用的** [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2083)

## GenerationSubmissionLedger

[EN](../../../../en/sdk/reference/typescript/generation.md#generationsubmissionledger) · [JA](../../../../ja/sdk/reference/typescript/generation.md#generationsubmissionledger) · [ES](../../../../es/sdk/reference/typescript/generation.md#generationsubmissionledger)

**使用场景**　处理重复发送的生成请求。

**可以获得什么**　根据受理历史及判定，将本次提交与先前提交关联起来。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

在一个可持续的服务名称空间中获得权威批准的提交。

~~~typescript
GenerationSubmissionLedger
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(readonly serviceNamespace: string): GenerationSubmissionLedger` | — |
| `register(requester: string, submit: InspectedSubmit, newJobId: string): Readonly<{ disposition: "rejected"; code: "SERVICE_STATE_LOST"; }> \| Readonly<{ disposition: "rejected"; code: "IDEMPOTENCY_CONFLICT"; }> \| Readonly<{ disposition: "rejected"; code: "REQUEST_ID_CONFLICT"; }> \| Readonly<...> \| Readonly<...> \| Readonly<...>` | 注册认证客户的生成请求,并确定是否重复接收或新工作。 登记已批准的提交。申请人身份由认证主机提供。 |
| `expire(jobId: string): void` | 指定生產工作作為期限結束。 |
| `markStateLost(): void` | 收到工作存储状态失去的记录。 |
| `activeJobIds(): readonly string[]` | 在接收簿中列出目前有效的职位ID。 |
| `verifyAdvancesFrom(previous: GenerationSubmissionLedger): void` | 从旧的图书馆到现有的图书馆的变化是否与历史相结合。 |
| `verifyRetainedJob(requester: string, submit: InspectedSubmit, jobId: string): void` | 保留的工作是否正确地与客户提交内容相连。 |
| `checkpoint(maxBytes: number): ByteSequence` | 将现有记录作为检查点提取并保存为重新打开。 |
| `static restore(serviceNamespace: string, source: Uint8Array, maxBytes: number): GenerationSubmissionLedger` | 在指定名称空间中阅读保存的检查点,然后重新启动跟踪。 |

**使用的** [restoreGenerationProviderCheckpoint](generation.md#restoregenerationprovidercheckpoint) · [saveGenerationProviderCheckpoint](generation.md#savegenerationprovidercheckpoint)

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1121) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## HarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonycandidate)

**使用场景**　修改乐曲前审核和弦。

**可以获得什么**　获得与明确基础乐曲和请求对应的候选和弦。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
HarmonyCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requestId: string` | — |
| `context: HarmonyGenerationContext` | — |
| `provider: HarmonyProviderResult` | — |
| `chords: readonly HarmonyGeneratedChord[]` | — |

**使用的** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L56)

## HarmonyGeneratedChord

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygeneratedchord) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygeneratedchord)

**使用场景**　显示和弦名称与保存位置。

**可以获得什么**　读取 Core 格式的 ID、开始位置、时长、根音和音程。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
HarmonyGeneratedChord
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `label: string` | — |
| `root: Pitch` | — |
| `intervals: readonly number[]` | — |

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L47)

## HarmonyGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygenerationcontext)

**使用场景**　让 Provider 核对请求的调性、拍号、小节位置和终止式。

**可以获得什么**　提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
HarmonyGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `key: string` | — |
| `ppq: number` | — |
| `startTick: number` | — |
| `ticksPerBar: number` | — |
| `meter?: "3/4" \| "4/4" \| "6/8"` | 所选四个小节的拍号。较早版本的候选可以省略此字段。 |
| `mode?: HarmonyGenerationRequest["mode"]` | — |
| `ending?: HarmonyGenerationRequest["ending"]` | — |
| `seed?: number` | — |

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L25)

## HarmonyGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonygenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonygenerationrequest)

**使用场景**　指定调性、起点、保护区间和终止方式。

**可以获得什么**　请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
HarmonyGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `key: string` | 明确拼写的主音，例如 "C"、"F#" 或 "Db"。 |
| `mode?: "major" \| "minor" \| "harmonic-minor"` | 默认为大调。自然小调使用 "minor"，升高第七级使用 "harmonic-minor"。 |
| `protectedRanges?: readonly Range[]` | — |
| `ending?: "tonic" \| "dominant" \| "plagal"` | 可选终止方式。tonic 结束于主和弦，dominant 结束于第五级和弦，plagal 要求从下属和弦进行到主和弦。 |
| `seed?: number` | 可选的 32 位无符号种子，用于确定性地选择配方。 |

**使用的** [generateHarmony](generation.md#generateharmony) · [materializeHarmonyCandidate](generation.md#materializeharmonycandidate) · [materializeOstfpHarmonyCandidate](archive.md#materializeostfpharmonycandidate)

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L11)

## HarmonyProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonyprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonyprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonyprovider)

**使用场景**　在同一生成流程使用规则引擎或外部 Provider。

**可以获得什么**　可替换从通用输入返回四个级数的函数。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
type HarmonyProvider = (context: HarmonyGenerationContext) => HarmonyProviderResult | Promise<HarmonyProviderResult>
~~~

**使用的** [generateHarmony](generation.md#generateharmony)

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L45) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline)

## HarmonyProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#harmonyproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#harmonyproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#harmonyproviderresult)

**使用场景**　标识引擎和候选和弦级数。

**可以获得什么**　传入引擎 ID、版本和按小节排列的四个级数。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
HarmonyProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `degrees: readonly number[]` | 按小节排列的四个调内三和弦级数。 |

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L38)

## initializeDraftAdoption

[EN](../../../../en/sdk/reference/typescript/generation.md#initializedraftadoption) · [JA](../../../../ja/sdk/reference/typescript/generation.md#initializedraftadoption) · [ES](../../../../es/sdk/reference/typescript/generation.md#initializedraftadoption)

**使用场景**　从初始状态开始跟踪生成候选的采纳过程。

**可以获得什么**　为采纳起点创建检查点，并可在之后读取已存状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
initializeDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, project: Uint8Array, limits: OstfpLimits, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**调用方式** `await initializeDraftAdoption(storage, namespace, project, limits, maxBytes)`

**返回值** `Promise<EfficientCheckpointWrite>`

[声明](../../../../../../sdk/typescript/src/native-adoption.ts#L54) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft-adoption.mjs#L50)

## inspectCandidateGenerationInput

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectcandidategenerationinput) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectcandidategenerationinput)

**使用场景**　确定生成任务输入前，核对文档与歌曲。

**可以获得什么**　检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查活跃的候选人世代背景,并点击所审查的准确包。

~~~typescript
inspectCandidateGenerationInput(source: Uint8Array, limits: OstfpLimits, contextId: string, expectedArchive?: ArtifactIdentity): Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>
~~~

**调用方式** `await inspectCandidateGenerationInput(source, limits, contextId, expectedArchive)`

**返回值** `Promise<Readonly<{ scope: "candidate-generation-input"; project: OstfpWithExternalAssets<"6.0.0">; contextId: string; contextPath: string; context: ByteSequence; archiveIdentity: Readonly<...>; contextIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L27) · [操作约定](../../API_REFERENCE.md#inspect-an-active-generation-input)

## inspectDraftCandidateRenderDependencies

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectdraftcandidaterenderdependencies)

**使用场景**　采纳生成的渲染前检查其依赖哪些素材和文档。

**可以获得什么**　列出候选所引用的依赖，据此确定验证输入。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

检查员拯救了Render依赖于一个提议的分数,而没有包装一个候选人。

~~~typescript
inspectDraftCandidateRenderDependencies(source: Uint8Array, limits: OstfpLimits, proposedScore: Uint8Array): Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>
~~~

**调用方式** `await inspectDraftCandidateRenderDependencies(source, limits, proposedScore)`

**返回值** `Promise<Readonly<{ scope: "draft-candidate-render-dependencies"; original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; originalScoreIdentity: Readonly<...>; candidateScoreIdentity: Readonly<...>; dependencies: readonly CandidateRenderDependency[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L358) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3313)

## inspectEditionGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspecteditiongenerationcontext)

**使用场景**　确定生成任务输入前，核对文档与歌曲。

**可以获得什么**　检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

查看完整版《世代》文档所宣布的无历史音乐截图。

~~~typescript
inspectEditionGenerationContext(project: OstfpInspection<"6.0.0">, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**调用方式** `await inspectEditionGenerationContext(project, snapshotLimits)`

**返回值** `Promise<Readonly<{ scope: "edition-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "edition-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L343) · [操作约定](../../API_REFERENCE.md#inspect-the-active-generation-snapshot)

## inspectGenerationCancellationReply

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcancellationreply)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

与取消认证相连,而无需预测终端结果。

~~~typescript
inspectGenerationCancellationReply(cancelRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: ReturnType<typeof jobSnapshot>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**调用方式** `inspectGenerationCancellationReply(cancelRequest, reply, maxMessageBytes, submit, previous)`

**返回值** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1800) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L106)

## inspectGenerationCandidateBinding

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcandidatebinding)

**使用场景**　核对候选编曲是否来自预期的任务。

**可以获得什么**　读取候选标识，检查其与原请求及任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

与候选人通知相关联,并解决其存储的背景资源。

~~~typescript
inspectGenerationCandidateBinding(message: Uint8Array, maxMessageBytes: number, submit: Awaited<ReturnType<typeof inspectGenerationSubmitBinding>>, expectedJobId: string, projectSource: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...
~~~

**调用方式** `await inspectGenerationCandidateBinding(message, maxMessageBytes, submit, expectedJobId, projectSource, limits)`

**返回值** `Promise<Readonly<{ outputSelections: readonly Readonly<{ coverageStatus: "corroborated" | "unverified"; audioDependencies: readonly (Readonly<{ sourceType: string; sourceId: string; sourceOwnerId: string | undefined; field: string; ... 5 more ...; status: string; }> | Readonly<...>)[]; ... 8 more ...; completeRequir...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1899) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L37)

## inspectGenerationCapabilities

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationcapabilities) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationcapabilities)

**使用场景**　选择可接收生成请求的服务。

**可以获得什么**　读取服务商声明的功能和支持条件。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

阅读一个明确的发现交换,并保持其准确的请求和答案。

~~~typescript
inspectGenerationCapabilities(request: Uint8Array, reply: Uint8Array, maxMessageBytes: number): Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>
~~~

**调用方式** `inspectGenerationCapabilities(request, reply, maxMessageBytes)`

**返回值** `Readonly<{ originalRequest: ByteSequence; originalReply: ByteSequence; coverage: "complete" | "filtered"; capabilityIds: readonly string[]; }>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1302) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L32)

## inspectGenerationClientJob

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationclientjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationclientjob)

**使用场景**　从客户端或生成服务跟踪任务。

**可以获得什么**　处理状态和回复时保持请求与任务的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

合并本地提供的工作证据,并在国家过渡路线之外保留诊断通知。

~~~typescript
inspectGenerationClientJob(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[], diagnosticMessages: readonly Uint8Array[], maxDiagnosticBytes: number): Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...
~~~

**调用方式** `inspectGenerationClientJob(submit, snapshots, publications, diagnosticMessages, maxDiagnosticBytes)`

**返回值** `Readonly<{ history: Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: re...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2070) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L45)

## inspectGenerationDiagnostic

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationdiagnostic)

**使用场景**　向用户显示生成失败或候选问题。

**可以获得什么**　读取通知或候选关联的诊断，与相应任务或候选一起展示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

阅读一个线路诊断,并将发送者实际提供的每个身份连接。

~~~typescript
inspectGenerationDiagnostic(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, expectedJobId?: string, expectedReplyTo?: string): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...
~~~

**调用方式** `inspectGenerationDiagnostic(message, maxMessageBytes, submit, expectedJobId, expectedReplyTo)`

**返回值** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; jobId: string | undefined; requestSha256: string | undefined; diagnostics: readonly Readonly<{ code: string; severity: "info" | ... 1 more ... | "error"; message: string | undefined; requirementIds: readonly string[]; resourceIds: r...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2034) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationJobHistory

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationjobhistory) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationjobhistory)

**使用场景**　追踪生成任务的状态变更。

**可以获得什么**　按记录查看状态转换、中途更新和最终结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

验证可用的历史,而不合成缺失的序列。

~~~typescript
inspectGenerationJobHistory(submit: InspectedSubmit, snapshots: readonly ReturnType<typeof jobSnapshot>[], publications: readonly Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>[] = []): Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......
~~~

**调用方式** `inspectGenerationJobHistory(submit, snapshots, publications)`

**返回值** `Readonly<{ current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; snapshots: readonly Readonly<...>[]; candidates: readonly (Readonly<......`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1983) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L117)

## inspectGenerationJobState

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationjobstate) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationjobstate)

**使用场景**　在耗时的生成任务中显示进度。

**可以获得什么**　读取任务状态、进度与更新信息以供显示。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

保持最高的职位状态,并区分钢材交付与重演。

~~~typescript
inspectGenerationJobState(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...
~~~

**调用方式** `inspectGenerationJobState(message, maxMessageBytes, submit, previous)`

**返回值** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; }> | Readonly<...> | Readonly...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1752) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L43)

## inspectGenerationProjectArtifact

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationprojectartifact)

**使用场景**　检查生成交换引用的项目资料。

**可以获得什么**　检查传入资料，以便与候选或请求中的引用比对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

从提交或候选人出版物检查项目Artifact描述器。

~~~typescript
inspectGenerationProjectArtifact(descriptor: unknown, source: Uint8Array, limits: OstfpLimits): Promise<GenerationProjectArtifactInspection>
~~~

**调用方式** `await inspectGenerationProjectArtifact(descriptor, source, limits)`

**返回值** `Promise<GenerationProjectArtifactInspection>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L29) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## inspectGenerationStatusReply

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationstatusreply) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationstatusreply)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

将查询答案与其实际请求和保留的完整截图相关联。

~~~typescript
inspectGenerationStatusReply(statusRequest: Uint8Array, reply: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit, previous: NonNullable<ReturnType<typeof inspectGenerationSubmission>["job"]>): Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...
~~~

**调用方式** `inspectGenerationStatusReply(statusRequest, reply, maxMessageBytes, submit, previous)`

**返回值** `Readonly<{ status: "stale"; current: Readonly<{ original: ByteSequence; jobId: string; requestId: string; requestSha256: string; sequence: number; state: string; cancellationRequested: boolean; candidateIds: readonly string[]; progress: Readonly<...> | null; }>; received: Readonly<...>; originalRequest: ByteSequence...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1832) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L97)

## inspectGenerationSubmission

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationsubmission) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationsubmission)

**使用场景**　检查已提交的生成请求引用了哪些内容。

**可以获得什么**　追踪提交内容及请求标识，发现与其他请求混淆的情况。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

与准确的提交相连,重新播放或拒绝提交。

~~~typescript
inspectGenerationSubmission(message: Uint8Array, maxMessageBytes: number, submit: InspectedSubmit): Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>
~~~

**调用方式** `inspectGenerationSubmission(message, maxMessageBytes, submit)`

**返回值** `Readonly<{ original: ByteSequence; disposition: "rejected"; job: null; }> | Readonly<{ original: ByteSequence; disposition: "replayed" | "accepted"; job: Readonly<...>; }>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1718) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L23)

## inspectGenerationSubmitBinding

[EN](../../../../en/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [JA](../../../../ja/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding) · [ES](../../../../es/sdk/reference/typescript/generation.md#inspectgenerationsubmitbinding)

**使用场景**　检查已提交的生成请求引用了哪些内容。

**可以获得什么**　追踪提交内容及请求标识，发现与其他请求混淆的情况。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

查看冷冻提交比特和独立获得的请求项目。

~~~typescript
inspectGenerationSubmitBinding(message: Uint8Array, maxMessageBytes: number, maxRequestBytes: number, projectSource: Uint8Array, limits: OstfpLimits, requestPath: string): Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...
~~~

**调用方式** `await inspectGenerationSubmitBinding(message, maxMessageBytes, maxRequestBytes, projectSource, limits, requestPath)`

**返回值** `Promise<Readonly<{ original: ByteSequence; requestBytes: ByteSequence; requestIdentity: Readonly<ArtifactIdentity>; project: GenerationProjectArtifactInspection; baseContext: OpenedOstfp<...>; activeContextStatus: "unsupported" | ... 1 more ... | "mismatch"; scopeAnchors: readonly Readonly<...>[]; resourceBindings: ...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L65) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L118)

## materializeBassCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializebasscandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializebasscandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializebasscandidate)

**使用场景**　核对贝斯候选并创建独立 Core。

**可以获得什么**　核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

核对候选，并返回已向指定片段插入音符的独立 Core。

~~~typescript
materializeBassCandidate(source: Uint8Array, request: BassGenerationRequest, candidate: BassCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>
~~~

**调用方式** `await materializeBassCandidate(source, request, candidate, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: BassCandidate; }>>`

[声明](../../../../../../sdk/typescript/src/bass-generation.ts#L100) · [操作约定](../../API_REFERENCE.md#generate-a-bass-phrase-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-bass.mjs#L19)

## materializeHarmonyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializeharmonycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializeharmonycandidate)

**使用场景**　对照基础乐曲核验候选，创建供审核的 Core。

**可以获得什么**　验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

对照经授权的原始 Core 核验候选，返回供审核的 Core。

~~~typescript
materializeHarmonyCandidate(source: Uint8Array, request: HarmonyGenerationRequest, candidate: HarmonyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>
~~~

**调用方式** `await materializeHarmonyCandidate(source, request, candidate, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: HarmonyCandidate; }>>`

[声明](../../../../../../sdk/typescript/src/music-generation.ts#L251) · [操作约定](../../API_REFERENCE.md#generate-four-bars-of-harmony-offline) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L132)

## materializeMelodyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializemelodycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializemelodycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializemelodycandidate)

**使用场景**　我想验证旋律候选并生成可审查的 Core。

**可以获得什么**　核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

重新核对候选，返回只插入选定范围音符的独立 Core。

~~~typescript
materializeMelodyCandidate(source: Uint8Array, request: MelodyGenerationRequest, candidate: MelodyCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>
~~~

**调用方式** `await materializeMelodyCandidate(source, request, candidate, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: MelodyCandidate; }>>`

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L273) · [操作约定](../../API_REFERENCE.md#generate-a-melody-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-melody.mjs#L35)

## materializePhraseCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializephrasecandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializephrasecandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializephrasecandidate)

**使用场景**　在一次编辑中将三个已审阅声部应用到 Score。

**可以获得什么**　基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

基于原始 Core 验证三个候选，然后返回一个合并后的 Core。

~~~typescript
materializePhraseCandidate(source: Uint8Array, request: PhraseGenerationRequest, candidate: PhraseCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>
~~~

**调用方式** `await materializePhraseCandidate(source, request, candidate, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/phrase-generation.ts#L79) · [操作约定](../../API_REFERENCE.md#generate-and-apply-one-three-part-phrase) · [调用示例](../../../../../../examples/sdk/compose-offline.mjs#L167)

## materializeRhythmCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#materializerhythmcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#materializerhythmcandidate)

**使用场景**　核对节奏候选并应用于选定片段。

**可以获得什么**　核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

核对节奏候选，并返回已编辑选定片段的独立 Core。

~~~typescript
materializeRhythmCandidate(source: Uint8Array, request: RhythmGenerationRequest, candidate: RhythmCandidate, maxByteLength: number): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>
~~~

**调用方式** `await materializeRhythmCandidate(source, request, candidate, maxByteLength)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0"> | CoreInspection<"5.4.0">; candidate: RhythmCandidate; }>>`

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L157) · [操作约定](../../API_REFERENCE.md#generate-a-drum-pattern-in-an-existing-clip) · [调用示例](../../../../../../examples/sdk/offline-rhythm.mjs#L23)

## MelodyCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#melodycandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodycandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodycandidate)

**使用场景**　我想在应用旋律之前查看音符位置与音高。

**可以获得什么**　查看采用片段内 Tick 和 MIDI 音高的音符候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
MelodyCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requestId: string` | — |
| `context: MelodyGenerationContext` | — |
| `provider: MelodyProviderResult` | — |
| `notes: readonly MelodyGeneratedNote[]` | — |

**使用的** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L56)

## MelodyGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygeneratednote) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodygeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygeneratednote)

**使用场景**　我想在应用旋律之前查看音符位置与音高。

**可以获得什么**　查看采用片段内 Tick 和 MIDI 音高的音符候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
MelodyGeneratedNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `start: number` | 片段内 Tick。 |
| `duration: number` | — |
| `pitch: number` | — |
| `velocity?: number` | — |

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L47)

## MelodyGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodygenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygenerationcontext)

**使用场景**　我想让生成器读取源身份和允许的音高。

**可以获得什么**　获得位置、三个允许的音高、PPQ 和源 Core 身份。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
MelodyGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `chordPitches: readonly number[]` | — |
| `beatsPerBar?: 2 \| 3` | 6/8 拍有两个附点四分音符拍，3/4 拍有三个四分音符拍。省略时使用四个四分音符拍。 |
| `meter?: "6/8"` | 在固定复拍子时提供。 |
| `beatTicks?: number` | 在 6/8 拍下，用 Source Tick 表示附点四分音符的时值。其他情况使用 ppq。 |

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L22)

## MelodyGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#melodygenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodygenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodygenerationrequest)

**使用场景**　我想指定旋律的片段、位置和音区。

**可以获得什么**　传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
MelodyGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `rootPitch: number` | — |
| `velocity?: number` | — |
| `protectedRanges?: readonly Readonly<{ startTick: number; endTick: number }>[]` | — |

**使用的** [generateMelody](generation.md#generatemelody) · [materializeMelodyCandidate](generation.md#materializemelodycandidate) · [materializeOstfpMelodyCandidate](archive.md#materializeostfpmelodycandidate)

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L10)

## MelodyProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#melodyprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodyprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodyprovider)

**使用场景**　我想让自定义生成器选择小节中的四个音符。

**可以获得什么**　返回四个允许的音高索引和生成器身份。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type MelodyProvider = (context: MelodyGenerationContext) => MelodyProviderResult | Promise<MelodyProviderResult>
~~~

**使用的** [generateMelody](generation.md#generatemelody)

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L45)

## MelodyProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#melodyproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#melodyproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#melodyproviderresult)

**使用场景**　我想让自定义生成器选择小节中的四个音符。

**可以获得什么**　返回四个允许的音高索引和生成器身份。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
MelodyProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `pitchIndices: readonly number[]` | 每拍对应一个 chordPitches 索引。 |

[声明](../../../../../../sdk/typescript/src/melody-generation.ts#L38)

## PhraseCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#phrasecandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#phrasecandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#phrasecandidate)

**使用场景**　应用前比较三个候选。

**可以获得什么**　查看原始 Core 标识和各声部候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
PhraseCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requestId: string` | — |
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `melody: MelodyCandidate` | — |
| `bass: BassCandidate` | — |
| `rhythm: RhythmCandidate` | — |

**使用的** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[声明](../../../../../../sdk/typescript/src/phrase-generation.ts#L23)

## PhraseGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#phrasegenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#phrasegenerationrequest)

**使用场景**　为同一小节选择三个生成目标。

**可以获得什么**　合并不同轨道上的旋律、贝斯与节奏请求。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
PhraseGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `melody: MelodyGenerationRequest` | — |
| `bass: BassGenerationRequest` | — |
| `rhythm: RhythmGenerationRequest` | — |

**使用的** [generatePhrase](generation.md#generatephrase) · [materializeOstfpPhraseCandidate](archive.md#materializeostfpphrasecandidate) · [materializePhraseCandidate](generation.md#materializephrasecandidate)

[声明](../../../../../../sdk/typescript/src/phrase-generation.ts#L10)

## PhraseProviders

[EN](../../../../en/sdk/reference/typescript/generation.md#phraseproviders) · [JA](../../../../ja/sdk/reference/typescript/generation.md#phraseproviders) · [ES](../../../../es/sdk/reference/typescript/generation.md#phraseproviders)

**使用场景**　仅替换一个声部的生成器。

**可以获得什么**　只为所选声部提供 Provider，其他声部使用内置生成器。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
PhraseProviders
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `melody?: MelodyProvider` | — |
| `bass?: BassProvider` | — |
| `rhythm?: RhythmProvider` | — |

**使用的** [generatePhrase](generation.md#generatephrase)

[声明](../../../../../../sdk/typescript/src/phrase-generation.ts#L17)

## projectOstfpMusicalSnapshot

[EN](../../../../en/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [JA](../../../../ja/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot) · [ES](../../../../es/sdk/reference/typescript/generation.md#projectostfpmusicalsnapshot)

**使用场景**　把当前制作状态中的音乐数据交给 AI。

**可以获得什么**　取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

创建一个固定 5.4 OSTFP 到一个独立的历史自由分数和其音乐依赖。

~~~typescript
projectOstfpMusicalSnapshot(source: Uint8Array, limits: OstfpLimits): Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>
~~~

**调用方式** `await projectOstfpMusicalSnapshot(source, limits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; snapshot: OpenedOstfp<"5.4.0">; omittedMemberPaths: readonly string[]; }>>`

[声明](../../../../../../sdk/typescript/src/musical-snapshot.ts#L28) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/musical_snapshot.mjs#L6)

## readDraftAdoption

[EN](../../../../en/sdk/reference/typescript/generation.md#readdraftadoption) · [JA](../../../../ja/sdk/reference/typescript/generation.md#readdraftadoption) · [ES](../../../../es/sdk/reference/typescript/generation.md#readdraftadoption)

**使用场景**　从初始状态开始跟踪生成候选的采纳过程。

**可以获得什么**　为采纳起点创建检查点，并可在之后读取已存状态。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

~~~typescript
readDraftAdoption(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number): Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>
~~~

**调用方式** `await readDraftAdoption(storage, namespace, maxBytes)`

**返回值** `Promise<{ revision: string; project: ByteSequence; receipts: AdoptionReceipt[]; } | undefined>`

[声明](../../../../../../sdk/typescript/src/native-adoption.ts#L32) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/draft-adoption.mjs#L59)

## readGenerationProviderSubmission

[EN](../../../../en/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [JA](../../../../ja/sdk/reference/typescript/generation.md#readgenerationprovidersubmission) · [ES](../../../../es/sdk/reference/typescript/generation.md#readgenerationprovidersubmission)

**使用场景**　恢复提供方已接受生成请求后丢失的回复。

**可以获得什么**　读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

为已认证的请求者恢复保留的 Submission，无须写入或创建新任务。

~~~typescript
readGenerationProviderSubmission(storage: EfficientCheckpointStorage, storageKey: string, serviceNamespace: string, requester: string, originalSubmit: Uint8Array, responseMessageId: string, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits, authorize?: () => boolean | Promise<boolean>): Promise<ByteSequence | undefined>
~~~

**调用方式** `await readGenerationProviderSubmission(storage, storageKey, serviceNamespace, requester, originalSubmit, responseMessageId, maxBytes, maxMessageBytes, limits, authorize)`

**返回值** `Promise<ByteSequence | undefined>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2393) · [操作约定](../../API_REFERENCE.md#bind-an-ai-connection-to-generation-exchange) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L66)

## respondGenerationProviderJob

[EN](../../../../en/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [JA](../../../../ja/sdk/reference/typescript/generation.md#respondgenerationproviderjob) · [ES](../../../../es/sdk/reference/typescript/generation.md#respondgenerationproviderjob)

**使用场景**　响应生成任务的状态查询或取消请求。

**可以获得什么**　服务生成回复，调用方可查看任务状态或取消处理结果。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

回复工作控制请求,使用验证主机的请求范围。

~~~typescript
respondGenerationProviderJob(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string, serviceNamespace: string, requester: string, message: Uint8Array, responseMessageId: string, allowCancel: boolean, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>
~~~

**调用方式** `await respondGenerationProviderJob(storage, storageKey, expectedRevision, serviceNamespace, requester, message, responseMessageId, allowCancel, maxBytes, maxMessageBytes, limits)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replied"; revision: string; response: ByteSequence; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2295) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai-restart.mjs#L75)

## restoreGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/typescript/generation.md#restoregenerationprovidercheckpoint)

**使用场景**　生成服务中断后恢复受理状态和任务。

**可以获得什么**　保存检查点，重启时恢复服务记录。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

恢复并在联合供应商检查点重新获取原始消息和档案。

~~~typescript
restoreGenerationProviderCheckpoint(serviceNamespace: string, source: Uint8Array, maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...
~~~

**调用方式** `await restoreGenerationProviderCheckpoint(serviceNamespace, source, maxBytes, maxMessageBytes, limits)`

**返回值** `Promise<Readonly<{ ledger: GenerationSubmissionLedger; jobs: readonly Readonly<{ requester: string; requestPath: string; submit: Readonly<{ original: ByteSequence; requestBytes: ByteSequence; ... 5 more ...; resourceBindings: readonly (Readonly<...> | ... 1 more ... | Readonly<...>)[]; }>; history: Readonly<...>; }>...`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2104) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L108)

## RhythmCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmcandidate)

**使用场景**　应用前预览鼓点位置和音色槽位。

**可以获得什么**　查看候选音符的起点、时长和 Sound Slot ID。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
RhythmCandidate
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `requestId: string` | — |
| `context: RhythmGenerationContext` | — |
| `provider: RhythmProviderResult` | — |
| `notes: readonly RhythmGeneratedNote[]` | — |

**使用的** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L52)

## RhythmGeneratedNote

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgeneratednote) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgeneratednote)

**使用场景**　应用前预览鼓点位置和音色槽位。

**可以获得什么**　查看候选音符的起点、时长和 Sound Slot ID。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
RhythmGeneratedNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `soundSlotId: string` | — |
| `velocity?: number` | — |

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L44)

## RhythmGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgenerationcontext)

**使用场景**　向外部 Provider 提供节奏选区和音色槽位。

**可以获得什么**　传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
RhythmGenerationContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `baseIdentity: Readonly<ArtifactIdentity>` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `startTick: number` | — |
| `clipStartTick: number` | — |
| `ppq: number` | — |
| `kitId: string` | — |
| `slotIds: readonly [string, string, string]` | 依次为底鼓、军鼓和闭镲。 |
| `beatsPerBar?: 3` | 在 3/4 时提供。两个拍号字段均省略时使用 4/4。 |
| `meter?: "6/8"` | 复拍子小节将六个八分音符按 3 + 3 分组。 |

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L14)

## RhythmGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmgenerationrequest)

**使用场景**　选择鼓点片段、小节、鼓组与槽位。

**可以获得什么**　传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
RhythmGenerationRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `kitId: string` | — |
| `kickSlotId: string` | — |
| `snareSlotId: string` | — |
| `hatSlotId: string` | — |

**使用的** [generateRhythm](generation.md#generaterhythm) · [materializeRhythmCandidate](generation.md#materializerhythmcandidate)

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L7)

## RhythmHit

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmhit) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmhit) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmhit)

**使用场景**　使用另一个生成器选择鼓组击打位置。

**可以获得什么**　为每次击打返回八分音符位置和槽位索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

选择一个八分音符位置与三个角色中的槽位索引。

~~~typescript
RhythmHit
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `step: number` | 所选小节内的八分音符位置，从 0 开始计数。 |
| `slotIndex: number` | — |

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L30)

## RhythmProvider

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmprovider) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmprovider) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmprovider)

**使用场景**　使用另一个生成器选择鼓组击打位置。

**可以获得什么**　为每次击打返回八分音符位置和槽位索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type RhythmProvider = (context: RhythmGenerationContext) => RhythmProviderResult | Promise<RhythmProviderResult>
~~~

**使用的** [generateRhythm](generation.md#generaterhythm)

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L42)

## RhythmProviderResult

[EN](../../../../en/sdk/reference/typescript/generation.md#rhythmproviderresult) · [JA](../../../../ja/sdk/reference/typescript/generation.md#rhythmproviderresult) · [ES](../../../../es/sdk/reference/typescript/generation.md#rhythmproviderresult)

**使用场景**　使用另一个生成器选择鼓组击打位置。

**可以获得什么**　为每次击打返回八分音符位置和槽位索引。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
RhythmProviderResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `engineId: string` | — |
| `engineVersion: string` | — |
| `hits: readonly RhythmHit[]` | — |

[声明](../../../../../../sdk/typescript/src/rhythm-generation.ts#L36)

## saveGenerationProviderCheckpoint

[EN](../../../../en/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [JA](../../../../ja/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint) · [ES](../../../../es/sdk/reference/typescript/generation.md#savegenerationprovidercheckpoint)

**使用场景**　生成服务中断后恢复受理状态和任务。

**可以获得什么**　保存检查点，重启时恢复服务记录。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

通过修订的存储,通过一个完整的供应商检查点进行验证和原始发布。

~~~typescript
saveGenerationProviderCheckpoint(storage: EfficientCheckpointStorage, storageKey: string, expectedRevision: string | undefined, ledger: GenerationSubmissionLedger, jobs: readonly GenerationProviderJob[], maxBytes: number, maxMessageBytes: number, limits: OstfpLimits): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>
~~~

**调用方式** `await saveGenerationProviderCheckpoint(storage, storageKey, expectedRevision, ledger, jobs, maxBytes, maxMessageBytes, limits)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "saved"; revision: string; reconciled: boolean; }> | Readonly<{ state: "unknown"; }>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L2146) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/daw-extensions/generation-ai.mjs#L111)

## validateBaselineActiveGenerationContext

[EN](../../../../en/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [JA](../../../../ja/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext) · [ES](../../../../es/sdk/reference/typescript/generation.md#validatebaselineactivegenerationcontext)

**使用场景**　核对项目中保存的生成 Context 是否仍对应当前歌曲。

**可以获得什么**　查看有效 Context 的核对结果及问题位置。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

验证所选择的活跃背景,而不需要交换请求。

~~~typescript
validateBaselineActiveGenerationContext(source: Uint8Array, limits: OstfpLimits, snapshotLimits: OstfpLimits): Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>
~~~

**调用方式** `await validateBaselineActiveGenerationContext(source, limits, snapshotLimits)`

**返回值** `Promise<Readonly<{ scope: "baseline-active-generation-context"; status: "absent"; diagnostics: readonly never[]; }> | Readonly<{ scope: "baseline-active-generation-context"; status: "match"; documentPath: string; contextId: string; snapshotIdentity: Readonly<...>; diagnostics: readonly never[]; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L335) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2818)

## validateGenerationCandidate

[EN](../../../../en/sdk/reference/typescript/generation.md#validategenerationcandidate) · [JA](../../../../ja/sdk/reference/typescript/generation.md#validategenerationcandidate) · [ES](../../../../es/sdk/reference/typescript/generation.md#validategenerationcandidate)

**使用场景**　将 AI 编曲作为候选方案交给对方比较或采纳。

**可以获得什么**　创建或检查候选文档及相关资料。生成音符或音频由调用方负责。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

报告检查的候选人的本地诊断,同时保留其原始证据。

~~~typescript
validateGenerationCandidate(binding: Awaited<ReturnType<typeof inspectGenerationCandidateBinding>>): readonly GenerationCandidateDiagnostic[]
~~~

**调用方式** `validateGenerationCandidate(binding)`

**返回值** `readonly GenerationCandidateDiagnostic[]`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L1859) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/generation-exchange.test.mjs#L41)

## verifyDraftCandidateRenderReplacement

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftcandidaterenderreplacement)

**使用场景**　采纳渲染替换提案前检查其影响。

**可以获得什么**　核对受支持的依赖和包差异，已保存的音频也是检查对象。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

检查独立交付的替代租赁承包,而不接受一个笔记单独的候选人。

~~~typescript
verifyDraftCandidateRenderReplacement(source: Uint8Array, sourceLimits: OstfpLimits, candidate: Uint8Array, candidateLimits: OstfpLimits, proposedScore: Uint8Array, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>
~~~

**调用方式** `await verifyDraftCandidateRenderReplacement(source, sourceLimits, candidate, candidateLimits, proposedScore, previousRenderId, replacementRenderId)`

**返回值** `Promise<Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L386) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3338)

## verifyDraftGenerationNoteScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationnotescope)

**使用场景**　采纳局部编曲前核对改动是否限于允许范围。

**可以获得什么**　检查音符范围或包差异，以判断是否采纳候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

查看分数仅注意分数差异后将结果与准确的对象联系起来。

~~~typescript
verifyDraftGenerationNoteScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>
~~~

**调用方式** `await verifyDraftGenerationNoteScope(base, output, limits, request, outcome, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ scope: "score-note-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; outcome: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L188) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4962)

## verifyDraftGenerationOutcome

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationoutcome)

**使用场景**　记录生成请求返回了哪个候选结果。

**可以获得什么**　创建 Outcome，或将其与传入的请求及候选资料核对。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查获得的结果,没有申请或接受候选人。

~~~typescript
verifyDraftGenerationOutcome(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...
~~~

**调用方式** `await verifyDraftGenerationOutcome(base, output, limits, request, outcome, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Outcome"; profileVersion: "0.1.0-draft.1"; id: string; request: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; baseContext: Readonly<...>; outputContext: Readonly<...>; }>; verifiedRequest: Readonly<...>;...`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L148) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4947)

## verifyDraftGenerationPackageScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationpackagescope)

**使用场景**　采纳局部编曲前核对改动是否限于允许范围。

**可以获得什么**　检查音符范围或包差异，以判断是否采纳候选。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查限制包装德尔塔,包括准确的依赖性消化更新。

~~~typescript
verifyDraftGenerationPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....
~~~

**调用方式** `await verifyDraftGenerationPackageScope(base, output, limits, request, outcome, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ scope: "draft-package-difference"; changes: readonly Readonly<{ clipId: string; noteId: string; action: "add" | "remove" | "update"; }>[]; rebound: readonly string[]; archivedExpressionReportPaths: readonly string[]; outcome: ByteSequence; baseIdentity: Readonly<...>; candidateIdentity: Readonly<....`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L236) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4548)

## verifyDraftGenerationRequest

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftgenerationrequest) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftgenerationrequest)

**使用场景**　为一首歌创建生成请求，并在接收端核对来源。

**可以获得什么**　可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

检查与供应的背景和ZIP的外部发电请求。

~~~typescript
verifyDraftGenerationRequest(source: Uint8Array, limits: OstfpLimits, context: Uint8Array, request: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>
~~~

**调用方式** `await verifyDraftGenerationRequest(source, limits, context, request, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ profile: "OSTF-Draft-Generation-Request"; profileVersion: "0.1.0-draft.1"; id: string; baseContext: Readonly<{ id: string; artifact: Readonly<ArtifactIdentity>; }>; scope: Readonly<...>; instruction: string; }>; project: OstfpWithExternalAssets<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L90) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../examples/sdk/generation_from_history.mjs#L43)

## verifyDraftRenderReplacementPackageScope

[EN](../../../../en/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifydraftrenderreplacementpackagescope)

**使用场景**　采纳渲染替换提案前检查其影响。

**可以获得什么**　核对受支持的依赖和包差异，已保存的音频也是检查对象。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation) · [制作](../../../../../OVERVIEW.zh.md#production)

检查一个单个替代 Render 包 Delta 和准确的链接生成结果。

~~~typescript
verifyDraftRenderReplacementPackageScope(base: DraftGenerationArtifacts, output: DraftGenerationArtifacts, limits: OstfpLimits, request: Uint8Array, outcome: Uint8Array, maxDocumentBytes: number, previousRenderId: string, replacementRenderId: string): Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...
~~~

**调用方式** `await verifyDraftRenderReplacementPackageScope(base, output, limits, request, outcome, maxDocumentBytes, previousRenderId, replacementRenderId)`

**返回值** `Promise<Readonly<{ binding: Readonly<{ scope: "draft-replacement-render-binding"; previousRenderId: string; replacementRenderId: string; documentPath: string; scoreIdentity: Readonly<ArtifactIdentity>; ... 5 more ...; candidateIdentity: Readonly<...>; }>; scope: "draft-render-replacement-package-difference"; changes...`

[声明](../../../../../../sdk/typescript/src/native-generation.ts#L424) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3363)

## verifyGenerationRequestMember

[EN](../../../../en/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [JA](../../../../ja/sdk/reference/typescript/generation.md#verifygenerationrequestmember) · [ES](../../../../es/sdk/reference/typescript/generation.md#verifygenerationrequestmember)

**使用场景**　核对另行收到的生成请求与包中所存的请求是否相同。

**可以获得什么**　按明确指定的成员路径比对 Request 字节。

**所属规范领域**　[生成](../../../../../OVERVIEW.zh.md#generation)

在呼叫者选择的包成员路径上进行准确的请求比特。

~~~typescript
verifyGenerationRequestMember(artifact: GenerationProjectArtifactInspection, path: string, requestSha256: unknown, requestByteLength: unknown): Promise<ByteSequence>
~~~

**调用方式** `await verifyGenerationRequestMember(artifact, path, requestSha256, requestByteLength)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/generation_exchange.ts#L53) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)
