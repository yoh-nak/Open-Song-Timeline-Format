# Python · Exchange changes and persist transactions

[![English](../../../../../images/nav/lang-en.svg)](exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/exchange.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/exchange.md)



Exchange changes and persist transactions

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [advance_efficient_proposal_status](#advance_efficient_proposal_status) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [assemble_efficient_blob](#assemble_efficient_blob) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [BoundInventoryInspection](#boundinventoryinspection) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [check_efficient_proposal_resources](#check_efficient_proposal_resources) | Check that the assets required to accept a change are available. | Match the required resources and identify what still needs to be obtained. |
| [EfficientBlobChunk](#efficientblobchunk) | Inspect chunks of a transferred asset. | Read each chunk's identity and position in the target asset. |
| [EfficientBlobRequest](#efficientblobrequest) | Read the byte range a peer needs from a large asset. | Use the Blob request to determine which bytes to send. |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [EfficientCommitHost](#efficientcommithost) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [EfficientCommitReceipt](#efficientcommitreceipt) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [EfficientCommitRequest](#efficientcommitrequest) | Inspect an incoming commit request in the host. | Read the requested target and conditions before comparing them with current state. |
| [EfficientCommitResult](#efficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [EfficientFragmentRequest](#efficientfragmentrequest) | Return only the portion of a score requested by a peer. | Identify the request target and fragment-selection conditions. |
| [EfficientFragmentResponse](#efficientfragmentresponse) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |
| [EfficientInventoryRequest](#efficientinventoryrequest) | Read a collaborator's inventory request. | Inspect what was requested to prepare the response. |
| [EfficientProposalInspection](#efficientproposalinspection) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [EfficientProposalResources](#efficientproposalresources) | Check that the assets required to accept a change are available. | Match the required resources and identify what still needs to be obtained. |
| [EfficientProposalStatus](#efficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [EfficientStatusDiagnostic](#efficientstatusdiagnostic) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [EfficientTransactionRequest](#efficienttransactionrequest) | Query the state of an earlier edit transaction. | Return the specified transaction's state using the request and its state snapshot. |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | Query the state of an earlier edit transaction. | Return the specified transaction's state using the request and its state snapshot. |
| [EfficientTransactionStore](#efficienttransactionstore) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [FragmentSelector](#fragmentselector) | Return only the portion of a score requested by a peer. | Identify the request target and fragment-selection conditions. |
| [FullProjectInventory](#fullprojectinventory) | List the files required to hand over a project. | Build a whole-package inventory and compare it with what the recipient already has. |
| [inspect_bound_inventory](#inspect_bound_inventory) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [inspect_efficient_blob_chunk](#inspect_efficient_blob_chunk) | Inspect chunks of a transferred asset. | Read each chunk's identity and position in the target asset. |
| [inspect_efficient_blob_request](#inspect_efficient_blob_request) | Read the byte range a peer needs from a large asset. | Use the Blob request to determine which bytes to send. |
| [inspect_efficient_commit_request](#inspect_efficient_commit_request) | Inspect an incoming commit request in the host. | Read the requested target and conditions before comparing them with current state. |
| [inspect_efficient_commit_result](#inspect_efficient_commit_result) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [inspect_efficient_fragment_request](#inspect_efficient_fragment_request) | Return only the portion of a score requested by a peer. | Identify the request target and fragment-selection conditions. |
| [inspect_efficient_fragment_response](#inspect_efficient_fragment_response) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |
| [inspect_efficient_inventory_request](#inspect_efficient_inventory_request) | Read a collaborator's inventory request. | Inspect what was requested to prepare the response. |
| [inspect_efficient_inventory_response](#inspect_efficient_inventory_response) | Inspect what a received project inventory covers. | Read the declared transfer targets before fetching assets. |
| [inspect_efficient_proposal](#inspect_efficient_proposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [inspect_efficient_proposal_status](#inspect_efficient_proposal_status) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [inspect_efficient_transaction_request](#inspect_efficient_transaction_request) | Query the state of an earlier edit transaction. | Return the specified transaction's state using the request and its state snapshot. |
| [InventoryBindingEvidence](#inventorybindingevidence) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [InventoryMember](#inventorymember) | Decide which assets to acquire for a transfer. | Check member identities and availability to select the missing items. |
| [InventoryMemberAvailability](#inventorymemberavailability) | Decide which assets to acquire for a transfer. | Check member identities and availability to select the missing items. |
| [make_efficient_blob_chunk](#make_efficient_blob_chunk) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [make_efficient_commit_result](#make_efficient_commit_result) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [make_efficient_proposal](#make_efficient_proposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [make_efficient_proposal_status](#make_efficient_proposal_status) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [make_full_project_inventory](#make_full_project_inventory) | List the files required to hand over a project. | Build a whole-package inventory and compare it with what the recipient already has. |
| [make_musical_snapshot_inventory](#make_musical_snapshot_inventory) | Share the contents of a musical snapshot for generation or collaboration. | Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes. |
| [ProjectTransferInventory](#projecttransferinventory) | Share the contents of a musical snapshot for generation or collaboration. | Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes. |
| [read_blob_range](#read_blob_range) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [reconstruct_efficient_blob_recipe](#reconstruct_efficient_blob_recipe) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [resolve_efficient_fragment](#resolve_efficient_fragment) | Locate the local data requested in a fragment request. | Resolve the selector to prepare the response. |
| [restore_efficient_blob_chunk](#restore_efficient_blob_chunk) | Use a transferred chunk's payload as bytes. | Extract data from the received fragment for reconstruction. |
| [save_efficient_checkpoint](#save_efficient_checkpoint) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [verify_efficient_fragment_values](#verify_efficient_fragment_values) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |

## advance_efficient_proposal_status

[JA](../../../../ja/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#advance_efficient_proposal_status)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Retain the latest consistent status for the same transaction and proposal.

~~~python
advance_efficient_proposal_status(previous: EfficientProposalStatus, incoming: EfficientProposalStatus) -> EfficientProposalStatus
~~~

**Call** `advance_efficient_proposal_status(previous, incoming)`

**Returns** `EfficientProposalStatus`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## assemble_efficient_blob

[JA](../../../../ja/sdk/reference/python/exchange.md#assemble_efficient_blob) · [ES](../../../../es/sdk/reference/python/exchange.md#assemble_efficient_blob) · [ZH](../../../../zh/sdk/reference/python/exchange.md#assemble_efficient_blob)

**When to use**　Reconstruct an asset received in fragments.

**What you get**　Recover verified asset bytes from the fragments or their reconstruction recipe.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~python
assemble_efficient_blob(blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...], max_blob_bytes: int, max_chunks: int) -> ByteSequence
~~~

**Call** `assemble_efficient_blob(blob, chunks, max_blob_bytes, max_chunks)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/workshop/exchange-pair.py#L25)

## BoundInventoryInspection

[JA](../../../../ja/sdk/reference/python/exchange.md#boundinventoryinspection) · [ES](../../../../es/sdk/reference/python/exchange.md#boundinventoryinspection) · [ZH](../../../../zh/sdk/reference/python/exchange.md#boundinventoryinspection)

**When to use**　Check the received inventory against local files.

**What you get**　Find the verified scope by comparing the inventory with the supplied materials.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
BoundInventoryInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `inventory_bytes: ByteSequence` | — |
| `inventory_identity: ArtifactIdentity` | — |
| `project_id: str` | — |
| `kind: str` | — |
| `members: tuple[InventoryMember, ...]` | — |
| `availability: tuple[InventoryMemberAvailability, ...]` | — |
| `binding_evidence: tuple[InventoryBindingEvidence, ...]` | — |
| `message_id: str \| None` | — |
| `in_reply_to: str \| None` | — |

**Used by** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) · [inspect_bound_inventory](exchange.md#inspect_bound_inventory) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) · [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129)

## check_efficient_proposal_resources

[JA](../../../../ja/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [ES](../../../../es/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [ZH](../../../../zh/sdk/reference/python/exchange.md#check_efficient_proposal_resources)

**When to use**　Check that the assets required to accept a change are available.

**What you get**　Match the required resources and identify what still needs to be obtained.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Check exact local resources and native members without publishing or staging state.

~~~python
check_efficient_proposal_resources(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection], local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits) -> EfficientProposalResources
~~~

**Call** `check_efficient_proposal_resources(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_blobs, limits)`

**Returns** `EfficientProposalResources`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L368)

## EfficientBlobChunk

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientblobchunk) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientblobchunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientblobchunk)

**When to use**　Inspect chunks of a transferred asset.

**What you get**　Read each chunk's identity and position in the target asset.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientBlobChunk
~~~

**Public members**

| Declaration | Description |
|---|---|
| `chunk_sha256: str` | — |
| `chunk: ByteSequence` | — |

**Used by** [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452)

## EfficientBlobRequest

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientblobrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientblobrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientblobrequest)

**When to use**　Read the byte range a peer needs from a large asset.

**What you get**　Use the Blob request to determine which bytes to send.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientBlobRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `blob: ArtifactIdentity` | — |
| `offset: int` | — |
| `byte_length: int` | — |

**Used by** [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) · [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) · [read_blob_range](exchange.md#read_blob_range)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442)

## EfficientCheckpointRecord

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointrecord)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientCheckpointRecord
~~~

**Public members**

| Declaration | Description |
|---|---|
| `revision: str` | — |
| `bytes: ByteSequence` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10)

## EfficientCheckpointStorage

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointstorage)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientCheckpointStorage
~~~

**Public members**

| Declaration | Description |
|---|---|
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | Download the checkpoint stored in the specified name space. |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence) -> EfficientCheckpointWrite` | Following the current revision, the checkpoint will be completely changed. Atomically compare the revision and durably replace the full checkpoint. |

**Used by** [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) · [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointwrite)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientCheckpointWrite
~~~

**Public members**

| Declaration | Description |
|---|---|
| `state: Literal['saved', 'conflict', 'unknown']` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |

**Used by** [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) · [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16)

## EfficientCommitHost

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommithost) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommithost)

**When to use**　Manage progress and commits for multiple edit requests in a host.

**What you get**　Retain transactions and commit results to handle retried requests.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

In-memory reference host for one project and authenticated caller/service scope.

~~~python
EfficientCommitHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None` | — |
| `current(self) -> BoundInventoryInspection` | The criteria for determining the difference is to obtain the host's current catalogue. |
| `recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt` | Check the record of receipt of previous confirmation requests and verify the status if the reply was not received. Absence is unknown and does not authorize a retry with a new key. |
| `checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence` | Remove the current record as a checkpoint and save it for reopen. |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_receipts: int, max_transactions: int, namespace: str, active: BoundInventoryInspection) -> tuple['EfficientCommitHost', EfficientTransactionStore]` | Read the saved checkpoint in the specified name space and start track again. |
| `commit(self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str, host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool]) -> EfficientCommitReceipt` | Confirm the prepared editing in accordance with the current state and obtain the results. The synchronous host check must re-evaluate authority and current dependencies. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitreceipt) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitreceipt) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitreceipt)

**When to use**　Return the outcome of an edit commit request.

**What you get**　Create or read a response carrying the commit result and its receipt.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientCommitReceipt
~~~

**Public members**

| Declaration | Description |
|---|---|
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `commit_key: str` | — |
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostic: CommitDiagnostic \| Literal['outcome-unknown'] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18)

## EfficientCommitRequest

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitrequest)

**When to use**　Inspect an incoming commit request in the host.

**What you get**　Read the requested target and conditions before comparing them with current state.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientCommitRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `idempotency_key: str` | — |

**Used by** [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) · [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) · [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608)

## EfficientCommitResult

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitresult) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitresult) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitresult)

**When to use**　Return the outcome of an edit commit request.

**What you get**　Create or read a response carrying the commit result and its receipt.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientCommitResult
~~~

**Public members**

| Declaration | Description |
|---|---|
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**Used by** [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618)

## EfficientFragmentRequest

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientfragmentrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientfragmentrequest)

**When to use**　Return only the portion of a score requested by a peer.

**What you get**　Identify the request target and fragment-selection conditions.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientFragmentRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `inventory: ArtifactIdentity` | — |
| `max_bytes: int` | — |
| `include_declared_dependencies: bool` | — |
| `selectors: tuple[FragmentSelector, ...]` | — |

**Used by** [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633)

## EfficientFragmentResponse

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientfragmentresponse) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientfragmentresponse)

**When to use**　Check a fragment response before using its contents.

**What you get**　Read the fragment response and pass the comparison source to the validator to check values.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientFragmentResponse
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `entry_count: int` | — |
| `omission_count: int` | — |
| `selection_complete: bool` | — |
| `reported_dependency_closure: str` | — |

**Used by** [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803)

## EfficientInventoryRequest

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientinventoryrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientinventoryrequest)

**When to use**　Read a collaborator's inventory request.

**What you get**　Inspect what was requested to prepare the response.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientInventoryRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `project_id: str` | — |
| `inventory_sha256: str \| None` | — |
| `limits: Mapping[str, int]` | — |

**Used by** [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31)

## EfficientProposalInspection

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalinspection) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalinspection) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalinspection)

**When to use**　Exchange proposed song edits with a collaborator.

**What you get**　Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientProposalInspection
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `idempotency_key: str` | — |
| `proposal_id: str` | — |
| `proposal_bytes: ByteSequence` | — |
| `proposal_identity: ArtifactIdentity` | — |
| `base_inventory_present: bool` | — |
| `result_inventory_present: bool` | — |
| `recipe_outputs_checked: bool` | — |
| `member_changes_checked: bool` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |
| `base_inventory: BoundInventoryInspection \| None` | — |
| `result_inventory: BoundInventoryInspection \| None` | — |

**Used by** [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) · [make_efficient_proposal](exchange.md#make_efficient_proposal)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034)

## EfficientProposalResources

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalresources) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalresources) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalresources)

**When to use**　Check that the assets required to accept a change are available.

**What you get**　Match the required resources and identify what still needs to be obtained.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientProposalResources
~~~

**Public members**

| Declaration | Description |
|---|---|
| `proposal_identity: ArtifactIdentity` | — |
| `state: Literal['waiting-resources', 'local-checks-passed']` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |

**Used by** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399)

## EfficientProposalStatus

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalstatus) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalstatus) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalstatus)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientProposalStatus
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `sequence: int` | — |
| `state: str` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**Used by** [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) · [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532)

## EfficientStatusDiagnostic

[JA](../../../../ja/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientstatusdiagnostic)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientStatusDiagnostic
~~~

**Public members**

| Declaration | Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `path: str \| None` | — |
| `pointer: str \| None` | — |

**Used by** [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524)

## EfficientTransactionRequest

[JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionrequest)

**When to use**　Query the state of an earlier edit transaction.

**What you get**　Return the specified transaction's state using the request and its state snapshot.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientTransactionRequest
~~~

**Public members**

| Declaration | Description |
|---|---|
| `original: ByteSequence` | — |
| `operation: Literal['statusRequest', 'discard']` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |

**Used by** [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493)

## EfficientTransactionSnapshot

[JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionsnapshot)

**When to use**　Query the state of an earlier edit transaction.

**What you get**　Return the specified transaction's state using the request and its state snapshot.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
EfficientTransactionSnapshot
~~~

**Public members**

| Declaration | Description |
|---|---|
| `transaction_id: str` | — |
| `proposal: ArtifactIdentity` | — |
| `sequence: int` | — |
| `phase: Phase` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `reason: str \| None` | — |

**Used by** [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18)

## EfficientTransactionStore

[JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionstore) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionstore)

**When to use**　Manage progress and commits for multiple edit requests in a host.

**What you get**　Retain transactions and commit results to handle retried requests.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

In-memory retention for one authenticated caller/service namespace.

~~~python
EfficientTransactionStore
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, max_transactions: int, namespace: str \| None=None) -> None` | — |
| `retain(self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | Preserve the proposals and pre-check results and get a state of use for subsequent review. |
| `query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | Check the current state of the transaction that responds to the proposal or its digest. |
| `query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot` | Check the current state of the transaction that responds to the proposal or its digest. |
| `refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | After the pre-examination is started again, the transaction status is updated. |
| `accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | The host accepts the proposals confirmed by authorization and editing scope. Host-only transition after independent scope, semantic and authority checks. |
| `end(self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str) -> EfficientTransactionSnapshot` | Record the termination of the transaction and its reasons. |
| `apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool` | The accepted proposals are reflected in the synchronization processing by the host. Host boundary for synchronous in-memory publication of an accepted result. |
| `snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]` | List the status of transactions in keeping. |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | Remove the current record as a checkpoint and save it for reopen. Export a storage checkpoint for this host-assigned namespace. |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_transactions: int, namespace: str) -> 'EfficientTransactionStore'` | Read the saved checkpoint in the specified name space and start track again. Restore all records or fail without returning a partial store. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage)

## FragmentSelector

[JA](../../../../ja/sdk/reference/python/exchange.md#fragmentselector) · [ES](../../../../es/sdk/reference/python/exchange.md#fragmentselector) · [ZH](../../../../zh/sdk/reference/python/exchange.md#fragmentselector)

**When to use**　Return only the portion of a score requested by a peer.

**What you get**　Identify the request target and fragment-selection conditions.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
FragmentSelector
~~~

**Public members**

| Declaration | Description |
|---|---|
| `id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `purpose: str` | — |
| `entity: Mapping[str, str] \| None` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624)

## FullProjectInventory

[JA](../../../../ja/sdk/reference/python/exchange.md#fullprojectinventory) · [ES](../../../../es/sdk/reference/python/exchange.md#fullprojectinventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#fullprojectinventory)

**When to use**　List the files required to hand over a project.

**What you get**　Build a whole-package inventory and compare it with what the recipient already has.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

A full-project transfer with its original package.

~~~python
FullProjectInventory
~~~

**Used by** [make_full_project_inventory](exchange.md#make_full_project_inventory)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168)

## inspect_bound_inventory

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_bound_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_bound_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_bound_inventory)

**When to use**　Check the received inventory against local files.

**What you get**　Find the verified scope by comparing the inventory with the supplied materials.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify a BoundInventory record and inspect its declared file closure.

~~~python
inspect_bound_inventory(source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**Call** `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes, local_members)`

**Returns** `BoundInventoryInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4199)

