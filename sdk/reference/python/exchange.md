# Python · Exchange changes and persist transactions

差分を交換してトランザクションを保存する。

[言語別索引 / Index](README.md)

## advance_efficient_proposal_status

![advance_efficient_proposal_status · function](../figures/python/api-advance_efficient_proposal_status.svg)

Retain the latest consistent status for the same transaction and proposal.

~~~python
advance_efficient_proposal_status(previous: EfficientProposalStatus, incoming: EfficientProposalStatus) -> EfficientProposalStatus
~~~

**呼び出し方 / Call** `advance_efficient_proposal_status(previous, incoming)`

**戻り値 / Returns** `EfficientProposalStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## assemble_efficient_blob

![assemble_efficient_blob · function](../figures/python/api-assemble_efficient_blob.svg)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~python
assemble_efficient_blob(blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...], max_blob_bytes: int, max_chunks: int) -> ByteSequence
~~~

**呼び出し方 / Call** `assemble_efficient_blob(blob, chunks, max_blob_bytes, max_chunks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange.py#L40)

## BoundInventoryInspection

![BoundInventoryInspection · class](../figures/python/api-BoundInventoryInspection.svg)

~~~python
BoundInventoryInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `inventory_bytes: ByteSequence`
- `inventory_identity: ArtifactIdentity`
- `project_id: str`
- `kind: str`
- `members: tuple[InventoryMember, ...]`
- `availability: tuple[InventoryMemberAvailability, ...]`
- `binding_evidence: tuple[InventoryBindingEvidence, ...]`
- `message_id: str | None`
- `in_reply_to: str | None`

**この型を使う操作 / Used by** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) · [inspect_bound_inventory](exchange.md#inspect_bound_inventory) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) · [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129)

## check_efficient_proposal_resources

![check_efficient_proposal_resources · function](../figures/python/api-check_efficient_proposal_resources.svg)

Check exact local resources and native members without publishing or staging state.

~~~python
check_efficient_proposal_resources(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection], local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits) -> EfficientProposalResources
~~~

**呼び出し方 / Call** `check_efficient_proposal_resources(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_blobs, limits)`

**戻り値 / Returns** `EfficientProposalResources`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L297)

## EfficientBlobChunk

![EfficientBlobChunk · class](../figures/python/api-EfficientBlobChunk.svg)

~~~python
EfficientBlobChunk
~~~

**公開メンバー / Members**

- `chunk_sha256: str`
- `chunk: ByteSequence`

**この型を使う操作 / Used by** [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452)

## EfficientBlobRequest

![EfficientBlobRequest · class](../figures/python/api-EfficientBlobRequest.svg)

~~~python
EfficientBlobRequest
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `blob: ArtifactIdentity`
- `offset: int`
- `byte_length: int`

