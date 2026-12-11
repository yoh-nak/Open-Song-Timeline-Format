# Python · Inspect and resume sessions

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/python/sessions.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/python/sessions.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/python/sessions.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/python/sessions.md)

セッションの参加・同期・再開を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [attach_draft_session_snapshot](#attach_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [author_baseline_prepared_session](#author_baseline_prepared_session) | 5.4の参加者に共通の譜面でセッションを準備したい | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [author_draft_session_snapshot](#author_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [BaselinePreparedSession](#baselinepreparedsession) | 5.4の参加者に共通の譜面でセッションを準備したい | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [commit_baseline_session_state_event](#commit_baseline_session_state_event) | セッションの状態変更を記録し、再開時に読み直したい | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [DraftSessionSnapshotVerification](#draftsessionsnapshotverification) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい | 渡された資料との結び付きを照合できる。 |
| [ExternalOstfSession](#externalostfsession) | OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい | 許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。 |
| [initialize_baseline_session_history](#initialize_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [inspect_baseline_session_state_event](#inspect_baseline_session_state_event) | 参加者から届いた状態変更を受理できるか判断したい | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [project_draft_session_lifecycle_to_baseline](#project_draft_session_lifecycle_to_baseline) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [read_baseline_session_history](#read_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [verify_baseline_session_state_history](#verify_baseline_session_state_history) | セッション開始・停止の記録から現在の状態を検証したい | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_lifecycle](#verify_draft_session_lifecycle) | セッション開始・停止の記録から現在の状態を検証したい | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_snapshot](#verify_draft_session_snapshot) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい | 渡された資料との結び付きを照合できる。 |

## attach_draft_session_snapshot

**使う場面 / When to use**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの / Outcome**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Attach one prepared snapshot while preserving other package members.

~~~python
attach_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int, identifier: str, path: str) -> ByteSequence
~~~

**呼び出し方 / Call** `attach_draft_session_snapshot(source, limits, snapshot, max_document_bytes, identifier, path)`

**戻り値 / Returns** `ByteSequence`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L324) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## author_baseline_prepared_session

**使う場面 / When to use**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの / Outcome**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Author a positionless 0.7 prepared snapshot pinned to the projected Score.

~~~python
author_baseline_prepared_session(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray, participants: Sequence[dict[str, object]], max_document_bytes: int) -> BaselinePreparedSession
~~~

**呼び出し方 / Call** `author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)`

**戻り値 / Returns** `BaselinePreparedSession`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L755) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_session_snapshot

**使う場面 / When to use**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの / Outcome**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
author_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *, session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str, participants: Sequence[dict[str, object]] | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `author_draft_session_snapshot(source, limits, max_document_bytes, session_id=session_id, authority_participant_id=authority_participant_id, performance_plan_id=performance_plan_id, visit_id=visit_id, participants=participants)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L27) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2902)

## BaselinePreparedSession

**使う場面 / When to use**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの / Outcome**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
BaselinePreparedSession
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `source_archive_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**この型を使う操作 / Used by** [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L442)

## commit_baseline_session_state_event

