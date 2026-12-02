<a id="typescript--exchange-changes-and-persist-transactions"></a>
# TypeScript · 差分を交換してトランザクションを保存する

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/exchange.md) [![日本語](../../../../../images/nav/lang-ja.svg)](exchange.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/exchange.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/exchange.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/exchange.md)



差分を交換してトランザクションを保存する

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [advanceEfficientProposalStatus](#advanceefficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [assembleEfficientBlob](#assembleefficientblob) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [checkEfficientProposalResources](#checkefficientproposalresources) | 変更を採用する前に必要な素材がそろっているか知りたい。 | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCommitHost](#efficientcommithost) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [EfficientCommitReceipt](#efficientcommitreceipt) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientInventoryRequest](#efficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionStore](#efficienttransactionstore) | 複数の編集要求に対しホスト側で進捗と確定を管理したい。 | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [inspectBoundInventory](#inspectboundinventory) | 受信した目録が手元の実ファイルに対応するかを調べたい。 | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspectEfficientBlobChunk](#inspectefficientblobchunk) | 分割して届いた素材の断片を点検したい。 | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [inspectEfficientBlobRequest](#inspectefficientblobrequest) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい。 | Blob要求に基づき、送信対象の範囲を決められる。 |
| [inspectEfficientCommitRequest](#inspectefficientcommitrequest) | 編集案を確定するよう要求されたホストで内容を点検したい。 | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [inspectEfficientCommitResult](#inspectefficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [inspectEfficientFragmentRequest](#inspectefficientfragmentrequest) | 譜面から相手が指定した部分だけを返したい。 | 断片を選ぶ条件と要求の対象を把握できる。 |
| [inspectEfficientFragmentResponse](#inspectefficientfragmentresponse) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [inspectEfficientInventoryRequest](#inspectefficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい。 | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [inspectEfficientInventoryResponse](#inspectefficientinventoryresponse) | プロジェクトの目録を受け取った側で対象を確認したい。 | 応答に宣言された転送対象を取得し、素材の取得に進める。 |
| [inspectEfficientProposal](#inspectefficientproposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [inspectEfficientProposalStatus](#inspectefficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [inspectEfficientTransactionRequest](#inspectefficienttransactionrequest) | 以前の編集トランザクションの状態を照会したい。 | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [InventoryMemberAvailability](#inventorymemberavailability) | 転送リストの各素材について何を用意するか決めたい。 | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [makeEfficientBlobChunk](#makeefficientblobchunk) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [makeEfficientCommitResult](#makeefficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい。 | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [makeEfficientProposal](#makeefficientproposal) | 曲への変更案を共同制作者と交換したい。 | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [makeEfficientProposalStatus](#makeefficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい。 | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [makeFullProjectInventory](#makefullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。 | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [makeMusicalSnapshotInventory](#makemusicalsnapshotinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。 | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [readBlobRange](#readblobrange) | 大きな素材の必要箇所だけを送信したい。 | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [reconstructEfficientBlobRecipe](#reconstructefficientblobrecipe) | 分割転送した素材を受信側で復元したい。 | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [resolveEfficientFragment](#resolveefficientfragment) | 断片要求に対し、手元の資料から該当部分を探したい。 | セレクターで参照された部分を解決し、応答を用意する材料にできる。 |
| [restoreEfficientBlobChunk](#restoreefficientblobchunk) | 転送されたチャンクの内容をバイト列として利用したい。 | 受け取った断片からデータを取り出して再構成に回せる。 |
| [saveEfficientCheckpoint](#saveefficientcheckpoint) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい。 | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [verifyEfficientFragmentValues](#verifyefficientfragmentvalues) | 受け取った断片を使う前に応答内容や値の対応を点検したい。 | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |

## advanceEfficientProposalStatus

[EN](../../../../en/sdk/reference/typescript/exchange.md#advanceefficientproposalstatus) · [ES](../../../../es/sdk/reference/typescript/exchange.md#advanceefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#advanceefficientproposalstatus)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

同じ取引と提案の最新の一貫した状態を維持します。

~~~typescript
advanceEfficientProposalStatus(previous: ReturnType<typeof inspectEfficientProposalStatus>, incoming: ReturnType<typeof inspectEfficientProposalStatus>): ReturnType<typeof inspectEfficientProposalStatus>
~~~

**呼び出し方** `advanceEfficientProposalStatus(previous, incoming)`

**戻り値** `ReturnType<typeof inspectEfficientProposalStatus>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5590)

## assembleEfficientBlob

[EN](../../../../en/sdk/reference/typescript/exchange.md#assembleefficientblob) · [ES](../../../../es/sdk/reference/typescript/exchange.md#assembleefficientblob) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#assembleefficientblob)

**使う場面**　分割転送した素材を受信側で復元したい。

**得られるもの**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

検査された部品を組み合わせるのは、正確なカバーと全ブロブの検証の後にのみ。

~~~typescript
assembleEfficientBlob(blob: Readonly<{ sha256: string; byteLength: number }>, chunks: readonly Awaited<ReturnType<typeof inspectEfficientBlobChunk>>[], maxBlobBytes: number, maxChunks: number): Promise<ByteSequence>
~~~

**呼び出し方** `await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L430) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L26)

## checkEfficientProposalResources

[EN](../../../../en/sdk/reference/typescript/exchange.md#checkefficientproposalresources) · [ES](../../../../es/sdk/reference/typescript/exchange.md#checkefficientproposalresources) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#checkefficientproposalresources)

**使う場面**　変更を採用する前に必要な素材がそろっているか知りたい。

**得られるもの**　提案に必要なリソースを照合し、取得すべき項目を特定できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

地元の提案リソースをチェックし、出版やステージ化なしに正確な先住民のメンバーを確認します。

~~~typescript
checkEfficientProposalResources(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[], localBlobs: ReadonlyMap<string, ByteSequence>, limits: OstfpLimits): Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>
~~~

**呼び出し方** `await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)`

**戻り値** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L340)

## EfficientCheckpointRecord

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcheckpointrecord) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficientcheckpointrecord) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcheckpointrecord)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
EfficientCheckpointRecord
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `revision: string` | ストレージが採番したリビジョンです。同一名前空間で再利用されません。 |
| `bytes: ByteSequence` | — |

[宣言](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L4)

## EfficientCheckpointStorage

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcheckpointstorage) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcheckpointstorage)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
EfficientCheckpointStorage
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `read(namespace: string): Promise<EfficientCheckpointRecord \| undefined>` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(namespace: string, expectedRevision: string \| undefined, bytes: ByteSequence): Promise<{ readonly state: "saved"; readonly revision: string } \| { readonly state: "conflict" }>` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 原子的に修正を比較し、完全なチェックポイントを永久に置き換える。 |

**この型を使う操作** [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) · [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate)

[宣言](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L10) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcheckpointwrite) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficientcheckpointwrite) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcheckpointwrite)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
type EfficientCheckpointWrite = | Readonly<{ state: "saved"; revision: string; reconciled: boolean }> | Readonly<{ state: "conflict" }> | Readonly<{ state: "unknown" }>
~~~

**この型を使う操作** [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) · [initializeDraftAdoption](generation.md#initializedraftadoption) · [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint)

[宣言](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L17)

## EfficientCommitHost

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcommithost) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficientcommithost) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcommithost)

**使う場面**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの**　トランザクションと確定結果を保持して、再送された要求を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

1 つのプロジェクトと 1 つの認証された呼び出し/サービス範囲のためのメモリ参照ホスト。

~~~typescript
EfficientCommitHost
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(initial: Inventory, readonly maxReceipts: number): EfficientCommitHost` | — |
| `current(): Inventory` | 差分を確定する基準となる、ホストの現在の目録を取得する。 |
| `recover(transactionId: string, proposalSha256: string, commitKey: string): Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" \| "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" \| "stale-base" \| "already-terminal"; }> \| Readonly<...>` | 以前の確定要求の受領記録を照会し、返信が届かなかった場合の状態を確認する。 欠けている収入は未知の結果をもたらし、新しいキーで退職を許可しない。 |
| `checkpoint(transactions: EfficientTransactionStore, maxBytes: number): ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `static restore(source: Uint8Array, maxBytes: number, maxReceipts: number, maxTransactions: number, namespace: string, active: Inventory): Readonly<{ host: EfficientCommitHost; transactions: EfficientTransactionStore; }>` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |
| `commit(transactions: EfficientTransactionStore, proposal: Proposal, commitKey: string, hostCheck: (current: Inventory, result: Inventory) => boolean): EfficientCommitReceipt` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 同期ホストチェックは、権威と現在の依存を再評価する必要があります。 |

[宣言](../../../../../../sdk/typescript/src/efficient_commit.ts#L46) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientcommitreceipt) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficientcommitreceipt) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientcommitreceipt)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
type EfficientCommitReceipt = Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" | "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" | "stale-base" | "already-terminal"; }>
~~~

[宣言](../../../../../../sdk/typescript/src/efficient_commit.ts#L11)

## EfficientInventoryRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficientinventoryrequest) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficientinventoryrequest)

**使う場面**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの**　受信した目録要求の内容を確認して応答の作成に使える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
EfficientInventoryRequest
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `messageId: string` | — |
| `inReplyTo?: string` | — |
| `projectId: string` | — |
| `inventorySha256?: string` | — |
| `limits: Readonly<Partial<Record<typeof limitKeys[number], number>>>` | — |

**この型を使う操作** [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest)

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L18)

## EfficientTransactionSnapshot

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficienttransactionsnapshot) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficienttransactionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficienttransactionsnapshot)

**使う場面**　以前の編集トランザクションの状態を照会したい。

**得られるもの**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
EfficientTransactionSnapshot
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `transactionId: string` | — |
| `proposal: Readonly<ArtifactIdentity>` | — |
| `sequence: number` | — |
| `phase: Phase` | ローカルの処理段階です。awaiting-host は通信プロトコルの状態には含まれません。 |
| `missingBlobs: readonly Readonly<ArtifactIdentity>[]` | — |
| `reason?: string` | — |

**この型を使う操作** [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus)

[宣言](../../../../../../sdk/typescript/src/efficient_transactions.ts#L12)

## EfficientTransactionStore

[EN](../../../../en/sdk/reference/typescript/exchange.md#efficienttransactionstore) · [ES](../../../../es/sdk/reference/typescript/exchange.md#efficienttransactionstore) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#efficienttransactionstore)

**使う場面**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの**　トランザクションと確定結果を保持して、再送された要求を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

ホストが提供する1つの認定通話/サービス名スペースのローカル保管。

~~~typescript
EfficientTransactionStore
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(readonly maxTransactions: number, readonly namespace?: string): EfficientTransactionStore` | — |
| `retain(proposal: Proposal, preflight: Preflight): EfficientTransactionSnapshot` | 提案と事前点検結果を保管し、以後の照会に使う状態を得る。 |
| `query(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `queryDigest(transactionId: string, proposalSha256: string): EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `refresh(transactionId: string, preflight: Preflight): EfficientTransactionSnapshot` | 事前点検をやり直した結果でトランザクションの状態を更新する。 |
| `accept(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` | ホストが権限と編集範囲を確認した提案を受理する。 ホストによって呼ばれるのは、自らの範囲、セマンティックおよび権威チェックの後にのみ。 |
| `end(transactionId: string, proposal: Readonly<ArtifactIdentity>, phase: "rejected" \| "discarded" \| "expired", reason: string): EfficientTransactionSnapshot` | トランザクションに終了状態とその理由を記録する。 |
| `applyAccepted(transactionId: string, proposal: Readonly<ArtifactIdentity>, publish: () => void): boolean` | 受理済みの提案をホスト側の同期処理で反映する。 ホスティング・グレード:保存された取引がまだ完了している間に準備されたメモリの結果を公開します。 |
| `snapshots(): readonly EfficientTransactionSnapshot[]` | 保持中のトランザクションの状態を一覧にする。 |
| `checkpoint(maxBytes: number): ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 このホストに割り当てられた名称スペースのためのストレージチェックポイントを輸出します。 |
| `static restore(source: Uint8Array, maxBytes: number, maxTransactions: number, namespace: string): EfficientTransactionStore` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 すべてのレコードを復元するか、一部ストアを返すことなく失敗する。 |

[宣言](../../../../../../sdk/typescript/src/efficient_transactions.ts#L31) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectboundinventory) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectboundinventory) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectboundinventory)

**使う場面**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

BoundInventory レコードを確認し、その宣言されたファイルの閉鎖をチェックします。

~~~typescript
inspectBoundInventory(source: Uint8Array, maxRecordBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**呼び出し方** `await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L186) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L435)

