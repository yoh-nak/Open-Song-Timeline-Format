# TypeScript · Exchange changes and persist transactions

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/exchange.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/exchange.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/exchange.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/exchange.md)

差分を交換してトランザクションを保存する。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [advanceEfficientProposalStatus](#advanceefficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [assembleEfficientBlob](#assembleefficientblob) | 分割転送した素材を受信側で復元したい | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [checkEfficientProposalResources](#checkefficientproposalresources) | 変更を採用する前に必要な素材がそろっているか知りたい | 提案に必要なリソースを照合し、取得すべき項目を特定できる。 |
| [EfficientCheckpointRecord](#efficientcheckpointrecord) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointStorage](#efficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCheckpointWrite](#efficientcheckpointwrite) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [EfficientCommitHost](#efficientcommithost) | 複数の編集要求に対しホスト側で進捗と確定を管理したい | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [EfficientCommitReceipt](#efficientcommitreceipt) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [EfficientInventoryRequest](#efficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [EfficientTransactionSnapshot](#efficienttransactionsnapshot) | 以前の編集トランザクションの状態を照会したい | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [EfficientTransactionStore](#efficienttransactionstore) | 複数の編集要求に対しホスト側で進捗と確定を管理したい | トランザクションと確定結果を保持して、再送された要求を扱える。 |
| [inspectBoundInventory](#inspectboundinventory) | 受信した目録が手元の実ファイルに対応するかを調べたい | 目録と指定した資料の対応を点検して、確認できた範囲を扱える。 |
| [inspectEfficientBlobChunk](#inspectefficientblobchunk) | 分割して届いた素材の断片を点検したい | チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。 |
| [inspectEfficientBlobRequest](#inspectefficientblobrequest) | 大きな素材のどのバイト範囲を相手が要求しているか知りたい | Blob要求に基づき、送信対象の範囲を決められる。 |
| [inspectEfficientCommitRequest](#inspectefficientcommitrequest) | 編集案を確定するよう要求されたホストで内容を点検したい | コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。 |
| [inspectEfficientCommitResult](#inspectefficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [inspectEfficientFragmentRequest](#inspectefficientfragmentrequest) | 譜面から相手が指定した部分だけを返したい | 断片を選ぶ条件と要求の対象を把握できる。 |
| [inspectEfficientFragmentResponse](#inspectefficientfragmentresponse) | 受け取った断片を使う前に応答内容や値の対応を点検したい | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |
| [inspectEfficientInventoryRequest](#inspectefficientinventoryrequest) | 共同制作の相手がどの目録を求めているか読みたい | 受信した目録要求の内容を確認して応答の作成に使える。 |
| [inspectEfficientInventoryResponse](#inspectefficientinventoryresponse) | プロジェクトの目録を受け取った側で対象を確認したい | 応答に宣言された転送対象を取得し、素材の取得に進める。 |
| [inspectEfficientProposal](#inspectefficientproposal) | 曲への変更案を共同制作者と交換したい | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [inspectEfficientProposalStatus](#inspectefficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [inspectEfficientTransactionRequest](#inspectefficienttransactionrequest) | 以前の編集トランザクションの状態を照会したい | 要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。 |
| [InventoryMemberAvailability](#inventorymemberavailability) | 転送リストの各素材について何を用意するか決めたい | メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。 |
| [makeEfficientBlobChunk](#makeefficientblobchunk) | 大きな素材の必要箇所だけを送信したい | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [makeEfficientCommitResult](#makeefficientcommitresult) | 編集の確定要求に対する結果を呼び出し側に返したい | 応答の作成と読み取りにより、確定の結果や受領記録を共有できる。 |
| [makeEfficientProposal](#makeefficientproposal) | 曲への変更案を共同制作者と交換したい | 送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。 |
| [makeEfficientProposalStatus](#makeefficientproposalstatus) | 提案がどの段階にあるかを記録し、相手に伝えたい | 初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。 |
| [makeFullProjectInventory](#makefullprojectinventory) | 転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい | パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。 |
| [makeMusicalSnapshotInventory](#makemusicalsnapshotinventory) | 生成や共同作業へ渡す楽曲スナップショットの構成を共有したい | 対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。 |
| [readBlobRange](#readblobrange) | 大きな素材の必要箇所だけを送信したい | 指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。 |
| [reconstructEfficientBlobRecipe](#reconstructefficientblobrecipe) | 分割転送した素材を受信側で復元したい | 断片の集合または再構成レシピから、検査した素材のバイト列を得られる。 |
| [resolveEfficientFragment](#resolveefficientfragment) | 断片要求に対し、手元の資料から該当部分を探したい | セレクターで参照された部分を解決し、応答を用意する材料にできる。 |
| [restoreEfficientBlobChunk](#restoreefficientblobchunk) | 転送されたチャンクの内容をバイト列として利用したい | 受け取った断片からデータを取り出して再構成に回せる。 |
| [saveEfficientCheckpoint](#saveefficientcheckpoint) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [SqliteEfficientCheckpointStorage](#sqliteefficientcheckpointstorage) | 編集を中断してもトランザクションを再開できるようにしたい | チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。 |
| [verifyEfficientFragmentValues](#verifyefficientfragmentvalues) | 受け取った断片を使う前に応答内容や値の対応を点検したい | 断片の応答を読める。値の照合には検証関数に比較元を渡す。 |

## advanceEfficientProposalStatus

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Retain the latest consistent status of the exact same transaction and proposal.

~~~typescript
advanceEfficientProposalStatus(previous: ReturnType<typeof inspectEfficientProposalStatus>, incoming: ReturnType<typeof inspectEfficientProposalStatus>): ReturnType<typeof inspectEfficientProposalStatus>
~~~

**呼び出し方 / Call** `advanceEfficientProposalStatus(previous, incoming)`

**戻り値 / Returns** `ReturnType<typeof inspectEfficientProposalStatus>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1375) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5590)

## assembleEfficientBlob

**使う場面 / When to use**　分割転送した素材を受信側で復元したい。

**得られるもの / Outcome**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Assemble inspected pieces only after exact coverage and whole-blob verification.

~~~typescript
assembleEfficientBlob(blob: Readonly<{ sha256: string; byteLength: number }>, chunks: readonly Awaited<ReturnType<typeof inspectEfficientBlobChunk>>[], maxBlobBytes: number, maxChunks: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await assembleEfficientBlob(blob, chunks, maxBlobBytes, maxChunks)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L430) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange-peer.mjs#L26)

## checkEfficientProposalResources

**使う場面 / When to use**　変更を採用する前に必要な素材がそろっているか知りたい。

**得られるもの / Outcome**　提案に必要なリソースを照合し、取得すべき項目を特定できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Check local proposal resources and validate exact native members without publishing or staging state.

~~~typescript
checkEfficientProposalResources(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[], localBlobs: ReadonlyMap<string, ByteSequence>, limits: OstfpLimits): Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>
~~~

**呼び出し方 / Call** `await checkEfficientProposalResources(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localBlobs, limits)`

**戻り値 / Returns** `Promise<Readonly<{ proposalIdentity: Readonly<ArtifactIdentity>; state: "waiting-resources"; missingBlobs: readonly Readonly<{ sha256: string; byteLength: number; }>[]; }> | Readonly<...>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1240) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L340)

## EfficientCheckpointRecord

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
EfficientCheckpointRecord
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `revision: string` | Storage-generated revision, never reused within the namespace. |
| `bytes: ByteSequence` | — |

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L4)

## EfficientCheckpointStorage

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
EfficientCheckpointStorage
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `read(namespace: string): Promise<EfficientCheckpointRecord \| undefined>` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(namespace: string, expectedRevision: string \| undefined, bytes: ByteSequence): Promise<{ readonly state: "saved"; readonly revision: string } \| { readonly state: "conflict" }>` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 Atomically compare the revision and durably replace the full checkpoint. |

**この型を使う操作 / Used by** [adoptDraftDspFallbackReplacement](generation.md#adoptdraftdspfallbackreplacement) · [adoptDraftGenerationCandidate](generation.md#adoptdraftgenerationcandidate) · [adoptDraftRenderReplacementCandidate](generation.md#adoptdraftrenderreplacementcandidate) · [commitBaselineSessionStateEvent](sessions.md#commitbaselinesessionstateevent) · [commitGenerationProviderCandidate](generation.md#commitgenerationprovidercandidate)

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## EfficientCheckpointWrite

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
type EfficientCheckpointWrite = | Readonly<{ state: "saved"; revision: string; reconciled: boolean }> | Readonly<{ state: "conflict" }> | Readonly<{ state: "unknown" }>
~~~

**この型を使う操作 / Used by** [initializeBaselineSessionHistory](sessions.md#initializebaselinesessionhistory) · [initializeDraftAdoption](generation.md#initializedraftadoption) · [saveEfficientCheckpoint](exchange.md#saveefficientcheckpoint)

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L17)

## EfficientCommitHost

**使う場面 / When to use**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの / Outcome**　トランザクションと確定結果を保持して、再送された要求を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

In-memory reference host for one project and one authenticated caller/service scope.

~~~typescript
EfficientCommitHost
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(initial: Inventory, readonly maxReceipts: number): EfficientCommitHost` | — |
| `current(): Inventory` | 差分を確定する基準となる、ホストの現在の目録を取得する。 |
| `recover(transactionId: string, proposalSha256: string, commitKey: string): Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" \| "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" \| "stale-base" \| "already-terminal"; }> \| Readonly<...>` | 以前の確定要求の受領記録を照会し、返信が届かなかった場合の状態を確認する。 A missing receipt has an unknown outcome and does not authorize a retry with a new key. |
| `checkpoint(transactions: EfficientTransactionStore, maxBytes: number): ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 |
| `static restore(source: Uint8Array, maxBytes: number, maxReceipts: number, maxTransactions: number, namespace: string, active: Inventory): Readonly<{ host: EfficientCommitHost; transactions: EfficientTransactionStore; }>` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 |
| `commit(transactions: EfficientTransactionStore, proposal: Proposal, commitKey: string, hostCheck: (current: Inventory, result: Inventory) => boolean): EfficientCommitReceipt` | 用意した編集を現在の状態と照合して確定し、その結果を得る。 The synchronous host check must re-evaluate authority and current dependencies. |

[宣言 / Source](../../../sdk/typescript/src/efficient_commit.ts#L46) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## EfficientCommitReceipt

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
type EfficientCommitReceipt = Readonly<{ transactionId: string; proposalSha256: string; commitKey: string; outcome: "applied" | "not-applied"; resultInventorySha256?: string; diagnostic?: "access-denied" | "stale-base" | "already-terminal"; }>
~~~

[宣言 / Source](../../../sdk/typescript/src/efficient_commit.ts#L11)

## EfficientInventoryRequest

**使う場面 / When to use**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの / Outcome**　受信した目録要求の内容を確認して応答の作成に使える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
EfficientInventoryRequest
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `messageId: string` | — |
| `inReplyTo?: string` | — |
| `projectId: string` | — |
| `inventorySha256?: string` | — |
| `limits: Readonly<Partial<Record<typeof limitKeys[number], number>>>` | — |

**この型を使う操作 / Used by** [inspectEfficientInventoryRequest](exchange.md#inspectefficientinventoryrequest)

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L18)

## EfficientTransactionSnapshot

**使う場面 / When to use**　以前の編集トランザクションの状態を照会したい。

**得られるもの / Outcome**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
EfficientTransactionSnapshot
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `transactionId: string` | — |
| `proposal: Readonly<ArtifactIdentity>` | — |
| `sequence: number` | — |
| `phase: Phase` | Local phase; awaiting-host is not a wire protocol state. |
| `missingBlobs: readonly Readonly<ArtifactIdentity>[]` | — |
| `reason?: string` | — |

**この型を使う操作 / Used by** [makeEfficientProposalStatus](exchange.md#makeefficientproposalstatus)

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L12)

## EfficientTransactionStore

**使う場面 / When to use**　複数の編集要求に対しホスト側で進捗と確定を管理したい。

**得られるもの / Outcome**　トランザクションと確定結果を保持して、再送された要求を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Local retention for one authenticated caller/service namespace supplied by the host.

~~~typescript
EfficientTransactionStore
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(readonly maxTransactions: number, readonly namespace?: string): EfficientTransactionStore` | — |
| `retain(proposal: Proposal, preflight: Preflight): EfficientTransactionSnapshot` | 提案と事前点検結果を保管し、以後の照会に使う状態を得る。 |
| `query(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `queryDigest(transactionId: string, proposalSha256: string): EfficientTransactionSnapshot` | 提案またはそのダイジェストに対応するトランザクションの現在の状態を調べる。 |
| `refresh(transactionId: string, preflight: Preflight): EfficientTransactionSnapshot` | 事前点検をやり直した結果でトランザクションの状態を更新する。 |
| `accept(transactionId: string, proposal: Readonly<ArtifactIdentity>): EfficientTransactionSnapshot` | ホストが権限と編集範囲を確認した提案を受理する。 Called by the host only after its own scope, semantic and authority checks. |
| `end(transactionId: string, proposal: Readonly<ArtifactIdentity>, phase: "rejected" \| "discarded" \| "expired", reason: string): EfficientTransactionSnapshot` | トランザクションに終了状態とその理由を記録する。 |
| `applyAccepted(transactionId: string, proposal: Readonly<ArtifactIdentity>, publish: () => void): boolean` | 受理済みの提案をホスト側の同期処理で反映する。 Host boundary: publish a prepared in-memory result while the retained transaction is still ready. |
| `snapshots(): readonly EfficientTransactionSnapshot[]` | 保持中のトランザクションの状態を一覧にする。 |
| `checkpoint(maxBytes: number): ByteSequence` | 現在の記録をチェックポイントとして取り出し、再開用に保存する。 Export a storage checkpoint for this host-assigned namespace. |
| `static restore(source: Uint8Array, maxBytes: number, maxTransactions: number, namespace: string): EfficientTransactionStore` | 保存したチェックポイントを指定の名前空間で読み、追跡を再開する。 Restore all records or fail without returning a partial store. |

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L31) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage)

## inspectBoundInventory

**使う場面 / When to use**　受信した目録が手元の実ファイルに対応するかを調べたい。

**得られるもの / Outcome**　目録と指定した資料の対応を点検して、確認できた範囲を扱える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

Verify a BoundInventory record and inspect its declared file closure.

~~~typescript
inspectBoundInventory(source: Uint8Array, maxRecordBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectBoundInventory(source, maxRecordBytes, maxInventoryBytes, localMembers)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; projectId: string; kind: "full-project" | "musical-snapshot"; members: readonly Readonly<...>[]; availability: readonly Readonly<...>[]; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L186) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L435)

## inspectEfficientBlobChunk

**使う場面 / When to use**　分割して届いた素材の断片を点検したい。

**得られるもの / Outcome**　チャンクの位置・識別情報を読んで、対象素材のどの部分に当たるか確認できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a response against an already inspected request.

~~~typescript
inspectEfficientBlobChunk(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientBlobRequest>): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**呼び出し方 / Call** `await inspectEfficientBlobChunk(source, maxMessageBytes, request)`

**戻り値 / Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L404) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5786)

## inspectEfficientBlobRequest

**使う場面 / When to use**　大きな素材のどのバイト範囲を相手が要求しているか知りたい。

**得られるもの / Outcome**　Blob要求に基づき、送信対象の範囲を決められる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a bounded half-open request without obtaining any bytes.

~~~typescript
inspectEfficientBlobRequest(source: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**呼び出し方 / Call** `inspectEfficientBlobRequest(source, maxMessageBytes, maxChunkBytes)`

**戻り値 / Returns** `Readonly<{ blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L392) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5783)

## inspectEfficientCommitRequest

**使う場面 / When to use**　編集案を確定するよう要求されたホストで内容を点検したい。

**得られるもの / Outcome**　コミット要求の対象と条件を読み、現在の状態と照合する準備ができる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a commit request without applying it.

~~~typescript
inspectEfficientCommitRequest(source: Uint8Array, maxMessageBytes: number): Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>
~~~

**呼び出し方 / Call** `inspectEfficientCommitRequest(source, maxMessageBytes)`

**戻り値 / Returns** `Readonly<{ transactionId: string; proposalSha256: string; idempotencyKey: string; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1419) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5684)

## inspectEfficientCommitResult

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Correlate a receipt with the requested transaction, proposal and exact proposed result.

~~~typescript
inspectEfficientCommitResult(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientCommitRequest>, expectedResultSha256: string): Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>
~~~

**呼び出し方 / Call** `inspectEfficientCommitResult(source, maxMessageBytes, request, expectedResultSha256)`

**戻り値 / Returns** `Readonly<{ resultInventorySha256?: string; outcome: "unknown" | "applied" | "not-applied"; diagnostics: readonly Readonly<{ pointer?: string; path?: string; code: string; message: string; }>[]; transactionId: string; ... 4 more ...; inReplyTo: string | undefined; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1427) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5691)

## inspectEfficientFragmentRequest

**使う場面 / When to use**　譜面から相手が指定した部分だけを返したい。

**得られるもの / Outcome**　断片を選ぶ条件と要求の対象を把握できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect selector syntax and bounds without resolving documents or entities.

~~~typescript
inspectEfficientFragmentRequest(source: Uint8Array, maxMessageBytes: number, maxSelectors: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>
~~~

**呼び出し方 / Call** `inspectEfficientFragmentRequest(source, maxMessageBytes, maxSelectors)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; inventory: Readonly<{ sha256: string; byteLength: number; }>; maxBytes: number; includeDeclaredDependencies: boolean; selectors: readonly Readonly<...>[]; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L548) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5469)

## inspectEfficientFragmentResponse

**使う場面 / When to use**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの / Outcome**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect response coverage and inventory bindings, retaining the original envelope.

~~~typescript
inspectEfficientFragmentResponse(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>
~~~

**呼び出し方 / Call** `inspectEfficientFragmentResponse(source, maxMessageBytes, request, inventory)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L711) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5491)

## inspectEfficientInventoryRequest

**使う場面 / When to use**　共同制作の相手がどの目録を求めているか読みたい。

**得られるもの / Outcome**　受信した目録要求の内容を確認して応答の作成に使える。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a bounded inventory request and keep the original request bytes.

~~~typescript
inspectEfficientInventoryRequest(source: Uint8Array, maxByteLength: number): EfficientInventoryRequest
~~~

**呼び出し方 / Call** `inspectEfficientInventoryRequest(source, maxByteLength)`

**戻り値 / Returns** `EfficientInventoryRequest`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L68) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## inspectEfficientInventoryResponse

**使う場面 / When to use**　プロジェクトの目録を受け取った側で対象を確認したい。

**得られるもの / Outcome**　応答に宣言された転送対象を取得し、素材の取得に進める。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect an inventory publication while retaining the complete envelope bytes.

~~~typescript
inspectEfficientInventoryResponse(source: Uint8Array, maxMessageBytes: number, maxInventoryBytes: number, localMembers?: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>
~~~

**呼び出し方 / Call** `await inspectEfficientInventoryResponse(source, maxMessageBytes, maxInventoryBytes, localMembers)`

**戻り値 / Returns** `Promise<Readonly<{ inReplyTo?: string; messageId: string; original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L196) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5462)

## inspectEfficientProposal

**使う場面 / When to use**　曲への変更案を共同制作者と交換したい。

**得られるもの / Outcome**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a propose message without staging or applying its proposal.

~~~typescript
inspectEfficientProposal(source: Uint8Array, maxMessageBytes: number, maxProposalBytes: number, maxInventoryBytes: number, retainedInventories: readonly Awaited<ReturnType<typeof inspectBoundInventory>>[] = [], localDocuments?: Readonly<{ before: ReadonlyMap<string, ByteSequence>; after: ReadonlyMap<string, ByteSequence> }>): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**呼び出し方 / Call** `await inspectEfficientProposal(source, maxMessageBytes, maxProposalBytes, maxInventoryBytes, retainedInventories, localDocuments)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L944) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L333)

## inspectEfficientProposalStatus

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect one wire status without changing the caller's retained view.

~~~typescript
inspectEfficientProposalStatus(source: Uint8Array, maxMessageBytes: number): Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...
~~~

**呼び出し方 / Call** `inspectEfficientProposalStatus(source, maxMessageBytes)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; sequence: number; state: "rejected" | "waiting-resources" | "ready" | "discarded" | "expired" | "applied"; missingBlobs: readonly Readonly<...>[]; diagnostics: readonly Readonly<...>[];...`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1355) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5587)

## inspectEfficientTransactionRequest

**使う場面 / When to use**　以前の編集トランザクションの状態を照会したい。

**得られるもの / Outcome**　要求と状態スナップショットを使い、指定トランザクションの状況を呼び出し側に返せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Inspect a read or discard request without changing the transaction store.

~~~typescript
inspectEfficientTransactionRequest(source: Uint8Array, maxMessageBytes: number, operation: "statusRequest" | "discard"): Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>
~~~

**呼び出し方 / Call** `inspectEfficientTransactionRequest(source, maxMessageBytes, operation)`

**戻り値 / Returns** `Readonly<{ original: ByteSequence; operation: "statusRequest" | "discard"; messageId: string; inReplyTo: string | undefined; transactionId: string; proposalSha256: string; }>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1336) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5574)

## InventoryMemberAvailability

**使う場面 / When to use**　転送リストの各素材について何を用意するか決めたい。

**得られるもの / Outcome**　メンバーの識別情報や利用状況を追い、取得が必要なものを選べる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Verify a standalone BoundInventory record and inspect its declared file closure.

~~~typescript
type InventoryMemberAvailability = "missing" | "verified" | "identity-mismatch" | "manifest-view-mismatch"
~~~

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L108)

## makeEfficientBlobChunk

**使う場面 / When to use**　大きな素材の必要箇所だけを送信したい。

**得られるもの / Outcome**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Author a local blobChunk response from an exact, caller-supplied blob.

~~~typescript
makeEfficientBlobChunk(request: ReturnType<typeof inspectEfficientBlobRequest>, original: ByteSequence, messageId: string, maxChunkBytes: number, maxMessageBytes: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await makeEfficientBlobChunk(request, original, messageId, maxChunkBytes, maxMessageBytes)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L523) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## makeEfficientCommitResult

**使う場面 / When to use**　編集の確定要求に対する結果を呼び出し側に返したい。

**得られるもの / Outcome**　応答の作成と読み取りにより、確定の結果や受領記録を共有できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Serialize and validate an explicitly supplied outcome; does not apply the request.

~~~typescript
makeEfficientCommitResult(request: ReturnType<typeof inspectEfficientCommitRequest>, messageId: string, maxMessageBytes: number, expectedResultSha256: string, receipt: Readonly<{ outcome: "applied" | "not-applied" | "unknown"; resultInventorySha256?: string; diagnostics: readonly Readonly<{ code: string; message: string; path?: string; pointer?: string }>[]; }>): ByteSequence
~~~

**呼び出し方 / Call** `makeEfficientCommitResult(request, messageId, maxMessageBytes, expectedResultSha256, receipt)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L1451) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#standalone-core-migration-and-transaction-receipts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5689)

## makeEfficientProposal

**使う場面 / When to use**　曲への変更案を共同制作者と交換したい。

**得られるもの / Outcome**　送信時には提案を作成し、受信時には提案の対象と内容を調べられる。採用にはホストの確定処理を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Bind declared write scopes to two complete fixed 5.4 musical snapshots.

~~~typescript
makeEfficientProposal(baseSource: Uint8Array, resultSource: Uint8Array, intent: Uint8Array, limits: OstfpLimits & { maxProposalBytes: number; maxInventoryBytes: number; maxRecordBytes: number; maxMessageBytes: number; }): Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>
~~~

**呼び出し方 / Call** `await makeEfficientProposal(baseSource, resultSource, intent, limits)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; messageId: string; inReplyTo: string | undefined; transactionId: string; idempotencyKey: string; proposalId: string; proposalBytes: ByteSequence; ... 7 more ...; resultInventory: Readonly<...> | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L900) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L325)

## makeEfficientProposalStatus

**使う場面 / When to use**　提案がどの段階にあるかを記録し、相手に伝えたい。

**得られるもの / Outcome**　初期状態の作成、状態遷移、受信状態の確認をそれぞれの操作で扱える。診断は状態の問題を説明する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Serialize a retained wire state; host-pending evidence cannot be sent as a ProposalStatus.

~~~typescript
makeEfficientProposalStatus(snapshot: EfficientTransactionSnapshot, messageId: string, maxMessageBytes: number, inReplyTo?: string, diagnosticCode?: string): ByteSequence
~~~

**呼び出し方 / Call** `makeEfficientProposalStatus(snapshot, messageId, maxMessageBytes, inReplyTo, diagnosticCode)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/typescript/src/efficient_transactions.ts#L192) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5550)

## makeFullProjectInventory

**使う場面 / When to use**　転送前に、プロジェクトの受け渡しに必要なファイルを列挙したい。

**得られるもの / Outcome**　パッケージ全体を対象とする目録を組み立て、受信側と所有状況を比較できる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP.

~~~typescript
makeFullProjectInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**呼び出し方 / Call** `await makeFullProjectInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**戻り値 / Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L111) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L427)

## makeMusicalSnapshotInventory

**使う場面 / When to use**　生成や共同作業へ渡す楽曲スナップショットの構成を共有したい。

**得られるもの / Outcome**　対象を示す転送用目録を用意できる。楽曲スナップショットとプロジェクト全体の扱いを区別する。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange) · [OSTFP](../../../docs/OVERVIEW.md#project)

Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction.

~~~typescript
makeMusicalSnapshotInventory(source: Uint8Array, limits: OstfpLimits, maxInventoryBytes: number, maxRecordBytes: number): Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>
~~~

**呼び出し方 / Call** `await makeMusicalSnapshotInventory(source, limits, maxInventoryBytes, maxRecordBytes)`

**戻り値 / Returns** `Promise<Readonly<{ project: OstfpInspection<"5.4.0">; inventory: Readonly<{ original: ByteSequence; inventoryBytes: ByteSequence; inventoryIdentity: Readonly<ArtifactIdentity>; ... 4 more ...; bindingEvidence: readonly Readonly<...>[]; }>; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L120) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/musical_snapshot.mjs#L7)

## readBlobRange

**使う場面 / When to use**　大きな素材の必要箇所だけを送信したい。

**得られるもの / Outcome**　指定範囲のバイトを読み出せる。交換用のチャンクを作るときはチャンク作成操作を使う。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Serve one Efficient Exchange range through the host's authorized resolver.

~~~typescript
readBlobRange(source: Uint8Array, messageId: string, resolve: (request: ReturnType<typeof inspectEfficientBlobRequest>) => ByteSequence | null | Promise<ByteSequence | null>, limits: { readonly maxBlobBytes: number; readonly maxChunkBytes: number; readonly maxMessageBytes: number }): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await readBlobRange(source, messageId, resolve, limits)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L503) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange-peer.mjs#L16)

## reconstructEfficientBlobRecipe

**使う場面 / When to use**　分割転送した素材を受信側で復元したい。

**得られるもの / Outcome**　断片の集合または再構成レシピから、検査した素材のバイト列を得られる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Reconstruct exact output bytes from a standalone BlobRecipe and explicitly supplied immutable sources.

~~~typescript
reconstructEfficientBlobRecipe(source: Uint8Array, maxRecipeBytes: number, maxOutputBytes: number, maxSegments: number, localBlobs: ReadonlyMap<string, ByteSequence>): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await reconstructEfficientBlobRecipe(source, maxRecipeBytes, maxOutputBytes, maxSegments, localBlobs)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L834) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5830)

## resolveEfficientFragment

**使う場面 / When to use**　断片要求に対し、手元の資料から該当部分を探したい。

**得られるもの / Outcome**　セレクターで参照された部分を解決し、応答を用意する材料にできる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Build bounded fragment payload bytes from explicitly supplied, identity-checked local documents.

~~~typescript
resolveEfficientFragment(request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>, maxPayloadBytes: number): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await resolveEfficientFragment(request, inventory, localDocuments, maxPayloadBytes)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L597) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sdk-contract-coverage) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5482)

## restoreEfficientBlobChunk

**使う場面 / When to use**　転送されたチャンクの内容をバイト列として利用したい。

**得られるもの / Outcome**　受け取った断片からデータを取り出して再構成に回せる。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Restore a retained chunk by checking its original request and reply again.

~~~typescript
restoreEfficientBlobChunk(requestBytes: Uint8Array, replyBytes: Uint8Array, maxMessageBytes: number, maxChunkBytes: number): Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>
~~~

**呼び出し方 / Call** `await restoreEfficientBlobChunk(requestBytes, replyBytes, maxMessageBytes, maxChunkBytes)`

**戻り値 / Returns** `Promise<Readonly<{ chunkSha256: string; chunk: ByteSequence; blob: Readonly<{ sha256: string; byteLength: number; }>; offset: number; byteLength: number; original: ByteSequence; messageId: string; inReplyTo: string | undefined; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L422) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange-peer.mjs#L25)

## saveEfficientCheckpoint

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Never resubmits a write after an uncertain transport/storage failure.

~~~typescript
saveEfficientCheckpoint(storage: EfficientCheckpointStorage, namespace: string, expectedRevision: string | undefined, bytes: ByteSequence, maxBytes: number): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方 / Call** `await saveEfficientCheckpoint(storage, namespace, expectedRevision, bytes, maxBytes)`

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/efficient_checkpoint_storage.ts#L23) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5851)

## SqliteEfficientCheckpointStorage

**使う場面 / When to use**　編集を中断してもトランザクションを再開できるようにしたい。

**得られるもの / Outcome**　チェックポイントの記録・書き込み・保管先を扱える。SQLiteを使う場合は対応する保存実装を選ぶ。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

~~~typescript
SqliteEfficientCheckpointStorage
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(path, maxBytes)` | — |
| `close()` | 利用が終わったSQLite保存先との接続を閉じる。 |
| `read(namespace)` | 指定の名前空間に保存されたチェックポイントを読み込む。 |
| `replace(namespace, expectedRevision, data, operationId)` | 現在のリビジョンを照合してからチェックポイントを丸ごと書き換える。 Save by revision. An optional operation ID records a durable receipt in the same transaction. |
| `readSaveReceipt(namespace, expectedRevision, data, operationId)` | Read a receipt only when it matches the original save, without writing the checkpoint. |

[宣言 / Source](../../../sdk/typescript/storage/sqlite.mjs#L4) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection)

## verifyEfficientFragmentValues

**使う場面 / When to use**　受け取った断片を使う前に応答内容や値の対応を点検したい。

**得られるもの / Outcome**　断片の応答を読める。値の照合には検証関数に比較元を渡す。

**仕様分野 / Area**　[Efficient Exchange](../../../docs/OVERVIEW.md#exchange)

Compare each returned value with its exact local document when that document is supplied.

~~~typescript
verifyEfficientFragmentValues(source: Uint8Array, maxMessageBytes: number, request: ReturnType<typeof inspectEfficientFragmentRequest>, inventory: Awaited<ReturnType<typeof inspectBoundInventory>>, localDocuments: ReadonlyMap<string, ByteSequence>): Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>
~~~

**呼び出し方 / Call** `await verifyEfficientFragmentValues(source, maxMessageBytes, request, inventory, localDocuments)`

**戻り値 / Returns** `Promise<Readonly<{ valueEvidence: readonly Readonly<{ selectorId: string; status: string; }>[]; original: ByteSequence; messageId: string; inReplyTo: string | undefined; entryCount: number; omissionCount: number; selectionComplete: boolean; reportedDependencyClosure: unknown; }>>`

[宣言 / Source](../../../sdk/typescript/src/efficient_exchange.ts#L785) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#efficient-exchange-request-inspection) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L5495)