## inspect_efficient_blob_chunk

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk)

**When to use**　Inspect chunks of a transferred asset.

**What you get**　Read each chunk's identity and position in the target asset.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a response against an already inspected request.

~~~python
inspect_efficient_blob_chunk(source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest) -> EfficientBlobChunk
~~~

**Call** `inspect_efficient_blob_chunk(source, max_message_bytes, request)`

**Returns** `EfficientBlobChunk`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4347)

## inspect_efficient_blob_request

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_blob_request)

**When to use**　Read the byte range a peer needs from a large asset.

**What you get**　Use the Blob request to determine which bytes to send.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a bounded half-open request without obtaining any bytes.

~~~python
inspect_efficient_blob_request(source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobRequest
~~~

**Call** `inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)`

**Returns** `EfficientBlobRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4343)

## inspect_efficient_commit_request

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_commit_request)

**When to use**　Inspect an incoming commit request in the host.

**What you get**　Read the requested target and conditions before comparing them with current state.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a commit request without applying it.

~~~python
inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest
~~~

**Call** `inspect_efficient_commit_request(source, max_message_bytes)`

**Returns** `EfficientCommitRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_commit_result

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_commit_result)

**When to use**　Return the outcome of an edit commit request.

**What you get**　Create or read a response carrying the commit result and its receipt.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

