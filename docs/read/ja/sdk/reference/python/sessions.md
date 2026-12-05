<a id="python--inspect-and-resume-sessions"></a>
# Python · セッションの参加・同期・再開を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/python/sessions.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/python/sessions.md)



セッションの参加・同期・再開を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [attach_draft_session_snapshot](#attach_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [author_baseline_prepared_session](#author_baseline_prepared_session) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [author_draft_session_snapshot](#author_draft_session_snapshot) | 複数の演奏者が同じ資料で始められるようにしたい。 | 準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。 |
| [BaselinePreparedSession](#baselinepreparedsession) | 5.4の参加者に共通の譜面でセッションを準備したい。 | 参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。 |
| [commit_baseline_session_state_event](#commit_baseline_session_state_event) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [DraftSessionSnapshotVerification](#draftsessionsnapshotverification) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |
| [ExternalOstfSession](#externalostfsession) | OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい | 許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。 |
| [initialize_baseline_session_history](#initialize_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [inspect_baseline_session_state_event](#inspect_baseline_session_state_event) | 参加者から届いた状態変更を受理できるか判断したい。 | ホストが保持するリビジョンと0.7版のイベントを照合できる。 |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。 | 有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。 |
| [project_draft_session_lifecycle_to_baseline](#project_draft_session_lifecycle_to_baseline) | 5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。 | 状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。 |
| [read_baseline_session_history](#read_baseline_session_history) | セッションの状態変更を記録し、再開時に読み直したい。 | 開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。 |
| [verify_baseline_session_state_history](#verify_baseline_session_state_history) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_lifecycle](#verify_draft_session_lifecycle) | セッション開始・停止の記録から現在の状態を検証したい。 | 0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。 |
| [verify_draft_session_snapshot](#verify_draft_session_snapshot) | 演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。 | 渡された資料との結び付きを照合できる。 |

## attach_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#attach_draft_session_snapshot)

**使う場面**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

準備されたスナップショットを追加し、他のパッケージメンバーを保存します。

~~~python
attach_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int, identifier: str, path: str) -> ByteSequence
~~~

**呼び出し方** `attach_draft_session_snapshot(source, limits, snapshot, max_document_bytes, identifier, path)`

**戻り値** `ByteSequence`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L324) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## author_baseline_prepared_session

[EN](../../../../en/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [ES](../../../../es/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [ZH](../../../../zh/sdk/reference/python/sessions.md#author_baseline_prepared_session)

**使う場面**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

投稿者 0.7 の位置なしの準備されたスナップショットは、プロジェクトされたスコアに貼り付けられています。

~~~python
author_baseline_prepared_session(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray, participants: Sequence[dict[str, object]], max_document_bytes: int) -> BaselinePreparedSession
~~~

**呼び出し方** `author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)`

**戻り値** `BaselinePreparedSession`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L755) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#author_draft_session_snapshot)

**使う場面**　複数の演奏者が同じ資料で始められるようにしたい。

**得られるもの**　準備したセッションのスナップショットを作成し、添付操作で他のメンバーを保持したパッケージに保存できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
author_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *, session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str, participants: Sequence[dict[str, object]] | None=None) -> dict[str, object]
~~~

**呼び出し方** `author_draft_session_snapshot(source, limits, max_document_bytes, session_id=session_id, authority_participant_id=authority_participant_id, performance_plan_id=performance_plan_id, visit_id=visit_id, participants=participants)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L27) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2739)

## BaselinePreparedSession

[EN](../../../../en/sdk/reference/python/sessions.md#baselinepreparedsession) · [ES](../../../../es/sdk/reference/python/sessions.md#baselinepreparedsession) · [ZH](../../../../zh/sdk/reference/python/sessions.md#baselinepreparedsession)

**使う場面**　5.4の参加者に共通の譜面でセッションを準備したい。

**得られるもの**　参加者と譜面を結び付けた、開始位置を持たない0.7版の準備済みスナップショットを作れる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
BaselinePreparedSession
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `source_archive_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**この型を使う操作** [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L442)

## commit_baseline_session_state_event

[EN](../../../../en/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [ES](../../../../es/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [ZH](../../../../zh/sdk/reference/python/sessions.md#commit_baseline_session_state_event)

**使う場面**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方** `commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2632)

## DraftSessionSnapshotVerification

[EN](../../../../en/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [ES](../../../../es/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [ZH](../../../../zh/sdk/reference/python/sessions.md#draftsessionsnapshotverification)

**使う場面**　演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。

**得られるもの**　渡された資料との結び付きを照合できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
DraftSessionSnapshotVerification
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `anchor: dict[str, object]` | — |
| `visits: tuple[dict[str, object], ...]` | — |
| `visit_segments: tuple[dict[str, object], ...]` | — |

**この型を使う操作** [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot)

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L251)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/python/sessions.md#externalostfsession) · [ES](../../../../es/sdk/reference/python/sessions.md#externalostfsession) · [ZH](../../../../zh/sdk/reference/python/sessions.md#externalostfsession)

**使う場面**　OSTF非対応DAWの外で複数の拡張機能に同じ曲を共有したい。

**得られるもの**　許可範囲に応じたビュー、改訂を照合する編集、Undoと条件付き保存を一つの管理役で扱う。

**関連する仕様分野**　[DAW拡張機能](../../../../../OVERVIEW.ja.md#daw-extensions)

開いている外部ファイルを一つ管理します。呼び出し側がすべての呼び出しを直列化します。

~~~python
ExternalOstfSession
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `__init__(self, instance_id: str, original: ByteSequence, project: Projector, compare_and_replace: Replace \| None=None) -> None` | — |
| `revision: int (property)` | — |
| `saved_revision: int (property)` | — |
| `join(self, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | 管理役が許可した範囲と検証済みの操作処理だけを登録します。 |
| `replace_subscription(self, subscription_id: str, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | 読み取り許可と編集ハンドラーを一緒に変更し、新しい購読を発行します。 |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | — |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | 購読に許可された範囲のビューを、要求した改訂以上で取得する。 |
| `leave(self, subscription_id: str) -> None` | — |
| `apply(self, subscription_id: str, revision: int, proposal_id: str, operation: str, payload: ByteSequence) -> int` | 確認済みの提案を、許可された処理で適用します。 |
| `undo(self) -> int` | 確定した直前の編集を取り消して復元後の状態を得る。 直前に確定した編集を取り消し、新しい改訂を作ります。管理役が実行します。 |
| `redo(self) -> int` | 取り消した編集を新しい改訂としてやり直します。管理役が実行します。 |
| `export_snapshot(self) -> tuple[int, ByteSequence]` | 明示的な書き出しのために、現在の改訂の全体を返します。管理役が実行します。 |
| `save(self) -> int` | 結び付け済みのアダプターを通じて、照合と置換を原子的に行い保存します。管理役が実行します。 |
| `reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | 検証済みの保存内容を、指定した改訂の未保存編集がないセッションへ読み込みます。管理役専用です。 |
| `discard_and_reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | 明示的な確認後、確認した改訂を検証済みの保存物に置き換えます。管理側専用です。 |
| `close(self) -> None` | 管理役を停止し、すべての購読を失効させる。 |

[宣言](../../../../../../sdk/python/src/ostf_sdk/_external_session.py#L13) · [操作の契約](../../API_REFERENCE.md#share-an-external-ostf-session)

## initialize_baseline_session_history

[EN](../../../../en/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [ES](../../../../es/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#initialize_baseline_session_history)

**使う場面**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方** `initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2630)

## inspect_baseline_session_state_event

[EN](../../../../en/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [ES](../../../../es/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [ZH](../../../../zh/sdk/reference/python/sessions.md#inspect_baseline_session_state_event)

**使う場面**　参加者から届いた状態変更を受理できるか判断したい。

**得られるもの**　ホストが保持するリビジョンと0.7版のイベントを照合できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

ホストの現在のレビューに対して 0.7 ステータスイベントの固定包装をチェックします。

~~~python
inspect_baseline_session_state_event(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray, max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int, accepted_event: bytes | bytearray | None=None) -> dict[str, object]
~~~

**呼び出し方** `inspect_baseline_session_state_event(baseline_score, snapshot, event, max_score_bytes, max_document_bytes, authenticated_participant_id, current_revision, accepted_event)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L452) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2819)

## inspect_score_performance_plan_route

[EN](../../../../en/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [ES](../../../../es/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [ZH](../../../../zh/sdk/reference/python/sessions.md#inspect_score_performance_plan_route)

**使う場面**　リピートやジャンプのある曲で、どの小節をどんな順番で通るか確認したい。

**得られるもの**　有限の演奏計画に保存されたVisitと区間の順序から、譜面上の位置と演奏順を対応付けられる。

**関連する仕様分野**　[Core](../../../../../OVERVIEW.ja.md#core)

準備されたセッションなしで訪問タイミングをチェックします。

~~~python
inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]
~~~

**呼び出し方** `inspect_score_performance_plan_route(source, max_bytes, plan_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L123) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## project_draft_session_lifecycle_to_baseline

[EN](../../../../en/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [ES](../../../../es/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [ZH](../../../../zh/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline)

**使う場面**　5.4対応ホストに移したセッションを別の参加者が追試できるようにしたい。

**得られるもの**　状態履歴を0.7として再発行できる。投影検証には別途用意した参加者一覧を使う。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

0.7 セッションとしての独自のライフサイクルプロジェクトを再編します。

~~~python
project_draft_session_lifecycle_to_baseline(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str, session_id: str, evidence: Sequence[dict[str, object]]) -> dict[str, object]
~~~

**呼び出し方** `project_draft_session_lifecycle_to_baseline(source, limits, snapshot, events, baseline_score, max_document_bytes, authenticated_participant_id, session_id, evidence)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L687) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2807)

## read_baseline_session_history

[EN](../../../../en/sdk/reference/python/sessions.md#read_baseline_session_history) · [ES](../../../../es/sdk/reference/python/sessions.md#read_baseline_session_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#read_baseline_session_history)

**使う場面**　セッションの状態変更を記録し、再開時に読み直したい。

**得られるもの**　開始履歴を用意し、受理したイベントを確定して、記録された履歴を取得できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)
~~~

**呼び出し方** `read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2640)

## verify_baseline_session_state_history

[EN](../../../../en/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_baseline_session_state_history)

**使う場面**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

信頼できる位置のない準備されたスナップショットと受信イベントから生じる状態。

~~~python
verify_baseline_session_state_history(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**呼び出し方** `verify_baseline_session_state_history(baseline_score, snapshot, events, limits, max_document_bytes, authenticated_participant_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L541) · [操作の契約](../../API_REFERENCE.md#draft-ostfp-to-54) · [実際の呼び出し](../../../../../../examples/sdk/workshop/exchange.py#L17)

## verify_draft_session_lifecycle

[EN](../../../../en/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_draft_session_lifecycle)

**使う場面**　セッション開始・停止の記録から現在の状態を検証したい。

**得られるもの**　0.7では信頼する準備スナップショットとイベントから状態を導出する。草案ではホストが認証した権限情報と照合する。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

通話者によって認証された当局身元を使用してスタート/ストップ記録を確認します。

~~~python
verify_draft_session_lifecycle(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**呼び出し方** `verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)`

**戻り値** `dict[str, object]`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L350) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2773)

## verify_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [ZH](../../../../zh/sdk/reference/python/sessions.md#verify_draft_session_snapshot)

**使う場面**　演奏開始前にスナップショットが今回のプロジェクトを指しているか点検したい。

**得られるもの**　渡された資料との結び付きを照合できる。

**関連する仕様分野**　[配布セッション](../../../../../OVERVIEW.ja.md#session)

~~~python
verify_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int) -> DraftSessionSnapshotVerification
~~~

**呼び出し方** `verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)`

**戻り値** `DraftSessionSnapshotVerification`

[宣言](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L260) · [操作の契約](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [実際の呼び出し](../../../../../../sdk/python/tests/test_bytes.py#L2762)
