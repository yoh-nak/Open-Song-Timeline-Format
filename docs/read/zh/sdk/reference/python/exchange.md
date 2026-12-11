<a id="python--exchange-changes-and-persist-transactions"></a>
# Python · 交换更改并保存事务

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](exchange.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/exchange.md)



交换更改并保存事务

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [advance_efficient_proposal_status](#advance_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [assemble_efficient_blob](#assemble_efficient_blob) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [BoundInventoryInspection](#boundinventoryinspection) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [check_efficient_proposal_resources](#check_efficient_proposal_resources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientBlobChunk](#efficientblobchunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [EfficientBlobRequest](#efficientblobrequest) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [EfficientCommitHost](#efficientcommithost) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [EfficientCommitReceipt](#efficientcommitreceipt) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [EfficientCommitRequest](#efficientcommitrequest) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [EfficientCommitResult](#efficientcommitresult) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [EfficientFragmentRequest](#efficientfragmentrequest) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [EfficientFragmentResponse](#efficientfragmentresponse) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [EfficientInventoryRequest](#efficientinventoryrequest) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [EfficientProposalInspection](#efficientproposalinspection) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [EfficientProposalResources](#efficientproposalresources) | 采纳变更前检查所需素材是否齐备。 | 核对提案所需资源，找出仍需获取的项目。 |
| [EfficientProposalStatus](#efficientproposalstatus) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [EfficientStatusDiagnostic](#efficientstatusdiagnostic) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [EfficientTransactionRequest](#efficienttransactionrequest) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [EfficientTransactionStore](#efficienttransactionstore) | 在宿主中管理多条编辑请求的进度与提交。 | 保留事务和提交结果，从而正确处理重发请求。 |
| [FragmentSelector](#fragmentselector) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [FullProjectInventory](#fullprojectinventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [inspect_bound_inventory](#inspect_bound_inventory) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [inspect_efficient_blob_chunk](#inspect_efficient_blob_chunk) | 检查分片传输来的素材。 | 读取分片标识和位置，确定它对应原素材的哪一部分。 |
| [inspect_efficient_blob_request](#inspect_efficient_blob_request) | 确定对方请求的大型素材字节范围。 | 根据 Blob 请求确定需发送的字节区间。 |
| [inspect_efficient_commit_request](#inspect_efficient_commit_request) | 在宿主中检查收到的提交请求。 | 读取请求的对象和条件，准备与当前状态核对。 |
| [inspect_efficient_commit_result](#inspect_efficient_commit_result) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [inspect_efficient_fragment_request](#inspect_efficient_fragment_request) | 仅返回对方请求的那部分乐谱。 | 识别请求目标和选择片段的条件。 |
| [inspect_efficient_fragment_response](#inspect_efficient_fragment_response) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |
| [inspect_efficient_inventory_request](#inspect_efficient_inventory_request) | 读取合作者发来的清单请求。 | 查明对方请求的内容，用于准备响应。 |
| [inspect_efficient_inventory_response](#inspect_efficient_inventory_response) | 在接收端核对项目清单的目标。 | 读取响应中声明的传输目标，再获取素材。 |
| [inspect_efficient_proposal](#inspect_efficient_proposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [inspect_efficient_proposal_status](#inspect_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [inspect_efficient_transaction_request](#inspect_efficient_transaction_request) | 查询先前编辑事务的状态。 | 利用请求和状态快照向调用方返回指定事务的状态。 |
| [InventoryBindingEvidence](#inventorybindingevidence) | 核对收到的清单与本地文件。 | 检查清单与指定资料的对应，确定已核实的范围。 |
| [InventoryMember](#inventorymember) | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 |
| [InventoryMemberAvailability](#inventorymemberavailability) | 确定传输清单中哪些素材需要获取。 | 查看各成员标识与可用情况，选出需获取的条目。 |
| [make_efficient_blob_chunk](#make_efficient_blob_chunk) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [make_efficient_commit_result](#make_efficient_commit_result) | 向调用方返回编辑提交请求的结果。 | 通过创建或读取响应，交换提交结果和回执。 |
| [make_efficient_proposal](#make_efficient_proposal) | 与合作者交换歌曲的编辑提案。 | 发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。 |
| [make_efficient_proposal_status](#make_efficient_proposal_status) | 跟踪编辑提案并告知对方其当前状态。 | 可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。 |
| [make_full_project_inventory](#make_full_project_inventory) | 传输前列出交付整个项目所需的文件。 | 创建全包清单，与接收端已持有的内容比对。 |
| [make_musical_snapshot_inventory](#make_musical_snapshot_inventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [ProjectTransferInventory](#projecttransferinventory) | 共享供生成或协作使用的音乐快照组成。 | 为目标范围准备传输清单，区分音乐快照与整个项目。 |
| [read_blob_range](#read_blob_range) | 只发送大型素材中所需的部分。 | 读出指定范围的字节；要生成交换用分片，请使用分片创建操作。 |
| [reconstruct_efficient_blob_recipe](#reconstruct_efficient_blob_recipe) | 在接收端重建分片传输的素材。 | 从片段集合或重建配方取得已检查的素材字节。 |
| [resolve_efficient_fragment](#resolve_efficient_fragment) | 根据片段请求在本地资料中寻找相应部分。 | 解析选择器引用的部分，用于准备响应。 |
| [restore_efficient_blob_chunk](#restore_efficient_blob_chunk) | 以字节序列使用已传输分片的内容。 | 从收到的片段提取数据，供重建使用。 |
| [save_efficient_checkpoint](#save_efficient_checkpoint) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | 在编辑中断后恢复事务。 | 可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。 |
| [verify_efficient_fragment_values](#verify_efficient_fragment_values) | 使用收到的片段前检查其响应和值。 | 可读取片段响应。核对数值时向验证函数提供比较来源。 |

## advance_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [JA](../../../../ja/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#advance_efficient_proposal_status)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

保持相同交易和提案的最新一致状态。

~~~python
advance_efficient_proposal_status(previous: EfficientProposalStatus, incoming: EfficientProposalStatus) -> EfficientProposalStatus
~~~

**调用方式** `advance_efficient_proposal_status(previous, incoming)`

**返回值** `EfficientProposalStatus`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## assemble_efficient_blob

[EN](../../../../en/sdk/reference/python/exchange.md#assemble_efficient_blob) · [JA](../../../../ja/sdk/reference/python/exchange.md#assemble_efficient_blob) · [ES](../../../../es/sdk/reference/python/exchange.md#assemble_efficient_blob)

**使用场景**　在接收端重建分片传输的素材。

**可以获得什么**　从片段集合或重建配方取得已检查的素材字节。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

收集检查的零件,仅在准确覆盖和全块验证后。

~~~python
assemble_efficient_blob(blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...], max_blob_bytes: int, max_chunks: int) -> ByteSequence
~~~

**调用方式** `assemble_efficient_blob(blob, chunks, max_blob_bytes, max_chunks)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/workshop/exchange-pair.py#L25)

## BoundInventoryInspection

[EN](../../../../en/sdk/reference/python/exchange.md#boundinventoryinspection) · [JA](../../../../ja/sdk/reference/python/exchange.md#boundinventoryinspection) · [ES](../../../../es/sdk/reference/python/exchange.md#boundinventoryinspection)

**使用场景**　核对收到的清单与本地文件。

**可以获得什么**　检查清单与指定资料的对应，确定已核实的范围。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
BoundInventoryInspection
~~~

**公开成员**

| 声明 | 说明 |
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

**使用的** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) · [inspect_bound_inventory](exchange.md#inspect_bound_inventory) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) · [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129)

## check_efficient_proposal_resources

[EN](../../../../en/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [JA](../../../../ja/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [ES](../../../../es/sdk/reference/python/exchange.md#check_efficient_proposal_resources)

**使用场景**　采纳变更前检查所需素材是否齐备。

**可以获得什么**　核对提案所需资源，找出仍需获取的项目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

查看当地资源和本地成员的准确情况,而无需发布或排序状态。

~~~python
check_efficient_proposal_resources(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection], local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits) -> EfficientProposalResources
~~~

**调用方式** `check_efficient_proposal_resources(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_blobs, limits)`

**返回值** `EfficientProposalResources`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L429)

## EfficientBlobChunk

[EN](../../../../en/sdk/reference/python/exchange.md#efficientblobchunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientblobchunk) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientblobchunk)

**使用场景**　检查分片传输来的素材。

**可以获得什么**　读取分片标识和位置，确定它对应原素材的哪一部分。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientBlobChunk
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `chunk_sha256: str` | — |
| `chunk: ByteSequence` | — |

**使用的** [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452)

## EfficientBlobRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientblobrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientblobrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientblobrequest)

**使用场景**　确定对方请求的大型素材字节范围。

**可以获得什么**　根据 Blob 请求确定需发送的字节区间。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientBlobRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `blob: ArtifactIdentity` | — |
| `offset: int` | — |
| `byte_length: int` | — |

**使用的** [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) · [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) · [read_blob_range](exchange.md#read_blob_range)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442)

## EfficientCheckpointRecord

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointrecord)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientCheckpointRecord
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `revision: str` | — |
| `bytes: ByteSequence` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10)

## EfficientCheckpointStorage

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointstorage)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientCheckpointStorage
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | 在指定名称空间中保存的检查点下载。 |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence) -> EfficientCheckpointWrite` | 接下来的回报后,将整个检查点写换。 原子上比较审查,永久地取代完整的检查点。 |

**使用的** [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) · [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointwrite)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientCheckpointWrite
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `state: Literal['saved', 'conflict', 'unknown']` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |

**使用的** [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) · [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommithost) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommithost) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommithost)

**使用场景**　在宿主中管理多条编辑请求的进度与提交。

**可以获得什么**　保留事务和提交结果，从而正确处理重发请求。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

在内存的参考托管为一个项目和验证的呼叫 / 服务范围。

~~~python
EfficientCommitHost
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None` | — |
| `current(self) -> BoundInventoryInspection` | 要确定差异的标准,获得主持人的当前目录。 |
| `recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt` | 查看以前确认请求的接收记录,并确认未收到回复的情况。 缺席是未知的,不允许与新密钥退出。 |
| `checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence` | 将现有记录作为检查点提取并保存为重新打开。 |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_receipts: int, max_transactions: int, namespace: str, active: BoundInventoryInspection) -> tuple['EfficientCommitHost', EfficientTransactionStore]` | 在指定名称空间中阅读保存的检查点,然后重新启动跟踪。 |
| `commit(self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str, host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool]) -> EfficientCommitReceipt` | 准备的编辑与现状相匹配,确定并获得结果。 同步托管检查必须重新评估权威和当前依赖性。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitreceipt) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitreceipt) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitreceipt)

**使用场景**　向调用方返回编辑提交请求的结果。

**可以获得什么**　通过创建或读取响应，交换提交结果和回执。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientCommitReceipt
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `commit_key: str` | — |
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostic: CommitDiagnostic \| Literal['outcome-unknown'] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18)

## EfficientCommitRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitrequest)

**使用场景**　在宿主中检查收到的提交请求。

**可以获得什么**　读取请求的对象和条件，准备与当前状态核对。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientCommitRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `idempotency_key: str` | — |

**使用的** [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) · [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) · [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608)

## EfficientCommitResult

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitresult) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientcommitresult) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitresult)

**使用场景**　向调用方返回编辑提交请求的结果。

**可以获得什么**　通过创建或读取响应，交换提交结果和回执。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientCommitResult
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**使用的** [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618)

## EfficientFragmentRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientfragmentrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientfragmentrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientfragmentrequest)

**使用场景**　仅返回对方请求的那部分乐谱。

**可以获得什么**　识别请求目标和选择片段的条件。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientFragmentRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `inventory: ArtifactIdentity` | — |
| `max_bytes: int` | — |
| `include_declared_dependencies: bool` | — |
| `selectors: tuple[FragmentSelector, ...]` | — |

**使用的** [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633)

## EfficientFragmentResponse

[EN](../../../../en/sdk/reference/python/exchange.md#efficientfragmentresponse) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientfragmentresponse) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientfragmentresponse)

**使用场景**　使用收到的片段前检查其响应和值。

**可以获得什么**　可读取片段响应。核对数值时向验证函数提供比较来源。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientFragmentResponse
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `entry_count: int` | — |
| `omission_count: int` | — |
| `selection_complete: bool` | — |
| `reported_dependency_closure: str` | — |

**使用的** [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803)

## EfficientInventoryRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientinventoryrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientinventoryrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientinventoryrequest)

**使用场景**　读取合作者发来的清单请求。

**可以获得什么**　查明对方请求的内容，用于准备响应。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientInventoryRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `project_id: str` | — |
| `inventory_sha256: str \| None` | — |
| `limits: Mapping[str, int]` | — |

**使用的** [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31)

## EfficientProposalInspection

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalinspection) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalinspection) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalinspection)

**使用场景**　与合作者交换歌曲的编辑提案。

**可以获得什么**　发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientProposalInspection
~~~

**公开成员**

| 声明 | 说明 |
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

**使用的** [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) · [make_efficient_proposal](exchange.md#make_efficient_proposal)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034)

## EfficientProposalResources

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalresources) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalresources) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalresources)

**使用场景**　采纳变更前检查所需素材是否齐备。

**可以获得什么**　核对提案所需资源，找出仍需获取的项目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientProposalResources
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `proposal_identity: ArtifactIdentity` | — |
| `state: Literal['waiting-resources', 'local-checks-passed']` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |

**使用的** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399)

## EfficientProposalStatus

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalstatus) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientproposalstatus) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalstatus)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientProposalStatus
~~~

**公开成员**

| 声明 | 说明 |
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

**使用的** [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) · [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532)

## EfficientStatusDiagnostic

[EN](../../../../en/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientstatusdiagnostic)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientStatusDiagnostic
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `path: str \| None` | — |
| `pointer: str \| None` | — |

**使用的** [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524)

## EfficientTransactionRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionrequest) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionrequest)

**使用场景**　查询先前编辑事务的状态。

**可以获得什么**　利用请求和状态快照向调用方返回指定事务的状态。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientTransactionRequest
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `operation: Literal['statusRequest', 'discard']` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |

**使用的** [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493)

## EfficientTransactionSnapshot

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionsnapshot)

**使用场景**　查询先前编辑事务的状态。

**可以获得什么**　利用请求和状态快照向调用方返回指定事务的状态。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
EfficientTransactionSnapshot
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `transaction_id: str` | — |
| `proposal: ArtifactIdentity` | — |
| `sequence: int` | — |
| `phase: Phase` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `reason: str \| None` | — |

**使用的** [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionstore) · [JA](../../../../ja/sdk/reference/python/exchange.md#efficienttransactionstore) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionstore)

**使用场景**　在宿主中管理多条编辑请求的进度与提交。

**可以获得什么**　保留事务和提交结果，从而正确处理重发请求。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

在一个确认的呼叫器/服务名称空间内存。

~~~python
EfficientTransactionStore
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, max_transactions: int, namespace: str \| None=None) -> None` | — |
| `retain(self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | 保存提议和预检查结果,并获得后续审查状态。 |
| `query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | 查看提议或应对其指标的交易的现状。 |
| `query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot` | 查看提议或应对其指标的交易的现状。 |
| `refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | 重新启动事先检查后,更新交易状态。 |
| `accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | 主持人确认权限和编辑范围的提议接受。 主持人仅在独立范围、语法和权威检查后进行过渡。 |
| `end(self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str) -> EfficientTransactionSnapshot` | 记录交易的终止状态及其原因。 |
| `apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool` | 接受的提议将反映在主持人同期处理中。 主持人限量为同步在记忆中发布接受结果。 |
| `snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]` | 列出正在保留的交易状态。 |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | 将现有记录作为检查点提取并保存为重新打开。 出口一个存储检查点为这个主机分配的名称空间。 |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_transactions: int, namespace: str) -> 'EfficientTransactionStore'` | 在指定名称空间中阅读保存的检查点,然后重新启动跟踪。 恢复所有记录或失败,而无需返回部分商店。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) · [操作约定](../../API_REFERENCE.md#sdk-contract-coverage)

## FragmentSelector

[EN](../../../../en/sdk/reference/python/exchange.md#fragmentselector) · [JA](../../../../ja/sdk/reference/python/exchange.md#fragmentselector) · [ES](../../../../es/sdk/reference/python/exchange.md#fragmentselector)

**使用场景**　仅返回对方请求的那部分乐谱。

**可以获得什么**　识别请求目标和选择片段的条件。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
FragmentSelector
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `purpose: str` | — |
| `entity: Mapping[str, str] \| None` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624)

## FullProjectInventory

[EN](../../../../en/sdk/reference/python/exchange.md#fullprojectinventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#fullprojectinventory) · [ES](../../../../es/sdk/reference/python/exchange.md#fullprojectinventory)

**使用场景**　传输前列出交付整个项目所需的文件。

**可以获得什么**　创建全包清单，与接收端已持有的内容比对。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

一个完整的项目转换与其原始包。

~~~python
FullProjectInventory
~~~

**使用的** [make_full_project_inventory](exchange.md#make_full_project_inventory)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168)

## inspect_bound_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_bound_inventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_bound_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_bound_inventory)

**使用场景**　核对收到的清单与本地文件。

**可以获得什么**　检查清单与指定资料的对应，确定已核实的范围。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

检查 BoundInventory 记录并检查其已宣布的文件关闭。

~~~python
inspect_bound_inventory(source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**调用方式** `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes, local_members)`

**返回值** `BoundInventoryInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4401)

## inspect_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk)

**使用场景**　检查分片传输来的素材。

**可以获得什么**　读取分片标识和位置，确定它对应原素材的哪一部分。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查对已检查的请求的回应。

~~~python
inspect_efficient_blob_chunk(source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest) -> EfficientBlobChunk
~~~

**调用方式** `inspect_efficient_blob_chunk(source, max_message_bytes, request)`

**返回值** `EfficientBlobChunk`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4549)

## inspect_efficient_blob_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_blob_request)

**使用场景**　确定对方请求的大型素材字节范围。

**可以获得什么**　根据 Blob 请求确定需发送的字节区间。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个有限的半开放请求,而无需获得任何巴特。

~~~python
inspect_efficient_blob_request(source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobRequest
~~~

**调用方式** `inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)`

**返回值** `EfficientBlobRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4545)

## inspect_efficient_commit_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_commit_request)

**使用场景**　在宿主中检查收到的提交请求。

**可以获得什么**　读取请求的对象和条件，准备与当前状态核对。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个承诺请求,而不应用它。

~~~python
inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest
~~~

**调用方式** `inspect_efficient_commit_request(source, max_message_bytes)`

**返回值** `EfficientCommitRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_commit_result

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_commit_result)

**使用场景**　向调用方返回编辑提交请求的结果。

**可以获得什么**　通过创建或读取响应，交换提交结果和回执。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

将接收与所需交易、提议和准确的提议结果相匹配。

~~~python
inspect_efficient_commit_result(source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str) -> EfficientCommitResult
~~~

**调用方式** `inspect_efficient_commit_result(source, max_message_bytes, request, expected_result_sha256)`

**返回值** `EfficientCommitResult`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## inspect_efficient_fragment_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_fragment_request)

**使用场景**　仅返回对方请求的那部分乐谱。

**可以获得什么**　识别请求目标和选择片段的条件。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查选择器的合成和界限,而不解决文件或实体。

~~~python
inspect_efficient_fragment_request(source: bytes | bytearray, max_message_bytes: int, max_selectors: int) -> EfficientFragmentRequest
~~~

**调用方式** `inspect_efficient_fragment_request(source, max_message_bytes, max_selectors)`

**返回值** `EfficientFragmentRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4289)

## inspect_efficient_fragment_response

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_fragment_response)

**使用场景**　使用收到的片段前检查其响应和值。

**可以获得什么**　可读取片段响应。核对数值时向验证函数提供比较来源。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查回应覆盖和存储链接,保留原始包装。

~~~python
inspect_efficient_fragment_response(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection) -> EfficientFragmentResponse
~~~

**调用方式** `inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)`

**返回值** `EfficientFragmentResponse`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4307)

## inspect_efficient_inventory_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_inventory_request)

**使用场景**　读取合作者发来的清单请求。

**可以获得什么**　查明对方请求的内容，用于准备响应。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个有限的存储请求,并保留其准确的输入比特。

~~~python
inspect_efficient_inventory_request(source: bytes | bytearray, max_byte_length: int) -> EfficientInventoryRequest
~~~

**调用方式** `inspect_efficient_inventory_request(source, max_byte_length)`

**返回值** `EfficientInventoryRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_inventory_response

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_inventory_response)

**使用场景**　在接收端核对项目清单的目标。

**可以获得什么**　读取响应中声明的传输目标，再获取素材。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个存档出版物,并保持完整的包装比特。

~~~python
inspect_efficient_inventory_response(source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**调用方式** `inspect_efficient_inventory_response(source, max_message_bytes, max_inventory_bytes, local_members)`

**返回值** `BoundInventoryInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4282)

## inspect_efficient_proposal

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_proposal)

**使用场景**　与合作者交换歌曲的编辑提案。

**可以获得什么**　发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个提议的信息,而无需跟踪或应用其提议。

~~~python
inspect_efficient_proposal(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection]=(), local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None=None) -> EfficientProposalInspection
~~~

**调用方式** `inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_documents)`

**返回值** `EfficientProposalInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L424)

## inspect_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_proposal_status)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查电线状态,而不会改变呼叫者的保存视图。

~~~python
inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus
~~~

**调用方式** `inspect_efficient_proposal_status(source, max_message_bytes)`

**返回值** `EfficientProposalStatus`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_transaction_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [JA](../../../../ja/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_transaction_request)

**使用场景**　查询先前编辑事务的状态。

**可以获得什么**　利用请求和状态快照向调用方返回指定事务的状态。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查阅读或拒绝请求,而无需更改交易商店。

~~~python
inspect_efficient_transaction_request(source: bytes | bytearray, max_message_bytes: int, operation: Literal['statusRequest', 'discard']) -> EfficientTransactionRequest
~~~

**调用方式** `inspect_efficient_transaction_request(source, max_message_bytes, operation)`

**返回值** `EfficientTransactionRequest`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## InventoryBindingEvidence

[EN](../../../../en/sdk/reference/python/exchange.md#inventorybindingevidence) · [JA](../../../../ja/sdk/reference/python/exchange.md#inventorybindingevidence) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorybindingevidence)

**使用场景**　核对收到的清单与本地文件。

**可以获得什么**　检查清单与指定资料的对应，确定已核实的范围。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
InventoryBindingEvidence
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `asset_id: str` | — |
| `status: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120)

