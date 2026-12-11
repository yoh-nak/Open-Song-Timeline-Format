<a id="python--exchange-changes-and-persist-transactions"></a>
# Python · 差分を交換してトランザクションを保存する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/exchange.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/exchange.md)



差分を交換してトランザクションを保存する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [advance_efficient_proposal_status](#advance_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [assemble_efficient_blob](#assemble_efficient_blob) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [BoundInventoryInspection](#boundinventoryinspection) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [check_efficient_proposal_resources](#check_efficient_proposal_resources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientBlobChunk](#efficientblobchunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [EfficientBlobRequest](#efficientblobrequest) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCommitHost](#efficientcommithost) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [EfficientCommitReceipt](#efficientcommitreceipt) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientCommitRequest](#efficientcommitrequest) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [EfficientCommitResult](#efficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientFragmentRequest](#efficientfragmentrequest) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [EfficientFragmentResponse](#efficientfragmentresponse) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [EfficientInventoryRequest](#efficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [EfficientProposalInspection](#efficientproposalinspection) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [EfficientProposalResources](#efficientproposalresources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientProposalStatus](#efficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientStatusDiagnostic](#efficientstatusdiagnostic) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [EfficientTransactionRequest](#efficienttransactionrequest) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionStore](#efficienttransactionstore) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [FragmentSelector](#fragmentselector) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [FullProjectInventory](#fullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [inspect_bound_inventory](#inspect_bound_inventory) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspect_efficient_blob_chunk](#inspect_efficient_blob_chunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [inspect_efficient_blob_request](#inspect_efficient_blob_request) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [inspect_efficient_commit_request](#inspect_efficient_commit_request) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [inspect_efficient_commit_result](#inspect_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [inspect_efficient_fragment_request](#inspect_efficient_fragment_request) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [inspect_efficient_fragment_response](#inspect_efficient_fragment_response) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [inspect_efficient_inventory_request](#inspect_efficient_inventory_request) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [inspect_efficient_inventory_response](#inspect_efficient_inventory_response) | プロジェクトの目録を受け取った側で対象を確認したい。 | 応答に宣言された転送対象を取得し、素材の取得に進める。 |
| [inspect_efficient_proposal](#inspect_efficient_proposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [inspect_efficient_proposal_status](#inspect_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [inspect_efficient_transaction_request](#inspect_efficient_transaction_request) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [InventoryBindingEvidence](#inventorybindingevidence) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [InventoryMember](#inventorymember) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [InventoryMemberAvailability](#inventorymemberavailability) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [make_efficient_blob_chunk](#make_efficient_blob_chunk) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [make_efficient_commit_result](#make_efficient_commit_result) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [make_efficient_proposal](#make_efficient_proposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [make_efficient_proposal_status](#make_efficient_proposal_status) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [make_full_project_inventory](#make_full_project_inventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [make_musical_snapshot_inventory](#make_musical_snapshot_inventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [ProjectTransferInventory](#projecttransferinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [read_blob_range](#read_blob_range) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [reconstruct_efficient_blob_recipe](#reconstruct_efficient_blob_recipe) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [resolve_efficient_fragment](#resolve_efficient_fragment) | 断片要求に対し、手元の資料から該当部分を探したい。 | セレクターで参照された部分を解決し、応答を用意する材料にできる。 |
| [restore_efficient_blob_chunk](#restore_efficient_blob_chunk) | 転送されたチャンクの内容をバイト列として利用したい。 | 受け取った断片からデータを取り出して再構成に回せる。 |
| [save_efficient_checkpoint](#save_efficient_checkpoint) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [verify_efficient_fragment_values](#verify_efficient_fragment_values) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |

## advance_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#advance_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#advance_efficient_proposal_status)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

同じ取引と提案の最新の一貫した状態を維持する。

~~~python
advance_efficient_proposal_status(previous: EfficientProposalStatus, incoming: EfficientProposalStatus) -> EfficientProposalStatus
~~~

**呼び出し方** `advance_efficient_proposal_status(previous, incoming)`

**戻り値** `EfficientProposalStatus`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1566) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## assemble_efficient_blob

[EN](../../../../en/sdk/reference/python/exchange.md#assemble_efficient_blob) · [ES](../../../../es/sdk/reference/python/exchange.md#assemble_efficient_blob) · [ZH](../../../../zh/sdk/reference/python/exchange.md#assemble_efficient_blob)

**使う場面**　分割転送した素材を受信側で復元したい。

**得られるもの**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

検査された部品を組み合わせるのは、正確なカバーと全ブロブの検証の後にのみ。

~~~python
assemble_efficient_blob(blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...], max_blob_bytes: int, max_chunks: int) -> ByteSequence
~~~

**呼び出し方** `assemble_efficient_blob(blob, chunks, max_blob_bytes, max_chunks)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L511) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange-pair.py#L25)

## BoundInventoryInspection

[EN](../../../../en/sdk/reference/python/exchange.md#boundinventoryinspection) · [ES](../../../../es/sdk/reference/python/exchange.md#boundinventoryinspection) · [ZH](../../../../zh/sdk/reference/python/exchange.md#boundinventoryinspection)

**使う場面**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
BoundInventoryInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources) · [inspect_bound_inventory](exchange.md#inspect_bound_inventory) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [inspect_efficient_inventory_response](exchange.md#inspect_efficient_inventory_response) · [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L129)

## check_efficient_proposal_resources

[EN](../../../../en/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [ES](../../../../es/sdk/reference/python/exchange.md#check_efficient_proposal_resources) · [ZH](../../../../zh/sdk/reference/python/exchange.md#check_efficient_proposal_resources)

**使う場面**　変更を採用する前に必要な素材がそろっているか知りたい。

**得られるもの**　提案に必要なリソースを照合し、取得すべき項目を特定できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

正確な地元の資源や先住民を公開したり、ステージを表示したりすることなくチェックします。

~~~python
check_efficient_proposal_resources(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection], local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits) -> EfficientProposalResources
~~~

**呼び出し方** `check_efficient_proposal_resources(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_blobs, limits)`

**戻り値** `EfficientProposalResources`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1406) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L429)

## EfficientBlobChunk

[EN](../../../../en/sdk/reference/python/exchange.md#efficientblobchunk) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientblobchunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientblobchunk)

**使う場面**　分割して届いた素材の断片を点検したい。

**得られるもの**　チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientBlobChunk
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `chunk_sha256: str` | — |
| `chunk: ByteSequence` | — |

**この型を使う操作** [assemble_efficient_blob](exchange.md#assemble_efficient_blob) · [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [restore_efficient_blob_chunk](exchange.md#restore_efficient_blob_chunk)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L452)

## EfficientBlobRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientblobrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientblobrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientblobrequest)

**使う場面**　大きな素材のどのバイト範囲を相手が要求しているか知りたい。

**得られるもの**　Blob要求に基づき、送信対象の範囲を決められる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientBlobRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `blob: ArtifactIdentity` | — |
| `offset: int` | — |
| `byte_length: int` | — |

**この型を使う操作** [inspect_efficient_blob_chunk](exchange.md#inspect_efficient_blob_chunk) · [inspect_efficient_blob_request](exchange.md#inspect_efficient_blob_request) · [make_efficient_blob_chunk](exchange.md#make_efficient_blob_chunk) · [read_blob_range](exchange.md#read_blob_range)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L442)

## EfficientCheckpointRecord

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointrecord) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointrecord)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientCheckpointRecord
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: str` | — |
| `bytes: ByteSequence` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L10)

## EfficientCheckpointStorage

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointstorage)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientCheckpointStorage
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence) -> EfficientCheckpointWrite` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 原子的に修正を比較し、完全なチェックポイントを永久に置き換える。 |

**この型を使う操作** [adopt_draft_dsp_fallback_replacement](generation.md#adopt_draft_dsp_fallback_replacement) · [adopt_draft_generation_candidate](generation.md#adopt_draft_generation_candidate) · [adopt_draft_render_replacement_candidate](generation.md#adopt_draft_render_replacement_candidate) · [commit_generation_provider_candidate](generation.md#commit_generation_provider_candidate) · [commit_generation_provider_job_state](generation.md#commit_generation_provider_job_state)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L22) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcheckpointwrite) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcheckpointwrite)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientCheckpointWrite
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `state: Literal['saved', 'conflict', 'unknown']` | — |
| `revision: str \| None` | — |
| `reconciled: bool` | — |

**この型を使う操作** [save_efficient_checkpoint](exchange.md#save_efficient_checkpoint) · [save_generation_provider_checkpoint](generation.md#save_generation_provider_checkpoint)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L16)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommithost) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommithost)

**使う場面**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの**　トランザクションと確定結果を保持して、再送された要求を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

メモリ内の参照ホストは1つのプロジェクトと認証された通話者/サービス範囲です。

~~~python
EfficientCommitHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, initial: BoundInventoryInspection, max_receipts: int) -> None` | — |
| `current(self) -> BoundInventoryInspection` | 差分を確定する基準となる、ホストの現在の目録を取得する。 |
| `recover(self, transaction_id: str, proposal_sha256: str, commit_key: str) -> EfficientCommitReceipt` | 以前の確定要求の受領記録を照会し、返信が届かなかった場合の状態を確認する。 欠席は不明であり、新しいキーで退会を許可しません。 |
| `checkpoint(self, transactions: EfficientTransactionStore, max_bytes: int) -> ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_receipts: int, max_transactions: int, namespace: str, active: BoundInventoryInspection) -> tuple['EfficientCommitHost', EfficientTransactionStore]` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |
| `commit(self, transactions: EfficientTransactionStore, proposal: EfficientProposalInspection, commit_key: str, host_check: Callable[[BoundInventoryInspection, BoundInventoryInspection], bool]) -> EfficientCommitReceipt` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 同期ホストチェックは、権威と現在の依存を再評価する必要があります。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L45) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitreceipt) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitreceipt) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitreceipt)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientCommitReceipt
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `commit_key: str` | — |
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostic: CommitDiagnostic \| Literal['outcome-unknown'] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_commit.py#L18)

## EfficientCommitRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitrequest)

**使う場面**　編集案を確定するよう要求されたホストで内容を点検したい。

**得られるもの**　コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientCommitRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |
| `idempotency_key: str` | — |

**この型を使う操作** [inspect_efficient_commit_request](exchange.md#inspect_efficient_commit_request) · [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result) · [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1608)

## EfficientCommitResult

[EN](../../../../en/sdk/reference/python/exchange.md#efficientcommitresult) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientcommitresult) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientcommitresult)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientCommitResult
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `outcome: Literal['applied', 'not-applied', 'unknown']` | — |
| `result_inventory_sha256: str \| None` | — |
| `diagnostics: tuple[EfficientStatusDiagnostic, ...]` | — |

**この型を使う操作** [inspect_efficient_commit_result](exchange.md#inspect_efficient_commit_result)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1618)

## EfficientFragmentRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientfragmentrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientfragmentrequest)

**使う場面**　譜面から相手が指定した部分だけを返したい。

**得られるもの**　断片を選ぶ条件と要求の対象を把握できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientFragmentRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `inventory: ArtifactIdentity` | — |
| `max_bytes: int` | — |
| `include_declared_dependencies: bool` | — |
| `selectors: tuple[FragmentSelector, ...]` | — |

**この型を使う操作** [inspect_efficient_fragment_request](exchange.md#inspect_efficient_fragment_request) · [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [resolve_efficient_fragment](exchange.md#resolve_efficient_fragment) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L633)

## EfficientFragmentResponse

[EN](../../../../en/sdk/reference/python/exchange.md#efficientfragmentresponse) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientfragmentresponse)

**使う場面**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientFragmentResponse
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `entry_count: int` | — |
| `omission_count: int` | — |
| `selection_complete: bool` | — |
| `reported_dependency_closure: str` | — |

**この型を使う操作** [inspect_efficient_fragment_response](exchange.md#inspect_efficient_fragment_response) · [verify_efficient_fragment_values](exchange.md#verify_efficient_fragment_values)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L803)

## EfficientInventoryRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficientinventoryrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientinventoryrequest)

**使う場面**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの**　受信した目録要求の内容を確認して応答の作成に使える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientInventoryRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `project_id: str` | — |
| `inventory_sha256: str \| None` | — |
| `limits: Mapping[str, int]` | — |

**この型を使う操作** [inspect_efficient_inventory_request](exchange.md#inspect_efficient_inventory_request)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L31)

## EfficientProposalInspection

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalinspection) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalinspection) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalinspection)

**使う場面**　曲への変更案を共同制作者と交換したい。

**得られるもの**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientProposalInspection
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [inspect_efficient_proposal](exchange.md#inspect_efficient_proposal) · [make_efficient_proposal](exchange.md#make_efficient_proposal)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1034)

## EfficientProposalResources

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalresources) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalresources) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalresources)

**使う場面**　変更を採用する前に必要な素材がそろっているか知りたい。

**得られるもの**　提案に必要なリソースを照合し、取得すべき項目を特定できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientProposalResources
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `proposal_identity: ArtifactIdentity` | — |
| `state: Literal['waiting-resources', 'local-checks-passed']` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `document_scopes: tuple[tuple[str, str], ...]` | — |

**この型を使う操作** [check_efficient_proposal_resources](exchange.md#check_efficient_proposal_resources)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1399)

## EfficientProposalStatus

[EN](../../../../en/sdk/reference/python/exchange.md#efficientproposalstatus) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientproposalstatus) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientproposalstatus)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientProposalStatus
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [advance_efficient_proposal_status](exchange.md#advance_efficient_proposal_status) · [inspect_efficient_proposal_status](exchange.md#inspect_efficient_proposal_status)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1532)

## EfficientStatusDiagnostic

[EN](../../../../en/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [ES](../../../../es/sdk/reference/python/exchange.md#efficientstatusdiagnostic) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficientstatusdiagnostic)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientStatusDiagnostic
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `code: str` | — |
| `message: str` | — |
| `path: str \| None` | — |
| `pointer: str \| None` | — |

**この型を使う操作** [make_efficient_commit_result](exchange.md#make_efficient_commit_result)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1524)

## EfficientTransactionRequest

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionrequest) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionrequest)

**使う場面**　以前の編集トランザクションの状態を照会したい。

**得られるもの**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientTransactionRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `operation: Literal['statusRequest', 'discard']` | — |
| `message_id: str` | — |
| `in_reply_to: str \| None` | — |
| `transaction_id: str` | — |
| `proposal_sha256: str` | — |

**この型を使う操作** [inspect_efficient_transaction_request](exchange.md#inspect_efficient_transaction_request)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1493)

## EfficientTransactionSnapshot

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionsnapshot) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionsnapshot)

**使う場面**　以前の編集トランザクションの状態を照会したい。

**得られるもの**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
EfficientTransactionSnapshot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `transaction_id: str` | — |
| `proposal: ArtifactIdentity` | — |
| `sequence: int` | — |
| `phase: Phase` | — |
| `missing_blobs: tuple[ArtifactIdentity, ...]` | — |
| `reason: str \| None` | — |

**この型を使う操作** [make_efficient_proposal_status](exchange.md#make_efficient_proposal_status)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L18)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/python/exchange.md#efficienttransactionstore) · [ES](../../../../es/sdk/reference/python/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/python/exchange.md#efficienttransactionstore)

**使う場面**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの**　トランザクションと確定結果を保持して、再送された要求を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

メモリ内保留 1 つの認証された呼び出し/サービス名スペース。

~~~python
EfficientTransactionStore
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, max_transactions: int, namespace: str \| None=None) -> None` | — |
| `retain(self, proposal: EfficientProposalInspection, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | 提案と事前点検結果を保管し、以後の照会に使う状態を得る。 |
| `query(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `query_digest(self, transaction_id: str, proposal_sha256: str) -> EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `refresh(self, transaction_id: str, preflight: EfficientProposalResources) -> EfficientTransactionSnapshot` | 事前点検をやり直した結果でトランザクションの状態を更新する。 |
| `accept(self, transaction_id: str, proposal: ArtifactIdentity) -> EfficientTransactionSnapshot` | ホストが権限と編集範囲を確認した提案を受理する。 ホストは独立した範囲、セマンティックおよび権威チェックの後に移行のみです。 |
| `end(self, transaction_id: str, proposal: ArtifactIdentity, phase: Terminal, reason: str) -> EfficientTransactionSnapshot` | トランザクションに終了状態とその理由を記録する。 |
| `apply_accepted(self, transaction_id: str, proposal: ArtifactIdentity, publish: Callable[[], None]) -> bool` | 受理済みの提案をホスト側の同期処理で反映する。 ホストは、受け入れられた結果の同期メモリ公開のための制限です。 |
| `snapshots(self) -> tuple[EfficientTransactionSnapshot, ...]` | 保持中のトランザクションの状態を一覧にする。 |
| `checkpoint(self, max_bytes: int) -> ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 このホストに割り当てられた名称スペースのためのストレージチェックポイントを輸出します。 |
| `@classmethod restore(cls, source: bytes \| bytearray, max_bytes: int, max_transactions: int, namespace: str) -> 'EfficientTransactionStore'` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 すべてのレコードを復元するか、一部ストアを返すことなく失敗する。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L27) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage)

## FragmentSelector

[EN](../../../../en/sdk/reference/python/exchange.md#fragmentselector) · [ES](../../../../es/sdk/reference/python/exchange.md#fragmentselector) · [ZH](../../../../zh/sdk/reference/python/exchange.md#fragmentselector)

**使う場面**　譜面から相手が指定した部分だけを返したい。

**得られるもの**　断片を選ぶ条件と要求の対象を把握できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
FragmentSelector
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `id: str` | — |
| `document_path: str` | — |
| `pointer: str` | — |
| `purpose: str` | — |
| `entity: Mapping[str, str] \| None` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L624)

## FullProjectInventory

[EN](../../../../en/sdk/reference/python/exchange.md#fullprojectinventory) · [ES](../../../../es/sdk/reference/python/exchange.md#fullprojectinventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#fullprojectinventory)

**使う場面**　転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。

**得られるもの**　パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

オリジナルのパッケージでプロジェクト転送。

~~~python
FullProjectInventory
~~~

**この型を使う操作** [make_full_project_inventory](exchange.md#make_full_project_inventory)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L168)

## inspect_bound_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_bound_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_bound_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_bound_inventory)

**使う場面**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

BoundInventory レコードを確認し、その宣言されたファイルの閉鎖をチェックします。

~~~python
inspect_bound_inventory(source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**呼び出し方** `inspect_bound_inventory(source, max_record_bytes, max_inventory_bytes, local_members)`

**戻り値** `BoundInventoryInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L245) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4401)

## inspect_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_blob_chunk)

**使う場面**　分割して届いた素材の断片を点検したい。

**得られるもの**　チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

すでに検証された要請に対する回答を検証する。

~~~python
inspect_efficient_blob_chunk(source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest) -> EfficientBlobChunk
~~~

**呼び出し方** `inspect_efficient_blob_chunk(source, max_message_bytes, request)`

**戻り値** `EfficientBlobChunk`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L481) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4549)

## inspect_efficient_blob_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_blob_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_blob_request)

**使う場面**　大きな素材のどのバイト範囲を相手が要求しているか知りたい。

**得られるもの**　Blob要求に基づき、送信対象の範囲を決められる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

バイトを取得せずに限定半開いたリクエストをチェックします。

~~~python
inspect_efficient_blob_request(source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobRequest
~~~

**呼び出し方** `inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)`

**戻り値** `EfficientBlobRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L468) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4545)

## inspect_efficient_commit_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_commit_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_commit_request)

**使う場面**　編集案を確定するよう要求されたホストで内容を点検したい。

**得られるもの**　コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

請求書を申請せずに検証する。

~~~python
inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest
~~~

**呼び出し方** `inspect_efficient_commit_request(source, max_message_bytes)`

**戻り値** `EfficientCommitRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1632) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_commit_result

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_commit_result) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_commit_result)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

