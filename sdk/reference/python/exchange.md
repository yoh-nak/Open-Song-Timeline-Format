# Python · Exchange changes and persist transactions

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/exchange.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/exchange.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/exchange.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/exchange.md)

差分を交換してトランザクションを保存する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [advance_efficient_proposal_status](#advance_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [assemble_efficient_blob](#assemble_efficient_blob) | 分割転送した素材を受信側で復元したい | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [BoundInventoryInspection](#boundinventoryinspection) | 受信した目録が手元の実ファイルに対応するかを調べたい | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [check_efficient_proposal_resources](#check_efficient_proposal_resources) | 変更を採用する前に必要な素材がそろっているか知りたい | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientBlobChunk](#efficientblobchunk) | 分割して届いた素材の断片を点検したい | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [EfficientBlobRequest](#efficientblobrequest) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい | Blob要求に基づき、送信対象の範囲を決められる。 |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCommitHost](#efficientcommithost) | 複数の編集要求に対しホスト側で進捗と確定を管理したい | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [EfficientCommitReceipt](#efficientcommitreceipt) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientCommitRequest](#efficientcommitrequest) | 編集案を確定するよう要求されたホストで内容を点検したい | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [EfficientCommitResult](#efficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientFragmentRequest](#efficientfragmentrequest) | 譜面から相手が指定した部分だけを返したい | 断片を選ぶ条件と要求の対象を把握できる。 |
| [EfficientFragmentResponse](#efficientfragmentresponse) | 受け取った断片を使う前に応答内容や値の対応を点検したい | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [EfficientInventoryRequest](#efficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [EfficientProposalInspection](#efficientproposalinspection) | 曲への変更案を共同制作者と交換したい | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [EfficientProposalResources](#efficientproposalresources) | 変更を採用する前に必要な素材がそろっているか知りたい | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientProposalStatus](#efficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientStatusDiagnostic](#efficientstatusdiagnostic) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientTransactionRequest](#efficienttransactionrequest) | 以前の編集トランザクションの状態を照会したい | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | 以前の編集トランザクションの状態を照会したい | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionStore](#efficienttransactionstore) | 複数の編集要求に対しホスト側で進捗と確定を管理したい | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [FragmentSelector](#fragmentselector) | 譜面から相手が指定した部分だけを返したい | 断片を選ぶ条件と要求の対象を把握できる。 |
| [FullProjectInventory](#fullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [inspect_bound_inventory](#inspect_bound_inventory) | 受信した目録が手元の実ファイルに対応するかを調べたい | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspect_efficient_blob_chunk](#inspect_efficient_blob_chunk) | 分割して届いた素材の断片を点検したい | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [inspect_efficient_blob_request](#inspect_efficient_blob_request) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい | Blob要求に基づき、送信対象の範囲を決められる。 |
| [inspect_efficient_commit_request](#inspect_efficient_commit_request) | 編集案を確定するよう要求されたホストで内容を点検したい | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [inspect_efficient_commit_result](#inspect_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [inspect_efficient_fragment_request](#inspect_efficient_fragment_request) | 譜面から相手が指定した部分だけを返したい | 断片を選ぶ条件と要求の対象を把握できる。 |
| [inspect_efficient_fragment_response](#inspect_efficient_fragment_response) | 受け取った断片を使う前に応答内容や値の対応を点検したい | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [inspect_efficient_inventory_request](#inspect_efficient_inventory_request) | 共同制作の相手がどの目録を求めているか読みたい | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [inspect_efficient_inventory_response](#inspect_efficient_inventory_response) | プロジェクトの目録を受け取った側で対象を確認したい | 応答に宣言された転送対象を取得し、素材の取得に進める。 |
| [inspect_efficient_proposal](#inspect_efficient_proposal) | 曲への変更案を共同制作者と交換したい | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [inspect_efficient_proposal_status](#inspect_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [inspect_efficient_transaction_request](#inspect_efficient_transaction_request) | 以前の編集トランザクションの状態を照会したい | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [InventoryBindingEvidence](#inventorybindingevidence) | 受信した目録が手元の実ファイルに対応するかを調べたい | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [InventoryMember](#inventorymember) | 転送リストの各素材について何を用意するか決めたい | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [InventoryMemberAvailability](#inventorymemberavailability) | 転送リストの各素材について何を用意するか決めたい | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [make_efficient_blob_chunk](#make_efficient_blob_chunk) | 大きな素材の必要箇所だけを送信したい | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [make_efficient_commit_result](#make_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [make_efficient_proposal](#make_efficient_proposal) | 曲への変更案を共同制作者と交換したい | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [make_efficient_proposal_status](#make_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [make_full_project_inventory](#make_full_project_inventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [make_musical_snapshot_inventory](#make_musical_snapshot_inventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [ProjectTransferInventory](#projecttransferinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [read_blob_range](#read_blob_range) | 大きな素材の必要箇所だけを送信したい | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [reconstruct_efficient_blob_recipe](#reconstruct_efficient_blob_recipe) | 分割転送した素材を受信側で復元したい | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [resolve_efficient_fragment](#resolve_efficient_fragment) | 断片要求に対し、手元の資料から該当部分を探したい | セレクターで参照された部分を解決し、応答を用意する材料にできる。 |
| [restore_efficient_blob_chunk](#restore_efficient_blob_chunk) | 転送されたチャンクの内容をバイト列として利用したい | 受け取った断片からデータを取り出して再構成に回せる。 |
| [save_efficient_checkpoint](#save_efficient_checkpoint) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [verify_efficient_fragment_values](#verify_efficient_fragment_values) | 受け取った断片を使う前に応答内容や値の対応を点検したい | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |

## advance_efficient_proposal_status

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Retain the latest consistent status for the same transaction and proposal.

~~~python
advance_efficient_proposal_status(previous: EfficientProposalStatus, incoming: EfficientProposalStatus) -> EfficientProposalStatus
~~~

**呼び出し方 / Call** `advance_efficient_proposal_status(previous, incoming)`

**戻り値 / Returns** `EfficientProposalStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## assemble_efficient_blob

**使う場面 / When to use**　分割転送した素材を受信側で復元したい。

**得られるもの / Outcome**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~python
assemble_efficient_blob(blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...], max_blob_bytes: int, max_chunks: int) -> ByteSequence
~~~

**呼び出し方 / Call** `assemble_efficient_blob(blob, chunks, max_blob_bytes, max_chunks)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange-pair.py#L25)

## BoundInventoryInspection

**使う場面 / When to use**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの / Outcome**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
BoundInventoryInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) · [inspect_bound_inventory](exchange.md#inspect_bound_inventory) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) · [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129)

## check_efficient_proposal_resources

**使う場面 / When to use**　変更を採用する前に必要な素材がそろっているか知りたい。

**得られるもの / Outcome**　提案に必要なリソースを照合し、取得すべき項目を特定できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Check exact local resources and native members without publishing or staging state.

~~~python
check_efficient_proposal_resources(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection], local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits) -> EfficientProposalResources
~~~

**呼び出し方 / Call** `check_efficient_proposal_resources(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_blobs, limits)`

**戻り値 / Returns** `EfficientProposalResources`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L342)

## EfficientBlobChunk

**使う場面 / When to use**　分割して届いた素材の断片を点検したい。

**得られるもの / Outcome**　チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientBlobChunk
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `chunk_sha256: str` | — |
| `chunk: ByteSequence` | — |

**この型を使う操作 / Used by** [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452)

## EfficientBlobRequest

**使う場面 / When to use**　大きな素材のどのバイト範囲を相手が要求しているか知りたい。

**得られるもの / Outcome**　Blob要求に基づき、送信対象の範囲を決められる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientBlobRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `blob: ArtifactIdentity` | — |
| `offset: int` | — |
| `byte_length: int` | — |

**この型を使う操作 / Used by** [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) · [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) · [read_blob_range](exchange.md#read_blob_range)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442)

## EfficientCheckpointRecord

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientCheckpointRecord
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: str` | — |
| `bytes: ByteSequence` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10)

## EfficientCheckpointStorage

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientCheckpointStorage
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence) -> EfficientCheckpointWrite` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 Atomically compare the revision and durably replace the full checkpoint. |

**この型を使う操作 / Used by** [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) · [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientCheckpointWrite
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `state: Literal['saved', 'conflict', 'unknown']` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |

**この型を使う操作 / Used by** [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) · [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16)

## EfficientCommitHost

**使う場面 / When to use**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの / Outcome**　トランザクションと確定結果を保持して、再送された要求を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

In-memory reference host for one project and authenticated caller/service scope.

~~~python
EfficientCommitHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None` | — |
| `current(self) -> BoundInventoryInspection` | 差分を確定する基準となる、ホストの現在の目録を取得する。 |
| `recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt` | 以前の確定要求の受領記録を照会し、返信が届かなかった場合の状態を確認する。 Absence is unknown and does not authorize a retry with a new key. |
| `checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_receipts: int, max_transactions: int, namespace: str, active: BoundInventoryInspection) -> tuple['EfficientCommitHost', EfficientTransactionStore]` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |
| `commit(self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str, host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool]) -> EfficientCommitReceipt` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 The synchronous host check must re-evaluate authority and current dependencies. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientCommitReceipt
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `commit_key: str` | — |
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostic: CommitDiagnostic \| Literal['outcome-unknown'] \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18)

## EfficientCommitRequest

**使う場面 / When to use**　編集案を確定するよう要求されたホストで内容を点検したい。

**得られるもの / Outcome**　コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientCommitRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `idempotency_key: str` | — |

**この型を使う操作 / Used by** [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) · [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) · [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608)

## EfficientCommitResult

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientCommitResult
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**この型を使う操作 / Used by** [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618)

## EfficientFragmentRequest

**使う場面 / When to use**　譜面から相手が指定した部分だけを返したい。

**得られるもの / Outcome**　断片を選ぶ条件と要求の対象を把握できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientFragmentRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `inventory: ArtifactIdentity` | — |
| `max_bytes: int` | — |
| `include_declared_dependencies: bool` | — |
| `selectors: tuple[FragmentSelector, ...]` | — |

**この型を使う操作 / Used by** [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633)

## EfficientFragmentResponse

**使う場面 / When to use**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの / Outcome**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientFragmentResponse
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `entry_count: int` | — |
| `omission_count: int` | — |
| `selection_complete: bool` | — |
| `reported_dependency_closure: str` | — |

**この型を使う操作 / Used by** [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803)

## EfficientInventoryRequest

**使う場面 / When to use**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの / Outcome**　受信した目録要求の内容を確認して応答の作成に使える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientInventoryRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `project_id: str` | — |
| `inventory_sha256: str \| None` | — |
| `limits: Mapping[str, int]` | — |

**この型を使う操作 / Used by** [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31)

## EfficientProposalInspection

**使う場面 / When to use**　曲への変更案を共同制作者と交換したい。

**得られるもの / Outcome**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientProposalInspection
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) · [make_efficient_proposal](exchange.md#make_efficient_proposal)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034)

## EfficientProposalResources

**使う場面 / When to use**　変更を採用する前に必要な素材がそろっているか知りたい。

**得られるもの / Outcome**　提案に必要なリソースを照合し、取得すべき項目を特定できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientProposalResources
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `proposal_identity: ArtifactIdentity` | — |
| `state: Literal['waiting-resources', 'local-checks-passed']` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |

**この型を使う操作 / Used by** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399)

## EfficientProposalStatus

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientProposalStatus
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) · [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532)

## EfficientStatusDiagnostic

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientStatusDiagnostic
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `path: str \| None` | — |
| `pointer: str \| None` | — |

**この型を使う操作 / Used by** [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524)

## EfficientTransactionRequest

**使う場面 / When to use**　以前の編集トランザクションの状態を照会したい。

**得られるもの / Outcome**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientTransactionRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `operation: Literal['statusRequest', 'discard']` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |

**この型を使う操作 / Used by** [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493)

## EfficientTransactionSnapshot

**使う場面 / When to use**　以前の編集トランザクションの状態を照会したい。

**得られるもの / Outcome**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
EfficientTransactionSnapshot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `transaction_id: str` | — |
| `proposal: ArtifactIdentity` | — |
| `sequence: int` | — |
| `phase: Phase` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `reason: str \| None` | — |

**この型を使う操作 / Used by** [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18)

## EfficientTransactionStore

**使う場面 / When to use**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの / Outcome**　トランザクションと確定結果を保持して、再送された要求を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

In-memory retention for one authenticated caller/service namespace.

~~~python
EfficientTransactionStore
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, max_transactions: int, namespace: str \| None=None) -> None` | — |
| `retain(self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | 提案と事前点検結果を保管し、以後の照会に使う状態を得る。 |
| `query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | 事前点検をやり直した結果でトランザクションの状態を更新する。 |
| `accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | ホストが権限と編集範囲を確認した提案を受理する。 Host-only transition after independent scope, semantic and authority checks. |
| `end(self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str) -> EfficientTransactionSnapshot` | トランザクションに終了状態とその理由を記録する。 |
| `apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool` | 受理済みの提案をホスト側の同期処理で反映する。 Host boundary for synchronous in-memory publication of an accepted result. |
| `snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]` | 保持中のトランザクションの状態を一覧にする。 |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 Export a storage checkpoint for this host-assigned namespace. |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_transactions: int, namespace: str) -> 'EfficientTransactionStore'` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 Restore all records or fail without returning a partial store. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## FragmentSelector

**使う場面 / When to use**　譜面から相手が指定した部分だけを返したい。

**得られるもの / Outcome**　断片を選ぶ条件と要求の対象を把握できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
FragmentSelector
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `purpose: str` | — |
| `entity: Mapping[str, str] \| None` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624)

## FullProjectInventory

**使う場面 / When to use**　転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。

**得られるもの / Outcome**　パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

A full-project transfer with its original package.

~~~python
FullProjectInventory
~~~

**この型を使う操作 / Used by** [make_full_project_inventory](exchange.md#make_full_project_inventory)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168)

## inspect_bound_inventory

**使う場面 / When to use**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの / Outcome**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify a BoundInventory record and inspect its declared file closure.

~~~python
inspect_bound_inventory(source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**呼び出し方 / Call** `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes, local_members)`

**戻り値 / Returns** `BoundInventoryInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4070)

## inspect_efficient_blob_chunk

**使う場面 / When to use**　分割して届いた素材の断片を点検したい。

**得られるもの / Outcome**　チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a response against an already inspected request.

~~~python
inspect_efficient_blob_chunk(source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest) -> EfficientBlobChunk
~~~

**呼び出し方 / Call** `inspect_efficient_blob_chunk(source, max_message_bytes, request)`

**戻り値 / Returns** `EfficientBlobChunk`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4218)

## inspect_efficient_blob_request

**使う場面 / When to use**　大きな素材のどのバイト範囲を相手が要求しているか知りたい。

**得られるもの / Outcome**　Blob要求に基づき、送信対象の範囲を決められる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a bounded half-open request without obtaining any bytes.

~~~python
inspect_efficient_blob_request(source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobRequest
~~~

**呼び出し方 / Call** `inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)`

**戻り値 / Returns** `EfficientBlobRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4214)

## inspect_efficient_commit_request

**使う場面 / When to use**　編集案を確定するよう要求されたホストで内容を点検したい。

**得られるもの / Outcome**　コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a commit request without applying it.

~~~python
inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest
~~~

**呼び出し方 / Call** `inspect_efficient_commit_request(source, max_message_bytes)`

**戻り値 / Returns** `EfficientCommitRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_commit_result

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

~~~python
inspect_efficient_commit_result(source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str) -> EfficientCommitResult
~~~

**呼び出し方 / Call** `inspect_efficient_commit_result(source, max_message_bytes, request, expected_result_sha256)`

**戻り値 / Returns** `EfficientCommitResult`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## inspect_efficient_fragment_request

**使う場面 / When to use**　譜面から相手が指定した部分だけを返したい。

**得られるもの / Outcome**　断片を選ぶ条件と要求の対象を把握できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect selector syntax and bounds without resolving documents or entities.

~~~python
inspect_efficient_fragment_request(source: bytes | bytearray, max_message_bytes: int, max_selectors: int) -> EfficientFragmentRequest
~~~

**呼び出し方 / Call** `inspect_efficient_fragment_request(source, max_message_bytes, max_selectors)`

**戻り値 / Returns** `EfficientFragmentRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3958)

## inspect_efficient_fragment_response

**使う場面 / When to use**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの / Outcome**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect response coverage and inventory bindings, retaining the original envelope.

~~~python
inspect_efficient_fragment_response(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection) -> EfficientFragmentResponse
~~~

**呼び出し方 / Call** `inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)`

**戻り値 / Returns** `EfficientFragmentResponse`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3976)

## inspect_efficient_inventory_request

**使う場面 / When to use**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの / Outcome**　受信した目録要求の内容を確認して応答の作成に使える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a bounded inventory request and preserve its exact input bytes.

~~~python
inspect_efficient_inventory_request(source: bytes | bytearray, max_byte_length: int) -> EfficientInventoryRequest
~~~

**呼び出し方 / Call** `inspect_efficient_inventory_request(source, max_byte_length)`

**戻り値 / Returns** `EfficientInventoryRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_inventory_response

**使う場面 / When to use**　プロジェクトの目録を受け取った側で対象を確認したい。

**得られるもの / Outcome**　応答に宣言された転送対象を取得し、素材の取得に進める。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect an inventory publication and keep the complete envelope bytes.

~~~python
inspect_efficient_inventory_response(source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**呼び出し方 / Call** `inspect_efficient_inventory_response(source, max_message_bytes, max_inventory_bytes, local_members)`

**戻り値 / Returns** `BoundInventoryInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3951)

## inspect_efficient_proposal

**使う場面 / When to use**　曲への変更案を共同制作者と交換したい。

**得られるもの / Outcome**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a propose message without staging or applying its proposal.

~~~python
inspect_efficient_proposal(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection]=(), local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None=None) -> EfficientProposalInspection
~~~

