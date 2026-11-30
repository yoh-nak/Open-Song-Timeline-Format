# TypeScript · Discover tools and propose edits

ツールを発見し、編集を提案する。

[言語別索引 / Index](README.md)

## DraftClipVelocityEdit

![DraftClipVelocityEdit · interface](../figures/typescript/api-DraftClipVelocityEdit.svg)

~~~typescript
DraftClipVelocityEdit
~~~

**公開メンバー / Members**

- `trackId: string`
- `clipId: string`
- `selectedNoteIds: readonly string[]`
- `changes: readonly DraftVelocityChange[]`

**この型を使う操作 / Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits) · [writeDraftCoreVelocityBatch](tools.md#writedraftcorevelocitybatch) · [writeOstfpVelocityBatch](archive.md#writeostfpvelocitybatch)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L25)

## DraftNoteSplit

![DraftNoteSplit · interface](../figures/typescript/api-DraftNoteSplit.svg)

~~~typescript
DraftNoteSplit
~~~

**公開メンバー / Members**

- `noteId: string`
- `strokes: readonly { readonly startTick: number; readonly endTick: number; readonly velocity: number }[]`

**この型を使う操作 / Used by** [parseDraftNoteSplits](tools.md#parsedraftnotesplits)

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L13)

## DraftOstfpScaleHost

![DraftOstfpScaleHost · class](../figures/typescript/api-DraftOstfpScaleHost.svg)

In-memory host for one OSTFP document. The caller owns durable storage.

~~~typescript
DraftOstfpScaleHost
~~~

**公開メンバー / Members**

- `constructor(source: Uint8Array, limits: OstfpLimits, options: { readonly candidate?: boolean } = {}): DraftOstfpScaleHost`
- `snapshot(): { revision: number; archive: ByteSequence; }`
- `select(startTick: number, endTick: number): Promise<ScaleSelection>`
- `stage(selection: ScaleSelection, proposal: Uint8Array): Promise<object>`
- `commit(transaction: object): { revision: number; archive: ByteSequence; }`
- `discard(transaction: object): boolean`
- `undo(): { revision: number; archive: ByteSequence; }`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![DraftOstfpScaleHost.constructor](../figures/typescript/api-DraftOstfpScaleHost.constructor.svg)
![DraftOstfpScaleHost.snapshot](../figures/typescript/api-DraftOstfpScaleHost.snapshot.svg)
![DraftOstfpScaleHost.select](../figures/typescript/api-DraftOstfpScaleHost.select.svg)
![DraftOstfpScaleHost.stage](../figures/typescript/api-DraftOstfpScaleHost.stage.svg)
![DraftOstfpScaleHost.commit](../figures/typescript/api-DraftOstfpScaleHost.commit.svg)
![DraftOstfpScaleHost.discard](../figures/typescript/api-DraftOstfpScaleHost.discard.svg)
![DraftOstfpScaleHost.undo](../figures/typescript/api-DraftOstfpScaleHost.undo.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/tool-scale-host.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing)

## DraftOwnedVelocityChange

![DraftOwnedVelocityChange · interface](../figures/typescript/api-DraftOwnedVelocityChange.svg)

~~~typescript
DraftOwnedVelocityChange
~~~

**公開メンバー / Members**

- `change: DraftVelocityChange`

**この型を使う操作 / Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L192)

## DraftScaleAddition

![DraftScaleAddition · interface](../figures/typescript/api-DraftScaleAddition.svg)

~~~typescript
DraftScaleAddition
~~~

**公開メンバー / Members**

- `id: string`
- `start: number`
- `duration: number`
- `tonic: { readonly step: string; readonly alter: number }`
- `intervals: readonly number[]`

