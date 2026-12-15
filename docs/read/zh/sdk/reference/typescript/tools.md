<a id="typescript--discover-tools-and-propose-edits"></a>
# TypeScript · 发现工具并提出编辑建议

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](tools.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/tools.md)



发现工具并提出编辑建议

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftNoteSplit](#draftnotesplit) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOwnedVelocityChange](#draftownedvelocitychange) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [DraftScaleAddition](#draftscaleaddition) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [DraftScalePlacement](#draftscaleplacement) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [DraftSplitNote](#draftsplitnote) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [DraftToolParameter](#drafttoolparameter) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterBlock](#drafttoolparameterblock) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftToolTake](#drafttooltake) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [DraftVelocityChange](#draftvelocitychange) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [DraftVelocityCompRegion](#draftvelocitycompregion) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [DraftVelocityHost](#draftvelocityhost) | 在宿主中管理力度编辑的预览、提交与撤销。 | 让提案绑定到相应项目及修订号，覆盖从选择到撤销的流程。 |
| [DraftVelocityOwnerNotes](#draftvelocityownernotes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [DraftVelocityOwnerSpan](#draftvelocityownerspan) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [DraftVelocityScopeNote](#draftvelocityscopenote) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [DraftVelocityWriteTarget](#draftvelocitywritetarget) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [draftVst3ToolDiscoveryId](#draftvst3tooldiscoveryid) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [encodeDraftScaleContext](#encodedraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [encodeDraftToolProposalRequest](#encodedrafttoolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [inspectDraftCoreCompNoteLinks](#inspectdraftcorecompnotelinks) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [negotiateDraftTool](#negotiatedrafttool) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [parseDraftGlobalMixInventory](#parsedraftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [parseDraftNoteSplits](#parsedraftnotesplits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parseDraftScaleAdditions](#parsedraftscaleadditions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parseDraftToolDescription](#parsedrafttooldescription) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [parseDraftToolParameterCatalog](#parsedrafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [parseDraftToolProposalRequest](#parsedrafttoolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [parseDraftVelocityChanges](#parsedraftvelocitychanges) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [planDraftVelocityClipEdits](#plandraftvelocityclipedits) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [previewDraftGlobalMixBatch](#previewdraftglobalmixbatch) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [ProjectSyncClient](#projectsyncclient) | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 |
| [ProjectSyncHost](#projectsynchost) | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | 希望在外界的 Harmony 等,以相同的修改重新阅读。 | 接收订阅ID和修改相关的阅读专用视图。 |
| [readDraftScaleContext](#readdraftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [resolveDraftCoreCompOutputNotes](#resolvedraftcorecompoutputnotes) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [resolveDraftCoreVelocityCompSpans](#resolvedraftcorevelocitycompspans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolveDraftVelocityCompSpans](#resolvedraftvelocitycompspans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolveDraftVelocityOwnerNotes](#resolvedraftvelocityownernotes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolveDraftVelocityOwnerSpans](#resolvedraftvelocityownerspans) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolveDraftVelocityScope](#resolvedraftvelocityscope) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolveDraftVelocityTargetRange](#resolvedraftvelocitytargetrange) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [selectDraftGlobalMixParameters](#selectdraftglobalmixparameters) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [stageDraftNoteSplits](#stagedraftnotesplits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stageDraftScaleAdditions](#stagedraftscaleadditions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [ToolCapabilities](#toolcapabilities) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolOperation](#tooloperation) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolProposalRequest](#toolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

## checkDraftToolParameterProposal

[EN](../../../../en/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [JA](../../../../ja/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [ES](../../../../es/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal)

**使用场景**　在应用参数变更提案之前，检查权限、数值和时间。

**可以获得什么**　根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

根据宿主当前授权的目录校验即时提案或限定在块内的提案。

~~~typescript
checkDraftToolParameterProposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block?: DraftToolParameterBlock): DraftToolParameterDecision
~~~

**调用方式** `checkDraftToolParameterProposal(catalog, request, block)`

**返回值** `DraftToolParameterDecision`

[声明](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [操作约定](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [调用示例](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftClipVelocityEdit

[EN](../../../../en/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftclipvelocityedit)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
DraftClipVelocityEdit
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `selectedNoteIds: readonly string[]` | — |
| `changes: readonly DraftVelocityChange[]` | — |

**使用的** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) · [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) · [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L25)

## DraftGlobalMixBatchPreview

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview)

**使用场景**　在提交之前审查多个设备的变更提案。

**可以获得什么**　对照修订和值，查看各目标及整批的判定。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

对混音批次的只读判定及各目标的结果。

~~~typescript
type DraftGlobalMixBatchPreview = { readonly status: "checked" | "unchanged" | "rejected"; readonly projectRevision: number; readonly targets: readonly TargetPreview[] } | { readonly status: "invalid-proposal" | "wrong-target" | "stale" }
~~~

**使用的** [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[声明](../../../../../../sdk/typescript/src/tool-global-batch.ts#L19)

## DraftGlobalMixInventory

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixinventory)

**使用场景**　查看宿主清单中的轨道与设备连接。

**可以获得什么**　检查 ID、路由与设备目录是否在同一项目修订中保持一致。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

宿主授权的单一项目修订的混音快照。

~~~typescript
DraftGlobalMixInventory
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `projectRevision: number` | — |
| `tracks: readonly Track[]` | — |
| `routingGraph: { readonly connections: readonly Connection[]; readonly externalEndpoints?: readonly ExternalEndpoint[] }` | — |

**使用的** [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) · [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[声明](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L46) · [操作约定](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixparameterquery)

**使用场景**　提出编辑方案前按轨道及参数条件筛选混音清单。

**可以获得什么**　获取匹配的目标 ID、项目修订与目录修订。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

对宿主声明的信息和已授权 Parameter Catalog 执行精确匹配的筛选条件。

~~~typescript
DraftGlobalMixParameterQuery
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `trackId?: string` | — |
| `trackType?: Track["trackType"]` | — |
| `roleId?: string` | — |
| `routesToTrackId?: string` | — |
| `instanceId?: string` | — |
| `format?: string` | — |
| `pluginId?: string` | — |
| `pluginKind?: Plugin["kind"]` | — |
| `manufacturer?: string` | — |
| `productName?: string` | — |
| `semanticId?: string` | — |
| `semanticSource?: "vendor" \| "adapter" \| "host"` | — |
| `parameterType?: "number" \| "boolean" \| "choice"` | — |
| `unit?: string` | — |
| `writableOnly?: boolean` | — |

**使用的** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[声明](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L211)

## DraftGlobalMixParameterSelection

[EN](../../../../en/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixparameterselection)

**使用场景**　提出编辑方案前按轨道及参数条件筛选混音清单。

**可以获得什么**　获取匹配的目标 ID、项目修订与目录修订。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

绑定到单一项目修订及各实例目录修订的所选参数标识。

~~~typescript
DraftGlobalMixParameterSelection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `projectId: string` | — |
| `projectRevision: number` | — |
| `targets: readonly { readonly trackId: string; readonly instanceId: string; readonly format: string; readonly pluginId: string; readonly catalogRevision: number; readonly parameterId: string; }[]` | — |

**使用的** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[声明](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L230)

## DraftNoteSplit

[EN](../../../../en/sdk/reference/typescript/tools.md#draftnotesplit) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftnotesplit) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftnotesplit)

**使用场景**　接收将长音拆成多次起音的提案。

**可以获得什么**　读取每个分段相对原音符的起点、终点与力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
DraftNoteSplit
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `noteId: string` | — |
| `strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[]` | — |

**使用的** [parseDraftNoteSplits](tools.md#parsedraftnotesplits)

[声明](../../../../../../sdk/typescript/src/tool-note-split.ts#L14)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/typescript/tools.md#draftostfpscalehost) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftostfpscalehost)

**使用场景**　把选区音阶编辑接入宿主的提交和撤销。

**可以获得什么**　保留选择时的修订号及项目状态，区分建议与已保存的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

在记忆中的主机为一个OSTFP文件。客人拥有可持续的存储。

~~~typescript
DraftOstfpScaleHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): DraftOstfpScaleHost` | — |
| `snapshot(): { revision: number; archive: ByteSequence; }` | 编辑屏幕显示主持人目前保持的状态和修改。 |
| `select(startTick: number, endTick: number): Promise<ScaleSelection>` | 选择操作对象,并获得与当时状态相关的选项。 |
| `stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object>` | 审查对选择的建议,并在确认之前创建编辑交易。 |
| `commit(transaction: object): { revision: number; archive: ByteSequence; }` | 准备的编辑与现状相匹配,确定并获得结果。 |
| `discard(transaction: object): boolean` | 取消已确定的编辑草案。 |
| `undo(): { revision: number; archive: ByteSequence; }` | 已确定的直前编辑取消并获得恢复后状态。 |

[声明](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [操作约定](../../API_REFERENCE.md#note-split-editing)

## DraftOwnedVelocityChange

[EN](../../../../en/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftownedvelocitychange)

**使用场景**　查看工具的力度提案将改变哪些音符。

**可以获得什么**　对照每个目标音符与建议力度，核实其选区和归属。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
DraftOwnedVelocityChange
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `change: DraftVelocityChange` | — |

**使用的** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L204)

## DraftScaleAddition

[EN](../../../../en/sdk/reference/typescript/tools.md#draftscaleaddition) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftscaleaddition) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftscaleaddition)

**使用场景**　核对建议的音阶将放在所选小节的什么位置。

**可以获得什么**　将建议音阶的 ID、起点与时长同现有布局对照。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
DraftScaleAddition
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `tonic: { readonly step: string; readonly alter: number }` | — |
| `intervals: readonly number[]` | — |

**使用的** [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L7)

## DraftScalePlacement

[EN](../../../../en/sdk/reference/typescript/tools.md#draftscaleplacement) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftscaleplacement) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftscaleplacement)

**使用场景**　核对建议的音阶将放在所选小节的什么位置。

**可以获得什么**　将建议音阶的 ID、起点与时长同现有布局对照。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
DraftScalePlacement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |

**使用的** [readDraftScaleContext](tools.md#readdraftscalecontext) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L15)

## DraftSplitNote

[EN](../../../../en/sdk/reference/typescript/tools.md#draftsplitnote) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftsplitnote) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftsplitnote)

**使用场景**　接收将长音拆成多次起音的提案。

**可以获得什么**　读取每个分段相对原音符的起点、终点与力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
DraftSplitNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `noteId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |

**使用的** [parseDraftNoteSplits](tools.md#parsedraftnotesplits) · [stageDraftNoteSplits](tools.md#stagedraftnotesplits)

[声明](../../../../../../sdk/typescript/src/tool-note-split.ts#L8)

## DraftToolParameter

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameter) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameter) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameter)

**使用场景**　显示已授权的插件设置及其类型和单位。

**可以获得什么**　返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

宿主通过当前读取权限公开的参数。

~~~typescript
type DraftToolParameter = ParameterFields & ( { readonly type: "number"; readonly value?: number; readonly minimum: number; readonly maximum: number; readonly unit: string; readonly conversion?: { readonly kind: "linear"; readonly nativeUnit: string; readonly nativeMinimum: number; readonly nativeMaximum: number } } | { readonly type: "boolean"; readonly value?: boolean } | { readonly type: "choice"; readonly value?: string; readonly choices: readonly { readonly id: string; readonly label: string }[] } )
~~~

[声明](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L18)

## DraftToolParameterBlock

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameterblock)

**使用场景**　在应用参数变更提案之前，检查权限、数值和时间。

**可以获得什么**　根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

由宿主签发的自动化块，帧数为正的 uint32 值。

~~~typescript
DraftToolParameterBlock
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `frameCount: number` | — |
| `linearParameterIds?: readonly string[]` | — |

**使用的** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[声明](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L5) · [操作约定](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparametercatalog)

**使用场景**　显示已授权的插件设置及其类型和单位。

**可以获得什么**　返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

针对一个已打开项目、插件实例和目录修订版本的带类型快照。

~~~typescript
DraftToolParameterCatalog
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `instanceId: string` | — |
| `projectRevision: number` | — |
| `catalogRevision: number` | — |
| `plugin: { readonly format: string; readonly pluginId: string }` | — |
| `parameters: readonly DraftToolParameter[]` | — |

**使用的** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog)

[声明](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L28) · [操作约定](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameterdecision)

**使用场景**　在应用参数变更提案之前，检查权限、数值和时间。

**可以获得什么**　根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在确认和交给原生组件之前，对带类型提案作出的判定。

~~~typescript
type DraftToolParameterDecision = "checked" | "unchanged" | "invalid-proposal" | "wrong-target" | "denied" | "stale" | "catalog-changed" | "invalid-value" | "stale-block" | "invalid-point"
~~~

**使用的** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[声明](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L12) · [操作约定](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolTake

[EN](../../../../en/sdk/reference/typescript/tools.md#drafttooltake) · [JA](../../../../ja/sdk/reference/typescript/tools.md#drafttooltake) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttooltake)

**使用场景**　编辑中途切换 take 的选区内的音符力度。

**可以获得什么**　将 comp 的每段区间与所属 take 对应，确定力度编辑范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
DraftToolTake
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |
| `notes: readonly { readonly id: string; readonly velocity?: number; readonly velocityDeviation?: number; readonly [field: string]: unknown; }[]` | — |

**使用的** [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L7)

## DraftVelocityChange

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitychange) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitychange) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitychange)

**使用场景**　查看工具的力度提案将改变哪些音符。

**可以获得什么**　对照每个目标音符与建议力度，核实其选区和归属。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
DraftVelocityChange
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `noteId: string` | — |
| `before: number \| null` | — |
| `after: number` | — |

**使用的** [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) · [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) · [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L19) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityCompRegion

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitycompregion)

**使用场景**　编辑中途切换 take 的选区内的音符力度。

**可以获得什么**　将 comp 的每段区间与所属 take 对应，确定力度编辑范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type DraftVelocityCompRegion = | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number; readonly takeId: string; readonly clipId: string } | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number }
~~~

**使用的** [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L80)

## DraftVelocityHost

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityhost) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityhost) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityhost)