**呼び出し方 / Call** `inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_documents)`

**戻り値 / Returns** `EfficientProposalInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L337)

## inspect_efficient_proposal_status

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a wire status without changing the caller's retained view.

~~~python
inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus
~~~

**呼び出し方 / Call** `inspect_efficient_proposal_status(source, max_message_bytes)`

**戻り値 / Returns** `EfficientProposalStatus`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_transaction_request

**使う場面 / When to use**　以前の編集トランザクションの状態を照会したい。

**得られるもの / Outcome**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a read or discard request without changing the transaction store.

~~~python
inspect_efficient_transaction_request(source: bytes | bytearray, max_message_bytes: int, operation: Literal['statusRequest', 'discard']) -> EfficientTransactionRequest
~~~

**呼び出し方 / Call** `inspect_efficient_transaction_request(source, max_message_bytes, operation)`

**戻り値 / Returns** `EfficientTransactionRequest`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## InventoryBindingEvidence

**使う場面 / When to use**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの / Outcome**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
InventoryBindingEvidence
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `asset_id: str` | — |
| `status: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120)

## InventoryMember

**使う場面 / When to use**　転送リストの各素材について何を用意するか決めたい。

**得られるもの / Outcome**　メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
InventoryMember
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `path: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |
| `media_type: str` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103)

## InventoryMemberAvailability

**使う場面 / When to use**　転送リストの各素材について何を用意するか決めたい。

**得られるもの / Outcome**　メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Verify a standalone BoundInventory record and inspect its declared file closure.

~~~python
InventoryMemberAvailability
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `path: str` | — |
| `status: InventoryMemberStatus` | — |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114)

## make_efficient_blob_chunk

**使う場面 / When to use**　大きな素材の必要箇所だけを送信したい。

**得られるもの / Outcome**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Author a local blobChunk response from an exact, caller-supplied blob.

~~~python
make_efficient_blob_chunk(request: EfficientBlobRequest, original: ByteSequence, message_id: str, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## make_efficient_commit_result

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Serialize and validate an explicitly supplied outcome without applying the request.

~~~python
make_efficient_commit_result(request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str, outcome: Literal['applied', 'not-applied', 'unknown'], diagnostics: tuple[EfficientStatusDiagnostic, ...]=(), result_inventory_sha256: str | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `make_efficient_commit_result(request, message_id, max_message_bytes, expected_result_sha256, outcome, diagnostics, result_inventory_sha256)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## make_efficient_proposal

