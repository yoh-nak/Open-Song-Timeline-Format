# TypeScript · Exchange changes and persist transactions

差分を交換してトランザクションを保存する。

[言語別索引 / Index](README.md)

## advanceEfficientProposalStatus

![advanceEfficientProposalStatus · function](../figures/typescript/api-advanceEfficientProposalStatus.svg)

Retain the latest consistent status of the exact same transaction and proposal.

~~~typescript
advanceEfficientProposalStatus(previous: ReturnType<typeof inspectEfficientProposalStatus>, incoming: ReturnType<typeof inspectEfficientProposalStatus>): ReturnType<typeof inspectEfficientProposalStatus>
~~~

**呼び出し方 / Call** `advanceEfficientProposalStatus(previous, incoming)`

**戻り値 / Returns** `ReturnType<typeof inspectEfficientProposalStatus>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5413)

## assembleEfficientBlob

![assembleEfficientBlob · function](../figures/typescript/api-assembleEfficientBlob.svg)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~typescript
assembleEfficientBlob(blob: Readonly<{ sha256: string; byteLength: number }>, chunks: readonly Awaited<ReturnType<typeof inspectEfficientBlobChunk>>[], maxBlobBytes: number, maxChunks: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L430) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5613)

## checkEfficientProposalResources

![checkEfficientProposalResources · function](../figures/typescript/api-checkEfficientProposalResources.svg)

Check local proposal resources and validate exact native members without publishing or staging state.

~~~typescript
checkEfficientProposalResources(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[], localBlobs: ReadonlyMap<string, ByteSequence>, limits: OstfpLimits): Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)`

**戻り値 / Returns** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L298)

## EfficientCheckpointRecord

![EfficientCheckpointRecord · interface](../figures/typescript/api-EfficientCheckpointRecord.svg)

~~~typescript
EfficientCheckpointRecord
~~~

**公開メンバー / Members**

- `revision: string` — Storage-generated revision, never reused within the namespace.
- `bytes: ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L4)

## EfficientCheckpointStorage

![EfficientCheckpointStorage · interface](../figures/typescript/api-EfficientCheckpointStorage.svg)

~~~typescript
EfficientCheckpointStorage
~~~

**公開メンバー / Members**

- `read(namespace: string): Promise<EfficientCheckpointRecord | undefined>`
- `replace(namespace: string, expectedRevision: string | undefined, bytes: ByteSequence): Promise<{ readonly state: "saved"; readonly revision: string } | { readonly state: "conflict" }>` — Atomically compare the revision and durably replace the full checkpoint.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientCheckpointStorage.read](../figures/typescript/api-EfficientCheckpointStorage.read.svg)
![EfficientCheckpointStorage.replace](../figures/typescript/api-EfficientCheckpointStorage.replace.svg)

</details>

**この型を使う操作 / Used by** [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) · [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate)

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

![EfficientCheckpointWrite · type](../figures/typescript/api-EfficientCheckpointWrite.svg)

~~~typescript
type EfficientCheckpointWrite = | Readonly<{ state: "saved"; revision: string; reconciled: boolean }> | Readonly<{ state: "conflict" }> | Readonly<{ state: "unknown" }>
~~~

**この型を使う操作 / Used by** [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) · [initializeDraftAdoption](generation.md#initializedraftadoption) · [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint)

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L17)

## EfficientCommitHost

![EfficientCommitHost · class](../figures/typescript/api-EfficientCommitHost.svg)

In-memory reference host for one project and one authenticated caller/service scope.

~~~typescript
EfficientCommitHost
~~~

**公開メンバー / Members**

- `constructor(initial: Inventory, readonly maxReceipts: number): EfficientCommitHost`
- `current(): Inventory`
- `recover(transactionId: string, proposalSha256: string, commitKey: string): Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" | "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" | "stale-base" | "already-terminal"; }> | Readonly<...>` — A missing receipt has an unknown outcome and does not authorize a retry with a new key.
- `checkpoint(transactions: EfficientTransactionStore, maxBytes: number): ByteSequence`
- `static restore(source: Uint8Array, maxBytes: number, maxReceipts: number, maxTransactions: number, namespace: string, active: Inventory): Readonly<{ host: EfficientCommitHost; transactions: EfficientTransactionStore; }>`
- `commit(transactions: EfficientTransactionStore, proposal: Proposal, commitKey: string, hostCheck: (current: Inventory, result: Inventory) => boolean): EfficientCommitReceipt` — The synchronous host check must re-evaluate authority and current dependencies.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientCommitHost.constructor](../figures/typescript/api-EfficientCommitHost.constructor.svg)
![EfficientCommitHost.current](../figures/typescript/api-EfficientCommitHost.current.svg)
![EfficientCommitHost.recover](../figures/typescript/api-EfficientCommitHost.recover.svg)
![EfficientCommitHost.checkpoint](../figures/typescript/api-EfficientCommitHost.checkpoint.svg)
![EfficientCommitHost.restore](../figures/typescript/api-EfficientCommitHost.restore.svg)
![EfficientCommitHost.commit](../figures/typescript/api-EfficientCommitHost.commit.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/efficient_commit.ts#L46) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

![EfficientCommitReceipt · type](../figures/typescript/api-EfficientCommitReceipt.svg)

~~~typescript
type EfficientCommitReceipt = Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" | "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" | "stale-base" | "already-terminal"; }>
~~~

[宣言 / Source](../../../sdk/typescript/src/efficient_commit.ts#L11)

## EfficientInventoryRequest

![EfficientInventoryRequest · interface](../figures/typescript/api-EfficientInventoryRequest.svg)

~~~typescript
EfficientInventoryRequest
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `messageId: string`
- `inReplyTo?: string`
- `projectId: string`
- `inventorySha256?: string`
- `limits: Readonly<Partial<Record<typeof limitKeys[number], number>>>`

**この型を使う操作 / Used by** [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest)

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L18)

## EfficientTransactionSnapshot

![EfficientTransactionSnapshot · interface](../figures/typescript/api-EfficientTransactionSnapshot.svg)

~~~typescript
EfficientTransactionSnapshot
~~~

**公開メンバー / Members**

- `transactionId: string`
- `proposal: Readonly<ArtifactIdentity>`
- `sequence: number`
- `phase: Phase` — Local phase; awaiting-host is not a wire protocol state.
- `missingBlobs: readonly Readonly<ArtifactIdentity>[]`
- `reason?: string`

**この型を使う操作 / Used by** [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus)

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L12)