**この型を使う操作 / Used by** [parseDraftScaleAdditions](tools.md#parsedraftscaleadditions) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L6)

## DraftScalePlacement

![DraftScalePlacement · interface](../figures/typescript/api-DraftScalePlacement.svg)

~~~typescript
DraftScalePlacement
~~~

**公開メンバー / Members**

- `id: string`
- `start: number`
- `duration: number`

**この型を使う操作 / Used by** [readDraftScaleContext](tools.md#readdraftscalecontext) · [stageDraftScaleAdditions](tools.md#stagedraftscaleadditions)

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L14)

## DraftSplitNote

![DraftSplitNote · interface](../figures/typescript/api-DraftSplitNote.svg)

~~~typescript
DraftSplitNote
~~~

**公開メンバー / Members**

- `noteId: string`
- `startTick: number`
- `endTick: number`

**この型を使う操作 / Used by** [parseDraftNoteSplits](tools.md#parsedraftnotesplits) · [stageDraftNoteSplits](tools.md#stagedraftnotesplits)

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L7)

## DraftToolTake

![DraftToolTake · interface](../figures/typescript/api-DraftToolTake.svg)

~~~typescript
DraftToolTake
~~~

**公開メンバー / Members**

- `trackId: string`
- `clipId: string`
- `takeId: string`
- `notes: readonly { readonly id: string; readonly velocity?: number; readonly velocityDeviation?: number; readonly [field: string]: unknown; }[]`

**この型を使う操作 / Used by** [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L7)

## DraftVelocityChange

![DraftVelocityChange · interface](../figures/typescript/api-DraftVelocityChange.svg)

~~~typescript
DraftVelocityChange
~~~

**公開メンバー / Members**

- `noteId: string`
- `before: number | null`
- `after: number`

**この型を使う操作 / Used by** [parseDraftVelocityChanges](tools.md#parsedraftvelocitychanges) · [writeDraftCoreCompOutputVelocities](tools.md#writedraftcorecompoutputvelocities) · [writeDraftCoreNoteVelocities](tools.md#writedraftcorenotevelocities) · [writeOstfpCompOutputVelocities](archive.md#writeostfpcompoutputvelocities) · [writeOstfpNoteVelocities](archive.md#writeostfpnotevelocities)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L19) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityCompRegion

![DraftVelocityCompRegion · type](../figures/typescript/api-DraftVelocityCompRegion.svg)

~~~typescript
type DraftVelocityCompRegion = | { readonly kind: "source"; readonly startTick: number; readonly durationTicks: number; readonly takeId: string; readonly clipId: string } | { readonly kind: "silence"; readonly startTick: number; readonly durationTicks: number }
~~~

**この型を使う操作 / Used by** [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L68)

## DraftVelocityHost

![DraftVelocityHost · class](../figures/typescript/api-DraftVelocityHost.svg)

In-memory host reference for one project instance and one editable Take.

~~~typescript
DraftVelocityHost
~~~

**公開メンバー / Members**

- `constructor(take: DraftToolTake): DraftVelocityHost`
- `snapshot(): { revision: number; take: DraftToolTake; }`
- `select(noteIds: readonly string[]): Selection`
- `stage(selection: Selection, changes: readonly DraftVelocityChange[]): object`
- `commit(transaction: object): { revision: number; take: DraftToolTake; }`
- `discard(transaction: object): boolean`
- `undo(): { revision: number; take: DraftToolTake; }`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![DraftVelocityHost.constructor](../figures/typescript/api-DraftVelocityHost.constructor.svg)
![DraftVelocityHost.snapshot](../figures/typescript/api-DraftVelocityHost.snapshot.svg)
![DraftVelocityHost.select](../figures/typescript/api-DraftVelocityHost.select.svg)
![DraftVelocityHost.stage](../figures/typescript/api-DraftVelocityHost.stage.svg)
![DraftVelocityHost.commit](../figures/typescript/api-DraftVelocityHost.commit.svg)
![DraftVelocityHost.discard](../figures/typescript/api-DraftVelocityHost.discard.svg)
![DraftVelocityHost.undo](../figures/typescript/api-DraftVelocityHost.undo.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L368) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## DraftVelocityOwnerNotes

![DraftVelocityOwnerNotes · interface](../figures/typescript/api-DraftVelocityOwnerNotes.svg)

~~~typescript
DraftVelocityOwnerNotes
~~~

**公開メンバー / Members**

- `notes: readonly DraftVelocityScopeNote[]`
- `selectedNoteIds?: readonly string[]`

**この型を使う操作 / Used by** [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L182)

## DraftVelocityOwnerSpan

![DraftVelocityOwnerSpan · interface](../figures/typescript/api-DraftVelocityOwnerSpan.svg)

~~~typescript
DraftVelocityOwnerSpan
~~~

**公開メンバー / Members**

- `startTick: number`
- `endTick: number`
- `trackId: string`
- `clipId: string`
- `takeId: string`

**この型を使う操作 / Used by** [resolveDraftCoreVelocityCompSpans](tools.md#resolvedraftcorevelocitycompspans) · [resolveDraftVelocityCompSpans](tools.md#resolvedraftvelocitycompspans) · [resolveDraftVelocityOwnerNotes](tools.md#resolvedraftvelocityownernotes) · [resolveDraftVelocityOwnerSpans](tools.md#resolvedraftvelocityownerspans)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L60)

## DraftVelocityScopeNote

![DraftVelocityScopeNote · interface](../figures/typescript/api-DraftVelocityScopeNote.svg)

~~~typescript
DraftVelocityScopeNote
~~~

**公開メンバー / Members**

- `id: string`
- `startTick: number`
- `velocity?: number | null`

**この型を使う操作 / Used by** [resolveDraftVelocityScope](tools.md#resolvedraftvelocityscope)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L54)

## DraftVelocityWriteTarget

![DraftVelocityWriteTarget · interface](../figures/typescript/api-DraftVelocityWriteTarget.svg)

~~~typescript
DraftVelocityWriteTarget
~~~

**公開メンバー / Members**

- `targetTrackId: string`
- `targetClipId: string`

**この型を使う操作 / Used by** [planDraftVelocityClipEdits](tools.md#plandraftvelocityclipedits)

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L187)

## draftVst3ToolDiscoveryId

![draftVst3ToolDiscoveryId · value](../figures/typescript/api-draftVst3ToolDiscoveryId.svg)

~~~typescript
draftVst3ToolDiscoveryId: "20fda269-4a56-44e5-9749-5ef691965433"
~~~

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L4) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## encodeDraftScaleContext

![encodeDraftScaleContext · function](../figures/typescript/api-encodeDraftScaleContext.svg)

Encode only the public revision 1 request fields for IScaleProposal.

~~~typescript
encodeDraftScaleContext(context: ReturnType<typeof readDraftScaleContext>): Uint8Array
~~~

**呼び出し方 / Call** `encodeDraftScaleContext(context)`

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L53) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L155)

## encodeDraftToolProposalRequest

![encodeDraftToolProposalRequest · function](../figures/typescript/api-encodeDraftToolProposalRequest.svg)

Encode an agreed operation with the caller's original JSON input bytes.

~~~typescript
encodeDraftToolProposalRequest(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>, operation: string, input: Uint8Array): Uint8Array
~~~

**呼び出し方 / Call** `encodeDraftToolProposalRequest(host, tool, target, features, operation, input)`

**戻り値 / Returns** `Uint8Array`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L38) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求)