**使う場面 / When to use**　曲への変更案を共同制作者と交換したい。

**得られるもの / Outcome**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Bind explicit write scopes to two closed 5.4 snapshots and author a propose message.

~~~python
make_efficient_proposal(base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *, max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int) -> EfficientProposalInspection
~~~

**呼び出し方 / Call** `make_efficient_proposal(base_source, result_source, intent, limits, max_proposal_bytes=max_proposal_bytes, max_inventory_bytes=max_inventory_bytes, max_record_bytes=max_record_bytes, max_message_bytes=max_message_bytes)`

**戻り値 / Returns** `EfficientProposalInspection`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L329)

## make_efficient_proposal_status

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Serialize a wire state, excluding local host-pending evidence.

~~~python
make_efficient_proposal_status(snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int, in_reply_to: str | None=None, diagnostic_code: str | None=None) -> ByteSequence
~~~

**呼び出し方 / Call** `make_efficient_proposal_status(snapshot, message_id, max_message_bytes, in_reply_to, diagnostic_code)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## make_full_project_inventory

**使う場面 / When to use**　転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。

**得られるもの / Outcome**　パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

~~~python
make_full_project_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> FullProjectInventory
~~~

**呼び出し方 / Call** `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**戻り値 / Returns** `FullProjectInventory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4057)

## make_musical_snapshot_inventory

**使う場面 / When to use**　生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。

**得られるもの / Outcome**　対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

~~~python
make_musical_snapshot_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> ProjectTransferInventory
~~~

**呼び出し方 / Call** `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**戻り値 / Returns** `ProjectTransferInventory`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4008)