## EfficientTransactionStore

![EfficientTransactionStore · class](../figures/typescript/api-EfficientTransactionStore.svg)

Local retention for one authenticated caller/service namespace supplied by the host.

~~~typescript
EfficientTransactionStore
~~~

**公開メンバー / Members**

- `constructor(readonly maxTransactions: number, readonly namespace?: string): EfficientTransactionStore`
- `retain(proposal: Proposal, preflight: Preflight): EfficientTransactionSnapshot`
- `query(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot`
- `queryDigest(transactionId: string, proposalSha256: string): EfficientTransactionSnapshot`
- `refresh(transactionId: string, preflight: Preflight): EfficientTransactionSnapshot`
- `accept(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` — Called by the host only after its own scope, semantic and authority checks.
- `end(transactionId: string, proposal: Readonly<ArtifactIdentity>, phase: "rejected" | "discarded" | "expired", reason: string): EfficientTransactionSnapshot`
- `applyAccepted(transactionId: string, proposal: Readonly<ArtifactIdentity>, publish: () => void): boolean` — Host boundary: publish a prepared in-memory result while the retained transaction is still ready.
- `snapshots(): readonly EfficientTransactionSnapshot[]`
- `checkpoint(maxBytes: number): ByteSequence` — Export a storage checkpoint for this host-assigned namespace.
- `static restore(source: Uint8Array, maxBytes: number, maxTransactions: number, namespace: string): EfficientTransactionStore` — Restore all records or fail without returning a partial store.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientTransactionStore.constructor](../figures/typescript/api-EfficientTransactionStore.constructor.svg)
![EfficientTransactionStore.retain](../figures/typescript/api-EfficientTransactionStore.retain.svg)
![EfficientTransactionStore.query](../figures/typescript/api-EfficientTransactionStore.query.svg)
![EfficientTransactionStore.queryDigest](../figures/typescript/api-EfficientTransactionStore.queryDigest.svg)
![EfficientTransactionStore.refresh](../figures/typescript/api-EfficientTransactionStore.refresh.svg)
![EfficientTransactionStore.accept](../figures/typescript/api-EfficientTransactionStore.accept.svg)
![EfficientTransactionStore.end](../figures/typescript/api-EfficientTransactionStore.end.svg)
![EfficientTransactionStore.applyAccepted](../figures/typescript/api-EfficientTransactionStore.applyAccepted.svg)
![EfficientTransactionStore.snapshots](../figures/typescript/api-EfficientTransactionStore.snapshots.svg)
![EfficientTransactionStore.checkpoint](../figures/typescript/api-EfficientTransactionStore.checkpoint.svg)
![EfficientTransactionStore.restore](../figures/typescript/api-EfficientTransactionStore.restore.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L31) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

