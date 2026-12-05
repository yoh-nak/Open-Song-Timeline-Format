<a id="javascript--exchange-changes-and-persist-transactions"></a>
# JavaScript · 交换更改并保存事务

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](exchange.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/exchange.md)



交换更改并保存事务

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [advanceEfficientProposalStatus](#advanceefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [assembleEfficientBlob](#assembleefficientblob) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [checkEfficientProposalResources](#checkefficientproposalresources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientCommitHost](#efficientcommithost) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [EfficientTransactionStore](#efficienttransactionstore) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [inspectBoundInventory](#inspectboundinventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspectEfficientBlobChunk](#inspectefficientblobchunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [inspectEfficientBlobRequest](#inspectefficientblobrequest) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [inspectEfficientCommitRequest](#inspectefficientcommitrequest) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [inspectEfficientCommitResult](#inspectefficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [inspectEfficientFragmentRequest](#inspectefficientfragmentrequest) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [inspectEfficientFragmentResponse](#inspectefficientfragmentresponse) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [inspectEfficientInventoryRequest](#inspectefficientinventoryrequest) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [inspectEfficientInventoryResponse](#inspectefficientinventoryresponse) | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 |
| [inspectEfficientProposal](#inspectefficientproposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [inspectEfficientProposalStatus](#inspectefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [inspectEfficientTransactionRequest](#inspectefficienttransactionrequest) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [makeEfficientBlobChunk](#makeefficientblobchunk) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [makeEfficientCommitResult](#makeefficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [makeEfficientProposal](#makeefficientproposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [makeEfficientProposalStatus](#makeefficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [makeFullProjectInventory](#makefullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [makeMusicalSnapshotInventory](#makemusicalsnapshotinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [readBlobRange](#readblobrange) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [reconstructEfficientBlobRecipe](#reconstructefficientblobrecipe) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [resolveEfficientFragment](#resolveefficientfragment) | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 |
| [restoreEfficientBlobChunk](#restoreefficientblobchunk) | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 |
| [saveEfficientCheckpoint](#saveefficientcheckpoint) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [verifyEfficientFragmentValues](#verifyefficientfragmentvalues) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |

## advanceEfficientProposalStatus

[EN](../../../../en/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus) · [ES](../../../../es/sdk/reference/javascript/exchange.md#advanceefficientproposalstatus)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

保持相同交易和提案的最新一致状态。

~~~js
advanceEfficientProposalStatus(previous, incoming)
~~~

**返回值** `ReturnType<typeof inspectEfficientProposalStatus>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5604)

## assembleEfficientBlob

[EN](../../../../en/sdk/reference/javascript/exchange.md#assembleefficientblob) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#assembleefficientblob) · [ES](../../../../es/sdk/reference/javascript/exchange.md#assembleefficientblob)

**使用场景**　在接收端重建分片传输的素材。

**可以获得什么**　从片段集合或重建配方取得已检查的素材字节。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

收集检查的零件,仅在准确覆盖和全块验证后。

~~~js
await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L430) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L26)

## checkEfficientProposalResources

[EN](../../../../en/sdk/reference/javascript/exchange.md#checkefficientproposalresources) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#checkefficientproposalresources) · [ES](../../../../es/sdk/reference/javascript/exchange.md#checkefficientproposalresources)

**使用场景**　采纳变更前检查所需素材是否齐备。

**可以获得什么**　核对提案所需资源，找出仍需获取的项目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

查看本地提议资源,并确认准确的本地成员,而无需发布或排序状态。

~~~js
await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)
~~~

**返回值** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L343)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/javascript/exchange.md#efficientcommithost) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#efficientcommithost) · [ES](../../../../es/sdk/reference/javascript/exchange.md#efficientcommithost)

**使用场景**　在宿主中管理多条编辑请求的进度与提交。

**可以获得什么**　保留事务和提交结果，从而正确处理重发请求。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

在内存的参考托管为一个项目和一个验证的呼叫 / 服务范围。

~~~js
EfficientCommitHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `new EfficientCommitHost(initial, maxReceipts)` | — |
| `instance.current()` | 要确定差异的标准,获得主持人的当前目录。 |
| `instance.recover(transactionId, proposalSha256, commitKey)` | 查看以前确认请求的接收记录,并确认未收到回复的情况。 缺失的收件具有未知的结果,并且不允许与新密钥退出。 |
| `instance.checkpoint(transactions, maxBytes)` | 将现有记录作为检查点提取并保存为重新打开。 |
| `EfficientCommitHost.restore(source, maxBytes, maxReceipts, maxTransactions, namespace, active)` | 在指定名称空间中阅读保存的检查点,然后重新启动跟踪。 |
| `instance.commit(transactions, proposal, commitKey, hostCheck)` | 准备的编辑与现状相匹配,确定并获得结果。 同步托管检查必须重新评估权威和当前依赖性。 |

[声明](../../../../../../sdk/typescript/src/efficient_commit.ts#L46) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/javascript/exchange.md#efficienttransactionstore) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#efficienttransactionstore) · [ES](../../../../es/sdk/reference/javascript/exchange.md#efficienttransactionstore)

**使用场景**　在宿主中管理多条编辑请求的进度与提交。

**可以获得什么**　保留事务和提交结果，从而正确处理重发请求。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

由主机提供的一个验证的呼叫/服务名称空间的本地保存。

~~~js
EfficientTransactionStore
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `new EfficientTransactionStore(maxTransactions, namespace)` | — |
| `instance.retain(proposal, preflight)` | 保存提议和预检查结果,并获得后续审查状态。 |
| `instance.query(transactionId, proposal)` | 查看提议或应对其指标的交易的现状。 |
| `instance.queryDigest(transactionId, proposalSha256)` | 查看提议或应对其指标的交易的现状。 |
| `instance.refresh(transactionId, preflight)` | 重新启动事先检查后,更新交易状态。 |
| `instance.accept(transactionId, proposal)` | 主持人确认权限和编辑范围的提议接受。 由主持人仅在其自己的范围、语法和权威检查后进行呼叫。 |
| `instance.end(transactionId, proposal, phase, reason)` | 记录交易的终止状态及其原因。 |
| `instance.applyAccepted(transactionId, proposal, publish)` | 接受的提议将反映在主持人同期处理中。 托管限制:发布已准备的内存结果,而保留的交易仍准备好。 |
| `instance.snapshots()` | 列出正在保留的交易状态。 |
| `instance.checkpoint(maxBytes)` | 将现有记录作为检查点提取并保存为重新打开。 出口一个存储检查点为这个主机分配的名称空间。 |
| `EfficientTransactionStore.restore(source, maxBytes, maxTransactions, namespace)` | 在指定名称空间中阅读保存的检查点,然后重新启动跟踪。 恢复所有记录或失败,而无需返回部分商店。 |

[声明](../../../../../../sdk/typescript/src/efficient_transactions.ts#L31) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectboundinventory) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectboundinventory) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectboundinventory)

**使用场景**　核对收到的清单与本地文件。

**可以获得什么**　检查清单与指定资料的对应，确定已核实的范围。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查 BoundInventory 记录并检查其已宣布的文件关闭。

~~~js
await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L186) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L438)

## inspectEfficientBlobChunk

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientblobchunk) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientblobchunk) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientblobchunk)

**使用场景**　检查分片传输来的素材。

**可以获得什么**　读取分片标识和位置，确定它对应原素材的哪一部分。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查对已检查的请求的回应。

~~~js
await inspectEfficientBlobChunk(source, maxMessageBytes, request)
~~~

**返回值** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L404) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5800)

## inspectEfficientBlobRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientblobrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientblobrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientblobrequest)

**使用场景**　确定对方请求的大型素材字节范围。

**可以获得什么**　根据 Blob 请求确定需发送的字节区间。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个有限的半开放请求,而无需获得任何巴特。

~~~js
inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)
~~~

**返回值** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L392) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5797)

## inspectEfficientCommitRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientcommitrequest)

**使用场景**　在宿主中检查收到的提交请求。

**可以获得什么**　读取请求的对象和条件，准备与当前状态核对。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个承诺请求,而不应用它。

~~~js
inspectEfficientCommitRequest(source, maxMessageBytes)
~~~

**返回值** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5698)

## inspectEfficientCommitResult

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientcommitresult) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientcommitresult) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientcommitresult)

**使用场景**　向调用方返回编辑提交请求的结果。

**可以获得什么**　通过创建或读取响应，交换提交结果和回执。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

将接收与所需交易、提议和准确的提议结果相匹配。

~~~js
inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)
~~~

**返回值** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5705)

## inspectEfficientFragmentRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientfragmentrequest)

**使用场景**　仅返回对方请求的那部分乐谱。

**可以获得什么**　识别请求目标和选择片段的条件。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查选择器的合成和界限,而不解决文件或实体。

~~~js
inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)
~~~

**返回值** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L548) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5483)

## inspectEfficientFragmentResponse

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientfragmentresponse)

**使用场景**　使用收到的片段前检查其响应和值。

**可以获得什么**　可读取片段响应。核对数值时向验证函数提供比较来源。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查回应覆盖和存储链接,保留原始包装。

~~~js
inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)
~~~

**返回值** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L711) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5505)

## inspectEfficientInventoryRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientinventoryrequest)

**使用场景**　读取合作者发来的清单请求。

**可以获得什么**　查明对方请求的内容，用于准备响应。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个有限的存储请求,并保留原始请求字节。

~~~js
inspectEfficientInventoryRequest(source, maxByteLength)
~~~

**返回值** `EfficientInventoryRequest`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L68) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientinventoryresponse)

**使用场景**　在接收端核对项目清单的目标。

**可以获得什么**　读取响应中声明的传输目标，再获取素材。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个存档出版物,同时保留完整的包装比特。

~~~js
await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)
~~~

**返回值** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L196) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5476)

## inspectEfficientProposal

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientproposal) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientproposal) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientproposal)

**使用场景**　与合作者交换歌曲的编辑提案。

**可以获得什么**　发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个提议的信息,而无需跟踪或应用其提议。

~~~js
await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L944) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L336)

## inspectEfficientProposalStatus

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficientproposalstatus)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个电线状态,而不会改变通话者的保存视图。

~~~js
inspectEfficientProposalStatus(source, maxMessageBytes)
~~~

**返回值** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5601)

## inspectEfficientTransactionRequest

[EN](../../../../en/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest) · [ES](../../../../es/sdk/reference/javascript/exchange.md#inspectefficienttransactionrequest)

**使用场景**　查询先前编辑事务的状态。

**可以获得什么**　利用请求和状态快照向调用方返回指定事务的状态。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查阅读或拒绝请求,而无需更改交易商店。

~~~js
inspectEfficientTransactionRequest(source, maxMessageBytes, operation)
~~~

**返回值** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5588)

## makeEfficientBlobChunk

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientblobchunk) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientblobchunk) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientblobchunk)

**使用场景**　只发送大型素材中所需的部分。

**可以获得什么**　读出指定范围的字节；要生成交换用分片，请使用分片创建操作。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

作者一个当地的blobChunk回复从一个准确的,呼叫提供的blob。

~~~js
await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L523) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientcommitresult) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientcommitresult) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientcommitresult)

**使用场景**　向调用方返回编辑提交请求的结果。

**可以获得什么**　通过创建或读取响应，交换提交结果和回执。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

序列化和验证明确提供的结果;不适用请求。

~~~js
makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5703)

## makeEfficientProposal

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientproposal) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientproposal) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientproposal)

**使用场景**　与合作者交换歌曲的编辑提案。

**可以获得什么**　发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

Bind 宣布写字符串到两个完整的固定 5.4 音乐截图。

~~~js
await makeEfficientProposal(baseSource, resultSource, intent, limits)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L900) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L328)

## makeEfficientProposalStatus

[EN](../../../../en/sdk/reference/javascript/exchange.md#makeefficientproposalstatus) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makeefficientproposalstatus) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makeefficientproposalstatus)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

重定向保留的电线状态;主持人依赖的证据不能作为提议状态发送。

~~~js
makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)
~~~

**返回值** `ByteSequence`

[声明](../../../../../../sdk/typescript/src/efficient_transactions.ts#L192) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5564)

## makeFullProjectInventory

[EN](../../../../en/sdk/reference/javascript/exchange.md#makefullprojectinventory) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makefullprojectinventory) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makefullprojectinventory)

**使用场景**　传输前列出交付整个项目所需的文件。

**可以获得什么**　创建全包清单，与接收端已持有的内容比对。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

创建一个关闭的完整项目有效交换库,为固定 5.4 OSTFP。

~~~js
await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**返回值** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L111) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L430)

## makeMusicalSnapshotInventory

[EN](../../../../en/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory) · [ES](../../../../es/sdk/reference/javascript/exchange.md#makemusicalsnapshotinventory)

**使用场景**　共享供生成或协作使用的音乐快照组成。

**可以获得什么**　为目标范围准备传输清单，区分音乐快照与整个项目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

连接一个已经没有历史的 5.4 截图,以获得有效的交易。

~~~js
await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)
~~~

**返回值** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L120) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

[EN](../../../../en/sdk/reference/javascript/exchange.md#readblobrange) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#readblobrange) · [ES](../../../../es/sdk/reference/javascript/exchange.md#readblobrange)

**使用场景**　只发送大型素材中所需的部分。

**可以获得什么**　读出指定范围的字节；要生成交换用分片，请使用分片创建操作。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

通过主机授权的解决方案服务一个有效的交换范围。

~~~js
await readBlobRange(source, messageId, resolve, limits)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L503) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage) · [调用示例](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L16)

## reconstructEfficientBlobRecipe

[EN](../../../../en/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe) · [ES](../../../../es/sdk/reference/javascript/exchange.md#reconstructefficientblobrecipe)

**使用场景**　在接收端重建分片传输的素材。

**可以获得什么**　从片段集合或重建配方取得已检查的素材字节。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

重建从单独的 BlobRecipe 和明确提供的不可变的来源的准确输出比特。

~~~js
await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L834) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5844)

## resolveEfficientFragment

[EN](../../../../en/sdk/reference/javascript/exchange.md#resolveefficientfragment) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#resolveefficientfragment) · [ES](../../../../es/sdk/reference/javascript/exchange.md#resolveefficientfragment)

**使用场景**　根据片段请求在本地资料中寻找相应部分。

**可以获得什么**　解析选择器引用的部分，用于准备响应。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

从明确提供的、身份验证的本地文件中构建有限的碎片支付负载比特。

~~~js
await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L597) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5496)

## restoreEfficientBlobChunk

[EN](../../../../en/sdk/reference/javascript/exchange.md#restoreefficientblobchunk) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#restoreefficientblobchunk) · [ES](../../../../es/sdk/reference/javascript/exchange.md#restoreefficientblobchunk)

**使用场景**　以字节序列使用已传输分片的内容。

**可以获得什么**　从收到的片段提取数据，供重建使用。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

通过检查原始请求并再次回复,恢复保存的<unk>。

~~~js
await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)
~~~

**返回值** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L422) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L25)

## saveEfficientCheckpoint

[EN](../../../../en/sdk/reference/javascript/exchange.md#saveefficientcheckpoint) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#saveefficientcheckpoint) · [ES](../../../../es/sdk/reference/javascript/exchange.md#saveefficientcheckpoint)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

在不确定的运输/存储故障后,永远不要重新提交一封信。

~~~js
await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)
~~~

**返回值** `Promise<EfficientCheckpointWrite>`

[声明](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5865)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage) · [ES](../../../../es/sdk/reference/javascript/exchange.md#sqliteefficientcheckpointstorage)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~js
SqliteEfficientCheckpointStorage
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `new SqliteEfficientCheckpointStorage(path, maxBytes)` | — |
| `instance.close()` | 已使用的 SQLite 存储先关闭连接。 |
| `instance.read(namespace)` | 在指定名称空间中保存的检查点下载。 |
| `instance.replace(namespace, expectedRevision, data, operationId)` | 接下来的回报后,将整个检查点写换。 按修订号保存。可选的操作 ID 会在同一事务内记录持久回执。 |
| `instance.readSaveReceipt(namespace, expectedRevision, data, operationId)` | 使用拟保存的字节或其已保留的确切标识读取原始保存回执。 |

[声明](../../../../../../sdk/typescript/storage/sqlite.mjs#L4) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

[EN](../../../../en/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues) · [JA](../../../../ja/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues) · [ES](../../../../es/sdk/reference/javascript/exchange.md#verifyefficientfragmentvalues)

**使用场景**　使用收到的片段前检查其响应和值。

**可以获得什么**　可读取片段响应。核对数值时向验证函数提供比较来源。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

每次返回值与本地文件的准确值进行比较,当该文件交付时。

~~~js
await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)
~~~

**返回值** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[声明](../../../../../../sdk/typescript/src/efficient_exchange.ts#L785) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5509)