## ProjectTransferInventory

**使う場面 / When to use**　生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。

**得られるもの / Outcome**　対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

~~~python
ProjectTransferInventory
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `project: OstfpInspection` | — |
| `inventory: BoundInventoryInspection` | — |

**この型を使う操作 / Used by** [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162)

## read_blob_range

**使う場面 / When to use**　大きな素材の必要箇所だけを送信したい。

**得られるもの / Outcome**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Serve one Efficient Exchange range through the host's authorized resolver.

~~~python
read_blob_range(source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None], *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `read_blob_range(source, message_id, resolve, max_blob_bytes=max_blob_bytes, max_chunk_bytes=max_chunk_bytes, max_message_bytes=max_message_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange-pair.py#L49)

## reconstruct_efficient_blob_recipe

**使う場面 / When to use**　分割転送した素材を受信側で復元したい。

**得られるもの / Outcome**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Reconstruct exact output bytes from a recipe and explicitly supplied immutable sources.

~~~python
reconstruct_efficient_blob_recipe(source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int, local_blobs: Mapping[str, ByteSequence]) -> ByteSequence
~~~

**呼び出し方 / Call** `reconstruct_efficient_blob_recipe(source, max_recipe_bytes, max_output_bytes, max_segments, local_blobs)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L4261)

