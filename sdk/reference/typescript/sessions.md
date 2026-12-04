# TypeScript · Inspect and resume sessions

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/sessions.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/sessions.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/sessions.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/sessions.md)

セッションの参加・同期・再開を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [attachDraftSessionSnapshot](#attachdraftsessionsnapshot) | 複数の演奏者が同じ資料で始められるようにしたい | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [authorBaselinePreparedSession](#authorbaselinepreparedsession) | 5.4の参加者に共通の譜面でセッションを準備したい | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [authorDraftSessionSnapshot](#authordraftsessionsnapshot) | 複数の演奏者が同じ資料で始められるようにしたい | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [BaselineSessionEventEvidence](#baselinesessioneventevidence) | 参加者から届いた状態変更を受理できるか判断したい | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [BaselineSessionParticipant](#baselinesessionparticipant) | 5.4の参加者に共通の譜面でセッションを準備したい | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [commitBaselineSessionStateEvent](#commitbaselinesessionstateevent) | セッションの状態変更を記録し、再開時に読み直したい | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [DraftSessionInput](#draftsessioninput) | 複数の演奏者が同じ資料で始められるようにしたい | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [ExternalOstfSession](#externalostfsession) | OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい | 許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。 |
| [initializeBaselineSessionHistory](#initializebaselinesessionhistory) | セッションの状態変更を記録し、再開時に読み直したい | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [inspectBaselineSessionStateEvent](#inspectbaselinesessionstateevent) | 参加者から届いた状態変更を受理できるか判断したい | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [inspectScorePerformancePlanRoute](#inspectscoreperformanceplanroute) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [projectDraftSessionLifecycleToBaseline](#projectdraftsessionlifecycletobaseline) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [readBaselineSessionHistory](#readbaselinesessionhistory) | セッションの状態変更を記録し、再開時に読み直したい | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [verifyBaselineSessionStateHistory](#verifybaselinesessionstatehistory) | セッション開始・停止の記録から現在の状態を検証したい | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verifyDraftSessionLifecycle](#verifydraftsessionlifecycle) | セッション開始・停止の記録から現在の状態を検証したい | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verifyDraftSessionSnapshot](#verifydraftsessionsnapshot) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい | 渡された資料との結び付きを照合できる。 |

## attachDraftSessionSnapshot

**使う場面 / When to use**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの / Outcome**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Attach one prepared snapshot without changing the Score, sources or history members.

~~~typescript
attachDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number, id: string, path: string): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L266) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3748)

## authorBaselinePreparedSession

**使う場面 / When to use**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの / Outcome**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Author a positionless 0.7 prepared snapshot pinned to the projected Score.

~~~typescript
authorBaselinePreparedSession(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array, participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L678) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4118)

## authorDraftSessionSnapshot

**使う場面 / When to use**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの / Outcome**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
authorDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number): Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>
~~~

**呼び出し方 / Call** `await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L48) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3746)

## BaselineSessionEventEvidence

**使う場面 / When to use**　参加者から届いた状態変更を受理できるか判断したい。

**得られるもの / Outcome**　ホストが保持するリビジョンと0.7版のイベントを照合できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
BaselineSessionEventEvidence
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `eventId: string` | — |
| `uncertaintyMs?: number` | — |
| `effectivePerformanceTick?: number` | — |

**この型を使う操作 / Used by** [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline)

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L383)

## BaselineSessionParticipant

**使う場面 / When to use**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの / Outcome**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
BaselineSessionParticipant
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `participantId: string` | — |
| `kind: "human" \| "softwareAgent" \| "physicalRobot"` | — |
| `assignedTrackIds: readonly string[]` | — |

**この型を使う操作 / Used by** [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) · [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle)

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L377)

## commitBaselineSessionStateEvent

**使う場面 / When to use**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの / Outcome**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
commitBaselineSessionStateEvent(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, event: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>
~~~

**呼び出し方 / Call** `await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2105)

## DraftSessionInput

