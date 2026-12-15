<a id="python--discover-tools-and-propose-edits"></a>
# Python · 发现工具并提出编辑建议

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](tools.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/tools.md)



发现工具并提出编辑建议

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [check_draft_tool_parameter_proposal](#check_draft_tool_parameter_proposal) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](#draft_vst3_tool_discovery_id) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [DraftCoreNoteSplitOutput](#draftcorenotesplitoutput) | 分割音符后，在保存前对比编辑前后的独立乐谱。 | 查看分割前原件、分割后输出及重新读取的检查结果。 |
| [DraftCoreVelocityOutput](#draftcorevelocityoutput) | 保存独立乐谱前复核力度编辑结果。 | 可查看原件与更新字节，以及重新读取新乐谱的检查结果。 |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [DraftOstfpScaleHost](#draftostfpscalehost) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSelection](#draftostfpscaleselection) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftOstfpScaleSnapshot](#draftostfpscalesnapshot) | 把选区音阶编辑接入宿主的提交和撤销。 | 保留选择时的修订号及项目状态，区分建议与已保存的编辑。 |
| [DraftScaleContext](#draftscalecontext) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [DraftToolParameter](#drafttoolparameter) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterBlock](#drafttoolparameterblock) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | 在应用参数变更提案之前，检查权限、数值和时间。 | 根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。 |
| [DraftVelocityChange](#draftvelocitychange) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [encode_draft_scale_context](#encode_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [encode_draft_tool_proposal_request](#encode_draft_tool_proposal_request) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [inspect_draft_core_comp_note_links](#inspect_draft_core_comp_note_links) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [negotiate_draft_tool](#negotiate_draft_tool) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [parse_draft_global_mix_inventory](#parse_draft_global_mix_inventory) | 查看宿主清单中的轨道与设备连接 | 检查 ID、路由与设备目录是否在同一项目修订中保持一致。 |
| [parse_draft_note_splits](#parse_draft_note_splits) | 接收将长音拆成多次起音的提案。 | 读取每个分段相对原音符的起点、终点与力度。 |
| [parse_draft_scale_additions](#parse_draft_scale_additions) | 核对建议的音阶将放在所选小节的什么位置。 | 将建议音阶的 ID、起点与时长同现有布局对照。 |
| [parse_draft_tool_description](#parse_draft_tool_description) | 通过公共接口 ID 发现支持 OSTF 的工具。 | 获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。 |
| [parse_draft_tool_parameter_catalog](#parse_draft_tool_parameter_catalog) | 显示已授权的插件设置及其类型和单位。 | 返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。 |
| [parse_draft_tool_proposal_request](#parse_draft_tool_proposal_request) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [parse_draft_velocity_changes](#parse_draft_velocity_changes) | 查看工具的力度提案将改变哪些音符。 | 对照每个目标音符与建议力度，核实其选区和归属。 |
| [plan_draft_velocity_clip_edits](#plan_draft_velocity_clip_edits) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |
| [preview_draft_global_mix_batch](#preview_draft_global_mix_batch) | 在提交之前审查多个设备的变更提案 | 对照修订和值，查看各目标及整批的判定。 |
| [ProjectSyncClient](#projectsyncclient) | 更新工具的背面视图时,想破坏迟到的回复。 | 只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。 |
| [ProjectSyncHost](#projectsynchost) | 我想告诉你确定的编辑到多个工具打开相同的歌曲。 | 提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。 |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | 希望在外界的 Harmony 等,以相同的修改重新阅读。 | 接收订阅ID和修改相关的阅读专用视图。 |
| [read_draft_scale_context](#read_draft_scale_context) | 把选中小节的和弦与音阶交给工具。 | 按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。 |
| [resolve_draft_core_comp_output_notes](#resolve_draft_core_comp_output_notes) | 追踪 comp 输出音符来自哪条原始 take。 | 根据 take 与输出音符的对应关系找出需编辑的输出音符。 |
| [resolve_draft_core_velocity_comp_spans](#resolve_draft_core_velocity_comp_spans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolve_draft_velocity_comp_spans](#resolve_draft_velocity_comp_spans) | 编辑中途切换 take 的选区内的音符力度。 | 将 comp 的每段区间与所属 take 对应，确定力度编辑范围。 |
| [resolve_draft_velocity_owner_notes](#resolve_draft_velocity_owner_notes) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolve_draft_velocity_owner_spans](#resolve_draft_velocity_owner_spans) | 按所属 take 或轨道拆分待编辑选区。 | 取得各所有者对应的音符和时间区间，避免误改其他声部。 |
| [resolve_draft_velocity_scope](#resolve_draft_velocity_scope) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [resolve_draft_velocity_target_range](#resolve_draft_velocity_target_range) | 按轨道、take 或选区确定可编辑的音符。 | 定位目标 tick 区间与音符，限定力度提案的作用范围。 |
| [select_draft_global_mix_parameters](#select_draft_global_mix_parameters) | 提出编辑方案前按轨道及参数条件筛选混音清单 | 获取匹配的目标 ID、项目修订与目录修订。 |
| [stage_draft_note_splits](#stage_draft_note_splits) | 给分割音符分配 ID，提交前检查冲突。 | 取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。 |
| [stage_draft_scale_additions](#stage_draft_scale_additions) | 添加音阶前检查与现有音阶或其他编辑的冲突。 | 将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。 |
| [ToolAgreement](#toolagreement) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolCapabilities](#toolcapabilities) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolOperation](#tooloperation) | 在宿主中只显示能编辑当前选区的工具。 | 核对宿主与工具共同支持的版本、操作和目标，选出可用组合。 |
| [ToolProposalRequest](#toolproposalrequest) | 使用同一约定向不同工具请求编辑提案。 | 将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。 |
| [write_draft_core_comp_output_velocities](#write_draft_core_comp_output_velocities) | 修改已采纳 comp 输出音符的力度。 | 取得已更新相应输出音符力度的乐谱或项目包。 |
| [write_draft_core_note_splits](#write_draft_core_note_splits) | 拆分独立乐谱中的已有音符。 | 得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。 |
| [write_draft_core_note_velocities](#write_draft_core_note_velocities) | 调整独立乐谱中选定音符的重音。 | 得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。 |
| [write_draft_core_scale_additions](#write_draft_core_scale_additions) | 把已协商的音阶写入歌曲，使其他应用能直接读取。 | 得到已在选中区间添加音阶的乐谱或受支持的项目包。 |
| [write_draft_core_velocity_batch](#write_draft_core_velocity_batch) | 一次修改多个片段中的音符力度。 | 核对片段、音符及其归属，再按片段汇总为一次批量写入。 |

## check_draft_tool_parameter_proposal

[EN](../../../../en/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [JA](../../../../ja/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [ES](../../../../es/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal)

**使用场景**　在应用参数变更提案之前，检查权限、数值和时间。

**可以获得什么**　根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在确认和交给原生组件之前，校验即时提案或限定在块内的提案。

~~~python
check_draft_tool_parameter_proposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block: DraftToolParameterBlock | None=None) -> DraftToolParameterDecision
~~~

**调用方式** `check_draft_tool_parameter_proposal(catalog, request, block)`

**返回值** `DraftToolParameterDecision`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L45) · [操作约定](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [调用示例](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L108)

## DRAFT_VST3_TOOL_DISCOVERY_ID

[EN](../../../../en/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [JA](../../../../ja/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [ES](../../../../es/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
DRAFT_VST3_TOOL_DISCOVERY_ID = '20fda269-4a56-44e5-9749-5ef691965433'
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftClipVelocityEdit

[EN](../../../../en/sdk/reference/python/tools.md#draftclipvelocityedit) · [JA](../../../../ja/sdk/reference/python/tools.md#draftclipvelocityedit) · [ES](../../../../es/sdk/reference/python/tools.md#draftclipvelocityedit)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
DraftClipVelocityEdit
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `selected_note_ids: Sequence[str]` | — |
| `changes: Sequence[DraftVelocityChange]` | — |

**使用的** [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) · [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22)

## DraftCoreNoteSplitOutput

[EN](../../../../en/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [JA](../../../../ja/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [ES](../../../../es/sdk/reference/python/tools.md#draftcorenotesplitoutput)

**使用场景**　分割音符后，在保存前对比编辑前后的独立乐谱。

**可以获得什么**　查看分割前原件、分割后输出及重新读取的检查结果。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
DraftCoreNoteSplitOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**使用的** [write_draft_core_note_splits](tools.md#write_draft_core_note_splits)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14)

## DraftCoreVelocityOutput

[EN](../../../../en/sdk/reference/python/tools.md#draftcorevelocityoutput) · [JA](../../../../ja/sdk/reference/python/tools.md#draftcorevelocityoutput) · [ES](../../../../es/sdk/reference/python/tools.md#draftcorevelocityoutput)

**使用场景**　保存独立乐谱前复核力度编辑结果。

**可以获得什么**　可查看原件与更新字节，以及重新读取新乐谱的检查结果。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

~~~python
DraftCoreVelocityOutput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**使用的** [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50)

## DraftGlobalMixBatchPreview

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixbatchpreview)

**使用场景**　在提交之前审查多个设备的变更提案。

**可以获得什么**　对照修订和值，查看各目标及整批的判定。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

对混音批次的只读判定及各目标的结果。

~~~python
DraftGlobalMixBatchPreview
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: Literal['checked', 'unchanged', 'rejected', 'invalid-proposal', 'wrong-target', 'stale']` | — |
| `projectRevision: NotRequired[int]` | — |
| `targets: NotRequired[list[_TargetPreview]]` | — |

**使用的** [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L28)

## DraftGlobalMixInventory

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixinventory) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixinventory) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixinventory)

**使用场景**　查看宿主清单中的轨道与设备连接。

**可以获得什么**　检查 ID、路由与设备目录是否在同一项目修订中保持一致。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

宿主授权的单一项目修订的混音快照。

~~~python
DraftGlobalMixInventory
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `projectRevision: int` | — |
| `tracks: list[_Track]` | — |
| `routingGraph: _RoutingGraph` | — |

**使用的** [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) · [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L86) · [操作约定](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixparameterquery)

**使用场景**　提出编辑方案前按轨道及参数条件筛选混音清单。

**可以获得什么**　获取匹配的目标 ID、项目修订与目录修订。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

对宿主声明的信息和已授权 Parameter Catalog 执行精确匹配的筛选条件。

~~~python
DraftGlobalMixParameterQuery
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `trackId: str` | — |
| `trackType: _TrackType` | — |
| `roleId: str` | — |
| `routesToTrackId: str` | — |
| `instanceId: str` | — |
| `format: str` | — |
| `pluginId: str` | — |
| `pluginKind: Literal['effect', 'instrument', 'unknown']` | — |
| `manufacturer: str` | — |
| `productName: str` | — |
| `semanticId: str` | — |
| `semanticSource: Literal['vendor', 'adapter', 'host']` | — |
| `parameterType: Literal['number', 'boolean', 'choice']` | — |
| `unit: str` | — |
| `writableOnly: bool` | — |

**使用的** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L261)

## DraftGlobalMixParameterSelection

[EN](../../../../en/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixparameterselection)

**使用场景**　提出编辑方案前按轨道及参数条件筛选混音清单。

**可以获得什么**　获取匹配的目标 ID、项目修订与目录修订。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

绑定到单一项目修订及各实例目录修订的所选参数标识。

~~~python
DraftGlobalMixParameterSelection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `projectId: str` | — |
| `projectRevision: int` | — |
| `targets: list[_ParameterTarget]` | — |

**使用的** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L290)

## DraftOstfpScaleHost

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscalehost) · [JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscalehost)

**使用场景**　把选区音阶编辑接入宿主的提交和撤销。

**可以获得什么**　保留选择时的修订号及项目状态，区分建议与已保存的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

一个项目的编辑状态。客人拥有可持续的存储。

~~~python
DraftOstfpScaleHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool=False)` | — |
| `snapshot(self) -> DraftOstfpScaleSnapshot` | 编辑屏幕显示主持人目前保持的状态和修改。 |
| `select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection` | 选择操作对象,并获得与当时状态相关的选项。 |
| `stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction` | 审查对选择的建议,并在确认之前创建编辑交易。 |
| `commit(self, transaction: object) -> DraftOstfpScaleSnapshot` | 准备的编辑与现状相匹配,确定并获得结果。 |
| `discard(self, transaction: object) -> bool` | 取消已确定的编辑草案。 |
| `undo(self) -> DraftOstfpScaleSnapshot` | 已确定的直前编辑取消并获得恢复后状态。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) · [操作约定](../../API_REFERENCE.md#note-split-editing)

## DraftOstfpScaleSelection

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscaleselection) · [JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscaleselection) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscaleselection)

**使用场景**　把选区音阶编辑接入宿主的提交和撤销。

**可以获得什么**　保留选择时的修订号及项目状态，区分建议与已保存的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpScaleSelection
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: int` | — |
| `context: DraftScaleContext` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20)

## DraftOstfpScaleSnapshot

[EN](../../../../en/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscalesnapshot)

**使用场景**　把选区音阶编辑接入宿主的提交和撤销。

**可以获得什么**　保留选择时的修订号及项目状态，区分建议与已保存的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
DraftOstfpScaleSnapshot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: int` | — |
| `archive: ByteSequence` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14)

## DraftScaleContext

[EN](../../../../en/sdk/reference/python/tools.md#draftscalecontext) · [JA](../../../../ja/sdk/reference/python/tools.md#draftscalecontext) · [ES](../../../../es/sdk/reference/python/tools.md#draftscalecontext)

**使用场景**　把选中小节的和弦与音阶交给工具。

**可以获得什么**　按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
DraftScaleContext
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `chords: tuple[dict, ...]` | — |
| `scales: tuple[dict, ...]` | — |

**使用的** [encode_draft_scale_context](tools.md#encode_draft_scale_context) · [read_draft_scale_context](tools.md#read_draft_scale_context)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20)

## DraftToolParameter

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameter) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameter) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameter)

**使用场景**　显示已授权的插件设置及其类型和单位。

**可以获得什么**　返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

宿主通过当前读取权限公开的参数。

~~~python
DraftToolParameter = _Number | _Boolean | _Choice
~~~

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L62)

## DraftToolParameterBlock

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameterblock) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameterblock) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameterblock)

**使用场景**　在应用参数变更提案之前，检查权限、数值和时间。

**可以获得什么**　根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

由宿主签发的自动化块，帧数为正的 uint32 值。

~~~python
DraftToolParameterBlock
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `frameCount: int` | — |
| `linearParameterIds: NotRequired[list[str]]` | — |

**使用的** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L11) · [操作约定](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparametercatalog) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparametercatalog) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparametercatalog)

**使用场景**　显示已授权的插件设置及其类型和单位。

**可以获得什么**　返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

针对一个已打开项目、插件实例和目录修订版本的带类型快照。

~~~python
DraftToolParameterCatalog
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `instanceId: str` | — |
| `projectRevision: int` | — |
| `catalogRevision: int` | — |
| `plugin: _Plugin` | — |
| `parameters: list[DraftToolParameter]` | — |

**使用的** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L70) · [操作约定](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[EN](../../../../en/sdk/reference/python/tools.md#drafttoolparameterdecision) · [JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameterdecision) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameterdecision)

**使用场景**　在应用参数变更提案之前，检查权限、数值和时间。

**可以获得什么**　根据当前已授权的目录，返回能否预览或拒绝原因。以宿主签发的块校验自动化点。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在确认和交给原生组件之前，对带类型提案作出的判定。

~~~python
DraftToolParameterDecision = Literal['checked', 'unchanged', 'invalid-proposal', 'wrong-target', 'denied', 'stale', 'catalog-changed', 'invalid-value', 'stale-block', 'invalid-point']
~~~

**使用的** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L19) · [操作约定](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftVelocityChange

[EN](../../../../en/sdk/reference/python/tools.md#draftvelocitychange) · [JA](../../../../ja/sdk/reference/python/tools.md#draftvelocitychange) · [ES](../../../../es/sdk/reference/python/tools.md#draftvelocitychange)

**使用场景**　查看工具的力度提案将改变哪些音符。

**可以获得什么**　对照每个目标音符与建议力度，核实其选区和归属。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
DraftVelocityChange
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `note_id: str` | — |
| `before: int \| None` | — |
| `after: int` | — |

**使用的** [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) · [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) · [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encode_draft_scale_context

[EN](../../../../en/sdk/reference/python/tools.md#encode_draft_scale_context) · [JA](../../../../ja/sdk/reference/python/tools.md#encode_draft_scale_context) · [ES](../../../../es/sdk/reference/python/tools.md#encode_draft_scale_context)

**使用场景**　把选中小节的和弦与音阶交给工具。

**可以获得什么**　按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

只输入 IScaleProposal 的公共审查 1 请求字段。

~~~python
encode_draft_scale_context(context: DraftScaleContext) -> bytes
~~~

**调用方式** `encode_draft_scale_context(context)`

**返回值** `bytes`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L38)

## encode_draft_tool_proposal_request

[EN](../../../../en/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [JA](../../../../ja/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [ES](../../../../es/sdk/reference/python/tools.md#encode_draft_tool_proposal_request)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

与呼叫者的原始 JSON 输入比特编码合并的操作。

~~~python
encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str], operation: str, input_json: bytes) -> bytes
~~~

**调用方式** `encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)`

**返回值** `bytes`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) · [操作约定](../../API_REFERENCE.md#共通のツール提案要求) · [调用示例](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L347)

## inspect_draft_core_comp_note_links

[EN](../../../../en/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [JA](../../../../ja/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [ES](../../../../es/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links)

**使用场景**　追踪 comp 输出音符来自哪条原始 take。

**可以获得什么**　根据 take 与输出音符的对应关系找出需编辑的输出音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

阅读所选的 Comp 的声明源到输出笔记链接顺序。

~~~python
inspect_draft_core_comp_note_links(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str) -> dict
~~~

**调用方式** `inspect_draft_core_comp_note_links(source, max_byte_length, max_checks, group_id, comp_id)`

**返回值** `dict`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L312)

## negotiate_draft_tool

[EN](../../../../en/sdk/reference/python/tools.md#negotiate_draft_tool) · [JA](../../../../ja/sdk/reference/python/tools.md#negotiate_draft_tool) · [ES](../../../../es/sdk/reference/python/tools.md#negotiate_draft_tool)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在申报顺序中选择最高的共享审查和合格操作。

~~~python
negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None
~~~

**调用方式** `negotiate_draft_tool(host, tool, target, features)`

**返回值** `ToolAgreement | None`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/check_parameter_pipe.py#L72)

## parse_draft_global_mix_inventory

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_global_mix_inventory)

**使用场景**　查看宿主清单中的轨道与设备连接。

**可以获得什么**　检查 ID、路由与设备目录是否在同一项目修订中保持一致。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

选择轨道或设备前，验证来自本地管道或 MCP 的混音清单。

~~~python
parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory
~~~

**调用方式** `parse_draft_global_mix_inventory(source)`

**返回值** `DraftGlobalMixInventory`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L247) · [操作约定](../../API_REFERENCE.md#read-a-global-mix-inventory) · [调用示例](../../../../../../examples/sdk/tools-editing/check_parameter_mcp.py#L278)

## parse_draft_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_note_splits) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_note_splits)

**使用场景**　接收将长音拆成多次起音的提案。

**可以获得什么**　读取每个分段相对原音符的起点、终点与力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

查看提议的冲击对主持人所选择的笔记间隔。

~~~python
parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**调用方式** `parse_draft_note_splits(source, selected_notes)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.py#L138)

## parse_draft_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_scale_additions) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_scale_additions)

**使用场景**　核对建议的音阶将放在所选小节的什么位置。

**可以获得什么**　将建议音阶的 ID、起点与时长同现有布局对照。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在主持人站前,确认一个有限的额外付费负载。

~~~python
parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**调用方式** `parse_draft_scale_additions(source, start_tick, end_tick)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L47)

## parse_draft_tool_description

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_description) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_description) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_description)

**使用场景**　通过公共接口 ID 发现支持 OSTF 的工具。

**可以获得什么**　获取或提供能力描述，核对其大小和内容，按插件声明判断支持哪些操作。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在尝试谈判之前,将限制 UTF-8 描述器解密。

~~~python
parse_draft_tool_description(source: bytes) -> ToolCapabilities
~~~

**调用方式** `parse_draft_tool_description(source)`

**返回值** `ToolCapabilities`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) · [操作约定](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [调用示例](../../../../../../examples/sdk/tools-editing/check_native_velocity_edit.py#L44)

## parse_draft_tool_parameter_catalog

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog)

**使用场景**　显示已授权的插件设置及其类型和单位。

**可以获得什么**　返回经过校验的值域、选项、转换方式、权限和当前值，以便选择要进行的编辑。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

读取大小受限的参数目录草案，并按声明的取值域校验参数值。

~~~python
parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog
~~~

**调用方式** `parse_draft_tool_parameter_catalog(source)`

**返回值** `DraftToolParameterCatalog`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L172) · [操作约定](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [调用示例](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L171)

## parse_draft_tool_proposal_request

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_proposal_request)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

确认常见请求包装。操作适配器验证输入。

~~~python
parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest
~~~

**调用方式** `parse_draft_tool_proposal_request(source)`

**返回值** `ToolProposalRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) · [操作约定](../../API_REFERENCE.md#共通のツール提案要求) · [调用示例](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L116)

## parse_draft_velocity_changes

[EN](../../../../en/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_velocity_changes)

**使用场景**　查看工具的力度提案将改变哪些音符。

**可以获得什么**　对照每个目标音符与建议力度，核实其选区和归属。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

仅限于提议的变更。选择和项目身份属于主持人。

~~~python
parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]
~~~

**调用方式** `parse_draft_velocity_changes(source)`

**返回值** `tuple[DraftVelocityChange, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) · [操作约定](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [调用示例](../../../../../../examples/sdk/tools-editing/check_native_apply_interleave.py#L58)

## plan_draft_velocity_clip_edits

[EN](../../../../en/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [JA](../../../../ja/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [ES](../../../../es/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将合格的托管候选人与明确的直接得分目的地联系起来。

~~~python
plan_draft_velocity_clip_edits(candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]], proposals: Sequence[Mapping[str, object]]) -> tuple[DraftClipVelocityEdit, ...]
~~~

**调用方式** `plan_draft_velocity_clip_edits(candidates, targets, proposals)`

**返回值** `tuple[DraftClipVelocityEdit, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L162)

## preview_draft_global_mix_batch

[EN](../../../../en/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [JA](../../../../ja/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [ES](../../../../es/sdk/reference/python/tools.md#preview_draft_global_mix_batch)

**使用场景**　在提交之前审查多个设备的变更提案。

**可以获得什么**　对照修订和值，查看各目标及整批的判定。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

批量审核前，将指定参数与当前目录值和权限进行核对。

~~~python
preview_draft_global_mix_batch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest) -> DraftGlobalMixBatchPreview
~~~

**调用方式** `preview_draft_global_mix_batch(inventory, request)`

**返回值** `DraftGlobalMixBatchPreview`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L51) · [操作约定](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [调用示例](../../../../../../examples/sdk/tools-editing/plugin_parameter_host.py#L1305)

## ProjectSyncClient

[EN](../../../../en/sdk/reference/python/tools.md#projectsyncclient) · [JA](../../../../ja/sdk/reference/python/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/python/tools.md#projectsyncclient)

**使用场景**　我想在更新工具的背面视图时删除延迟的回复。

**可以获得什么**　只使用与最新通知和订阅相匹配的完整视图,在切断时可以禁用视图。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

跟踪一个工具订阅的最新可读视图。

~~~python
ProjectSyncClient
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, initial: ProjectSyncSnapshot)` | — |
| `snapshot: ProjectSyncSnapshot \| None (property)` | 编辑屏幕显示主持人目前保持的状态和修改。 返回新鲜的视图,或在新鲜和关闭后没有。 |
| `notify(self, notice: Mapping[str, object]) -> bool` | 将此订阅的更新的通知视图无效。 |
| `read_request(self) -> dict[str, str \| int] \| None` | 返回订阅和最小审查为主机Snapshot阅读器。 |
| `accept(self, snapshot: ProjectSyncSnapshot) -> bool` | 主持人确认权限和编辑范围的提议接受。 只接受一个完整的回复,满足最新的突出更新。 |
| `disconnect(self) -> None` | 隐藏视图并忽略所有迟到的回复;重新连接到一个新的客户端。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L114) · [操作约定](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[EN](../../../../en/sdk/reference/python/tools.md#projectsynchost) · [JA](../../../../ja/sdk/reference/python/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/python/tools.md#projectsynchost)

**使用场景**　我想告诉你确定的编辑到打开相同的歌曲的多个工具。

**可以获得什么**　提供每份订阅允许的视图,并通知最新修改。编辑和Undo确认时由主机发行。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

提供不可变的,主机授权的一个独特地识别的开放项目的视图。

~~~python
ProjectSyncHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, instance_id: str, views: Mapping[str, ByteSequence])` | — |
| `project_revision: int (property)` | — |
| `subscribe(self, scope: str) -> ProjectSyncSnapshot` | 记录主机授权范围,并捕获其初始视图。 |
| `replace_subscription(self, subscription_id: str, scope: str) -> ProjectSyncSnapshot` | 替换有效订阅，仅返回当前修订中新授权的视图。 |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | 返回最新的加热电缆通知,而不消耗它。 |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | 在指定名称空间中保存的检查点下载。 请在当前修订中查看完整的授权观点。 |
| `publish_committed(self, expected_revision: int, views: Mapping[str, ByteSequence]) -> int` | 发布已承诺的编辑或 Undo 的所有项目。 |
| `unsubscribe(self, subscription_id: str) -> None` | 取消订阅并取消即将到来的通知。 |
| `close(self) -> None` | 已使用的 SQLite 存储先关闭连接。 终止所有订阅,并拒绝随后的阅读。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) · [操作约定](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[EN](../../../../en/sdk/reference/python/tools.md#projectsyncsnapshot) · [JA](../../../../ja/sdk/reference/python/tools.md#projectsyncsnapshot) · [ES](../../../../es/sdk/reference/python/tools.md#projectsyncsnapshot)

**使用场景**　我想用相同的修改来重新阅读显示范围之外的 harmony 等。

**可以获得什么**　接收订阅ID和修改相关的阅读专用视图。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
ProjectSyncSnapshot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `subscription_id: str` | — |
| `project_revision: int` | — |
| `view: ByteSequence` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) · [操作约定](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## read_draft_scale_context

[EN](../../../../en/sdk/reference/python/tools.md#read_draft_scale_context) · [JA](../../../../ja/sdk/reference/python/tools.md#read_draft_scale_context) · [ES](../../../../es/sdk/reference/python/tools.md#read_draft_scale_context)

**使用场景**　把选中小节的和弦与音阶交给工具。

**可以获得什么**　按原有范围和顺序读取相交的和声事件，然后将上下文编码到提案请求。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

阅读在其作者顺序中交叉的核心和谐配置。

~~~python
read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext
~~~

**调用方式** `read_draft_scale_context(source, max_byte_length, start_tick, end_tick)`

**返回值** `DraftScaleContext`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L36)

## resolve_draft_core_comp_output_notes

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes)

**使用场景**　追踪 comp 输出音符来自哪条原始 take。

**可以获得什么**　根据 take 与输出音符的对应关系找出需编辑的输出音符。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在所选的 Comp 的作者输出剪辑中明确选择的笔记。

~~~python
resolve_draft_core_comp_output_notes(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**调用方式** `resolve_draft_core_comp_output_notes(source, max_byte_length, max_checks, group_id, comp_id, note_ids)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L262)

## resolve_draft_core_velocity_comp_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans)

**使用场景**　编辑中途切换 take 的选区内的音符力度。

**可以获得什么**　将 comp 的每段区间与所属 take 对应，确定力度编辑范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在查看主机选择的 Comp 之前,验证 Core Take Groups。

~~~python
resolve_draft_core_velocity_comp_spans(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**调用方式** `resolve_draft_core_velocity_comp_spans(source, max_byte_length, max_checks, group_id, comp_id, start_tick, end_tick)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L229)

## resolve_draft_velocity_comp_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans)

**使用场景**　编辑中途切换 take 的选区内的音符力度。

**可以获得什么**　将 comp 的每段区间与所属 take 对应，确定力度编辑范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

将主机所选择的 Core Comp 区域列表设计到可编辑的所有权范围。

~~~python
resolve_draft_velocity_comp_spans(track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**调用方式** `resolve_draft_velocity_comp_spans(track_id, regions, start_tick, end_tick)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L215)

## resolve_draft_velocity_owner_notes

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes)

**使用场景**　按所属 take 或轨道拆分待编辑选区。

**可以获得什么**　取得各所有者对应的音符和时间区间，避免误改其他声部。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

解决每个采用所有权间隔的备忘录候选人。

~~~python
resolve_draft_velocity_owner_notes(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]], owners: Sequence[Mapping[str, object]], default_velocity: int) -> tuple[dict, ...]
~~~

**调用方式** `resolve_draft_velocity_owner_notes(start_tick, end_tick, spans, owners, default_velocity)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L155)

## resolve_draft_velocity_owner_spans

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans)

**使用场景**　按所属 take 或轨道拆分待编辑选区。

**可以获得什么**　取得各所有者对应的音符和时间区间，避免误改其他声部。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

使用主持人采用的 Take/Clip 所有权分配一个编辑范围。

~~~python
resolve_draft_velocity_owner_spans(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**调用方式** `resolve_draft_velocity_owner_spans(start_tick, end_tick, spans)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L148)

## resolve_draft_velocity_scope

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_scope)

**使用场景**　按轨道、take 或选区确定可编辑的音符。

**可以获得什么**　定位目标 tick 区间与音符，限定力度提案的作用范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

在活跃带中解决主机提供的范围,同时保持缺失的速度。

~~~python
resolve_draft_velocity_scope(notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int, selected_note_ids: Sequence[str] | None=None) -> tuple[dict, ...]
~~~

**调用方式** `resolve_draft_velocity_scope(notes, start_tick, end_tick, default_velocity, selected_note_ids)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L151)

## resolve_draft_velocity_target_range

[EN](../../../../en/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_target_range)

**使用场景**　按轨道、take 或选区确定可编辑的音符。

**可以获得什么**　定位目标 tick 区间与音符，限定力度提案的作用范围。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

解决一个核心字符或部分 ID 在分数字符中。

~~~python
resolve_draft_velocity_target_range(source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None=None) -> dict[str, int] | None
~~~

**调用方式** `resolve_draft_velocity_target_range(source, max_byte_length, kind, identifier, bounds)`

**返回值** `dict[str, int] | None`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L184)

## select_draft_global_mix_parameters

[EN](../../../../en/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [JA](../../../../ja/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [ES](../../../../es/sdk/reference/python/tools.md#select_draft_global_mix_parameters)

**使用场景**　提出编辑方案前按轨道及参数条件筛选混音清单。

**可以获得什么**　获取匹配的目标 ID、项目修订与目录修订。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

从已验证的快照选择参数目标，项目内容保持原状。

~~~python
select_draft_global_mix_parameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery | None=None) -> DraftGlobalMixParameterSelection
~~~

**调用方式** `select_draft_global_mix_parameters(inventory, query)`

**返回值** `DraftGlobalMixParameterSelection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L316) · [操作约定](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [调用示例](../../../../../../sdk/python/tests/test_tool_global_batch.py#L19)

## stage_draft_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#stage_draft_note_splits) · [JA](../../../../ja/sdk/reference/python/tools.md#stage_draft_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#stage_draft_note_splits)

**使用场景**　给分割音符分配 ID，提交前检查冲突。

**可以获得什么**　取得在首个音符保留原 ID、为新增音符分配新 ID 的编辑计划。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

在同一项目审查中将托管提供的ID分配给一个提议。

~~~python
stage_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int, reserved_ids: Sequence[str], new_note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**调用方式** `stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L125)

## stage_draft_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#stage_draft_scale_additions) · [JA](../../../../ja/sdk/reference/python/tools.md#stage_draft_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#stage_draft_scale_additions)

**使用场景**　添加音阶前检查与现有音阶或其他编辑的冲突。

**可以获得什么**　将核对过修订号、ID 和区间重叠的添加提案交给宿主提交。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core) · [OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

阶段补充对主机的当前审查和现有规模投注。

~~~python
stage_draft_scale_additions(source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int, existing: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**调用方式** `stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing)`

**返回值** `tuple[dict, ...]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L447)

## ToolAgreement

[EN](../../../../en/sdk/reference/python/tools.md#toolagreement) · [JA](../../../../ja/sdk/reference/python/tools.md#toolagreement) · [ES](../../../../es/sdk/reference/python/tools.md#toolagreement)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
ToolAgreement
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: int` | — |
| `operations: list[str]` | — |

**使用的** [negotiate_draft_tool](tools.md#negotiate_draft_tool)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24)

## ToolCapabilities

[EN](../../../../en/sdk/reference/python/tools.md#toolcapabilities) · [JA](../../../../ja/sdk/reference/python/tools.md#toolcapabilities) · [ES](../../../../es/sdk/reference/python/tools.md#toolcapabilities)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
ToolCapabilities
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revisions: Sequence[int]` | — |
| `operations: Sequence[ToolOperation]` | — |

**使用的** [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) · [negotiate_draft_tool](tools.md#negotiate_draft_tool) · [parse_draft_tool_description](tools.md#parse_draft_tool_description)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19)

## ToolOperation

[EN](../../../../en/sdk/reference/python/tools.md#tooloperation) · [JA](../../../../ja/sdk/reference/python/tools.md#tooloperation) · [ES](../../../../es/sdk/reference/python/tools.md#tooloperation)

**使用场景**　在宿主中只显示能编辑当前选区的工具。

**可以获得什么**　核对宿主与工具共同支持的版本、操作和目标，选出可用组合。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
ToolOperation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `operation: str` | — |
| `target: str` | — |
| `requiredHostFeatures: Sequence[str]` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13)

## ToolProposalRequest

[EN](../../../../en/sdk/reference/python/tools.md#toolproposalrequest) · [JA](../../../../ja/sdk/reference/python/tools.md#toolproposalrequest) · [ES](../../../../es/sdk/reference/python/tools.md#toolproposalrequest)

**使用场景**　使用同一约定向不同工具请求编辑提案。

**可以获得什么**　将协商的操作和目标发给兼容工具，由宿主提交其接受的提案。

**所属规范领域**　[OSTF 工具](../../../../../OVERVIEW.zh.md#tools)

~~~python
ToolProposalRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: int` | — |
| `operation: str` | — |
| `target: str` | — |
| `input: object` | — |

**使用的** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29)

## write_draft_core_comp_output_velocities

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities)

**使用场景**　修改已采纳 comp 输出音符的力度。

**可以获得什么**　取得已更新相应输出音符力度的乐谱或项目包。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

准备一个速度编辑,仅适用于明确选择的 Comp 的作者输出。

~~~python
write_draft_core_comp_output_velocities(source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**调用方式** `write_draft_core_comp_output_velocities(source, expected, max_byte_length, max_checks, group_id, comp_id, selected_note_ids, changes)`

**返回值** `DraftCoreVelocityOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L240)

## write_draft_core_note_splits

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_note_splits) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_note_splits)

**使用场景**　在独立 .ostf 乐谱中细分长音，并可在中间留出休止。

**可以获得什么**　得到已拆分指定片段内音符的 Core。可为各次起音指定起止位置和力度。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![将Pitch 60的持久声音分为相同高度的2个声音。](../../../../../images/api/zh/note-split.svg)

在此独立 Core 示例中，原本在 800～1040 tick 持续发声的音符拆为两个同音高音符，分别占 800～900 和 920～1040 tick。中间的 20 tick 为休止。

准备一个编辑,以导向基线或本地核心分数中的笔记。

~~~python
write_draft_core_note_splits(source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str]) -> DraftCoreNoteSplitOutput
~~~

**调用方式** `write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids)`

**返回值** `DraftCoreNoteSplitOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/host.py#L83)

## write_draft_core_note_velocities

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_note_velocities)

**使用场景**　在独立 .ostf 乐谱中加强或减弱选中音符的力度。

**可以获得什么**　得到更新了指定片段直属音符力度的 Core，音高、起点和时长均保留。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

![3 音速的比较。只有兩個選擇的聲音會改變。](../../../../../images/api/zh/velocity.svg)

在这个独立 Core 编辑示例中，第一个音符的力度从 60 改为 70。第二个原本未设置力度，现设为 50。选区外音符的力度保持为 55。

准备单独的核心输出,以便直接由一个剪辑所拥有的选定的笔记。

~~~python
write_draft_core_note_velocities(source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**调用方式** `write_draft_core_note_velocities(source, max_byte_length, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes)`

**返回值** `DraftCoreVelocityOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) · [操作约定](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [调用示例](../../../../../../examples/sdk/tools-editing/host.py#L133)

## write_draft_core_scale_additions

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_scale_additions)

**使用场景**　把已协商的音阶写入歌曲，使其他应用能直接读取。

**可以获得什么**　得到已在选中区间添加音阶的乐谱或受支持的项目包。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

创建一个单独的分数,只有选择的尺寸范围扩展。

~~~python
write_draft_core_scale_additions(source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int, start_tick: int, end_tick: int, proposal: bytes) -> DraftCoreScaleOutput
~~~

**调用方式** `write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal)`

**返回值** `DraftCoreScaleOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L61)

## write_draft_core_velocity_batch

[EN](../../../../en/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_velocity_batch)

**使用场景**　一次修改多个片段中的音符力度。

**可以获得什么**　核对片段、音符及其归属，再按片段汇总为一次批量写入。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

准备一个候选人,以分开的直接剪辑所有者在一个被打破的分数。

~~~python
write_draft_core_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int, edits: Sequence[DraftClipVelocityEdit]) -> DraftCoreVelocityOutput
~~~

**调用方式** `write_draft_core_velocity_batch(source, expected, max_byte_length, edits)`

**返回值** `DraftCoreVelocityOutput`

[声明](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) · [操作约定](../../API_REFERENCE.md#note-split-editing) · [调用示例](../../../../../../sdk/python/tests/test_tool_negotiation.py#L345)
