# JavaScript · Discover tools and propose edits

[![English](../../../../../images/nav/lang-en.svg)](tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/tools.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/tools.md)



Discover tools and propose edits

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [checkDraftToolParameterProposal](#checkdrafttoolparameterproposal) | Check the permissions, value and time of a proposed parameter change before applying it. | Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block. |
| [DraftOstfpScaleHost](#draftostfpscalehost) | Integrate scale edits on a selection with host commit and Undo. | Retain the selection revision and project state to distinguish a proposal from a saved edit. |
| [DraftVelocityHost](#draftvelocityhost) | Manage velocity previews, commits and Undo in a host. | Keep proposals bound to their project and revision from selection through Undo. |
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
| [writeDraftCoreCompOutputVelocities](#writedraftcorecompoutputvelocities) | Adjust the velocities of output notes from an accepted comp. | Get a score or package with the matching output velocities updated. |
| [writeDraftCoreNoteSplits](#writedraftcorenotesplits) | Split an authored note in a standalone score. | Get Core with the selected clip note split. Specify start, end and velocity for each attack. |
| [writeDraftCoreNoteVelocities](#writedraftcorenotevelocities) | Adjust the accents of selected notes in a standalone score. | Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved. |
| [writeDraftCoreScaleAdditions](#writedraftcorescaleadditions) | Save an agreed scale so another application can read it without the tool. | Get the score or supported package with the scale added over the selected interval. |
| [writeDraftCoreVelocityBatch](#writedraftcorevelocitybatch) | Apply note velocity edits across several clips together. | Match clips and notes to their owners, then use per-clip changes in a batch write. |

## checkDraftToolParameterProposal

[JA](../../../../ja/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal) · [ES](../../../../es/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#checkdrafttoolparameterproposal)

**When to use**　Check the permissions, value and time of a proposed parameter change before applying it.

**What you get**　Reports whether the current authorized catalog allows preview and, if refused, why. Validates automation points against the host-issued block.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Check an immediate or block-scoped proposal against the host's current authorized catalog.

~~~js
checkDraftToolParameterProposal(catalog, request, block)
~~~

**Returns** `DraftToolParameterDecision`

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-proposal.ts#L41) · [Operation contract](../../API_REFERENCE.md#check-a-typed-plug-in-parameter-proposal) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## DraftOstfpScaleHost

[JA](../../../../ja/sdk/reference/javascript/tools.md#draftostfpscalehost) · [ES](../../../../es/sdk/reference/javascript/tools.md#draftostfpscalehost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftostfpscalehost)

**When to use**　Integrate scale edits on a selection with host commit and Undo.

**What you get**　Retain the selection revision and project state to distinguish a proposal from a saved edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools) · [OSTFP](../../../../../OVERVIEW.md#project)

In-memory host for one OSTFP document. The caller owns durable storage.

~~~js
DraftOstfpScaleHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new DraftOstfpScaleHost(source, limits, options)` | — |
| `instance.snapshot()` | The editing screen shows the status and modifications that the host is currently keeping. |
| `instance.select(startTick, endTick)` | Select the operating object and obtain the choice associated with the state of the time. |
| `instance.stage(selection, proposal)` | Examine the suggestions for choice and create an editing transaction before confirmation. |
| `instance.commit(transaction)` | Confirm the prepared editing in accordance with the current state and obtain the results. |
| `instance.discard(transaction)` | Remove the previous editing proposal. |
| `instance.undo()` | You can cancel the previous editing and get the status after restoration. |

[Declaration](../../../../../../sdk/typescript/src/tool-scale-host.ts#L10) · [Operation contract](../../API_REFERENCE.md#note-split-editing)

## DraftVelocityHost

[JA](../../../../ja/sdk/reference/javascript/tools.md#draftvelocityhost) · [ES](../../../../es/sdk/reference/javascript/tools.md#draftvelocityhost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftvelocityhost)

**When to use**　Manage velocity previews, commits and Undo in a host.

**What you get**　Keep proposals bound to their project and revision from selection through Undo.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

In-memory host reference for one project instance and one editable Take.

~~~js
DraftVelocityHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new DraftVelocityHost(take)` | — |
| `instance.snapshot()` | The editing screen shows the status and modifications that the host is currently keeping. |
| `instance.select(noteIds)` | Select the operating object and obtain the choice associated with the state of the time. |
| `instance.stage(selection, changes)` | Examine the suggestions for choice and create an editing transaction before confirmation. |
| `instance.commit(transaction)` | Confirm the prepared editing in accordance with the current state and obtain the results. |
| `instance.discard(transaction)` | Remove the previous editing proposal. |
| `instance.undo()` | You can cancel the previous editing and get the status after restoration. |

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L380) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## draftVst3ToolDiscoveryId

[JA](../../../../ja/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid) · [ES](../../../../es/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#draftvst3tooldiscoveryid)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

~~~js
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L4) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

[JA](../../../../ja/sdk/reference/javascript/tools.md#encodedraftscalecontext) · [ES](../../../../es/sdk/reference/javascript/tools.md#encodedraftscalecontext) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#encodedraftscalecontext)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Encode only the public revision 1 request fields for IScaleProposal.

~~~js
encodeDraftScaleContext(context)
~~~

**Returns** `Uint8Array`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L54) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## encodeDraftToolProposalRequest

[JA](../../../../ja/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#encodedrafttoolproposalrequest)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Encode an agreed operation with the caller's original JSON input bytes.

~~~js
encodeDraftToolProposalRequest(host, tool, target, features, operation, input)
~~~

**Returns** `Uint8Array`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L45) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L30)

## inspectDraftCoreCompNoteLinks

[JA](../../../../ja/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks) · [ES](../../../../es/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#inspectdraftcorecompnotelinks)

**When to use**　Trace a comp output note back to its source take.

**What you get**　Use the take-to-output mapping to identify the output note to edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Read the selected Comp's declared source-to-output Note links in order.

~~~js
inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)
~~~

**Returns** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L95) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L501)

## negotiateDraftTool

[JA](../../../../ja/sdk/reference/javascript/tools.md#negotiatedrafttool) · [ES](../../../../es/sdk/reference/javascript/tools.md#negotiatedrafttool) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#negotiatedrafttool)

**When to use**　Show only the tools that can edit the current selection.

**What you get**　Match the versions, operations and targets supported by both host and tool.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Select the shared contract and operations for the current host target.

~~~js
negotiateDraftTool(host, tool, target, features)
~~~

**Returns** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L87) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L147)

## parseDraftGlobalMixInventory

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftglobalmixinventory)

**When to use**　Inspect track and device connections in a mix inventory from the host.

**What you get**　Check that IDs, routes and individual catalogs agree at one project revision.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate an inventory payload from the local pipe or MCP before selecting tracks or devices.

~~~js
parseDraftGlobalMixInventory(source)
~~~

**Returns** `DraftGlobalMixInventory`

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L157) · [Operation contract](../../API_REFERENCE.md#read-a-global-mix-inventory) · [Usage example](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L15)

## parseDraftNoteSplits

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftnotesplits) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftnotesplits)

**When to use**　Receive a proposal to split a sustained note into several attacks.

**What you get**　Read the start, end and velocity of each segment derived from the source note.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Check proposed strokes against the host's snapshot of selected Note intervals.

~~~js
parseDraftNoteSplits(source, selectedNotes)
~~~

**Returns** `readonly DraftNoteSplit[]`

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L445) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L333)

