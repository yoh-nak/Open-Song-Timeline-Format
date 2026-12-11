<a id="python--inspect-and-resume-sessions"></a>
# Python · 检查与恢复会话

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/python/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/python/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/python/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](sessions.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/python/sessions.md)



检查与恢复会话

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attach_draft_session_snapshot](#attach_draft_session_snapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [author_baseline_prepared_session](#author_baseline_prepared_session) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [author_draft_session_snapshot](#author_draft_session_snapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [BaselinePreparedSession](#baselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [commit_baseline_session_state_event](#commit_baseline_session_state_event) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [DraftSessionSnapshotVerification](#draftsessionsnapshotverification) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |
| [ExternalOstfSession](#externalostfsession) | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 |
| [initialize_baseline_session_history](#initialize_baseline_session_history) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [inspect_baseline_session_state_event](#inspect_baseline_session_state_event) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [inspect_score_performance_plan_route](#inspect_score_performance_plan_route) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [project_draft_session_lifecycle_to_baseline](#project_draft_session_lifecycle_to_baseline) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [read_baseline_session_history](#read_baseline_session_history) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [verify_baseline_session_state_history](#verify_baseline_session_state_history) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verify_draft_session_lifecycle](#verify_draft_session_lifecycle) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verify_draft_session_snapshot](#verify_draft_session_snapshot) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |

## attach_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [JA](../../../../ja/sdk/reference/python/sessions.md#attach_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#attach_draft_session_snapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

添加一个准备的截图,同时保留其他包成员。

~~~python
attach_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int, identifier: str, path: str) -> ByteSequence
~~~

**调用方式** `attach_draft_session_snapshot(source, limits, snapshot, max_document_bytes, identifier, path)`

**返回值** `ByteSequence`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L324) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## author_baseline_prepared_session

[EN](../../../../en/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [JA](../../../../ja/sdk/reference/python/sessions.md#author_baseline_prepared_session) · [ES](../../../../es/sdk/reference/python/sessions.md#author_baseline_prepared_session)

**使用场景**　为使用 5.4 的会话参与者准备同一份乐谱。

**可以获得什么**　生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

作者一个没有位置的 0.7 准备的截图粘贴到预定得分。

~~~python
author_baseline_prepared_session(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, baseline_score: bytes | bytearray, participants: Sequence[dict[str, object]], max_document_bytes: int) -> BaselinePreparedSession
~~~

**调用方式** `author_baseline_prepared_session(source, limits, snapshot, baseline_score, participants, max_document_bytes)`

**返回值** `BaselinePreparedSession`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L755) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54)

## author_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [JA](../../../../ja/sdk/reference/python/sessions.md#author_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#author_draft_session_snapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
author_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, max_document_bytes: int, *, session_id: str, authority_participant_id: str, performance_plan_id: str, visit_id: str, participants: Sequence[dict[str, object]] | None=None) -> dict[str, object]
~~~

**调用方式** `author_draft_session_snapshot(source, limits, max_document_bytes, session_id=session_id, authority_participant_id=authority_participant_id, performance_plan_id=performance_plan_id, visit_id=visit_id, participants=participants)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L27) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2902)

## BaselinePreparedSession

[EN](../../../../en/sdk/reference/python/sessions.md#baselinepreparedsession) · [JA](../../../../ja/sdk/reference/python/sessions.md#baselinepreparedsession) · [ES](../../../../es/sdk/reference/python/sessions.md#baselinepreparedsession)

**使用场景**　为使用 5.4 的会话参与者准备同一份乐谱。

**可以获得什么**　生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
BaselinePreparedSession
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `original_identity: ArtifactIdentity` | — |
| `output: ByteSequence` | — |
| `output_identity: ArtifactIdentity` | — |
| `score_identity: ArtifactIdentity` | — |
| `source_archive_identity: ArtifactIdentity` | — |
| `anchor: dict[str, object]` | — |

**使用的** [author_baseline_prepared_session](sessions.md#author_baseline_prepared_session)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L442)

## commit_baseline_session_state_event

[EN](../../../../en/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [JA](../../../../ja/sdk/reference/python/sessions.md#commit_baseline_session_state_event) · [ES](../../../../es/sdk/reference/python/sessions.md#commit_baseline_session_state_event)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)
~~~

**调用方式** `commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes, authenticated_participant_id)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L75) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2784)

## DraftSessionSnapshotVerification