~~~python
inspect_efficient_commit_result(source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str) -> EfficientCommitResult
~~~

**Call** `inspect_efficient_commit_result(source, max_message_bytes, request, expected_result_sha256)`

**Returns** `EfficientCommitResult`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## inspect_efficient_fragment_request

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_fragment_request)

**When to use**　Return only the portion of a score requested by a peer.

**What you get**　Identify the request target and fragment-selection conditions.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect selector syntax and bounds without resolving documents or entities.

~~~python
inspect_efficient_fragment_request(source: bytes | bytearray, max_message_bytes: int, max_selectors: int) -> EfficientFragmentRequest
~~~

**Call** `inspect_efficient_fragment_request(source, max_message_bytes, max_selectors)`

**Returns** `EfficientFragmentRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4087)

## inspect_efficient_fragment_response

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_fragment_response)

**When to use**　Check a fragment response before using its contents.

**What you get**　Read the fragment response and pass the comparison source to the validator to check values.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect response coverage and inventory bindings, retaining the original envelope.

~~~python
inspect_efficient_fragment_response(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection) -> EfficientFragmentResponse
~~~

**Call** `inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)`

**Returns** `EfficientFragmentResponse`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4105)

## inspect_efficient_inventory_request

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_inventory_request)

**When to use**　Read a collaborator's inventory request.

**What you get**　Inspect what was requested to prepare the response.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a bounded inventory request and preserve its exact input bytes.

~~~python
inspect_efficient_inventory_request(source: bytes | bytearray, max_byte_length: int) -> EfficientInventoryRequest
~~~

**Call** `inspect_efficient_inventory_request(source, max_byte_length)`

**Returns** `EfficientInventoryRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_inventory_response

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_inventory_response)

