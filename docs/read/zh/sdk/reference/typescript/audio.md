<a id="typescript--interpret-expression-and-process-audio"></a>
# TypeScript · 解释演奏表情与处理音频

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](audio.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/typescript/audio.md)



解释演奏表情与处理音频

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [ExpressionVelocityReview](#expressionvelocityreview) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [interpretExpressionVelocity](#interpretexpressionvelocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [preflightPortableDspSerial](#preflightportabledspserial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [renderPortableDspSerial](#renderportabledspserial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sampleExpressionSourceLane](#sampleexpressionsourcelane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [SerialDspInvocation](#serialdspinvocation) | 为串行 DSP 设置 PCM 格式和处理上限 | 设置采样率、声道数、尾段和处理上限，必要时传入侧链输入端口 ID 和 PCM。 |
| [SerialDspPreflight](#serialdsppreflight) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [SerialDspPreflightInvocation](#serialdsppreflightinvocation) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [verifyDraftDspFallbackReplacement](#verifydraftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |

## ExpressionVelocityReview

[EN](../../../../en/sdk/reference/typescript/audio.md#expressionvelocityreview) · [JA](../../../../ja/sdk/reference/typescript/audio.md#expressionvelocityreview) · [ES](../../../../es/sdk/reference/typescript/audio.md#expressionvelocityreview)

**使用场景**　综合谱面力度和表情指定，确定音符发声时的力度。

**可以获得什么**　在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound) · [Core](../../../../../OVERVIEW.zh.md#core)

~~~typescript
type ExpressionVelocityReview = Readonly<{ archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number; }>
~~~

**使用的** [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)

[声明](../../../../../../sdk/typescript/src/expression.ts#L172)

## interpretExpressionVelocity

[EN](../../../../en/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [JA](../../../../ja/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [ES](../../../../es/sdk/reference/typescript/audio.md#interpretexpressionvelocity)

**使用场景**　综合谱面力度和表情指定，确定音符发声时的力度。

**可以获得什么**　在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound) · [Core](../../../../../OVERVIEW.zh.md#core)

![旋律的能量列的上升和速度的第一声音的提议](../../../../../images/api/zh/expression.svg)

横轴是谱面上的 tick，点为能量采样值。按本曲的规则，首个采样值 0.25 产生力度 60 的建议，谱面上已保存的音符力度仍为 80。

评估一个单源时钟速度地图与主机对限制的评论。

~~~typescript
interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string, reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>
~~~

**调用方式** `await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)`

**返回值** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[声明](../../../../../../sdk/typescript/src/expression.ts#L177) · [操作约定](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L475)

## preflightPortableDspSerial

[EN](../../../../en/sdk/reference/typescript/audio.md#preflightportabledspserial) · [JA](../../../../ja/sdk/reference/typescript/audio.md#preflightportabledspserial) · [ES](../../../../es/sdk/reference/typescript/audio.md#preflightportabledspserial)

**使用场景**　在加载音频之前检查已保存的 DSP 图。

**可以获得什么**　检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

在不提供或处理 PCM 的情况下验证有资源上限的离线调用。

~~~typescript
preflightPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, options: SerialDspPreflightInvocation): Promise<SerialDspPreflight>
~~~

**调用方式** `await preflightPortableDspSerial(project, graphId, options)`

**返回值** `Promise<SerialDspPreflight>`

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L646) · [调用示例](../../../../../../examples/sdk/check-dsp-parameter-contract.mjs#L26)

## renderPortableDspSerial

[EN](../../../../en/sdk/reference/typescript/audio.md#renderportabledspserial) · [JA](../../../../ja/sdk/reference/typescript/audio.md#renderportabledspserial) · [ES](../../../../es/sdk/reference/typescript/audio.md#renderportabledspserial)

**使用场景**　用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号。

**可以获得什么**　从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

![通过直线基因和迪莱的左频道输入和输出样本](../../../../../images/api/zh/serial-delay.svg)

横轴为帧号。输入 +1 和 +0.25 在两帧后变为 −2 和 −0.5。图中为包含尾音的原始渲染输出。

执行新鲜的原始图表提交在明确提供的间接流动 float64le 输入。

~~~typescript
renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, inputF64le: Uint8Array, options: SerialDspInvocation): Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>
~~~

**调用方式** `await renderPortableDspSerial(project, graphId, inputF64le, options)`

**返回值** `Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>`

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L664) · [操作约定](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [调用示例](../../../../../../examples/sdk/check-adoption.mjs#L47)

## sampleExpressionSourceLane

[EN](../../../../en/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [JA](../../../../ja/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [ES](../../../../es/sdk/reference/typescript/audio.md#sampleexpressionsourcelane)

**使用场景**　读取指定 tick 的表情曲线值。

**可以获得什么**　按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

![旋律的能量列的上升和速度的第一声音的提议](../../../../../images/api/zh/expression.svg)

横轴是谱面上的 tick，点为能量采样值。按本曲的规则，首个采样值 0.25 产生力度 60 的建议，谱面上已保存的音符力度仍为 80。

在目的地选择或解释之前,在其源时钟上展示一条线路。

~~~typescript
sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>
~~~

**调用方式** `await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)`

**返回值** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[声明](../../../../../../sdk/typescript/src/expression.ts#L50) · [操作约定](../../API_REFERENCE.md#sample-an-expression-source-lane) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L441)

## SerialDspInvocation

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdspinvocation) · [JA](../../../../ja/sdk/reference/typescript/audio.md#serialdspinvocation) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdspinvocation)

**使用场景**　为串行 DSP 设置 PCM 格式和处理上限。

**可以获得什么**　设置采样率、声道数、尾段和处理上限，必要时传入侧链输入端口 ID 和 PCM。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~typescript
SerialDspInvocation
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `sampleRateHz: number` | — |
| `channels: 1 \| 2` | — |
| `includeTail: boolean` | — |
| `maxFrames: number` | — |
| `maxNodeSamples: number` | — |
| `maxDelaySamples: number` | — |
| `sidechain?: Readonly<{ portId: string; inputF64le: Uint8Array }>` | — |

**使用的** [renderPortableDspSerial](audio.md#renderportabledspserial)

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L505)

## SerialDspPreflight

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdsppreflight) · [JA](../../../../ja/sdk/reference/typescript/audio.md#serialdsppreflight) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdsppreflight)

**使用场景**　在加载音频之前检查已保存的 DSP 图。

**可以获得什么**　检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~typescript
SerialDspPreflight
~~~

**公开成员**

| 声明 | 说明 |
|---|---|
| `status: "ready"` | — |
| `operation: "offline-render"` | — |
| `graphId: string` | — |
| `archiveIdentity: Readonly<import("./index.js").ArtifactIdentity>` | — |
| `dspPath: string` | — |
| `dspVersion: string` | — |
| `dspSha256: string` | — |
| `sampleRateHz: number` | — |
| `inputFrames: number` | — |
| `requestedFrames: number` | — |
| `compensationFrames: number` | — |
| `tailFrames: number` | — |
| `main: Readonly<{ portId: string; channels: 1 \| 2 }>` | — |
| `sidechain?: Readonly<{ portId: string; channels: 1 \| 2; required: boolean; source: "silence" \| "provided" }>` | — |

**使用的** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L520)

## SerialDspPreflightInvocation

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdsppreflightinvocation) · [JA](../../../../ja/sdk/reference/typescript/audio.md#serialdsppreflightinvocation) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdsppreflightinvocation)

**使用场景**　在加载音频之前检查已保存的 DSP 图。

**可以获得什么**　检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

~~~typescript
type SerialDspPreflightInvocation = Omit<SerialDspInvocation, "sidechain"> & { readonly inputFrames: number; readonly sidechain?: Readonly<{ portId: string; channels: 1 | 2 }>; }
~~~

**使用的** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L515)

## verifyDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement)

**使用场景**　事先检查替换过期 DSP 备用音频的提案。

**可以获得什么**　检查已有备用与替换候选的对应关系，辅助决定是否采纳。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

验证一个被授权的落后替代,并返回被捕的候选人为主持委员会。

~~~typescript
verifyDraftDspFallbackReplacement(source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>
~~~

**调用方式** `await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)`

**返回值** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [操作约定](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