受付は、要求された取引、提案、正確に提案された結果と関連付けます。

~~~python
inspect_efficient_commit_result(source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str) -> EfficientCommitResult
~~~

**呼び出し方** `inspect_efficient_commit_result(source, max_message_bytes, request, expected_result_sha256)`

**戻り値** `EfficientCommitResult`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1640) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## inspect_efficient_fragment_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_fragment_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_fragment_request)

**使う場面**　譜面から相手が指定した部分だけを返したい。

**得られるもの**　断片を選ぶ条件と要求の対象を把握できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

文書や団体を解決することなく、セレクターの合成と境界線を検証します。

~~~python
inspect_efficient_fragment_request(source: bytes | bytearray, max_message_bytes: int, max_selectors: int) -> EfficientFragmentRequest
~~~

**呼び出し方** `inspect_efficient_fragment_request(source, max_message_bytes, max_selectors)`

**戻り値** `EfficientFragmentRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L643) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4289)

## inspect_efficient_fragment_response

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_fragment_response) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_fragment_response)

**使う場面**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

反応カバーとインベンチャーの結合をチェックし、オリジナルの包装を保存します。

~~~python
inspect_efficient_fragment_response(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection) -> EfficientFragmentResponse
~~~

**呼び出し方** `inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)`

**戻り値** `EfficientFragmentResponse`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L813) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4307)

## inspect_efficient_inventory_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_inventory_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_inventory_request)

**使う場面**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの**　受信した目録要求の内容を確認して応答の作成に使える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

限定インベストリビューションのリクエストをチェックし、その正確な入力バイトを保存します。

~~~python
inspect_efficient_inventory_request(source: bytes | bytearray, max_byte_length: int) -> EfficientInventoryRequest
~~~

**呼び出し方** `inspect_efficient_inventory_request(source, max_byte_length)`

**戻り値** `EfficientInventoryRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L82) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_inventory_response

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_inventory_response) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_inventory_response)