## inspectDraftCoreCompNoteLinks

![inspectDraftCoreCompNoteLinks · function](../figures/typescript/api-inspectDraftCoreCompNoteLinks.svg)

Read the selected Comp's declared source-to-output Note links in order.

**用途**　Draft Core Comp Note Links — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectDraftCoreCompNoteLinks(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string): Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>
~~~

**呼び出し方 / Call** `inspectDraftCoreCompNoteLinks(source, maxBytes, maxChecks, groupId, compId)`

**戻り値 / Returns** `Readonly<{ trackId: string; groupId: string; compId: string; noteLinks: readonly Readonly<{ sourceNoteId: string; outputNoteId: string; }>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L83) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L466)

## negotiateDraftTool

![negotiateDraftTool · function](../figures/typescript/api-negotiateDraftTool.svg)

Select the shared contract and operations for the current host target.

~~~typescript
negotiateDraftTool(host: ToolCapabilities, tool: ToolCapabilities, target: string, features: ReadonlySet<string>): Readonly<{ revision: number; operations: readonly string[]; }> | null
~~~

**呼び出し方 / Call** `negotiateDraftTool(host, tool, target, features)`

**戻り値 / Returns** `Readonly<{ revision: number; operations: readonly string[]; }> | null`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L80) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L176)

## parseDraftNoteSplits

![parseDraftNoteSplits · function](../figures/typescript/api-parseDraftNoteSplits.svg)

Check proposed strokes against the host's snapshot of selected Note intervals.

~~~typescript
parseDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[]): readonly DraftNoteSplit[]
~~~

**呼び出し方 / Call** `parseDraftNoteSplits(source, selectedNotes)`

**戻り値 / Returns** `readonly DraftNoteSplit[]`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L440) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L106)

## parseDraftScaleAdditions

![parseDraftScaleAdditions · function](../figures/typescript/api-parseDraftScaleAdditions.svg)

Decode additions for a host-owned half-open score tick range.

~~~typescript
parseDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number): readonly DraftScaleAddition[]
~~~

**呼び出し方 / Call** `parseDraftScaleAdditions(source, startTick, endTick)`

**戻り値 / Returns** `readonly DraftScaleAddition[]`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L133) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L131)

## parseDraftToolDescription

![parseDraftToolDescription · function](../figures/typescript/api-parseDraftToolDescription.svg)

Decode the bounded UTF-8 descriptor before attempting negotiation.

~~~typescript
parseDraftToolDescription(source: Uint8Array): ToolCapabilities
~~~

**呼び出し方 / Call** `parseDraftToolDescription(source)`

**戻り値 / Returns** `ToolCapabilities`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L58) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L174)

## parseDraftToolProposalRequest

![parseDraftToolProposalRequest · function](../figures/typescript/api-parseDraftToolProposalRequest.svg)

Validate only the common request envelope. Operation adapters validate input.

~~~typescript
parseDraftToolProposalRequest(source: Uint8Array): ToolProposalRequest
~~~

**呼び出し方 / Call** `parseDraftToolProposalRequest(source)`

**戻り値 / Returns** `ToolProposalRequest`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L25) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#共通のツール提案要求)

## parseDraftVelocityChanges

![parseDraftVelocityChanges · function](../figures/typescript/api-parseDraftVelocityChanges.svg)

Decode only the proposed changes. Selection and project identity belong to the host.

~~~typescript
parseDraftVelocityChanges(source: Uint8Array): readonly DraftVelocityChange[]
~~~

**呼び出し方 / Call** `parseDraftVelocityChanges(source)`

**戻り値 / Returns** `readonly DraftVelocityChange[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L349) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#vst3-ostf-tools-descriptor-decoding) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L293)

