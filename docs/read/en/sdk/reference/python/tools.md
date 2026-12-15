# Python · Discover tools and propose edits

[![English](../../../../../images/nav/lang-en.svg)](tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/tools.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/tools.md)



Discover tools and propose edits

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [check_draft_tool_parameter_proposal](#check_draft_tool_parameter_proposal) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DRAFT_VST3_TOOL_DISCOVERY_ID](#draft_vst3_tool_discovery_id) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [DraftCoreNoteSplitOutput](#draftcorenotesplitoutput) | Compare a standalone score before and after a note split. | Inspect the original, split output and results of reading it back. |
| [DraftCoreVelocityOutput](#draftcorevelocityoutput) | Review a velocity edit before saving a standalone score. | Compare original and updated bytes and inspect the reread score. |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | Review proposed changes to several devices before committing | Check revisions and values and see the decision for each target and for the batch. |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | Inspect track and device connections in a mix inventory from the host | Check that IDs, routes and individual catalogs agree at one project revision. |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [DraftOstfpScaleHost](#draftostfpscalehost) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftOstfpScaleSelection](#draftostfpscaleselection) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftOstfpScaleSnapshot](#draftostfpscalesnapshot) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftScaleContext](#draftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [DraftToolParameter](#drafttoolparameter) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [DraftToolParameterBlock](#drafttoolparameterblock) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftVelocityChange](#draftvelocitychange) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [encode_draft_scale_context](#encode_draft_scale_context) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [encode_draft_tool_proposal_request](#encode_draft_tool_proposal_request) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [inspect_draft_core_comp_note_links](#inspect_draft_core_comp_note_links) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [negotiate_draft_tool](#negotiate_draft_tool) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [parse_draft_global_mix_inventory](#parse_draft_global_mix_inventory) | Inspect track and device connections in a mix inventory from the host | Check that IDs, routes and individual catalogs agree at one project revision. |
| [parse_draft_note_splits](#parse_draft_note_splits) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [parse_draft_scale_additions](#parse_draft_scale_additions) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [parse_draft_tool_description](#parse_draft_tool_description) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [parse_draft_tool_parameter_catalog](#parse_draft_tool_parameter_catalog) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [parse_draft_tool_proposal_request](#parse_draft_tool_proposal_request) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [parse_draft_velocity_changes](#parse_draft_velocity_changes) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [plan_draft_velocity_clip_edits](#plan_draft_velocity_clip_edits) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [preview_draft_global_mix_batch](#preview_draft_global_mix_batch) | Review proposed changes to several devices before committing | Check revisions and values and see the decision for each target and for the batch. |
| [ProjectSyncClient](#projectsyncclient) | Updated the back view of the tool, I want to destroy the delayed response. | Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting. |
| [ProjectSyncHost](#projectsynchost) | I want to inform you of the confirmed editing to multiple tools that open the same song. | Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed. |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | I would like to read the harmony outside the display range and so on with the same modification. | Get a subscription ID and modified reading-specific view. |
| [read_draft_scale_context](#read_draft_scale_context) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [resolve_draft_core_comp_output_notes](#resolve_draft_core_comp_output_notes) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [resolve_draft_core_velocity_comp_spans](#resolve_draft_core_velocity_comp_spans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolve_draft_velocity_comp_spans](#resolve_draft_velocity_comp_spans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolve_draft_velocity_owner_notes](#resolve_draft_velocity_owner_notes) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolve_draft_velocity_owner_spans](#resolve_draft_velocity_owner_spans) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolve_draft_velocity_scope](#resolve_draft_velocity_scope) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [resolve_draft_velocity_target_range](#resolve_draft_velocity_target_range) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [select_draft_global_mix_parameters](#select_draft_global_mix_parameters) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [stage_draft_note_splits](#stage_draft_note_splits) | Assign IDs to a note split and check conflicts before committing. | Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes. |
| [stage_draft_scale_additions](#stage_draft_scale_additions) | Check for clashes with existing scales or edits before inserting a scale. | Pass the host a proposal checked for revision, IDs and overlapping intervals. |
| [ToolAgreement](#toolagreement) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [ToolCapabilities](#toolcapabilities) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [ToolOperation](#tooloperation) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [ToolProposalRequest](#toolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [write_draft_core_comp_output_velocities](#write_draft_core_comp_output_velocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [write_draft_core_note_splits](#write_draft_core_note_splits) | Split an authored note in a standalone score. | Get Core with the selected clip note split. Specify start, end and velocity for each attack. |
| [write_draft_core_note_velocities](#write_draft_core_note_velocities) | Adjust the accents of selected notes in a standalone score. | Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved. |
| [write_draft_core_scale_additions](#write_draft_core_scale_additions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [write_draft_core_velocity_batch](#write_draft_core_velocity_batch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

## check_draft_tool_parameter_proposal

[JA](../../../../ja/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [ES](../../../../es/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal) · [ZH](../../../../zh/sdk/reference/python/tools.md#check_draft_tool_parameter_proposal)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Check an immediate or block-scoped proposal before confirmation and native dispatch.

~~~python
check_draft_tool_parameter_proposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block: DraftToolParameterBlock | None=None) -> DraftToolParameterDecision
~~~

**Call** `check_draft_tool_parameter_proposal(catalog, request, block)`

**Returns** `DraftToolParameterDecision`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L45) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Usage example](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L108)

## DRAFT_VST3_TOOL_DISCOVERY_ID

[JA](../../../../ja/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [ES](../../../../es/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id) · [ZH](../../../../zh/sdk/reference/python/tools.md#draft_vst3_tool_discovery_id)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
DRAFT_VST3_TOOL_DISCOVERY_ID = '20fda269-4a56-44e5-9749-5ef691965433'
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L10) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftClipVelocityEdit

[JA](../../../../ja/sdk/reference/python/tools.md#draftclipvelocityedit) · [ES](../../../../es/sdk/reference/python/tools.md#draftclipvelocityedit) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftclipvelocityedit)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
DraftClipVelocityEdit
~~~

**Public members**

| Declaration | Description |
|---|---|
| `track_id: str` | — |
| `clip_id: str` | — |
| `selected_note_ids: Sequence[str]` | — |
| `changes: Sequence[DraftVelocityChange]` | — |

**Used by** [plan_draft_velocity_clip_edits](tools.md#plan_draft_velocity_clip_edits) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch) · [write_ostfp_velocity_batch](archive.md#write_ostfp_velocity_batch)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L22)

## DraftCoreNoteSplitOutput

[JA](../../../../ja/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [ES](../../../../es/sdk/reference/python/tools.md#draftcorenotesplitoutput) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftcorenotesplitoutput)

**When to use**　Compare a standalone score before and after a note split.

**What you get**　Inspect the original, split output and results of reading it back.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
DraftCoreNoteSplitOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**Used by** [write_draft_core_note_splits](tools.md#write_draft_core_note_splits)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L14)

## DraftCoreVelocityOutput

[JA](../../../../ja/sdk/reference/python/tools.md#draftcorevelocityoutput) · [ES](../../../../es/sdk/reference/python/tools.md#draftcorevelocityoutput) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftcorevelocityoutput)

**When to use**　Review a velocity edit before saving a standalone score.

**What you get**　Compare original and updated bytes and inspect the reread score.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~python
DraftCoreVelocityOutput
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `output: ByteSequence` | — |
| `inspection: CoreInspection` | — |

**Used by** [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_draft_core_velocity_batch](tools.md#write_draft_core_velocity_batch)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L50)

## DraftGlobalMixBatchPreview

[JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixbatchpreview) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixbatchpreview)

**When to use**　Review proposed changes to several devices before committing.

**What you get**　Check revisions and values and see the decision for each target and for the batch.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Read-only decision for one mix batch plus the individual target results.

~~~python
DraftGlobalMixBatchPreview
~~~

**Public members**

| Declaration | Description |
|---|---|
| `status: Literal['checked', 'unchanged', 'rejected', 'invalid-proposal', 'wrong-target', 'stale']` | — |
| `projectRevision: NotRequired[int]` | — |
| `targets: NotRequired[list[_TargetPreview]]` | — |

**Used by** [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L28)

## DraftGlobalMixInventory

[JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixinventory) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixinventory)

**When to use**　Inspect track and device connections in a mix inventory from the host.

**What you get**　Check that IDs, routes and individual catalogs agree at one project revision.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

One host-authorized mix snapshot at a single project revision.

~~~python
DraftGlobalMixInventory
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `projectRevision: int` | — |
| `tracks: list[_Track]` | — |
| `routingGraph: _RoutingGraph` | — |

**Used by** [parse_draft_global_mix_inventory](tools.md#parse_draft_global_mix_inventory) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch) · [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L86) · [Operation contract](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixparameterquery) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixparameterquery)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Exact-match filters over host-declared facts and authorized Parameter Catalogs.

~~~python
DraftGlobalMixParameterQuery
~~~

**Public members**

| Declaration | Description |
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

**Used by** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L261)

## DraftGlobalMixParameterSelection

[JA](../../../../ja/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [ES](../../../../es/sdk/reference/python/tools.md#draftglobalmixparameterselection) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftglobalmixparameterselection)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Selected parameter identities bound to one project revision and each instance's catalog revision.

~~~python
DraftGlobalMixParameterSelection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `projectId: str` | — |
| `projectRevision: int` | — |
| `targets: list[_ParameterTarget]` | — |

**Used by** [select_draft_global_mix_parameters](tools.md#select_draft_global_mix_parameters)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L290)

## DraftOstfpScaleHost

[JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscalehost)

**When to use**　Integrate scale edits on a selection with host commit and Undo.

**What you get**　Retain the selection revision and project state to distinguish a proposal from a saved edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools) · [OSTFP](../../../../../OVERVIEW.md#project)

Own one project's edit state. The caller owns durable storage.

~~~python
DraftOstfpScaleHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, source: bytes, limits: OstfpLimits, *, candidate: bool=False)` | — |
| `snapshot(self) -> DraftOstfpScaleSnapshot` | The editing screen shows the status and modifications that the host is currently keeping. |
| `select(self, start_tick: int, end_tick: int) -> DraftOstfpScaleSelection` | Select the operating object and obtain the choice associated with the state of the time. |
| `stage(self, selection: DraftOstfpScaleSelection, proposal: bytes) -> _Transaction` | Examine the suggestions for choice and create an editing transaction before confirmation. |
| `commit(self, transaction: object) -> DraftOstfpScaleSnapshot` | Confirm the prepared editing in accordance with the current state and obtain the results. |
| `discard(self, transaction: object) -> bool` | Remove the previous editing proposal. |
| `undo(self) -> DraftOstfpScaleSnapshot` | You can cancel the previous editing and get the status after restoration. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L29) · [Operation contract](../../API_REFERENCE.md#note-split-editing)

## DraftOstfpScaleSelection

[JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscaleselection) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscaleselection) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscaleselection)

**When to use**　Integrate scale edits on a selection with host commit and Undo.

**What you get**　Retain the selection revision and project state to distinguish a proposal from a saved edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpScaleSelection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: int` | — |
| `context: DraftScaleContext` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L20)

## DraftOstfpScaleSnapshot

[JA](../../../../ja/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [ES](../../../../es/sdk/reference/python/tools.md#draftostfpscalesnapshot) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftostfpscalesnapshot)

**When to use**　Integrate scale edits on a selection with host commit and Undo.

**What you get**　Retain the selection revision and project state to distinguish a proposal from a saved edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
DraftOstfpScaleSnapshot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: int` | — |
| `archive: ByteSequence` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale_host.py#L14)

## DraftScaleContext

[JA](../../../../ja/sdk/reference/python/tools.md#draftscalecontext) · [ES](../../../../es/sdk/reference/python/tools.md#draftscalecontext) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftscalecontext)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
DraftScaleContext
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `ppq: int` | — |
| `start_tick: int` | — |
| `end_tick: int` | — |
| `chords: tuple[dict, ...]` | — |
| `scales: tuple[dict, ...]` | — |

**Used by** [encode_draft_scale_context](tools.md#encode_draft_scale_context) · [read_draft_scale_context](tools.md#read_draft_scale_context)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L20)

## DraftToolParameter

[JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameter) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameter) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameter)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

A parameter exposed by a host's current read grant.

~~~python
DraftToolParameter = _Number | _Boolean | _Choice
~~~

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L62)

## DraftToolParameterBlock

[JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameterblock) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameterblock) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameterblock)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

An automation block issued by the host, with a positive uint32 frame count.

~~~python
DraftToolParameterBlock
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `frameCount: int` | — |
| `linearParameterIds: NotRequired[list[str]]` | — |

**Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L11) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparametercatalog) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparametercatalog)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

A typed snapshot for one open project, plug-in instance and catalog revision.

~~~python
DraftToolParameterCatalog
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: Literal[1]` | — |
| `projectId: str` | — |
| `instanceId: str` | — |
| `projectRevision: int` | — |
| `catalogRevision: int` | — |
| `plugin: _Plugin` | — |
| `parameters: list[DraftToolParameter]` | — |

**Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_parameter_catalog](tools.md#parse_draft_tool_parameter_catalog)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L70) · [Operation contract](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[JA](../../../../ja/sdk/reference/python/tools.md#drafttoolparameterdecision) · [ES](../../../../es/sdk/reference/python/tools.md#drafttoolparameterdecision) · [ZH](../../../../zh/sdk/reference/python/tools.md#drafttoolparameterdecision)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

The decision for a typed proposal before confirmation and native dispatch.

~~~python
DraftToolParameterDecision = Literal['checked', 'unchanged', 'invalid-proposal', 'wrong-target', 'denied', 'stale', 'catalog-changed', 'invalid-value', 'stale-block', 'invalid-point']
~~~

**Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_proposal.py#L19) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftVelocityChange

[JA](../../../../ja/sdk/reference/python/tools.md#draftvelocitychange) · [ES](../../../../es/sdk/reference/python/tools.md#draftvelocitychange) · [ZH](../../../../zh/sdk/reference/python/tools.md#draftvelocitychange)

**When to use**　See which notes a proposed velocity change would affect.

**What you get**　Match each target note to its proposed velocity and check selection and ownership.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
DraftVelocityChange
~~~

**Public members**

| Declaration | Description |
|---|---|
| `note_id: str` | — |
| `before: int \| None` | — |
| `after: int` | — |

**Used by** [parse_draft_velocity_changes](tools.md#parse_draft_velocity_changes) · [write_draft_core_comp_output_velocities](tools.md#write_draft_core_comp_output_velocities) · [write_draft_core_note_velocities](tools.md#write_draft_core_note_velocities) · [write_ostfp_comp_output_velocities](archive.md#write_ostfp_comp_output_velocities) · [write_ostfp_note_velocities](archive.md#write_ostfp_note_velocities)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L15) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encode_draft_scale_context

[JA](../../../../ja/sdk/reference/python/tools.md#encode_draft_scale_context) · [ES](../../../../es/sdk/reference/python/tools.md#encode_draft_scale_context) · [ZH](../../../../zh/sdk/reference/python/tools.md#encode_draft_scale_context)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Encode only the public revision 1 request fields for IScaleProposal.

~~~python
encode_draft_scale_context(context: DraftScaleContext) -> bytes
~~~

**Call** `encode_draft_scale_context(context)`

**Returns** `bytes`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L59) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L38)

## encode_draft_tool_proposal_request

[JA](../../../../ja/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [ES](../../../../es/sdk/reference/python/tools.md#encode_draft_tool_proposal_request) · [ZH](../../../../zh/sdk/reference/python/tools.md#encode_draft_tool_proposal_request)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Encode an agreed operation with the caller's original JSON input bytes.

~~~python
encode_draft_tool_proposal_request(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str], operation: str, input_json: bytes) -> bytes
~~~

**Call** `encode_draft_tool_proposal_request(host, tool, target, features, operation, input_json)`

**Returns** `bytes`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L50) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../examples/sdk/tools-editing/check_au_parameter_tree.py#L347)

## inspect_draft_core_comp_note_links

[JA](../../../../ja/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [ES](../../../../es/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links) · [ZH](../../../../zh/sdk/reference/python/tools.md#inspect_draft_core_comp_note_links)

**When to use**　Trace a comp output note back to its source take.

**What you get**　Use the take-to-output mapping to identify the output note to edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the selected Comp's declared source-to-output Note links in order.

~~~python
inspect_draft_core_comp_note_links(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str) -> dict
~~~

**Call** `inspect_draft_core_comp_note_links(source, max_byte_length, max_checks, group_id, comp_id)`

**Returns** `dict`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L73) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L312)

## negotiate_draft_tool

[JA](../../../../ja/sdk/reference/python/tools.md#negotiate_draft_tool) · [ES](../../../../es/sdk/reference/python/tools.md#negotiate_draft_tool) · [ZH](../../../../zh/sdk/reference/python/tools.md#negotiate_draft_tool)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Select the highest shared revision and eligible operations in declaration order.

~~~python
negotiate_draft_tool(host: ToolCapabilities, tool: ToolCapabilities, target: str, features: Collection[str]) -> ToolAgreement | None
~~~

**Call** `negotiate_draft_tool(host, tool, target, features)`

**Returns** `ToolAgreement | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L87) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/check_parameter_pipe.py#L72)

## parse_draft_global_mix_inventory

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_global_mix_inventory) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_global_mix_inventory)

**When to use**　Inspect track and device connections in a mix inventory from the host.

**What you get**　Check that IDs, routes and individual catalogs agree at one project revision.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate an inventory payload from the local pipe or MCP before selecting tracks or devices.

~~~python
parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory
~~~

**Call** `parse_draft_global_mix_inventory(source)`

**Returns** `DraftGlobalMixInventory`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L247) · [Operation contract](../../API_REFERENCE.md#read-a-global-mix-inventory) · [Usage example](../../../../../../examples/sdk/tools-editing/check_parameter_mcp.py#L278)

## parse_draft_note_splits

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_note_splits)

**When to use**　Receive a proposal to split a sustained note into several attacks.

**What you get**　Read the start, end and velocity of each segment derived from the source note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Check proposed strokes against host-owned selected Note intervals.

~~~python
parse_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**Call** `parse_draft_note_splits(source, selected_notes)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L455) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.py#L125)

## parse_draft_scale_additions

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_scale_additions)

**When to use**　Check where a proposed scale would be placed in the selected bars.

**What you get**　Compare its ID, start and duration with the existing scale layout.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate a bounded add-only payload before host staging.

~~~python
parse_draft_scale_additions(source: bytes, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**Call** `parse_draft_scale_additions(source, start_tick, end_tick)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L138) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L47)

## parse_draft_tool_description

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_description) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_description) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_description)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~python
parse_draft_tool_description(source: bytes) -> ToolCapabilities
~~~

**Call** `parse_draft_tool_description(source)`

**Returns** `ToolCapabilities`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L65) · [Operation contract](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Usage example](../../../../../../examples/sdk/tools-editing/check_native_velocity_edit.py#L44)

## parse_draft_tool_parameter_catalog

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_parameter_catalog)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Read a bounded draft parameter catalog and validate values against declared domains.

~~~python
parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog
~~~

**Call** `parse_draft_tool_parameter_catalog(source)`

**Returns** `DraftToolParameterCatalog`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_parameter_catalog.py#L172) · [Operation contract](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [Usage example](../../../../../../examples/sdk/tools-editing/check_au_mixer.py#L171)

## parse_draft_tool_proposal_request

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_tool_proposal_request) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_tool_proposal_request)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate the common request envelope. Operation adapters validate input.

~~~python
parse_draft_tool_proposal_request(source: bytes) -> ToolProposalRequest
~~~

**Call** `parse_draft_tool_proposal_request(source)`

**Returns** `ToolProposalRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L36) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../examples/sdk/tools-editing/block_automation_host.py#L116)

## parse_draft_velocity_changes

[JA](../../../../ja/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [ES](../../../../es/sdk/reference/python/tools.md#parse_draft_velocity_changes) · [ZH](../../../../zh/sdk/reference/python/tools.md#parse_draft_velocity_changes)

**When to use**　See which notes a proposed velocity change would affect.

**What you get**　Match each target note to its proposed velocity and check selection and ownership.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~python
parse_draft_velocity_changes(source: bytes) -> tuple[DraftVelocityChange, ...]
~~~

**Call** `parse_draft_velocity_changes(source)`

**Returns** `tuple[DraftVelocityChange, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L317) · [Operation contract](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Usage example](../../../../../../examples/sdk/tools-editing/check_native_apply_interleave.py#L58)

## plan_draft_velocity_clip_edits

[JA](../../../../ja/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [ES](../../../../es/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits) · [ZH](../../../../zh/sdk/reference/python/tools.md#plan_draft_velocity_clip_edits)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~python
plan_draft_velocity_clip_edits(candidates: Sequence[Mapping[str, object]], targets: Sequence[Mapping[str, object]], proposals: Sequence[Mapping[str, object]]) -> tuple[DraftClipVelocityEdit, ...]
~~~

**Call** `plan_draft_velocity_clip_edits(candidates, targets, proposals)`

**Returns** `tuple[DraftClipVelocityEdit, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L207) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L162)

## preview_draft_global_mix_batch

[JA](../../../../ja/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [ES](../../../../es/sdk/reference/python/tools.md#preview_draft_global_mix_batch) · [ZH](../../../../zh/sdk/reference/python/tools.md#preview_draft_global_mix_batch)

**When to use**　Review proposed changes to several devices before committing.

**What you get**　Check revisions and values and see the decision for each target and for the batch.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Check all named parameters against current catalog values and grants before batch review.

~~~python
preview_draft_global_mix_batch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest) -> DraftGlobalMixBatchPreview
~~~

**Call** `preview_draft_global_mix_batch(inventory, request)`

**Returns** `DraftGlobalMixBatchPreview`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_batch.py#L51) · [Operation contract](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [Usage example](../../../../../../examples/sdk/tools-editing/plugin_parameter_host.py#L1305)

## ProjectSyncClient

[JA](../../../../ja/sdk/reference/python/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/python/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsyncclient)

**When to use**　I want to update the back view of the tool while delaying the response.

**What you get**　Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Track the latest readable view of one Tool subscription.

~~~python
ProjectSyncClient
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, initial: ProjectSyncSnapshot)` | — |
| `snapshot: ProjectSyncSnapshot \| None (property)` | The editing screen shows the status and modifications that the host is currently keeping. Return a fresh view, or None during refresh and after disconnect. |
| `notify(self, notice: Mapping[str, object]) -> bool` | Invalidate the view on a newer notice for this subscription. |
| `read_request(self) -> dict[str, str \| int] \| None` | Return the subscription and minimum revision for the host snapshot reader. |
| `accept(self, snapshot: ProjectSyncSnapshot) -> bool` | The host accepts the proposals confirmed by authorization and editing scope. Accept only a complete reply satisfying the latest outstanding refresh. |
| `disconnect(self) -> None` | Hide the view and ignore all late replies; reconnect with a new client. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L114) · [Operation contract](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[JA](../../../../ja/sdk/reference/python/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/python/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsynchost)

**When to use**　I want to inform you of the confirmed editing to multiple tools that open the same song.

**What you get**　Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Serve immutable, host-authorized views of one uniquely identified open project.

~~~python
ProjectSyncHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, instance_id: str, views: Mapping[str, ByteSequence])` | — |
| `project_revision: int (property)` | — |
| `subscribe(self, scope: str) -> ProjectSyncSnapshot` | Register a host-authorized scope and capture its initial view. |
| `replace_subscription(self, subscription_id: str, scope: str) -> ProjectSyncSnapshot` | Replace an active subscription and return only the newly authorized view at the current revision. |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | Return the latest coalesced wire notice without consuming it. |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | Download the checkpoint stored in the specified name space. Read the complete authorized view at the current revision. |
| `publish_committed(self, expected_revision: int, views: Mapping[str, ByteSequence]) -> int` | Publish all projections of an already committed edit or Undo. |
| `unsubscribe(self, subscription_id: str) -> None` | Revoke a subscription and discard its pending notice. |
| `close(self) -> None` | Closed the connection to the SQLite storage site. End all subscriptions and reject subsequent reads. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L16) · [Operation contract](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[JA](../../../../ja/sdk/reference/python/tools.md#projectsyncsnapshot) · [ES](../../../../es/sdk/reference/python/tools.md#projectsyncsnapshot) · [ZH](../../../../zh/sdk/reference/python/tools.md#projectsyncsnapshot)

**When to use**　I would like to read the harmony outside the display range with the same modification.

**What you get**　Get a subscription ID and modified reading-specific view.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
ProjectSyncSnapshot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `subscription_id: str` | — |
| `project_revision: int` | — |
| `view: ByteSequence` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_project_sync.py#L10) · [Operation contract](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## read_draft_scale_context

[JA](../../../../ja/sdk/reference/python/tools.md#read_draft_scale_context) · [ES](../../../../es/sdk/reference/python/tools.md#read_draft_scale_context) · [ZH](../../../../zh/sdk/reference/python/tools.md#read_draft_scale_context)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Read intersecting Core harmony placements in their authored order.

~~~python
read_draft_scale_context(source: bytes, max_byte_length: int, start_tick: int, end_tick: int) -> DraftScaleContext
~~~

**Call** `read_draft_scale_context(source, max_byte_length, start_tick, end_tick)`

**Returns** `DraftScaleContext`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L29) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L36)

## resolve_draft_core_comp_output_notes

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_core_comp_output_notes)

**When to use**　Trace a comp output note back to its source take.

**What you get**　Use the take-to-output mapping to identify the output note to edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

~~~python
resolve_draft_core_comp_output_notes(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**Call** `resolve_draft_core_comp_output_notes(source, max_byte_length, max_checks, group_id, comp_id, note_ids)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L83) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L262)

## resolve_draft_core_velocity_comp_spans

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_core_velocity_comp_spans)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core Take Groups before looking up a host-selected Comp.

~~~python
resolve_draft_core_velocity_comp_spans(source: bytes, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**Call** `resolve_draft_core_velocity_comp_spans(source, max_byte_length, max_checks, group_id, comp_id, start_tick, end_tick)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L64) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L229)

## resolve_draft_velocity_comp_spans

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_comp_spans)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project the host-selected Core Comp region list to editable ownership spans.

~~~python
resolve_draft_velocity_comp_spans(track_id: str, regions: Sequence[Mapping[str, object]], start_tick: int, end_tick: int) -> tuple[dict, ...]
~~~

**Call** `resolve_draft_velocity_comp_spans(track_id, regions, start_tick, end_tick)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L150) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L215)

## resolve_draft_velocity_owner_notes

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_owner_notes)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve Note candidates for each adopted ownership interval.

~~~python
resolve_draft_velocity_owner_notes(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]], owners: Sequence[Mapping[str, object]], default_velocity: int) -> tuple[dict, ...]
~~~

**Call** `resolve_draft_velocity_owner_notes(start_tick, end_tick, spans, owners, default_velocity)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L240) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L155)

## resolve_draft_velocity_owner_spans

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_owner_spans)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Partition an edit range using the host's adopted Take/Clip ownership.

~~~python
resolve_draft_velocity_owner_spans(start_tick: int, end_tick: int, spans: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**Call** `resolve_draft_velocity_owner_spans(start_tick, end_tick, spans)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L173) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L148)

## resolve_draft_velocity_scope

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_scope) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_scope)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a host-supplied range in the active Take while preserving missing velocities.

~~~python
resolve_draft_velocity_scope(notes: Sequence[Mapping[str, object]], start_tick: int, end_tick: int, default_velocity: int, selected_note_ids: Sequence[str] | None=None) -> tuple[dict, ...]
~~~

**Call** `resolve_draft_velocity_scope(notes, start_tick, end_tick, default_velocity, selected_note_ids)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L291) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L151)

## resolve_draft_velocity_target_range

[JA](../../../../ja/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [ES](../../../../es/sdk/reference/python/tools.md#resolve_draft_velocity_target_range) · [ZH](../../../../zh/sdk/reference/python/tools.md#resolve_draft_velocity_target_range)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a Core Chord or Section by ID in Score ticks.

~~~python
resolve_draft_velocity_target_range(source: bytes, max_byte_length: int, kind: str, identifier: str, bounds: tuple[int, int] | None=None) -> dict[str, int] | None
~~~

**Call** `resolve_draft_velocity_target_range(source, max_byte_length, kind, identifier, bounds)`

**Returns** `dict[str, int] | None`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L260) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L184)

## select_draft_global_mix_parameters

[JA](../../../../ja/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [ES](../../../../es/sdk/reference/python/tools.md#select_draft_global_mix_parameters) · [ZH](../../../../zh/sdk/reference/python/tools.md#select_draft_global_mix_parameters)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Select existing parameter targets from a validated snapshot without editing the project.

~~~python
select_draft_global_mix_parameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery | None=None) -> DraftGlobalMixParameterSelection
~~~

**Call** `select_draft_global_mix_parameters(inventory, query)`

**Returns** `DraftGlobalMixParameterSelection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_global_inventory.py#L316) · [Operation contract](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [Usage example](../../../../../../sdk/python/tests/test_tool_global_batch.py#L19)

## stage_draft_note_splits

[JA](../../../../ja/sdk/reference/python/tools.md#stage_draft_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#stage_draft_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#stage_draft_note_splits)

**When to use**　Assign IDs to a note split and check conflicts before committing.

**What you get**　Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Assign host-provided IDs to a proposal at the same project revision.

~~~python
stage_draft_note_splits(source: bytes, selected_notes: Sequence[Mapping[str, object]], expected_revision: int, current_revision: int, reserved_ids: Sequence[str], new_note_ids: Sequence[str]) -> tuple[dict, ...]
~~~

**Call** `stage_draft_note_splits(source, selected_notes, expected_revision, current_revision, reserved_ids, new_note_ids)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L426) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L125)

## stage_draft_scale_additions

[JA](../../../../ja/sdk/reference/python/tools.md#stage_draft_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#stage_draft_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#stage_draft_scale_additions)

**When to use**　Check for clashes with existing scales or edits before inserting a scale.

**What you get**　Pass the host a proposal checked for revision, IDs and overlapping intervals.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Stage additions against the host's current revision and existing Scale placements.

~~~python
stage_draft_scale_additions(source: bytes, start_tick: int, end_tick: int, expected_revision: int, current_revision: int, existing: Sequence[Mapping[str, object]]) -> tuple[dict, ...]
~~~

**Call** `stage_draft_scale_additions(source, start_tick, end_tick, expected_revision, current_revision, existing)`

**Returns** `tuple[dict, ...]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L97) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L447)

## ToolAgreement

[JA](../../../../ja/sdk/reference/python/tools.md#toolagreement) · [ES](../../../../es/sdk/reference/python/tools.md#toolagreement) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolagreement)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
ToolAgreement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: int` | — |
| `operations: list[str]` | — |

**Used by** [negotiate_draft_tool](tools.md#negotiate_draft_tool)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L24)

## ToolCapabilities

[JA](../../../../ja/sdk/reference/python/tools.md#toolcapabilities) · [ES](../../../../es/sdk/reference/python/tools.md#toolcapabilities) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolcapabilities)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
ToolCapabilities
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revisions: Sequence[int]` | — |
| `operations: Sequence[ToolOperation]` | — |

**Used by** [encode_draft_tool_proposal_request](tools.md#encode_draft_tool_proposal_request) · [negotiate_draft_tool](tools.md#negotiate_draft_tool) · [parse_draft_tool_description](tools.md#parse_draft_tool_description)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L19)

## ToolOperation

[JA](../../../../ja/sdk/reference/python/tools.md#tooloperation) · [ES](../../../../es/sdk/reference/python/tools.md#tooloperation) · [ZH](../../../../zh/sdk/reference/python/tools.md#tooloperation)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
ToolOperation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `operation: str` | — |
| `target: str` | — |
| `requiredHostFeatures: Sequence[str]` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L13)

## ToolProposalRequest

[JA](../../../../ja/sdk/reference/python/tools.md#toolproposalrequest) · [ES](../../../../es/sdk/reference/python/tools.md#toolproposalrequest) · [ZH](../../../../zh/sdk/reference/python/tools.md#toolproposalrequest)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~python
ToolProposalRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: int` | — |
| `operation: str` | — |
| `target: str` | — |
| `input: object` | — |

**Used by** [check_draft_tool_parameter_proposal](tools.md#check_draft_tool_parameter_proposal) · [parse_draft_tool_proposal_request](tools.md#parse_draft_tool_proposal_request) · [preview_draft_global_mix_batch](tools.md#preview_draft_global_mix_batch)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_negotiation.py#L29)

## write_draft_core_comp_output_velocities

[JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_comp_output_velocities)

**When to use**　Adjust the velocities of output notes from an accepted comp.

**What you get**　Get a score or package with the matching output velocities updated.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

~~~python
write_draft_core_comp_output_velocities(source: bytes, expected: ArtifactIdentity, max_byte_length: int, max_checks: int, group_id: str, comp_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**Call** `write_draft_core_comp_output_velocities(source, expected, max_byte_length, max_checks, group_id, comp_id, selected_note_ids, changes)`

**Returns** `DraftCoreVelocityOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L110) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L240)

## write_draft_core_note_splits

[JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_note_splits) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_note_splits) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_note_splits)

**When to use**　Subdivide a sustained note in a standalone .ostf score, leaving gaps for rests.

**What you get**　Get Core with the selected clip note split. Specify start, end and velocity for each attack.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![The pitch 60 consistency sound is divided into two sounds of the same height.](../../../../../../sdk/reference/music/note-split.svg)

In this standalone Core edit, the held note at ticks 800–1040 becomes two notes at the same pitch, from 800 to 900 and from 920 to 1040. The 20 ticks between them are silent.

Prepare an edit to direct Notes in a baseline or native Core Score.

~~~python
write_draft_core_note_splits(source: bytes, expected: ArtifactIdentity, max_byte_length: int, track_id: str, clip_id: str, selected_ids: Sequence[str], proposal: bytes, new_note_ids: Sequence[str]) -> DraftCoreNoteSplitOutput
~~~

**Call** `write_draft_core_note_splits(source, expected, max_byte_length, track_id, clip_id, selected_ids, proposal, new_note_ids)`

**Returns** `DraftCoreNoteSplitOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_note_split.py#L20) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.py#L70)

## write_draft_core_note_velocities

[JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_note_velocities) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_note_velocities)

**When to use**　Adjust accents on selected notes in a standalone .ostf score.

**What you get**　Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Comparison of speed of 3 sounds. Only the two sounds you choose will change.](../../../../../../sdk/reference/music/velocity.svg)

In this standalone Core edit, the first note’s velocity rises from 60 to 70. The second note had no saved velocity and now receives 50. The note outside the selection stays at 55.

Prepare standalone Core output for selected notes directly owned by a Clip.

~~~python
write_draft_core_note_velocities(source: bytes | bytearray, max_byte_length: int, *, track_id: str, clip_id: str, selected_note_ids: Sequence[str], changes: Sequence[DraftVelocityChange]) -> DraftCoreVelocityOutput
~~~

**Call** `write_draft_core_note_velocities(source, max_byte_length, track_id=track_id, clip_id=clip_id, selected_note_ids=selected_note_ids, changes=changes)`

**Returns** `DraftCoreVelocityOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L336) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/host.py#L120)

## write_draft_core_scale_additions

[JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_scale_additions) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_scale_additions)

**When to use**　Save an agreed scale so another application can read it without the tool.

**What you get**　Get the score or supported package with the scale added over the selected interval.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Build a standalone Score with only the selected Scale array extended.

~~~python
write_draft_core_scale_additions(source: bytes, expected_identity: ArtifactIdentity, max_byte_length: int, start_tick: int, end_tick: int, proposal: bytes) -> DraftCoreScaleOutput
~~~

**Call** `write_draft_core_scale_additions(source, expected_identity, max_byte_length, start_tick, end_tick, proposal)`

**Returns** `DraftCoreScaleOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_scale.py#L70) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/check_bounded_key_projection.py#L61)

## write_draft_core_velocity_batch

[JA](../../../../ja/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [ES](../../../../es/sdk/reference/python/tools.md#write_draft_core_velocity_batch) · [ZH](../../../../zh/sdk/reference/python/tools.md#write_draft_core_velocity_batch)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

~~~python
write_draft_core_velocity_batch(source: bytes | bytearray, expected: ArtifactIdentity, max_byte_length: int, edits: Sequence[DraftClipVelocityEdit]) -> DraftCoreVelocityOutput
~~~

**Call** `write_draft_core_velocity_batch(source, expected, max_byte_length, edits)`

**Returns** `DraftCoreVelocityOutput`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_tool_velocity.py#L29) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/python/tests/test_tool_negotiation.py#L345)