**この型を使う操作 / Used by** [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) · [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) · [read_blob_range](exchange.md#read_blob_range)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442)

## EfficientCheckpointRecord

![EfficientCheckpointRecord · class](../figures/python/api-EfficientCheckpointRecord.svg)

~~~python
EfficientCheckpointRecord
~~~

**公開メンバー / Members**

- `revision: str`
- `bytes: ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10)

## EfficientCheckpointStorage

![EfficientCheckpointStorage · class](../figures/python/api-EfficientCheckpointStorage.svg)

~~~python
EfficientCheckpointStorage
~~~

**公開メンバー / Members**

- `read(self, namespace: str) -> EfficientCheckpointRecord | None`
- `replace(self, namespace: str, expected_revision: str | None, data: ByteSequence) -> EfficientCheckpointWrite` — Atomically compare the revision and durably replace the full checkpoint.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientCheckpointStorage.read](../figures/python/api-EfficientCheckpointStorage.read.svg)
![EfficientCheckpointStorage.replace](../figures/python/api-EfficientCheckpointStorage.replace.svg)

</details>

**この型を使う操作 / Used by** [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) · [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

![EfficientCheckpointWrite · class](../figures/python/api-EfficientCheckpointWrite.svg)

~~~python
EfficientCheckpointWrite
~~~

**公開メンバー / Members**

- `state: Literal['saved', 'conflict', 'unknown']`
- `revision: str | None`
- `reconciled: bool`

**この型を使う操作 / Used by** [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) · [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16)

## EfficientCommitHost

![EfficientCommitHost · class](../figures/python/api-EfficientCommitHost.svg)

In-memory reference host for one project and authenticated caller/service scope.

~~~python
EfficientCommitHost
~~~

**公開メンバー / Members**

- `__init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None`
- `current(self) -> BoundInventoryInspection`
- `recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt` — Absence is unknown and does not authorize a retry with a new key.
- `checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence`
- `@classmethod restore(cls, source: bytes | bytearray, max_bytes: int, max_receipts: int, max_transactions: int, namespace: str, active: BoundInventoryInspection) -> tuple['EfficientCommitHost', EfficientTransactionStore]`
- `commit(self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str, host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool]) -> EfficientCommitReceipt` — The synchronous host check must re-evaluate authority and current dependencies.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientCommitHost.current](../figures/python/api-EfficientCommitHost.current.svg)
![EfficientCommitHost.recover](../figures/python/api-EfficientCommitHost.recover.svg)
![EfficientCommitHost.checkpoint](../figures/python/api-EfficientCommitHost.checkpoint.svg)
![EfficientCommitHost.restore](../figures/python/api-EfficientCommitHost.restore.svg)
![EfficientCommitHost.commit](../figures/python/api-EfficientCommitHost.commit.svg)

</details>

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

![EfficientCommitReceipt · class](../figures/python/api-EfficientCommitReceipt.svg)

~~~python
EfficientCommitReceipt
~~~

**公開メンバー / Members**

- `transaction_id: str`
- `proposal_sha256: str`
- `commit_key: str`
- `outcome: Literal['applied', 'not-applied', 'unknown']`
- `result_inventory_sha256: str | None`
- `diagnostic: CommitDiagnostic | Literal['outcome-unknown'] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18)

## EfficientCommitRequest

![EfficientCommitRequest · class](../figures/python/api-EfficientCommitRequest.svg)

~~~python
EfficientCommitRequest
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `transaction_id: str`
- `proposal_sha256: str`
- `idempotency_key: str`

**この型を使う操作 / Used by** [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) · [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) · [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608)

## EfficientCommitResult

![EfficientCommitResult · class](../figures/python/api-EfficientCommitResult.svg)

~~~python
EfficientCommitResult
~~~

**公開メンバー / Members**

- `outcome: Literal['applied', 'not-applied', 'unknown']`
- `result_inventory_sha256: str | None`
- `diagnostics: tuple[EfficientStatusDiagnostic, ...]`

**この型を使う操作 / Used by** [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618)

## EfficientFragmentRequest

![EfficientFragmentRequest · class](../figures/python/api-EfficientFragmentRequest.svg)

~~~python
EfficientFragmentRequest
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `inventory: ArtifactIdentity`
- `max_bytes: int`
- `include_declared_dependencies: bool`
- `selectors: tuple[FragmentSelector, ...]`

**この型を使う操作 / Used by** [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633)

## EfficientFragmentResponse

![EfficientFragmentResponse · class](../figures/python/api-EfficientFragmentResponse.svg)

~~~python
EfficientFragmentResponse
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `entry_count: int`
- `omission_count: int`
- `selection_complete: bool`
- `reported_dependency_closure: str`

**この型を使う操作 / Used by** [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803)

## EfficientInventoryRequest

![EfficientInventoryRequest · class](../figures/python/api-EfficientInventoryRequest.svg)

~~~python
EfficientInventoryRequest
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `project_id: str`
- `inventory_sha256: str | None`
- `limits: Mapping[str, int]`