## planDraftVelocityClipEdits

![planDraftVelocityClipEdits · function](../figures/typescript/api-planDraftVelocityClipEdits.svg)

Bind validated host-owned candidates to explicit direct Score destinations.

~~~typescript
planDraftVelocityClipEdits(candidates: ReturnType<typeof resolveDraftVelocityOwnerNotes>, targets: readonly DraftVelocityWriteTarget[], proposals: readonly DraftOwnedVelocityChange[]): readonly DraftClipVelocityEdit[]
~~~

**呼び出し方 / Call** `planDraftVelocityClipEdits(candidates, targets, proposals)`

**戻り値 / Returns** `readonly DraftClipVelocityEdit[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L197) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L244)

## readDraftScaleContext

![readDraftScaleContext · function](../figures/typescript/api-readDraftScaleContext.svg)

Read intersecting Core harmony placements in their authored order.

**用途**　Draft Scale Context — 指定した入力から保存済みの情報を読み取る。

~~~typescript
readDraftScaleContext(source: Uint8Array, maxByteLength: number, startTick: number, endTick: number): { original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }
~~~

**呼び出し方 / Call** `readDraftScaleContext(source, maxByteLength, startTick, endTick)`

**戻り値 / Returns** `{ original: ByteSequence; ppq: number; startTick: number; endTick: number; chords: (Record<string, unknown> & DraftScalePlacement)[]; scales: (Record<string, unknown> & DraftScalePlacement)[]; }`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L20) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L153)

## resolveDraftCoreCompOutputNotes

![resolveDraftCoreCompOutputNotes · function](../figures/typescript/api-resolveDraftCoreCompOutputNotes.svg)

Locate explicitly selected Notes in the chosen Comp's authored output Clips.

**用途**　Draft Core Comp Output Notes — 参照先を特定する。

~~~typescript
resolveDraftCoreCompOutputNotes(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, noteIds: readonly string[]): readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]
~~~

**呼び出し方 / Call** `resolveDraftCoreCompOutputNotes(source, maxBytes, maxChecks, groupId, compId, noteIds)`

**戻り値 / Returns** `readonly Readonly<{ before: number | null; trackId: string; clipId: string; noteId: string; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L92) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L425)