**When to use**　Inspect what a received project inventory covers.

**What you get**　Read the declared transfer targets before fetching assets.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect an inventory publication and keep the complete envelope bytes.

~~~python
inspect_efficient_inventory_response(source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**Call** `inspect_efficient_inventory_response(source, max_message_bytes, max_inventory_bytes, local_members)`

**Returns** `BoundInventoryInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4080)

## inspect_efficient_proposal

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_proposal)

**When to use**　Exchange proposed song edits with a collaborator.

**What you get**　Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a propose message without staging or applying its proposal.

~~~python
inspect_efficient_proposal(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection]=(), local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None=None) -> EfficientProposalInspection
~~~

**Call** `inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_documents)`

**Returns** `EfficientProposalInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L363)

## inspect_efficient_proposal_status

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_proposal_status)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a wire status without changing the caller's retained view.

~~~python
inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus
~~~

**Call** `inspect_efficient_proposal_status(source, max_message_bytes)`

**Returns** `EfficientProposalStatus`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_transaction_request

[JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_transaction_request)

**When to use**　Query the state of an earlier edit transaction.

**What you get**　Return the specified transaction's state using the request and its state snapshot.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a read or discard request without changing the transaction store.

~~~python
inspect_efficient_transaction_request(source: bytes | bytearray, max_message_bytes: int, operation: Literal['statusRequest', 'discard']) -> EfficientTransactionRequest
~~~