## inspectEfficientBlobChunk

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientblobchunk) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientblobchunk) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientblobchunk)

**使う場面**　分割して届いた素材の断片を点検したい。

**得られるもの**　チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

すでに検証された要請に対する回答を検証する。

~~~typescript
inspectEfficientBlobChunk(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientBlobRequest>): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**呼び出し方** `await inspectEfficientBlobChunk(source, maxMessageBytes, request)`

**戻り値** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L404) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5786)

## inspectEfficientBlobRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientblobrequest) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientblobrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientblobrequest)

**使う場面**　大きな素材のどのバイト範囲を相手が要求しているか知りたい。

**得られるもの**　Blob要求に基づき、送信対象の範囲を決められる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

バイトを取得せずに限定半開いたリクエストをチェックします。

~~~typescript
inspectEfficientBlobRequest(source: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**呼び出し方** `inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)`

**戻り値** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L392) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5783)

## inspectEfficientCommitRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientcommitrequest) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientcommitrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientcommitrequest)

**使う場面**　編集案を確定するよう要求されたホストで内容を点検したい。

**得られるもの**　コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

請求書を申請せずに検証する。

~~~typescript
inspectEfficientCommitRequest(source: Uint8Array, maxMessageBytes: number): Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**呼び出し方** `inspectEfficientCommitRequest(source, maxMessageBytes)`

