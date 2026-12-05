<a id="typescript--inspect-and-resume-sessions"></a>
# TypeScript · セッションの参加・同期・再開を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/sessions.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/sessions.md)



セッションの参加・同期・再開を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [attachDraftSessionSnapshot](#attachdraftsessionsnapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [authorBaselinePreparedSession](#authorbaselinepreparedsession) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [authorDraftSessionSnapshot](#authordraftsessionsnapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [BaselineSessionEventEvidence](#baselinesessioneventevidence) | 参加者から届いた状態変更を受理できるか判断したい。 | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [BaselineSessionParticipant](#baselinesessionparticipant) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [commitBaselineSessionStateEvent](#commitbaselinesessionstateevent) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [DraftSessionInput](#draftsessioninput) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [ExternalOstfSession](#externalostfsession) | OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい | 許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。 |
| [initializeBaselineSessionHistory](#initializebaselinesessionhistory) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [inspectBaselineSessionStateEvent](#inspectbaselinesessionstateevent) | 参加者から届いた状態変更を受理できるか判断したい。 | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [inspectScorePerformancePlanRoute](#inspectscoreperformanceplanroute) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [projectDraftSessionLifecycleToBaseline](#projectdraftsessionlifecycletobaseline) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [readBaselineSessionHistory](#readbaselinesessionhistory) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [verifyBaselineSessionStateHistory](#verifybaselinesessionstatehistory) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verifyDraftSessionLifecycle](#verifydraftsessionlifecycle) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verifyDraftSessionSnapshot](#verifydraftsessionsnapshot) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |

## attachDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot) · [ES](../../../../es/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot)

**使う場面**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

スコア、ソース、歴史のメンバーを変更せずに準備されたスナップショットを追加します。

~~~typescript
attachDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number, id: string, path: string): Promise<ByteSequence>
~~~

**呼び出し方** `await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)`

**戻り値** `Promise<ByteSequence>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L266) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3775)

## authorBaselinePreparedSession

[EN](../../../../en/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession) · [ES](../../../../es/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession)

**使う場面**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

投稿者 0.7 の位置なしの準備されたスナップショットは、プロジェクトされたスコアに貼り付けられています。

~~~typescript
authorBaselinePreparedSession(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array, participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**呼び出し方** `await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L678) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4145)

## authorDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot) · [ES](../../../../es/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot)

**使う場面**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
authorDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number): Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>
~~~

**呼び出し方** `await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L48) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3773)

## BaselineSessionEventEvidence

[EN](../../../../en/sdk/reference/typescript/sessions.md#baselinesessioneventevidence) · [ES](../../../../es/sdk/reference/typescript/sessions.md#baselinesessioneventevidence) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#baselinesessioneventevidence)

**使う場面**　参加者から届いた状態変更を受理できるか判断したい。

**得られるもの**　ホストが保持するリビジョンと0.7版のイベントを照合できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
BaselineSessionEventEvidence
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `eventId: string` | — |
| `uncertaintyMs?: number` | — |
| `effectivePerformanceTick?: number` | — |

**この型を使う操作** [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline)

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L383)

## BaselineSessionParticipant

[EN](../../../../en/sdk/reference/typescript/sessions.md#baselinesessionparticipant) · [ES](../../../../es/sdk/reference/typescript/sessions.md#baselinesessionparticipant) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#baselinesessionparticipant)

**使う場面**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
BaselineSessionParticipant
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `participantId: string` | — |
| `kind: "human" \| "softwareAgent" \| "physicalRobot"` | — |
| `assignedTrackIds: readonly string[]` | — |

**この型を使う操作** [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) · [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle)

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L377)

## commitBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent)

**使う場面**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
commitBaselineSessionStateEvent(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, event: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>
~~~

**呼び出し方** `await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[宣言](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2132)

## DraftSessionInput

[EN](../../../../en/sdk/reference/typescript/sessions.md#draftsessioninput) · [ES](../../../../es/sdk/reference/typescript/sessions.md#draftsessioninput) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#draftsessioninput)

**使う場面**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
DraftSessionInput
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `sessionId: string` | — |
| `authorityParticipantId: string` | — |
| `performancePlanId: string` | — |
| `visitId: string` | — |
| `participants?: readonly BaselineSessionParticipant[]` | — |

**この型を使う操作** [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot)

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L8)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/typescript/sessions.md#externalostfsession) · [ES](../../../../es/sdk/reference/typescript/sessions.md#externalostfsession) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#externalostfsession)

**使う場面**　OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい。

**得られるもの**　許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。