**Call** `inspect_efficient_transaction_request(source, max_message_bytes, operation)`

**Returns** `EfficientTransactionRequest`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## InventoryBindingEvidence

[JA](../../../../ja/sdk/reference/python/exchange.md#inventorybindingevidence) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorybindingevidence) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorybindingevidence)

**When to use**　Check the received inventory against local files.

**What you get**　Find the verified scope by comparing the inventory with the supplied materials.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
InventoryBindingEvidence
~~~

**Public members**

| Declaration | Description |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `asset_id: str` | — |
| `status: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120)

## InventoryMember

[JA](../../../../ja/sdk/reference/python/exchange.md#inventorymember) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorymember) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorymember)

**When to use**　Decide which assets to acquire for a transfer.

**What you get**　Check member identities and availability to select the missing items.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
InventoryMember
~~~

**Public members**

| Declaration | Description |
|---|---|
| `path: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |
| `media_type: str` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103)

## InventoryMemberAvailability

[JA](../../../../ja/sdk/reference/python/exchange.md#inventorymemberavailability) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorymemberavailability) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorymemberavailability)

**When to use**　Decide which assets to acquire for a transfer.

**What you get**　Check member identities and availability to select the missing items.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Verify a standalone BoundInventory record and inspect its declared file closure.

~~~python
InventoryMemberAvailability
~~~

**Public members**

| Declaration | Description |
|---|---|
| `path: str` | — |
| `status: InventoryMemberStatus` | — |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114)