## resolveDraftCoreVelocityCompSpans

![resolveDraftCoreVelocityCompSpans · function](../figures/typescript/api-resolveDraftCoreVelocityCompSpans.svg)

Validate Core Take Groups before looking up a host-selected Comp.

**用途**　Draft Core Velocity Comp Spans — 参照先を特定する。

~~~typescript
resolveDraftCoreVelocityCompSpans(source: Uint8Array, maxBytes: number, maxChecks: number, groupId: string, compId: string, startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方 / Call** `resolveDraftCoreVelocityCompSpans(source, maxBytes, maxChecks, groupId, compId, startTick, endTick)`

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L74) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L395)

## resolveDraftVelocityCompSpans

![resolveDraftVelocityCompSpans · function](../figures/typescript/api-resolveDraftVelocityCompSpans.svg)

Project the host-selected Core Comp region list to editable ownership spans.

**用途**　Draft Velocity Comp Spans — 参照先を特定する。

~~~typescript
resolveDraftVelocityCompSpans(trackId: string, regions: readonly DraftVelocityCompRegion[], startTick: number, endTick: number): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityCompSpans(trackId, regions, startTick, endTick)`

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L159) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L381)

## resolveDraftVelocityOwnerNotes

![resolveDraftVelocityOwnerNotes · function](../figures/typescript/api-resolveDraftVelocityOwnerNotes.svg)

Resolve Note candidates for each adopted ownership interval.

**用途**　Draft Velocity Owner Notes — 参照先を特定する。

~~~typescript
resolveDraftVelocityOwnerNotes(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[], owners: readonly DraftVelocityOwnerNotes[], defaultVelocity: number): readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityOwnerNotes(startTick, endTick, spans, owners, defaultVelocity)`

**戻り値 / Returns** `readonly Readonly<{ notes: readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]; startTick: number; endTick: number; trackId: string; clipId: string; takeId: string; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L236) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L238)

## resolveDraftVelocityOwnerSpans

![resolveDraftVelocityOwnerSpans · function](../figures/typescript/api-resolveDraftVelocityOwnerSpans.svg)

Partition an edit range using the host's adopted Take/Clip ownership.

**用途**　Draft Velocity Owner Spans — 参照先を特定する。

~~~typescript
resolveDraftVelocityOwnerSpans(startTick: number, endTick: number, spans: readonly DraftVelocityOwnerSpan[]): readonly DraftVelocityOwnerSpan[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityOwnerSpans(startTick, endTick, spans)`