**この型を使う操作 / Used by** [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31)

## EfficientProposalInspection

![EfficientProposalInspection · class](../figures/python/api-EfficientProposalInspection.svg)

~~~python
EfficientProposalInspection
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `transaction_id: str`
- `idempotency_key: str`
- `proposal_id: str`
- `proposal_bytes: ByteSequence`
- `proposal_identity: ArtifactIdentity`
- `base_inventory_present: bool`
- `result_inventory_present: bool`
- `recipe_outputs_checked: bool`
- `member_changes_checked: bool`
- `document_scopes: tuple[tuple[str, str], ...]`
- `base_inventory: BoundInventoryInspection | None`
- `result_inventory: BoundInventoryInspection | None`

**この型を使う操作 / Used by** [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) · [make_efficient_proposal](exchange.md#make_efficient_proposal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034)

## EfficientProposalResources

![EfficientProposalResources · class](../figures/python/api-EfficientProposalResources.svg)

~~~python
EfficientProposalResources
~~~

**公開メンバー / Members**

- `proposal_identity: ArtifactIdentity`
- `state: Literal['waiting-resources', 'local-checks-passed']`
- `missing_blobs: tuple[ArtifactIdentity, ...]`
- `document_scopes: tuple[tuple[str, str], ...]`

**この型を使う操作 / Used by** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399)

## EfficientProposalStatus

![EfficientProposalStatus · class](../figures/python/api-EfficientProposalStatus.svg)

~~~python
EfficientProposalStatus
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `message_id: str`
- `in_reply_to: str | None`
- `transaction_id: str`
- `proposal_sha256: str`
- `sequence: int`
- `state: str`
- `missing_blobs: tuple[ArtifactIdentity, ...]`
- `diagnostics: tuple[EfficientStatusDiagnostic, ...]`

**この型を使う操作 / Used by** [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) · [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532)

## EfficientStatusDiagnostic

![EfficientStatusDiagnostic · class](../figures/python/api-EfficientStatusDiagnostic.svg)

~~~python
EfficientStatusDiagnostic
~~~

**公開メンバー / Members**

- `code: str`
- `message: str`
- `path: str | None`
- `pointer: str | None`

**この型を使う操作 / Used by** [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524)

## EfficientTransactionRequest

![EfficientTransactionRequest · class](../figures/python/api-EfficientTransactionRequest.svg)

~~~python
EfficientTransactionRequest
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `operation: Literal['statusRequest', 'discard']`
- `message_id: str`
- `in_reply_to: str | None`
- `transaction_id: str`
- `proposal_sha256: str`

**この型を使う操作 / Used by** [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493)

## EfficientTransactionSnapshot

![EfficientTransactionSnapshot · class](../figures/python/api-EfficientTransactionSnapshot.svg)

~~~python
EfficientTransactionSnapshot
~~~

**公開メンバー / Members**

- `transaction_id: str`
- `proposal: ArtifactIdentity`
- `sequence: int`
- `phase: Phase`
- `missing_blobs: tuple[ArtifactIdentity, ...]`
- `reason: str | None`

**この型を使う操作 / Used by** [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18)

## EfficientTransactionStore

![EfficientTransactionStore · class](../figures/python/api-EfficientTransactionStore.svg)

In-memory retention for one authenticated caller/service namespace.

~~~python
EfficientTransactionStore
~~~

**公開メンバー / Members**