![inspectBoundInventory · function](../figures/typescript/api-inspectBoundInventory.svg)

Verify a BoundInventory record and inspect its declared file closure.

**用途**　Bound Inventory — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectBoundInventory(source: Uint8Array, maxRecordBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L393)

## inspectEfficientBlobChunk

![inspectEfficientBlobChunk · function](../figures/typescript/api-inspectEfficientBlobChunk.svg)

Inspect a response against an already inspected request.

**用途**　Efficient Blob Chunk — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientBlobChunk(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientBlobRequest>): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**呼び出し方 / Call** `await inspectEfficientBlobChunk(source, maxMessageBytes, request)`

**戻り値 / Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L404) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5609)

## inspectEfficientBlobRequest

![inspectEfficientBlobRequest · function](../figures/typescript/api-inspectEfficientBlobRequest.svg)

Inspect a bounded half-open request without obtaining any bytes.

**用途**　Efficient Blob Request — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientBlobRequest(source: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**呼び出し方 / Call** `inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)`

**戻り値 / Returns** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5606)

## inspectEfficientCommitRequest

![inspectEfficientCommitRequest · function](../figures/typescript/api-inspectEfficientCommitRequest.svg)

Inspect a commit request without applying it.

**用途**　Efficient Commit Request — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientCommitRequest(source: Uint8Array, maxMessageBytes: number): Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**呼び出し方 / Call** `inspectEfficientCommitRequest(source, maxMessageBytes)`

**戻り値 / Returns** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5507)

## inspectEfficientCommitResult

![inspectEfficientCommitResult · function](../figures/typescript/api-inspectEfficientCommitResult.svg)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

**用途**　Efficient Commit Result — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientCommitResult(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientCommitRequest>, expectedResultSha256: string): Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>
~~~

**呼び出し方 / Call** `inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)`

**戻り値 / Returns** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5514)

## inspectEfficientFragmentRequest

![inspectEfficientFragmentRequest · function](../figures/typescript/api-inspectEfficientFragmentRequest.svg)

Inspect selector syntax and bounds without resolving documents or entities.

**用途**　Efficient Fragment Request — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientFragmentRequest(source: Uint8Array, maxMessageBytes: number, maxSelectors: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>
~~~

**呼び出し方 / Call** `inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L548) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5292)

## inspectEfficientFragmentResponse

![inspectEfficientFragmentResponse · function](../figures/typescript/api-inspectEfficientFragmentResponse.svg)

Inspect response coverage and inventory bindings, retaining the original envelope.

**用途**　Efficient Fragment Response — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientFragmentResponse(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>
~~~

**呼び出し方 / Call** `inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L711) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5314)

## inspectEfficientInventoryRequest

![inspectEfficientInventoryRequest · function](../figures/typescript/api-inspectEfficientInventoryRequest.svg)

Inspect a bounded inventory request and keep the original request bytes.

**用途**　Efficient Inventory Request — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientInventoryRequest(source: Uint8Array, maxByteLength: number): EfficientInventoryRequest
~~~

**呼び出し方 / Call** `inspectEfficientInventoryRequest(source, maxByteLength)`

**戻り値 / Returns** `EfficientInventoryRequest`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L68) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

![inspectEfficientInventoryResponse · function](../figures/typescript/api-inspectEfficientInventoryResponse.svg)

Inspect an inventory publication while retaining the complete envelope bytes.