**使う場面**　プロジェクトの目録を受け取った側で対象を確認したい。

**得られるもの**　応答に宣言された転送対象を取得し、素材の取得に進める。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

インベンチャー出版をチェックし、完全な包装バイトを保存します。

~~~python
inspect_efficient_inventory_response(source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int, local_members: Mapping[str, ByteSequence] | None=None) -> BoundInventoryInspection
~~~

**呼び出し方** `inspect_efficient_inventory_response(source, max_message_bytes, max_inventory_bytes, local_members)`

**戻り値** `BoundInventoryInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L255) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4282)

## inspect_efficient_proposal

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_proposal) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_proposal)

**使う場面**　曲への変更案を共同制作者と交換したい。

**得られるもの**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

提案のメッセージを検証し、その提案をスケジュールしたり実施したりしない。

~~~python
inspect_efficient_proposal(source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int, retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection]=(), local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None=None) -> EfficientProposalInspection
~~~

**呼び出し方** `inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes, max_inventory_bytes, retained_inventories, local_documents)`

**戻り値** `EfficientProposalInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1115) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L424)

## inspect_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_proposal_status)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

通話者の保存された視野を変更せずに線の状態をチェックします。

~~~python
inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus
~~~

**呼び出し方** `inspect_efficient_proposal_status(source, max_message_bytes)`