## InventoryMember

[EN](../../../../en/sdk/reference/python/exchange.md#inventorymember) · [JA](../../../../ja/sdk/reference/python/exchange.md#inventorymember) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorymember)

**使用场景**　确定传输清单中哪些素材需要获取。

**可以获得什么**　查看各成员标识与可用情况，选出需获取的条目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
InventoryMember
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `path: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |
| `media_type: str` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103)

## InventoryMemberAvailability

[EN](../../../../en/sdk/reference/python/exchange.md#inventorymemberavailability) · [JA](../../../../ja/sdk/reference/python/exchange.md#inventorymemberavailability) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorymemberavailability)

**使用场景**　确定传输清单中哪些素材需要获取。

**可以获得什么**　查看各成员标识与可用情况，选出需获取的条目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

检查一个单独的 BoundInventory 记录,并检查其声明文件关闭。

~~~python
InventoryMemberAvailability
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `path: str` | — |
| `status: InventoryMemberStatus` | — |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114)

## make_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_blob_chunk)

**使用场景**　只发送大型素材中所需的部分。

**可以获得什么**　读出指定范围的字节；要生成交换用分片，请使用分片创建操作。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

作者一个当地的blobChunk回复从一个准确的,呼叫提供的blob。

~~~python
make_efficient_blob_chunk(request: EfficientBlobRequest, original: ByteSequence, message_id: str, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**调用方式** `make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_efficient_commit_result

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_commit_result) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_commit_result) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_commit_result)