[EN](../../../../en/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [JA](../../../../ja/sdk/reference/python/sessions.md#draftsessionsnapshotverification) · [ES](../../../../es/sdk/reference/python/sessions.md#draftsessionsnapshotverification)

**使用场景**　开始演奏前确认快照是否指向当前项目。

**可以获得什么**　将其绑定关系与提供的资料比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
DraftSessionSnapshotVerification
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `original: ByteSequence` | — |
| `binding: dict[str, object]` | — |
| `anchor: dict[str, object]` | — |
| `visits: tuple[dict[str, object], ...]` | — |
| `visit_segments: tuple[dict[str, object], ...]` | — |

**使用的** [verify_draft_session_snapshot](sessions.md#verify_draft_session_snapshot)

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L251)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/python/sessions.md#externalostfsession) · [JA](../../../../ja/sdk/reference/python/sessions.md#externalostfsession) · [ES](../../../../es/sdk/reference/python/sessions.md#externalostfsession)

**使用场景**　在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。

**可以获得什么**　使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。

**所属规范领域**　[DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

管理一个已打开的外部文件。调用方按顺序执行所有调用。

~~~python
ExternalOstfSession
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `__init__(self, instance_id: str, original: ByteSequence, project: Projector, compare_and_replace: Replace \| None=None) -> None` | — |
| `revision: int (property)` | — |
| `saved_revision: int (property)` | — |
| `join(self, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | 只注册管理器授权的范围和已验证的操作处理函数。 |
| `replace_subscription(self, subscription_id: str, scope: str, edits: Mapping[str, Edit] \| None=None) -> ProjectSyncSnapshot` | 同时替换读取权限和编辑处理程序，并签发新订阅。 |
| `notice(self, subscription_id: str, after_revision: int) -> dict[str, str \| int] \| None` | — |
| `read(self, subscription_id: str, minimum_revision: int) -> ProjectSyncSnapshot` | 读取订阅获准访问的视图，修订号不低于请求值。 |
| `leave(self, subscription_id: str) -> None` | — |
| `apply(self, subscription_id: str, revision: int, proposal_id: str, operation: str, payload: ByteSequence) -> int` | 通过获准的处理函数应用已明确确认的提案。 |
| `undo(self) -> int` | 已确定的直前编辑取消并获得恢复后状态。 撤销上一次已确认的编辑并创建新修订。仅由管理器执行。 |
| `redo(self) -> int` | 将已撤销的编辑重做为新修订。仅由管理器执行。 |
| `export_snapshot(self) -> tuple[int, ByteSequence]` | 返回完整的当前修订以供显式导出。仅由管理器执行。 |
| `save(self) -> int` | 通过已绑定的适配器原子地比较并替换以保存。仅由管理器执行。 |
| `reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | 在预期修订处，将经过验证的已保存数据加载到没有未保存更改的会话中。仅供管理器使用。 |
| `discard_and_reload_saved(self, expected_revision: int, artifact: ByteSequence) -> int` | 明确确认后，用已验证的保存产物替换已审阅的修订。仅管理方可执行。 |
| `close(self) -> None` | 停止管理器并撤销所有订阅。 |

[声明](../../../../../../sdk/python/src/ostf_sdk/_external_session.py#L13) · [操作约定](../../API_REFERENCE.md#share-an-external-ostf-session)

## initialize_baseline_session_history

[EN](../../../../en/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [JA](../../../../ja/sdk/reference/python/sessions.md#initialize_baseline_session_history) · [ES](../../../../es/sdk/reference/python/sessions.md#initialize_baseline_session_history)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)
~~~

**调用方式** `initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes, authenticated_participant_id)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2782)

## inspect_baseline_session_state_event

[EN](../../../../en/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [JA](../../../../ja/sdk/reference/python/sessions.md#inspect_baseline_session_state_event) · [ES](../../../../es/sdk/reference/python/sessions.md#inspect_baseline_session_state_event)

**使用场景**　判断能否接受参与者发来的状态变更。

**可以获得什么**　将 0.7 版事件与宿主持有的修订号比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

查看固定 0.7 状态事件包对主机的当前审查。

~~~python
inspect_baseline_session_state_event(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, event: bytes | bytearray, max_score_bytes: int, max_document_bytes: int, authenticated_participant_id: str, current_revision: int, accepted_event: bytes | bytearray | None=None) -> dict[str, object]
~~~

**调用方式** `inspect_baseline_session_state_event(baseline_score, snapshot, event, max_score_bytes, max_document_bytes, authenticated_participant_id, current_revision, accepted_event)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L452) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2982)

## inspect_score_performance_plan_route

[EN](../../../../en/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [JA](../../../../ja/sdk/reference/python/sessions.md#inspect_score_performance_plan_route) · [ES](../../../../es/sdk/reference/python/sessions.md#inspect_score_performance_plan_route)

**使用场景**　查看有反复和跳转的歌曲中各小节的演奏顺序。

**可以获得什么**　根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查结束访问时间表,没有准备的会议。

~~~python
inspect_score_performance_plan_route(source: bytes | bytearray, max_bytes: int, plan_id: str) -> dict[str, object]
~~~

**调用方式** `inspect_score_performance_plan_route(source, max_bytes, plan_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L123) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## project_draft_session_lifecycle_to_baseline

[EN](../../../../en/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [JA](../../../../ja/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline) · [ES](../../../../es/sdk/reference/python/sessions.md#project_draft_session_lifecycle_to_baseline)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

重复一个真实的草案生命周期作为一个单独的 0.7 次会议。

~~~python
project_draft_session_lifecycle_to_baseline(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], baseline_score: bytes | bytearray, max_document_bytes: int, authenticated_participant_id: str, session_id: str, evidence: Sequence[dict[str, object]]) -> dict[str, object]
~~~

**调用方式** `project_draft_session_lifecycle_to_baseline(source, limits, snapshot, events, baseline_score, max_document_bytes, authenticated_participant_id, session_id, evidence)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L687) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2970)

## read_baseline_session_history

[EN](../../../../en/sdk/reference/python/sessions.md#read_baseline_session_history) · [JA](../../../../ja/sdk/reference/python/sessions.md#read_baseline_session_history) · [ES](../../../../es/sdk/reference/python/sessions.md#read_baseline_session_history)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)
~~~

**调用方式** `read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id)`

[声明](../../../../../../sdk/python/src/ostf_sdk/_baseline_session_storage.py#L62) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2792)

## verify_baseline_session_state_history

[EN](../../../../en/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [JA](../../../../ja/sdk/reference/python/sessions.md#verify_baseline_session_state_history) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_baseline_session_state_history)

**使用场景**　用开始、停止记录验证会话当前状态。

**可以获得什么**　0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

来自一个可靠的位置无准备的截图和收到事件的状态。

~~~python
verify_baseline_session_state_history(baseline_score: bytes | bytearray, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], limits: OstfpLimits, max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**调用方式** `verify_baseline_session_state_history(baseline_score, snapshot, events, limits, max_document_bytes, authenticated_participant_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L541) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../examples/sdk/workshop/exchange.py#L17)

## verify_draft_session_lifecycle

[EN](../../../../en/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [JA](../../../../ja/sdk/reference/python/sessions.md#verify_draft_session_lifecycle) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_draft_session_lifecycle)

**使用场景**　用开始、停止记录验证会话当前状态。

**可以获得什么**　0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

检查启动/停止记录,使用通话者确认的权威身份。

~~~python
verify_draft_session_lifecycle(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, events: Sequence[bytes | bytearray], max_document_bytes: int, authenticated_participant_id: str) -> dict[str, object]
~~~

**调用方式** `verify_draft_session_lifecycle(source, limits, snapshot, events, max_document_bytes, authenticated_participant_id)`

**返回值** `dict[str, object]`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L350) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2936)

## verify_draft_session_snapshot

[EN](../../../../en/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [JA](../../../../ja/sdk/reference/python/sessions.md#verify_draft_session_snapshot) · [ES](../../../../es/sdk/reference/python/sessions.md#verify_draft_session_snapshot)

**使用场景**　开始演奏前确认快照是否指向当前项目。

**可以获得什么**　将其绑定关系与提供的资料比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~python
verify_draft_session_snapshot(source: bytes | bytearray, limits: OstfpLimits, snapshot: bytes | bytearray, max_document_bytes: int) -> DraftSessionSnapshotVerification
~~~

**调用方式** `verify_draft_session_snapshot(source, limits, snapshot, max_document_bytes)`

**返回值** `DraftSessionSnapshotVerification`

[声明](../../../../../../sdk/python/src/ostf_sdk/_native_session.py#L260) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/python/tests/test_bytes.py#L2925)