## parseDraftScaleAdditions

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftscaleadditions) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftscaleadditions)

**When to use**　Check where a proposed scale would be placed in the selected bars.

**What you get**　Compare its ID, start and duration with the existing scale layout.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode additions for a host-owned half-open score tick range.

~~~js
parseDraftScaleAdditions(source, startTick, endTick)
~~~

**Returns** `readonly DraftScaleAddition[]`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L136) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L146)

## parseDraftToolDescription

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedrafttooldescription) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedrafttooldescription) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttooldescription)

**When to use**　Discover an OSTF tool by its public interface ID.

**What you get**　Exchange the capability descriptor, check its size and contents, and read the operations the plug-in declares.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~js
parseDraftToolDescription(source)
~~~

**Returns** `ToolCapabilities`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L65) · [Operation contract](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Usage example](../../../../../../examples/sdk/tools-editing/check-parameter-pipe-client.mjs#L52)

## parseDraftToolParameterCatalog

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttoolparametercatalog)

**When to use**　Display authorized plug-in settings with their types and units.

**What you get**　Returns the validated value domains, choices, conversions, permissions and current values needed to select an edit.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Read a bounded draft parameter catalog and validate values against the declared domains.

~~~js
parseDraftToolParameterCatalog(source)
~~~

**Returns** `DraftToolParameterCatalog`