**使用场景**　向调用方返回编辑提交请求的结果。

**可以获得什么**　通过创建或读取响应，交换提交结果和回执。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

序列化和验证明确提供的结果,而无需申请。

~~~python
make_efficient_commit_result(request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str, outcome: Literal['applied', 'not-applied', 'unknown'], diagnostics: tuple[EfficientStatusDiagnostic, ...]=(), result_inventory_sha256: str | None=None) -> ByteSequence
~~~

**调用方式** `make_efficient_commit_result(request, message_id, max_message_bytes, expected_result_sha256, outcome, diagnostics, result_inventory_sha256)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) · [操作约定](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## make_efficient_proposal

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_proposal) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_proposal) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_proposal)

**使用场景**　与合作者交换歌曲的编辑提案。

**可以获得什么**　发送时创建提案，接收时核对目标和内容，由宿主提交已接受的编辑。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

将明确的写作字符串连接到两个关闭的 5.4 截图和作者一个提议消息。

~~~python
make_efficient_proposal(base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *, max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int) -> EfficientProposalInspection
~~~

**调用方式** `make_efficient_proposal(base_source, result_source, intent, limits, max_proposal_bytes=max_proposal_bytes, max_inventory_bytes=max_inventory_bytes, max_record_bytes=max_record_bytes, max_message_bytes=max_message_bytes)`

**返回值** `EfficientProposalInspection`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L416)

## make_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_proposal_status)

**使用场景**　跟踪编辑提案并告知对方其当前状态。

**可以获得什么**　可初始化状态、记录转换或检查收到的状态，诊断信息指出状态问题。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

重定向电线状态,排除当地主持人依赖的证据。

~~~python
make_efficient_proposal_status(snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int, in_reply_to: str | None=None, diagnostic_code: str | None=None) -> ByteSequence
~~~

**调用方式** `make_efficient_proposal_status(snapshot, message_id, max_message_bytes, in_reply_to, diagnostic_code)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_full_project_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#make_full_project_inventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_full_project_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#make_full_project_inventory)