**戻り値** `EfficientProposalStatus`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1544) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspect_efficient_transaction_request

[EN](../../../../en/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [ES](../../../../es/sdk/reference/python/exchange.md#inspect_efficient_transaction_request) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inspect_efficient_transaction_request)

**使う場面**　以前の編集トランザクションの状態を照会したい。

**得られるもの**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

取引ストアを変更せずに読み取るか拒否するリクエストをチェックします。

~~~python
inspect_efficient_transaction_request(source: bytes | bytearray, max_message_bytes: int, operation: Literal['statusRequest', 'discard']) -> EfficientTransactionRequest
~~~

**呼び出し方** `inspect_efficient_transaction_request(source, max_message_bytes, operation)`

**戻り値** `EfficientTransactionRequest`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1502) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## InventoryBindingEvidence

[EN](../../../../en/sdk/reference/python/exchange.md#inventorybindingevidence) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorybindingevidence) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorybindingevidence)

**使う場面**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
InventoryBindingEvidence
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `document_path: str` | — |
| `resource_kind: str` | — |
| `resource_id: str` | — |
| `asset_id: str` | — |
| `status: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L120)

## InventoryMember

[EN](../../../../en/sdk/reference/python/exchange.md#inventorymember) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorymember) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorymember)

**使う場面**　転送リストの各素材について何を用意するか決めたい。

**得られるもの**　メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
InventoryMember
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `path: str` | — |
| `sha256: str` | — |
| `byte_length: int` | — |
| `media_type: str` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L103)

## InventoryMemberAvailability

[EN](../../../../en/sdk/reference/python/exchange.md#inventorymemberavailability) · [ES](../../../../es/sdk/reference/python/exchange.md#inventorymemberavailability) · [ZH](../../../../zh/sdk/reference/python/exchange.md#inventorymemberavailability)

**使う場面**　転送リストの各素材について何を用意するか決めたい。

**得られるもの**　メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

独立した BoundInventory レコードを確認し、その宣言されたファイルの閉鎖をチェックします。

~~~python
InventoryMemberAvailability
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `path: str` | — |
| `status: InventoryMemberStatus` | — |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L114)

## make_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_blob_chunk)

**使う場面**　大きな素材の必要箇所だけを送信したい。

**得られるもの**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

Author a local blobChunk response from an accurate, caller-supplied blob. 地元の blobChunkの答えを、正確に、通話者によって提供される blobから作成します。

~~~python
make_efficient_blob_chunk(request: EfficientBlobRequest, original: ByteSequence, message_id: str, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**呼び出し方** `make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L596) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_efficient_commit_result

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_commit_result) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_commit_result) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_commit_result)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