- `__init__(self, max_transactions: int, namespace: str | None=None) -> None`
- `retain(self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot`
- `query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot`
- `query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot`
- `refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot`
- `accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` — Host-only transition after independent scope, semantic and authority checks.
- `end(self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str) -> EfficientTransactionSnapshot`
- `apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool` — Host boundary for synchronous in-memory publication of an accepted result.
- `snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]`
- `checkpoint(self, max_bytes: int) -> ByteSequence` — Export a storage checkpoint for this host-assigned namespace.
- `@classmethod restore(cls, source: bytes | bytearray, max_bytes: int, max_transactions: int, namespace: str) -> 'EfficientTransactionStore'` — Restore all records or fail without returning a partial store.

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![EfficientTransactionStore.retain](../figures/python/api-EfficientTransactionStore.retain.svg)
![EfficientTransactionStore.query](../figures/python/api-EfficientTransactionStore.query.svg)
![EfficientTransactionStore.query_digest](../figures/python/api-EfficientTransactionStore.query_digest.svg)
![EfficientTransactionStore.refresh](../figures/python/api-EfficientTransactionStore.refresh.svg)
![EfficientTransactionStore.accept](../figures/python/api-EfficientTransactionStore.accept.svg)
![EfficientTransactionStore.end](../figures/python/api-EfficientTransactionStore.end.svg)
![EfficientTransactionStore.apply_accepted](../figures/python/api-EfficientTransactionStore.apply_accepted.svg)
![EfficientTransactionStore.snapshots](../figures/python/api-EfficientTransactionStore.snapshots.svg)
![EfficientTransactionStore.checkpoint](../figures/python/api-EfficientTransactionStore.checkpoint.svg)
![EfficientTransactionStore.restore](../figures/python/api-EfficientTransactionStore.restore.svg)

</details>

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## FragmentSelector

![FragmentSelector · class](../figures/python/api-FragmentSelector.svg)

~~~python
FragmentSelector
~~~

**公開メンバー / Members**

- `id: str`
- `document_path: str`
- `pointer: str`
- `purpose: str`
- `entity: Mapping[str, str] | None`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624)

## FullProjectInventory

![FullProjectInventory · class](../figures/python/api-FullProjectInventory.svg)

A full-project transfer with its original package.

~~~python
FullProjectInventory
~~~

**この型を使う操作 / Used by** [make_full_project_inventory](exchange.md#make_full_project_inventory)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168)

## inspect_bound_inventory

![inspect_bound_inventory · function](../figures/python/api-inspect_bound_inventory.svg)

Verify a BoundInventory record and inspect its declared file closure.

**用途**　bound inventory — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_bound_inventory(source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**呼び出し方 / Call** `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes, local_members)`

**戻り値 / Returns** `BoundInventoryInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3551)

## inspect_efficient_blob_chunk

![inspect_efficient_blob_chunk · function](../figures/python/api-inspect_efficient_blob_chunk.svg)

Inspect a response against an already inspected request.

**用途**　efficient blob chunk — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_blob_chunk(source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest) -> EfficientBlobChunk
~~~

**呼び出し方 / Call** `inspect_efficient_blob_chunk(source, max_message_bytes, request)`

**戻り値 / Returns** `EfficientBlobChunk`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3699)

## inspect_efficient_blob_request

![inspect_efficient_blob_request · function](../figures/python/api-inspect_efficient_blob_request.svg)

Inspect a bounded half-open request without obtaining any bytes.

**用途**　efficient blob request — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_blob_request(source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobRequest
~~~

**呼び出し方 / Call** `inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)`

**戻り値 / Returns** `EfficientBlobRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3695)

## inspect_efficient_commit_request

![inspect_efficient_commit_request · function](../figures/python/api-inspect_efficient_commit_request.svg)

Inspect a commit request without applying it.

**用途**　efficient commit request — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest
~~~

**呼び出し方 / Call** `inspect_efficient_commit_request(source, max_message_bytes)`

**戻り値 / Returns** `EfficientCommitRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_commit_result

![inspect_efficient_commit_result · function](../figures/python/api-inspect_efficient_commit_result.svg)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

**用途**　efficient commit result — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_commit_result(source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str) -> EfficientCommitResult
~~~

**呼び出し方 / Call** `inspect_efficient_commit_result(source, max_message_bytes, request, expected_result_sha256)`

**戻り値 / Returns** `EfficientCommitResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## inspect_efficient_fragment_request