**使用场景**　传输前列出交付整个项目所需的文件。

**可以获得什么**　创建全包清单，与接收端已持有的内容比对。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

创建一个关闭的完整项目有效交换库,为固定 5.4 OSTFP。

~~~python
make_full_project_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> FullProjectInventory
~~~

**调用方式** `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**返回值** `FullProjectInventory`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4388)

## make_musical_snapshot_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#make_musical_snapshot_inventory)

**使用场景**　共享供生成或协作使用的音乐快照组成。

**可以获得什么**　为目标范围准备传输清单，区分音乐快照与整个项目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

连接一个已经没有历史的 5.4 截图,以获得有效的交易。

~~~python
make_musical_snapshot_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> ProjectTransferInventory
~~~

**调用方式** `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**返回值** `ProjectTransferInventory`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4339)

## ProjectTransferInventory

[EN](../../../../en/sdk/reference/python/exchange.md#projecttransferinventory) · [JA](../../../../ja/sdk/reference/python/exchange.md#projecttransferinventory) · [ES](../../../../es/sdk/reference/python/exchange.md#projecttransferinventory)

**使用场景**　共享供生成或协作使用的音乐快照组成。

**可以获得什么**　为目标范围准备传输清单，区分音乐快照与整个项目。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange) · [OSTFP](../../../../../OVERVIEW.zh.md#project)

~~~python
ProjectTransferInventory
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `project: OstfpInspection` | — |
| `inventory: BoundInventoryInspection` | — |

**使用的** [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory)

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162)