**使う場面 / When to use**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの / Outcome**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
DraftSessionInput
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sessionId: string` | — |
| `authorityParticipantId: string` | — |
| `performancePlanId: string` | — |
| `visitId: string` | — |
| `participants?: readonly BaselineSessionParticipant[]` | — |

**この型を使う操作 / Used by** [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot)

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L8)

## ExternalOstfSession

**使う場面 / When to use**　OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい。

**得られるもの / Outcome**　許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。

**仕様分野 / Area**　[DAW extensions](../../../docs/OVERVIEW.md#daw-extensions)

Manage one external OSTF document in a serialized control process.

~~~typescript
ExternalOstfSession
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `constructor(instanceId: string, original: ByteSequence, project: Projector, compareAndReplace?: Replace): ExternalOstfSession` | — |
| `get revision: number` | — |
| `get savedRevision: number` | — |
| `join(scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | The manager passes only the authorized scope and validated operation handlers. |
| `replaceSubscription(subscriptionId: string, scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | Replace the read grant and edit handlers together, issuing a fresh subscription. |
| `notice(subscriptionId: string, afterRevision: number): ReturnType<ProjectSyncHost["notice"]>` | — |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | 購読に許可された範囲のビューを、要求した改訂以上で取得する。 |
| `leave(subscriptionId: string): void` | — |
| `apply(subscriptionId: string, revision: number, proposalId: string, operation: string, payload: ByteSequence): Promise<number>` | Apply an explicitly confirmed proposal through its manager-authorized handler. |
| `undo(): number` | 確定した直前の編集を取り消して復元後の状態を得る。 Restore the previous successful edit as a new revision. Manager only. |
| `redo(): number` | Restore an undone edit as a new revision. Manager only. |
| `exportSnapshot(): Readonly<{ revision: number; artifact: ByteSequence }>` | Return the complete current revision for explicit export. Manager only. |
| `save(): Promise<number>` | Save only through the bound, atomic compare-and-replace storage adapter. Manager only. |
| `reloadSaved(expectedRevision: number, artifact: ByteSequence): number` | Load a verified saved artifact into a clean session at the expected revision. Manager only. |
| `discardAndReloadSaved(expectedRevision: number, artifact: ByteSequence): number` | After explicit confirmation, replace the reviewed working revision with a verified saved artifact. Manager only. |
| `close(): void` | 管理役を停止し、すべての購読を失効させる。 |

[宣言 / Source](../../../sdk/typescript/src/external-session.ts#L10) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#share-an-external-ostf-session)

## initializeBaselineSessionHistory

**使う場面 / When to use**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの / Outcome**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
initializeBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, score: Uint8Array, snapshot: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方 / Call** `await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2103)

## inspectBaselineSessionStateEvent

**使う場面 / When to use**　参加者から届いた状態変更を受理できるか判断したい。

**得られるもの / Outcome**　ホストが保持するリビジョンと0.7版のイベントを照合できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Check the fixed 0.7 state-event envelope against the host's current revision.

~~~typescript
inspectBaselineSessionStateEvent(baselineScore: Uint8Array, snapshot: Uint8Array, event: Uint8Array, maxScoreBytes: number, maxDocumentBytes: number, authenticatedParticipantId: string, currentRevision: number, acceptedEvent?: Uint8Array): Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>
~~~

**呼び出し方 / Call** `await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)`

**戻り値 / Returns** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L390) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4371)

## inspectScorePerformancePlanRoute

**使う場面 / When to use**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの / Outcome**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect finite Visit timing without a prepared session.

~~~typescript
inspectScorePerformancePlanRoute(source: Uint8Array, maxBytes: number, planId: string): Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>
~~~

**呼び出し方 / Call** `inspectScorePerformancePlanRoute(source, maxBytes, planId)`

**戻り値 / Returns** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L109) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Reissue an authenticated draft lifecycle as a distinct 0.7 session.

~~~typescript
projectDraftSessionLifecycleToBaseline(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], baselineScore: Uint8Array, maxDocumentBytes: number, authenticatedParticipantId: string, sessionId: string, evidence: readonly BaselineSessionEventEvidence[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>
~~~

**呼び出し方 / Call** `await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L605) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4356)

## readBaselineSessionHistory

**使う場面 / When to use**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの / Outcome**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
readBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...
~~~

**呼び出し方 / Call** `await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[宣言 / Source](../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2118)

## verifyBaselineSessionStateHistory

**使う場面 / When to use**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの / Outcome**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Derive state from a trusted positionless prepared snapshot and received events.

~~~typescript
verifyBaselineSessionStateHistory(baselineScore: Uint8Array, snapshot: Uint8Array, events: readonly Uint8Array[], limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>
~~~

**呼び出し方 / Call** `await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L476) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4394)

## verifyDraftSessionLifecycle

**使う場面 / When to use**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの / Outcome**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Validate explicitly supplied lifecycle records using the caller's authenticated authority identity.

~~~typescript
verifyDraftSessionLifecycle(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>
~~~

**呼び出し方 / Call** `await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L291) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4316)

## verifyDraftSessionSnapshot

**使う場面 / When to use**　演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。

**得られるもの / Outcome**　渡された資料との結び付きを照合できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~typescript
verifyDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...
~~~

**呼び出し方 / Call** `await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L258) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4113)