![inspect_efficient_fragment_request · function](../figures/python/api-inspect_efficient_fragment_request.svg)

Inspect selector syntax and bounds without resolving documents or entities.

**用途**　efficient fragment request — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_fragment_request(source: bytes | bytearray, max_message_bytes: int, max_selectors: int) -> EfficientFragmentRequest
~~~

**呼び出し方 / Call** `inspect_efficient_fragment_request(source, max_message_bytes, max_selectors)`

**戻り値 / Returns** `EfficientFragmentRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3439)

## inspect_efficient_fragment_response

![inspect_efficient_fragment_response · function](../figures/python/api-inspect_efficient_fragment_response.svg)

Inspect response coverage and inventory bindings, retaining the original envelope.

**用途**　efficient fragment response — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_fragment_response(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection) -> EfficientFragmentResponse
~~~

**呼び出し方 / Call** `inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)`

**戻り値 / Returns** `EfficientFragmentResponse`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3457)

## inspect_efficient_inventory_request

![inspect_efficient_inventory_request · function](../figures/python/api-inspect_efficient_inventory_request.svg)

Inspect a bounded inventory request and preserve its exact input bytes.

**用途**　efficient inventory request — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_inventory_request(source: bytes | bytearray, max_byte_length: int) -> EfficientInventoryRequest
~~~

**呼び出し方 / Call** `inspect_efficient_inventory_request(source, max_byte_length)`

**戻り値 / Returns** `EfficientInventoryRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_inventory_response

![inspect_efficient_inventory_response · function](../figures/python/api-inspect_efficient_inventory_response.svg)

Inspect an inventory publication and keep the complete envelope bytes.

**用途**　efficient inventory response — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_inventory_response(source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**呼び出し方 / Call** `inspect_efficient_inventory_response(source, max_message_bytes, max_inventory_bytes, local_members)`

**戻り値 / Returns** `BoundInventoryInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3432)

## inspect_efficient_proposal

![inspect_efficient_proposal · function](../figures/python/api-inspect_efficient_proposal.svg)

Inspect a propose message without staging or applying its proposal.

**用途**　efficient proposal — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_proposal(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection]=(), local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None=None) -> EfficientProposalInspection
~~~

**呼び出し方 / Call** `inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_documents)`

**戻り値 / Returns** `EfficientProposalInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L292)

## inspect_efficient_proposal_status

![inspect_efficient_proposal_status · function](../figures/python/api-inspect_efficient_proposal_status.svg)

Inspect a wire status without changing the caller's retained view.

**用途**　efficient proposal status — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus
~~~

**呼び出し方 / Call** `inspect_efficient_proposal_status(source, max_message_bytes)`

**戻り値 / Returns** `EfficientProposalStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_transaction_request

![inspect_efficient_transaction_request · function](../figures/python/api-inspect_efficient_transaction_request.svg)

Inspect a read or discard request without changing the transaction store.

**用途**　efficient transaction request — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_efficient_transaction_request(source: bytes | bytearray, max_message_bytes: int, operation: Literal['statusRequest', 'discard']) -> EfficientTransactionRequest
~~~

**呼び出し方 / Call** `inspect_efficient_transaction_request(source, max_message_bytes, operation)`

**戻り値 / Returns** `EfficientTransactionRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## InventoryBindingEvidence

![InventoryBindingEvidence · class](../figures/python/api-InventoryBindingEvidence.svg)

~~~python
InventoryBindingEvidence
~~~

**公開メンバー / Members**