**戻り値** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5684)

## inspectEfficientCommitResult

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientcommitresult) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientcommitresult) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientcommitresult)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

受付は、要求された取引、提案、正確に提案された結果と関連付けます。

~~~typescript
inspectEfficientCommitResult(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientCommitRequest>, expectedResultSha256: string): Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>
~~~

**呼び出し方** `inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)`

**戻り値** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5691)

## inspectEfficientFragmentRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientfragmentrequest) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientfragmentrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientfragmentrequest)

**使う場面**　譜面から相手が指定した部分だけを返したい。

**得られるもの**　断片を選ぶ条件と要求の対象を把握できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

文書や団体を解決することなく、セレクターの合成と境界線を検証します。

~~~typescript
inspectEfficientFragmentRequest(source: Uint8Array, maxMessageBytes: number, maxSelectors: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>
~~~

**呼び出し方** `inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)`

**戻り値** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L548) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5469)

## inspectEfficientFragmentResponse

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientfragmentresponse) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientfragmentresponse) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientfragmentresponse)

**使う場面**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

反応カバーとインベンチャーの結合をチェックし、オリジナルの包装を保存します。

~~~typescript
inspectEfficientFragmentResponse(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>
~~~

**呼び出し方** `inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)`

**戻り値** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L711) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5491)

## inspectEfficientInventoryRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientinventoryrequest) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientinventoryrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientinventoryrequest)

**使う場面**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの**　受信した目録要求の内容を確認して応答の作成に使える。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

制限されたインベンチャーリクエストをチェックし、オリジナルのリクエストバイトを保持します。

~~~typescript
inspectEfficientInventoryRequest(source: Uint8Array, maxByteLength: number): EfficientInventoryRequest
~~~

**呼び出し方** `inspectEfficientInventoryRequest(source, maxByteLength)`

**戻り値** `EfficientInventoryRequest`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L68) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientinventoryresponse) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientinventoryresponse) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientinventoryresponse)

**使う場面**　プロジェクトの目録を受け取った側で対象を確認したい。

**得られるもの**　応答に宣言された転送対象を取得し、素材の取得に進める。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

インベンチャー出版物をチェックし、完全なエンボループバイトを保存します。

~~~typescript
inspectEfficientInventoryResponse(source: Uint8Array, maxMessageBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**呼び出し方** `await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)`

**戻り値** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L196) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5462)

## inspectEfficientProposal

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientproposal) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientproposal) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientproposal)

**使う場面**　曲への変更案を共同制作者と交換したい。

**得られるもの**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

提案のメッセージを検証し、その提案をスケジュールしたり実施したりしない。

