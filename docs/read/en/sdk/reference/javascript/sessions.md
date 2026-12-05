# JavaScript · Inspect and resume sessions

[![English](../../../../../images/nav/lang-en.svg)](sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/javascript/sessions.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/javascript/sessions.md)



Inspect and resume sessions

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [attachDraftSessionSnapshot](#attachdraftsessionsnapshot) | Prepare the same starting material for all musicians. | Create a prepared session snapshot and attach it to a package while preserving the other members. |
| [authorBaselinePreparedSession](#authorbaselinepreparedsession) | Prepare a shared score for session participants using 5.4. | Create a prepared 0.7 snapshot linking participants and score, without specifying a start position. |
| [authorDraftSessionSnapshot](#authordraftsessionsnapshot) | Prepare the same starting material for all musicians. | Create a prepared session snapshot and attach it to a package while preserving the other members. |
| [commitBaselineSessionStateEvent](#commitbaselinesessionstateevent) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [ExternalOstfSession](#externalostfsession) | Share a song among several extensions in a DAW without OSTF integration. | Use one manager for scoped views, revision-checked edits, Undo and conditional saving. |
| [initializeBaselineSessionHistory](#initializebaselinesessionhistory) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [inspectBaselineSessionStateEvent](#inspectbaselinesessionstateevent) | Decide whether to accept a participant's state change. | Check the 0.7 event against the revision held by the host. |
| [inspectScorePerformancePlanRoute](#inspectscoreperformanceplanroute) | Find the order of bars when a song repeats or jumps. | Map score positions to playback order using the Visits and intervals in the saved finite plan. |
| [projectDraftSessionLifecycleToBaseline](#projectdraftsessionlifecycletobaseline) | Let another participant verify a session projected for a 5.4 host. | Reissue the state history in version 0.7. Supply the participant list separately to verify the projection. |
| [readBaselineSessionHistory](#readbaselinesessionhistory) | Record session changes and read them back after a restart. | Initialize a history, commit accepted events and retrieve the recorded history. |
| [verifyBaselineSessionStateHistory](#verifybaselinesessionstatehistory) | Verify session state from start and stop records. | For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host. |
| [verifyDraftSessionLifecycle](#verifydraftsessionlifecycle) | Verify session state from start and stop records. | For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host. |
| [verifyDraftSessionSnapshot](#verifydraftsessionsnapshot) | Check that a session snapshot refers to this project before playing. | Verify its binding against the supplied materials. |

## attachDraftSessionSnapshot

[JA](../../../../ja/sdk/reference/javascript/sessions.md#attachdraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#attachdraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#attachdraftsessionsnapshot)

**When to use**　Prepare the same starting material for all musicians.

**What you get**　Create a prepared session snapshot and attach it to a package while preserving the other members.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Attach one prepared snapshot without changing the Score, sources or history members.

~~~js
await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)
~~~

**Returns** `Promise<ByteSequence>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L266) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3775)

## authorBaselinePreparedSession

[JA](../../../../ja/sdk/reference/javascript/sessions.md#authorbaselinepreparedsession) · [ES](../../../../es/sdk/reference/javascript/sessions.md#authorbaselinepreparedsession) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#authorbaselinepreparedsession)

**When to use**　Prepare a shared score for session participants using 5.4.

**What you get**　Create a prepared 0.7 snapshot linking participants and score, without specifying a start position.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Author a positionless 0.7 prepared snapshot pinned to the projected Score.

~~~js
await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L678) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4145)

## authorDraftSessionSnapshot

[JA](../../../../ja/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot)

**When to use**　Prepare the same starting material for all musicians.

**What you get**　Create a prepared session snapshot and attach it to a package while preserving the other members.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~js
await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L48) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3773)

## commitBaselineSessionStateEvent

[JA](../../../../ja/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent)

**When to use**　Record session changes and read them back after a restart.

**What you get**　Initialize a history, commit accepted events and retrieve the recorded history.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~js
await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**Returns** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[Declaration](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2132)

## ExternalOstfSession

[JA](../../../../ja/sdk/reference/javascript/sessions.md#externalostfsession) · [ES](../../../../es/sdk/reference/javascript/sessions.md#externalostfsession) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#externalostfsession)

**When to use**　Share a song among several extensions in a DAW without OSTF integration.

**What you get**　Use one manager for scoped views, revision-checked edits, Undo and conditional saving.

**Relevant part of OSTF**　[DAW extensions](../../../../../OVERVIEW.md#daw-extensions)

Manage one external OSTF document in a serialized control process.

~~~js
ExternalOstfSession
~~~

**Public members**

| Declaration | Description |
|---|---|
| `new ExternalOstfSession(instanceId, original, project, compareAndReplace)` | — |
| `instance.revision` | — |
| `instance.savedRevision` | — |
| `instance.join(scope, edits)` | The manager passes only the authorized scope and validated operation handlers. |
| `instance.replaceSubscription(subscriptionId, scope, edits)` | Replace the read grant and edit handlers together, issuing a fresh subscription. |
| `instance.notice(subscriptionId, afterRevision)` | — |
| `instance.read(subscriptionId, minimumRevision)` | Read the view authorized for the subscription at the requested revision or newer. |
| `instance.leave(subscriptionId)` | — |
| `instance.apply(subscriptionId, revision, proposalId, operation, payload)` | Apply an explicitly confirmed proposal through its manager-authorized handler. |
| `instance.undo()` | You can cancel the previous editing and get the status after restoration. Restore the previous successful edit as a new revision. Manager only. |
| `instance.redo()` | Restore an undone edit as a new revision. Manager only. |
| `instance.exportSnapshot()` | Return the complete current revision for explicit export. Manager only. |
| `instance.save()` | Save only through the bound, atomic compare-and-replace storage adapter. Manager only. |
| `instance.reloadSaved(expectedRevision, artifact)` | Load a verified saved artifact into a clean session at the expected revision. Manager only. |
| `instance.discardAndReloadSaved(expectedRevision, artifact)` | After explicit confirmation, replace the reviewed working revision with a verified saved artifact. Manager only. |
| `instance.close()` | Stop the manager and revoke all subscriptions. |

[Declaration](../../../../../../sdk/typescript/src/external-session.ts#L10) · [Operation contract](../../API_REFERENCE.md#share-an-external-ostf-session)

## initializeBaselineSessionHistory

[JA](../../../../ja/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory)

**When to use**　Record session changes and read them back after a restart.

**What you get**　Initialize a history, commit accepted events and retrieve the recorded history.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~js
await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**Returns** `Promise<EfficientCheckpointWrite>`

[Declaration](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2130)

## inspectBaselineSessionStateEvent

[JA](../../../../ja/sdk/reference/javascript/sessions.md#inspectbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/javascript/sessions.md#inspectbaselinesessionstateevent) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#inspectbaselinesessionstateevent)

**When to use**　Decide whether to accept a participant's state change.

**What you get**　Check the 0.7 event against the revision held by the host.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Check the fixed 0.7 state-event envelope against the host's current revision.

~~~js
await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)
~~~

**Returns** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L390) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4398)

## inspectScorePerformancePlanRoute

[JA](../../../../ja/sdk/reference/javascript/sessions.md#inspectscoreperformanceplanroute) · [ES](../../../../es/sdk/reference/javascript/sessions.md#inspectscoreperformanceplanroute) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#inspectscoreperformanceplanroute)

**When to use**　Find the order of bars when a song repeats or jumps.

**What you get**　Map score positions to playback order using the Visits and intervals in the saved finite plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect finite Visit timing without a prepared session.

~~~js
inspectScorePerformancePlanRoute(source, maxBytes, planId)
~~~

**Returns** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L109) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

[JA](../../../../ja/sdk/reference/javascript/sessions.md#projectdraftsessionlifecycletobaseline) · [ES](../../../../es/sdk/reference/javascript/sessions.md#projectdraftsessionlifecycletobaseline) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#projectdraftsessionlifecycletobaseline)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Reissue an authenticated draft lifecycle as a distinct 0.7 session.

~~~js
await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L605) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4383)

## readBaselineSessionHistory

[JA](../../../../ja/sdk/reference/javascript/sessions.md#readbaselinesessionhistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#readbaselinesessionhistory) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#readbaselinesessionhistory)

**When to use**　Record session changes and read them back after a restart.

**What you get**　Initialize a history, commit accepted events and retrieve the recorded history.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~js
await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**Returns** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[Declaration](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2145)

## verifyBaselineSessionStateHistory

[JA](../../../../ja/sdk/reference/javascript/sessions.md#verifybaselinesessionstatehistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifybaselinesessionstatehistory) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#verifybaselinesessionstatehistory)

**When to use**　Verify session state from start and stop records.

**What you get**　For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Derive state from a trusted positionless prepared snapshot and received events.

~~~js
await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**Returns** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L476) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4421)

## verifyDraftSessionLifecycle

[JA](../../../../ja/sdk/reference/javascript/sessions.md#verifydraftsessionlifecycle) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifydraftsessionlifecycle) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#verifydraftsessionlifecycle)

**When to use**　Verify session state from start and stop records.

**What you get**　For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Validate explicitly supplied lifecycle records using the caller's authenticated authority identity.

~~~js
await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)
~~~

**Returns** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L291) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4343)

## verifyDraftSessionSnapshot

[JA](../../../../ja/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot) · [ZH](../../../../zh/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot)

**When to use**　Check that a session snapshot refers to this project before playing.

**What you get**　Verify its binding against the supplied materials.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~js
await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)
~~~

**Returns** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[Declaration](../../../../../../sdk/typescript/src/native-session.ts#L258) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4140)