要請を申請せずに、明示的に提供された結果を真剣に確認し、確認する。

~~~python
make_efficient_commit_result(request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str, outcome: Literal['applied', 'not-applied', 'unknown'], diagnostics: tuple[EfficientStatusDiagnostic, ...]=(), result_inventory_sha256: str | None=None) -> ByteSequence
~~~

**呼び出し方** `make_efficient_commit_result(request, message_id, max_message_bytes, expected_result_sha256, outcome, diagnostics, result_inventory_sha256)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1667) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts)

## make_efficient_proposal

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_proposal) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_proposal) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_proposal)

**使う場面**　曲への変更案を共同制作者と交換したい。

**得られるもの**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

明確にスコットを2つの閉じた 5.4 スナップショットと提案メッセージの著者に結びつける。

~~~python
make_efficient_proposal(base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *, max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int) -> EfficientProposalInspection
~~~

**呼び出し方** `make_efficient_proposal(base_source, result_source, intent, limits, max_proposal_bytes=max_proposal_bytes, max_inventory_bytes=max_inventory_bytes, max_record_bytes=max_record_bytes, max_message_bytes=max_message_bytes)`

**戻り値** `EfficientProposalInspection`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L1058) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L416)

## make_efficient_proposal_status

[EN](../../../../en/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [ES](../../../../es/sdk/reference/python/exchange.md#make_efficient_proposal_status) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_efficient_proposal_status)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

ローカルホスティングの証拠を除いて、電線状態を真剣に分析する。

~~~python
make_efficient_proposal_status(snapshot: EfficientTransactionSnapshot, message_id: str, max_message_bytes: int, in_reply_to: str | None=None, diagnostic_code: str | None=None) -> ByteSequence
~~~

**呼び出し方** `make_efficient_proposal_status(snapshot, message_id, max_message_bytes, in_reply_to, diagnostic_code)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_transactions.py#L206) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## make_full_project_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#make_full_project_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#make_full_project_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_full_project_inventory)

