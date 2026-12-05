<a id="javascript--inspect-and-resume-sessions"></a>
# JavaScript · 检查与恢复会话

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](sessions.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/sessions.md)



检查与恢复会话

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attachDraftSessionSnapshot](#attachdraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [authorBaselinePreparedSession](#authorbaselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [authorDraftSessionSnapshot](#authordraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [commitBaselineSessionStateEvent](#commitbaselinesessionstateevent) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [ExternalOstfSession](#externalostfsession) | 在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。 | 使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。 |
| [initializeBaselineSessionHistory](#initializebaselinesessionhistory) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [inspectBaselineSessionStateEvent](#inspectbaselinesessionstateevent) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [inspectScorePerformancePlanRoute](#inspectscoreperformanceplanroute) | 查看有反复和跳转的歌曲中各小节的演奏顺序。 | 根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。 |
| [projectDraftSessionLifecycleToBaseline](#projectdraftsessionlifecycletobaseline) | 让另一位参与者复核面向 5.4 宿主的会话。 | 以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。 |
| [readBaselineSessionHistory](#readbaselinesessionhistory) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [verifyBaselineSessionStateHistory](#verifybaselinesessionstatehistory) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verifyDraftSessionLifecycle](#verifydraftsessionlifecycle) | 用开始、停止记录验证会话当前状态。 | 0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。 |
| [verifyDraftSessionSnapshot](#verifydraftsessionsnapshot) | 开始演奏前确认快照是否指向当前项目。 | 将其绑定关系与提供的资料比对。 |

## attachDraftSessionSnapshot

[EN](../../../../en/sdk/reference/javascript/sessions.md#attachdraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#attachdraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#attachdraftsessionsnapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

添加一个准备的截图,而不会改变得分、来源或历史成员。

~~~js
await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)
~~~

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L266) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3775)

## authorBaselinePreparedSession

[EN](../../../../en/sdk/reference/javascript/sessions.md#authorbaselinepreparedsession) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#authorbaselinepreparedsession) · [ES](../../../../es/sdk/reference/javascript/sessions.md#authorbaselinepreparedsession)

**使用场景**　为使用 5.4 的会话参与者准备同一份乐谱。

**可以获得什么**　生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

作者一个没有位置的 0.7 准备的截图粘贴到预定得分。

~~~js
await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L678) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4145)

## authorDraftSessionSnapshot

[EN](../../../../en/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L48) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3773)

## commitBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2132)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/javascript/sessions.md#externalostfsession) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#externalostfsession) · [ES](../../../../es/sdk/reference/javascript/sessions.md#externalostfsession)

**使用场景**　在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。

**可以获得什么**　使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。

**所属规范领域**　[DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

在串行控制进程中管理一个外部 OSTF 文档。

~~~js
ExternalOstfSession
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `new ExternalOstfSession(instanceId, original, project, compareAndReplace)` | — |
| `instance.revision` | — |
| `instance.savedRevision` | — |
| `instance.join(scope, edits)` | 管理器仅传递获准的范围和已验证的操作处理函数。 |
| `instance.replaceSubscription(subscriptionId, scope, edits)` | 同时替换读取权限和编辑处理程序，并签发新订阅。 |
| `instance.notice(subscriptionId, afterRevision)` | — |
| `instance.read(subscriptionId, minimumRevision)` | 读取订阅获准访问的视图，修订号不低于请求值。 |
| `instance.leave(subscriptionId)` | — |
| `instance.apply(subscriptionId, revision, proposalId, operation, payload)` | 通过管理器授权的处理函数应用已明确确认的提案。 |
| `instance.undo()` | 已确定的直前编辑取消并获得恢复后状态。 撤销上一次已确认的编辑并创建新修订。仅由管理器执行。 |
| `instance.redo()` | 将已撤销的编辑重做为新修订。仅由管理器执行。 |
| `instance.exportSnapshot()` | 返回完整的当前修订以供显式导出。仅由管理器执行。 |
| `instance.save()` | 通过已绑定的存储适配器原子地比较并替换。仅由管理器执行。 |
| `instance.reloadSaved(expectedRevision, artifact)` | 在预期修订处，将经过验证的已保存数据加载到没有未保存更改的会话中。仅供管理器使用。 |
| `instance.discardAndReloadSaved(expectedRevision, artifact)` | 明确确认后，用已验证的保存产物替换已审阅的工作修订。仅管理方可执行。 |
| `instance.close()` | 停止管理器并撤销所有订阅。 |

[声明](../../../../../../sdk/typescript/src/external-session.ts#L10) · [操作约定](../../API_REFERENCE.md#share-an-external-ostf-session)

## initializeBaselineSessionHistory

[EN](../../../../en/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<EfficientCheckpointWrite>`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2130)

## inspectBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/javascript/sessions.md#inspectbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#inspectbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/javascript/sessions.md#inspectbaselinesessionstateevent)

**使用场景**　判断能否接受参与者发来的状态变更。

**可以获得什么**　将 0.7 版事件与宿主持有的修订号比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

查看固定 0.7 状态事件包对主机的当前审查。

~~~js
await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)
~~~

**返回值** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L390) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4398)

## inspectScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/javascript/sessions.md#inspectscoreperformanceplanroute) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#inspectscoreperformanceplanroute) · [ES](../../../../es/sdk/reference/javascript/sessions.md#inspectscoreperformanceplanroute)

**使用场景**　查看有反复和跳转的歌曲中各小节的演奏顺序。

**可以获得什么**　根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查结束访问时间表,没有准备的会议。

~~~js
inspectScorePerformancePlanRoute(source, maxBytes, planId)
~~~

**返回值** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L109) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

[EN](../../../../en/sdk/reference/javascript/sessions.md#projectdraftsessionlifecycletobaseline) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#projectdraftsessionlifecycletobaseline) · [ES](../../../../es/sdk/reference/javascript/sessions.md#projectdraftsessionlifecycletobaseline)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

重复一个真实的草案生命周期作为一个单独的 0.7 次会议。

~~~js
await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L605) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4383)

## readBaselineSessionHistory

[EN](../../../../en/sdk/reference/javascript/sessions.md#readbaselinesessionhistory) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#readbaselinesessionhistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#readbaselinesessionhistory)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2145)

## verifyBaselineSessionStateHistory

[EN](../../../../en/sdk/reference/javascript/sessions.md#verifybaselinesessionstatehistory) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#verifybaselinesessionstatehistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifybaselinesessionstatehistory)

**使用场景**　用开始、停止记录验证会话当前状态。

**可以获得什么**　0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

来自一个可靠的位置无准备的截图和收到事件的状态。

~~~js
await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L476) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4421)

## verifyDraftSessionLifecycle

[EN](../../../../en/sdk/reference/javascript/sessions.md#verifydraftsessionlifecycle) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#verifydraftsessionlifecycle) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifydraftsessionlifecycle)

**使用场景**　用开始、停止记录验证会话当前状态。

**可以获得什么**　0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

通过呼叫者的认证权威身份,明确确认提供的生命周期记录。

~~~js
await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L291) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4343)

## verifyDraftSessionSnapshot

[EN](../../../../en/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot)

**使用场景**　开始演奏前确认快照是否指向当前项目。

**可以获得什么**　将其绑定关系与提供的资料比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L258) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4140)
