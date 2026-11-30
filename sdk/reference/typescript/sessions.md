# TypeScript · Inspect and resume sessions

セッションの参加・同期・再開を扱う。

[言語別索引 / Index](README.md)

## attachDraftSessionSnapshot

![attachDraftSessionSnapshot · function](../figures/typescript/api-attachDraftSessionSnapshot.svg)

Attach one prepared snapshot without changing the Score, sources or history members.

~~~typescript
attachDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number, id: string, path: string): Promise<ByteSequence>
~~~

**呼び出し方 / Call** `await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)`

**戻り値 / Returns** `Promise<ByteSequence>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L258) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3667)

## authorBaselinePreparedSession

![authorBaselinePreparedSession · function](../figures/typescript/api-authorBaselinePreparedSession.svg)

Author a positionless 0.7 prepared snapshot pinned to the projected Score.

~~~typescript
authorBaselinePreparedSession(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array, participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**呼び出し方 / Call** `await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L670) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4037)

## authorDraftSessionSnapshot

![authorDraftSessionSnapshot · function](../figures/typescript/api-authorDraftSessionSnapshot.svg)

~~~typescript
authorDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number): Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>
~~~

**呼び出し方 / Call** `await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L48) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L3665)

## BaselineSessionEventEvidence

![BaselineSessionEventEvidence · interface](../figures/typescript/api-BaselineSessionEventEvidence.svg)

~~~typescript
BaselineSessionEventEvidence
~~~

**公開メンバー / Members**

- `eventId: string`
- `uncertaintyMs?: number`
- `effectivePerformanceTick?: number`

**この型を使う操作 / Used by** [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline)

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L375)

## BaselineSessionParticipant

![BaselineSessionParticipant · interface](../figures/typescript/api-BaselineSessionParticipant.svg)

~~~typescript
BaselineSessionParticipant
~~~

**公開メンバー / Members**

- `participantId: string`
- `kind: "human" | "softwareAgent" | "physicalRobot"`
- `assignedTrackIds: readonly string[]`

**この型を使う操作 / Used by** [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) · [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle)

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L369)

## commitBaselineSessionStateEvent

![commitBaselineSessionStateEvent · function](../figures/typescript/api-commitBaselineSessionStateEvent.svg)

~~~typescript
commitBaselineSessionStateEvent(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, event: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>
~~~

**呼び出し方 / Call** `await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[宣言 / Source](../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2024)

## DraftSessionInput

![DraftSessionInput · interface](../figures/typescript/api-DraftSessionInput.svg)

~~~typescript
DraftSessionInput
~~~

**公開メンバー / Members**

- `sessionId: string`
- `authorityParticipantId: string`
- `performancePlanId: string`
- `visitId: string`
- `participants?: readonly BaselineSessionParticipant[]`

**この型を使う操作 / Used by** [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot)

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L8)

## initializeBaselineSessionHistory

![initializeBaselineSessionHistory · function](../figures/typescript/api-initializeBaselineSessionHistory.svg)

~~~typescript
initializeBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, score: Uint8Array, snapshot: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<EfficientCheckpointWrite>
~~~

**呼び出し方 / Call** `await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<EfficientCheckpointWrite>`

[宣言 / Source](../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2022)

## inspectBaselineSessionStateEvent

![inspectBaselineSessionStateEvent · function](../figures/typescript/api-inspectBaselineSessionStateEvent.svg)

Check the fixed 0.7 state-event envelope against the host's current revision.

**用途**　Baseline Session State Event — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectBaselineSessionStateEvent(baselineScore: Uint8Array, snapshot: Uint8Array, event: Uint8Array, maxScoreBytes: number, maxDocumentBytes: number, authenticatedParticipantId: string, currentRevision: number, acceptedEvent?: Uint8Array): Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>
~~~

**呼び出し方 / Call** `await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)`

**戻り値 / Returns** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L382) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4290)

## inspectScorePerformancePlanRoute

![inspectScorePerformancePlanRoute · function](../figures/typescript/api-inspectScorePerformancePlanRoute.svg)

Inspect finite Visit timing without a prepared session.

**用途**　Score Performance Plan Route — 保存状態を調べ、対象の情報を取り出す。

~~~typescript
inspectScorePerformancePlanRoute(source: Uint8Array, maxBytes: number, planId: string): Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>
~~~

**呼び出し方 / Call** `inspectScorePerformancePlanRoute(source, maxBytes, planId)`

**戻り値 / Returns** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L109) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

![projectDraftSessionLifecycleToBaseline · function](../figures/typescript/api-projectDraftSessionLifecycleToBaseline.svg)

Reissue an authenticated draft lifecycle as a distinct 0.7 session.

**用途**　Draft Session Lifecycle To Baseline — 目的に必要なデータを取り出す。

~~~typescript
projectDraftSessionLifecycleToBaseline(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], baselineScore: Uint8Array, maxDocumentBytes: number, authenticatedParticipantId: string, sessionId: string, evidence: readonly BaselineSessionEventEvidence[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>
~~~

**呼び出し方 / Call** `await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L597) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4275)

## readBaselineSessionHistory

![readBaselineSessionHistory · function](../figures/typescript/api-readBaselineSessionHistory.svg)

**用途**　Baseline Session History — 指定した入力から保存済みの情報を読み取る。

~~~typescript
readBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...
~~~

**呼び出し方 / Call** `await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[宣言 / Source](../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L2037)

## verifyBaselineSessionStateHistory

![verifyBaselineSessionStateHistory · function](../figures/typescript/api-verifyBaselineSessionStateHistory.svg)

Derive state from a trusted positionless prepared snapshot and received events.

**用途**　Baseline Session State History — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyBaselineSessionStateHistory(baselineScore: Uint8Array, snapshot: Uint8Array, events: readonly Uint8Array[], limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>
~~~

**呼び出し方 / Call** `await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L468) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4313)

## verifyDraftSessionLifecycle

![verifyDraftSessionLifecycle · function](../figures/typescript/api-verifyDraftSessionLifecycle.svg)

Validate explicitly supplied lifecycle records using the caller's authenticated authority identity.

**用途**　Draft Session Lifecycle — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftSessionLifecycle(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>
~~~

**呼び出し方 / Call** `await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)`

**戻り値 / Returns** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L283) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4235)

## verifyDraftSessionSnapshot

![verifyDraftSessionSnapshot · function](../figures/typescript/api-verifyDraftSessionSnapshot.svg)

**用途**　Draft Session Snapshot — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...
~~~

**呼び出し方 / Call** `await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)`

**戻り値 / Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[宣言 / Source](../../../sdk/typescript/src/native-session.ts#L250) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L4032)
