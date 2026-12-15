# TypeScript · Discover tools and propose edits

[![English](../../../../../images/nav/lang-en.svg)](tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/tools.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/tools.md)



Discover tools and propose edits

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftClipVelocityEdit](#draftclipvelocityedit) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [DraftGlobalMixBatchPreview](#draftglobalmixbatchpreview) | Review proposed changes to several devices before committing | Check revisions and values and see the decision for each target and for the batch. |
| [DraftGlobalMixInventory](#draftglobalmixinventory) | Inspect track and device connections in a mix inventory from the host | Check that IDs, routes and individual catalogs agree at one project revision. |
| [DraftGlobalMixParameterQuery](#draftglobalmixparameterquery) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [DraftGlobalMixParameterSelection](#draftglobalmixparameterselection) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [DraftNoteSplit](#draftnotesplit) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [DraftOstfpScaleHost](#draftostfpscalehost) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftOwnedVelocityChange](#draftownedvelocitychange) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [DraftScaleAddition](#draftscaleaddition) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [DraftScalePlacement](#draftscaleplacement) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [DraftSplitNote](#draftsplitnote) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [DraftToolParameter](#drafttoolparameter) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [DraftToolParameterBlock](#drafttoolparameterblock) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftToolParameterCatalog](#drafttoolparametercatalog) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [DraftToolParameterDecision](#drafttoolparameterdecision) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftToolTake](#drafttooltake) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [DraftVelocityChange](#draftvelocitychange) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [DraftVelocityCompRegion](#draftvelocitycompregion) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [DraftVelocityHost](#draftvelocityhost) | Manage velocity previews, commits and Undo in a host. | Keep proposals bound to their project and revision from selection through Undo. |
| [DraftVelocityOwnerNotes](#draftvelocityownernotes) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [DraftVelocityOwnerSpan](#draftvelocityownerspan) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [DraftVelocityScopeNote](#draftvelocityscopenote) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [DraftVelocityWriteTarget](#draftvelocitywritetarget) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [draftVst3ToolDiscoveryId](#draftvst3tooldiscoveryid) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [encodeDraftScaleContext](#encodedraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [encodeDraftToolProposalRequest](#encodedrafttoolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [inspectDraftCoreCompNoteLinks](#inspectdraftcorecompnotelinks) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [negotiateDraftTool](#negotiatedrafttool) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [parseDraftGlobalMixInventory](#parsedraftglobalmixinventory) | Inspect track and device connections in a mix inventory from the host | Check that IDs, routes and individual catalogs agree at one project revision. |
| [parseDraftNoteSplits](#parsedraftnotesplits) | Receive a proposal to split a sustained note into several attacks. | Read the start, end and velocity of each segment derived from the source note. |
| [parseDraftScaleAdditions](#parsedraftscaleadditions) | Check where a proposed scale would be placed in the selected bars. | Compare its ID, start and duration with the existing scale layout. |
| [parseDraftToolDescription](#parsedrafttooldescription) | Discover an OSTF tool by its public interface ID. | Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares. |
| [parseDraftToolParameterCatalog](#parsedrafttoolparametercatalog) | Display authorized plug-in settings with their types and units. | Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit. |
| [parseDraftToolProposalRequest](#parsedrafttoolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [parseDraftVelocityChanges](#parsedraftvelocitychanges) | See which notes a proposed velocity change would affect. | Match each target note to its proposed velocity and check selection and ownership. |
| [planDraftVelocityClipEdits](#plandraftvelocityclipedits) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |
| [previewDraftGlobalMixBatch](#previewdraftglobalmixbatch) | Review proposed changes to several devices before committing | Check revisions and values and see the decision for each target and for the batch. |
| [ProjectSyncClient](#projectsyncclient) | Updated the back view of the tool, I want to destroy the delayed response. | Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting. |
| [ProjectSyncHost](#projectsynchost) | I want to inform you of the confirmed editing to multiple tools that open the same song. | Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed. |
| [ProjectSyncSnapshot](#projectsyncsnapshot) | I would like to read the harmony outside the display range and so on with the same modification. | Get a subscription ID and modified reading-specific view. |
| [readDraftScaleContext](#readdraftscalecontext) | Send the chords and scales of selected bars to a tool. | Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request. |
| [resolveDraftCoreCompOutputNotes](#resolvedraftcorecompoutputnotes) | Trace a comp output note back to its source take. | Use the take-to-output mapping to identify the output note to edit. |
| [resolveDraftCoreVelocityCompSpans](#resolvedraftcorevelocitycompspans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolveDraftVelocityCompSpans](#resolvedraftvelocitycompspans) | Edit velocities across a selection that changes take partway through. | Match each comp interval to its owning take to delimit the edit. |
| [resolveDraftVelocityOwnerNotes](#resolvedraftvelocityownernotes) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolveDraftVelocityOwnerSpans](#resolvedraftvelocityownerspans) | Split an edit selection by take or track owner. | Get the target notes and time intervals for each owner before editing. |
| [resolveDraftVelocityScope](#resolvedraftvelocityscope) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [resolveDraftVelocityTargetRange](#resolvedraftvelocitytargetrange) | Determine which notes can be edited in a track, take or selection. | Identify the target tick range and notes for a velocity proposal. |
| [selectDraftGlobalMixParameters](#selectdraftglobalmixparameters) | Filter a mix inventory by track and parameter facts before proposing an edit | Get the matching target IDs and their project and catalog revisions. |
| [stageDraftNoteSplits](#stagedraftnotesplits) | Assign IDs to a note split and check conflicts before committing. | Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes. |
| [stageDraftScaleAdditions](#stagedraftscaleadditions) | Check for clashes with existing scales or edits before inserting a scale. | Pass the host a proposal checked for revision, IDs and overlapping intervals. |
| [ToolCapabilities](#toolcapabilities) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [ToolOperation](#tooloperation) | Show only the tools that can edit the current selection. | Match the versions, operations and targets supported by both host and tool. |
| [ToolProposalRequest](#toolproposalrequest) | Request an edit proposal from different tools through the same contract. | Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts. |
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | Split an authored note in a standalone score. | Get Core with the selected clip note split. Specify start, end and velocity for each attack. |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | Adjust the accents of selected notes in a standalone score. | Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved. |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

## checkDraftToolParameterProposal

[JA](../../../../ja/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [ES](../../../../es/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#checkdrafttoolparameterproposal)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Check an immediate or block-scoped proposal against the host's current authorized catalog.

~~~typescript
checkDraftToolParameterProposal(catalog: DraftToolParameterCatalog, request: ToolProposalRequest, block?: DraftToolParameterBlock): DraftToolParameterDecision
~~~

**Call** `checkDraftToolParameterProposal(catalog, request, block)`

**Returns** `DraftToolParameterDecision`

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftClipVelocityEdit

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftclipvelocityedit) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftclipvelocityedit)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftClipVelocityEdit
~~~

**Public members**

| Declaration | Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `selectedNoteIds: readonly string[]` | — |
| `changes: readonly DraftVelocityChange[]` | — |

**Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) · [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) · [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L25)

## DraftGlobalMixBatchPreview

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixbatchpreview)

**When to use**　Review proposed changes to several devices before committing.

**What you get**　Check revisions and values and see the decision for each target and for the batch.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Read-only decision for one mix batch plus the individual target results.

~~~typescript
type DraftGlobalMixBatchPreview = { readonly status: "checked" | "unchanged" | "rejected"; readonly projectRevision: number; readonly targets: readonly TargetPreview[] } | { readonly status: "invalid-proposal" | "wrong-target" | "stale" }
~~~

**Used by** [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[Declaration](../../../../../../sdk/typescript/src/tool-global-batch.ts#L19)

## DraftGlobalMixInventory

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixinventory)

**When to use**　Inspect track and device connections in a mix inventory from the host.

**What you get**　Check that IDs, routes and individual catalogs agree at one project revision.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

One host-authorized mix snapshot at a single project revision.

~~~typescript
DraftGlobalMixInventory
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `projectRevision: number` | — |
| `tracks: readonly Track[]` | — |
| `routingGraph: { readonly connections: readonly Connection[]; readonly externalEndpoints?: readonly ExternalEndpoint[] }` | — |

**Used by** [parseDraftGlobalMixInventory](tools.md#parsedraftglobalmixinventory) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch) · [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L46) · [Operation contract](../../API_REFERENCE.md#read-a-global-mix-inventory)

## DraftGlobalMixParameterQuery

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixparameterquery) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixparameterquery)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Exact-match filters over host-declared facts and authorized Parameter Catalogs.

~~~typescript
DraftGlobalMixParameterQuery
~~~

**Public members**

| Declaration | Description |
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

**Used by** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L211)

## DraftGlobalMixParameterSelection

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftglobalmixparameterselection) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftglobalmixparameterselection)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Selected parameter identities bound to one project revision and each instance's catalog revision.

~~~typescript
DraftGlobalMixParameterSelection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `projectId: string` | — |
| `projectRevision: number` | — |
| `targets: readonly { readonly trackId: string; readonly instanceId: string; readonly format: string; readonly pluginId: string; readonly catalogRevision: number; readonly parameterId: string; }[]` | — |

**Used by** [selectDraftGlobalMixParameters](tools.md#selectdraftglobalmixparameters)

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L230)

## DraftNoteSplit

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftnotesplit) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftnotesplit) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftnotesplit)

**When to use**　Receive a proposal to split a sustained note into several attacks.

**What you get**　Read the start, end and velocity of each segment derived from the source note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
DraftNoteSplit
~~~

**Public members**

| Declaration | Description |
|---|---|
| `noteId: string` | — |
| `strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[]` | — |

**Used by** [parseDraftNoteSplits](tools.md#parsedraftnotesplits)

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L14)

## DraftOstfpScaleHost

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftostfpscalehost)

**When to use**　Integrate scale edits on a selection with host commit and Undo.

**What you get**　Retain the selection revision and project state to distinguish a proposal from a saved edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools) · [OSTFP](../../../../../OVERVIEW.md#project)

In-memory host for one OSTFP document. The caller owns durable storage.

~~~typescript
DraftOstfpScaleHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): DraftOstfpScaleHost` | — |
| `snapshot(): { revision: number; archive: ByteSequence; }` | The editing screen shows the status and modifications that the host is currently keeping. |
| `select(startTick: number, endTick: number): Promise<ScaleSelection>` | Select the operating object and obtain the choice associated with the state of the time. |
| `stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object>` | Examine the suggestions for choice and create an editing transaction before confirmation. |
| `commit(transaction: object): { revision: number; archive: ByteSequence; }` | Confirm the prepared editing in accordance with the current state and obtain the results. |
| `discard(transaction: object): boolean` | Remove the previous editing proposal. |
| `undo(): { revision: number; archive: ByteSequence; }` | You can cancel the previous editing and get the status after restoration. |

[Declaration](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [Operation contract](../../API_REFERENCE.md#note-split-editing)

## DraftOwnedVelocityChange

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftownedvelocitychange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftownedvelocitychange)

**When to use**　See which notes a proposed velocity change would affect.

**What you get**　Match each target note to its proposed velocity and check selection and ownership.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
DraftOwnedVelocityChange
~~~

**Public members**

| Declaration | Description |
|---|---|
| `change: DraftVelocityChange` | — |

**Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L204)

## DraftScaleAddition

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftscaleaddition) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftscaleaddition) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftscaleaddition)

**When to use**　Check where a proposed scale would be placed in the selected bars.

**What you get**　Compare its ID, start and duration with the existing scale layout.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
DraftScaleAddition
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |
| `tonic: { readonly step: string; readonly alter: number }` | — |
| `intervals: readonly number[]` | — |

**Used by** [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L7)

## DraftScalePlacement

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftscaleplacement) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftscaleplacement) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftscaleplacement)

**When to use**　Check where a proposed scale would be placed in the selected bars.

**What you get**　Compare its ID, start and duration with the existing scale layout.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
DraftScalePlacement
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `start: number` | — |
| `duration: number` | — |

**Used by** [readDraftScaleContext](tools.md#readdraftscalecontext) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L15)

## DraftSplitNote

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftsplitnote) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftsplitnote) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftsplitnote)

**When to use**　Receive a proposal to split a sustained note into several attacks.

**What you get**　Read the start, end and velocity of each segment derived from the source note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
DraftSplitNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `noteId: string` | — |
| `startTick: number` | — |
| `endTick: number` | — |

**Used by** [parseDraftNoteSplits](tools.md#parsedraftnotesplits) · [stageDraftNoteSplits](tools.md#stagedraftnotesplits)

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L8)

## DraftToolParameter

[JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameter) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameter) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameter)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

A parameter exposed by a host's current read grant.

~~~typescript
type DraftToolParameter = ParameterFields & ( { readonly type: "number"; readonly value?: number; readonly minimum: number; readonly maximum: number; readonly unit: string; readonly conversion?: { readonly kind: "linear"; readonly nativeUnit: string; readonly nativeMinimum: number; readonly nativeMaximum: number } } | { readonly type: "boolean"; readonly value?: boolean } | { readonly type: "choice"; readonly value?: string; readonly choices: readonly { readonly id: string; readonly label: string }[] } )
~~~

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L18)

## DraftToolParameterBlock

[JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameterblock) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameterblock)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

An automation block issued by the host, with a positive uint32 frame count.

~~~typescript
DraftToolParameterBlock
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `frameCount: number` | — |
| `linearParameterIds?: readonly string[]` | — |

**Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L5) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolParameterCatalog

[JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparametercatalog)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

A typed snapshot for one open project, plug-in instance and catalog revision.

~~~typescript
DraftToolParameterCatalog
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: 1` | — |
| `projectId: string` | — |
| `instanceId: string` | — |
| `projectRevision: number` | — |
| `catalogRevision: number` | — |
| `plugin: { readonly format: string; readonly pluginId: string }` | — |
| `parameters: readonly DraftToolParameter[]` | — |

**Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolParameterCatalog](tools.md#parsedrafttoolparametercatalog)

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L28) · [Operation contract](../../API_REFERENCE.md#read-a-typed-plug-in-parameter-catalog)

## DraftToolParameterDecision

[JA](../../../../ja/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttoolparameterdecision) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttoolparameterdecision)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

The decision for a typed proposal before confirmation and native dispatch.

~~~typescript
type DraftToolParameterDecision = "checked" | "unchanged" | "invalid-proposal" | "wrong-target" | "denied" | "stale" | "catalog-changed" | "invalid-value" | "stale-block" | "invalid-point"
~~~

**Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal)

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L12) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal)

## DraftToolTake

[JA](../../../../ja/sdk/reference/typescript/tools.md#drafttooltake) · [ES](../../../../es/sdk/reference/typescript/tools.md#drafttooltake) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#drafttooltake)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftToolTake
~~~

**Public members**

| Declaration | Description |
|---|---|
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |
| `notes: readonly { readonly id: string; readonly velocity?: number; readonly velocityDeviation?: number; readonly [field: string]: unknown; }[]` | — |

**Used by** [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L7)

## DraftVelocityChange

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitychange) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitychange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitychange)

**When to use**　See which notes a proposed velocity change would affect.

**What you get**　Match each target note to its proposed velocity and check selection and ownership.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
DraftVelocityChange
~~~

**Public members**

| Declaration | Description |
|---|---|
| `noteId: string` | — |
| `before: number \| null` | — |
| `after: number` | — |

**Used by** [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) · [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) · [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L19) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityCompRegion

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitycompregion) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitycompregion)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
type DraftVelocityCompRegion = | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number; readonly takeId: string; readonly clipId: string } | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number }
~~~

**Used by** [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L80)

## DraftVelocityHost

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityhost) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityhost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityhost)

**When to use**　Manage velocity previews, commits and Undo in a host.

**What you get**　Keep proposals bound to their project and revision from selection through Undo.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

In-memory host reference for one project instance and one editable Take.

~~~typescript
DraftVelocityHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(take: DraftToolTake): DraftVelocityHost` | — |
| `snapshot(): { revision: number; take: DraftToolTake; }` | The editing screen shows the status and modifications that the host is currently keeping. |
| `select(noteIds: readonly string[]): Selection` | Select the operating object and obtain the choice associated with the state of the time. |
| `stage(selection: Selection, changes: readonly DraftVelocityChange[]): object` | Examine the suggestions for choice and create an editing transaction before confirmation. |
| `commit(transaction: object): { revision: number; take: DraftToolTake; }` | Confirm the prepared editing in accordance with the current state and obtain the results. |
| `discard(transaction: object): boolean` | Remove the previous editing proposal. |
| `undo(): { revision: number; take: DraftToolTake; }` | You can cancel the previous editing and get the status after restoration. |

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityOwnerNotes

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityownernotes)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftVelocityOwnerNotes
~~~

**Public members**

| Declaration | Description |
|---|---|
| `notes: readonly DraftVelocityScopeNote[]` | — |
| `selectedNoteIds?: readonly string[]` | — |

**Used by** [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L194)

## DraftVelocityOwnerSpan

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityownerspan) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityownerspan)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftVelocityOwnerSpan
~~~

**Public members**

| Declaration | Description |
|---|---|
| `startTick: number` | — |
| `endTick: number` | — |
| `trackId: string` | — |
| `clipId: string` | — |
| `takeId: string` | — |

**Used by** [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) · [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) · [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) · [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L72)

## DraftVelocityScopeNote

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocityscopenote) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocityscopenote)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftVelocityScopeNote
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: string` | — |
| `startTick: number` | — |
| `velocity?: number \| null` | — |

**Used by** [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L66)

## DraftVelocityWriteTarget

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvelocitywritetarget) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvelocitywritetarget)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

~~~typescript
DraftVelocityWriteTarget
~~~

**Public members**

| Declaration | Description |
|---|---|
| `targetTrackId: string` | — |
| `targetClipId: string` | — |

**Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L199)