~~~typescript
inspectEfficientProposal(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[] = [], localDocuments?: Readonly<{ before: ReadonlyMap<string, ByteSequence>; after: ReadonlyMap<string, ByteSequence> }>): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**呼び出し方** `await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L944) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L333)

## inspectEfficientProposalStatus

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficientproposalstatus) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficientproposalstatus)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

通話者の保存された視野を変更せずに1つの線の状態をチェックします。

~~~typescript
inspectEfficientProposalStatus(source: Uint8Array, maxMessageBytes: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...
~~~

**呼び出し方** `inspectEfficientProposalStatus(source, maxMessageBytes)`

**戻り値** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5587)

## inspectEfficientTransactionRequest

[EN](../../../../en/sdk/reference/typescript/exchange.md#inspectefficienttransactionrequest) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inspectefficienttransactionrequest) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inspectefficienttransactionrequest)

**使う場面**　以前の編集トランザクションの状態を照会したい。

**得られるもの**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

取引ストアを変更せずに読み取るか拒否するリクエストをチェックします。

~~~typescript
inspectEfficientTransactionRequest(source: Uint8Array, maxMessageBytes: number, operation: "statusRequest" | "discard"): Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>
~~~

**呼び出し方** `inspectEfficientTransactionRequest(source, maxMessageBytes, operation)`

**戻り値** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5574)

## InventoryMemberAvailability

[EN](../../../../en/sdk/reference/typescript/exchange.md#inventorymemberavailability) · [ES](../../../../es/sdk/reference/typescript/exchange.md#inventorymemberavailability) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#inventorymemberavailability)

**使う場面**　転送リストの各素材について何を用意するか決めたい。

**得られるもの**　メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

独立した BoundInventory レコードを確認し、その宣言されたファイルの閉鎖をチェックします。

~~~typescript
type InventoryMemberAvailability = "missing" | "verified" | "identity-mismatch" | "manifest-view-mismatch"
~~~

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L108)

## makeEfficientBlobChunk

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientblobchunk) · [ES](../../../../es/sdk/reference/typescript/exchange.md#makeefficientblobchunk) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientblobchunk)

**使う場面**　大きな素材の必要箇所だけを送信したい。

**得られるもの**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

Author a local blobChunk response from an accurate, caller-supplied blob. 地元の blobChunkの答えを、正確に、通話者によって提供される blobから作成します。

~~~typescript
makeEfficientBlobChunk(request: ReturnType<typeof inspectEfficientBlobRequest>, original: ByteSequence, messageId: string, maxChunkBytes: number, maxMessageBytes: number): Promise<ByteSequence>
~~~

**呼び出し方** `await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L523) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientcommitresult) · [ES](../../../../es/sdk/reference/typescript/exchange.md#makeefficientcommitresult) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientcommitresult)

**使う場面**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

明示的に提供された結果を真剣化し、確認する; 申請は適用されません。

~~~typescript
makeEfficientCommitResult(request: ReturnType<typeof inspectEfficientCommitRequest>, messageId: string, maxMessageBytes: number, expectedResultSha256: string, receipt: Readonly<{ outcome: "applied" | "not-applied" | "unknown"; resultInventorySha256?: string; diagnostics: readonly Readonly<{ code: string; message: string; path?: string; pointer?: string }>[]; }>): ByteSequence
~~~

**呼び出し方** `makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [操作の契約](../../API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5689)

## makeEfficientProposal

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientproposal) · [ES](../../../../es/sdk/reference/typescript/exchange.md#makeefficientproposal) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientproposal)

**使う場面**　曲への変更案を共同制作者と交換したい。

**得られるもの**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

結びつける宣言された書き込みスコープを2つの完全な固定 5.4 ミュージカル スナップショット。

~~~typescript
makeEfficientProposal(baseSource: Uint8Array, resultSource: Uint8Array, intent: Uint8Array, limits: OstfpLimits & { maxProposalBytes: number; maxInventoryBytes: number; maxRecordBytes: number; maxMessageBytes: number; }): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**呼び出し方** `await makeEfficientProposal(baseSource, resultSource, intent, limits)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L900) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L325)