## read_blob_range

[EN](../../../../en/sdk/reference/python/exchange.md#read_blob_range) · [JA](../../../../ja/sdk/reference/python/exchange.md#read_blob_range) · [ES](../../../../es/sdk/reference/python/exchange.md#read_blob_range)

**使用场景**　只发送大型素材中所需的部分。

**可以获得什么**　读出指定范围的字节；要生成交换用分片，请使用分片创建操作。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

通过主机授权的解决方案服务一个有效的交换范围。

~~~python
read_blob_range(source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None], *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**调用方式** `read_blob_range(source, message_id, resolve, max_blob_bytes=max_blob_bytes, max_chunk_bytes=max_chunk_bytes, max_message_bytes=max_message_bytes)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/workshop/exchange-pair.py#L49)

## reconstruct_efficient_blob_recipe

[EN](../../../../en/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [JA](../../../../ja/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [ES](../../../../es/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe)

**使用场景**　在接收端重建分片传输的素材。

**可以获得什么**　从片段集合或重建配方取得已检查的素材字节。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

重建从一个食谱和明确提供的不可变的来源的准确产量比特。

~~~python
reconstruct_efficient_blob_recipe(source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int, local_blobs: Mapping[str, ByteSequence]) -> ByteSequence
~~~

**调用方式** `reconstruct_efficient_blob_recipe(source, max_recipe_bytes, max_output_bytes, max_segments, local_blobs)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4592)