## draftVst3ToolDiscoveryId

[JA](../../../../ja/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [ES](../../../../es/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#draftvst3tooldiscoveryid)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[JA](../../../../ja/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [ES](../../../../es/sdk/reference/typescript/tools.md#encodedraftscalecontext) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#encodedraftscalecontext)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Encode only the public revision 1 request fields for IScaleProposal.

~~~typescript
encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array
~~~

**Call** `encodeDraftScaleContext(context)`

**Returns** `Uint8Array`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

[JA](../../../../ja/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#encodedrafttoolproposalrequest)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Encode an agreed operation with the caller's original JSON input bytes.

~~~typescript
encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array
~~~

**Call** `encodeDraftToolProposalRequest(host, tool, target, features, operation, input)`

**Returns** `Uint8Array`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[JA](../../../../ja/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [ES](../../../../es/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#inspectdraftcorecompnotelinks)

**When to use**　Trace a comp output note back to its source take.

**What you get**　Use the take-to-output mapping to identify the output note to edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the selected Comp's declared source-to-output Note links in order.

~~~typescript
inspectDraftCoreCompNoteLinks(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string): Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>
~~~

**Call** `inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)`

**Returns** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[JA](../../../../ja/sdk/reference/typescript/tools.md#negotiatedrafttool) · [ES](../../../../es/sdk/reference/typescript/tools.md#negotiatedrafttool) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#negotiatedrafttool)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Select the shared contract and operations for the current host target.

~~~typescript
negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[]; }> | null
~~~

**Call** `negotiateDraftTool(host, tool, target, features)`

**Returns** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftglobalmixinventory)

**When to use**　Inspect track and device connections in a mix inventory from the host.

**What you get**　Check that IDs, routes and individual catalogs agree at one project revision.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate an inventory payload from the local pipe or MCP before selecting tracks or devices.

~~~typescript
parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory
~~~

**Call** `parseDraftGlobalMixInventory(source)`

**Returns** `DraftGlobalMixInventory`

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [Operation contract](../../API_REFERENCE.md#read-a-global-mix-inventory) · [Usage example](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftnotesplits)

**When to use**　Receive a proposal to split a sustained note into several attacks.

**What you get**　Read the start, end and velocity of each segment derived from the source note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Check proposed strokes against the host's snapshot of selected Note intervals.

~~~typescript
parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[]
~~~

**Call** `parseDraftNoteSplits(source, selectedNotes)`

**Returns** `readonly DraftNoteSplit[]`

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftscaleadditions)

**When to use**　Check where a proposed scale would be placed in the selected bars.

**What you get**　Compare its ID, start and duration with the existing scale layout.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode additions for a host-owned half-open score tick range.

~~~typescript
parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[]
~~~

**Call** `parseDraftScaleAdditions(source, startTick, endTick)`

**Returns** `readonly DraftScaleAddition[]`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttooldescription) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttooldescription)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~typescript
parseDraftToolDescription(source: Uint8Array): ToolCapabilities
~~~

**Call** `parseDraftToolDescription(source)`

**Returns** `ToolCapabilities`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [Operation contract](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Usage example](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttoolparametercatalog)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Read a bounded draft parameter catalog and validate values against the declared domains.

~~~typescript
parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog
~~~

**Call** `parseDraftToolParameterCatalog(source)`

**Returns** `DraftToolParameterCatalog`

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [Operation contract](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedrafttoolproposalrequest)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate only the common request envelope. Operation adapters validate input.

~~~typescript
parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest
~~~

**Call** `parseDraftToolProposalRequest(source)`

**Returns** `ToolProposalRequest`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[JA](../../../../ja/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [ES](../../../../es/sdk/reference/typescript/tools.md#parsedraftvelocitychanges) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#parsedraftvelocitychanges)

**When to use**　See which notes a proposed velocity change would affect.

**What you get**　Match each target note to its proposed velocity and check selection and ownership.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~typescript
parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[]
~~~

**Call** `parseDraftVelocityChanges(source)`

**Returns** `readonly DraftVelocityChange[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [Operation contract](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

[JA](../../../../ja/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [ES](../../../../es/sdk/reference/typescript/tools.md#plandraftvelocityclipedits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#plandraftvelocityclipedits)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~typescript
planDraftVelocityClipEdits(candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[], proposals: readonly DraftOwnedVelocityChange[]): readonly DraftClipVelocityEdit[]
~~~

**Call** `planDraftVelocityClipEdits(candidates, targets, proposals)`

**Returns** `readonly DraftClipVelocityEdit[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[JA](../../../../ja/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [ES](../../../../es/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#previewdraftglobalmixbatch)

**When to use**　Review proposed changes to several devices before committing.

**What you get**　Check revisions and values and see the decision for each target and for the batch.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Check all named parameters against current catalog values and grants before batch review.

~~~typescript
previewDraftGlobalMixBatch(inventory: DraftGlobalMixInventory, request: ToolProposalRequest): DraftGlobalMixBatchPreview
~~~

**Call** `previewDraftGlobalMixBatch(inventory, request)`

**Returns** `DraftGlobalMixBatchPreview`

[Declaration](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [Operation contract](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [Usage example](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[JA](../../../../ja/sdk/reference/typescript/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsyncclient)

**When to use**　I want to update the back view of the tool while delaying the response.

**What you get**　Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Track the latest readable view for one Tool subscription. Create a new client on reconnect.

~~~typescript
ProjectSyncClient
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(initial: ProjectSyncSnapshot): ProjectSyncClient` | — |
| `get snapshot: ProjectSyncSnapshot \| undefined` | A fresh view, unavailable while a refresh is pending or after disconnect. |
| `notify(notice: Omit<ProjectSyncSnapshot, "view">): boolean` | Apply a newer notice and hide the stale view; ignore duplicates and other subscriptions. |
| `readRequest(): Omit<ProjectSyncSnapshot, "view"> \| undefined` | The subscription and minimum revision to pass to the host's snapshot reader. |
| `accept(snapshot: ProjectSyncSnapshot): boolean` | The host accepts the proposals confirmed by authorization and editing scope. Accept a complete reply only if it satisfies the latest outstanding refresh. |
| `disconnect(): void` | Hide the view and ignore all late replies for this connection. |

[Declaration](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [Operation contract](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[JA](../../../../ja/sdk/reference/typescript/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsynchost)

**When to use**　I want to inform you of the confirmed editing to multiple tools that open the same song.

**What you get**　Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Serialized, in-process Project Sync host for one uniquely identified open project.

~~~typescript
ProjectSyncHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `constructor(instanceId: string, views: ReadonlyMap<string, ByteSequence>): ProjectSyncHost` | — |
| `get projectRevision: number` | — |
| `subscribe(scope: string): ProjectSyncSnapshot` | Register a host-authorized scope and return its initial snapshot in one operation. |
| `replaceSubscription(subscriptionId: string, scope: string): ProjectSyncSnapshot` | Replace an active subscription and return only the newly authorized view at the current revision. |
| `notice(subscriptionId: string, afterRevision: number): Omit<ProjectSyncSnapshot, "view"> \| undefined` | Return the latest coalesced notice without consuming it; callers poll outside audio and UI focus. |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | Download the checkpoint stored in the specified name space. Read the complete authorized view at the current revision. |
| `publishCommitted(expectedRevision: number, views: ReadonlyMap<string, ByteSequence>): number` | Publish all projections of a committed edit or Undo. No-op and rejected edits must not call this. |
| `unsubscribe(subscriptionId: string): void` | Revoke one subscription. Resubscribing issues a fresh identifier. |
| `close(): void` | Closed the connection to the SQLite storage site. End all subscriptions and reject subsequent reads. |

[Declaration](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [Operation contract](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## ProjectSyncSnapshot

[JA](../../../../ja/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [ES](../../../../es/sdk/reference/typescript/tools.md#projectsyncsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#projectsyncsnapshot)

**When to use**　I would like to read the harmony outside the display range with the same modification.

**What you get**　Get a subscription ID and modified reading-specific view.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
ProjectSyncSnapshot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `subscriptionId: string` | — |
| `projectRevision: number` | — |
| `view: ByteSequence` | — |

[Declaration](../../../../../../sdk/typescript/src/tool-project-sync.ts#L4) · [Operation contract](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## readDraftScaleContext

[JA](../../../../ja/sdk/reference/typescript/tools.md#readdraftscalecontext) · [ES](../../../../es/sdk/reference/typescript/tools.md#readdraftscalecontext) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#readdraftscalecontext)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Read intersecting Core harmony placements in their authored order.

~~~typescript
readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number): { original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }
~~~

**Call** `readDraftScaleContext(source, maxByteLength, startTick, endTick)`

**Returns** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftcorecompoutputnotes)

**When to use**　Trace a comp output note back to its source take.

**What you get**　Use the take-to-output mapping to identify the output note to edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

~~~typescript
resolveDraftCoreCompOutputNotes(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[]): readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]
~~~

**Call** `resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)`

**Returns** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftcorevelocitycompspans)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core Take Groups before looking up a host-selected Comp.

~~~typescript
resolveDraftCoreVelocityCompSpans(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**Call** `resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)`

**Returns** `readonly DraftVelocityOwnerSpan[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocitycompspans)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project the host-selected Core Comp region list to editable ownership spans.

~~~typescript
resolveDraftVelocityCompSpans(trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**Call** `resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)`

**Returns** `readonly DraftVelocityOwnerSpan[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityownernotes)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve Note candidates for each adopted ownership interval.

~~~typescript
resolveDraftVelocityOwnerNotes(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[], owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number): readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]
~~~

**Call** `resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)`

**Returns** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityownerspans)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Partition an edit range using the host's adopted Take/Clip ownership.

~~~typescript
resolveDraftVelocityOwnerSpans(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[]): readonly DraftVelocityOwnerSpan[]
~~~

**Call** `resolveDraftVelocityOwnerSpans(startTick, endTick, spans)`

**Returns** `readonly DraftVelocityOwnerSpan[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocityscope) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocityscope)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a host-supplied range in the active Take without materializing missing velocities.

~~~typescript
resolveDraftVelocityScope(notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number, selectedNoteIds?: readonly string[]): readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]
~~~

**Call** `resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)`

**Returns** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[JA](../../../../ja/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [ES](../../../../es/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#resolvedraftvelocitytargetrange)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a Core Chord or Section by ID in Score ticks.

~~~typescript
resolveDraftVelocityTargetRange(source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string, bounds?: { readonly startTick: number; readonly endTick: number }): Readonly<{ startTick: number; endTick: number; }> | null
~~~

**Call** `resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)`

**Returns** `Readonly<{ startTick: number; endTick: number; }> | null`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[JA](../../../../ja/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [ES](../../../../es/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#selectdraftglobalmixparameters)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Select existing parameter targets from a validated snapshot without editing the project.

~~~typescript
selectDraftGlobalMixParameters(inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery = {}): DraftGlobalMixParameterSelection
~~~

**Call** `selectDraftGlobalMixParameters(inventory, query)`

**Returns** `DraftGlobalMixParameterSelection`

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [Operation contract](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [Usage example](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[JA](../../../../ja/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#stagedraftnotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#stagedraftnotesplits)

**When to use**　Assign IDs to a note split and check conflicts before committing.

**What you get**　Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Assign host-provided IDs to a proposal at the same project revision.

~~~typescript
stageDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number, reservedIds: readonly string[], newNoteIds: readonly string[]): readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]
~~~

**Call** `stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)`

**Returns** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[JA](../../../../ja/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#stagedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#stagedraftscaleadditions)

**When to use**　Check for clashes with existing scales or edits before inserting a scale.

**What you get**　Pass the host a proposal checked for revision, IDs and overlapping intervals.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Stage additions against the host's current revision and existing Scale placements.

~~~typescript
stageDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number, existing: readonly DraftScalePlacement[]): readonly DraftScaleAddition[]
~~~

**Call** `stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)`

**Returns** `readonly DraftScaleAddition[]`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## ToolCapabilities

[JA](../../../../ja/sdk/reference/typescript/tools.md#toolcapabilities) · [ES](../../../../es/sdk/reference/typescript/tools.md#toolcapabilities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#toolcapabilities)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
ToolCapabilities
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revisions: readonly number[]` | — |
| `operations: readonly ToolOperation[]` | — |

**Used by** [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) · [negotiateDraftTool](tools.md#negotiatedrafttool) · [parseDraftToolDescription](tools.md#parsedrafttooldescription)

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L19)

## ToolOperation

[JA](../../../../ja/sdk/reference/typescript/tools.md#tooloperation) · [ES](../../../../es/sdk/reference/typescript/tools.md#tooloperation) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#tooloperation)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
ToolOperation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `operation: string` | — |
| `target: string` | — |
| `requiredHostFeatures: readonly string[]` | — |

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L13)

## ToolProposalRequest

[JA](../../../../ja/sdk/reference/typescript/tools.md#toolproposalrequest) · [ES](../../../../es/sdk/reference/typescript/tools.md#toolproposalrequest) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#toolproposalrequest)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~typescript
ToolProposalRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: number` | — |
| `operation: string` | — |
| `target: string` | — |
| `input: unknown` | — |

**Used by** [checkDraftToolParameterProposal](tools.md#checkdrafttoolparameterproposal) · [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest) · [previewDraftGlobalMixBatch](tools.md#previewdraftglobalmixbatch)

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L24)

## writeDraftCoreCompOutputVelocities

[JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorecompoutputvelocities)

**When to use**　Adjust the velocities of output notes from an accepted comp.

**What you get**　Get a score or package with the matching output velocities updated.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

~~~typescript
writeDraftCoreCompOutputVelocities(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Call** `await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorenotesplits) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorenotesplits)

**When to use**　Subdivide a sustained note in a standalone .ostf score, leaving gaps for rests.

**What you get**　Get Core with the selected clip note split. Specify start, end and velocity for each attack.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![The pitch 60 consistency sound is divided into two sounds of the same height.](../../../../../../sdk/reference/music/note-split.svg)

In this standalone Core edit, the held note at ticks 800–1040 becomes two notes at the same pitch, from 800 to 900 and from 920 to 1040. The 20 ticks between them are silent.

Prepare an edit to direct Notes in a basic standalone Core 5.4 Score.

~~~typescript
writeDraftCoreNoteSplits(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Call** `await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

[JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorenotevelocities) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorenotevelocities)

**When to use**　Adjust accents on selected notes in a standalone .ostf score.

**What you get**　Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Comparison of speed of 3 sounds. Only the two sounds you choose will change.](../../../../../../sdk/reference/music/velocity.svg)

In this standalone Core edit, the first note’s velocity rises from 60 to 70. The second note had no saved velocity and now receives 50. The note outside the selection stays at 55.

Prepare a standalone Core edit for explicitly selected direct Clip notes.

~~~typescript
writeDraftCoreNoteVelocities(source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>
~~~

**Call** `writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)`

**Returns** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

[JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorescaleadditions) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorescaleadditions)

**When to use**　Save an agreed scale so another application can read it without the tool.

**What you get**　Get the score or supported package with the scale added over the selected interval.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Build a standalone Score with only the selected Scale array extended.

~~~typescript
writeDraftCoreScaleAdditions(source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number, startTick: number, endTick: number, proposal: Uint8Array): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Call** `await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

[JA](../../../../ja/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [ES](../../../../es/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch) · [ZH](../../../../zh/sdk/reference/typescript/tools.md#writedraftcorevelocitybatch)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

~~~typescript
writeDraftCoreVelocityBatch(source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**Call** `await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)`

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