**使う場面**　転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。

**得られるもの**　パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

固定 5.4 OSTFP のための閉鎖されたプロジェクトの効率的な交換リストを書く。

~~~python
make_full_project_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> FullProjectInventory
~~~

**呼び出し方** `make_full_project_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**戻り値** `FullProjectInventory`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L172) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4388)

## make_musical_snapshot_inventory

[EN](../../../../en/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [ES](../../../../es/sdk/reference/python/exchange.md#make_musical_snapshot_inventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#make_musical_snapshot_inventory)

**使う場面**　生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。

**得られるもの**　対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

効率的な交換取引のための既に歴史のない 5.4 スナップショットを結びつける。

~~~python
make_musical_snapshot_inventory(source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int) -> ProjectTransferInventory
~~~

**呼び出し方** `make_musical_snapshot_inventory(source, limits, max_inventory_bytes, max_record_bytes)`

**戻り値** `ProjectTransferInventory`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L181) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4339)

## ProjectTransferInventory

[EN](../../../../en/sdk/reference/python/exchange.md#projecttransferinventory) · [ES](../../../../es/sdk/reference/python/exchange.md#projecttransferinventory) · [ZH](../../../../zh/sdk/reference/python/exchange.md#projecttransferinventory)

**使う場面**　生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。

**得られるもの**　対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

~~~python
ProjectTransferInventory
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `project: OstfpInspection` | — |
| `inventory: BoundInventoryInspection` | — |

**この型を使う操作** [make_musical_snapshot_inventory](exchange.md#make_musical_snapshot_inventory)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L162)

## read_blob_range

[EN](../../../../en/sdk/reference/python/exchange.md#read_blob_range) · [ES](../../../../es/sdk/reference/python/exchange.md#read_blob_range) · [ZH](../../../../zh/sdk/reference/python/exchange.md#read_blob_range)

**使う場面**　大きな素材の必要箇所だけを送信したい。

**得られるもの**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

ホストの許可された解決策を通じて 1 つの効率的な交換範囲を提供します。

~~~python
read_blob_range(source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None], *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int) -> ByteSequence
~~~

**呼び出し方** `read_blob_range(source, message_id, resolve, max_blob_bytes=max_blob_bytes, max_chunk_bytes=max_chunk_bytes, max_message_bytes=max_message_bytes)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L575) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange-pair.py#L49)

## reconstruct_efficient_blob_recipe

