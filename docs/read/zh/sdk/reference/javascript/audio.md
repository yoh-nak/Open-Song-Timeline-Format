<a id="javascript--interpret-expression-and-process-audio"></a>
# JavaScript · 解释演奏表情与处理音频

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/javascript/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/javascript/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/javascript/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](audio.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/reference/javascript/audio.md)



解释演奏表情与处理音频

[当前编程语言索引](README.md)

| API | 使用场景 | 可以获得什么 |
|---|---|---|
| [interpretExpressionVelocity](#interpretexpressionvelocity) | 根据表情提出 MIDI 音符力度。 | 在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。 |
| [preflightPortableDspSerial](#preflightportabledspserial) | 在加载音频之前检查已保存的 DSP 图 | 检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。 |
| [renderPortableDspSerial](#renderportabledspserial) | 用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号 | 从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。 |
| [sampleExpressionSourceLane](#sampleexpressionsourcelane) | 在乐谱指定位置读取表情轨。 | 按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。 |
| [verifyDraftDspFallbackReplacement](#verifydraftdspfallbackreplacement) | 事先检查替换过期 DSP 备用音频的提案。 | 检查已有备用与替换候选的对应关系，辅助决定是否采纳。 |

## interpretExpressionVelocity

[EN](../../../../en/sdk/reference/javascript/audio.md#interpretexpressionvelocity) · [JA](../../../../ja/sdk/reference/javascript/audio.md#interpretexpressionvelocity) · [ES](../../../../es/sdk/reference/javascript/audio.md#interpretexpressionvelocity)

**使用场景**　综合谱面力度和表情指定，确定音符发声时的力度。

**可以获得什么**　在受支持的 Expression 条件下计算力度。修改原音符需另用写入操作。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound) · [Core](../../../../../OVERVIEW.zh.md#core)

![旋律的能量列的上升和速度的第一声音的提议](../../../../../images/api/zh/expression.svg)

横轴是谱面上的 tick，点为能量采样值。按本曲的规则，首个采样值 0.25 产生力度 60 的建议，谱面上已保存的音符力度仍为 80。

评估一个单源时钟速度地图与主机对限制的评论。

~~~js
await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)
~~~

**返回值** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[声明](../../../../../../sdk/typescript/src/expression.ts#L177) · [操作约定](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L475)

## preflightPortableDspSerial

[EN](../../../../en/sdk/reference/javascript/audio.md#preflightportabledspserial) · [JA](../../../../ja/sdk/reference/javascript/audio.md#preflightportabledspserial) · [ES](../../../../es/sdk/reference/javascript/audio.md#preflightportabledspserial)

**使用场景**　在加载音频之前检查已保存的 DSP 图。

**可以获得什么**　检查主输入、检测输入、帧数和资源上限，并确定离线渲染使用的原始归档和 DSP 文档。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

在不提供或处理 PCM 的情况下验证有资源上限的离线调用。

~~~js
await preflightPortableDspSerial(project, graphId, options)
~~~

**返回值** `Promise<SerialDspPreflight>`

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L646) · [调用示例](../../../../../../examples/sdk/check-dsp-parameter-contract.mjs#L26)

## renderPortableDspSerial

[EN](../../../../en/sdk/reference/javascript/audio.md#renderportabledspserial) · [JA](../../../../ja/sdk/reference/javascript/audio.md#renderportabledspserial) · [ES](../../../../es/sdk/reference/javascript/audio.md#renderportabledspserial)

**使用场景**　用已保存的 DSP 图处理音频，并按需给压缩器传入单独的检测信号。

**可以获得什么**　从采样率和声道数匹配的浮点 PCM 得到处理后的 PCM、补偿及尾段长度。外部检测信号通过输入端口 ID 指定。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

![通过直线基因和迪莱的左频道输入和输出样本](../../../../../images/api/zh/serial-delay.svg)

横轴为帧号。输入 +1 和 +0.25 在两帧后变为 −2 和 −0.5。图中为包含尾音的原始渲染输出。

执行新鲜的原始图表提交在明确提供的间接流动 float64le 输入。

~~~js
await renderPortableDspSerial(project, graphId, inputF64le, options)
~~~

**返回值** `Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>`

[声明](../../../../../../sdk/typescript/src/dsp-render.ts#L664) · [操作约定](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [调用示例](../../../../../../examples/sdk/check-adoption.mjs#L47)

## sampleExpressionSourceLane

[EN](../../../../en/sdk/reference/javascript/audio.md#sampleexpressionsourcelane) · [JA](../../../../ja/sdk/reference/javascript/audio.md#sampleexpressionsourcelane) · [ES](../../../../es/sdk/reference/javascript/audio.md#sampleexpressionsourcelane)

**使用场景**　读取指定 tick 的表情曲线值。

**可以获得什么**　按保存的插值规则计算受支持的控制轨，取得尚未应用到目标的值。

**所属规范领域**　[表达和DSP](../../../../../OVERVIEW.zh.md#sound)

![旋律的能量列的上升和速度的第一声音的提议](../../../../../images/api/zh/expression.svg)

横轴是谱面上的 tick，点为能量采样值。按本曲的规则，首个采样值 0.25 产生力度 60 的建议，谱面上已保存的音符力度仍为 80。

在目的地选择或解释之前,在其源时钟上展示一条线路。

~~~js
await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)
~~~

**返回值** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[声明](../../../../../../sdk/typescript/src/expression.ts#L50) · [操作约定](../../API_REFERENCE.md#sample-an-expression-source-lane) · [调用示例](../../../../../../sdk/typescript/tests/bytes.test.mjs#L441)

## verifyDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/javascript/audio.md#verifydraftdspfallbackreplacement) · [JA](../../../../ja/sdk/reference/javascript/audio.md#verifydraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/javascript/audio.md#verifydraftdspfallbackreplacement)

**使用场景**　事先检查替换过期 DSP 备用音频的提案。

**可以获得什么**　检查已有备用与替换候选的对应关系，辅助决定是否采纳。

**所属规范领域**　[制作](../../../../../OVERVIEW.zh.md#production) · [表达和DSP](../../../../../OVERVIEW.zh.md#sound)

验证一个被授权的落后替代,并返回被捕的候选人为主持委员会。

~~~js
await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)
~~~

**返回值** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[声明](../../../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [操作约定](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
