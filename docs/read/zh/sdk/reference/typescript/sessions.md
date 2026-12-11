<a id="typescript--inspect-and-resume-sessions"></a>
# TypeScript · 检查与恢复会话

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/sessions.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/sessions.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/sessions.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](sessions.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/sessions.md)



检查与恢复会话

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [attachDraftSessionSnapshot](#attachdraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [authorBaselinePreparedSession](#authorbaselinepreparedsession) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [authorDraftSessionSnapshot](#authordraftsessionsnapshot) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
| [BaselineSessionEventEvidence](#baselinesessioneventevidence) | 判断能否接受参与者发来的状态变更。 | 将 0.7 版事件与宿主持有的修订号比对。 |
| [BaselineSessionParticipant](#baselinesessionparticipant) | 为使用 5.4 的会话参与者准备同一份乐谱。 | 生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。 |
| [commitBaselineSessionStateEvent](#commitbaselinesessionstateevent) | 记录会话状态变更，在重启后重新读取。 | 可创建初始历史，提交已接受的事件，读取记录下来的历史。 |
| [DraftSessionInput](#draftsessioninput) | 为所有演奏者准备相同的起始资料。 | 创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。 |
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

[EN](../../../../en/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot) · [ES](../../../../es/sdk/reference/typescript/sessions.md#attachdraftsessionsnapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

添加一个准备的截图,而不会改变得分、来源或历史成员。

~~~typescript
attachDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number, id: string, path: string): Promise<ByteSequence>
~~~

**调用方式** `await attachDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes, id, path)`

**返回值** `Promise<ByteSequence>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L266) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3868)

## authorBaselinePreparedSession

[EN](../../../../en/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession) · [ES](../../../../es/sdk/reference/typescript/sessions.md#authorbaselinepreparedsession)

**使用场景**　为使用 5.4 的会话参与者准备同一份乐谱。

**可以获得什么**　生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

作者一个没有位置的 0.7 准备的截图粘贴到预定得分。

~~~typescript
authorBaselinePreparedSession(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, baselineScore: Uint8Array, participants: readonly BaselineSessionParticipant[], maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>
~~~

**调用方式** `await authorBaselinePreparedSession(source, limits, snapshot, baselineScore, participants, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; originalIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; outputIdentity: Readonly<ArtifactIdentity>; scoreIdentity: Readonly<...>; sourceArchiveIdentity: Readonly<...>; anchor: Readonly<...>; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L678) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4238)

## authorDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot) · [ES](../../../../es/sdk/reference/typescript/sessions.md#authordraftsessionsnapshot)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
authorDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, input: DraftSessionInput, maxDocumentBytes: number): Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>
~~~

**调用方式** `await authorDraftSessionSnapshot(source, limits, input, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; profileVersion: "0.1.0-draft.1"; recordType: "snapshot"; ... 8 more ...; stateRevision: 0; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L48) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L3866)

## BaselineSessionEventEvidence

[EN](../../../../en/sdk/reference/typescript/sessions.md#baselinesessioneventevidence) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#baselinesessioneventevidence) · [ES](../../../../es/sdk/reference/typescript/sessions.md#baselinesessioneventevidence)

**使用场景**　判断能否接受参与者发来的状态变更。

**可以获得什么**　将 0.7 版事件与宿主持有的修订号比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
BaselineSessionEventEvidence
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `eventId: string` | — |
| `uncertaintyMs?: number` | — |
| `effectivePerformanceTick?: number` | — |

**使用的** [projectDraftSessionLifecycleToBaseline](sessions.md#projectdraftsessionlifecycletobaseline)

[声明](../../../../../../sdk/typescript/src/native-session.ts#L383)

## BaselineSessionParticipant

[EN](../../../../en/sdk/reference/typescript/sessions.md#baselinesessionparticipant) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#baselinesessionparticipant) · [ES](../../../../es/sdk/reference/typescript/sessions.md#baselinesessionparticipant)

**使用场景**　为使用 5.4 的会话参与者准备同一份乐谱。

**可以获得什么**　生成 0.7 版准备快照，关联参与者与乐谱，尚不指定起始位置。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
BaselineSessionParticipant
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `participantId: string` | — |
| `kind: "human" \| "softwareAgent" \| "physicalRobot"` | — |
| `assignedTrackIds: readonly string[]` | — |

**使用的** [authorBaselinePreparedSession](sessions.md#authorbaselinepreparedsession) · [verifyDraftSessionLifecycle](sessions.md#verifydraftsessionlifecycle)

[声明](../../../../../../sdk/typescript/src/native-session.ts#L377)

## commitBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/typescript/sessions.md#commitbaselinesessionstateevent)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
commitBaselineSessionStateEvent(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, event: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>
~~~

**调用方式** `await commitBaselineSessionStateEvent(storage, namespace, maxBytes, event, limits, maxDocumentBytes, authenticatedParticipantId)`

**返回值** `Promise<Readonly<{ state: "conflict"; }> | Readonly<{ state: "unknown"; }> | Readonly<{ state: "replayed"; revision: string; stateRevision: number; }> | Readonly<{ ...; }>>`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L74) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2225)

## DraftSessionInput

[EN](../../../../en/sdk/reference/typescript/sessions.md#draftsessioninput) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#draftsessioninput) · [ES](../../../../es/sdk/reference/typescript/sessions.md#draftsessioninput)

**使用场景**　为所有演奏者准备相同的起始资料。

**可以获得什么**　创建已准备的会话快照，并在保留其他成员的前提下将其附加到包内。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
DraftSessionInput
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sessionId: string` | — |
| `authorityParticipantId: string` | — |
| `performancePlanId: string` | — |
| `visitId: string` | — |
| `participants?: readonly BaselineSessionParticipant[]` | — |

**使用的** [authorDraftSessionSnapshot](sessions.md#authordraftsessionsnapshot)

[声明](../../../../../../sdk/typescript/src/native-session.ts#L8)

## ExternalOstfSession

[EN](../../../../en/sdk/reference/typescript/sessions.md#externalostfsession) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#externalostfsession) · [ES](../../../../es/sdk/reference/typescript/sessions.md#externalostfsession)

**使用场景**　在未集成 OSTF 的 DAW 中让多个扩展共享一首歌。

**可以获得什么**　使用同一个管理器处理授权范围内的视图、按修订校验编辑、撤销与条件保存。

**所属规范领域**　[DAW 扩展](../../../../../OVERVIEW.zh.md#daw-extensions)

在串行控制进程中管理一个外部 OSTF 文档。

~~~typescript
ExternalOstfSession
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `constructor(instanceId: string, original: ByteSequence, project: Projector, compareAndReplace?: Replace): ExternalOstfSession` | — |
| `get revision: number` | — |
| `get savedRevision: number` | — |
| `join(scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | 管理器仅传递获准的范围和已验证的操作处理函数。 |
| `replaceSubscription(subscriptionId: string, scope: string, edits: ReadonlyMap<string, Edit> = new Map()): ProjectSyncSnapshot` | 同时替换读取权限和编辑处理程序，并签发新订阅。 |
| `notice(subscriptionId: string, afterRevision: number): ReturnType<ProjectSyncHost["notice"]>` | — |
| `read(subscriptionId: string, minimumRevision: number): ProjectSyncSnapshot` | 读取订阅获准访问的视图，修订号不低于请求值。 |
| `leave(subscriptionId: string): void` | — |
| `apply(subscriptionId: string, revision: number, proposalId: string, operation: string, payload: ByteSequence): Promise<number>` | 通过管理器授权的处理函数应用已明确确认的提案。 |
| `undo(): number` | 已确定的直前编辑取消并获得恢复后状态。 撤销上一次已确认的编辑并创建新修订。仅由管理器执行。 |
| `redo(): number` | 将已撤销的编辑重做为新修订。仅由管理器执行。 |
| `exportSnapshot(): Readonly<{ revision: number; artifact: ByteSequence }>` | 返回完整的当前修订以供显式导出。仅由管理器执行。 |
| `save(): Promise<number>` | 通过已绑定的存储适配器原子地比较并替换。仅由管理器执行。 |
| `reloadSaved(expectedRevision: number, artifact: ByteSequence): number` | 在预期修订处，将经过验证的已保存数据加载到没有未保存更改的会话中。仅供管理器使用。 |
| `discardAndReloadSaved(expectedRevision: number, artifact: ByteSequence): number` | 明确确认后，用已验证的保存产物替换已审阅的工作修订。仅管理方可执行。 |
| `close(): void` | 停止管理器并撤销所有订阅。 |

[声明](../../../../../../sdk/typescript/src/external-session.ts#L10) · [操作约定](../../API_REFERENCE.md#share-an-external-ostf-session)

## initializeBaselineSessionHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory) · [ES](../../../../es/sdk/reference/typescript/sessions.md#initializebaselinesessionhistory)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
initializeBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, score: Uint8Array, snapshot: Uint8Array, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<EfficientCheckpointWrite>
~~~

**调用方式** `await initializeBaselineSessionHistory(storage, namespace, maxBytes, score, snapshot, limits, maxDocumentBytes, authenticatedParticipantId)`

**返回值** `Promise<EfficientCheckpointWrite>`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L56) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2223)

## inspectBaselineSessionStateEvent

[EN](../../../../en/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent) · [ES](../../../../es/sdk/reference/typescript/sessions.md#inspectbaselinesessionstateevent)

**使用场景**　判断能否接受参与者发来的状态变更。

**可以获得什么**　将 0.7 版事件与宿主持有的修订号比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

查看固定 0.7 状态事件包对主机的当前审查。

~~~typescript
inspectBaselineSessionStateEvent(baselineScore: Uint8Array, snapshot: Uint8Array, event: Uint8Array, maxScoreBytes: number, maxDocumentBytes: number, authenticatedParticipantId: string, currentRevision: number, acceptedEvent?: Uint8Array): Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>
~~~

**调用方式** `await inspectBaselineSessionStateEvent(baselineScore, snapshot, event, maxScoreBytes, maxDocumentBytes, authenticatedParticipantId, currentRevision, acceptedEvent)`

**返回值** `Promise<Readonly<{ acceptedOriginal?: ByteSequence; scope: "baseline-session-state-event-envelope"; original: ByteSequence; originalSnapshot: ByteSequence; ... 4 more ...; replayed: boolean; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L390) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4491)

## inspectScorePerformancePlanRoute

[EN](../../../../en/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute) · [ES](../../../../es/sdk/reference/typescript/sessions.md#inspectscoreperformanceplanroute)

**使用场景**　查看有反复和跳转的歌曲中各小节的演奏顺序。

**可以获得什么**　根据已保存有限演奏计划中的 Visit 和区间顺序，将原谱位置与演奏顺序对应起来。

**所属规范领域**　[Core](../../../../../OVERVIEW.zh.md#core)

检查结束访问时间表,没有准备的会议。

~~~typescript
inspectScorePerformancePlanRoute(source: Uint8Array, maxBytes: number, planId: string): Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>
~~~

**调用方式** `inspectScorePerformancePlanRoute(source, maxBytes, planId)`

**返回值** `Readonly<{ planId: string; defaultRealization: "fixed" | "silent" | "unspecified"; visits: readonly Readonly<{ visitId: string; sourceTick: number; performanceTick: number; }>[]; visitSegments: readonly Readonly<...>[]; visitParts: readonly (readonly Readonly<...>[])[]; }>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L109) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts)

## projectDraftSessionLifecycleToBaseline

[EN](../../../../en/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline) · [ES](../../../../es/sdk/reference/typescript/sessions.md#projectdraftsessionlifecycletobaseline)

**使用场景**　让另一位参与者复核面向 5.4 宿主的会话。

**可以获得什么**　以 0.7 版重新生成状态历史。验证投影时需另行提供参与者列表。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

重复一个真实的草案生命周期作为一个单独的 0.7 次会议。

~~~typescript
projectDraftSessionLifecycleToBaseline(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], baselineScore: Uint8Array, maxDocumentBytes: number, authenticatedParticipantId: string, sessionId: string, evidence: readonly BaselineSessionEventEvidence[]): Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>
~~~

**调用方式** `await projectDraftSessionLifecycleToBaseline(source, limits, snapshot, events, baselineScore, maxDocumentBytes, authenticatedParticipantId, sessionId, evidence)`

**返回值** `Promise<Readonly<{ original: ByteSequence; output: ByteSequence; events: readonly Readonly<{ original: ByteSequence; output: ByteSequence; }>[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L605) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4476)

## readBaselineSessionHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#readbaselinesessionhistory) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#readbaselinesessionhistory) · [ES](../../../../es/sdk/reference/typescript/sessions.md#readbaselinesessionhistory)

**使用场景**　记录会话状态变更，在重启后重新读取。

**可以获得什么**　可创建初始历史，提交已接受的事件，读取记录下来的历史。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
readBaselineSessionHistory(storage: EfficientCheckpointStorage, namespace: string, maxBytes: number, limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...
~~~

**调用方式** `await readBaselineSessionHistory(storage, namespace, maxBytes, limits, maxDocumentBytes, authenticatedParticipantId)`

**返回值** `Promise<Readonly<{ revision: string; history: Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>;...`

[声明](../../../../../../sdk/typescript/src/baseline-session-storage.ts#L63) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L2238)

## verifyBaselineSessionStateHistory

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory) · [ES](../../../../es/sdk/reference/typescript/sessions.md#verifybaselinesessionstatehistory)

**使用场景**　用开始、停止记录验证会话当前状态。

**可以获得什么**　0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

来自一个可靠的位置无准备的截图和收到事件的状态。

~~~typescript
verifyBaselineSessionStateHistory(baselineScore: Uint8Array, snapshot: Uint8Array, events: readonly Uint8Array[], limits: OstfpLimits, maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>
~~~

**调用方式** `await verifyBaselineSessionStateHistory(baselineScore, snapshot, events, limits, maxDocumentBytes, authenticatedParticipantId)`

**返回值** `Promise<Readonly<{ originalSnapshot: ByteSequence; score: ByteSequence; sessionId: unknown; sessionStatus: "prepared" | "playing" | "stopped"; stateRevision: number; position: Readonly<...> | undefined; participants: readonly Readonly<...>[]; events: readonly ByteSequence[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L476) · [操作约定](../../API_REFERENCE.md#draft-ostfp-to-54) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4514)

## verifyDraftSessionLifecycle

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle) · [ES](../../../../es/sdk/reference/typescript/sessions.md#verifydraftsessionlifecycle)

**使用场景**　用开始、停止记录验证会话当前状态。

**可以获得什么**　0.7 版根据可信的准备快照及事件推导状态；草案则核对经宿主认证的权限信息。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

通过呼叫者的认证权威身份,明确确认提供的生命周期记录。

~~~typescript
verifyDraftSessionLifecycle(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, events: readonly Uint8Array[], maxDocumentBytes: number, authenticatedParticipantId: string): Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>
~~~

**调用方式** `await verifyDraftSessionLifecycle(source, limits, snapshot, events, maxDocumentBytes, authenticatedParticipantId)`

**返回值** `Promise<Readonly<{ participants?: readonly BaselineSessionParticipant[]; sessionId: string; stateRevision: number; sessionStatus: "prepared" | "playing" | "stopped"; visitId: string; events: readonly ByteSequence[]; }>>`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L291) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4436)

## verifyDraftSessionSnapshot

[EN](../../../../en/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot) · [JA](../../../../ja/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot) · [ES](../../../../es/sdk/reference/typescript/sessions.md#verifydraftsessionsnapshot)

**使用场景**　开始演奏前确认快照是否指向当前项目。

**可以获得什么**　将其绑定关系与提供的资料比对。

**所属规范领域**　[分布式会议](../../../../../OVERVIEW.zh.md#session)

~~~typescript
verifyDraftSessionSnapshot(source: Uint8Array, limits: OstfpLimits, snapshot: Uint8Array, maxDocumentBytes: number): Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...
~~~

**调用方式** `await verifyDraftSessionSnapshot(source, limits, snapshot, maxDocumentBytes)`

**返回值** `Promise<Readonly<{ original: ByteSequence; binding: Readonly<{ participants?: readonly Readonly<{ participantId: any; kind: any; assignedTrackIds: readonly any[]; }>[]; profile: "OSTF-Draft-Distributed-Session"; ... 10 more ...; stateRevision: 0; }>; visits: readonly Readonly<...>[]; visitSegments: readonly Readonly...`

[声明](../../../../../../sdk/typescript/src/native-session.ts#L258) · [操作约定](../../API_REFERENCE.md#generation-exchange-11-project-artifacts) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L4233)