## make_efficient_blob_chunk

[JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_blob_chunk)

**When to use**　Send only the required part of a large asset.

**What you get**　Read the specified byte range. Use the chunk creation operation to package it for exchange.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Author a local blobChunk response from an exact, caller-supplied blob.

~~~python
make_efficient_blob_chunk(request: EfficientBlobRequest, original: ByteSequence, message_id: str, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**Call** `make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_efficient_commit_result

[JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_commit_result) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_commit_result) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_commit_result)

**When to use**　Return the outcome of an edit commit request.

**What you get**　Create or read a response carrying the commit result and its receipt.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Serialize and validate an explicitly supplied outcome without applying the request.

~~~python
make_efficient_commit_result(request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str, outcome: Literal['applied', 'not-applied', 'unknown'], diagnostics: tuple[EfficientStatusDiagnostic, ...]=(), result_inventory_sha256: str | None=None) -> ByteSequence
~~~

**Call** `make_efficient_commit_result(request, message_id, max_message_bytes, expected_result_sha256, outcome, diagnostics, result_inventory_sha256)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## make_efficient_proposal

[JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_proposal) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_proposal) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_proposal)

**When to use**　Exchange proposed song edits with a collaborator.

**What you get**　Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Bind explicit write scopes to two closed 5.4 snapshots and author a propose message.