[Declaration](../../../../../../sdk/typescript/src/tool-parameter-catalog.ts#L122) · [Operation contract](../../API_REFERENCE.md#inspect-tool-operations-and-plug-in-parameters) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L11)

## parseDraftToolProposalRequest

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedrafttoolproposalrequest)

**When to use**　Request an edit proposal from different tools through the same contract.

**What you get**　Send the agreed operation and target to a compatible tool. The host commits the proposal it accepts.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Validate only the common request envelope. Operation adapters validate input.

~~~js
parseDraftToolProposalRequest(source)
~~~

**Returns** `ToolProposalRequest`

[Declaration](../../../../../../sdk/typescript/src/tool-negotiation.ts#L32) · [Operation contract](../../API_REFERENCE.md#共通のツール提案要求) · [Usage example](../../../../../../examples/sdk/tools-editing/au-parameter-tree-request.mjs#L33)

## parseDraftVelocityChanges

[JA](../../../../ja/sdk/reference/javascript/tools.md#parsedraftvelocitychanges) · [ES](../../../../es/sdk/reference/javascript/tools.md#parsedraftvelocitychanges) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#parsedraftvelocitychanges)

**When to use**　See which notes a proposed velocity change would affect.

**What you get**　Match each target note to its proposed velocity and check selection and ownership.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~js
parseDraftVelocityChanges(source)
~~~

**Returns** `readonly DraftVelocityChange[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L361) · [Operation contract](../../API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L263)

## planDraftVelocityClipEdits

[JA](../../../../ja/sdk/reference/javascript/tools.md#plandraftvelocityclipedits) · [ES](../../../../es/sdk/reference/javascript/tools.md#plandraftvelocityclipedits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#plandraftvelocityclipedits)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~js
planDraftVelocityClipEdits(candidates, targets, proposals)
~~~

**Returns** `readonly DraftClipVelocityEdit[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L209) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L272)

## previewDraftGlobalMixBatch

[JA](../../../../ja/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch) · [ES](../../../../es/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#previewdraftglobalmixbatch)

**When to use**　Review proposed changes to several devices before committing.

**What you get**　Check revisions and values and see the decision for each target and for the batch.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Check all named parameters against current catalog values and grants before batch review.

~~~js
previewDraftGlobalMixBatch(inventory, request)
~~~

**Returns** `DraftGlobalMixBatchPreview`

[Declaration](../../../../../../sdk/typescript/src/tool-global-batch.ts#L65) · [Operation contract](../../API_REFERENCE.md#preview-global-mix-batch-changes) · [Usage example](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L37)

## ProjectSyncClient

[JA](../../../../ja/sdk/reference/javascript/tools.md#projectsyncclient) · [ES](../../../../es/sdk/reference/javascript/tools.md#projectsyncclient) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#projectsyncclient)

**When to use**　I want to update the back view of the tool while delaying the response.

**What you get**　Use only the full view that corresponds to the latest notifications and subscriptions, and you can disable the view during cutting.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Track the latest readable view for one Tool subscription. Create a new client on reconnect.

~~~js
ProjectSyncClient
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new ProjectSyncClient(initial)` | — |
| `instance.snapshot` | A fresh view, unavailable while a refresh is pending or after disconnect. |
| `instance.notify(notice)` | Apply a newer notice and hide the stale view; ignore duplicates and other subscriptions. |
| `instance.readRequest()` | The subscription and minimum revision to pass to the host's snapshot reader. |
| `instance.accept(snapshot)` | The host accepts the proposals confirmed by authorization and editing scope. Accept a complete reply only if it satisfies the latest outstanding refresh. |
| `instance.disconnect()` | Hide the view and ignore all late replies for this connection. |

[Declaration](../../../../../../sdk/typescript/src/tool-project-sync.ts#L113) · [Operation contract](../../API_REFERENCE.md#read-after-a-project-sync-notice)

## ProjectSyncHost

[JA](../../../../ja/sdk/reference/javascript/tools.md#projectsynchost) · [ES](../../../../es/sdk/reference/javascript/tools.md#projectsynchost) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#projectsynchost)

**When to use**　I want to inform you of the confirmed editing to multiple tools that open the same song.

**What you get**　Provide permitted views for each subscription and inform you about the latest modifications. Published by the host when the editing or undeo is confirmed.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Serialized, in-process Project Sync host for one uniquely identified open project.

~~~js
ProjectSyncHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new ProjectSyncHost(instanceId, views)` | — |
| `instance.projectRevision` | — |
| `instance.subscribe(scope)` | Register a host-authorized scope and return its initial snapshot in one operation. |
| `instance.replaceSubscription(subscriptionId, scope)` | Replace an active subscription and return only the newly authorized view at the current revision. |
| `instance.notice(subscriptionId, afterRevision)` | Return the latest coalesced notice without consuming it; callers poll outside audio and UI focus. |
| `instance.read(subscriptionId, minimumRevision)` | Download the checkpoint stored in the specified name space. Read the complete authorized view at the current revision. |
| `instance.publishCommitted(expectedRevision, views)` | Publish all projections of a committed edit or Undo. No-op and rejected edits must not call this. |
| `instance.unsubscribe(subscriptionId)` | Revoke one subscription. Resubscribing issues a fresh identifier. |
| `instance.close()` | Closed the connection to the SQLite storage site. End all subscriptions and reject subsequent reads. |

[Declaration](../../../../../../sdk/typescript/src/tool-project-sync.ts#L11) · [Operation contract](../../API_REFERENCE.md#replace-a-project-sync-subscription)

## readDraftScaleContext

[JA](../../../../ja/sdk/reference/javascript/tools.md#readdraftscalecontext) · [ES](../../../../es/sdk/reference/javascript/tools.md#readdraftscalecontext) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#readdraftscalecontext)

**When to use**　Send the chords and scales of selected bars to a tool.

**What you get**　Read overlapping harmony events in their original ranges and order, then encode that context for a proposal request.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Read intersecting Core harmony placements in their authored order.

~~~js
readDraftScaleContext(source, maxByteLength, startTick, endTick)
~~~

**Returns** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L21) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L251)

## resolveDraftCoreCompOutputNotes

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftcorecompoutputnotes)

**When to use**　Trace a comp output note back to its source take.

**What you get**　Use the take-to-output mapping to identify the output note to edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

~~~js
resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)
~~~

**Returns** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L104) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L453)