**用途**　Efficient Inventory Response — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientInventoryResponse(source: Uint8Array, maxMessageBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)`

**戻り値 / Returns** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L196) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5285)

## inspectEfficientProposal

![inspectEfficientProposal · function](../figures/typescript/api-inspectEfficientProposal.svg)

Inspect a propose message without staging or applying its proposal.

**用途**　Efficient Proposal — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientProposal(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[] = [], localDocuments?: Readonly<{ before: ReadonlyMap<string, ByteSequence>; after: ReadonlyMap<string, ByteSequence> }>): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**呼び出し方 / Call** `await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L944) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L291)

## inspectEfficientProposalStatus

![inspectEfficientProposalStatus · function](../figures/typescript/api-inspectEfficientProposalStatus.svg)

Inspect one wire status without changing the caller's retained view.

**用途**　Efficient Proposal Status — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientProposalStatus(source: Uint8Array, maxMessageBytes: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...
~~~

**呼び出し方 / Call** `inspectEfficientProposalStatus(source, maxMessageBytes)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5410)

## inspectEfficientTransactionRequest

![inspectEfficientTransactionRequest · function](../figures/typescript/api-inspectEfficientTransactionRequest.svg)

Inspect a read or discard request without changing the transaction store.

**用途**　Efficient Transaction Request — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectEfficientTransactionRequest(source: Uint8Array, maxMessageBytes: number, operation: "statusRequest" | "discard"): Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>
~~~

**呼び出し方 / Call** `inspectEfficientTransactionRequest(source, maxMessageBytes, operation)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5397)

## InventoryMemberAvailability

![InventoryMemberAvailability · type](../figures/typescript/api-InventoryMemberAvailability.svg)

Verify a standalone BoundInventory record and inspect its declared file closure.

~~~typescript
type InventoryMemberAvailability = "missing" | "verified" | "identity-mismatch" | "manifest-view-mismatch"
~~~

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L108)

## makeEfficientBlobChunk

![makeEfficientBlobChunk · function](../figures/typescript/api-makeEfficientBlobChunk.svg)

Author a local blobChunk response from an exact, caller-supplied blob.

**用途**　Efficient Blob Chunk — 指定した要素から交換用の値を組み立てる。

~~~typescript
makeEfficientBlobChunk(request: ReturnType<typeof inspectEfficientBlobRequest>, original: ByteSequence, messageId: string, maxChunkBytes: number, maxMessageBytes: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L523) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

![makeEfficientCommitResult · function](../figures/typescript/api-makeEfficientCommitResult.svg)

Serialize and validate an explicitly supplied outcome; does not apply the request.

**用途**　Efficient Commit Result — 指定した要素から交換用の値を組み立てる。

~~~typescript
makeEfficientCommitResult(request: ReturnType<typeof inspectEfficientCommitRequest>, messageId: string, maxMessageBytes: number, expectedResultSha256: string, receipt: Readonly<{ outcome: "applied" | "not-applied" | "unknown"; resultInventorySha256?: string; diagnostics: readonly Readonly<{ code: string; message: string; path?: string; pointer?: string }>[]; }>): ByteSequence
~~~

**呼び出し方 / Call** `makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5512)

## makeEfficientProposal

![makeEfficientProposal · function](../figures/typescript/api-makeEfficientProposal.svg)

Bind declared write scopes to two complete fixed 5.4 musical snapshots.

**用途**　Efficient Proposal — 指定した要素から交換用の値を組み立てる。

~~~typescript
makeEfficientProposal(baseSource: Uint8Array, resultSource: Uint8Array, intent: Uint8Array, limits: OstfpLimits & { maxProposalBytes: number; maxInventoryBytes: number; maxRecordBytes: number; maxMessageBytes: number; }): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**呼び出し方 / Call** `await makeEfficientProposal(baseSource, resultSource, intent, limits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L900) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L283)

## makeEfficientProposalStatus

![makeEfficientProposalStatus · function](../figures/typescript/api-makeEfficientProposalStatus.svg)

Serialize a retained wire state; host-pending evidence cannot be sent as a ProposalStatus.

**用途**　Efficient Proposal Status — 指定した要素から交換用の値を組み立てる。

~~~typescript
makeEfficientProposalStatus(snapshot: EfficientTransactionSnapshot, messageId: string, maxMessageBytes: number, inReplyTo?: string, diagnosticCode?: string): ByteSequence
~~~

