# Python · Inspect and resume sessions

セッションの参加・同期・再開を扱う。

[言語別索引 / Index](README.md)

## attach_draft_session_snapshot

![attach_draft_session_snapshot · function](../figures/python/api-attach_draft_session_snapshot.svg)

Attach one prepared snapshot while preserving other package members.

~~~python
attach_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int, identifier: str, path: str) -> ByteSequence
~~~

**呼び出し方 / Call** `attach_draft_session_snapshot(source, limits, snapshot, max_document_bytes, identifier, path)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L316) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## author_baseline_prepared_session

![author_baseline_prepared_session · function](../figures/python/api-author_baseline_prepared_session.svg)

Author a positionless 0.7 prepared snapshot pinned to the projected Score.

~~~python
author_baseline_prepared_session(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray, participants: Sequence[dict[str, object]], max_document_bytes: int) -> BaselinePreparedSession
~~~

**呼び出し方 / Call** `author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)`

**戻り値 / Returns** `BaselinePreparedSession`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L747) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_session_snapshot

![author_draft_session_snapshot · function](../figures/python/api-author_draft_session_snapshot.svg)

~~~python
author_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *, session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str, participants: Sequence[dict[str, object]] | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_session_snapshot(source, limits, max_document_bytes, session_id=session_id, authority_participant_id=authority_participant_id, performance_plan_id=performance_plan_id, visit_id=visit_id, participants=participants)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2593)

## BaselinePreparedSession

![BaselinePreparedSession · class](../figures/python/api-BaselinePreparedSession.svg)

~~~python
BaselinePreparedSession
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `original_identity: ArtifactIdentity`
- `output: ByteSequence`
- `output_identity: ArtifactIdentity`
- `score_identity: ArtifactIdentity`
- `source_archive_identity: ArtifactIdentity`
- `anchor: dict[str, object]`

**この型を使う操作 / Used by** [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L434)

## commit_baseline_session_state_event

![commit_baseline_session_state_event · function](../figures/python/api-commit_baseline_session_state_event.svg)

~~~python
commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方 / Call** `commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2540)

## DraftSessionSnapshotVerification

![DraftSessionSnapshotVerification · class](../figures/python/api-DraftSessionSnapshotVerification.svg)

~~~python
DraftSessionSnapshotVerification
~~~

**公開メンバー / Members**

- `original: ByteSequence`
- `binding: dict[str, object]`
- `anchor: dict[str, object]`
- `visits: tuple[dict[str, object], ...]`
- `visit_segments: tuple[dict[str, object], ...]`

**この型を使う操作 / Used by** [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L243)

## initialize_baseline_session_history

![initialize_baseline_session_history · function](../figures/python/api-initialize_baseline_session_history.svg)

~~~python
initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方 / Call** `initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2538)

## inspect_baseline_session_state_event

![inspect_baseline_session_state_event · function](../figures/python/api-inspect_baseline_session_state_event.svg)

Check the fixed 0.7 state-event envelope against the host's current revision.

**用途**　baseline session state event — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_baseline_session_state_event(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray, max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int, accepted_event: bytes | bytearray | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_baseline_session_state_event(baseline_score, snapshot, event, max_score_bytes, max_document_bytes, authenticated_participant_id, current_revision, accepted_event)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L444) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2673)

## inspect_score_performance_plan_route

![inspect_score_performance_plan_route · function](../figures/python/api-inspect_score_performance_plan_route.svg)

Inspect finite Visit timing without a prepared session.

**用途**　score performance plan route — 保存状態を調べ、対象の情報を取り出す。

~~~python
inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_score_performance_plan_route(source, max_bytes, plan_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L123) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## project_draft_session_lifecycle_to_baseline

![project_draft_session_lifecycle_to_baseline · function](../figures/python/api-project_draft_session_lifecycle_to_baseline.svg)

Reissue an authenticated draft lifecycle as a distinct 0.7 session.

**用途**　draft session lifecycle to baseline — 目的に必要なデータを取り出す。

~~~python
project_draft_session_lifecycle_to_baseline(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str, session_id: str, evidence: Sequence[dict[str, object]]) -> dict[str, object]
~~~

**呼び出し方 / Call** `project_draft_session_lifecycle_to_baseline(source, limits, snapshot, events, baseline_score, max_document_bytes, authenticated_participant_id, session_id, evidence)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L679) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2661)

## read_baseline_session_history

![read_baseline_session_history · function](../figures/python/api-read_baseline_session_history.svg)

**用途**　baseline session history — 指定した入力から保存済みの情報を読み取る。

~~~python
read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方 / Call** `read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2548)

## verify_baseline_session_state_history

![verify_baseline_session_state_history · function](../figures/python/api-verify_baseline_session_state_history.svg)

Derive state from a trusted positionless prepared snapshot and received events.

**用途**　baseline session state history — 参照・識別情報・条件の一致を確認する。

~~~python
verify_baseline_session_state_history(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_baseline_session_state_history(baseline_score, snapshot, events, limits, max_document_bytes, authenticated_participant_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L533) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange.py#L17)

## verify_draft_session_lifecycle

![verify_draft_session_lifecycle · function](../figures/python/api-verify_draft_session_lifecycle.svg)

Verify start/stop records using the authority identity authenticated by the caller.

**用途**　draft session lifecycle — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_session_lifecycle(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L342) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2627)

## verify_draft_session_snapshot

![verify_draft_session_snapshot · function](../figures/python/api-verify_draft_session_snapshot.svg)

**用途**　draft session snapshot — 参照・識別情報・条件の一致を確認する。

~~~python
verify_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int) -> DraftSessionSnapshotVerification
~~~

**呼び出し方 / Call** `verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)`

**戻り値 / Returns** `DraftSessionSnapshotVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L252) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2616)