- `document_path: str`
- `resource_kind: str`
- `resource_id: str`
- `asset_id: str`
- `status: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120)

## InventoryMember

![InventoryMember · class](../figures/python/api-InventoryMember.svg)

~~~python
InventoryMember
~~~

**公開メンバー / Members**

- `path: str`
- `sha256: str`
- `byte_length: int`
- `media_type: str`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103)

## InventoryMemberAvailability

![InventoryMemberAvailability · class](../figures/python/api-InventoryMemberAvailability.svg)

Verify a standalone BoundInventory record and inspect its declared file closure.

~~~python
InventoryMemberAvailability
~~~

**公開メンバー / Members**

- `path: str`
- `status: InventoryMemberStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114)

## make_efficient_blob_chunk

![make_efficient_blob_chunk · function](../figures/python/api-make_efficient_blob_chunk.svg)

Author a local blobChunk response from an exact, caller-supplied blob.

**用途**　efficient blob chunk — 指定した要素から交換用の値を組み立てる。

~~~python
make_efficient_blob_chunk(request: EfficientBlobRequest, original: ByteSequence, message_id: str, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## make_efficient_commit_result

![make_efficient_commit_result · function](../figures/python/api-make_efficient_commit_result.svg)

Serialize and validate an explicitly supplied outcome without applying the request.

**用途**　efficient commit result — 指定した要素から交換用の値を組み立てる。

~~~python
make_efficient_commit_result(request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str, outcome: Literal['applied', 'not-applied', 'unknown'], diagnostics: tuple[EfficientStatusDiagnostic, ...]=(), result_inventory_sha256: str | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `make_efficient_commit_result(request, message_id, max_message_bytes, expected_result_sha256, outcome, diagnostics, result_inventory_sha256)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## make_efficient_proposal

![make_efficient_proposal · function](../figures/python/api-make_efficient_proposal.svg)

Bind explicit write scopes to two closed 5.4 snapshots and author a propose message.

**用途**　efficient proposal — 指定した要素から交換用の値を組み立てる。

~~~python
make_efficient_proposal(base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *, max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int) -> EfficientProposalInspection
~~~

**呼び出し方 / Call** `make_efficient_proposal(base_source, result_source, intent, limits, max_proposal_bytes=max_proposal_bytes, max_inventory_bytes=max_inventory_bytes, max_record_bytes=max_record_bytes, max_message_bytes=max_message_bytes)`

**戻り値 / Returns** `EfficientProposalInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L284)

## make_efficient_proposal_status

![make_efficient_proposal_status · function](../figures/python/api-make_efficient_proposal_status.svg)

Serialize a wire state, excluding local host-pending evidence.

**用途**　efficient proposal status — 指定した要素から交換用の値を組み立てる。

~~~python
make_efficient_proposal_status(snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int, in_reply_to: str | None=None, diagnostic_code: str | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `make_efficient_proposal_status(snapshot, message_id, max_message_bytes, in_reply_to, diagnostic_code)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## make_full_project_inventory

![make_full_project_inventory · function](../figures/python/api-make_full_project_inventory.svg)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

**用途**　full project inventory — 指定した要素から交換用の値を組み立てる。

~~~python
make_full_project_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> FullProjectInventory
~~~

**呼び出し方 / Call** `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**戻り値 / Returns** `FullProjectInventory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3538)

## make_musical_snapshot_inventory

![make_musical_snapshot_inventory · function](../figures/python/api-make_musical_snapshot_inventory.svg)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

**用途**　musical snapshot inventory — 指定した要素から交換用の値を組み立てる。

~~~python
make_musical_snapshot_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> ProjectTransferInventory
~~~

**呼び出し方 / Call** `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**戻り値 / Returns** `ProjectTransferInventory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3489)

## ProjectTransferInventory

![ProjectTransferInventory · class](../figures/python/api-ProjectTransferInventory.svg)

~~~python
ProjectTransferInventory
~~~

**公開メンバー / Members**

- `project: OstfpInspection`
- `inventory: BoundInventoryInspection`

**この型を使う操作 / Used by** [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162)

## read_blob_range

![read_blob_range · function](../figures/python/api-read_blob_range.svg)

Serve one Efficient Exchange range through the host's authorized resolver.

**用途**　blob range — 指定した入力から保存済みの情報を読み取る。

~~~python
read_blob_range(source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None], *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `read_blob_range(source, message_id, resolve, max_blob_bytes=max_blob_bytes, max_chunk_bytes=max_chunk_bytes, max_message_bytes=max_message_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange.py#L37)

## reconstruct_efficient_blob_recipe

![reconstruct_efficient_blob_recipe · function](../figures/python/api-reconstruct_efficient_blob_recipe.svg)

Reconstruct exact output bytes from a recipe and explicitly supplied immutable sources.

~~~python
reconstruct_efficient_blob_recipe(source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int, local_blobs: Mapping[str, ByteSequence]) -> ByteSequence
~~~

**呼び出し方 / Call** `reconstruct_efficient_blob_recipe(source, max_recipe_bytes, max_output_bytes, max_segments, local_blobs)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3742)

## resolve_efficient_fragment

![resolve_efficient_fragment · function](../figures/python/api-resolve_efficient_fragment.svg)

Build bounded fragment payload bytes from supplied, identity-checked local documents.

**用途**　efficient fragment — 参照先を特定する。

~~~python
resolve_efficient_fragment(request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence], max_payload_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `resolve_efficient_fragment(request, inventory, local_documents, max_payload_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3448)

## restore_efficient_blob_chunk

![restore_efficient_blob_chunk · function](../figures/python/api-restore_efficient_blob_chunk.svg)

Restore a retained chunk by checking its original request and reply again.

~~~python
restore_efficient_blob_chunk(request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobChunk
~~~

**呼び出し方 / Call** `restore_efficient_blob_chunk(request_bytes, reply_bytes, max_message_bytes, max_chunk_bytes)`

**戻り値 / Returns** `EfficientBlobChunk`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange.py#L39)

## save_efficient_checkpoint

![save_efficient_checkpoint · function](../figures/python/api-save_efficient_checkpoint.svg)

Never resubmit a write after an uncertain storage failure.

~~~python
save_efficient_checkpoint(storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None, data: ByteSequence, max_bytes: int) -> EfficientCheckpointWrite
~~~

**呼び出し方 / Call** `save_efficient_checkpoint(storage, namespace, expected_revision, data, max_bytes)`

**戻り値 / Returns** `EfficientCheckpointWrite`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## SqliteEfficientCheckpointStorage

![SqliteEfficientCheckpointStorage · class](../figures/python/api-SqliteEfficientCheckpointStorage.svg)

~~~python
SqliteEfficientCheckpointStorage
~~~

**公開メンバー / Members**

- `__init__(self, path: str | Path, max_bytes: int) -> None`
- `close(self) -> None`
- `read(self, namespace: str) -> EfficientCheckpointRecord | None`
- `replace(self, namespace: str, expected_revision: str | None, data: ByteSequence) -> EfficientCheckpointWrite`

<details><summary>メソッドの入出力を見る / Method diagrams</summary>

![SqliteEfficientCheckpointStorage.close](../figures/python/api-SqliteEfficientCheckpointStorage.close.svg)
![SqliteEfficientCheckpointStorage.read](../figures/python/api-SqliteEfficientCheckpointStorage.read.svg)
![SqliteEfficientCheckpointStorage.replace](../figures/python/api-SqliteEfficientCheckpointStorage.replace.svg)

</details>

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L11) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## verify_efficient_fragment_values

![verify_efficient_fragment_values · function](../figures/python/api-verify_efficient_fragment_values.svg)

Return response inspection and per-entry evidence against supplied pinned documents.

**用途**　efficient fragment values — 参照・識別情報・条件の一致を確認する。

~~~python
verify_efficient_fragment_values(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence]) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]
~~~

**呼び出し方 / Call** `verify_efficient_fragment_values(source, max_message_bytes, request, inventory, local_documents)`

**戻り値 / Returns** `tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)