**呼び出し方 / Call** `makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L192) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5373)

## makeFullProjectInventory

![makeFullProjectInventory · function](../figures/typescript/api-makeFullProjectInventory.svg)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

**用途**　Full Project Inventory — 指定した要素から交換用の値を組み立てる。

~~~typescript
makeFullProjectInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**呼び出し方 / Call** `await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**戻り値 / Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L111) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L385)

## makeMusicalSnapshotInventory

![makeMusicalSnapshotInventory · function](../figures/typescript/api-makeMusicalSnapshotInventory.svg)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

**用途**　Musical Snapshot Inventory — 指定した要素から交換用の値を組み立てる。

~~~typescript
makeMusicalSnapshotInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**呼び出し方 / Call** `await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**戻り値 / Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L120) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

![readBlobRange · function](../figures/typescript/api-readBlobRange.svg)

Serve one Efficient Exchange range through the host's authorized resolver.

**用途**　Blob Range — 指定した入力から保存済みの情報を読み取る。

~~~typescript
readBlobRange(source: Uint8Array, messageId: string, resolve: (request: ReturnType<typeof inspectEfficientBlobRequest>) => ByteSequence | null | Promise<ByteSequence | null>, limits: { readonly maxBlobBytes: number; readonly maxChunkBytes: number; readonly maxMessageBytes: number }): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await readBlobRange(source, messageId, resolve, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L503) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5570)

## reconstructEfficientBlobRecipe

![reconstructEfficientBlobRecipe · function](../figures/typescript/api-reconstructEfficientBlobRecipe.svg)

Reconstruct exact output bytes from a standalone BlobRecipe and explicitly supplied immutable sources.

~~~typescript
reconstructEfficientBlobRecipe(source: Uint8Array, maxRecipeBytes: number, maxOutputBytes: number, maxSegments: number, localBlobs: ReadonlyMap<string, ByteSequence>): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L834) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5653)

## resolveEfficientFragment

![resolveEfficientFragment · function](../figures/typescript/api-resolveEfficientFragment.svg)

Build bounded fragment payload bytes from explicitly supplied, identity-checked local documents.

**用途**　Efficient Fragment — 参照先を特定する。

~~~typescript
resolveEfficientFragment(request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>, maxPayloadBytes: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L597) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5305)

## restoreEfficientBlobChunk

![restoreEfficientBlobChunk · function](../figures/typescript/api-restoreEfficientBlobChunk.svg)

Restore a retained chunk by checking its original request and reply again.

~~~typescript
restoreEfficientBlobChunk(requestBytes: Uint8Array, replyBytes: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**呼び出し方 / Call** `await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)`

**戻り値 / Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L422) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5588)

## saveEfficientCheckpoint

![saveEfficientCheckpoint · function](../figures/typescript/api-saveEfficientCheckpoint.svg)

Never resubmits a write after an uncertain transport/storage failure.

~~~typescript
saveEfficientCheckpoint(storage: EfficientCheckpointStorage, namespace: string, expectedRevision: string | undefined, bytes: ByteSequence, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方 / Call** `await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)`

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5674)

## SqliteEfficientCheckpointStorage

![SqliteEfficientCheckpointStorage · class](../figures/typescript/api-SqliteEfficientCheckpointStorage.svg)

~~~typescript
SqliteEfficientCheckpointStorage
~~~

**公開メンバー / Members**

- `constructor(path, maxBytes)`
- `close()`
- `read(namespace)`
- `replace(namespace, expectedRevision, data)`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![SqliteEfficientCheckpointStorage.constructor](../figures/typescript/api-SqliteEfficientCheckpointStorage.constructor.svg)
![SqliteEfficientCheckpointStorage.close](../figures/typescript/api-SqliteEfficientCheckpointStorage.close.svg)
![SqliteEfficientCheckpointStorage.read](../figures/typescript/api-SqliteEfficientCheckpointStorage.read.svg)
![SqliteEfficientCheckpointStorage.replace](../figures/typescript/api-SqliteEfficientCheckpointStorage.replace.svg)

</details>

[宣言 / Source](../../../sdk/typescript/storage/sqlite.mjs#L4) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

![verifyEfficientFragmentValues · function](../figures/typescript/api-verifyEfficientFragmentValues.svg)

Compare each returned value with its exact local document when that document is supplied.

**用途**　Efficient Fragment Values — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyEfficientFragmentValues(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>
~~~

**呼び出し方 / Call** `await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)`

**戻り値 / Returns** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L785) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5318)