**戻り値 / Returns** `readonly DraftVelocityOwnerSpan[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L251) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L232)

## resolveDraftVelocityScope

![resolveDraftVelocityScope · function](../figures/typescript/api-resolveDraftVelocityScope.svg)

Resolve a host-supplied range in the active Take without materializing missing velocities.

**用途**　Draft Velocity Scope — 参照先を特定する。

~~~typescript
resolveDraftVelocityScope(notes: readonly DraftVelocityScopeNote[], startTick: number, endTick: number, defaultVelocity: number, selectedNoteIds?: readonly string[]): readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]
~~~

**呼び出し方 / Call** `resolveDraftVelocityScope(notes, startTick, endTick, defaultVelocity, selectedNoteIds)`

**戻り値 / Returns** `readonly Readonly<{ noteId: string; startTick: number; before: number | null; effectiveVelocity: number; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L312) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L200)

## resolveDraftVelocityTargetRange

![resolveDraftVelocityTargetRange · function](../figures/typescript/api-resolveDraftVelocityTargetRange.svg)

Resolve a Core Chord or Section by ID in Score ticks.

**用途**　Draft Velocity Target Range — 参照先を特定する。

~~~typescript
resolveDraftVelocityTargetRange(source: Uint8Array, maxByteLength: number, kind: "chord" | "section", id: string, bounds?: { readonly startTick: number; readonly endTick: number }): Readonly<{ startTick: number; endTick: number; }> | null
~~~

**呼び出し方 / Call** `resolveDraftVelocityTargetRange(source, maxByteLength, kind, id, bounds)`

**戻り値 / Returns** `Readonly<{ startTick: number; endTick: number; }> | null`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L279) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L215)

## stageDraftNoteSplits

![stageDraftNoteSplits · function](../figures/typescript/api-stageDraftNoteSplits.svg)

Assign host-provided IDs to a proposal at the same project revision.

**用途**　Draft Note Splits — 編集候補を準備する。

~~~typescript
stageDraftNoteSplits(source: Uint8Array, selectedNotes: readonly DraftSplitNote[], expectedRevision: number, currentRevision: number, reservedIds: readonly string[], newNoteIds: readonly string[]): readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]
~~~

**呼び出し方 / Call** `stageDraftNoteSplits(source, selectedNotes, expectedRevision, currentRevision, reservedIds, newNoteIds)`

**戻り値 / Returns** `readonly Readonly<{ sourceNoteId: string; notes: readonly Readonly<{ noteId: string; startTick: number; endTick: number; velocity: number; }>[]; }>[]`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L409) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L107)

## stageDraftScaleAdditions

![stageDraftScaleAdditions · function](../figures/typescript/api-stageDraftScaleAdditions.svg)

Stage additions against the host's current revision and existing Scale placements.

**用途**　Draft Scale Additions — 編集候補を準備する。

~~~typescript
stageDraftScaleAdditions(source: Uint8Array, startTick: number, endTick: number, expectedRevision: number, currentRevision: number, existing: readonly DraftScalePlacement[]): readonly DraftScaleAddition[]
~~~

**呼び出し方 / Call** `stageDraftScaleAdditions(source, startTick, endTick, expectedRevision, currentRevision, existing)`

**戻り値 / Returns** `readonly DraftScaleAddition[]`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L87) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L136)

## ToolCapabilities

![ToolCapabilities · interface](../figures/typescript/api-ToolCapabilities.svg)

~~~typescript
ToolCapabilities
~~~

**公開メンバー / Members**

- `revisions: readonly number[]`
- `operations: readonly ToolOperation[]`

**この型を使う操作 / Used by** [encodeDraftToolProposalRequest](tools.md#encodedrafttoolproposalrequest) · [negotiateDraftTool](tools.md#negotiatedrafttool) · [parseDraftToolDescription](tools.md#parsedrafttooldescription)

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L12)

## ToolOperation

![ToolOperation · interface](../figures/typescript/api-ToolOperation.svg)

~~~typescript
ToolOperation
~~~

**公開メンバー / Members**

- `operation: string`
- `target: string`
- `requiredHostFeatures: readonly string[]`

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L6)

## ToolProposalRequest

![ToolProposalRequest · interface](../figures/typescript/api-ToolProposalRequest.svg)

~~~typescript
ToolProposalRequest
~~~

**公開メンバー / Members**