## resolveDraftCoreVelocityCompSpans

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftcorevelocitycompspans)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Validate Core Take Groups before looking up a host-selected Comp.

~~~js
resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)
~~~

**Returns** `readonly DraftVelocityOwnerSpan[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L86) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L423)

## resolveDraftVelocityCompSpans

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocitycompspans)

**When to use**　Edit velocities across a selection that changes take partway through.

**What you get**　Match each comp interval to its owning take to delimit the edit.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Project the host-selected Core Comp region list to editable ownership spans.

~~~js
resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)
~~~

**Returns** `readonly DraftVelocityOwnerSpan[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L171) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L409)

## resolveDraftVelocityOwnerNotes

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityownernotes)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve Note candidates for each adopted ownership interval.

~~~js
resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)
~~~

**Returns** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L248) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L266)

## resolveDraftVelocityOwnerSpans

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityownerspans)

**When to use**　Split an edit selection by take or track owner.

**What you get**　Get the target notes and time intervals for each owner before editing.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Partition an edit range using the host's adopted Take/Clip ownership.

~~~js
resolveDraftVelocityOwnerSpans(startTick, endTick, spans)
~~~

**Returns** `readonly DraftVelocityOwnerSpan[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L263) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L260)

## resolveDraftVelocityScope

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocityscope) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocityscope) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocityscope)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a host-supplied range in the active Take without materializing missing velocities.

~~~js
resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)
~~~

**Returns** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L324) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L228)

## resolveDraftVelocityTargetRange

[JA](../../../../ja/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange) · [ES](../../../../es/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#resolvedraftvelocitytargetrange)

**When to use**　Determine which notes can be edited in a track, take or selection.

**What you get**　Identify the target tick range and notes for a velocity proposal.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Resolve a Core Chord or Section by ID in Score ticks.

~~~js
resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)
~~~

**Returns** `Readonly<{ startTick: number; endTick: number; }> | null`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L291) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L243)

## selectDraftGlobalMixParameters

[JA](../../../../ja/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters) · [ES](../../../../es/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#selectdraftglobalmixparameters)

**When to use**　Filter a mix inventory by track and parameter facts before proposing an edit.

**What you get**　Get the matching target IDs and their project and catalog revisions.

**Relevant part of OSTF**　[OSTF Tools](../../../../../OVERVIEW.md#tools)

Select existing parameter targets from a validated snapshot without editing the project.

~~~js
selectDraftGlobalMixParameters(inventory, query)
~~~

**Returns** `DraftGlobalMixParameterSelection`

[Declaration](../../../../../../sdk/typescript/src/tool-global-inventory.ts#L261) · [Operation contract](../../API_REFERENCE.md#select-global-mix-parameter-targets) · [Usage example](../../../../../../sdk/typescript/tests/tool-global-batch.test.mjs#L18)

## stageDraftNoteSplits

[JA](../../../../ja/sdk/reference/javascript/tools.md#stagedraftnotesplits) · [ES](../../../../es/sdk/reference/javascript/tools.md#stagedraftnotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#stagedraftnotesplits)

**When to use**　Assign IDs to a note split and check conflicts before committing.

**What you get**　Get a plan that preserves the original ID on the first note and assigns fresh IDs to subsequent notes.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Assign host-provided IDs to a proposal at the same project revision.

~~~js
stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)
~~~

**Returns** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L414) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L122)

## stageDraftScaleAdditions

[JA](../../../../ja/sdk/reference/javascript/tools.md#stagedraftscaleadditions) · [ES](../../../../es/sdk/reference/javascript/tools.md#stagedraftscaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#stagedraftscaleadditions)

**When to use**　Check for clashes with existing scales or edits before inserting a scale.

**What you get**　Pass the host a proposal checked for revision, IDs and overlapping intervals.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core) · [OSTF Tools](../../../../../OVERVIEW.md#tools)

Stage additions against the host's current revision and existing Scale placements.

~~~js
stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)
~~~

**Returns** `readonly DraftScaleAddition[]`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L90) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L151)

## writeDraftCoreCompOutputVelocities

[JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorecompoutputvelocities)

**When to use**　Adjust the velocities of output notes from an accepted comp.

**What you get**　Get a score or package with the matching output velocities updated.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

~~~js
await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L126) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L440)

## writeDraftCoreNoteSplits

[JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorenotesplits) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorenotesplits) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorenotesplits)

**When to use**　Subdivide a sustained note in a standalone .ostf score, leaving gaps for rests.

**What you get**　Get Core with the selected clip note split. Specify start, end and velocity for each attack.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![The pitch 60 consistency sound is divided into two sounds of the same height.](../../../../../../sdk/reference/music/note-split.svg)

In this standalone Core edit, the held note at ticks 800–1040 becomes two notes at the same pitch, from 800 to 900 and from 920 to 1040. The 20 ticks between them are silent.

Prepare an edit to direct Notes in a basic standalone Core 5.4 Score.

~~~js
await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-note-split.ts#L20) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L336)

## writeDraftCoreNoteVelocities

[JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorenotevelocities) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorenotevelocities)

**When to use**　Adjust accents on selected notes in a standalone .ostf score.

**What you get**　Get Core with updated velocities on notes directly owned by the clip. Their pitch, start and duration are preserved.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

![Comparison of speed of 3 sounds. Only the two sounds you choose will change.](../../../../../../sdk/reference/music/velocity.svg)

In this standalone Core edit, the first note’s velocity rises from 60 to 70. The second note had no saved velocity and now receives 50. The note outside the selection stays at 55.

Prepare a standalone Core edit for explicitly selected direct Clip notes.

~~~js
writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)
~~~

**Returns** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L458) · [Operation contract](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Usage example](../../../../../../examples/sdk/tools-editing/check-reviewed-velocity-recovery.mjs#L16)

## writeDraftCoreScaleAdditions

[JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorescaleadditions) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorescaleadditions) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorescaleadditions)

**When to use**　Save an agreed scale so another application can read it without the tool.

**What you get**　Get the score or supported package with the scale added over the selected interval.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Build a standalone Score with only the selected Scale array extended.

~~~js
await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-scale.ts#L62) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../examples/sdk/tools-editing/host.mjs#L340)

## writeDraftCoreVelocityBatch

[JA](../../../../ja/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch) · [ES](../../../../es/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch) · [ZH](../../../../zh/sdk/reference/javascript/tools.md#writedraftcorevelocitybatch)

**When to use**　Apply note velocity edits across several clips together.

**What you get**　Match clips and notes to their owners, then use per-clip changes in a batch write.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

~~~js
await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[Declaration](../../../../../../sdk/typescript/src/tool-velocity-host.ts#L43) · [Operation contract](../../API_REFERENCE.md#note-split-editing) · [Usage example](../../../../../../sdk/typescript/tests/tool-negotiation.test.mjs#L524)