## makeEfficientProposalStatus

[EN](../../../../en/sdk/reference/typescript/exchange.md#makeefficientproposalstatus) · [ES](../../../../es/sdk/reference/typescript/exchange.md#makeefficientproposalstatus) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makeefficientproposalstatus)

**使う場面**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

保管された線の状態を真剣化し、ホストにかかる証拠は提案状態として送られません。

~~~typescript
makeEfficientProposalStatus(snapshot: EfficientTransactionSnapshot, messageId: string, maxMessageBytes: number, inReplyTo?: string, diagnosticCode?: string): ByteSequence
~~~

**呼び出し方** `makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/typescript/src/efficient_transactions.ts#L192) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5550)

## makeFullProjectInventory

[EN](../../../../en/sdk/reference/typescript/exchange.md#makefullprojectinventory) · [ES](../../../../es/sdk/reference/typescript/exchange.md#makefullprojectinventory) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makefullprojectinventory)

**使う場面**　転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。

**得られるもの**　パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

固定 5.4 OSTFP のための閉鎖されたプロジェクトの効率的な交換リストを書く。

~~~typescript
makeFullProjectInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**呼び出し方** `await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**戻り値** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L111) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L427)

## makeMusicalSnapshotInventory

[EN](../../../../en/sdk/reference/typescript/exchange.md#makemusicalsnapshotinventory) · [ES](../../../../es/sdk/reference/typescript/exchange.md#makemusicalsnapshotinventory) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#makemusicalsnapshotinventory)

**使う場面**　生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。

**得られるもの**　対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange) · [OSTFP](../../../../../OVERVIEW.ja.md#project)

効率的な交換取引のための既に歴史のない 5.4 スナップショットを結びつける。

~~~typescript
makeMusicalSnapshotInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**呼び出し方** `await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**戻り値** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L120) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

[EN](../../../../en/sdk/reference/typescript/exchange.md#readblobrange) · [ES](../../../../es/sdk/reference/typescript/exchange.md#readblobrange) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#readblobrange)

**使う場面**　大きな素材の必要箇所だけを送信したい。

**得られるもの**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

ホストの許可された解決策を通じて 1 つの効率的な交換範囲を提供します。

~~~typescript
readBlobRange(source: Uint8Array, messageId: string, resolve: (request: ReturnType<typeof inspectEfficientBlobRequest>) => ByteSequence | null | Promise<ByteSequence | null>, limits: { readonly maxBlobBytes: number; readonly maxChunkBytes: number; readonly maxMessageBytes: number }): Promise<ByteSequence>
~~~

**呼び出し方** `await readBlobRange(source, messageId, resolve, limits)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L503) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L16)

## reconstructEfficientBlobRecipe

