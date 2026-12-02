# JavaScript · Exchange changes and persist transactions

[![English](../../../../../images/nav/lang-en.svg)](exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/exchange.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/exchange.md)



Exchange changes and persist transactions

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [advanceEfficientProposalStatus](#advanceefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [assembleEfficientBlob](#assembleefficientblob) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [checkEfficientProposalResources](#checkefficientproposalresources) | Check that the assets required to accept a change are available. | Match the required resources and identify what still needs to be obtained. |
| [EfficientCommitHost](#efficientcommithost) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [EfficientTransactionStore](#efficienttransactionstore) | Manage progress and commits for multiple edit requests in a host. | Retain transactions and commit results to handle retried requests. |
| [inspectBoundInventory](#inspectboundinventory) | Check the received inventory against local files. | Find the verified scope by comparing the inventory with the supplied materials. |
| [inspectEfficientBlobChunk](#inspectefficientblobchunk) | Inspect chunks of a transferred asset. | Read each chunk's identity and position in the target asset. |
| [inspectEfficientBlobRequest](#inspectefficientblobrequest) | Read the byte range a peer needs from a large asset. | Use the Blob request to determine which bytes to send. |
| [inspectEfficientCommitRequest](#inspectefficientcommitrequest) | Inspect an incoming commit request in the host. | Read the requested target and conditions before comparing them with current state. |
| [inspectEfficientCommitResult](#inspectefficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [inspectEfficientFragmentRequest](#inspectefficientfragmentrequest) | Return only the portion of a score requested by a peer. | Identify the request target and fragment-selection conditions. |
| [inspectEfficientFragmentResponse](#inspectefficientfragmentresponse) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |
| [inspectEfficientInventoryRequest](#inspectefficientinventoryrequest) | Read a collaborator's inventory request. | Inspect what was requested to prepare the response. |
| [inspectEfficientInventoryResponse](#inspectefficientinventoryresponse) | Inspect what a received project inventory covers. | Read the declared transfer targets before fetching assets. |
| [inspectEfficientProposal](#inspectefficientproposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [inspectEfficientProposalStatus](#inspectefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [inspectEfficientTransactionRequest](#inspectefficienttransactionrequest) | Query the state of an earlier edit transaction. | Return the specified transaction's state using the request and its state snapshot. |
| [makeEfficientBlobChunk](#makeefficientblobchunk) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [makeEfficientCommitResult](#makeefficientcommitresult) | Return the outcome of an edit commit request. | Create or read a response carrying the commit result and its receipt. |
| [makeEfficientProposal](#makeefficientproposal) | Exchange proposed song edits with a collaborator. | Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits. |
| [makeEfficientProposalStatus](#makeefficientproposalstatus) | Track an edit proposal and tell a peer its current state. | Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states. |
| [makeFullProjectInventory](#makefullprojectinventory) | List the files required to hand over a project. | Build a whole-package inventory and compare it with what the recipient already has. |
| [makeMusicalSnapshotInventory](#makemusicalsnapshotinventory) | Share the contents of a musical snapshot for generation or collaboration. | Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes. |
| [readBlobRange](#readblobrange) | Send only the required part of a large asset. | Read the specified byte range. Use the chunk creation operation to package it for exchange. |
| [reconstructEfficientBlobRecipe](#reconstructefficientblobrecipe) | Reconstruct an asset received in fragments. | Recover verified asset bytes from the fragments or their reconstruction recipe. |
| [resolveEfficientFragment](#resolveefficientfragment) | Locate the local data requested in a fragment request. | Resolve the selector to prepare the response. |
| [restoreEfficientBlobChunk](#restoreefficientblobchunk) | Use a transferred chunk's payload as bytes. | Extract data from the received fragment for reconstruction. |
| [saveEfficientCheckpoint](#saveefficientcheckpoint) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | Resume an interrupted edit transaction. | Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite. |
| [verifyEfficientFragmentValues](#verifyefficientfragmentvalues) | Check a fragment response before using its contents. | Read the fragment response and pass the comparison source to the validator to check values. |

## advanceEfficientProposalStatus

[JA](../../../../ja/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus) · [ES](../../../../es/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Retain the latest consistent status of the exact same transaction and proposal.

~~~js
advanceEfficientProposalStatus(previous, incoming)
~~~

**Returns** `ReturnType<typeof inspectEfficientProposalStatus>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5590)

## assembleEfficientBlob

[JA](../../../../ja/sdk/reference/javascript/exchange.md#assembleefficientblob) · [ES](../../../../es/sdk/reference/javascript/exchange.md#assembleefficientblob) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#assembleefficientblob)

**When to use**　Reconstruct an asset received in fragments.

**What you get**　Recover verified asset bytes from the fragments or their reconstruction recipe.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~js
await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L430) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L26)

## checkEfficientProposalResources

[JA](../../../../ja/sdk/reference/javascript/exchange.md#checkefficientproposalresources) · [ES](../../../../es/sdk/reference/javascript/exchange.md#checkefficientproposalresources) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#checkefficientproposalresources)

**When to use**　Check that the assets required to accept a change are available.

**What you get**　Match the required resources and identify what still needs to be obtained.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Check local proposal resources and validate exact native members without publishing or staging state.

~~~js
await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)
~~~

**Returns** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L340)

## EfficientCommitHost

[JA](../../../../ja/sdk/reference/javascript/exchange.md#efficientcommithost) · [ES](../../../../es/sdk/reference/javascript/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#efficientcommithost)

**When to use**　Manage progress and commits for multiple edit requests in a host.

**What you get**　Retain transactions and commit results to handle retried requests.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

In-memory reference host for one project and one authenticated caller/service scope.

~~~js
EfficientCommitHost
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new EfficientCommitHost(initial, maxReceipts)` | — |
| `instance.current()` | The criteria for determining the difference is to obtain the host's current catalogue. |
| `instance.recover(transactionId, proposalSha256, commitKey)` | Check the record of receipt of previous confirmation requests and verify the status if the reply was not received. A missing receipt has an unknown outcome and does not authorize a retry with a new key. |
| `instance.checkpoint(transactions, maxBytes)` | Remove the current record as a checkpoint and save it for reopen. |
| `EfficientCommitHost.restore(source, maxBytes, maxReceipts, maxTransactions, namespace, active)` | Read the saved checkpoint in the specified name space and start track again. |
| `instance.commit(transactions, proposal, commitKey, hostCheck)` | Confirm the prepared editing in accordance with the current state and obtain the results. The synchronous host check must re-evaluate authority and current dependencies. |

[Declaration](../../../../../../sdk/typescript/src/efficient_commit.ts#L46) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientTransactionStore

[JA](../../../../ja/sdk/reference/javascript/exchange.md#efficienttransactionstore) · [ES](../../../../es/sdk/reference/javascript/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#efficienttransactionstore)

**When to use**　Manage progress and commits for multiple edit requests in a host.

**What you get**　Retain transactions and commit results to handle retried requests.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Local retention for one authenticated caller/service namespace supplied by the host.

~~~js
EfficientTransactionStore
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new EfficientTransactionStore(maxTransactions, namespace)` | — |
| `instance.retain(proposal, preflight)` | Preserve the proposals and pre-check results and get a state of use for subsequent review. |
| `instance.query(transactionId, proposal)` | Check the current state of the transaction that responds to the proposal or its digest. |
| `instance.queryDigest(transactionId, proposalSha256)` | Check the current state of the transaction that responds to the proposal or its digest. |
| `instance.refresh(transactionId, preflight)` | After the pre-examination is started again, the transaction status is updated. |
| `instance.accept(transactionId, proposal)` | The host accepts the proposals confirmed by authorization and editing scope. Called by the host only after its own scope, semantic and authority checks. |
| `instance.end(transactionId, proposal, phase, reason)` | Record the termination of the transaction and its reasons. |
| `instance.applyAccepted(transactionId, proposal, publish)` | The accepted proposals are reflected in the synchronization processing by the host. Host boundary: publish a prepared in-memory result while the retained transaction is still ready. |
| `instance.snapshots()` | List the status of transactions in keeping. |
| `instance.checkpoint(maxBytes)` | Remove the current record as a checkpoint and save it for reopen. Export a storage checkpoint for this host-assigned namespace. |
| `EfficientTransactionStore.restore(source, maxBytes, maxTransactions, namespace)` | Read the saved checkpoint in the specified name space and start track again. Restore all records or fail without returning a partial store. |

[Declaration](../../../../../../sdk/typescript/src/efficient_transactions.ts#L31) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectboundinventory) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectboundinventory) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectboundinventory)

**When to use**　Check the received inventory against local files.

**What you get**　Find the verified scope by comparing the inventory with the supplied materials.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

Verify a BoundInventory record and inspect its declared file closure.

~~~js
await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L186) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L435)

## inspectEfficientBlobChunk

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientblobchunk) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientblobchunk) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientblobchunk)

**When to use**　Inspect chunks of a transferred asset.

**What you get**　Read each chunk's identity and position in the target asset.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a response against an already inspected request.

~~~js
await inspectEfficientBlobChunk(source, maxMessageBytes, request)
~~~

**Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L404) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5786)

## inspectEfficientBlobRequest

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientblobrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientblobrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientblobrequest)

**When to use**　Read the byte range a peer needs from a large asset.

**What you get**　Use the Blob request to determine which bytes to send.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a bounded half-open request without obtaining any bytes.

~~~js
inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)
~~~

**Returns** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L392) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5783)

## inspectEfficientCommitRequest

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest)

**When to use**　Inspect an incoming commit request in the host.

**What you get**　Read the requested target and conditions before comparing them with current state.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a commit request without applying it.

~~~js
inspectEfficientCommitRequest(source, maxMessageBytes)
~~~

**Returns** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5684)

## inspectEfficientCommitResult

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientcommitresult) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientcommitresult) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientcommitresult)

**When to use**　Return the outcome of an edit commit request.

**What you get**　Create or read a response carrying the commit result and its receipt.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

~~~js
inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)
~~~

**Returns** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5691)

## inspectEfficientFragmentRequest

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest)

**When to use**　Return only the portion of a score requested by a peer.

**What you get**　Identify the request target and fragment-selection conditions.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect selector syntax and bounds without resolving documents or entities.

~~~js
inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)
~~~

**Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L548) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5469)

## inspectEfficientFragmentResponse

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse)

**When to use**　Check a fragment response before using its contents.

**What you get**　Read the fragment response and pass the comparison source to the validator to check values.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect response coverage and inventory bindings, retaining the original envelope.

~~~js
inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)
~~~

**Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L711) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5491)

## inspectEfficientInventoryRequest

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest)

**When to use**　Read a collaborator's inventory request.

**What you get**　Inspect what was requested to prepare the response.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a bounded inventory request and keep the original request bytes.

~~~js
inspectEfficientInventoryRequest(source, maxByteLength)
~~~

**Returns** `EfficientInventoryRequest`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L68) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse)

**When to use**　Inspect what a received project inventory covers.

**What you get**　Read the declared transfer targets before fetching assets.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect an inventory publication while retaining the complete envelope bytes.

~~~js
await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)
~~~

**Returns** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L196) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5462)

## inspectEfficientProposal

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientproposal) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientproposal) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientproposal)

**When to use**　Exchange proposed song edits with a collaborator.

**What you get**　Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a propose message without staging or applying its proposal.

~~~js
await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L944) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L333)

## inspectEfficientProposalStatus

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect one wire status without changing the caller's retained view.

~~~js
inspectEfficientProposalStatus(source, maxMessageBytes)
~~~

**Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5587)

## inspectEfficientTransactionRequest

[JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest)

**When to use**　Query the state of an earlier edit transaction.

**What you get**　Return the specified transaction's state using the request and its state snapshot.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Inspect a read or discard request without changing the transaction store.

~~~js
inspectEfficientTransactionRequest(source, maxMessageBytes, operation)
~~~

**Returns** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5574)

## makeEfficientBlobChunk

[JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientblobchunk) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientblobchunk) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientblobchunk)

**When to use**　Send only the required part of a large asset.

**What you get**　Read the specified byte range. Use the chunk creation operation to package it for exchange.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Author a local blobChunk response from an exact, caller-supplied blob.

~~~js
await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L523) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

[JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientcommitresult) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientcommitresult) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientcommitresult)

**When to use**　Return the outcome of an edit commit request.

**What you get**　Create or read a response carrying the commit result and its receipt.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Serialize and validate an explicitly supplied outcome; does not apply the request.

~~~js
makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)
~~~

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [Operation contract](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5689)

## makeEfficientProposal

[JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientproposal) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientproposal) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientproposal)

**When to use**　Exchange proposed song edits with a collaborator.

**What you get**　Create a proposal when sending, inspect its target and changes on receipt, then let the host commit accepted edits.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Bind declared write scopes to two complete fixed 5.4 musical snapshots.

~~~js
await makeEfficientProposal(baseSource, resultSource, intent, limits)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L900) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L325)

## makeEfficientProposalStatus

[JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientproposalstatus) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makeefficientproposalstatus)

**When to use**　Track an edit proposal and tell a peer its current state.

**What you get**　Initialize the state, record a transition or inspect the received state. Diagnostics identify invalid states.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Serialize a retained wire state; host-pending evidence cannot be sent as a ProposalStatus.

~~~js
makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)
~~~

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/typescript/src/efficient_transactions.ts#L192) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5550)

## makeFullProjectInventory

[JA](../../../../ja/sdk/reference/javascript/exchange.md#makefullprojectinventory) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makefullprojectinventory) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makefullprojectinventory)

**When to use**　List the files required to hand over a project.

**What you get**　Build a whole-package inventory and compare it with what the recipient already has.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

~~~js
await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L111) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L427)

## makeMusicalSnapshotInventory

[JA](../../../../ja/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory)

**When to use**　Share the contents of a musical snapshot for generation or collaboration.

**What you get**　Build a transfer inventory for the selected scope. Musical snapshots and whole projects have distinct scopes.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange) · [OSTFP](../../../../../OVERVIEW.md#project)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

~~~js
await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L120) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

[JA](../../../../ja/sdk/reference/javascript/exchange.md#readblobrange) · [ES](../../../../es/sdk/reference/javascript/exchange.md#readblobrange) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#readblobrange)

**When to use**　Send only the required part of a large asset.

**What you get**　Read the specified byte range. Use the chunk creation operation to package it for exchange.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Serve one Efficient Exchange range through the host's authorized resolver.

~~~js
await readBlobRange(source, messageId, resolve, limits)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L503) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage) · [Usage example](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L16)

## reconstructEfficientBlobRecipe

[JA](../../../../ja/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe) · [ES](../../../../es/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe)

**When to use**　Reconstruct an asset received in fragments.

**What you get**　Recover verified asset bytes from the fragments or their reconstruction recipe.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Reconstruct exact output bytes from a standalone BlobRecipe and explicitly supplied immutable sources.

~~~js
await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L834) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5830)

## resolveEfficientFragment

[JA](../../../../ja/sdk/reference/javascript/exchange.md#resolveefficientfragment) · [ES](../../../../es/sdk/reference/javascript/exchange.md#resolveefficientfragment) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#resolveefficientfragment)

**When to use**　Locate the local data requested in a fragment request.

**What you get**　Resolve the selector to prepare the response.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Build bounded fragment payload bytes from explicitly supplied, identity-checked local documents.

~~~js
await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L597) · [Operation contract](../../API_REFERENCE.md#sdk-contract-coverage) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5482)

## restoreEfficientBlobChunk

[JA](../../../../ja/sdk/reference/javascript/exchange.md#restoreefficientblobchunk) · [ES](../../../../es/sdk/reference/javascript/exchange.md#restoreefficientblobchunk) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#restoreefficientblobchunk)

**When to use**　Use a transferred chunk's payload as bytes.

**What you get**　Extract data from the received fragment for reconstruction.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Restore a retained chunk by checking its original request and reply again.

~~~js
await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)
~~~

**Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L422) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L25)

## saveEfficientCheckpoint

[JA](../../../../ja/sdk/reference/javascript/exchange.md#saveefficientcheckpoint) · [ES](../../../../es/sdk/reference/javascript/exchange.md#saveefficientcheckpoint) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#saveefficientcheckpoint)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Never resubmits a write after an uncertain transport/storage failure.

~~~js
await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)
~~~

**Returns** `Promise<EfficientCheckpointWrite>`

[Declaration](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5851)

## SqliteEfficientCheckpointStorage

[JA](../../../../ja/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage) · [ES](../../../../es/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage)

**When to use**　Resume an interrupted edit transaction.

**What you get**　Read, write or store a checkpoint. Choose a compatible storage adapter when using SQLite.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

~~~js
SqliteEfficientCheckpointStorage
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new SqliteEfficientCheckpointStorage(path, maxBytes)` | — |
| `instance.close()` | Closed the connection to the SQLite storage site. |
| `instance.read(namespace)` | Download the checkpoint stored in the specified name space. |
| `instance.replace(namespace, expectedRevision, data, operationId)` | Following the current revision, the checkpoint will be completely changed. Save by revision. An optional operation ID records a durable receipt in the same transaction. |
| `instance.readSaveReceipt(namespace, expectedRevision, data, operationId)` | Read a receipt only when it matches the original save, without writing the checkpoint. |

[Declaration](../../../../../../sdk/typescript/storage/sqlite.mjs#L4) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

[JA](../../../../ja/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues) · [ES](../../../../es/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues) · [ZH](../../../../zh/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues)

**When to use**　Check a fragment response before using its contents.

**What you get**　Read the fragment response and pass the comparison source to the validator to check values.

**Relevant part of OSTF**　[Efficient Exchange](../../../../../OVERVIEW.md#exchange)

Compare each returned value with its exact local document when that document is supplied.

~~~js
await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)
~~~

**Returns** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[Declaration](../../../../../../sdk/typescript/src/efficient_exchange.ts#L785) · [Operation contract](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5495)