~~~python
make_efficient_proposal(base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *, max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int) -> EfficientProposalInspection
~~~

**Call** `make_efficient_proposal(base_source, result_source, intent, limits, max_proposal_bytes=max_proposal_bytes, max_inventory_bytes=max_inventory_bytes, max_record_bytes=max_record_bytes, max_message_bytes=max_message_bytes)`

**Returns** `EfficientProposalInspection`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L355)

## make_efficient_proposal_status

[JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_proposal_status)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Serialize a wire state, excluding local host-pending evidence.

~~~python
make_efficient_proposal_status(snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int, in_reply_to: str | None=None, diagnostic_code: str | None=None) -> ByteSequence
~~~

**Call** `make_efficient_proposal_status(snapshot, message_id, max_message_bytes, in_reply_to, diagnostic_code)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_full_project_inventory

[JA](../../../../ja/sdk/reference/python/exchange.md#make_full_project_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#make_full_project_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_full_project_inventory)

**When to use**　List the files required to hand over a project.

**What you get**　Build a whole-package inventory and compare it with what the recipient already has.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

~~~python
make_full_project_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> FullProjectInventory
~~~

**Call** `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**Returns** `FullProjectInventory`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4186)

## make_musical_snapshot_inventory

[JA](../../../../ja/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_musical_snapshot_inventory)

**When to use**　Share the contents of a musical snapshot for generation or collaboration.

**What you get**　Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

~~~python
make_musical_snapshot_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> ProjectTransferInventory
~~~

**Call** `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**Returns** `ProjectTransferInventory`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4137)

## ProjectTransferInventory

[JA](../../../../ja/sdk/reference/python/exchange.md#projecttransferinventory) · [ES](../../../../es/sdk/reference/python/exchange.md#projecttransferinventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#projecttransferinventory)

**When to use**　Share the contents of a musical snapshot for generation or collaboration.

**What you get**　Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

~~~python
ProjectTransferInventory
~~~

**Public members**

| Declaration | Description |
|---|---|
| `project: OstfpInspection` | — |
| `inventory: BoundInventoryInspection` | — |

**Used by** [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162)

## read_blob_range

[JA](../../../../ja/sdk/reference/python/exchange.md#read_blob_range) · [ES](../../../../es/sdk/reference/python/exchange.md#read_blob_range) · [ZH](../../../../zh/sdk/reference/python/exchange.md#read_blob_range)

**When to use**　Send only the required part of a large asset.

**What you get**　Read the specified byte range. Use the chunk creation operation to package it for exchange.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Serve one Efficient Exchange range through the host's authorized resolver.

~~~python
read_blob_range(source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None], *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**Call** `read_blob_range(source, message_id, resolve, max_blob_bytes=max_blob_bytes, max_chunk_bytes=max_chunk_bytes, max_message_bytes=max_message_bytes)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/workshop/exchange-pair.py#L49)

