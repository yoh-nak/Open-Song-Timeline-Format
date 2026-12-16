# TypeScript · Interpret expression and process audio

[![English](../../../../../images/nav/lang-en.svg)](audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/typescript/audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/audio.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../../../../sdk/reference/typescript/audio.md)



Interpret expression and process audio

[Binding index](README.md)

| API | When to use | What you get |
|---|---|---|
| [ExpressionVelocityReview](#expressionvelocityreview) | Use expression to propose a MIDI note velocity. | Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note. |
| [interpretExpressionVelocity](#interpretexpressionvelocity) | Use expression to propose a MIDI note velocity. | Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note. |
| [preflightPortableDspSerial](#preflightportabledspserial) | Check a saved DSP graph before loading audio | Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render. |
| [renderPortableDspSerial](#renderportabledspserial) | Process audio with a saved DSP graph and optionally give the compressor a separate detector signal | Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID. |
| [sampleExpressionSourceLane](#sampleexpressionsourcelane) | Read an expression lane at a score position. | Evaluate the supported lane with its saved interpolation rule before applying the value to its target. |
| [SerialDspInvocation](#serialdspinvocation) | Set the PCM format and processing limits for serial DSP | Set the sample rate, channel count, tail and processing limits. Pass a sidechain port ID and PCM when needed. |
| [SerialDspPreflight](#serialdsppreflight) | Check a saved DSP graph before loading audio | Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render. |
| [SerialDspPreflightInvocation](#serialdsppreflightinvocation) | Check a saved DSP graph before loading audio | Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render. |
| [verifyDraftDspFallbackReplacement](#verifydraftdspfallbackreplacement) | Preview replacing a stale DSP fallback render. | Compare the existing fallback with its proposed replacement before deciding on adoption. |

## ExpressionVelocityReview

[JA](../../../../ja/sdk/reference/typescript/audio.md#expressionvelocityreview) · [ES](../../../../es/sdk/reference/typescript/audio.md#expressionvelocityreview) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#expressionvelocityreview)

**When to use**　Determine sounding velocity from authored notes and expression.

**What you get**　Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound) · [Core](../../../../../OVERVIEW.md#core)

~~~typescript
type ExpressionVelocityReview = Readonly<{ archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number; }>
~~~

**Used by** [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)

[Declaration](../../../../../../sdk/typescript/src/expression.ts#L172)

## interpretExpressionVelocity

[JA](../../../../ja/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [ES](../../../../es/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#interpretexpressionvelocity)

**When to use**　Determine sounding velocity from authored notes and expression.

**What you get**　Evaluate velocity for supported Expression conditions. Use a write operation to edit the stored note.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound) · [Core](../../../../../OVERVIEW.md#core)

![Melody's energy rains rise and the speed to the first sound.](../../../../../../sdk/reference/music/expression.svg)

The horizontal axis is score time in ticks. Each point is an energy sample. Under this song’s rule, the first sample (0.25) proposes velocity 60, while the note’s saved velocity remains 80.

Evaluate a single source-clock velocity mapping with a host review of the bound constraints.

~~~typescript
interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string, reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>
~~~

**Call** `await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)`

**Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[Declaration](../../../../../../sdk/typescript/src/expression.ts#L177) · [Operation contract](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L475)

## preflightPortableDspSerial

[JA](../../../../ja/sdk/reference/typescript/audio.md#preflightportabledspserial) · [ES](../../../../es/sdk/reference/typescript/audio.md#preflightportabledspserial) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#preflightportabledspserial)

**When to use**　Check a saved DSP graph before loading audio.

**What you get**　Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

Validate a bounded offline invocation without supplying or processing PCM.

~~~typescript
preflightPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, options: SerialDspPreflightInvocation): Promise<SerialDspPreflight>
~~~

**Call** `await preflightPortableDspSerial(project, graphId, options)`

**Returns** `Promise<SerialDspPreflight>`

[Declaration](../../../../../../sdk/typescript/src/dsp-render.ts#L646) · [Usage example](../../../../../../examples/sdk/check-dsp-parameter-contract.mjs#L26)

## renderPortableDspSerial

[JA](../../../../ja/sdk/reference/typescript/audio.md#renderportabledspserial) · [ES](../../../../es/sdk/reference/typescript/audio.md#renderportabledspserial) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#renderportabledspserial)

**When to use**　Process audio with a saved DSP graph and optionally give the compressor a separate detector signal.

**What you get**　Get processed PCM, compensation and tail length from float PCM at the graph's sample rate and channel count. Address an external detector by input port ID.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

![Examples of input and output of the left channel through straight line genes and delays.](../../../../../../sdk/reference/music/serial-delay.svg)

The horizontal axis counts frames. The input values +1 and +0.25 appear two frames later as −2 and −0.5. The plot shows the raw render including the tail.

Execute a fresh raw graph invocation on explicitly supplied interleaved float64le input.

~~~typescript
renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, inputF64le: Uint8Array, options: SerialDspInvocation): Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>
~~~

**Call** `await renderPortableDspSerial(project, graphId, inputF64le, options)`

**Returns** `Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>`

[Declaration](../../../../../../sdk/typescript/src/dsp-render.ts#L664) · [Operation contract](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [Usage example](../../../../../../examples/sdk/check-adoption.mjs#L47)

## sampleExpressionSourceLane

[JA](../../../../ja/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [ES](../../../../es/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#sampleexpressionsourcelane)

**When to use**　Read an expression curve at a particular tick.

**What you get**　Evaluate the supported lane with its saved interpolation rule before applying the value to its target.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

![Melody's energy rains rise and the speed to the first sound.](../../../../../../sdk/reference/music/expression.svg)

The horizontal axis is score time in ticks. Each point is an energy sample. Under this song’s rule, the first sample (0.25) proposes velocity 60, while the note’s saved velocity remains 80.

Sample one bound lane on its source clock, before destination selection or interpretation.

~~~typescript
sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>
~~~

**Call** `await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)`

**Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[Declaration](../../../../../../sdk/typescript/src/expression.ts#L50) · [Operation contract](../../API_REFERENCE.md#sample-an-expression-source-lane) · [Usage example](../../../../../../sdk/typescript/tests/bytes.test.mjs#L441)

## SerialDspInvocation

[JA](../../../../ja/sdk/reference/typescript/audio.md#serialdspinvocation) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdspinvocation) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdspinvocation)

**When to use**　Set the PCM format and processing limits for serial DSP.

**What you get**　Set the sample rate, channel count, tail and processing limits. Pass a sidechain port ID and PCM when needed.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~typescript
SerialDspInvocation
~~~

**Public members**

| Declaration | Description |
|---|---|
| `sampleRateHz: number` | — |
| `channels: 1 \| 2` | — |
| `includeTail: boolean` | — |
| `maxFrames: number` | — |
| `maxNodeSamples: number` | — |
| `maxDelaySamples: number` | — |
| `sidechain?: Readonly<{ portId: string; inputF64le: Uint8Array }>` | — |

**Used by** [renderPortableDspSerial](audio.md#renderportabledspserial)

[Declaration](../../../../../../sdk/typescript/src/dsp-render.ts#L505)

## SerialDspPreflight

[JA](../../../../ja/sdk/reference/typescript/audio.md#serialdsppreflight) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdsppreflight) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdsppreflight)

**When to use**　Check a saved DSP graph before loading audio.

**What you get**　Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~typescript
SerialDspPreflight
~~~

**Public members**

| Declaration | Description |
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

**Used by** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[Declaration](../../../../../../sdk/typescript/src/dsp-render.ts#L520)

## SerialDspPreflightInvocation

[JA](../../../../ja/sdk/reference/typescript/audio.md#serialdsppreflightinvocation) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdsppreflightinvocation) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdsppreflightinvocation)

**When to use**　Check a saved DSP graph before loading audio.

**What you get**　Check the main and detector inputs, frame count and resource limits, and identify the original archive and DSP document for the offline render.

**Relevant part of OSTF**　[Expression & DSP](../../../../../OVERVIEW.md#sound)

~~~typescript
type SerialDspPreflightInvocation = Omit<SerialDspInvocation, "sidechain"> & { readonly inputFrames: number; readonly sidechain?: Readonly<{ portId: string; channels: 1 | 2 }>; }
~~~

**Used by** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[Declaration](../../../../../../sdk/typescript/src/dsp-render.ts#L515)

## verifyDraftDspFallbackReplacement

[JA](../../../../ja/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement)

**When to use**　Preview replacing a stale DSP fallback render.

**What you get**　Compare the existing fallback with its proposed replacement before deciding on adoption.

**Relevant part of OSTF**　[Production](../../../../../OVERVIEW.md#production) · [Expression & DSP](../../../../../OVERVIEW.md#sound)

Validate one authored fallback replacement and return the captured candidate for host commit.

~~~typescript
verifyDraftDspFallbackReplacement(source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>
~~~

**Call** `await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)`

**Returns** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[Declaration](../../../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [Operation contract](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