- `revision: number`
- `operation: string`
- `target: string`
- `input: unknown`

**この型を使う操作 / Used by** [parseDraftToolProposalRequest](tools.md#parsedrafttoolproposalrequest)

[宣言 / Source](../../../sdk/typescript/src/tool-negotiation.ts#L17)

## writeDraftCoreCompOutputVelocities

![writeDraftCoreCompOutputVelocities · function](../figures/typescript/api-writeDraftCoreCompOutputVelocities.svg)

Prepare a velocity-only edit to the explicitly selected Comp's authored outputs.

**用途**　Draft Core Comp Output Velocities — 指定範囲の編集結果を書き出す。

~~~typescript
writeDraftCoreCompOutputVelocities(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, maxChecks: number, groupId: string, compId: string, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreCompOutputVelocities(source, expected, maxBytes, maxChecks, groupId, compId, selectedNoteIds, changes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L114) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L412)

## writeDraftCoreNoteSplits

![writeDraftCoreNoteSplits · function](../figures/typescript/api-writeDraftCoreNoteSplits.svg)

Prepare an edit to direct Notes in a basic standalone Core 5.4 Score.

**用途**　Draft Core Note Splits — 指定範囲の編集結果を書き出す。

~~~typescript
writeDraftCoreNoteSplits(source: Uint8Array, expected: ArtifactIdentity, maxBytes: number, trackId: string, clipId: string, selectedIds: readonly string[], proposal: Uint8Array, newNoteIds: readonly string[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreNoteSplits(source, expected, maxBytes, trackId, clipId, selectedIds, proposal, newNoteIds)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-note-split.ts#L19) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L65)

## writeDraftCoreNoteVelocities

![writeDraftCoreNoteVelocities · function](../figures/typescript/api-writeDraftCoreNoteVelocities.svg)

Prepare a standalone Core edit for explicitly selected direct Clip notes.

**用途**　Draft Core Note Velocities — 指定範囲の編集結果を書き出す。

~~~typescript
writeDraftCoreNoteVelocities(source: Uint8Array, maxByteLength: number, target: Pick<DraftToolTake, "trackId" | "clipId">, selectedNoteIds: readonly string[], changes: readonly DraftVelocityChange[]): Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>
~~~

**呼び出し方 / Call** `writeDraftCoreNoteVelocities(source, maxByteLength, target, selectedNoteIds, changes)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L446) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L317)

## writeDraftCoreScaleAdditions

![writeDraftCoreScaleAdditions · function](../figures/typescript/api-writeDraftCoreScaleAdditions.svg)

Build a standalone Score with only the selected Scale array extended.

**用途**　Draft Core Scale Additions — 指定範囲の編集結果を書き出す。

~~~typescript
writeDraftCoreScaleAdditions(source: Uint8Array, expectedIdentity: ArtifactIdentity, maxByteLength: number, startTick: number, endTick: number, proposal: Uint8Array): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreScaleAdditions(source, expectedIdentity, maxByteLength, startTick, endTick, proposal)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-scale.ts#L61) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L164)

## writeDraftCoreVelocityBatch

![writeDraftCoreVelocityBatch · function](../figures/typescript/api-writeDraftCoreVelocityBatch.svg)

Prepare one candidate for distinct direct Clip owners on a pinned Score.

**用途**　Draft Core Velocity Batch — 指定範囲の編集結果を書き出す。

~~~typescript
writeDraftCoreVelocityBatch(source: Uint8Array, expected: ArtifactIdentity, maxByteLength: number, edits: readonly DraftClipVelocityEdit[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>
~~~

**呼び出し方 / Call** `await writeDraftCoreVelocityBatch(source, expected, maxByteLength, edits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; inspection: CoreInspection<"6.0.0" | "5.4.0" | "6.0.0-draft.1">; }>>`

[宣言 / Source](../../../sdk/typescript/src/tool-velocity-host.ts#L33) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#note-split-editing) · [実際の呼び出し / Example](../../../sdk/typescript/tests/tool-negotiation.test.mjs#L489)