## reconstruct_efficient_blob_recipe

[JA](../../../../ja/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [ES](../../../../es/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [ZH](../../../../zh/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe)

**When to use**　Reconstruct an asset received in fragments.

**What you get**　Recover verified asset bytes from the fragments or their reconstruction recipe.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Reconstruct exact output bytes from a recipe and explicitly supplied immutable sources.

~~~python
reconstruct_efficient_blob_recipe(source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int, local_blobs: Mapping[str, ByteSequence]) -> ByteSequence
~~~

**Call** `reconstruct_efficient_blob_recipe(source, max_recipe_bytes, max_output_bytes, max_segments, local_blobs)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4390)

## resolve_efficient_fragment

[JA](../../../../ja/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [ES](../../../../es/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [ZH](../../../../zh/sdk/reference/python/exchange.md#resolve_efficient_fragment)

**When to use**　Locate the local data requested in a fragment request.

**What you get**　Resolve the selector to prepare the response.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Build bounded fragment payload bytes from supplied, identity-checked local documents.

~~~python
resolve_efficient_fragment(request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence], max_payload_bytes: int) -> ByteSequence
~~~

**Call** `resolve_efficient_fragment(request, inventory, local_documents, max_payload_bytes)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L4096)

## restore_efficient_blob_chunk

[JA](../../../../ja/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#restore_efficient_blob_chunk)

**When to use**　Use a transferred chunk's payload as bytes.

**What you get**　Extract data from the received fragment for reconstruction.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Restore a retained chunk by checking its original request and reply again.

~~~python
restore_efficient_blob_chunk(request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobChunk
~~~

**Call** `restore_efficient_blob_chunk(request_bytes, reply_bytes, max_message_bytes, max_chunk_bytes)`

**Returns** `EfficientBlobChunk`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/workshop/exchange-pair.py#L24)

## save_efficient_checkpoint

[JA](../../../../ja/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [ES](../../../../es/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [ZH](../../../../zh/sdk/reference/python/exchange.md#save_efficient_checkpoint)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Never resubmit a write after an uncertain storage failure.

~~~python
save_efficient_checkpoint(storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None, data: ByteSequence, max_bytes: int) -> EfficientCheckpointWrite
~~~

**Call** `save_efficient_checkpoint(storage, namespace, expected_revision, data, max_bytes)`

**Returns** `EfficientCheckpointWrite`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## SqliteEfficientCheckpointStorage

[JA](../../../../ja/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [ES](../../../../es/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~python
SqliteEfficientCheckpointStorage
~~~

**Public members**

| Declaration | Description |
|---|---|
| `__init__(self, path: str \| Path, max_bytes: int) -> None` | — |
| `close(self) -> None` | Closed the connection to the SQLite storage site. |
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | Download the checkpoint stored in the specified name space. |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence, operation_id: str \| None=None) -> EfficientCheckpointWrite` | Following the current revision, the checkpoint will be completely changed. Save by revision, optionally storing an operation receipt in the same transaction. |
| `read_save_receipt(self, namespace: str, expected_revision: str \| None, data: ByteSequence \| ArtifactIdentity, operation_id: str) -> EfficientCheckpointWrite \| None` | Read an original save receipt by proposed bytes or their retained exact identity. |

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L12) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verify_efficient_fragment_values

[JA](../../../../ja/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [ES](../../../../es/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [ZH](../../../../zh/sdk/reference/python/exchange.md#verify_efficient_fragment_values)

**When to use**　Check a fragment response before using its contents.

**What you get**　Read the fragment response and pass the comparison source to the validator to check values.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Return response inspection and per-entry evidence against supplied pinned documents.

~~~python
verify_efficient_fragment_values(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence]) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]
~~~

**Call** `verify_efficient_fragment_values(source, max_message_bytes, request, inventory, local_documents)`

**Returns** `tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)
