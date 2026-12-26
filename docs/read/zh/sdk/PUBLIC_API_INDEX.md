<a id="ostf-sdk-public-api-index"></a>
# SDK 公开 API 声明

[![English](../../../images/nav/lang-en.svg)](../../en/sdk/PUBLIC_API_INDEX.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/sdk/PUBLIC_API_INDEX.md) [![Español](../../../images/nav/lang-es.svg)](../../es/sdk/PUBLIC_API_INDEX.md) [![简体中文](../../../images/nav/lang-zh.svg)](PUBLIC_API_INDEX.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../sdk/PUBLIC_API_INDEX.md)



[以编程语言描述的参考](../../../../sdk/reference/README.zh.md) · 开始一个音乐任务或选择一个名字来阅读什么时候使用它,它给你什么,以及它的声明。TypeScript 指数包含单独出口的类型。Python 指数包含其名称 `ostf_sdk.__all__`. [操作性,限制和例子](API_REFERENCE.md)

[API 功能分组与 Conversion 导入](API_ARCHITECTURE.ja.md#conversion-entry-points)

[项目与 Score 区间读取的 Core 导入入口](API_ARCHITECTURE.ja.md#core-entry-points)

[Tools 和 Plugin 导入入口](API_ARCHITECTURE.ja.md#tools-plugin-entry-points)

[Rendering 导入入口与 PCM 示例](API_ARCHITECTURE.ja.md#rendering-entry-points)

[Generation 导入入口与 Phrase 示例](API_ARCHITECTURE.ja.md#generation-entry-points)

[Audio Analysis 导入入口和 PCM 比较](API_ARCHITECTURE.ja.md#audio-analysis-entry-points)

[Validation 导入入口及支持版本](API_ARCHITECTURE.ja.md#validation-entry-points)

<a id="typescript--javascript"></a>
## 字体 / JavaScript

| API | 使用场景 | 可以获得什么 | 声明 |
|---|---|---|---|
| `AiConnectionManager` | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 | [ai-connection.ts](../../../../sdk/typescript/src/ai-connection.ts#L33) |
| `ArtifactIdentity` | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 | [index.ts](../../../../sdk/typescript/src/index.ts#L28) |
| `AudioModelPlaybackError` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [package.ts](../../../../sdk/typescript/src/package.ts#L5750) |
| `BaselineAudioRenderReplayOptions` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1095) |
| `BaselinePreparedSessionProjection` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L873) |
| `BaselineSessionEventEvidence` | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L383) |
| `BaselineSessionParticipant` | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L377) |
| `BassCandidate` | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L35) |
| `BassGeneratedNote` | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L8) |
| `BassGenerationContext` | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L10) |
| `BassGenerationRequest` | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L7) |
| `BassProvider` | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L33) |
| `BassProviderResult` | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L26) |
| `ByteSequence` | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 | [index.ts](../../../../sdk/typescript/src/index.ts#L47) |
| `ConversionResult` | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L726) |
| `CoreInspection` | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 | [core.ts](../../../../sdk/typescript/src/core.ts#L16) |
| `CoreLyricWindow` | 将所选唱段连同歌词发送给另一个编辑器。 | 获取音符（含无歌词音符）、对齐组以及按单元 ID 索引的歌词文本。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1804) |
| `CoreNotePlacement` | 指定音高以及在全曲中的起止位置 | 指定 MIDI 音高、整数源 Tick 范围和音符 ID。 | [note-staging.ts](../../../../sdk/typescript/src/note-staging.ts#L7) |
| `CoreNotePlacementOptions` | 指定目标片段和已确认的原始文件 | 传入目标 ID、原始 SHA-256 和处理上限。 | [note-staging.ts](../../../../sdk/typescript/src/note-staging.ts#L15) |
| `CoreSourceFramePosition` | 查看接近半帧的音频事件最终放在哪一帧 | 保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1527) |
| `CoreSourceTickPosition` | 找出音频事件对应的精确 Tick | 返回音频帧，并以分子和分母字符串表示精确源 Tick。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1595) |
| `CoreSubtitleEditPreview` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [core.ts](../../../../sdk/typescript/src/core.ts#L208) |
| `CoreSubtitlePresenceEditPreview` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [core.ts](../../../../sdk/typescript/src/core.ts#L216) |
| `CoreTakeGroupDiagnostic` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1325) |
| `CoreTitleEditPreview` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [core.ts](../../../../sdk/typescript/src/core.ts#L149) |
| `CoreVisitNote` | 区分同一谱面音符的多次演奏。 | 用 Visit ID 和演奏位置区分各次出现，并通过 note 追溯原片段、音符 ID 及编辑前区间。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1707) |
| `CoreWindowAlignment` | 显示一个音节在哪几个音符上延唱。 | 获取原始音符及单元 ID 列表，包括区间外的音符，并读取可选的声部 ID。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1796) |
| `CoreWindowMidiEvent` | 按类型查看同时发生的操作，核对作者写入的通道及目标音符。 | 获得源 tick、片段内偏移、该类型的原始数值及已写入的通道、顺序与目标音符 ID。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1925) |
| `CoreWindowNote` | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1608) |
| `CoreWindowPhoneme` | 把作者写入的音素及原始时刻交给其他编辑器。 | 读取符号、音标体系、单元 ID、可选音符 ID、时间及指定的同刻顺序。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1853) |
| `Diagnostic` | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 | [errors.ts](../../../../sdk/typescript/src/errors.ts#L19) |
| `DiagnosticCode` | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 | [errors.ts](../../../../sdk/typescript/src/errors.ts#L2) |
| `DraftAudioModelDeferredRender` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3457) |
| `DraftAudioModelDiagnostic` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3452) |
| `DraftAudioRenderMigrationDiagnostic` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1084) |
| `DraftAudioRenderProvenanceDiagnostic` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1467) |
| `DraftAudioRenderProvenanceHop` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1463) |
| `DraftAudioRenderProvenanceLimits` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1456) |
| `DraftBoundTrackFreeze` | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L36) |
| `DraftCandidateReportReissueError` | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L507) |
| `DraftClipVelocityEdit` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L25) |
| `DraftEvidenceInput` | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 | [native-evidence.ts](../../../../sdk/typescript/src/native-evidence.ts#L7) |
| `DraftGenerationArtifacts` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L109) |
| `DraftGenerationInput` | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L11) |
| `DraftGlobalMixBatchPreview` | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 | [tool-global-batch.ts](../../../../sdk/typescript/src/tool-global-batch.ts#L19) |
| `DraftGlobalMixInventory` | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 | [tool-global-inventory.ts](../../../../sdk/typescript/src/tool-global-inventory.ts#L46) |
| `DraftGlobalMixParameterQuery` | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 | [tool-global-inventory.ts](../../../../sdk/typescript/src/tool-global-inventory.ts#L211) |
| `DraftGlobalMixParameterSelection` | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 | [tool-global-inventory.ts](../../../../sdk/typescript/src/tool-global-inventory.ts#L230) |
| `DraftNoteSplit` | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 | [tool-note-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L14) |
| `DraftOstfpBaselineProjectionOptions` | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L878) |
| `DraftOstfpScaleHost` | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 | [tool-scale-host.ts](../../../../sdk/typescript/src/tool-scale-host.ts#L10) |
| `DraftOstfpTrackFreezeInspection` | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L44) |
| `DraftOwnedVelocityChange` | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L204) |
| `DraftScaleAddition` | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L7) |
| `DraftScalePlacement` | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L15) |
| `DraftScoreMetadataEditOptions` | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3594) |
| `DraftSessionInput` | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L8) |
| `DraftSplitNote` | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 | [tool-note-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L8) |
| `DraftTimeCoordinate` | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 | [native-time-map.ts](../../../../sdk/typescript/src/native-time-map.ts#L9) |
| `DraftToolParameter` | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 | [tool-parameter-catalog.ts](../../../../sdk/typescript/src/tool-parameter-catalog.ts#L18) |
| `DraftToolParameterBlock` | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 | [tool-parameter-proposal.ts](../../../../sdk/typescript/src/tool-parameter-proposal.ts#L5) |
| `DraftToolParameterCatalog` | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 | [tool-parameter-catalog.ts](../../../../sdk/typescript/src/tool-parameter-catalog.ts#L28) |
| `DraftToolParameterDecision` | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 | [tool-parameter-proposal.ts](../../../../sdk/typescript/src/tool-parameter-proposal.ts#L12) |
| `DraftToolTake` | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L7) |
| `DraftTrackFreezeInspection` | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L31) |
| `DraftTrackFreezeRecordInspection` | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L19) |
| `DraftTrackFreezeRequest` | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L50) |
| `DraftTrackFreezeStaging` | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L57) |
| `DraftTrackUnfreezeAllStaging` | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L69) |
| `DraftTrackUnfreezeStaging` | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L63) |
| `DraftVelocityChange` | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L19) |
| `DraftVelocityCompRegion` | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L80) |
| `DraftVelocityHost` | 在宿主中管理力度编辑的预览、提交与撤销。 | 让提案绑定到相应项目及修订号，覆盖从选择到撤销的流程。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L380) |
| `DraftVelocityOwnerNotes` | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L194) |
| `DraftVelocityOwnerSpan` | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L72) |
| `DraftVelocityScopeNote` | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L66) |
| `DraftVelocityWriteTarget` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L199) |
| `EditionOstfpPreflight` | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 | [edition-ostfp-validation.ts](../../../../sdk/typescript/src/edition-ostfp-validation.ts#L109) |
| `EditionOstfpValidationReport` | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 | [edition-ostfp-validation.ts](../../../../sdk/typescript/src/edition-ostfp-validation.ts#L16) |
| `EfficientCheckpointRecord` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L4) |
| `EfficientCheckpointStorage` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L10) |
| `EfficientCheckpointWrite` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L17) |
| `EfficientCommitHost` | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 | [efficient_commit.ts](../../../../sdk/typescript/src/efficient_commit.ts#L46) |
| `EfficientCommitReceipt` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [efficient_commit.ts](../../../../sdk/typescript/src/efficient_commit.ts#L11) |
| `EfficientInventoryRequest` | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L18) |
| `EfficientTransactionSnapshot` | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 | [efficient_transactions.ts](../../../../sdk/typescript/src/efficient_transactions.ts#L12) |
| `EfficientTransactionStore` | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 | [efficient_transactions.ts](../../../../sdk/typescript/src/efficient_transactions.ts#L31) |
| `EqualityObserver` | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L917) |
| `ExpressionVelocityReview` | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 | [expression.ts](../../../../sdk/typescript/src/expression.ts#L172) |
| `ExternalOstfSession` | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 | [external-session.ts](../../../../sdk/typescript/src/external-session.ts#L10) |
| `GenerationCandidateDiagnostic` | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1097) |
| `GenerationProjectArtifactInspection` | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L23) |
| `GenerationProviderJob` | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2083) |
| `GenerationSubmissionLedger` | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1121) |
| `HarmonyCandidate` | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L56) |
| `HarmonyGeneratedChord` | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L47) |
| `HarmonyGenerationContext` | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L25) |
| `HarmonyGenerationRequest` | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L11) |
| `HarmonyProvider` | 在同一生成流程使用规则引擎或外部 Provider | 可替换从通用输入返回四个级数的函数。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L45) |
| `HarmonyProviderResult` | 标识引擎和候选和弦级数 | 传入引擎 ID、版本和按小节排列的四个级数。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L38) |
| `ImplementationOfferRequest` | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1353) |
| `ImplementationOfferRequirement` | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1344) |
| `InventoryMemberAvailability` | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L108) |
| `LiteCollapseError` | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L522) |
| `LiteCollapseIssue` | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L514) |
| `LiteCollapseReason` | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L512) |
| `LiteConversionLocations` | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L14) |
| `LiteOmittedSongField` | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L49) |
| `LiteWindowNote` | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 | [lite-note-window.ts](../../../../sdk/typescript/src/lite-note-window.ts#L4) |
| `MelodyCandidate` | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L56) |
| `MelodyGeneratedNote` | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L47) |
| `MelodyGenerationContext` | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L22) |
| `MelodyGenerationRequest` | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L10) |
| `MelodyProvider` | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L45) |
| `MelodyProviderResult` | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L38) |
| `MigratedGenerationSelection` | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L182) |
| `MusicXmlInitialTempoPreview` | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 | [musicxml-tempo-stage.ts](../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L33) |
| `MusicXmlOstfpRepeatOptions` | 请求审阅反复中的录音 | 指定目标 Performance Plan 及是否审阅录音。 | [musicxml-repeat-package.ts](../../../../sdk/typescript/src/musicxml-repeat-package.ts#L34) |
| `MusicXmlOstfpRepeatPreview` | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 | [musicxml-repeat-package.ts](../../../../sdk/typescript/src/musicxml-repeat-package.ts#L26) |
| `MusicXmlOstfpRepeatResult` | 查看 OSTFP 反复候选及变更成员 | 获取候选项目包、变更成员及输入和输出的标识。 | [musicxml-repeat-package.ts](../../../../sdk/typescript/src/musicxml-repeat-package.ts#L52) |
| `MusicXmlOstfpRepeatStageOptions` | 应用已确认的 OSTFP 反复预览 | 指定目标计划及格式省略策略。 | [musicxml-repeat-package.ts](../../../../sdk/typescript/src/musicxml-repeat-package.ts#L39) |
| `MusicXmlRepeatOptions` | 指定加入 Core 的 Performance Plan ID。 | 为候选指定 ID，并匹配相同的已保存计划。 | [musicxml-repeat-stage.ts](../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L13) |
| `MusicXmlRepeatPreview` | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 | [musicxml-repeat-stage.ts](../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L24) |
| `MusicXmlRepeatResult` | 查看反复导入结果与转换损失。 | 查看完整、部分或拒绝结果以及输入和输出标识。 | [musicxml-repeat-stage.ts](../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L40) |
| `MusicXmlRepeatStageOptions` | 指定已审阅的反复及允许省略的格式。 | 根据预览和省略政策核对暂存候选。 | [musicxml-repeat-stage.ts](../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L18) |
| `MusicXmlTempoError` | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 | [musicxml-tempo.ts](../../../../sdk/typescript/src/musicxml-tempo.ts#L13) |
| `MusicXmlTempoOptions` | 将印刷速度标记映射到起始小节 | 指定对应的起始小节和新速度标记的 ID。 | [musicxml-tempo-stage.ts](../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L20) |
| `MusicXmlTempoResult` | 显示起始速度导入是完整还是部分转换 | 区分完整、部分和拒绝结果，并查看候选与省略位置。 | [musicxml-tempo-stage.ts](../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L48) |
| `MusicXmlTempoStageOptions` | 检查审阅后原始 XML 或 Core 是否变更 | 用两个 SHA-256 与省略策略在应用前检查候选。 | [musicxml-tempo-stage.ts](../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L26) |
| `ObservationEvidenceOptions` | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L816) |
| `OpenedOstfp` | 检查已打开项目的音频帧或侧链 | 保留原始字节和引用，并在读取结果中提供音频帧映射和侧链路由。 | [package.ts](../../../../sdk/typescript/src/package.ts#L429) |
| `OstfpAudioCropCheck` | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L239) |
| `OstfpAudioSelectionDiagnostic` | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L158) |
| `OstfpAudioVisitInspection` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [package.ts](../../../../sdk/typescript/src/package.ts#L253) |
| `OstfpAudioVisitSegment` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [package.ts](../../../../sdk/typescript/src/package.ts#L205) |
| `OstfpAudioVisitSlice` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [package.ts](../../../../sdk/typescript/src/package.ts#L222) |
| `OstfpAutomationValue` | 显示播放光标位置应使用的参数值。 | 将控制轨、控制目标、值的来源及求值结果对应起来。 | [package.ts](../../../../sdk/typescript/src/package.ts#L274) |
| `OstfpFitAudioRegionFrame` | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1545) |
| `OstfpFixedVisitEvents` | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 | [package.ts](../../../../sdk/typescript/src/package.ts#L371) |
| `OstfpInspection` | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 | [package.ts](../../../../sdk/typescript/src/package.ts#L394) |
| `OstfpLimits` | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 | [zip.ts](../../../../sdk/typescript/src/zip.ts#L18) |
| `OstfpLiveAudioInspection` | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L266) |
| `OstfpLiveAudioOptions` | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L260) |
| `OstfpMidiEntryOrder` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [package.ts](../../../../sdk/typescript/src/package.ts#L346) |
| `OstfpMidiEntryProgram` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [package.ts](../../../../sdk/typescript/src/package.ts#L364) |
| `OstfpMidiEntryState` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [package.ts](../../../../sdk/typescript/src/package.ts#L354) |
| `OstfpMidiEntryWarning` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [package.ts](../../../../sdk/typescript/src/package.ts#L333) |
| `OstfpNativeAudioRegionPlacement` | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1556) |
| `OstfpNativePhase` | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 | [package.ts](../../../../sdk/typescript/src/package.ts#L213) |
| `OstfpNativeRestoreRequest` | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 | [ostfp-native-restore.ts](../../../../sdk/typescript/src/ostfp-native-restore.ts#L5) |
| `OstfpNativeSidechainBindingStatus` | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L459) |
| `OstfpNativeSidechainPort` | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L451) |
| `OstfpNativeStateInspection` | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 | [package.ts](../../../../sdk/typescript/src/package.ts#L180) |
| `OstfpPlanSourceTick` | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1537) |
| `OstfpPlaybackAtInspection` | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 | [package.ts](../../../../sdk/typescript/src/package.ts#L311) |
| `OstfpPlaybackAtRegion` | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 | [package.ts](../../../../sdk/typescript/src/package.ts#L283) |
| `OstfpPlaybackInspection` | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 | [package.ts](../../../../sdk/typescript/src/package.ts#L172) |
| `OstfpPlaybackRegionInspection` | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 | [package.ts](../../../../sdk/typescript/src/package.ts#L150) |
| `OstfpPlaybackRouteAt` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L293) |
| `OstfpPlaybackRoutingAt` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L305) |
| `OstfpPortableDeviceInspection` | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 | [package.ts](../../../../sdk/typescript/src/package.ts#L123) |
| `OstfpPortableRoutingInspection` | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 | [package.ts](../../../../sdk/typescript/src/package.ts#L116) |
| `OstfpPrefixInspection` | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 | [ostfp.ts](../../../../sdk/typescript/src/ostfp.ts#L3) |
| `OstfpProductionDeviceSlot` | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 | [package.ts](../../../../sdk/typescript/src/package.ts#L479) |
| `OstfpProductionRoute` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L134) |
| `OstfpProductionRoutingInspection` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L142) |
| `OstfpProductionSidechain` | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 | [package.ts](../../../../sdk/typescript/src/package.ts#L462) |
| `OstfpRenderAlternativeInspection` | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 | [package.ts](../../../../sdk/typescript/src/package.ts#L187) |
| `OstfpResourceMetadataIssue` | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L90) |
| `OstfpResourceUseInspection` | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L97) |
| `OstfpScoreSubtitleEditPreview` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4965) |
| `OstfpScoreSubtitlePresenceEditPreview` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4967) |
| `OstfpScoreTitleEditPreview` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4964) |
| `OstfpScoreTitleImpact` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4945) |
| `OstfpSidechainInspection` | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 | [package.ts](../../../../sdk/typescript/src/package.ts#L108) |
| `OstfpSoloInspection` | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 | [package.ts](../../../../sdk/typescript/src/package.ts#L298) |
| `OstfpStoredRenderersInspection` | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 | [package.ts](../../../../sdk/typescript/src/package.ts#L200) |
| `OstfpVelocityEditReview` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6295) |
| `OstfpVelocityEditReviewError` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6301) |
| `OstfpVisitPlaybackInspection` | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 | [package.ts](../../../../sdk/typescript/src/package.ts#L385) |
| `OstfpVisitScoreTrackInspection` | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 | [package.ts](../../../../sdk/typescript/src/package.ts#L320) |
| `PackageEvidenceRole` | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 | [package-evidence.ts](../../../../sdk/typescript/src/package-evidence.ts#L9) |
| `PackagedObservationEvidenceOptions` | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L822) |
| `PcmComparisonUnavailableError` | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1017) |
| `PhraseCandidate` | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 | [phrase-generation.ts](../../../../sdk/typescript/src/phrase-generation.ts#L23) |
| `PhraseGenerationRequest` | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 | [phrase-generation.ts](../../../../sdk/typescript/src/phrase-generation.ts#L10) |
| `PhraseProviders` | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 | [phrase-generation.ts](../../../../sdk/typescript/src/phrase-generation.ts#L17) |
| `ProductionWaveEvidenceReview` | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 | [production-audio.ts](../../../../sdk/typescript/src/production-audio.ts#L11) |
| `ProjectSyncClient` | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 | [tool-project-sync.ts](../../../../sdk/typescript/src/tool-project-sync.ts#L119) |
| `ProjectSyncHost` | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 | [tool-project-sync.ts](../../../../sdk/typescript/src/tool-project-sync.ts#L11) |
| `ProjectSyncSnapshot` | 希望在外界的 Harmony 等,以相同的修改重新阅读。 | 接收订阅ID和修改相关的阅读专用视图。 | [tool-project-sync.ts](../../../../sdk/typescript/src/tool-project-sync.ts#L4) |
| `RhythmCandidate` | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L52) |
| `RhythmGeneratedNote` | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L44) |
| `RhythmGenerationContext` | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L14) |
| `RhythmGenerationRequest` | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L7) |
| `RhythmHit` | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L30) |
| `RhythmProvider` | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L42) |
| `RhythmProviderResult` | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L36) |
| `SDK_VERSION` | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 | [index.ts](../../../../sdk/typescript/src/index.ts#L2) |
| `SdkError` | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 | [errors.ts](../../../../sdk/typescript/src/errors.ts#L24) |
| `SerialDspInvocation` | 为串行 DSP 设置 PCM 格式和处理上限 | 设置采样率、声道数、尾段和处理上限，必要时传入侧链输入端口 ID 和 PCM。 | [dsp-render.ts](../../../../sdk/typescript/src/dsp-render.ts#L505) |
| `SerialDspPreflight` | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 | [dsp-render.ts](../../../../sdk/typescript/src/dsp-render.ts#L520) |
| `SerialDspPreflightInvocation` | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 | [dsp-render.ts](../../../../sdk/typescript/src/dsp-render.ts#L515) |
| `ToolCapabilities` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L19) |
| `ToolOperation` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L13) |
| `ToolProposalRequest` | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L24) |
| `UnboundOstfpResource` | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 | [package.ts](../../../../sdk/typescript/src/package.ts#L84) |
| `addCandidateProductionHostExtension` | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6850) |
| `addCoreSubtitle` | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 | [core.ts](../../../../sdk/typescript/src/core.ts#L270) |
| `addOstfpScoreSubtitle` | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6055) |
| `adoptDraftDspFallbackReplacement` | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 | [native-adoption.ts](../../../../sdk/typescript/src/native-adoption.ts#L91) |
| `adoptDraftGenerationCandidate` | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 | [native-adoption.ts](../../../../sdk/typescript/src/native-adoption.ts#L60) |
| `adoptDraftRenderReplacementCandidate` | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 | [native-adoption.ts](../../../../sdk/typescript/src/native-adoption.ts#L75) |
| `advanceEfficientProposalStatus` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1375) |
| `appendCandidateHistorySnapshot` | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L369) |
| `appendCandidateHistorySnapshotAndReissueEvidence` | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3564) |
| `assembleEfficientBlob` | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L430) |
| `assessOstfpNativeRestore` | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 | [ostfp-native-restore.ts](../../../../sdk/typescript/src/ostfp-native-restore.ts#L18) |
| `attachBaselineGenerationContext` | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L287) |
| `attachDraftPackageEvidence` | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3519) |
| `attachDraftSessionSnapshot` | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L266) |
| `authorBaselineGenerationContext` | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L259) |
| `authorBaselinePreparedSession` | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L678) |
| `authorBaselineProjectionProvenance` | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1191) |
| `authorDraftEvidence` | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 | [native-evidence.ts](../../../../sdk/typescript/src/native-evidence.ts#L14) |
| `authorDraftGenerationCandidate` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L520) |
| `authorDraftGenerationOutcome` | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L114) |
| `authorDraftGenerationRequest` | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L54) |
| `authorDraftSessionSnapshot` | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L48) |
| `authorMigratedGenerationContext` | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L151) |
| `authorMigratedGenerationRequest` | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L236) |
| `authorMigratedReproducibilitySubject` | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L767) |
| `bindOstfpProductionWave` | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 | [production-audio.ts](../../../../sdk/typescript/src/production-audio.ts#L66) |
| `checkDraftToolParameterProposal` | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 | [tool-parameter-proposal.ts](../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) |
| `checkEfficientProposalResources` | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1240) |
| `checkImplementationOffer` | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1377) |
| `clearOstfpAudioVisitCompSelection` | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 | [production-audio.ts](../../../../sdk/typescript/src/production-audio.ts#L160) |
| `collapseToLite` | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L548) |
| `commitBaselineSessionStateEvent` | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 | [baseline-session-storage.ts](../../../../sdk/typescript/src/baseline-session-storage.ts#L74) |
| `commitGenerationProviderCandidate` | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2249) |
| `commitGenerationProviderJobState` | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2356) |
| `commitGenerationProviderSubmit` | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2197) |
| `compareCandidateFrameDurationLimit` | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1461) |
| `compareCandidateSourceDurationLimit` | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1436) |
| `compareDraftVisitDurationLimit` | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1477) |
| `convertCoreToLite` | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L38) |
| `convertCoreToLiteResult` | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L732) |
| `convertLiteToCore` | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L27) |
| `convertOstfpToLite` | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L125) |
| `convertOstfpToLiteResult` | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L742) |
| `correlateGenerationCandidate` | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1952) |
| `correlateGenerationOffer` | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1333) |
| `createGenerationExchangeAiAdapter` | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 | [generation-ai-adapter.ts](../../../../sdk/typescript/src/generation-ai-adapter.ts#L16) |
| `describeCapabilities` | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L17) |
| `draftVst3ToolDiscoveryId` | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L4) |
| `encodeDraftScaleContext` | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L72) |
| `encodeDraftToolProposalRequest` | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L45) |
| `evaluateDraftCoreTimeMap` | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 | [native-time-map.ts](../../../../sdk/typescript/src/native-time-map.ts#L52) |
| `evaluateDraftOstfpTimeMap` | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 | [native-time-map.ts](../../../../sdk/typescript/src/native-time-map.ts#L57) |
| `expandLite` | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L415) |
| `expandLiteBytes` | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L8) |
| `exportNotationMultiMeasureRests` | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1271) |
| `extractDraftOstfpBaselineBlockedCompanions` | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L820) |
| `extractOstfpInterchangeOriginal` | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3208) |
| `extractOstfpMigrationEvidence` | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L47) |
| `extractOstfpMigrationReviewCompanions` | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L833) |
| `generateBass` | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L79) |
| `generateHarmony` | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L238) |
| `generateMelody` | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L250) |
| `generatePhrase` | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 | [phrase-generation.ts](../../../../sdk/typescript/src/phrase-generation.ts#L62) |
| `generateRhythm` | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L134) |
| `identifyBytes` | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 | [index.ts](../../../../sdk/typescript/src/index.ts#L125) |
| `initializeBaselineSessionHistory` | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 | [baseline-session-storage.ts](../../../../sdk/typescript/src/baseline-session-storage.ts#L56) |
| `initializeDraftAdoption` | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 | [native-adoption.ts](../../../../sdk/typescript/src/native-adoption.ts#L54) |
| `insertOstfpDeviceAutomationPoint` | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6744) |
| `inspectBaselineSessionStateEvent` | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L390) |
| `inspectBoundInventory` | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L186) |
| `inspectCandidateAudioCompSelection` | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6514) |
| `inspectCandidateGenerationInput` | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L27) |
| `inspectCore` | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 | [core.ts](../../../../sdk/typescript/src/core.ts#L25) |
| `inspectCoreMigrationSource` | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L618) |
| `inspectDraftAudioRenderProvenance` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1473) |
| `inspectDraftCandidateRenderDependencies` | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L358) |
| `inspectDraftCoreCompNoteLinks` | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L95) |
| `inspectDraftHistoryProject` | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L316) |
| `inspectDraftHistorySnapshot` | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L353) |
| `inspectDraftOstfpBaselineCompanions` | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L815) |
| `inspectDraftOstfpTrackFreezes` | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L149) |
| `inspectDraftTrackFreezes` | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L93) |
| `inspectEditionGenerationContext` | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L343) |
| `inspectEditionOstfp` | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3404) |
| `inspectEfficientBlobChunk` | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L404) |
| `inspectEfficientBlobRequest` | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L392) |
| `inspectEfficientCommitRequest` | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1419) |
| `inspectEfficientCommitResult` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1427) |
| `inspectEfficientFragmentRequest` | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L548) |
| `inspectEfficientFragmentResponse` | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L711) |
| `inspectEfficientInventoryRequest` | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L68) |
| `inspectEfficientInventoryResponse` | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L196) |
| `inspectEfficientProposal` | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L944) |
| `inspectEfficientProposalStatus` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1355) |
| `inspectEfficientTransactionRequest` | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1336) |
| `inspectGenerationCancellationReply` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1800) |
| `inspectGenerationCandidateBinding` | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1899) |
| `inspectGenerationCapabilities` | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1302) |
| `inspectGenerationClientJob` | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2070) |
| `inspectGenerationDiagnostic` | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2034) |
| `inspectGenerationJobHistory` | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1983) |
| `inspectGenerationJobState` | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1752) |
| `inspectGenerationProjectArtifact` | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L29) |
| `inspectGenerationStatusReply` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1832) |
| `inspectGenerationSubmission` | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1718) |
| `inspectGenerationSubmitBinding` | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L65) |
| `inspectImplementationProfile` | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L263) |
| `inspectImplementationProfileEvidence` | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L338) |
| `inspectMigratedGenerationLineage` | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L174) |
| `inspectNativeCoreCandidate` | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L163) |
| `inspectNativeCoreDraft` | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L159) |
| `inspectNativeOstfpCandidate` | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3398) |
| `inspectNativeOstfpDraft` | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3392) |
| `inspectOstfp` | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3146) |
| `inspectOstfpAudioCompSelection` | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6521) |
| `inspectOstfpHostInventory` | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 | [ostfp-host-inventory.ts](../../../../sdk/typescript/src/ostfp-host-inventory.ts#L17) |
| `inspectOstfpMigrationSource` | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4871) |
| `inspectOstfpPrefix` | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 | [ostfp.ts](../../../../sdk/typescript/src/ostfp.ts#L11) |
| `inspectOstfpProductionHostExtension` | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6341) |
| `inspectOstfpToolsEditScope` | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6309) |
| `inspectOstfpVelocityEditScope` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6331) |
| `inspectPackagedObservationAvailability` | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L426) |
| `inspectScorePerformancePlanRoute` | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L109) |
| `inspectSuppliedCoreResource` | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L208) |
| `inspectSuppliedOstfpExternalAsset` | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 | [ostfp-host-inventory.ts](../../../../sdk/typescript/src/ostfp-host-inventory.ts#L41) |
| `interpretExpressionVelocity` | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 | [expression.ts](../../../../sdk/typescript/src/expression.ts#L177) |
| `makeEfficientBlobChunk` | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L523) |
| `makeEfficientCommitResult` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L1451) |
| `makeEfficientProposal` | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L900) |
| `makeEfficientProposalStatus` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [efficient_transactions.ts](../../../../sdk/typescript/src/efficient_transactions.ts#L192) |
| `makeFullProjectInventory` | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L111) |
| `makeMusicalSnapshotInventory` | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L120) |
| `matchesMigrationHistoryMember` | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L417) |
| `materializeBassCandidate` | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 | [bass-generation.ts](../../../../sdk/typescript/src/bass-generation.ts#L100) |
| `materializeHarmonyCandidate` | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 | [music-generation.ts](../../../../sdk/typescript/src/music-generation.ts#L251) |
| `materializeMelodyCandidate` | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 | [melody-generation.ts](../../../../sdk/typescript/src/melody-generation.ts#L273) |
| `materializeOstfpHarmonyCandidate` | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6161) |
| `materializeOstfpMelodyCandidate` | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6174) |
| `materializeOstfpPhraseCandidate` | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6187) |
| `materializePhraseCandidate` | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 | [phrase-generation.ts](../../../../sdk/typescript/src/phrase-generation.ts#L79) |
| `materializeRhythmCandidate` | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 | [rhythm-generation.ts](../../../../sdk/typescript/src/rhythm-generation.ts#L157) |
| `migrateCoreToNativeDraft` | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L478) |
| `migrateCoreWithSuppliedResources` | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L423) |
| `migrateDraftCoreToCandidate` | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L508) |
| `migrateDraftOstfpToCandidate` | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L636) |
| `migrateOstfpToNativeDraft` | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L559) |
| `negotiateDraftTool` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L87) |
| `openProject` | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3174) |
| `packageScore` | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3153) |
| `parseDraftGlobalMixInventory` | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 | [tool-global-inventory.ts](../../../../sdk/typescript/src/tool-global-inventory.ts#L157) |
| `parseDraftNoteSplits` | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 | [tool-note-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L472) |
| `parseDraftScaleAdditions` | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L156) |
| `parseDraftToolDescription` | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L65) |
| `parseDraftToolParameterCatalog` | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 | [tool-parameter-catalog.ts](../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) |
| `parseDraftToolProposalRequest` | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 | [tool-negotiation.ts](../../../../sdk/typescript/src/tool-negotiation.ts#L32) |
| `parseDraftVelocityChanges` | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L361) |
| `pcmWaveS16leDecoder` | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1001) |
| `pcmWaveS24leDecoder` | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1003) |
| `planDraftVelocityClipEdits` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L209) |
| `planNativeOstfpMigration` | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L28) |
| `planOstfpGenerationReissue` | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L86) |
| `preflightEditionOstfp` | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 | [edition-ostfp-validation.ts](../../../../sdk/typescript/src/edition-ostfp-validation.ts#L147) |
| `preflightPortableDspSerial` | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 | [dsp-render.ts](../../../../sdk/typescript/src/dsp-render.ts#L646) |
| `previewCoreSubtitleAddition` | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 | [core.ts](../../../../sdk/typescript/src/core.ts#L229) |
| `previewCoreSubtitleEdit` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [core.ts](../../../../sdk/typescript/src/core.ts#L222) |
| `previewCoreSubtitleRemoval` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [core.ts](../../../../sdk/typescript/src/core.ts#L237) |
| `previewCoreTitleEdit` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [core.ts](../../../../sdk/typescript/src/core.ts#L158) |
| `previewDraftGlobalMixBatch` | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 | [tool-global-batch.ts](../../../../sdk/typescript/src/tool-global-batch.ts#L65) |
| `previewMusicXmlInitialTempo` | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 | [musicxml-tempo-stage.ts](../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L184) |
| `previewMusicXmlOstfpRepeat` | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 | [musicxml-repeat-package.ts](../../../../sdk/typescript/src/musicxml-repeat-package.ts#L186) |
| `previewMusicXmlRepeat` | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 | [musicxml-repeat-stage.ts](../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L161) |
| `previewOstfpScoreSubtitleAddition` | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 | [package.ts](../../../../sdk/typescript/src/package.ts#L5966) |
| `previewOstfpScoreSubtitleEdit` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [package.ts](../../../../sdk/typescript/src/package.ts#L5957) |
| `previewOstfpScoreSubtitleRemoval` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [package.ts](../../../../sdk/typescript/src/package.ts#L5975) |
| `previewOstfpScoreTitleEdit` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [package.ts](../../../../sdk/typescript/src/package.ts#L5948) |
| `projectCandidateCoreToBaseline` | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L541) |
| `projectCandidateOstfpToBaseline` | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L890) |
| `projectCoreToLite` | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L60) |
| `projectDraftCoreToBaseline` | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L522) |
| `projectDraftOstfpToBaseline` | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L884) |
| `projectDraftSessionLifecycleToBaseline` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L605) |
| `projectOstfpMusicalSnapshot` | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 | [musical-snapshot.ts](../../../../sdk/typescript/src/musical-snapshot.ts#L28) |
| `projectOstfpToLite` | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 | [lite.ts](../../../../sdk/typescript/src/lite.ts#L135) |
| `projectOstfpToScore` | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1542) |
| `readBaselineSessionHistory` | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 | [baseline-session-storage.ts](../../../../sdk/typescript/src/baseline-session-storage.ts#L63) |
| `readBlobRange` | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L503) |
| `readCoreLyricWindow` | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1811) |
| `readCoreMidiEventWindow` | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1941) |
| `readCoreNoteWindow` | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1621) |
| `readCorePhonemeWindow` | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1867) |
| `readCoreSourceFramePositions` | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1569) |
| `readCoreSourceTickPositions` | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 | [package.ts](../../../../sdk/typescript/src/package.ts#L1602) |
| `readCoreVisitNoteWindow` | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1715) |
| `readDraftAdoption` | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 | [native-adoption.ts](../../../../sdk/typescript/src/native-adoption.ts#L32) |
| `readDraftScaleContext` | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L53) |
| `readGenerationProviderSubmission` | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2393) |
| `readLiteNoteWindow` | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 | [lite-note-window.ts](../../../../sdk/typescript/src/lite-note-window.ts#L14) |
| `readNotationMultiMeasureRests` | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1250) |
| `readOstfpDocumentBytes` | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4847) |
| `recomputeImplementationObservationEquality` | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L890) |
| `recomputeImplementationObservationPcm` | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1232) |
| `recomputePackagedObservation` | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L827) |
| `reconstructEfficientBlobRecipe` | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L834) |
| `recordPackagedEqualityObservation` | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L926) |
| `removeCandidateProductionHostExtension` | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6880) |
| `removeCoreSubtitle` | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 | [core.ts](../../../../sdk/typescript/src/core.ts#L277) |
| `removeOstfpDeviceAutomationPoint` | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6752) |
| `removeOstfpScoreSubtitle` | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6062) |
| `renderPortableDspSerial` | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 | [dsp-render.ts](../../../../sdk/typescript/src/dsp-render.ts#L664) |
| `replaceCandidateCoreTitle` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [core.ts](../../../../sdk/typescript/src/core.ts#L194) |
| `replaceCandidatePackageTitleAndReissueEvidence` | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3555) |
| `replaceCandidateProductionHostExtension` | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6842) |
| `replaceCandidateScoreTitle` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3574) |
| `replaceCoreSubtitle` | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 | [core.ts](../../../../sdk/typescript/src/core.ts#L263) |
| `replaceCoreTitle` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [core.ts](../../../../sdk/typescript/src/core.ts#L187) |
| `replaceDraftPackageTitleAndReissueEvidence` | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3539) |
| `replaceDraftScoreTitleAndReissueEvidence` | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3546) |
| `replaceMinimalOstfpScoreTitle` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6034) |
| `replaceOstfpDeviceAutomationPoint` | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6736) |
| `replaceOstfpPluginState` | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6606) |
| `replaceOstfpScoreSubtitle` | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6048) |
| `replaceOstfpScoreTitle` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6041) |
| `replaceOstfpSidechainGain` | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6679) |
| `resolveDraftCoreCompOutputNotes` | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L104) |
| `resolveDraftCoreVelocityCompSpans` | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L86) |
| `resolveDraftVelocityCompSpans` | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L171) |
| `resolveDraftVelocityOwnerNotes` | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L248) |
| `resolveDraftVelocityOwnerSpans` | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L263) |
| `resolveDraftVelocityScope` | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L324) |
| `resolveDraftVelocityTargetRange` | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L291) |
| `resolveEfficientFragment` | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L597) |
| `respondGenerationProviderJob` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2295) |
| `restoreCandidateHistorySnapshot` | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L393) |
| `restoreCandidateMigrationSource` | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L337) |
| `restoreDraftHistorySnapshot` | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L359) |
| `restoreDraftMigrationSource` | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L331) |
| `restoreEfficientBlobChunk` | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L422) |
| `restoreGenerationProviderCheckpoint` | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2104) |
| `sampleExpressionSourceLane` | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 | [expression.ts](../../../../sdk/typescript/src/expression.ts#L50) |
| `saveEfficientCheckpoint` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [efficient_checkpoint_storage.ts](../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) |
| `saveGenerationProviderCheckpoint` | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L2146) |
| `selectDraftGlobalMixParameters` | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 | [tool-global-inventory.ts](../../../../sdk/typescript/src/tool-global-inventory.ts#L261) |
| `selectOffer` | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1386) |
| `setCandidateCoreSubtitle` | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 | [core.ts](../../../../sdk/typescript/src/core.ts#L201) |
| `setCandidateScoreSubtitle` | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3580) |
| `setDraftScoreSubtitleAndReissueEvidence` | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3586) |
| `stageCoreNotePlacements` | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 | [note-staging.ts](../../../../sdk/typescript/src/note-staging.ts#L32) |
| `stageDraftNoteSplits` | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 | [tool-note-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L434) |
| `stageDraftScaleAdditions` | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L110) |
| `stageDraftTrackFreeze` | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L205) |
| `stageDraftTrackRerender` | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L213) |
| `stageDraftTrackUnfreeze` | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L311) |
| `stageDraftTrackUnfreezeAll` | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 | [track-freeze.ts](../../../../sdk/typescript/src/track-freeze.ts#L323) |
| `stageMusicXmlInitialTempo` | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 | [musicxml-tempo-stage.ts](../../../../sdk/typescript/src/musicxml-tempo-stage.ts#L194) |
| `stageMusicXmlOstfpRepeat` | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 | [musicxml-repeat-package.ts](../../../../sdk/typescript/src/musicxml-repeat-package.ts#L195) |
| `stageMusicXmlRepeat` | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 | [musicxml-repeat-stage.ts](../../../../sdk/typescript/src/musicxml-repeat-stage.ts#L186) |
| `stageNotationBeams` | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1148) |
| `stageNotationCourtesyAccidentals` | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1214) |
| `stageNotationEnding` | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1158) |
| `stageNotationGraceNotes` | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1205) |
| `stageNotationJump` | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1177) |
| `stageNotationMarks` | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1187) |
| `stageNotationMelody` | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1101) |
| `stageNotationMultiMeasureRests` | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1242) |
| `stageNotationPhrasing` | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1196) |
| `stageNotationRepeats` | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1167) |
| `stageNotationRests` | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1234) |
| `stageNotationSpelling` | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1123) |
| `stageNotationSplits` | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1225) |
| `stageNotationTransposition` | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1132) |
| `stageOstfpAudioVisitCompSelection` | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 | [production-audio.ts](../../../../sdk/typescript/src/production-audio.ts#L149) |
| `stageOstfpNativeAudioRegionCrop` | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 | [production-audio.ts](../../../../sdk/typescript/src/production-audio.ts#L126) |
| `stageOstfpNativeAudioRegionMove` | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 | [production-audio.ts](../../../../sdk/typescript/src/production-audio.ts#L138) |
| `stagePianoScore` | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 | [notation-melody.ts](../../../../sdk/typescript/src/notation-melody.ts#L1110) |
| `transferReviewedProductionHostExtension` | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6858) |
| `validateBaselineActiveGenerationContext` | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L335) |
| `validateBaselineAudioRenderProjections` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1110) |
| `validateCandidateAudioModel` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3490) |
| `validateCandidateAudioTakeGroups` | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4931) |
| `validateCandidateCoreTakeGroups` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1402) |
| `validateCoreInterchange` | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L10) |
| `validateCoreResourceStructure` | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L230) |
| `validateCoreSongReferences` | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L47) |
| `validateCoreSpecialTrackReferences` | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L69) |
| `validateCoreTakeGroups` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L1396) |
| `validateCoreVocalReferences` | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 | [validation.ts](../../../../sdk/typescript/src/validation.ts#L55) |
| `validateDraftAudioModel` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3485) |
| `validateDraftAudioRenderMigrations` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1407) |
| `validateDraftAudioRenderScoreEdits` | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1412) |
| `validateEditionOstfp` | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 | [edition-ostfp-validation.ts](../../../../sdk/typescript/src/edition-ostfp-validation.ts#L27) |
| `validateGenerationCandidate` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L1859) |
| `validateNativeOstfpHistory` | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 | [native-history.ts](../../../../sdk/typescript/src/native-history.ts#L20) |
| `validateOstfp` | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3292) |
| `validateOstfpAudioModel` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3495) |
| `validateOstfpAudioTakeGroups` | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 | [package.ts](../../../../sdk/typescript/src/package.ts#L4926) |
| `validateOstfpCoreResourceStructure` | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3257) |
| `validateOstfpManifestAssetStructure` | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3227) |
| `validateOstfpManifestStructure` | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3234) |
| `validateOstfpResourceStructure` | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 | [package.ts](../../../../sdk/typescript/src/package.ts#L3265) |
| `validateReproducibilityGraph` | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L579) |
| `verifyBaselineAudioRenderProjection` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1100) |
| `verifyBaselinePreparedSessionProjection` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1176) |
| `verifyBaselineSessionStateHistory` | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L476) |
| `verifyCandidateAudioRenderMigration` | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L745) |
| `verifyDraftAudioRenderMigration` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1375) |
| `verifyDraftAudioRenderScoreEdit` | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 | [conversion.ts](../../../../sdk/typescript/src/conversion.ts#L1380) |
| `verifyDraftCandidateRenderReplacement` | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L386) |
| `verifyDraftDspFallbackReplacement` | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 | [dsp-fallback-replacement.ts](../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) |
| `verifyDraftEvidence` | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 | [native-evidence.ts](../../../../sdk/typescript/src/native-evidence.ts#L44) |
| `verifyDraftGenerationNoteScope` | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L188) |
| `verifyDraftGenerationOutcome` | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L148) |
| `verifyDraftGenerationPackageScope` | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L236) |
| `verifyDraftGenerationRequest` | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L90) |
| `verifyDraftRenderReplacementPackageScope` | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 | [native-generation.ts](../../../../sdk/typescript/src/native-generation.ts#L424) |
| `verifyDraftSessionLifecycle` | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L291) |
| `verifyDraftSessionSnapshot` | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 | [native-session.ts](../../../../sdk/typescript/src/native-session.ts#L258) |
| `verifyEfficientFragmentValues` | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 | [efficient_exchange.ts](../../../../sdk/typescript/src/efficient_exchange.ts#L785) |
| `verifyGenerationRequestMember` | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 | [generation_exchange.ts](../../../../sdk/typescript/src/generation_exchange.ts#L53) |
| `verifyImplementationObservationBindings` | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L384) |
| `verifyPackagedPcmAudit` | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1167) |
| `verifyPackagedPcmAuditOrigins` | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1130) |
| `verifyPcmAuditRecord` | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1102) |
| `verifyPcmAuditScope` | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 | [implementation-profile.ts](../../../../sdk/typescript/src/implementation-profile.ts#L1185) |
| `writeCandidateAudioCompSelection` | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6384) |
| `writeDraftCoreCompOutputVelocities` | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L126) |
| `writeDraftCoreNoteSplits` | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 | [tool-note-split.ts](../../../../sdk/typescript/src/tool-note-split.ts#L20) |
| `writeDraftCoreNoteVelocities` | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L463) |
| `writeDraftCoreScaleAdditions` | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 | [tool-scale.ts](../../../../sdk/typescript/src/tool-scale.ts#L80) |
| `writeDraftCoreVelocityBatch` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [tool-velocity-host.ts](../../../../sdk/typescript/src/tool-velocity-host.ts#L43) |
| `writeOstfpAudioCompSelection` | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6395) |
| `writeOstfpCompOutputVelocities` | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6128) |
| `writeOstfpNoteSplits` | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6200) |
| `writeOstfpNoteVelocities` | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6076) |
| `writeOstfpScaleAdditions` | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6146) |
| `writeOstfpVelocityBatch` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [package.ts](../../../../sdk/typescript/src/package.ts#L6113) |

## TypeScript / JavaScript · storage/sqlite

| API | 使用场景 | 可以获得什么 | 声明 |
|---|---|---|---|
| `SqliteEfficientCheckpointStorage` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [sqlite.mjs](../../../../sdk/typescript/storage/sqlite.mjs#L4) |

## Python · ostf_sdk

| API | 使用场景 | 可以获得什么 | 声明 |
|---|---|---|---|
| `AiConnectionManager` | 在 DAW 或插件中复用已授权的 AI 连接，并在断开后查询同一任务。 | 校验调用方、提供方和范围，拒绝断开后到达的旧响应并防止重复提交。 | [_ai_connection.py](../../../../sdk/python/src/ostf_sdk/_ai_connection.py#L80) |
| `ArtifactIdentity` | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 | [__init__.py](../../../../sdk/python/src/ostf_sdk/__init__.py#L90) |
| `AudioModelPlaybackError` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6413) |
| `BaselineActiveGenerationContextDiagnostic` | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L476) |
| `BaselineActiveGenerationContextValidation` | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L484) |
| `BaselineAudioRenderProjectionValidation` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1642) |
| `BaselineAudioRenderProjectionVerification` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1633) |
| `BaselineGenerationContext` | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L384) |
| `BaselineGenerationContextAttachment` | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L420) |
| `BaselinePreparedSession` | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L442) |
| `BaselinePreparedSessionProjection` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1492) |
| `BaselinePreparedSessionProjectionVerification` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1731) |
| `BaselineProjectionProvenance` | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1756) |
| `BassCandidate` | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L56) |
| `BassCoreOutput` | 检查已加入贝斯的 Core 及原始输入 | 获取原始输入、更新后的 Core、检查结果和已核对候选。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L64) |
| `BassGeneratedNote` | 应用候选前预览贝斯的时间和音高 | 查看片段内起点和时长 Tick 以及 MIDI 音高。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L51) |
| `BassGenerationContext` | 向外部 Provider 提供允许的贝斯音高 | 读取原始 Score 标识、根音与五度音、小节、片段位置和 PPQ。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L27) |
| `BassGenerationRequest` | 指定贝斯插入位置与根音 | 指定已有轨道、空片段、小节起点和 MIDI 根音。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L16) |
| `BassProvider` | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L47) |
| `BassProviderResult` | 由外部生成器选择三个贝斯音符 | 标识生成器，并为每个位置返回根音或五度音索引。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L41) |
| `BoundInventoryInspection` | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129) |
| `ByteSequence` | 检查或编辑文档时保留原始字节。 | 在指定上限内保留原始字节，以后可按区间读取。 | [__init__.py](../../../../sdk/python/src/ostf_sdk/__init__.py#L110) |
| `CandidateAudioCompRenderReference` | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7048) |
| `CandidateAudioCompSelectionInspection` | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7055) |
| `CandidateAudioRenderMigrationVerification` | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1294) |
| `CandidateGenerationInput` | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L32) |
| `CandidateOstfpMigration` | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1172) |
| `CandidateRenderDependency` | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L363) |
| `ConversionResult` | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L682) |
| `CoreInspection` | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L20) |
| `CoreInterchangeInspection` | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L17) |
| `CoreLyricWindow` | 将所选唱段连同歌词发送给另一个编辑器。 | 获取音符（含无歌词音符）、对齐组以及按单元 ID 索引的歌词文本。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2026) |
| `CoreMeterPoint` | ▁我想展示一组拍打和拍打 | 得到原始的Tick,刺激和保存的push组。 | [_core_time_map.py](../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L21) |
| `CoreMigrationSource` | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L756) |
| `CoreNotePlacement` | 指定音高以及在全曲中的起止位置 | 指定 MIDI 音高、整数源 Tick 范围和音符 ID。 | [_note_staging.py](../../../../sdk/python/src/ostf_sdk/_note_staging.py#L13) |
| `CoreResourceStructureDiagnostic` | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L231) |
| `CoreResourceStructureInspection` | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L237) |
| `CoreSongReferenceInspection` | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L32) |
| `CoreSourceFramePosition` | 查看接近半帧的音频事件最终放在哪一帧 | 保存 Source Tick 和约分后的分数，恰好半帧时舍入到偶数。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1794) |
| `CoreSourceTickPosition` | 找出音频事件对应的精确 Tick | 返回音频帧，并以分子和分母字符串表示精确源 Tick。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1872) |
| `CoreSpecialTrackReferenceInspection` | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L92) |
| `CoreSubtitleEditPreview` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L213) |
| `CoreSubtitlePresenceEditPreview` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L222) |
| `CoreTakeGroupDiagnostic` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1526) |
| `CoreTakeGroupInspection` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1532) |
| `CoreTempoMeterMap` | ▁我想在同一个时间轴上 列出节奏和点 | 读取PPQ,两个独立的地图以及每个度量的起始和长度. | [_core_time_map.py](../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L31) |
| `CoreTempoPoint` | ▁我想得到保存的节点的 BPM▁不出错 | 原试题和季度试题 notesBPMget 默认分钟数。 | [_core_time_map.py](../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L12) |
| `CoreTitleEditPreview` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L157) |
| `CoreVisitNote` | 区分同一谱面音符的多次演奏。 | 用 Visit ID 和演奏位置区分各次出现，并通过 note 追溯原片段、音符 ID 及编辑前区间。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1926) |
| `CoreVocalReferenceInspection` | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L72) |
| `CoreWindowAlignment` | 显示一个音节在哪几个音符上延唱。 | 获取原始音符及单元 ID 列表，包括区间外的音符，并读取可选的声部 ID。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2016) |
| `CoreWindowMidiEvent` | 按类型查看同时发生的操作，核对作者写入的通道及目标音符。 | 获得源 tick、片段内偏移、该类型的原始数值及已写入的通道、顺序与目标音符 ID。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2150) |
| `CoreWindowNote` | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1827) |
| `CoreWindowPhoneme` | 把作者写入的音素及原始时刻交给其他编辑器。 | 读取符号、音标体系、单元 ID、可选音符 ID、时间及指定的同刻顺序。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2074) |
| `DRAFT_VST3_TOOL_DISCOVERY_ID` | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) |
| `Diagnostic` | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 | [__init__.py](../../../../sdk/python/src/ostf_sdk/__init__.py#L75) |
| `DraftAdoptionCheckpoint` | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 | [_native_adoption.py](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L26) |
| `DraftAudioModelDeferredRender` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3803) |
| `DraftAudioModelDiagnostic` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3795) |
| `DraftAudioModelValidation` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3811) |
| `DraftAudioRenderMigrationDiagnostic` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L565) |
| `DraftAudioRenderMigrationValidation` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L573) |
| `DraftAudioRenderMigrationVerification` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L533) |
| `DraftAudioRenderProvenanceDiagnostic` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L813) |
| `DraftAudioRenderProvenanceHop` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L808) |
| `DraftAudioRenderProvenanceInspection` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L819) |
| `DraftAudioRenderProvenanceLimits` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L800) |
| `DraftBoundTrackFreeze` | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L40) |
| `DraftCandidateRenderDependencies` | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L374) |
| `DraftCandidateRenderReplacementVerification` | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L417) |
| `DraftCandidateReportReissueError` | 查明为何无法为替换后的候选重新签发报告。 | 调用方可区分阻碍重新签发的错误。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L576) |
| `DraftClipVelocityEdit` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22) |
| `DraftCoreBaselineProjection` | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1006) |
| `DraftCoreNoteSplitOutput` | 分割音符后，在保存前对比编辑前后的独立乐谱。 | 查看分割前原件、分割后输出及重新读取的检查结果。 | [_tool_note_split.py](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14) |
| `DraftCoreVelocityOutput` | 保存独立乐谱前复核力度编辑结果。 | 可查看原件与更新字节，以及重新读取新乐谱的检查结果。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50) |
| `DraftDspFallbackReplacement` | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 | [_dsp_fallback_replacement.py](../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L12) |
| `DraftEvidenceVerification` | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 | [_native_evidence.py](../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L45) |
| `DraftGenerationArtifacts` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L127) |
| `DraftGenerationCandidate` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L355) |
| `DraftGenerationOutcomeVerification` | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L161) |
| `DraftGenerationRequestVerification` | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L98) |
| `DraftGlobalMixBatchPreview` | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 | [_tool_global_batch.py](../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L28) |
| `DraftGlobalMixInventory` | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 | [_tool_global_inventory.py](../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L86) |
| `DraftGlobalMixParameterQuery` | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 | [_tool_global_inventory.py](../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L261) |
| `DraftGlobalMixParameterSelection` | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 | [_tool_global_inventory.py](../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L290) |
| `DraftHistoryProjectInspection` | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L410) |
| `DraftHistorySnapshotInspection` | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L461) |
| `DraftOstfpBaselineCompanionBlocker` | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1380) |
| `DraftOstfpBaselineCompanionInspection` | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1390) |
| `DraftOstfpBaselineProjection` | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1368) |
| `DraftOstfpBlockedCompanion` | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1432) |
| `DraftOstfpBlockedCompanionExtraction` | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1439) |
| `DraftOstfpScaleHost` | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 | [_tool_scale_host.py](../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) |
| `DraftOstfpScaleSelection` | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 | [_tool_scale_host.py](../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20) |
| `DraftOstfpScaleSnapshot` | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 | [_tool_scale_host.py](../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14) |
| `DraftOstfpTrackFreezeInspection` | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L48) |
| `DraftScaleContext` | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 | [_tool_scale.py](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20) |
| `DraftSessionSnapshotVerification` | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L251) |
| `DraftTimeMapEvaluation` | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 | [_native_time_map.py](../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L15) |
| `DraftToolParameter` | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 | [_tool_parameter_catalog.py](../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L62) |
| `DraftToolParameterBlock` | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 | [_tool_parameter_proposal.py](../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L11) |
| `DraftToolParameterCatalog` | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 | [_tool_parameter_catalog.py](../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L70) |
| `DraftToolParameterDecision` | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 | [_tool_parameter_proposal.py](../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L19) |
| `DraftTrackFreezeInspection` | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L34) |
| `DraftTrackFreezeRecordInspection` | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L24) |
| `DraftTrackFreezeStaging` | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L55) |
| `DraftTrackUnfreezeAllStaging` | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L69) |
| `DraftTrackUnfreezeStaging` | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L62) |
| `DraftVelocityChange` | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) |
| `EditionOstfpValidationReport` | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 | [_edition_ostfp_validation.py](../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L22) |
| `EfficientBlobChunk` | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452) |
| `EfficientBlobRequest` | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442) |
| `EfficientCheckpointRecord` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [_efficient_checkpoint_storage.py](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10) |
| `EfficientCheckpointStorage` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [_efficient_checkpoint_storage.py](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) |
| `EfficientCheckpointWrite` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [_efficient_checkpoint_storage.py](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16) |
| `EfficientCommitHost` | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 | [_efficient_commit.py](../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) |
| `EfficientCommitReceipt` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [_efficient_commit.py](../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18) |
| `EfficientCommitRequest` | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608) |
| `EfficientCommitResult` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618) |
| `EfficientFragmentRequest` | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633) |
| `EfficientFragmentResponse` | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803) |
| `EfficientInventoryRequest` | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31) |
| `EfficientProposalInspection` | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034) |
| `EfficientProposalResources` | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399) |
| `EfficientProposalStatus` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532) |
| `EfficientStatusDiagnostic` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524) |
| `EfficientTransactionRequest` | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493) |
| `EfficientTransactionSnapshot` | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 | [_efficient_transactions.py](../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18) |
| `EfficientTransactionStore` | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 | [_efficient_transactions.py](../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) |
| `ExternalOstfSession` | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 | [_external_session.py](../../../../sdk/python/src/ostf_sdk/_external_session.py#L13) |
| `FragmentSelector` | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624) |
| `FullProjectInventory` | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168) |
| `GenerationCancellationReply` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2212) |
| `GenerationCandidateBinding` | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L336) |
| `GenerationCandidateCorrelation` | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2292) |
| `GenerationCandidateDiagnostic` | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1394) |
| `GenerationCapabilities` | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1650) |
| `GenerationClientJob` | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2444) |
| `GenerationDiagnosticNotice` | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2392) |
| `GenerationJobHistory` | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2325) |
| `GenerationJobProgress` | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1447) |
| `GenerationJobSnapshot` | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1455) |
| `GenerationJobUpdate` | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1475) |
| `GenerationOfferCorrelation` | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1665) |
| `GenerationProjectArtifactInspection` | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L39) |
| `GenerationProviderCandidateResult` | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2649) |
| `GenerationProviderCheckpoint` | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2472) |
| `GenerationProviderJob` | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2464) |
| `GenerationProviderJobStateResult` | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2806) |
| `GenerationProviderSubmitResult` | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2588) |
| `GenerationStatusReply` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2254) |
| `GenerationSubmission` | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1468) |
| `GenerationSubmissionDecision` | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1492) |
| `GenerationSubmissionLedger` | 处理重复发送的生成请求。 | 根据受理历史及判定，将本次提交与先前提交关联起来。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1498) |
| `GenerationSubmitBinding` | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L95) |
| `HarmonyCandidate` | 修改乐曲前审核和弦 | 获得与明确基础乐曲和请求对应的候选和弦。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L80) |
| `HarmonyCoreOutput` | 检查生成前后的乐曲 | 获得原始字节、添加和声后的字节、检查结果及候选。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L88) |
| `HarmonyGeneratedChord` | 显示和弦名称与保存位置 | 读取 Core 格式的 ID、开始位置、时长、根音和音程。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L65) |
| `HarmonyGenerationContext` | 让 Provider 核对请求的调性、拍号、小节位置和终止式。 | 提供原始字节标识、调性、PPQ、范围、固定拍号、终止式和种子。可区分小节时长相同的 3/4 拍与 6/8 拍。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L42) |
| `HarmonyGenerationRequest` | 指定调性、起点、保护区间和终止方式 | 请求大调、自然小调或和声小调的四小节候选。用种子选择可重复的和弦走向。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L31) |
| `HarmonyProvider` | 在同一生成流程使用规则引擎或外部 Provider | 可替换从通用输入返回四个级数的函数。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L61) |
| `HarmonyProviderResult` | 标识引擎和候选和弦级数 | 传入引擎 ID、版本和按小节排列的四个级数。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L55) |
| `HistoricalGenerationCandidate` | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L156) |
| `HistoricalGenerationContext` | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L138) |
| `HistoricalGenerationRequest` | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L148) |
| `InventoryBindingEvidence` | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120) |
| `InventoryMember` | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103) |
| `InventoryMemberAvailability` | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114) |
| `LiteCollapseError` | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L472) |
| `LiteCollapseIssue` | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L463) |
| `LiteCollapseReason` | 向作者解释乐谱中哪些部分无法转为 Lite。 | 查看无法表达的元素及原因，据此决定是否交付 Core 乐谱。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L459) |
| `LiteConversionLocations` | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L28) |
| `LiteCoreConversion` | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L34) |
| `LiteExpansion` | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L16) |
| `LiteOmittedSongField` | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L65) |
| `LiteWindowNote` | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 | [_lite_note_window.py](../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L8) |
| `MelodyCandidate` | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L72) |
| `MelodyCoreOutput` | 我想同时查看生成结果和原 Core | 获得输入、更新后的 Core、检查结果与已验证的候选。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L80) |
| `MelodyGeneratedNote` | 我想在应用旋律之前查看音符位置与音高 | 查看采用片段内 Tick 和 MIDI 音高的音符候选。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L57) |
| `MelodyGenerationContext` | 我想让生成器读取源身份和允许的音高 | 获得位置、三个允许的音高、PPQ 和源 Core 身份。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L33) |
| `MelodyGenerationRequest` | 我想指定旋律的片段、位置和音区 | 传入轨道、片段、小节、MIDI 根音、可选力度和保护范围。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L22) |
| `MelodyProvider` | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L53) |
| `MelodyProviderResult` | 我想让自定义生成器选择小节中的四个音符 | 返回四个允许的音高索引和生成器身份。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L47) |
| `MigratedGenerationContext` | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L256) |
| `MigratedGenerationRequest` | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L345) |
| `MigratedReproducibilitySubject` | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1320) |
| `MusicXmlInitialTempoPreview` | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 | [_musicxml_tempo.py](../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L20) |
| `MusicXmlOstfpRepeatPreview` | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 | [_musicxml_repeat_package.py](../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L21) |
| `MusicXmlRepeatPreview` | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 | [_musicxml_repeat.py](../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L31) |
| `MusicXmlTempoError` | 确定 MusicXML 速度导入失败的原因 | 通过代码区分无效输入、预览后的变更和速度冲突。 | [_musicxml.py](../../../../sdk/python/src/ostf_sdk/_musicxml.py#L18) |
| `MusicalSnapshotProjection` | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 | [_musical_snapshot.py](../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L11) |
| `NativeCoreMigration` | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L908) |
| `NativeHistoryEntry` | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 | [_native_history.py](../../../../sdk/python/src/ostf_sdk/_native_history.py#L17) |
| `NativeHistoryValidation` | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 | [_native_history.py](../../../../sdk/python/src/ostf_sdk/_native_history.py#L27) |
| `NativeOstfpMigration` | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1048) |
| `NativeOstfpMigrationPlan` | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L39) |
| `OstfpAudioCropCheck` | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L367) |
| `OstfpAudioSelectionDiagnostic` | 检查已采纳 take 的裁切、增益和淡入淡出是否偏移。 | 借助候选区域与输出区域的比对状态、ID 和预期帧范围定位原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L237) |
| `OstfpAudioTakeGroupValidation` | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5229) |
| `OstfpAudioVisitGroup` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L289) |
| `OstfpAudioVisitInspection` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L379) |
| `OstfpAudioVisitSegment` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L296) |
| `OstfpAudioVisitSlice` | 在反复或跳转时确定实际播放哪条 take 的哪一段。 | 将 Visit 区间对应回原谱，追踪实际选用的 comp 和素材范围。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L352) |
| `OstfpAutomationValue` | 显示播放光标位置应使用的参数值。 | 将控制轨、控制目标、值的来源及求值结果对应起来。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L403) |
| `OstfpCoreResourceStructureDiagnostic` | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3581) |
| `OstfpCoreResourceStructureInspection` | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3636) |
| `OstfpDocumentBytes` | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5293) |
| `OstfpFitAudioRegionFrame` | 将 fit 区段的播放位置映射到波形游标 | 以分数读取精确素材帧位置，同时查看保存的音高策略。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1814) |
| `OstfpFitPhase` | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L344) |
| `OstfpFixedVisitEvents` | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L558) |
| `OstfpFixedVisitGate` | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L495) |
| `OstfpFixedVisitMidiEvent` | 调度跨越有限 Visit 边界的 MIDI 音符和事件。 | 将 Visit 内的起音、止音和离散事件对应到原始轨道、片段与音符。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L507) |
| `OstfpFrameFraction` | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L305) |
| `OstfpGenerationReissuePlan` | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L166) |
| `OstfpInspection` | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L629) |
| `OstfpInterchangeOriginal` | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3552) |
| `OstfpLimits` | 限制打开大型项目时的内存用量。 | 由调用方指定归档大小、成员数和解压量等可接受上限。 | [_zip.py](../../../../sdk/python/src/ostf_sdk/_zip.py#L12) |
| `OstfpLiveAudioInspection` | 演奏时按手动指定或激活顺序等条件选择 take。 | 提供实时选择条件，查看生效的 comp、区域及回退选择的原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L391) |
| `OstfpManifestAssetStructureInspection` | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3586) |
| `OstfpManifestStructureInspection` | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3604) |
| `OstfpMidiEntryOrder` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L530) |
| `OstfpMidiEntryProgram` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L550) |
| `OstfpMidiEntryState` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L539) |
| `OstfpMidiEntryWarning` | 跳转到曲中某处时，确定 MIDI 音色和控制器的初始状态。 | 查看进入位置的事件顺序、音色库、程序号、延续值和不确定项。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L516) |
| `OstfpMigrationEvidence` | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L94) |
| `OstfpMigrationEvidenceBinding` | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L75) |
| `OstfpMigrationEvidenceExtraction` | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L102) |
| `OstfpMigrationEvidenceResource` | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L82) |
| `OstfpMigrationSource` | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5261) |
| `OstfpNativeAudioRegionPlacement` | 按原始素材和精确时间放置保存的区域 | 读取所引用的音频、裁剪范围、采样率以及精确的起止位置。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1827) |
| `OstfpNativePhase` | 从音频区域中段播放时，计算应从原素材何处读取。 | 保留起止相位及小数帧，据此决定边界取整和素材末端的处理方式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L333) |
| `OstfpNativeSidechainBindingStatus` | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L590) |
| `OstfpNativeSidechainPort` | 检查已保存侧链是否匹配宿主观察到的端口 | 比较设备和插件标识、端口 ID 与声道数，以区分不匹配的原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L580) |
| `OstfpNativeStateInspection` | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L261) |
| `OstfpPlanSourceTick` | 查找重复或跳转时输出帧在原曲中的位置 | 确定 Visit 和区段，并取得未取整的原始源节拍。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1804) |
| `OstfpPlaybackAtInspection` | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L467) |
| `OstfpPlaybackAtRegion` | 显示指定 tick 的候选区域及静音状态。 | 追踪该位置的选择和路由，判断区域或通道是否参与播放。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L413) |
| `OstfpPlaybackDeviceState` | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L424) |
| `OstfpPlaybackInspection` | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L251) |
| `OstfpPlaybackNativeState` | 找到恢复插件已保存状态所需的素材。 | 核对设备与状态素材的对应和可用性，再交给合适的宿主。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L431) |
| `OstfpPlaybackRegionInspection` | 列出歌曲各区域预定使用的音频素材。 | 根据保存的素材选择及问题位置确定可播放区域。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L210) |
| `OstfpPlaybackRouteAt` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L441) |
| `OstfpPlaybackRoutingAt` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L460) |
| `OstfpPortableDeviceInspection` | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L169) |
| `OstfpPortableRoutingInspection` | 检查以 Portable DSP 运行设备所需的图及连接。 | 查看输出节点、资源引用及所需侧链，为运行作准备。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L161) |
| `OstfpPrefixInspection` | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 | [_ostfp.py](../../../../sdk/python/src/ostf_sdk/_ostfp.py#L13) |
| `OstfpProductionDeviceSlot` | 按保存的顺序和状态显示混音器效果链。 | 查看设备启用、旁通状态及各槽位指定的插件和保存状态。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L613) |
| `OstfpProductionHostExtension` | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6877) |
| `OstfpProductionRoute` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L181) |
| `OstfpProductionRoutingInspection` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L196) |
| `OstfpProductionRoutingIssue` | 追踪某个通道到主输出的音频路径。 | 沿输入、输出连接核对路由，定位缺失的路径和发现的问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L190) |
| `OstfpProductionSidechain` | 读取已保存的侧链来源、增益和声像 | 通过连接 ID 读取来源声道及声像、目标设备和端口、增益、取样点和静音设置。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L594) |
| `OstfpRenderAlternativeInspection` | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L269) |
| `OstfpResourceMetadataIssue` | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L130) |
| `OstfpResourceStructureInspection` | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3654) |
| `OstfpResourceUseInspection` | 查明图或附属文档引用的素材为何不可用。 | 追查引用来源、目标资源、解析状态及元数据问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L134) |
| `OstfpScoreSubtitleEditPreview` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5427) |
| `OstfpScoreSubtitlePresenceEditPreview` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5432) |
| `OstfpScoreTitleEditPreview` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5422) |
| `OstfpScoreTitleImpact` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5398) |
| `OstfpSidechainInspection` | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L152) |
| `OstfpSoloInspection` | 检查独奏或侧链下仍然生效的信号路径。 | 查看选中的音源通道、侧链连接及启用状态。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L452) |
| `OstfpStoredRenderersInspection` | 缺少插件时查找已保存的替代渲染。 | 核对素材声明对应的设备或区域及可用状态。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L283) |
| `OstfpValidationReport` | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3683) |
| `OstfpVelocityEditReview` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6830) |
| `OstfpVelocityEditReviewError` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6836) |
| `OstfpVelocityEditScope` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6843) |
| `OstfpVisitPlaybackInspection` | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L570) |
| `OstfpVisitScoreTrackInspection` | 判断同一小节重奏时各轨道是否发声。 | 结合同次 Visit 的实现方式、独奏状态和主输出路由判断。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L481) |
| `PCM_WAVE_S16LE_DECODER` | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1058) |
| `PCM_WAVE_S24LE_DECODER` | 标记读取 WAVE 录音所用的解码器 | 将对应位深的标识符写入 decodedAudio.decoderDescription。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1059) |
| `PcmComparisonUnavailableError` | 说明两段录音无法比较的原因 | 可查看采样率、声道数或比较帧数的哪一项不一致，以及两个输入的各自取值。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1075) |
| `PhraseCandidate` | 应用前比较三个候选 | 查看原始 Core 标识和各声部候选。 | [_phrase_generation.py](../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L33) |
| `PhraseCoreOutput` | 检查原始数据和合并编辑后的 Core | 获取待保存的 Core、原始输入、检查结果和已核对的乐句。 | [_phrase_generation.py](../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L42) |
| `PhraseGenerationRequest` | 为同一小节选择三个生成目标 | 合并不同轨道上的旋律、贝斯与节奏请求。 | [_phrase_generation.py](../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L18) |
| `PhraseProviders` | 仅替换一个声部的生成器 | 只为所选声部提供 Provider，其他声部使用内置生成器。 | [_phrase_generation.py](../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L26) |
| `ProductionWaveEvidenceReview` | 在绑定 WAV 前将已审查项目保存在历史中 | 指定历史保存位置和新证据 ID，并从历史中恢复编辑前的证据。 | [_production_audio.py](../../../../sdk/python/src/ostf_sdk/_production_audio.py#L20) |
| `ProjectSyncClient` | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 | [_tool_project_sync.py](../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L120) |
| `ProjectSyncHost` | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 | [_tool_project_sync.py](../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) |
| `ProjectSyncSnapshot` | 希望在外界的 Harmony 等,以相同的修改重新阅读。 | 接收订阅ID和修改相关的阅读专用视图。 | [_tool_project_sync.py](../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) |
| `ProjectTransferInventory` | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162) |
| `RestoredDraftMigrationSource` | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L429) |
| `RhythmCandidate` | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L76) |
| `RhythmCoreOutput` | 查看鼓点变更前后与候选核对结果 | 获取原始输入、修改后的 Core、检查结果和已核对候选。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L84) |
| `RhythmGeneratedNote` | 应用前预览鼓点位置和音色槽位 | 查看候选音符的起点、时长和 Sound Slot ID。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L61) |
| `RhythmGenerationContext` | 向外部 Provider 提供节奏选区和音色槽位 | 传入原 Score 标识、时间位置、鼓组 ID 和允许的槽位 ID。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L30) |
| `RhythmGenerationRequest` | 选择鼓点片段、小节、鼓组与槽位 | 传入轨道、片段、鼓组 ID、三个 Sound Slot ID 和开始位置。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L16) |
| `RhythmHit` | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L44) |
| `RhythmProvider` | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L57) |
| `RhythmProviderResult` | 使用另一个生成器选择鼓组击打位置 | 为每次击打返回八分音符位置和槽位索引。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L51) |
| `SDK_VERSION` | 确认当前安装并运行的 SDK 版本。 | 读取正在运行的 SDK 版本；支持的 OSTF 文档版本见能力声明。 | [__init__.py](../../../../sdk/python/src/ostf_sdk/__init__.py#L7) |
| `ScoreProjection` | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1346) |
| `SdkError` | 按读取失败原因分别处理错误。 | 用稳定的诊断码区分超过上限、输入无效等错误，决定如何说明或重试。 | [__init__.py](../../../../sdk/python/src/ostf_sdk/__init__.py#L82) |
| `SqliteEfficientCheckpointStorage` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [_efficient_checkpoint_sqlite.py](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L12) |
| `ToolAgreement` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24) |
| `ToolCapabilities` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19) |
| `ToolOperation` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13) |
| `ToolProposalRequest` | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29) |
| `TransportBlock` | ▁我想得到回放的处理结果 | ▁您可以检查读取区和无声帧的数量,以及下面的回放状态. | [_core_transport.py](../../../../sdk/python/src/ostf_sdk/_core_transport.py#L9) |
| `UnboundOstfpResource` | 根据文档资源 ID 找到包内素材。 | 按所属文档、资源类型和 ID 追踪绑定，识别未解析的资源。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L122) |
| `add_candidate_production_host_extension` | 在已有制作会话中保存新的宿主扩展设置。 | 得到已在受支持 Production 文档中添加扩展的包。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7147) |
| `add_core_subtitle` | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L275) |
| `add_ostfp_score_subtitle` | 为尚未设置副标题的乐谱添加副标题。 | 得到添加了副标题的乐谱或项目字节。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6615) |
| `adopt_draft_dsp_fallback_replacement` | 采纳使用 DSP 替代渲染的生成候选。 | 核对备用素材及其绑定，再继续受支持的采纳操作。 | [_native_adoption.py](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L101) |
| `adopt_draft_generation_candidate` | 将已检查的生成候选采纳到项目中。 | 核对采纳条件并取得采纳后的状态。仅需检查时使用验证操作。 | [_native_adoption.py](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L66) |
| `adopt_draft_render_replacement_candidate` | 将旧渲染替换为已核实的候选。 | 取得受支持渲染替换的采纳状态。 | [_native_adoption.py](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L81) |
| `advance_efficient_proposal_status` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) |
| `append_candidate_history_snapshot` | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L484) |
| `append_candidate_history_snapshot_and_reissue_evidence` | 保存可恢复当前项目的检查点。 | 将输入 ZIP 保存为带名称的历史。涉及证据重发的操作也会更新关联资料。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3898) |
| `assemble_efficient_blob` | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) |
| `assess_ostfp_native_restore` | 在另一宿主恢复插件保存状态前检查条件 | 检查原始 OSTFP、设备、渲染器和保存状态，返回拒绝原因或下一项所需检查。 | [_ostfp_native_restore.py](../../../../sdk/python/src/ostf_sdk/_ostfp_native_restore.py#L10) |
| `attach_baseline_generation_context` | 将已创建的 5.4 生成 Context 随项目交付。 | 得到包含指定 Context 的包，供其他应用重新读取。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L428) |
| `attach_draft_package_evidence` | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3865) |
| `attach_draft_session_snapshot` | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L324) |
| `author_baseline_generation_context` | 向 5.4 生成服务明确本次输入的歌曲。 | 创建绑定到指定歌曲快照的 Context 文档。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L392) |
| `author_baseline_prepared_session` | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L755) |
| `author_baseline_projection_provenance` | 向第三方说明 5.4 投影资料的来源。 | 重现投影后，创建记录其与原始字节对应关系的外部报告。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1764) |
| `author_draft_evidence` | 把证据随项目交付，并注明它对应哪份资料。 | 将证据绑定到指定资料，加入包时声明其角色。 | [_native_evidence.py](../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L14) |
| `author_draft_generation_candidate` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L600) |
| `author_draft_generation_outcome` | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L132) |
| `author_draft_generation_request` | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L17) |
| `author_draft_session_snapshot` | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L27) |
| `author_migrated_generation_context` | 将迁移后的歌曲用作新生成请求的输入。 | 创建已同旧快照核对的新 Context。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L263) |
| `author_migrated_generation_request` | 为迁移后的 Context 签发生成请求。 | 分别保留新 Request 及其与旧请求的谱系关联。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L352) |
| `author_migrated_reproducibility_subject` | 文件换版后继承其可复现性记录。 | 在历史中保留旧观测，对新对象签发标为尚未验证的声明。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1327) |
| `bind_ostfp_production_wave` | 重新使用包内未绑定的原始 WAV | 核对原始 ZIP 和 WAV 后，获得新增 Manifest 素材绑定且保留 Production 引用的 OSTFP。 | [_production_audio.py](../../../../sdk/python/src/ostf_sdk/_production_audio.py#L65) |
| `check_draft_tool_parameter_proposal` | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 | [_tool_parameter_proposal.py](../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L45) |
| `check_efficient_proposal_resources` | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) |
| `check_implementation_offer` | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1403) |
| `clear_ostfp_audio_visit_comp_selection` | 让某个 Visit 恢复使用 Take Group 的默认 Comp | 生成移除一个 Visit 覆盖的保存候选，保留其他 Visit 的选择。 | [_production_audio.py](../../../../sdk/python/src/ostf_sdk/_production_audio.py#L158) |
| `collapse_to_lite` | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L493) |
| `commit_baseline_session_state_event` | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 | [_baseline_session_storage.py](../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) |
| `commit_generation_provider_candidate` | 将服务返回的生成候选记录到任务。 | 取得提交结果，并交付关联到请求的候选。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2657) |
| `commit_generation_provider_job_state` | 在生成服务中提交进度或结束状态。 | 取得已提交的状态更新，以供后续查询。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2813) |
| `commit_generation_provider_submit` | 记录生成服务已受理的请求。 | 取得已提交的受理结果，供之后查询任务。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2595) |
| `compare_candidate_frame_duration_limit` | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1851) |
| `compare_candidate_source_duration_limit` | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1831) |
| `compare_draft_visit_duration_limit` | 检查一段演奏是否符合生成请求的时长限制。 | 可按受支持的时间轴，用帧、原谱区间或演奏 Visit 的长度核对限制。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1869) |
| `convert_core_to_lite` | 把常规乐谱转成较小的 Lite 文件来分享。 | 仅对可重新展开还原逻辑内容的乐谱取得 Lite。按 Core 值或文件字节选择对应接口。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L53) |
| `convert_core_to_lite_result` | 在应用中显示 Core 到 Lite 的转换结果 | 区分完整转换、含获准省略的部分转换和拒绝，并通过现有报告定位损失和拒绝。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L690) |
| `convert_lite_to_core` | 把 Lite 歌曲作为 Core 文件交给其他 DAW。 | 识别原始 Lite 与转换结果，并保存 Core 的输出字节。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L42) |
| `convert_ostfp_to_lite` | 检查是否能将包内乐谱作为 Lite 交付。 | 明确指定外层包的处理后尝试转换，同时保留原项目标识。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L123) |
| `convert_ostfp_to_lite_result` | 查看 OSTFP 转换为 Lite 时无法保留的内容 | 获取转换结果和原始归档身份。拒绝时可区分 Manifest 和内部 Score 的问题。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L704) |
| `correlate_generation_candidate` | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2298) |
| `correlate_generation_offer` | 检查服务提供的条件是否符合请求。 | 根据能力匹配结果选择请求接收方。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1742) |
| `create_generation_exchange_ai_adapter` | 通过共用的 AI 连接发送已批准的 Generation Exchange 请求。 | 创建适配器，发送固定的 Submit 并关联同一请求的状态与取消。 | [_generation_ai_adapter.py](../../../../sdk/python/src/ostf_sdk/_generation_ai_adapter.py#L20) |
| `describe_capabilities` | 应用启动时查询 SDK 支持哪些音乐编辑或交换操作。 | 以 UTF-8 取得当前语言实现声明的操作及适用条件。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L21) |
| `encode_draft_scale_context` | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 | [_tool_scale.py](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L76) |
| `encode_draft_tool_proposal_request` | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) |
| `evaluate_draft_core_time_map` | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 | [_native_time_map.py](../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L63) |
| `evaluate_draft_ostfp_time_map` | 将草案乐谱或项目中的位置换算到另一时间坐标。 | 计算保存的时间映射并取得对应坐标；按独立乐谱或项目包选择入口。 | [_native_time_map.py](../../../../sdk/python/src/ostf_sdk/_native_time_map.py#L72) |
| `expand_lite` | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L355) |
| `expand_lite_bytes` | 在读取 Core 的应用中使用精简和弦谱或旋律。 | 得到将小节与和弦展开为 tick 区间的 Core 乐谱。字节输入接口还保留原始 Lite 数据。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L21) |
| `export_notation_multi_measure_rests` | 导出前检查多小节休止符 | 返回迁移后的候选乐谱，未经许可不输出会丢失显示信息的版本。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1393) |
| `extract_draft_ostfp_baseline_blocked_companions` | 以原始状态保留无法投影到 5.4 的附属文档。 | 取出无法投影的成员和原始 ZIP 标识。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1447) |
| `extract_ostfp_interchange_original` | 提取导入时保留的外部格式原件。 | 获取指定来源资料的字节和标识，保留其原始媒体格式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3560) |
| `extract_ostfp_migration_evidence` | 确定哪些既有证据需随迁移重新签发。 | 核对原资料、引用与素材的对应关系，提取 5.4 中记录的证据。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L107) |
| `extract_ostfp_migration_review_companions` | 保留迁移后需要人工复核的附属资料。 | 在重新绑定引用前，按原始字节提取相应的 5.4 成员。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1457) |
| `generate_bass` | 在所选片段中提议一小节贝斯 | 根据指定根音与和弦五度音获得一个二分音符和两个四分音符。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L106) |
| `generate_harmony` | 离线为四个空小节提出和弦进行 | 在明确的大调中得到四个和弦，注入的 Provider 使用相同的 Core 表示。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L229) |
| `generate_melody` | 我想在已有空片段中生成一小节旋律候选 | 按所选和弦与音区返回四个四分音符候选。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L261) |
| `generate_phrase` | 在同一小节中提议三个声部 | 获取绑定到同一原始 Core 的旋律、贝斯与节奏候选。 | [_phrase_generation.py](../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L69) |
| `generate_rhythm` | 用选定鼓组生成一小节节奏 | 指定底鼓、军鼓和镲片槽位并获得候选音符。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L162) |
| `identify_bytes` | 识别从其他应用收到的确切字节。 | 可比较 SHA-256 摘要；成果物标识还包含总字节数。 | [__init__.py](../../../../sdk/python/src/ostf_sdk/__init__.py#L162) |
| `initialize_baseline_session_history` | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 | [_baseline_session_storage.py](../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) |
| `initialize_draft_adoption` | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 | [_native_adoption.py](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L59) |
| `insert_ostfp_device_automation_point` | 在空闲 Source Tick 上添加设备阶跃自动化点。 | 核对原始 ZIP 后，在指定位置添加归一化值，保留现有点并返回 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7441) |
| `inspect_baseline_session_state_event` | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L452) |
| `inspect_bound_inventory` | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) |
| `inspect_candidate_audio_comp_selection` | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7063) |
| `inspect_candidate_generation_input` | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L42) |
| `inspect_core` | 显示独立乐谱的基本信息，同时保留原始数据。 | 读取受支持 Core 乐谱的曲名、版本、PPQ 和未经修改的字节序列。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L28) |
| `inspect_core_migration_source` | 迁移旧版 Score 前查找阻碍项。 | 可查看原件、版本、素材声明及阻碍迁移的条目。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L769) |
| `inspect_draft_audio_render_provenance` | 追溯多次迁移后的音频渲染来源。 | 在指定的历史搜索上限内追溯来源，查看已核实的环节和诊断信息。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L828) |
| `inspect_draft_candidate_render_dependencies` | 采纳生成的渲染前检查其依赖哪些素材和文档。 | 列出候选所引用的依赖，据此确定验证输入。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L397) |
| `inspect_draft_core_comp_note_links` | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) |
| `inspect_draft_history_project` | 打开项目历史中保存的 5.4 资料。 | 可为历史 ZIP 另设大小上限并检查内容。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L416) |
| `inspect_draft_history_snapshot` | 从历史中重新打开编辑前的草案项目。 | 指定所需快照并检查其中内容。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L466) |
| `inspect_draft_ostfp_baseline_companions` | 降到 5.4 前检查哪些附属文档可随之迁移。 | 识别阻碍投影的文档及原因。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1421) |
| `inspect_draft_ostfp_track_freezes` | 检查已保存的冻结是否与播放区间匹配 | 核对 Manifest 引用、内嵌 PCM 的实际帧数与从速度计算的帧数，并返回不匹配项。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L164) |
| `inspect_draft_track_freezes` | 在 DAW 中显示已保存的冻结状态并检查断开的引用 | 获取冻结轨道、素材 ID、结束 tick，以及过期的 Score 或素材声明的问题。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L98) |
| `inspect_edition_generation_context` | 确定生成任务输入前，核对文档与歌曲。 | 检查指定版本的生成 Context 或输入绑定，识别被引用的歌曲。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L506) |
| `inspect_edition_ostfp` | 连同关联文档打开正式 6.0 项目。 | 检查 Manifest 2.0.0 与受支持文档的绑定后访问项目。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L4136) |
| `inspect_efficient_blob_chunk` | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) |
| `inspect_efficient_blob_request` | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) |
| `inspect_efficient_commit_request` | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) |
| `inspect_efficient_commit_result` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) |
| `inspect_efficient_fragment_request` | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) |
| `inspect_efficient_fragment_response` | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) |
| `inspect_efficient_inventory_request` | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) |
| `inspect_efficient_inventory_response` | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) |
| `inspect_efficient_proposal` | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) |
| `inspect_efficient_proposal_status` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) |
| `inspect_efficient_transaction_request` | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) |
| `inspect_generation_cancellation_reply` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2220) |
| `inspect_generation_candidate_binding` | 核对候选编曲是否来自预期的任务。 | 读取候选标识，检查其与原请求及任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1338) |
| `inspect_generation_capabilities` | 选择可接收生成请求的服务。 | 读取服务商声明的功能和支持条件。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1707) |
| `inspect_generation_client_job` | 从客户端或生成服务跟踪任务。 | 处理状态和回复时保持请求与任务的对应关系。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2449) |
| `inspect_generation_diagnostic` | 向用户显示生成失败或候选问题。 | 读取通知或候选关联的诊断，与相应任务或候选一起展示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2401) |
| `inspect_generation_job_history` | 追踪生成任务的状态变更。 | 按记录查看状态转换、中途更新和最终结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2332) |
| `inspect_generation_job_state` | 在耗时的生成任务中显示进度。 | 读取任务状态、进度与更新信息以供显示。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2161) |
| `inspect_generation_project_artifact` | 检查生成交换引用的项目资料。 | 检查传入资料，以便与候选或请求中的引用比对。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L44) |
| `inspect_generation_status_reply` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2262) |
| `inspect_generation_submission` | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2128) |
| `inspect_generation_submit_binding` | 检查已提交的生成请求引用了哪些内容。 | 追踪提交内容及请求标识，发现与其他请求混淆的情况。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L106) |
| `inspect_implementation_profile` | 查询其他应用声明支持的功能。 | 读取实现配置文件及本地引用，了解可能可用的能力。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L274) |
| `inspect_implementation_profile_evidence` | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L362) |
| `inspect_migrated_generation_lineage` | 追溯当前生成 Context 源自哪个请求和候选。 | 将选中的历史候选与新 Context 的依据关联起来。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L289) |
| `inspect_native_core_candidate` | 按 Core 6.0.0 指定版本读取独立乐谱。 | 核对版本头和支持范围，取得原始字节及基本信息。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L193) |
| `inspect_native_core_draft` | 打开早期实验版 Core 文档。 | 通过对应草案标识的读取入口取得原件及乐谱概览。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L188) |
| `inspect_native_ostfp_candidate` | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L4130) |
| `inspect_native_ostfp_draft` | 按指定候选版或早期草案版打开项目。 | 在相应版本的支持范围内检查内容，并访问原始包及内嵌文档。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3788) |
| `inspect_ostfp` | 查看项目内的乐谱和资源。 | 按版本选择入口，保留原始字节，同时检查内嵌乐谱、成员及资源引用。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3494) |
| `inspect_ostfp_audio_comp_selection` | 改用另一条人声 take 前，找出受影响的渲染。 | 可追踪已保存的 comp ID 以及更换时需复核的渲染引用。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7072) |
| `inspect_ostfp_host_inventory` | 加载前盘点宿主需处理的文档与素材。 | 列出收到的项目内容，由宿主另行获取外部素材。 | [_ostfp_host_inventory.py](../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L8) |
| `inspect_ostfp_migration_source` | 迁移前评估旧版项目。 | 查看原件、乐谱与包版本、文档和素材清单及阻碍项。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5328) |
| `inspect_ostfp_prefix` | 在文件类型识别阶段检查 OSTFP 的起始布局。 | 得到开头 mimetype 与 Manifest 的识别结果；全部成员的一致性需另行验证。 | [_ostfp.py](../../../../sdk/python/src/ostf_sdk/_ostfp.py#L18) |
| `inspect_ostfp_production_host_extension` | 将制作会话的宿主扩展交给兼容的适配器。 | 定位扩展数据及所属文档，由适配器解释其内部格式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6885) |
| `inspect_ostfp_tools_edit_scope` | 请求力度编辑、音阶添加或音符拆分前检查附属文档 | 获取 OSTFP 标识以及每个待审查文档的路径、角色和原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6849) |
| `inspect_ostfp_velocity_edit_scope` | 修改包内音符力度前，找出需要复核的关联文档。 | 可取得目标包的标识，并了解需复核哪些文档及其原因。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6868) |
| `inspect_packaged_observation_availability` | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L447) |
| `inspect_score_performance_plan_route` | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L123) |
| `inspect_supplied_core_resource` | 按 ID 检查收到的文件是否匹配独立 Core 资源 | 读取保存的 URI 与所供字节的哈希；不匹配时返回诊断。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L253) |
| `inspect_supplied_ostfp_external_asset` | 检查另行取得的声音素材是否为项目要求的文件。 | 将宿主已取得的字节与声明比对，由调用方控制外部获取。 | [_ostfp_host_inventory.py](../../../../sdk/python/src/ostf_sdk/_ostfp_host_inventory.py#L46) |
| `interpret_expression_velocity` | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 | [_expression.py](../../../../sdk/python/src/ostf_sdk/_expression.py#L221) |
| `make_efficient_blob_chunk` | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) |
| `make_efficient_commit_result` | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) |
| `make_efficient_proposal` | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) |
| `make_efficient_proposal_status` | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 | [_efficient_transactions.py](../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) |
| `make_full_project_inventory` | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) |
| `make_musical_snapshot_inventory` | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) |
| `matches_migration_history_member` | 核对提取的历史文件是否就是记录的原件。 | 比较声明标识与实际字节，判断是否一致。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L403) |
| `materialize_bass_candidate` | 核对贝斯候选并创建独立 Core | 核对原始 Score 和选区，获得仅向目标片段添加音符的 Core。 | [_bass_generation.py](../../../../sdk/python/src/ostf_sdk/_bass_generation.py#L126) |
| `materialize_harmony_candidate` | 对照基础乐曲核验候选，创建供审核的 Core | 验证范围、候选和原始字节，得到仅扩展和弦数组的新 Core。 | [_music_generation.py](../../../../sdk/python/src/ostf_sdk/_music_generation.py#L242) |
| `materialize_melody_candidate` | 我想验证旋律候选并生成可审查的 Core | 核对原始字节、范围和候选，并返回仅在目标片段添加音符的 Core。 | [_melody_generation.py](../../../../sdk/python/src/ostf_sdk/_melody_generation.py#L285) |
| `materialize_ostfp_harmony_candidate` | 我想把和弦候选应用到现有 OSTFP 的副本 | 核对 OSTFP 和 Core 的身份，并返回更新了制作文档引用和清单哈希的字节。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6729) |
| `materialize_ostfp_melody_candidate` | 将旋律候选应用到现有项目的片段 | 核对原 OSTFP 与 Core 的标识，并获得保留受支持混音路由和附件的新 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6743) |
| `materialize_ostfp_phrase_candidate` | 一次将三个声部的乐句应用到现有项目 | 校验原 OSTFP 和 Core，将三个候选一并采用，再返回保留受支持混音路由及绑定附件的独立 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6757) |
| `materialize_phrase_candidate` | 在一次编辑中将三个已审阅声部应用到 Score | 基于同一原始字节核对三个声部，获取包含三个选定片段音符的独立 Core。 | [_phrase_generation.py](../../../../sdk/python/src/ostf_sdk/_phrase_generation.py#L89) |
| `materialize_rhythm_candidate` | 核对节奏候选并应用于选定片段 | 核对原始 Core，获得仅向目标片段添加槽位音符的独立 Core。 | [_rhythm_generation.py](../../../../sdk/python/src/ostf_sdk/_rhythm_generation.py#L183) |
| `migrate_core_to_native_draft` | 将独立 5.4 乐谱迁移到受支持的 6.0 草案格式。 | 识别并保留迁移后的 Core 和原始 5.4 资料。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L962) |
| `migrate_core_with_supplied_resources` | 连同本地录音迁移旧歌曲文件 | 按 ID 核对所有素材，获得保留原相对 URI 的歌曲文件和已核对的素材。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L916) |
| `migrate_draft_core_to_candidate` | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L990) |
| `migrate_draft_ostfp_to_candidate` | 将草案格式的乐谱或项目包迁移到后续候选格式。 | 在支持范围内得到候选格式的输出。未修改的包成员保留原始字节。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1180) |
| `migrate_ostfp_to_native_draft` | 从 5.4 项目创建草案格式的包。 | 取得迁移至受支持版本的 ZIP，且之后可追踪迁移来源。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1088) |
| `negotiate_draft_tool` | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) |
| `open_project` | 打开乐谱或工程并保留其原始字节。 | 从字节判定版本和格式。独立文件可访问乐谱；包句柄可访问内嵌乐谱与素材。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3525) |
| `package_score` | 把手头的独立乐谱以项目形式交付。 | 得到保留乐谱原件并已创建 Manifest、重新读取核对的 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3501) |
| `parse_draft_global_mix_inventory` | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 | [_tool_global_inventory.py](../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L247) |
| `parse_draft_note_splits` | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 | [_tool_note_split.py](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L480) |
| `parse_draft_scale_additions` | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 | [_tool_scale.py](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L157) |
| `parse_draft_tool_description` | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) |
| `parse_draft_tool_parameter_catalog` | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 | [_tool_parameter_catalog.py](../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L172) |
| `parse_draft_tool_proposal_request` | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 | [_tool_negotiation.py](../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) |
| `parse_draft_velocity_changes` | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) |
| `plan_draft_velocity_clip_edits` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) |
| `plan_native_ostfp_migration` | 开始迁移前核对 5.4 项目是否满足条件。 | 在保留原 ZIP 的同时确认迁移资格和支持范围。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L52) |
| `plan_ostfp_generation_reissue` | 准备将旧生成请求或 Context 重新绑定到迁移结果。 | 核对请求历史与关联资料，选择需重新签发的对象。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L191) |
| `plan_transport_block` | ▁我要指定回放块的读取部分,包括站点,搜索和回放. | ▁它不依赖于音频设备,你可以得到回放部分和以下位置. | [_core_transport.py](../../../../sdk/python/src/ostf_sdk/_core_transport.py#L18) |
| `preflight_edition_ostfp` | 打开 OSTFP 前查看可用操作和额外检查 | 可分别检查原始数据保留、读取、试听、编辑、渲染和实时执行。 | [_edition_ostfp_validation.py](../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L111) |
| `preflight_portable_dsp_serial` | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 | [_dsp_render.py](../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L690) |
| `preview_core_subtitle_addition` | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L237) |
| `preview_core_subtitle_edit` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L230) |
| `preview_core_subtitle_removal` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L246) |
| `preview_core_title_edit` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L165) |
| `preview_draft_global_mix_batch` | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 | [_tool_global_batch.py](../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L51) |
| `preview_musicxml_initial_tempo` | 在导入 Core 前审阅 MusicXML 起始速度 | 查看播放速度、印刷速度、两个文件标识和省略元素的位置。 | [_musicxml_tempo.py](../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L41) |
| `preview_musicxml_ostfp_repeat` | 将 MusicXML 反复导入 OSTFP 前进行检查 | 核对小节映射、Visit 顺序及变更成员。 | [_musicxml_repeat_package.py](../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L116) |
| `preview_musicxml_repeat` | 导入现有 Core 前先核对 MusicXML 反复 | 核对小节映射、Visit 顺序及三项输入的 SHA-256。 | [_musicxml_repeat.py](../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L188) |
| `preview_ostfp_score_subtitle_addition` | 向歌曲添加首个副标题前预览修改。 | 取得新增副标题的预览，并与原件标识比对。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6521) |
| `preview_ostfp_score_subtitle_edit` | 预览替换已有副标题的效果。 | 可将原文与替换后的副标题对照查看。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6510) |
| `preview_ostfp_score_subtitle_removal` | 预览添加或删除乐谱副标题的效果。 | 可对照变更前后的副标题字段。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6532) |
| `preview_ostfp_score_title_edit` | 提交曲名修改前比较其影响。 | 核对变更前后的标识。处理项目包时也可检查对相关文档的影响。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6499) |
| `project_candidate_core_to_baseline` | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1030) |
| `project_candidate_ostfp_to_baseline` | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1504) |
| `project_core_to_lite` | 以 Lite 交换时允许省略部分歌曲信息。 | 可显式允许投影时省略特定 Song 字段。需完整往返时选择严格转换。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L68) |
| `project_draft_core_to_baseline` | 向只读 5.4 的旧 DAW 发送受支持的 6.0 乐谱。 | 在回迁可重现原谱的范围内，得到 5.4 Core 投影。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1014) |
| `project_draft_ostfp_to_baseline` | 让 5.4 应用能打开受支持的制作项目。 | 得到重新绑定了有效成员引用的 5.4 项目包。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1497) |
| `project_draft_session_lifecycle_to_baseline` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L687) |
| `project_ostfp_musical_snapshot` | 把当前制作状态中的音乐数据交给 AI。 | 取得基于乐谱、有效演奏表情和 DSP 等的快照。若传输整个项目，请使用完整项目清单。 | [_musical_snapshot.py](../../../../sdk/python/src/ostf_sdk/_musical_snapshot.py#L30) |
| `project_ostfp_to_lite` | 将仅含 Score 的项目导出为乐队使用的 Lite 文件 | 只省略获准的歌曲副标题、说明或语言列表，并记录其位置与源项目。存在素材或制作文档时停止转换。 | [_lite.py](../../../../sdk/python/src/ostf_sdk/_lite.py#L131) |
| `project_ostfp_to_score` | 只将含素材项目中的乐谱交给另一应用。 | 提取当前乐谱，同时单独保留原始 OSTFP。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1354) |
| `read_baseline_session_history` | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 | [_baseline_session_storage.py](../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) |
| `read_blob_range` | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) |
| `read_core_lyric_window` | 在歌唱编辑器中把所选轨道的歌词显示在对应音符旁。 | 读取相交的音符，并用原始 ID 查明哪些音符共用一个音节。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2034) |
| `read_core_midi_event_window` | 在控制器轨中显示所选片段的 CC、触后和弯音控制点。 | 获得选区内各条操作的原始 MIDI 值与源位置。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2177) |
| `read_core_note_window` | 查找钢琴卷帘选区中正在发声的已保存音符。 | 读取相交音符的轨道、片段、音高或打击乐槽以及原始起止 tick，包括在选区之前开始的延音。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1839) |
| `read_core_phoneme_window` | 在歌唱编辑器中显示提前发出的辅音。 | 获取各音素的完整区间、片段偏移和歌词单元。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L2089) |
| `read_core_source_frame_positions` | 把含速度变化的乐曲事件换算成音频采样位置 | 按原始 BPM 积分，返回精确帧分数及舍入后的位置。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1841) |
| `read_core_source_tick_positions` | 从 WAV 起点将音符候选放到乐曲时间线上 | 沿速度变化将音频帧位置转换为约分后的源 Tick。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L1880) |
| `read_core_tempo_meter_map` | ▁我想在歌曲的中间 展示DAW的时间和刺激标记 | ▁您可以获得所有核心节奏点并使用原始源滴答来刺激点. | [_core_time_map.py](../../../../sdk/python/src/ostf_sdk/_core_time_map.py#L45) |
| `read_core_visit_note_window` | 显示每次经过同一小节时采用的音符。 | 对相交音符读取 Visit ID、原谱位置、音高或打击乐槽，以及应用各轨固定演奏、静音和截断后的演奏起止 tick。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1934) |
| `read_draft_adoption` | 从初始状态开始跟踪生成候选的采纳过程。 | 为采纳起点创建检查点，并可在之后读取已存状态。 | [_native_adoption.py](../../../../sdk/python/src/ostf_sdk/_native_adoption.py#L32) |
| `read_draft_scale_context` | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 | [_tool_scale.py](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) |
| `read_generation_provider_submission` | 恢复提供方已接受生成请求后丢失的回复。 | 读取与已认证请求者及原始 Submit 字节完全匹配的已保存任务，以恢复回复而无须创建新任务。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2861) |
| `read_lite_note_window` | 显示 Lite 旋律可见小节中的音符。 | 取得按 960 PPQ 展开的原始起止 tick、音高和明确指定的力度。 | [_lite_note_window.py](../../../../sdk/python/src/ostf_sdk/_lite_note_window.py#L17) |
| `read_notation_multi_measure_rests` | 获取多小节休止符显示范围 | 按记谱顺序返回各多小节休止符的起点和不包含在范围内的终点。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1386) |
| `read_ostfp_document_bytes` | 从包中按原样提取指定乐谱或附属文档。 | 核对声明路径与摘要后得到目标文档的字节。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5302) |
| `recompute_implementation_observation_equality` | 用实际数据复核可复现性报告的匹配结论。 | 使用已核实的引用评估指定匹配条件。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L944) |
| `recompute_implementation_observation_pcm` | 测量不同位深录音之间的差异 | 以同一振幅刻度比较 16 位和 24 位 WAVE 录音，计算最大误差或均方根误差。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1282) |
| `recompute_packaged_observation` | 使用指定证据重新验证包内观测。 | 根据包内引用和明确传入的外部资料取得重算结果。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L473) |
| `reconstruct_efficient_blob_recipe` | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) |
| `record_packaged_equality_observation` | 验证本地素材是否一致，并记录本次观测。 | 在固定版本支持的条件下执行比较并记录结果。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L985) |
| `remove_candidate_production_host_extension` | 仅移除项目中指定的宿主扩展。 | 取得已移除唯一指定扩展的包。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7173) |
| `remove_core_subtitle` | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L282) |
| `remove_ostfp_device_automation_point` | 从设备的阶跃自动化中删除一个点。 | 核对原始 ZIP 后，删除指定 Source Tick 上的点，保留其余点并返回 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7449) |
| `remove_ostfp_score_subtitle` | 删除已保存的副标题。 | 得到已移除副标题字段的输出。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6623) |
| `render_portable_dsp_serial` | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 | [_dsp_render.py](../../../../sdk/python/src/ostf_sdk/_dsp_render.py#L713) |
| `replace_candidate_core_title` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L197) |
| `replace_candidate_package_title_and_reissue_evidence` | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3910) |
| `replace_candidate_production_host_extension` | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7139) |
| `replace_candidate_score_title` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3981) |
| `replace_core_subtitle` | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L268) |
| `replace_core_title` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L190) |
| `replace_draft_package_title_and_reissue_evidence` | 更改项目名后，使证据仍关联到更新的 Manifest。 | 得到更新了包标题及受影响证据绑定的输出。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3891) |
| `replace_draft_score_title_and_reissue_evidence` | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3920) |
| `replace_minimal_ostfp_score_title` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6593) |
| `replace_ostfp_device_automation_point` | 编辑设备已保存的一个阶跃自动化点。 | 核对原始 ZIP 后，更新指定 Source Tick 的归一化值和 Production 文档的哈希，并返回 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7433) |
| `replace_ostfp_plugin_state` | 将编辑后的状态保存到现有插件插槽。 | 核对原始 ZIP 和设备标识后，返回仅替换该插槽专属状态素材的 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7180) |
| `replace_ostfp_score_subtitle` | 修正已有副标题的文字。 | 得到已替换目标副标题的输出。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6607) |
| `replace_ostfp_score_title` | 修改并保存乐谱里的曲名。 | 得到已更新曲名的受支持乐谱。OSTFP 包标题是另一个字段。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6600) |
| `replace_ostfp_sidechain_gain` | 保存发送到压缩器等处理器检测输入的静态增益 | 核对原始 ZIP、连接 ID 和目标设备 ID，生成更新了连接增益和 Production 文档摘要的 OSTFP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7383) |
| `resolve_draft_core_comp_output_notes` | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) |
| `resolve_draft_core_velocity_comp_spans` | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) |
| `resolve_draft_velocity_comp_spans` | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) |
| `resolve_draft_velocity_owner_notes` | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) |
| `resolve_draft_velocity_owner_spans` | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) |
| `resolve_draft_velocity_scope` | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) |
| `resolve_draft_velocity_target_range` | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) |
| `resolve_efficient_fragment` | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) |
| `respond_generation_provider_job` | 响应生成任务的状态查询或取消请求。 | 服务生成回复，调用方可查看任务状态或取消处理结果。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2723) |
| `restore_candidate_history_snapshot` | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L507) |
| `restore_candidate_migration_source` | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L443) |
| `restore_draft_history_snapshot` | 取回先前编辑时的项目。 | 读取指定历史成员中保存的原始 ZIP 字节。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L474) |
| `restore_draft_migration_source` | 从迁移结果中找回原来的 5.4 项目。 | 提取迁移时保留的原始数据，还原迁移前的文件。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L436) |
| `restore_efficient_blob_chunk` | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) |
| `restore_generation_provider_checkpoint` | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2483) |
| `sample_expression_source_lane` | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 | [_expression.py](../../../../sdk/python/src/ostf_sdk/_expression.py#L65) |
| `save_efficient_checkpoint` | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 | [_efficient_checkpoint_storage.py](../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) |
| `save_generation_provider_checkpoint` | 生成服务中断后恢复受理状态和任务。 | 保存检查点，重启时恢复服务记录。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L2531) |
| `select_draft_global_mix_parameters` | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 | [_tool_global_inventory.py](../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L316) |
| `select_offer` | 为所需操作及条件选择合适的实现。 | 对指定能力声明逐项匹配，或按声明顺序选取第一个满足全部要求的选项。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1415) |
| `set_candidate_core_subtitle` | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 | [_core.py](../../../../sdk/python/src/ostf_sdk/_core.py#L204) |
| `set_candidate_score_subtitle` | 为独立 6.0 乐谱或受支持的项目包设置副标题。 | 取得单独的编辑输出，保留原始输入。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3987) |
| `set_draft_score_subtitle_and_reissue_evidence` | 修改草案项目乐谱的标题或副标题，并保持依赖文档一致。 | 执行受支持的元数据编辑并重新生成证据，通过编辑选项指定关联渲染的处理方式。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3929) |
| `stage_core_midi_event_values` | ▁我想在不显示屏幕的情况下编辑选定的 MIDI 事件值 |▁在已审查的核心分数中分阶段选定 MIDI 值 。| [_core_midi_edit.py](../../../../sdk/python/src/ostf_sdk/_core_midi_edit.py#L20) |
| `stage_core_note_edits` | ▁我要移动,拉伸, 并删除上面的音符▁在同一个剪辑。 | 原作的识别和选取可以确认,并可获得被保存的候选人. | [_core_note_edit.py](../../../../sdk/python/src/ostf_sdk/_core_note_edit.py#L41) |
| `stage_core_note_placements` | 在空旋律片段中暂存已确认的音高和时间 | 核验目标和原始文件，拒绝重叠，并返回仅改变音符数组的候选。 | [_note_staging.py](../../../../sdk/python/src/ostf_sdk/_note_staging.py#L22) |
| `stage_draft_note_splits` | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 | [_tool_note_split.py](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L443) |
| `stage_draft_scale_additions` | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 | [_tool_scale.py](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L116) |
| `stage_draft_track_freeze` | 将已验证的渲染保存为冻结音频 | 保留原始素材，并获得包含音频、Manifest 引用和 Production 记录的 OSTFP 保存候选。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L221) |
| `stage_draft_track_rerender` | 将冻结轨道切换到新渲染 | 获取替换所选轨道冻结音频的 OSTFP 保存候选，同时保留旧 WAV 和其他轨道。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L230) |
| `stage_draft_track_unfreeze` | 解冻轨道并保留当前混音设置 | 获取仅移除目标冻结记录的 OSTFP 保存候选，同时保留渲染素材和其他冻结。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L326) |
| `stage_draft_track_unfreeze_all` | 一次解冻项目中的所有轨道 | 检查所有原始输入，获取解冻候选及受影响的轨道列表，同时保留渲染素材和混音设置。 | [_track_freeze.py](../../../../sdk/python/src/ostf_sdk/_track_freeze.py#L337) |
| `stage_musicxml_initial_tempo` | 从已审阅的 MusicXML 生成包含起始速度的 Core 候选 | 核对两个输入，并根据省略策略返回候选和转换报告。 | [_musicxml_tempo.py](../../../../sdk/python/src/ostf_sdk/_musicxml_tempo.py#L250) |
| `stage_musicxml_ostfp_repeat` | 将已审查的 MusicXML 反复应用到 OSTFP | 记录获批输入和输出的 SHA-256，并返回保留素材的候选文件。 | [_musicxml_repeat_package.py](../../../../sdk/python/src/ostf_sdk/_musicxml_repeat_package.py#L126) |
| `stage_musicxml_repeat` | 将已审核的 MusicXML 反复应用到 Core 播放顺序 | 核对三项输入，返回包含反复计划并保留原有乐曲内容的保存候选。 | [_musicxml_repeat.py](../../../../sdk/python/src/ostf_sdk/_musicxml_repeat.py#L196) |
| `stage_notation_beams` | 按拍组合符杠，并在指定音符前断开 | 逐声部记录符杠和单侧符杠，并返回保持播放不变的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1283) |
| `stage_notation_courtesy_accidentals` | 为主音或倚音添加提示性临时记号 | 返回按指定括号样式添加提示性临时记号的候选乐谱，音高保持不变。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1351) |
| `stage_notation_ending` | 缩短末小节以补足弱起，并添加终止线 | 更新末小节、右侧小节线、片段和歌曲终点，保留演奏音符并返回候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1294) |
| `stage_notation_grace_notes` | 在主音前后排列倚音并指定斜线和显示时值 | 返回包含有序倚音的候选乐谱，保留主音的演奏位置和时长。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1342) |
| `stage_notation_jump` | 返回曲首或 Segno，再于 Fine 结束或跳至 Coda | 返回包含 D.C. 或 D.S. 标记、目标及更新后有限反复演奏顺序的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1312) |
| `stage_notation_marks` | 为音符添加力度记号和演奏法，并标示力度变化 | 更新音符记号和渐强渐弱线，返回保留演奏音符的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1324) |
| `stage_notation_melody` | 输入跨小节的旋律并保存演奏与乐谱 | 按声部补全休止符和延音线，将同一谱表的上下声部分别记录在不同轨道。每个声部支持最多八音和弦、单附点和双附点，以及逐拍三连音或五连音。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1234) |
| `stage_notation_multi_measure_rests` | 将连续休止小节合并为多小节休止符 | 返回含休止符显示范围的候选乐谱，保留小节和播放位置。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1378) |
| `stage_notation_phrasing` | 用连奏线标示乐句，并添加颤音或延长记号 | 更新连奏线、装饰音和停顿记号，返回保留力度记号与演奏音符的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1333) |
| `stage_notation_repeats` | 写入反复记号及第一、第二结尾并按指定顺序演奏 | 返回同步更新反复记号和有限演奏顺序的候选乐谱，不复制源音符。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1303) |
| `stage_notation_rests` | 按声部拆分或合并休止符 | 返回按指定位置和时值放置休止符的候选乐谱，保留播放音符。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1370) |
| `stage_notation_spelling` | 在保持播放不变的情况下按小节编辑调号和音名拼写 | 根据调号和指定的音高拼写计算各谱表的临时变音记号，并返回可继续编辑的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1259) |
| `stage_notation_splits` | 保持播放不变，将记谱音符拆分并用延音线连接 | 返回在指定位置拆分音符或和弦并用延音线连接的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1361) |
| `stage_notation_transposition` | 在保持实际发声音高的情况下制作移调乐器声部 | 设置记谱音到实际发声音的音程，并返回更新了调号、延音线音符等记谱信息的候选乐谱。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1267) |
| `stage_ostfp_audio_visit_comp_selection` | 让某一遍重复区间使用其他录音或静音 | 生成保存某个 Visit 的 Comp 选择的候选，保留 Take Group 的默认选择和其他 Visit 的设置。 | [_production_audio.py](../../../../sdk/python/src/ostf_sdk/_production_audio.py#L148) |
| `stage_ostfp_native_audio_region_crop` | 修改已绑定 WAV 的起始帧与播放帧数 | 核对源标识和帧范围以准备 OSTFP 候选包。提交和撤销由宿主管理。 | [_production_audio.py](../../../../sdk/python/src/ostf_sdk/_production_audio.py#L125) |
| `stage_ostfp_native_audio_region_move` | 将已绑定的音频区段移到歌曲中的另一位置 | 准备从指定源 Tick 开始的 OSTFP 候选包，保留区段时长与 WAV 裁剪。 | [_production_audio.py](../../../../sdk/python/src/ostf_sdk/_production_audio.py#L138) |
| `stage_piano_score` | 在钢琴大谱表中录入双手音符，并在保持演奏手不变的情况下将音符移到另一谱表 | 将高音和低音谱表合并为一个声部，并返回仅更改指定音符显示谱表的候选乐谱。双手可以分别使用单附点、双附点和不同的连音组。 | [_notation_melody.py](../../../../sdk/python/src/ostf_sdk/_notation_melody.py#L1244) |
| `transfer_reviewed_production_host_extension` | 将已复核的宿主扩展设置应用到项目。 | 取得更新了扩展载荷的项目包，由宿主解释其含义并判断兼容性。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L7155) |
| `validate_baseline_active_generation_context` | 核对项目中保存的生成 Context 是否仍对应当前歌曲。 | 查看有效 Context 的核对结果及问题位置。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L493) |
| `validate_baseline_audio_render_projections` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1662) |
| `validate_candidate_audio_model` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3834) |
| `validate_candidate_audio_take_groups` | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5383) |
| `validate_candidate_core_take_groups` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1617) |
| `validate_core_interchange` | 检查乐谱中记录的外部格式来源资料与目标。 | 检查原资料引用、摘要与目标，识别所需资源及待处理目标。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L23) |
| `validate_core_resource_structure` | 向用户标明独立乐谱中资源声明的问题位置。 | 检查目标资源条目，通过诊断位置追踪结构问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L276) |
| `validate_core_song_references` | 核对歌曲信息引用的旋律轨道或歌词文档。 | 查看受检的 Song 引用能否解析。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L63) |
| `validate_core_special_track_references` | 打开专用轨道前核对其引用。 | 检查引用能否解析到对应声部、文档等目标。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L97) |
| `validate_core_take_groups` | 切换录音片段前核对各条 take 与保存的 comp。 | 按输入版本选择函数，检查 take 的引用、范围和选择，通过诊断定位问题。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L1611) |
| `validate_core_vocal_references` | 向歌声软件交付数据前，核对歌词、声部与音符。 | 确定受检歌唱引用是否与乐谱内相应目标一致。 | [_validation.py](../../../../sdk/python/src/ostf_sdk/_validation.py#L79) |
| `validate_draft_audio_model` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3829) |
| `validate_draft_audio_render_migrations` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L754) |
| `validate_draft_audio_render_score_edits` | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L762) |
| `validate_edition_ostfp` | 打开 6.0 项目并查找选段或附属文档的问题 | 通过报告定位包内成员及 JSON Pointer。 | [_edition_ostfp_validation.py](../../../../sdk/python/src/ostf_sdk/_edition_ostfp_validation.py#L33) |
| `validate_generation_candidate` | 将 AI 编曲作为候选方案交给对方比较或采纳。 | 创建或检查候选文档及相关资料。生成音符或音频由调用方负责。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L1404) |
| `validate_native_ostfp_history` | 检查包内保存的变更历史。 | 核对历史条目与保存对象的对应，发现不一致。 | [_native_history.py](../../../../sdk/python/src/ostf_sdk/_native_history.py#L42) |
| `validate_ostfp` | 向用户说明打开项目失败在哪一步。 | 结合诊断判断 ZIP、Manifest、引用等已成功读到哪一层。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3694) |
| `validate_ostfp_audio_model` | 重现非破坏性编辑前，检查保存的 Audio Model 及其渲染引用。 | 可查看已检查的范围、诊断位置和待核对的渲染。检查本身不会生成波形。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3839) |
| `validate_ostfp_audio_take_groups` | 播放前发现 take 组或 comp 的引用错误。 | 可在受支持的 Production 文档中定位归属与选择问题。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L5376) |
| `validate_ostfp_core_resource_structure` | 查找内嵌乐谱中的无效资源声明。 | 通过目标成员和诊断位置找到需修正的声明。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3642) |
| `validate_ostfp_manifest_asset_structure` | 读取素材清单与资源绑定前发现写错的条目。 | 对 Manifest 的素材与绑定条目进行结构诊断，定位需要修正之处。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3593) |
| `validate_ostfp_manifest_structure` | 单独检查 Manifest 文档。 | 可区分 Manifest 的结构问题与项目包整体的验证结果。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3611) |
| `validate_ostfp_resource_structure` | 集中检查乐谱和 DSP 文档的资源条目。 | 按受支持文档分别取得资源结构的问题位置。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L3660) |
| `validate_reproducibility_graph` | 检查支持能力声明的证据结构和引用。 | 图检查处理文档内部关系；检查实现配置文件的证据时，需提供相应外部资料。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L678) |
| `verify_baseline_audio_render_projection` | 重放并核对投影到 5.4 的渲染记录。 | 重新执行投影、比对资料和引用，取得指定渲染或整体的检查结果。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1648) |
| `verify_baseline_prepared_session_projection` | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1740) |
| `verify_baseline_session_state_history` | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L541) |
| `verify_candidate_audio_render_migration` | 核实迁移到候选格式的渲染依据。 | 用历史草案资料重现迁移，与目标 ZIP 逐字节比较。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L1300) |
| `verify_draft_audio_render_migration` | 核对从 5.4 迁移的渲染是否仍对应正确素材。 | 可检查全部渲染，或将指定渲染与原项目重新比对，定位不一致之处。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L724) |
| `verify_draft_audio_render_score_edit` | 检查乐谱元数据编辑后重新签发的渲染记录。 | 可针对单个对象或全部记录核对其与编辑前快照的联系。 | [_conversion.py](../../../../sdk/python/src/ostf_sdk/_conversion.py#L732) |
| `verify_draft_candidate_render_replacement` | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L443) |
| `verify_draft_dsp_fallback_replacement` | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 | [_dsp_fallback_replacement.py](../../../../sdk/python/src/ostf_sdk/_dsp_fallback_replacement.py#L21) |
| `verify_draft_evidence` | 核实外部证据是否指向指定资料。 | 通过比对资料标识确认该证据所指的对象。 | [_native_evidence.py](../../../../sdk/python/src/ostf_sdk/_native_evidence.py#L51) |
| `verify_draft_generation_note_scope` | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L209) |
| `verify_draft_generation_outcome` | 记录生成请求返回了哪个候选结果。 | 创建 Outcome，或将其与传入的请求及候选资料核对。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L168) |
| `verify_draft_generation_package_scope` | 采纳局部编曲前核对改动是否限于允许范围。 | 检查音符范围或包差异，以判断是否采纳候选。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L268) |
| `verify_draft_generation_request` | 为一首歌创建生成请求，并在接收端核对来源。 | 可创建 Request，或核对请求与所提供 Context 和 ZIP 的对应关系。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L104) |
| `verify_draft_render_replacement_package_scope` | 采纳渲染替换提案前检查其影响。 | 核对受支持的依赖和包差异，已保存的音频也是检查对象。 | [_native_generation.py](../../../../sdk/python/src/ostf_sdk/_native_generation.py#L481) |
| `verify_draft_session_lifecycle` | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L350) |
| `verify_draft_session_snapshot` | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 | [_native_session.py](../../../../sdk/python/src/ostf_sdk/_native_session.py#L260) |
| `verify_efficient_fragment_values` | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 | [_efficient_exchange.py](../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) |
| `verify_generation_request_member` | 核对另行收到的生成请求与包中所存的请求是否相同。 | 按明确指定的成员路径比对 Request 字节。 | [_generation_exchange.py](../../../../sdk/python/src/ostf_sdk/_generation_exchange.py#L61) |
| `verify_implementation_observation_bindings` | 确认可复现性观测使用的素材是否齐备。 | 核对观测引用与资料，并查看包内可取得哪些素材。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L410) |
| `verify_packaged_pcm_audit` | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1211) |
| `verify_packaged_pcm_audit_origins` | 检查随项目交付的 PCM 审核记录。 | 对照目标包核实审核记录及其来源。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1178) |
| `verify_pcm_audit_record` | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1152) |
| `verify_pcm_audit_scope` | 核对音频比较审核的目标和条件。 | 可按记录或目标范围核对；编辑采样需使用专门的音频操作。 | [_implementation_profile.py](../../../../sdk/python/src/ostf_sdk/_implementation_profile.py#L1234) |
| `write_candidate_audio_comp_selection` | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6931) |
| `write_draft_core_comp_output_velocities` | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) |
| `write_draft_core_note_splits` | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 | [_tool_note_split.py](../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) |
| `write_draft_core_note_velocities` | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) |
| `write_draft_core_scale_additions` | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 | [_tool_scale.py](../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L87) |
| `write_draft_core_velocity_batch` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [_tool_velocity.py](../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) |
| `write_ostfp_audio_comp_selection` | 切换下次打开项目时选中的音频 comp。 | 得到已更新选中项的项目包，切换后的音频合成由播放端处理。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6940) |
| `write_ostfp_comp_output_velocities` | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6680) |
| `write_ostfp_note_splits` | 分割并保存含素材的 OSTFP 项目内的音符。 | 先核对输入 ZIP 标识和受支持结构，再取得已更新音符分割及关联绑定的 ZIP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6713) |
| `write_ostfp_note_velocities` | 调整并保存 OSTFP 项目中的音符力度。 | 在受支持的包结构中得到更新所选力度及关联绑定的 ZIP。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6636) |
| `write_ostfp_scale_additions` | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6698) |
| `write_ostfp_velocity_batch` | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 | [_package.py](../../../../sdk/python/src/ostf_sdk/_package.py#L6665) |