## resolve_efficient_fragment

[EN](../../../../en/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [JA](../../../../ja/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [ES](../../../../es/sdk/reference/python/exchange.md#resolve_efficient_fragment)

**使用场景**　根据片段请求在本地资料中寻找相应部分。

**可以获得什么**　解析选择器引用的部分，用于准备响应。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

从提供的、身份验证的本地文件中构建有限的碎片付费巴特。

~~~python
resolve_efficient_fragment(request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence], max_payload_bytes: int) -> ByteSequence
~~~

**调用方式** `resolve_efficient_fragment(request, inventory, local_documents, max_payload_bytes)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L4298)

## restore_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [JA](../../../../ja/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#restore_efficient_blob_chunk)

**使用场景**　以字节序列使用已传输分片的内容。

**可以获得什么**　从收到的片段提取数据，供重建使用。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

通过检查原始请求并再次回复,恢复保存的<unk>。

~~~python
restore_efficient_blob_chunk(request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobChunk
~~~

**调用方式** `restore_efficient_blob_chunk(request_bytes, reply_bytes, max_message_bytes, max_chunk_bytes)`

**返回值** `EfficientBlobChunk`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [调用示例](../../../../../../examples/sdk/workshop/exchange-pair.py#L24)

## save_efficient_checkpoint

[EN](../../../../en/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [JA](../../../../ja/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [ES](../../../../es/sdk/reference/python/exchange.md#save_efficient_checkpoint)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

在不确定存储故障后,永远不要重新提交文本。

~~~python
save_efficient_checkpoint(storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None, data: ByteSequence, max_bytes: int) -> EfficientCheckpointWrite
~~~

**调用方式** `save_efficient_checkpoint(storage, namespace, expected_revision, data, max_bytes)`

**返回值** `EfficientCheckpointWrite`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [JA](../../../../ja/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [ES](../../../../es/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage)

**使用场景**　在编辑中断后恢复事务。

**可以获得什么**　可记录、写入或存储检查点。使用 SQLite 时，选择相应的存储实现。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

~~~python
SqliteEfficientCheckpointStorage
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, path: str \| Path, max_bytes: int) -> None` | — |
| `close(self) -> None` | 已使用的 SQLite 存储先关闭连接。 |
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | 在指定名称空间中保存的检查点下载。 |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence, operation_id: str \| None=None) -> EfficientCheckpointWrite` | 接下来的回报后,将整个检查点写换。 按修订号保存，并可在同一事务内保存操作回执。 |
| `read_save_receipt(self, namespace: str, expected_revision: str \| None, data: ByteSequence \| ArtifactIdentity, operation_id: str) -> EfficientCheckpointWrite \| None` | 使用拟保存的字节或其已保留的确切标识读取原始保存回执。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L12) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verify_efficient_fragment_values

[EN](../../../../en/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [JA](../../../../ja/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [ES](../../../../es/sdk/reference/python/exchange.md#verify_efficient_fragment_values)

**使用场景**　使用收到的片段前检查其响应和值。

**可以获得什么**　可读取片段响应。核对数值时向验证函数提供比较来源。

**所属规范领域**　[有效交换](../../../../../OVERVIEW.zh.md#exchange)

返回回应检查和对交付的包装文件的入口证据。

~~~python
verify_efficient_fragment_values(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence]) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]
~~~

**调用方式** `verify_efficient_fragment_values(source, max_message_bytes, request, inventory, local_documents)`

**返回值** `tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) · [操作约定](../../API_REFERENCE.md#efficient-exchange-request-inspection)
