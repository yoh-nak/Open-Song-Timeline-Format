# Python · Inspect and resume sessions

[![English](../../../../../images/nav/lang-en.svg)](sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/sessions.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/python/sessions.md)



Inspect and resume sessions

[Binding index](README.md)

## attach_draft_session_snapshot

[JA](../../../../ja/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#attach_draft_session_snapshot)

**When to use**　Prepare the same starting material for all musicians.

**What you get**　Create a prepared session snapshot and attach it to a package while preserving the other members.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Attach one prepared snapshot while preserving other package members.

~~~python
attach_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int, identifier: str, path: str) -> ByteSequence
~~~

**Call** `attach_draft_session_snapshot(source, limits, snapshot, max_document_bytes, identifier, path)`

**Returns** `ByteSequence`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L324) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## author_baseline_prepared_session

[JA](../../../../ja/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [ES](../../../../es/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [ZH](../../../../zh/sdk/reference/python/sessions.md#author_baseline_prepared_session)

**When to use**　Prepare a shared score for session participants using 5.4.

**What you get**　Create a prepared 0.7 snapshot linking participants and score, without specifying a start position.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Author a positionless 0.7 prepared snapshot pinned to the projected Score.

~~~python
author_baseline_prepared_session(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray, participants: Sequence[dict[str, object]], max_document_bytes: int) -> BaselinePreparedSession
~~~

**Call** `author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)`

**Returns** `BaselinePreparedSession`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L755) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_session_snapshot

[JA](../../../../ja/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#author_draft_session_snapshot)

**When to use**　Prepare the same starting material for all musicians.

**What you get**　Create a prepared session snapshot and attach it to a package while preserving the other members.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
author_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *, session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str, participants: Sequence[dict[str, object]] | None=None) -> dict[str, object]
~~~

**Call** `author_draft_session_snapshot(source, limits, max_document_bytes, session_id=session_id, authority_participant_id=authority_participant_id, performance_plan_id=performance_plan_id, visit_id=visit_id, participants=participants)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L27) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2669)

## BaselinePreparedSession

[JA](../../../../ja/sdk/reference/python/sessions.md#baselinepreparedsession) · [ES](../../../../es/sdk/reference/python/sessions.md#baselinepreparedsession) · [ZH](../../../../zh/sdk/reference/python/sessions.md#baselinepreparedsession)

**When to use**　Prepare a shared score for session participants using 5.4.

**What you get**　Create a prepared 0.7 snapshot linking participants and score, without specifying a start position.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
BaselinePreparedSession
~~~

**Public members**

- `original: ByteSequence`
- `original_identity: ArtifactIdentity`
- `output: ByteSequence`
- `output_identity: ArtifactIdentity`
- `score_identity: ArtifactIdentity`
- `source_archive_identity: ArtifactIdentity`
- `anchor: dict[str, object]`

**Used by** [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L442)

## commit_baseline_session_state_event

[JA](../../../../ja/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [ES](../../../../es/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [ZH](../../../../zh/sdk/reference/python/sessions.md#commit_baseline_session_state_event)

**When to use**　Record session changes and read them back after a restart.

**What you get**　Initialize a history, commit accepted events and retrieve the recorded history.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)
~~~

**Call** `commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2616)

## DraftSessionSnapshotVerification

[JA](../../../../ja/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [ES](../../../../es/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [ZH](../../../../zh/sdk/reference/python/sessions.md#draftsessionsnapshotverification)

**When to use**　Check that a session snapshot refers to this project before playing.

**What you get**　Verify its binding against the supplied materials.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
DraftSessionSnapshotVerification
~~~

**Public members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `anchor: dict[str, object]`
- `visits: tuple[dict[str, object], ...]`
- `visit_segments: tuple[dict[str, object], ...]`

**Used by** [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot)

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L251)

## initialize_baseline_session_history

[JA](../../../../ja/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [ES](../../../../es/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#initialize_baseline_session_history)

**When to use**　Record session changes and read them back after a restart.

**What you get**　Initialize a history, commit accepted events and retrieve the recorded history.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)
~~~

**Call** `initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2614)

## inspect_baseline_session_state_event

[JA](../../../../ja/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [ES](../../../../es/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [ZH](../../../../zh/sdk/reference/python/sessions.md#inspect_baseline_session_state_event)

**When to use**　Decide whether to accept a participant's state change.

**What you get**　Check the 0.7 event against the revision held by the host.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Check the fixed 0.7 state-event envelope against the host's current revision.

~~~python
inspect_baseline_session_state_event(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray, max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int, accepted_event: bytes | bytearray | None=None) -> dict[str, object]
~~~

**Call** `inspect_baseline_session_state_event(baseline_score, snapshot, event, max_score_bytes, max_document_bytes, authenticated_participant_id, current_revision, accepted_event)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L452) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2749)

## inspect_score_performance_plan_route

[JA](../../../../ja/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [ES](../../../../es/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [ZH](../../../../zh/sdk/reference/python/sessions.md#inspect_score_performance_plan_route)

**When to use**　Find the order of bars when a song repeats or jumps.

**What you get**　Map score positions to playback order using the Visits and intervals in the saved finite plan.

**Relevant part of OSTF**　[Core](../../../../../OVERVIEW.md#core)

Inspect finite Visit timing without a prepared session.

~~~python
inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]
~~~

**Call** `inspect_score_performance_plan_route(source, max_bytes, plan_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L123) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## project_draft_session_lifecycle_to_baseline

[JA](../../../../ja/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [ES](../../../../es/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [ZH](../../../../zh/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline)

**When to use**　Let another participant verify a session projected for a 5.4 host.

**What you get**　Reissue the state history in version 0.7. Supply the participant list separately to verify the projection.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Reissue an authenticated draft lifecycle as a distinct 0.7 session.

~~~python
project_draft_session_lifecycle_to_baseline(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str, session_id: str, evidence: Sequence[dict[str, object]]) -> dict[str, object]
~~~

**Call** `project_draft_session_lifecycle_to_baseline(source, limits, snapshot, events, baseline_score, max_document_bytes, authenticated_participant_id, session_id, evidence)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L687) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2737)

## read_baseline_session_history

[JA](../../../../ja/sdk/reference/python/sessions.md#read_baseline_session_history) · [ES](../../../../es/sdk/reference/python/sessions.md#read_baseline_session_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#read_baseline_session_history)

**When to use**　Record session changes and read them back after a restart.

**What you get**　Initialize a history, commit accepted events and retrieve the recorded history.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)
~~~

**Call** `read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2624)

## verify_baseline_session_state_history

[JA](../../../../ja/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_baseline_session_state_history)

**When to use**　Verify session state from start and stop records.

**What you get**　For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Derive state from a trusted positionless prepared snapshot and received events.

~~~python
verify_baseline_session_state_history(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**Call** `verify_baseline_session_state_history(baseline_score, snapshot, events, limits, max_document_bytes, authenticated_participant_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L541) · [Operation contract](../../API_REFERENCE.md#draft-ostfp-to-54) · [Usage example](../../../../../../examples/sdk/workshop/exchange.py#L17)

## verify_draft_session_lifecycle

[JA](../../../../ja/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_draft_session_lifecycle)

**When to use**　Verify session state from start and stop records.

**What you get**　For 0.7, derive state from a trusted prepared snapshot and events. For the draft, check authority information authenticated by the host.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

Verify start/stop records using the authority identity authenticated by the caller.

~~~python
verify_draft_session_lifecycle(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**Call** `verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)`

**Returns** `dict[str, object]`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L350) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2703)

## verify_draft_session_snapshot

[JA](../../../../ja/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_draft_session_snapshot)

**When to use**　Check that a session snapshot refers to this project before playing.

**What you get**　Verify its binding against the supplied materials.

**Relevant part of OSTF**　[Distributed Session](../../../../../OVERVIEW.md#session)

~~~python
verify_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int) -> DraftSessionSnapshotVerification
~~~

**Call** `verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)`

**Returns** `DraftSessionSnapshotVerification`

[Declaration](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L260) · [Operation contract](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [Usage example](../../../../../../sdk/python/tests/test_bytes.py#L2692)
