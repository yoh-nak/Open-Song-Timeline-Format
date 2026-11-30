# TypeScript · Interpret expression and process audio

演奏表現と信号処理を扱う。

[言語別索引 / Index](README.md)

## ExpressionVelocityReview

![ExpressionVelocityReview · type](../figures/typescript/api-ExpressionVelocityReview.svg)

~~~typescript
type ExpressionVelocityReview = Readonly<{ archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number; }>
~~~

**この型を使う操作 / Used by** [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)

[宣言 / Source](../../../sdk/typescript/src/expression.ts#L142)

## interpretExpressionVelocity

![interpretExpressionVelocity · function](../figures/typescript/api-interpretExpressionVelocity.svg)

Evaluate a single source-clock velocity mapping with a host review of the bound constraints.

~~~typescript
interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string, reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>
~~~

**呼び出し方 / Call** `await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)`

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[宣言 / Source](../../../sdk/typescript/src/expression.ts#L147) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L171)

## renderPortableDspSerial

![renderPortableDspSerial · function](../figures/typescript/api-renderPortableDspSerial.svg)

Execute a fresh raw graph invocation on explicitly supplied interleaved float64le input.

**用途**　Portable Dsp Serial — 指定した入力と処理条件から出力を計算する。

~~~typescript
renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, inputF64le: Uint8Array, options: SerialDspInvocation): Promise<{ status: "partial" | "complete"; failure: { frame: number; channel: number; nodeId: string | null; } | null; archiveIdentity: Readonly<ArtifactIdentity>; ... 9 more ...; output: ByteSequence; }>
~~~

**呼び出し方 / Call** `await renderPortableDspSerial(project, graphId, inputF64le, options)`

**戻り値 / Returns** `Promise<{ status: "partial" | "complete"; failure: { frame: number; channel: number; nodeId: string | null; } | null; archiveIdentity: Readonly<ArtifactIdentity>; ... 9 more ...; output: ByteSequence; }>`

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L88) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L221)

## sampleExpressionSourceLane

![sampleExpressionSourceLane · function](../figures/typescript/api-sampleExpressionSourceLane.svg)

Sample one bound lane on its source clock, before destination selection or interpretation.

**用途**　Expression Source Lane — 指定した位置で値を求める。

~~~typescript
sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>
~~~

**呼び出し方 / Call** `await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)`

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[宣言 / Source](../../../sdk/typescript/src/expression.ts#L50) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sample-an-expression-source-lane) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L137)

## SerialDspInvocation

![SerialDspInvocation · interface](../figures/typescript/api-SerialDspInvocation.svg)

~~~typescript
SerialDspInvocation
~~~

**公開メンバー / Members**

- `sampleRateHz: number`
- `channels: 1 | 2`
- `includeTail: boolean`
- `maxFrames: number`
- `maxNodeSamples: number`
- `maxDelaySamples: number`

**この型を使う操作 / Used by** [renderPortableDspSerial](audio.md#renderportabledspserial)

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L78)

## verifyDraftDspFallbackReplacement

![verifyDraftDspFallbackReplacement · function](../figures/typescript/api-verifyDraftDspFallbackReplacement.svg)

Validate one authored fallback replacement and return the captured candidate for host commit.

**用途**　Draft Dsp Fallback Replacement — 参照・識別情報・条件の一致を確認する。

~~~typescript
verifyDraftDspFallbackReplacement(source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)`

**戻り値 / Returns** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
