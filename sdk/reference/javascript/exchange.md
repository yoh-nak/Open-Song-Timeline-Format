# JavaScript · Exchange changes and persist transactions

差分を交換してトランザクションを保存する。

[言語別索引 / Index](README.md)

## advanceEfficientProposalStatus

![advanceEfficientProposalStatus · function](../figures/typescript/api-advanceEfficientProposalStatus.svg)

Retain the latest consistent status of the exact same transaction and proposal.

~~~js
advanceEfficientProposalStatus(previous, incoming)
~~~

**戻り値 / Returns** `ReturnType<typeof inspectEfficientProposalStatus>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5413)

## assembleEfficientBlob

![assembleEfficientBlob · function](../figures/typescript/api-assembleEfficientBlob.svg)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~js
await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L430) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5613)

## checkEfficientProposalResources

![checkEfficientProposalResources · function](../figures/typescript/api-checkEfficientProposalResources.svg)

Check local proposal resources and validate exact native members without publishing or staging state.

~~~js
await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L298)

## EfficientCommitHost

![EfficientCommitHost · class](../figures/typescript/api-EfficientCommitHost.svg)

In-memory reference host for one project and one authenticated caller/service scope.

~~~js
EfficientCommitHost
~~~

**公開メンバー / Members**

- `new EfficientCommitHost(initial, maxReceipts)`
- `instance.current()`
- `instance.recover(transactionId, proposalSha256, commitKey)` — A missing receipt has an unknown outcome and does not authorize a retry with a new key.
- `instance.checkpoint(transactions, maxBytes)`
- `EfficientCommitHost.restore(source, maxBytes, maxReceipts, maxTransactions, namespace, active)`
- `instance.commit(transactions, proposal, commitKey, hostCheck)` — The synchronous host check must re-evaluate authority and current dependencies.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientCommitHost.constructor](../figures/typescript/api-EfficientCommitHost.constructor.svg)
![EfficientCommitHost.current](../figures/typescript/api-EfficientCommitHost.current.svg)
![EfficientCommitHost.recover](../figures/typescript/api-EfficientCommitHost.recover.svg)
![EfficientCommitHost.checkpoint](../figures/typescript/api-EfficientCommitHost.checkpoint.svg)
![EfficientCommitHost.restore](../figures/typescript/api-EfficientCommitHost.restore.svg)
![EfficientCommitHost.commit](../figures/typescript/api-EfficientCommitHost.commit.svg)

</details>

[宣言 / Source](../../../sdk/typescript/src/efficient_commit.ts#L46) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## EfficientTransactionStore

![EfficientTransactionStore · class](../figures/typescript/api-EfficientTransactionStore.svg)

Local retention for one authenticated caller/service namespace supplied by the host.

~~~js
EfficientTransactionStore
~~~

**公開メンバー / Members**

- `new EfficientTransactionStore(maxTransactions, namespace)`
- `instance.retain(proposal, preflight)`
- `instance.query(transactionId, proposal)`
- `instance.queryDigest(transactionId, proposalSha256)`
- `instance.refresh(transactionId, preflight)`
- `instance.accept(transactionId, proposal)` — Called by the host only after its own scope, semantic and authority checks.
- `instance.end(transactionId, proposal, phase, reason)`
- `instance.applyAccepted(transactionId, proposal, publish)` — Host boundary: publish a prepared in-memory result while the retained transaction is still ready.
- `instance.snapshots()`
- `instance.checkpoint(maxBytes)` — Export a storage checkpoint for this host-assigned namespace.
- `EfficientTransactionStore.restore(source, maxBytes, maxTransactions, namespace)` — Restore all records or fail without returning a partial store.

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

~~~js
await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L393)

## inspectEfficientBlobChunk

![inspectEfficientBlobChunk · function](../figures/typescript/api-inspectEfficientBlobChunk.svg)

Inspect a response against an already inspected request.

**用途**　Efficient Blob Chunk — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectEfficientBlobChunk(source, maxMessageBytes, request)
~~~

**戻り値 / Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L404) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5609)

## inspectEfficientBlobRequest

![inspectEfficientBlobRequest · function](../figures/typescript/api-inspectEfficientBlobRequest.svg)

Inspect a bounded half-open request without obtaining any bytes.

**用途**　Efficient Blob Request — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)
~~~

**戻り値 / Returns** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5606)

## inspectEfficientCommitRequest

![inspectEfficientCommitRequest · function](../figures/typescript/api-inspectEfficientCommitRequest.svg)

Inspect a commit request without applying it.

**用途**　Efficient Commit Request — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientCommitRequest(source, maxMessageBytes)
~~~

**戻り値 / Returns** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5507)

## inspectEfficientCommitResult

![inspectEfficientCommitResult · function](../figures/typescript/api-inspectEfficientCommitResult.svg)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

**用途**　Efficient Commit Result — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)
~~~

**戻り値 / Returns** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5514)

## inspectEfficientFragmentRequest

![inspectEfficientFragmentRequest · function](../figures/typescript/api-inspectEfficientFragmentRequest.svg)

Inspect selector syntax and bounds without resolving documents or entities.

**用途**　Efficient Fragment Request — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L548) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5292)

## inspectEfficientFragmentResponse

![inspectEfficientFragmentResponse · function](../figures/typescript/api-inspectEfficientFragmentResponse.svg)

Inspect response coverage and inventory bindings, retaining the original envelope.

**用途**　Efficient Fragment Response — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L711) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5314)

## inspectEfficientInventoryRequest

![inspectEfficientInventoryRequest · function](../figures/typescript/api-inspectEfficientInventoryRequest.svg)

Inspect a bounded inventory request and keep the original request bytes.

**用途**　Efficient Inventory Request — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientInventoryRequest(source, maxByteLength)
~~~

**戻り値 / Returns** `EfficientInventoryRequest`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L68) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

![inspectEfficientInventoryResponse · function](../figures/typescript/api-inspectEfficientInventoryResponse.svg)

Inspect an inventory publication while retaining the complete envelope bytes.

**用途**　Efficient Inventory Response — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)
~~~

**戻り値 / Returns** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L196) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5285)

## inspectEfficientProposal

![inspectEfficientProposal · function](../figures/typescript/api-inspectEfficientProposal.svg)

Inspect a propose message without staging or applying its proposal.

**用途**　Efficient Proposal — 保存状態を調べ、対象の情報を取り出す。

~~~js
await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L944) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L291)

## inspectEfficientProposalStatus

![inspectEfficientProposalStatus · function](../figures/typescript/api-inspectEfficientProposalStatus.svg)

Inspect one wire status without changing the caller's retained view.

**用途**　Efficient Proposal Status — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientProposalStatus(source, maxMessageBytes)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5410)

## inspectEfficientTransactionRequest

![inspectEfficientTransactionRequest · function](../figures/typescript/api-inspectEfficientTransactionRequest.svg)

Inspect a read or discard request without changing the transaction store.

**用途**　Efficient Transaction Request — 保存状態を調べ、対象の情報を取り出す。

~~~js
inspectEfficientTransactionRequest(source, maxMessageBytes, operation)
~~~

**戻り値 / Returns** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5397)

## makeEfficientBlobChunk

![makeEfficientBlobChunk · function](../figures/typescript/api-makeEfficientBlobChunk.svg)

Author a local blobChunk response from an exact, caller-supplied blob.

**用途**　Efficient Blob Chunk — 指定した要素から交換用の値を組み立てる。

~~~js
await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L523) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

![makeEfficientCommitResult · function](../figures/typescript/api-makeEfficientCommitResult.svg)

Serialize and validate an explicitly supplied outcome; does not apply the request.

**用途**　Efficient Commit Result — 指定した要素から交換用の値を組み立てる。

~~~js
makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5512)

## makeEfficientProposal

![makeEfficientProposal · function](../figures/typescript/api-makeEfficientProposal.svg)

Bind declared write scopes to two complete fixed 5.4 musical snapshots.

**用途**　Efficient Proposal — 指定した要素から交換用の値を組み立てる。

~~~js
await makeEfficientProposal(baseSource, resultSource, intent, limits)
~~~

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L900) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L283)

## makeEfficientProposalStatus

![makeEfficientProposalStatus · function](../figures/typescript/api-makeEfficientProposalStatus.svg)

Serialize a retained wire state; host-pending evidence cannot be sent as a ProposalStatus.

**用途**　Efficient Proposal Status — 指定した要素から交換用の値を組み立てる。

~~~js
makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)
~~~

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L192) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5373)

## makeFullProjectInventory

![makeFullProjectInventory · function](../figures/typescript/api-makeFullProjectInventory.svg)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

**用途**　Full Project Inventory — 指定した要素から交換用の値を組み立てる。

~~~js
await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L111) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L385)

## makeMusicalSnapshotInventory

![makeMusicalSnapshotInventory · function](../figures/typescript/api-makeMusicalSnapshotInventory.svg)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

**用途**　Musical Snapshot Inventory — 指定した要素から交換用の値を組み立てる。

~~~js
await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L120) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

![readBlobRange · function](../figures/typescript/api-readBlobRange.svg)

Serve one Efficient Exchange range through the host's authorized resolver.

**用途**　Blob Range — 指定した入力から保存済みの情報を読み取る。

~~~js
await readBlobRange(source, messageId, resolve, limits)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L503) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5570)

## reconstructEfficientBlobRecipe

![reconstructEfficientBlobRecipe · function](../figures/typescript/api-reconstructEfficientBlobRecipe.svg)

Reconstruct exact output bytes from a standalone BlobRecipe and explicitly supplied immutable sources.

~~~js
await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L834) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5653)

## resolveEfficientFragment

![resolveEfficientFragment · function](../figures/typescript/api-resolveEfficientFragment.svg)

Build bounded fragment payload bytes from explicitly supplied, identity-checked local documents.

**用途**　Efficient Fragment — 参照先を特定する。

~~~js
await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)
~~~

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L597) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5305)

## restoreEfficientBlobChunk

![restoreEfficientBlobChunk · function](../figures/typescript/api-restoreEfficientBlobChunk.svg)

Restore a retained chunk by checking its original request and reply again.

~~~js
await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)
~~~

**戻り値 / Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L422) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5588)

## saveEfficientCheckpoint

![saveEfficientCheckpoint · function](../figures/typescript/api-saveEfficientCheckpoint.svg)

Never resubmits a write after an uncertain transport/storage failure.

~~~js
await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)
~~~

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5674)

## SqliteEfficientCheckpointStorage

![SqliteEfficientCheckpointStorage · class](../figures/typescript/api-SqliteEfficientCheckpointStorage.svg)

~~~js
SqliteEfficientCheckpointStorage
~~~

**公開メンバー / Members**

- `new SqliteEfficientCheckpointStorage(path, maxBytes)`
- `instance.close()`
- `instance.read(namespace)`
- `instance.replace(namespace, expectedRevision, data)`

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

~~~js
await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)
~~~

**戻り値 / Returns** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L785) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5318)