## resolve_efficient_fragment

**使う場面 / When to use**　断片要求に対し、手元の資料から該当部分を探したい。

**得られるもの / Outcome**　セレクターで参照された部分を解決し、応答を用意する材料にできる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Build bounded fragment payload bytes from supplied, identity-checked local documents.

~~~python
resolve_efficient_fragment(request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence], max_payload_bytes: int) -> ByteSequence
~~~

**呼び出し方 / Call** `resolve_efficient_fragment(request, inventory, local_documents, max_payload_bytes)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L3967)

## restore_efficient_blob_chunk

**使う場面 / When to use**　転送されたチャンクの内容をバイト列として利用したい。

**得られるもの / Outcome**　受け取った断片からデータを取り出して再構成に回せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Restore a retained chunk by checking its original request and reply again.

~~~python
restore_efficient_blob_chunk(request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobChunk
~~~

**呼び出し方 / Call** `restore_efficient_blob_chunk(request_bytes, reply_bytes, max_message_bytes, max_chunk_bytes)`

**戻り値 / Returns** `EfficientBlobChunk`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange-pair.py#L24)

## save_efficient_checkpoint

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Never resubmit a write after an uncertain storage failure.

~~~python
save_efficient_checkpoint(storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None, data: ByteSequence, max_bytes: int) -> EfficientCheckpointWrite
~~~

**呼び出し方 / Call** `save_efficient_checkpoint(storage, namespace, expected_revision, data, max_bytes)`

**戻り値 / Returns** `EfficientCheckpointWrite`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## SqliteEfficientCheckpointStorage

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~python
SqliteEfficientCheckpointStorage
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, path: str \| Path, max_bytes: int) -> None` | — |
| `close(self) -> None` | 利用が終わったSQLite保存先との接続を閉じる。 |
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence, operation_id: str \| None=None) -> EfficientCheckpointWrite` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 Save by revision, optionally storing an operation receipt in the same transaction. |
| `read_save_receipt(self, namespace: str, expected_revision: str \| None, data: ByteSequence \| ArtifactIdentity, operation_id: str) -> EfficientCheckpointWrite \| None` | Read an original save receipt by proposed bytes or their retained exact identity. |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L12) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## verify_efficient_fragment_values

**使う場面 / When to use**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの / Outcome**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Return response inspection and per-entry evidence against supplied pinned documents.

~~~python
verify_efficient_fragment_values(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence]) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]
~~~

**呼び出し方 / Call** `verify_efficient_fragment_values(source, max_message_bytes, request, inventory, local_documents)`

**戻り値 / Returns** `tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)