**使う場面 / When to use**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの / Outcome**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方 / Call** `commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2784)

## DraftSessionSnapshotVerification

**使う場面 / When to use**　演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。

**得られるもの / Outcome**　渡された資料との結び付きを照合できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
DraftSessionSnapshotVerification
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `anchor: dict[str, object]` | — |
| `visits: tuple[dict[str, object], ...]` | — |
| `visit_segments: tuple[dict[str, object], ...]` | — |

**この型を使う操作 / Used by** [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot)

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L251)

## ExternalOstfSession

**使う場面 / When to use**　OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい。

**得られるもの / Outcome**　許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。

**仕様分野 / Area**　[DAW extensions](../../../docs/OVERVIEW.md#daw-extensions)

Manage a single open external artifact. The caller serializes all calls.

~~~python
ExternalOstfSession
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `__init__(self, instance_id: str, original: ByteSequence, project: Projector, compare_and_replace: Replace \| None=None) -> None` | — |
| `revision: int (property)` | — |
| `saved_revision: int (property)` | — |
| `join(self, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | Register only the scope and validated operation handlers authorized by the manager. |
| `replace_subscription(self, subscription_id: str, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | Replace the read grant and edit handlers together, issuing a fresh subscription. |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | — |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | 購読に許可された範囲のビューを、要求した改訂以上で取得する。 |
| `leave(self, subscription_id: str) -> None` | — |
| `apply(self, subscription_id: str, revision: int, proposal_id: str, operation: str, payload: ByteSequence) -> int` | Apply an explicitly confirmed proposal through its authorized handler. |
| `undo(self) -> int` | 確定した直前の編集を取り消して復元後の状態を得る。 Restore the previous successful edit as a new revision. Manager only. |
| `redo(self) -> int` | Restore an undone edit as a new revision. Manager only. |
| `export_snapshot(self) -> tuple[int, ByteSequence]` | Return the complete current revision for explicit export. Manager only. |
| `save(self) -> int` | Save through the bound, atomic compare-and-replace adapter. Manager only. |
| `reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | Load a verified saved artifact into a clean session at the expected revision. Manager only. |
| `discard_and_reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | After explicit confirmation, replace the reviewed revision with a verified saved artifact. Manager only. |
| `close(self) -> None` | 管理役を停止し、すべての購読を失効させる。 |

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_external_session.py#L13) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#share-an-external-ostf-session)

## initialize_baseline_session_history

**使う場面 / When to use**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの / Outcome**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方 / Call** `initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2782)

## inspect_baseline_session_state_event

**使う場面 / When to use**　参加者から届いた状態変更を受理できるか判断したい。

**得られるもの / Outcome**　ホストが保持するリビジョンと0.7版のイベントを照合できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Check the fixed 0.7 state-event envelope against the host's current revision.

~~~python
inspect_baseline_session_state_event(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray, max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int, accepted_event: bytes | bytearray | None=None) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_baseline_session_state_event(baseline_score, snapshot, event, max_score_bytes, max_document_bytes, authenticated_participant_id, current_revision, accepted_event)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L452) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2982)

## inspect_score_performance_plan_route

**使う場面 / When to use**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの / Outcome**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**仕様分野 / Area**　[Core](../../../docs/OVERVIEW.md#core)

Inspect finite Visit timing without a prepared session.

~~~python
inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `inspect_score_performance_plan_route(source, max_bytes, plan_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L123) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts)

## project_draft_session_lifecycle_to_baseline

**使う場面 / When to use**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの / Outcome**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Reissue an authenticated draft lifecycle as a distinct 0.7 session.

~~~python
project_draft_session_lifecycle_to_baseline(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str, session_id: str, evidence: Sequence[dict[str, object]]) -> dict[str, object]
~~~

**呼び出し方 / Call** `project_draft_session_lifecycle_to_baseline(source, limits, snapshot, events, baseline_score, max_document_bytes, authenticated_participant_id, session_id, evidence)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L687) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2970)

## read_baseline_session_history

**使う場面 / When to use**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの / Outcome**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方 / Call** `read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2792)

## verify_baseline_session_state_history

**使う場面 / When to use**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの / Outcome**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Derive state from a trusted positionless prepared snapshot and received events.

~~~python
verify_baseline_session_state_history(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_baseline_session_state_history(baseline_score, snapshot, events, limits, max_document_bytes, authenticated_participant_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L541) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し / Example](../../../examples/sdk/workshop/exchange.py#L17)

## verify_draft_session_lifecycle

**使う場面 / When to use**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの / Outcome**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

Verify start/stop records using the authority identity authenticated by the caller.

~~~python
verify_draft_session_lifecycle(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**呼び出し方 / Call** `verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)`

**戻り値 / Returns** `dict[str, object]`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L350) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2936)

## verify_draft_session_snapshot

**使う場面 / When to use**　演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。

**得られるもの / Outcome**　渡された資料との結び付きを照合できる。

**仕様分野 / Area**　[Distributed Session](../../../docs/OVERVIEW.md#session)

~~~python
verify_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int) -> DraftSessionSnapshotVerification
~~~

**呼び出し方 / Call** `verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)`

**戻り値 / Returns** `DraftSessionSnapshotVerification`

[宣言 / Source](../../../sdk/python/src/ostf_sdk/_native_session.py#L260) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し / Example](../../../sdk/python/tests/test_bytes.py#L2925)
