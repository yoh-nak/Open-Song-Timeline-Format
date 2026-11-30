<a id="javascript--inspect-and-resume-sessions"></a>
# JavaScript · 检查与恢复会话

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](sessions.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/sessions.md)



检查与恢复会话

[当前编程语言索引](README.md)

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

[声明](../../../../../../sdk/typescript/src/native-session.ts#L266) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3711)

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

[声明](../../../../../../sdk/typescript/src/native-session.ts#L678) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4081)

## authorDraftSessionSnapshot

[EN](../../../../en/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#authordraftsessionsnapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L48) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3709)

## commitBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/javascript/sessions.md#commitbaselinesessionstateevent)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2068)

## initializeBaselineSessionHistory

[EN](../../../../en/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#initializebaselinesessionhistory)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<EfficientCheckpointWrite>`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2066)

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

[声明](../../../../../../sdk/typescript/src/native-session.ts#L390) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4334)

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

[声明](../../../../../../sdk/typescript/src/native-session.ts#L605) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4319)

## readBaselineSessionHistory

[EN](../../../../en/sdk/reference/javascript/sessions.md#readbaselinesessionhistory) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#readbaselinesessionhistory) · [ES](../../../../es/sdk/reference/javascript/sessions.md#readbaselinesessionhistory)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)
~~~

**返回值** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2081)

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

[声明](../../../../../../sdk/typescript/src/native-session.ts#L476) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4357)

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

[声明](../../../../../../sdk/typescript/src/native-session.ts#L291) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4279)

## verifyDraftSessionSnapshot

[EN](../../../../en/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot) · [ES](../../../../es/sdk/reference/javascript/sessions.md#verifydraftsessionsnapshot)

**使用场景**　开始演奏前确认快照是否指向当前项目。

**可以获得什么**　将其绑定关系与提供的资料比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~js
await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)
~~~

**返回值** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L258) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4076)