**関連する仕様分野**　[DAW拡張機能](../../../../../OVERVIEW.ja.md#daw-extensions)

制御処理を直列化し、一つの外部OSTF文書を管理します。

~~~typescript
ExternalOstfSession
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `constructor(instanceId: string, original: ByteSequence, project: Projector, compareAndReplace?: Replace): ExternalOstfSession` | — |
| `get revision: number` | — |
| `get savedRevision: number` | — |
| `join(scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | 管理役は、許可された範囲と検証済みの操作処理だけを渡します。 |
| `replaceSubscription(subscriptionId: string, scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | 読み取り許可と編集ハンドラーを一緒に変更し、新しい購読を発行します。 |
| `notice(subscriptionId: string, afterRevision: number): ReturnType<ProjectSyncHost["notice"]>` | — |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | 購読に許可された範囲のビューを、要求した改訂以上で取得する。 |
| `leave(subscriptionId: string): void` | — |
| `apply(subscriptionId: string, revision: number, proposalId: string, operation: string, payload: ByteSequence): Promise<number>` | 確認済みの提案を、管理役が許可した処理で適用します。 |
| `undo(): number` | 確定した直前の編集を取り消して復元後の状態を得る。 直前に確定した編集を取り消し、新しい改訂を作ります。管理役が実行します。 |
| `redo(): number` | 取り消した編集を新しい改訂としてやり直します。管理役が実行します。 |
| `exportSnapshot(): Readonly<{ revision: number; artifact: ByteSequence }>` | 明示的な書き出しのために、現在の改訂の全体を返します。管理役が実行します。 |
| `save(): Promise<number>` | 結び付け済みの保存先で、照合と置換を原子的に行うアダプターを通じて保存します。管理役が実行します。 |
| `reloadSaved(expectedRevision: number, artifact: ByteSequence): number` | 検証済みの保存内容を、指定した改訂の未保存編集がないセッションへ読み込みます。管理役専用です。 |
| `discardAndReloadSaved(expectedRevision: number, artifact: ByteSequence): number` | 明示的な確認後、確認した作業中の改訂を検証済みの保存物に置き換えます。管理側専用です。 |
| `close(): void` | 管理役を停止し、すべての購読を失効させる。 |

[宣言](../../../../../../sdk/typescript/src/external-session.ts#L10) · [操作の契約](../../API_REFERENCE.md#share-an-external-ostf-session)

## initializeBaselineSessionHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory) · [ES](../../../../es/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory)

**使う場面**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
initializeBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, score: Uint8Array, snapshot: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方** `await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値** `Promise<EfficientCheckpointWrite>`

[宣言](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2130)

## inspectBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent)

**使う場面**　参加者から届いた状態変更を受理できるか判断したい。

**得られるもの**　ホストが保持するリビジョンと0.7版のイベントを照合できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

ホストの現在のレビューに対して 0.7 ステータスイベントの固定包装をチェックします。

~~~typescript
inspectBaselineSessionStateEvent(baselineScore: Uint8Array, snapshot: Uint8Array, event: Uint8Array, maxScoreBytes: number, maxDocumentBytes: number, authenticatedParticipantId: string, currentRevision: number, acceptedEvent?: Uint8Array): Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>
~~~

**呼び出し方** `await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)`

**戻り値** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L390) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4398)

## inspectScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute) · [ES](../../../../es/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute)

**使う場面**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

準備されたセッションなしで訪問タイミングをチェックします。

~~~typescript
inspectScorePerformancePlanRoute(source: Uint8Array, maxBytes: number, planId: string): Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>
~~~

**呼び出し方** `inspectScorePerformancePlanRoute(source, maxBytes, planId)`

**戻り値** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L109) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

[EN](../../../../en/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline) · [ES](../../../../es/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline)

**使う場面**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

0.7 セッションとしての独自のライフサイクルプロジェクトを再編します。

~~~typescript
projectDraftSessionLifecycleToBaseline(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], baselineScore: Uint8Array, maxDocumentBytes: number, authenticatedParticipantId: string, sessionId: string, evidence: readonly BaselineSessionEventEvidence[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>
~~~

**呼び出し方** `await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L605) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4383)

## readBaselineSessionHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#readbaselinesessionhistory) · [ES](../../../../es/sdk/reference/typescript/sessions.md#readbaselinesessionhistory) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#readbaselinesessionhistory)

**使う場面**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
readBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...
~~~

**呼び出し方** `await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[宣言](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2145)

## verifyBaselineSessionStateHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory) · [ES](../../../../es/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory)

**使う場面**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

信頼できる位置のない準備されたスナップショットと受信イベントから生じる状態。

~~~typescript
verifyBaselineSessionStateHistory(baselineScore: Uint8Array, snapshot: Uint8Array, events: readonly Uint8Array[], limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>
~~~

**呼び出し方** `await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L476) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4421)

## verifyDraftSessionLifecycle

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle) · [ES](../../../../es/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle)

**使う場面**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

明示的に提供されたライフサイクル記録を、通話者の認定された権限のアイデンティティを使用して確認する。

~~~typescript
verifyDraftSessionLifecycle(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>
~~~

**呼び出し方** `await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)`

**戻り値** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L291) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4343)

## verifyDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot) · [ES](../../../../es/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot)

**使う場面**　演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。

**得られるもの**　渡された資料との結び付きを照合できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~typescript
verifyDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...
~~~

**呼び出し方** `await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)`

**戻り値** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[宣言](../../../../../../sdk/typescript/src/native-session.ts#L258) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4140)