[EN](../../../../en/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [ES](../../../../es/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe) · [ZH](../../../../zh/sdk/reference/python/exchange.md#reconstruct_efficient_blob_recipe)

**使う場面**　分割転送した素材を受信側で復元したい。

**得られるもの**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

レシピから正確な生産バイトを再構築し、明示的に供給されていない源泉。

~~~python
reconstruct_efficient_blob_recipe(source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int, local_blobs: Mapping[str, ByteSequence]) -> ByteSequence
~~~

**呼び出し方** `reconstruct_efficient_blob_recipe(source, max_recipe_bytes, max_output_bytes, max_segments, local_blobs)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L962) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4592)

## resolve_efficient_fragment

[EN](../../../../en/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [ES](../../../../es/sdk/reference/python/exchange.md#resolve_efficient_fragment) · [ZH](../../../../zh/sdk/reference/python/exchange.md#resolve_efficient_fragment)

**使う場面**　断片要求に対し、手元の資料から該当部分を探したい。

**得られるもの**　セレクターで参照された部分を解決し、応答を用意する材料にできる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

提供された、アイデンティティチェックされた地元文書から限定されたフラグマットの支払いバイトを作成します。

~~~python
resolve_efficient_fragment(request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence], max_payload_bytes: int) -> ByteSequence
~~~

**呼び出し方** `resolve_efficient_fragment(request, inventory, local_documents, max_payload_bytes)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L701) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L4298)

## restore_efficient_blob_chunk

[EN](../../../../en/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [ES](../../../../es/sdk/reference/python/exchange.md#restore_efficient_blob_chunk) · [ZH](../../../../zh/sdk/reference/python/exchange.md#restore_efficient_blob_chunk)

**使う場面**　転送されたチャンクの内容をバイト列として利用したい。

**得られるもの**　受け取った断片からデータを取り出して再構成に回せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

保存されたチュンクを復元して、そのオリジナルのリクエストをチェックし、再度返信します。

~~~python
restore_efficient_blob_chunk(request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int) -> EfficientBlobChunk
~~~

**呼び出し方** `restore_efficient_blob_chunk(request_bytes, reply_bytes, max_message_bytes, max_chunk_bytes)`

**戻り値** `EfficientBlobChunk`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L502) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange-pair.py#L24)

## save_efficient_checkpoint

[EN](../../../../en/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [ES](../../../../es/sdk/reference/python/exchange.md#save_efficient_checkpoint) · [ZH](../../../../zh/sdk/reference/python/exchange.md#save_efficient_checkpoint)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

不確実なストレージの故障の後、書類を再提出しないでください。

~~~python
save_efficient_checkpoint(storage: EfficientCheckpointStorage, namespace: str, expected_revision: str | None, data: ByteSequence, max_bytes: int) -> EfficientCheckpointWrite
~~~

**呼び出し方** `save_efficient_checkpoint(storage, namespace, expected_revision, data, max_bytes)`

**戻り値** `EfficientCheckpointWrite`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_storage.py#L32) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [ES](../../../../es/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/python/exchange.md#sqliteefficientcheckpointstorage)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~python
SqliteEfficientCheckpointStorage
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, path: str \| Path, max_bytes: int) -> None` | — |
| `close(self) -> None` | 利用が終わったSQLite保存先との接続を閉じる。 |
| `read(self, namespace: str) -> EfficientCheckpointRecord \| None` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(self, namespace: str, expected_revision: str \| None, data: ByteSequence, operation_id: str \| None=None) -> EfficientCheckpointWrite` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 改訂を照合して保存します。操作記録も同じトランザクションで保存できます。 |
| `read_save_receipt(self, namespace: str, expected_revision: str \| None, data: ByteSequence \| ArtifactIdentity, operation_id: str) -> EfficientCheckpointWrite \| None` | 保存予定のバイト列、または記録済みの識別情報から、元の保存記録を読み取ります。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_checkpoint_sqlite.py#L12) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verify_efficient_fragment_values

[EN](../../../../en/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [ES](../../../../es/sdk/reference/python/exchange.md#verify_efficient_fragment_values) · [ZH](../../../../zh/sdk/reference/python/exchange.md#verify_efficient_fragment_values)

**使う場面**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

返信回答検査と、提供された書類に対する入力証明書。

~~~python
verify_efficient_fragment_values(source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest, inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence]) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]
~~~

**呼び出し方** `verify_efficient_fragment_values(source, max_message_bytes, request, inventory, local_documents)`

**戻り値** `tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_efficient_exchange.py#L893) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)