[EN](../../../../en/sdk/reference/typescript/exchange.md#reconstructefficientblobrecipe) · [ES](../../../../es/sdk/reference/typescript/exchange.md#reconstructefficientblobrecipe) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#reconstructefficientblobrecipe)

**使う場面**　分割転送した素材を受信側で復元したい。

**得られるもの**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

独自の BlobRecipe から正確な生産バイトを再構築し、明示的に供給されていない源泉から。

~~~typescript
reconstructEfficientBlobRecipe(source: Uint8Array, maxRecipeBytes: number, maxOutputBytes: number, maxSegments: number, localBlobs: ReadonlyMap<string, ByteSequence>): Promise<ByteSequence>
~~~

**呼び出し方** `await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L834) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5830)

## resolveEfficientFragment

[EN](../../../../en/sdk/reference/typescript/exchange.md#resolveefficientfragment) · [ES](../../../../es/sdk/reference/typescript/exchange.md#resolveefficientfragment) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#resolveefficientfragment)

**使う場面**　断片要求に対し、手元の資料から該当部分を探したい。

**得られるもの**　セレクターで参照された部分を解決し、応答を用意する材料にできる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

明示的に提供され、アイデンティティチェックされた地元文書から限定されたフラグマットの支払い負担バイトを構築します。

~~~typescript
resolveEfficientFragment(request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>, maxPayloadBytes: number): Promise<ByteSequence>
~~~

**呼び出し方** `await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L597) · [操作の契約](../../API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5482)

## restoreEfficientBlobChunk

[EN](../../../../en/sdk/reference/typescript/exchange.md#restoreefficientblobchunk) · [ES](../../../../es/sdk/reference/typescript/exchange.md#restoreefficientblobchunk) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#restoreefficientblobchunk)

**使う場面**　転送されたチャンクの内容をバイト列として利用したい。

**得られるもの**　受け取った断片からデータを取り出して再構成に回せる。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

保存されたチュンクを復元して、そのオリジナルのリクエストをチェックし、再度返信します。

~~~typescript
restoreEfficientBlobChunk(requestBytes: Uint8Array, replyBytes: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**呼び出し方** `await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)`

**戻り値** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L422) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange-peer.mjs#L25)

## saveEfficientCheckpoint

[EN](../../../../en/sdk/reference/typescript/exchange.md#saveefficientcheckpoint) · [ES](../../../../es/sdk/reference/typescript/exchange.md#saveefficientcheckpoint) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#saveefficientcheckpoint)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

不確実な輸送/ストレージの故障の後、書類を再提出しないでください。

~~~typescript
saveEfficientCheckpoint(storage: EfficientCheckpointStorage, namespace: string, expectedRevision: string | undefined, bytes: ByteSequence, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方** `await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)`

**戻り値** `Promise<EfficientCheckpointWrite>`

[宣言](../../../../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5851)

## SqliteEfficientCheckpointStorage

[EN](../../../../en/sdk/reference/typescript/exchange.md#sqliteefficientcheckpointstorage) · [ES](../../../../es/sdk/reference/typescript/exchange.md#sqliteefficientcheckpointstorage) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#sqliteefficientcheckpointstorage)

**使う場面**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

~~~typescript
SqliteEfficientCheckpointStorage
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(path, maxBytes)` | — |
| `close()` | 利用が終わったSQLite保存先との接続を閉じる。 |
| `read(namespace)` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(namespace, expectedRevision, data, operationId)` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 改訂を照合して保存します。操作IDを指定すると、保存記録も同じトランザクションで確定します。 |
| `readSaveReceipt(namespace, expectedRevision, data, operationId)` | 元の保存操作に対応する記録を読み取ります。チェックポイントへの書き込みは行いません。 |

[宣言](../../../../../../sdk/typescript/storage/sqlite.mjs#L4) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

[EN](../../../../en/sdk/reference/typescript/exchange.md#verifyefficientfragmentvalues) · [ES](../../../../es/sdk/reference/typescript/exchange.md#verifyefficientfragmentvalues) · [ZH](../../../../zh/sdk/reference/typescript/exchange.md#verifyefficientfragmentvalues)

**使う場面**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**関連する仕様分野**　[効率的な交換](../../../../../OVERVIEW.ja.md#exchange)

返品された各値をその正確な地元文書と比較すると、その文書が提供されます。

~~~typescript
verifyEfficientFragmentValues(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>
~~~

**呼び出し方** `await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)`

**戻り値** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[宣言](../../../../../../sdk/typescript/src/efficient_exchange.ts#L785) · [操作の契約](../../API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L5495)