**使用场景**　在宿主中管理力度编辑的预览、提交与撤销。

**可以获得什么**　让提案绑定到相应项目及修订号，覆盖从选择到撤销的流程。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在内存托管参考为一个项目例子和一个可编辑的Take。

~~~typescript
DraftVelocityHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(take: DraftToolTake): DraftVelocityHost` | — |
| `snapshot(): { revision: number; take: DraftToolTake; }` | 编辑屏幕显示主持人目前保持的状态和修改。 |
| `select(noteIds: readonly string[]): Selection` | 选择操作对象,并获得与当时状态相关的选项。 |
| `stage(selection: Selection, changes: readonly DraftVelocityChange[]): object` | 审查对选择的建议,并在确认之前创建编辑交易。 |
| `commit(transaction: object): { revision: number; take: DraftToolTake; }` | 准备的编辑与现状相匹配,确定并获得结果。 |
| `discard(transaction: object): boolean` | 取消已确定的编辑草案。 |
| `undo(): { revision: number; take: DraftToolTake; }` | 已确定的直前编辑取消并获得恢复后状态。 |

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityownernotes)

**使用场景**　按所属 take 或轨道拆分待编辑选区。

**可以获得什么**　取得各所有者对应的音符和时间区间，避免误改其他声部。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
DraftVelocityOwnerNotes
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `notes: readonly DraftVelocityScopeNote[]` | — |
| `selectedNoteIds?: readonly string[]` | — |

**使用的** [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L194)

## DraftVelocityOwnerSpan

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityownerspan)

**使用场景**　按所属 take 或轨道拆分待编辑选区。

**可以获得什么**　取得各所有者对应的音符和时间区间，避免误改其他声部。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
DraftVelocityOwnerSpan
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `startTick: number` | — |
| `endTick: number` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |

**使用的** [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) · [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) · [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) · [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L72)

## DraftVelocityScopeNote

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityscopenote)

**使用场景**　按轨道、take 或选区确定可编辑的音符。

**可以获得什么**　定位目标 tick 区间与音符，限定力度提案的作用范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
DraftVelocityScopeNote
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `velocity?: number \| null` | — |

**使用的** [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L66)

## DraftVelocityWriteTarget

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitywritetarget)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
DraftVelocityWriteTarget
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `targetTrackId: string` | — |
| `targetClipId: string` | — |

**使用的** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L199)

## draftVst3ToolDiscoveryId

[EN](../../../../en/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [JA](../../../../ja/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[EN](../../../../en/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [JA](../../../../ja/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [ES](../../../../es/sdk/reference/typescript/tools.md#encodedraftscalecontext)

**使用场景**　把选中小节的和弦与音阶交给工具。

**可以获得什么**　按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

只输入 IScaleProposal 的公共审查 1 请求字段。

~~~typescript
encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array
~~~

**调用方式** `encodeDraftScaleContext(context)`

**返回值** `Uint8Array`

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [JA](../../../../ja/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

与呼叫者的原始 JSON 输入比特编码合并的操作。

~~~typescript
encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array
~~~

**调用方式** `encodeDraftToolProposalRequest(host, tool, target, features, operation, input)`

**返回值** `Uint8Array`

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [操作约定](../../API_REFERENCE.md#共通のツール提案要求) · [调用示例](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[EN](../../../../en/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [JA](../../../../ja/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [ES](../../../../es/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks)

**使用场景**　追踪 comp 输出音符来自哪条原始 take。

**可以获得什么**　根据 take 与输出音符的对应关系找出需编辑的输出音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

阅读所选的 Comp 的声明源到输出笔记链接顺序。

~~~typescript
inspectDraftCoreCompNoteLinks(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string): Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>
~~~

**调用方式** `inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)`

**返回值** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[EN](../../../../en/sdk/reference/typescript/tools.md#negotiatedrafttool) · [JA](../../../../ja/sdk/reference/typescript/tools.md#negotiatedrafttool) · [ES](../../../../es/sdk/reference/typescript/tools.md#negotiatedrafttool)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

选择当前主机目标的共享合同和操作。

~~~typescript
negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[]; }> | null
~~~

**调用方式** `negotiateDraftTool(host, tool, target, features)`

**返回值** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory)

**使用场景**　查看宿主清单中的轨道与设备连接。

**可以获得什么**　检查 ID、路由与设备目录是否在同一项目修订中保持一致。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

选择轨道或设备前，验证来自本地管道或 MCP 的混音清单。

~~~typescript
parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory
~~~

**调用方式** `parseDraftGlobalMixInventory(source)`

**返回值** `DraftGlobalMixInventory`

[声明](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [操作约定](../../API_REFERENCE.md#read-a-global-mix-inventory) · [调用示例](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftnotesplits)

**使用场景**　接收将长音拆成多次起音的提案。

**可以获得什么**　读取每个分段相对原音符的起点、终点与力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

检查主机对所选择的笔记间隔的截图。

~~~typescript
parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[]
~~~

**调用方式** `parseDraftNoteSplits(source, selectedNotes)`

**返回值** `readonly DraftNoteSplit[]`

[声明](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftscaleadditions)

**使用场景**　核对建议的音阶将放在所选小节的什么位置。

**可以获得什么**　将建议音阶的 ID、起点与时长同现有布局对照。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

Decode additions for a host-owned half-open score tick range. 为主持人提供半开放点数点数范围。

~~~typescript
parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[]
~~~

**调用方式** `parseDraftScaleAdditions(source, startTick, endTick)`

**返回值** `readonly DraftScaleAddition[]`

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttooldescription)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在尝试谈判之前,将限制 UTF-8 描述器解密。

~~~typescript
parseDraftToolDescription(source: Uint8Array): ToolCapabilities
~~~

**调用方式** `parseDraftToolDescription(source)`

**返回值** `ToolCapabilities`

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [操作约定](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [调用示例](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog)

**使用场景**　显示已授权的插件设置及其类型和单位。

**可以获得什么**　返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

读取大小受限的参数目录草案，并按声明的取值域校验参数值。

~~~typescript
parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog
~~~

**调用方式** `parseDraftToolParameterCatalog(source)`

**返回值** `DraftToolParameterCatalog`

[声明](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [操作约定](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [调用示例](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

只可验证常见请求包。操作适配器验证输入。

~~~typescript
parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest
~~~

**调用方式** `parseDraftToolProposalRequest(source)`

**返回值** `ToolProposalRequest`

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [操作约定](../../API_REFERENCE.md#共通のツール提案要求) · [调用示例](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[EN](../../../../en/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftvelocitychanges)

**使用场景**　查看工具的力度提案将改变哪些音符。

**可以获得什么**　对照每个目标音符与建议力度，核实其选区和归属。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

仅限于提议的变更。选择和项目身份属于主持人。

~~~typescript
parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[]
~~~

**调用方式** `parseDraftVelocityChanges(source)`

**返回值** `readonly DraftVelocityChange[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [操作约定](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

[EN](../../../../en/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [ES](../../../../es/sdk/reference/typescript/tools.md#plandraftvelocityclipedits)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将合格的托管候选人与明确的直接得分目的地联系起来。

~~~typescript
planDraftVelocityClipEdits(candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[], proposals: readonly DraftOwnedVelocityChange[]): readonly DraftClipVelocityEdit[]
~~~

**调用方式** `planDraftVelocityClipEdits(candidates, targets, proposals)`

**返回值** `readonly DraftClipVelocityEdit[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[EN](../../../../en/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [JA](../../../../ja/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [ES](../../../../es/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch)

**使用场景**　在提交之前审查多个设备的变更提案。

**可以获得什么**　对照修订和值，查看各目标及整批的判定。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

批量审核前，将指定参数与当前目录值和权限进行核对。

~~~typescript
previewDraftGlobalMixBatch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest): DraftGlobalMixBatchPreview
~~~

**调用方式** `previewDraftGlobalMixBatch(inventory, request)`

**返回值** `DraftGlobalMixBatchPreview`

[声明](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [操作约定](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [调用示例](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsyncclient) · [JA](../../../../ja/sdk/reference/typescript/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsyncclient)

**使用场景**　我想在更新工具的背面视图时删除延迟的回复。

**可以获得什么**　只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

跟踪一个工具订阅的最新可读视图。创建一个新的客户端重新连接。

~~~typescript
ProjectSyncClient
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(initial: ProjectSyncSnapshot): ProjectSyncClient` | — |
| `get snapshot: ProjectSyncSnapshot \| undefined` | 新鲜的视野,在新鲜时不可用,或者在关闭后。 |
| `notify(notice: Omit<ProjectSyncSnapshot, "view">): boolean` | 应用一个更新的通知,隐藏钢板视图;忽略复制和其他订阅。 |
| `readRequest(): Omit<ProjectSyncSnapshot, "view"> \| undefined` | 订阅和最低修订将转移到主机的Snapshot读者。 |
| `accept(snapshot: ProjectSyncSnapshot): boolean` | 主持人确认权限和编辑范围的提议接受。 只接受完整的回复,如果满足最新的突出更新。 |
| `disconnect(): void` | 隐藏视图并忽略所有迟到的回复这个连接。 |

[声明](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [操作约定](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsynchost) · [JA](../../../../ja/sdk/reference/typescript/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsynchost)

**使用场景**　我想告诉你确定的编辑到打开相同的歌曲的多个工具。

**可以获得什么**　提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

序列化、进程中的项目同步主机为一个独特地识别的开放项目。

~~~typescript
ProjectSyncHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(instanceId: string, views: ReadonlyMap<string, ByteSequence>): ProjectSyncHost` | — |
| `get projectRevision: number` | — |
| `subscribe(scope: string): ProjectSyncSnapshot` | 记录主机授权范围,并在一个操作中返回其初始截图。 |
| `replaceSubscription(subscriptionId: string, scope: string): ProjectSyncSnapshot` | 替换有效订阅，仅返回当前修订中新授权的视图。 |
| `notice(subscriptionId: string, afterRevision: number): Omit<ProjectSyncSnapshot, "view"> \| undefined` | 返回最新的通讯通知,而不消耗它;呼叫者在音频和UI焦点外进行调查。 |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | 在指定名称空间中保存的检查点下载。 请在当前修订中查看完整的授权观点。 |
| `publishCommitted(expectedRevision: number, views: ReadonlyMap<string, ByteSequence>): number` | 发布一个承诺编辑或 Undo 的所有项目。否定和拒绝的编辑不应称之为此。 |
| `unsubscribe(subscriptionId: string): void` | 取消一份订阅。重新订阅提出新鲜的标识。 |
| `close(): void` | 已使用的 SQLite 存储先关闭连接。 终止所有订阅,并拒绝随后的阅读。 |

[声明](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [操作约定](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[EN](../../../../en/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [JA](../../../../ja/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsyncsnapshot)

**使用场景**　我想用相同的修改来重新阅读显示范围之外的 harmony 等。

**可以获得什么**　接收订阅ID和修改相关的阅读专用视图。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
ProjectSyncSnapshot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `subscriptionId: string` | — |
| `projectRevision: number` | — |
| `view: ByteSequence` | — |

[声明](../../../../../../sdk/typescript/src/tool-project-sync.ts#L4) · [操作约定](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## readDraftScaleContext

[EN](../../../../en/sdk/reference/typescript/tools.md#readdraftscalecontext) · [JA](../../../../ja/sdk/reference/typescript/tools.md#readdraftscalecontext) · [ES](../../../../es/sdk/reference/typescript/tools.md#readdraftscalecontext)

**使用场景**　把选中小节的和弦与音阶交给工具。

**可以获得什么**　按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

阅读在其作者顺序中交叉的核心和谐配置。

~~~typescript
readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number): { original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }
~~~

**调用方式** `readDraftScaleContext(source, maxByteLength, startTick, endTick)`

**返回值** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes)

**使用场景**　追踪 comp 输出音符来自哪条原始 take。

**可以获得什么**　根据 take 与输出音符的对应关系找出需编辑的输出音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在所选的 Comp 的作者输出剪辑中明确选择的笔记。

~~~typescript
resolveDraftCoreCompOutputNotes(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[]): readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]
~~~

**调用方式** `resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)`

**返回值** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans)

**使用场景**　编辑中途切换 take 的选区内的音符力度。

**可以获得什么**　将 comp 的每段区间与所属 take 对应，确定力度编辑范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在查看主机选择的 Comp 之前,验证 Core Take Groups。

~~~typescript
resolveDraftCoreVelocityCompSpans(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**调用方式** `resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)`

**返回值** `readonly DraftVelocityOwnerSpan[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans)

**使用场景**　编辑中途切换 take 的选区内的音符力度。

**可以获得什么**　将 comp 的每段区间与所属 take 对应，确定力度编辑范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将主机所选择的 Core Comp 区域列表设计到可编辑的所有权范围。

~~~typescript
resolveDraftVelocityCompSpans(trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**调用方式** `resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)`

**返回值** `readonly DraftVelocityOwnerSpan[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes)

**使用场景**　按所属 take 或轨道拆分待编辑选区。

**可以获得什么**　取得各所有者对应的音符和时间区间，避免误改其他声部。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

解决每个采用所有权间隔的备忘录候选人。

~~~typescript
resolveDraftVelocityOwnerNotes(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[], owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number): readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]
~~~

**调用方式** `resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)`

**返回值** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans)

**使用场景**　按所属 take 或轨道拆分待编辑选区。

**可以获得什么**　取得各所有者对应的音符和时间区间，避免误改其他声部。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

使用主持人采用的 Take/Clip 所有权分配一个编辑范围。

~~~typescript
resolveDraftVelocityOwnerSpans(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[]): readonly DraftVelocityOwnerSpan[]
~~~

**调用方式** `resolveDraftVelocityOwnerSpans(startTick, endTick, spans)`

**返回值** `readonly DraftVelocityOwnerSpan[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityscope)

**使用场景**　按轨道、take 或选区确定可编辑的音符。

**可以获得什么**　定位目标 tick 区间与音符，限定力度提案的作用范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在活跃带中解决主机提供的范围,而无需实现缺失的速度。

~~~typescript
resolveDraftVelocityScope(notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number, selectedNoteIds?: readonly string[]): readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]
~~~

**调用方式** `resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)`

**返回值** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[EN](../../../../en/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange)

**使用场景**　按轨道、take 或选区确定可编辑的音符。

**可以获得什么**　定位目标 tick 区间与音符，限定力度提案的作用范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

解决一个核心字符或部分 ID 在分数字符中。

~~~typescript
resolveDraftVelocityTargetRange(source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string, bounds?: { readonly startTick: number; readonly endTick: number }): Readonly<{ startTick: number; endTick: number; }> | null
~~~

**调用方式** `resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)`

**返回值** `Readonly<{ startTick: number; endTick: number; }> | null`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[EN](../../../../en/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [JA](../../../../ja/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [ES](../../../../es/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters)

**使用场景**　提出编辑方案前按轨道及参数条件筛选混音清单。

**可以获得什么**　获取匹配的目标 ID、项目修订与目录修订。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

从已验证的快照选择参数目标，项目内容保持原状。

~~~typescript
selectDraftGlobalMixParameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery = {}): DraftGlobalMixParameterSelection
~~~

**调用方式** `selectDraftGlobalMixParameters(inventory, query)`

**返回值** `DraftGlobalMixParameterSelection`

[声明](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [操作约定](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [调用示例](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#stagedraftnotesplits)

**使用场景**　给分割音符分配 ID，提交前检查冲突。

**可以获得什么**　取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在同一项目审查中将托管提供的ID分配给一个提议。

~~~typescript
stageDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number, reservedIds: readonly string[], newNoteIds: readonly string[]): readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]
~~~

**调用方式** `stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)`

**返回值** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[声明](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [JA](../../../../ja/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#stagedraftscaleadditions)

**使用场景**　添加音阶前检查与现有音阶或其他编辑的冲突。

**可以获得什么**　将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

阶段补充对主机的当前审查和现有规模投注。

~~~typescript
stageDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number, existing: readonly DraftScalePlacement[]): readonly DraftScaleAddition[]
~~~

**调用方式** `stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)`

**返回值** `readonly DraftScaleAddition[]`

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## ToolCapabilities

[EN](../../../../en/sdk/reference/typescript/tools.md#toolcapabilities) · [JA](../../../../ja/sdk/reference/typescript/tools.md#toolcapabilities) · [ES](../../../../es/sdk/reference/typescript/tools.md#toolcapabilities)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
ToolCapabilities
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revisions: readonly number[]` | — |
| `operations: readonly ToolOperation[]` | — |

**使用的** [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) · [negotiateDraftTool](tools.md#negotiatedrafttool) · [parseDraftToolDescription](tools.md#parsedrafttooldescription)

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L19)

## ToolOperation

[EN](../../../../en/sdk/reference/typescript/tools.md#tooloperation) · [JA](../../../../ja/sdk/reference/typescript/tools.md#tooloperation) · [ES](../../../../es/sdk/reference/typescript/tools.md#tooloperation)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
ToolOperation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `operation: string` | — |
| `target: string` | — |
| `requiredHostFeatures: readonly string[]` | — |

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L13)

## ToolProposalRequest

[EN](../../../../en/sdk/reference/typescript/tools.md#toolproposalrequest) · [JA](../../../../ja/sdk/reference/typescript/tools.md#toolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#toolproposalrequest)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~typescript
ToolProposalRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: number` | — |
| `operation: string` | — |
| `target: string` | — |
| `input: unknown` | — |

**使用的** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[声明](../../../../../../sdk/typescript/src/tool-negotiation.ts#L24)

## writeDraftCoreCompOutputVelocities

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities)

**使用场景**　修改已采纳 comp 输出音符的力度。

**可以获得什么**　取得已更新相应输出音符力度的乐谱或项目包。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

准备一个速度编辑,仅适用于明确选择的 Comp 的作者输出。

~~~typescript
writeDraftCoreCompOutputVelocities(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**调用方式** `await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorenotesplits)

**使用场景**　在独立 .ostf 乐谱中细分长音，并可在中间留出休止。

**可以获得什么**　得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![将Pitch 60的持久声音分为相同高度的2个声音。](../../../../../images/api/zh/note-split.svg)

在此独立 Core 示例中，原本在 800～1040 tick 持续发声的音符拆为两个同音高音符，分别占 800～900 和 920～1040 tick。中间的 20 tick 为休止。

准备一个编辑,以将笔记导向一个基本独立的核心 5.4 分数。

~~~typescript
writeDraftCoreNoteSplits(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**调用方式** `await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[声明](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorenotevelocities)

**使用场景**　在独立 .ostf 乐谱中加强或减弱选中音符的力度。

**可以获得什么**　得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![3 音速的比较。只有兩個選擇的聲音會改變。](../../../../../images/api/zh/velocity.svg)

在这个独立 Core 编辑示例中，第一个音符的力度从 60 改为 70。第二个原本未设置力度，现设为 50。选区外音符的力度保持为 55。

准备一个单独的核心编辑,以便明确选择的直接剪辑笔记。

~~~typescript
writeDraftCoreNoteVelocities(source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>
~~~

**调用方式** `writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)`

**返回值** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorescaleadditions)

**使用场景**　把已协商的音阶写入歌曲，使其他应用能直接读取。

**可以获得什么**　得到已在选中区间添加音阶的乐谱或受支持的项目包。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个单独的分数,只有选择的尺寸范围扩展。

~~~typescript
writeDraftCoreScaleAdditions(source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number, startTick: number, endTick: number, proposal: Uint8Array): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**调用方式** `await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[声明](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

[EN](../../../../en/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

准备一个候选人,以分开的直接剪辑所有者在一个被打破的分数。

~~~typescript
writeDraftCoreVelocityBatch(source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**调用方式** `await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[声明](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
