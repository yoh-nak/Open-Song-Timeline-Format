# TypeScript · Interpret expression and process audio

[![English](../../../docs/images/nav/lang-en.svg)](../../../docs/read/en/sdk/reference/typescript/audio.md) [![日本語](../../../docs/images/nav/lang-ja.svg)](../../../docs/read/ja/sdk/reference/typescript/audio.md) [![Español](../../../docs/images/nav/lang-es.svg)](../../../docs/read/es/sdk/reference/typescript/audio.md) [![简体中文](../../../docs/images/nav/lang-zh.svg)](../../../docs/read/zh/sdk/reference/typescript/audio.md)

演奏表現と信号処理を扱う。

[言語別索引 / Index](README.md)

| API | 使う場面 / When to use | 得られるもの / Outcome |
|---|---|---|
| [ExpressionVelocityReview](#expressionvelocityreview) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [interpretExpressionVelocity](#interpretexpressionvelocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [preflightPortableDspSerial](#preflightportabledspserial) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [renderPortableDspSerial](#renderportabledspserial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [sampleExpressionSourceLane](#sampleexpressionsourcelane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [SerialDspInvocation](#serialdspinvocation) | 直列DSPに渡すPCMの形式と処理の上限を決めたい | サンプルレート、チャンネル数、テール、処理や遅延の上限を指定できる。必要に応じてサイドチェーンの入力ポートIDとPCMを渡せる。 |
| [SerialDspPreflight](#serialdsppreflight) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [SerialDspPreflightInvocation](#serialdsppreflightinvocation) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [verifyDraftDspFallbackReplacement](#verifydraftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |

## ExpressionVelocityReview

**使う場面 / When to use**　譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい。

**得られるもの / Outcome**　対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound) · [Core](../../../docs/OVERVIEW.md#core)

~~~typescript
type ExpressionVelocityReview = Readonly<{ archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number; }>
~~~

**この型を使う操作 / Used by** [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)

[宣言 / Source](../../../sdk/typescript/src/expression.ts#L172)

## interpretExpressionVelocity

**使う場面 / When to use**　譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい。

**得られるもの / Outcome**　対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound) · [Core](../../../docs/OVERVIEW.md#core)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../music/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。最初の0.25をこの曲の規則で変換するとベロシティ案は60。譜面に保存された値は80です。 The sampled energy drives a velocity proposal while the original note keeps its saved velocity.

Evaluate a single source-clock velocity mapping with a host review of the bound constraints.

~~~typescript
interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string, reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>
~~~

**呼び出し方 / Call** `await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)`

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[宣言 / Source](../../../sdk/typescript/src/expression.ts#L177) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L475)

## preflightPortableDspSerial

**使う場面 / When to use**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの / Outcome**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

Validate a bounded offline invocation without supplying or processing PCM.

~~~typescript
preflightPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, options: SerialDspPreflightInvocation): Promise<SerialDspPreflight>
~~~

**呼び出し方 / Call** `await preflightPortableDspSerial(project, graphId, options)`

**戻り値 / Returns** `Promise<SerialDspPreflight>`

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L646) · [実際の呼び出し / Example](../../../examples/sdk/check-dsp-parameter-contract.mjs#L26)

## renderPortableDspSerial

**使う場面 / When to use**　保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい。

**得られるもの / Outcome**　サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

![直列ゲインとディレイを通した左チャンネルの入力・出力サンプル](../music/serial-delay.svg)

横軸はフレーム番号。入力の +1 と +0.25 が2フレーム後に −2 と −0.5 になります。図はテールを含む生のレンダー出力です。 The raw output inverts and doubles the input two frames later, including the tail.

Execute a fresh raw graph invocation on explicitly supplied interleaved float64le input.

~~~typescript
renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, inputF64le: Uint8Array, options: SerialDspInvocation): Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>
~~~

**呼び出し方 / Call** `await renderPortableDspSerial(project, graphId, inputF64le, options)`

**戻り値 / Returns** `Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>`

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L664) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [実際の呼び出し / Example](../../../examples/sdk/check-adoption.mjs#L47)

## sampleExpressionSourceLane

**使う場面 / When to use**　あるtickで表情カーブが指している値を読みたい。

**得られるもの / Outcome**　対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../music/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。最初の0.25をこの曲の規則で変換するとベロシティ案は60。譜面に保存された値は80です。 The sampled energy drives a velocity proposal while the original note keeps its saved velocity.

Sample one bound lane on its source clock, before destination selection or interpretation.

~~~typescript
sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>
~~~

**呼び出し方 / Call** `await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)`

**戻り値 / Returns** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[宣言 / Source](../../../sdk/typescript/src/expression.ts#L50) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#sample-an-expression-source-lane) · [実際の呼び出し / Example](../../../sdk/typescript/tests/bytes.test.mjs#L441)

## SerialDspInvocation

**使う場面 / When to use**　直列DSPに渡すPCMの形式と処理の上限を決めたい。

**得られるもの / Outcome**　サンプルレート、チャンネル数、テール、処理や遅延の上限を指定できる。必要に応じてサイドチェーンの入力ポートIDとPCMを渡せる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

~~~typescript
SerialDspInvocation
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
|---|---|
| `sampleRateHz: number` | — |
| `channels: 1 \| 2` | — |
| `includeTail: boolean` | — |
| `maxFrames: number` | — |
| `maxNodeSamples: number` | — |
| `maxDelaySamples: number` | — |
| `sidechain?: Readonly<{ portId: string; inputF64le: Uint8Array }>` | — |

**この型を使う操作 / Used by** [renderPortableDspSerial](audio.md#renderportabledspserial)

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L505)

## SerialDspPreflight

**使う場面 / When to use**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの / Outcome**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

~~~typescript
SerialDspPreflight
~~~

**公開メンバー / Members**

| 宣言 / Declaration | 説明 / Description |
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

**この型を使う操作 / Used by** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L520)

## SerialDspPreflightInvocation

**使う場面 / When to use**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの / Outcome**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**仕様分野 / Area**　[Expression & DSP](../../../docs/OVERVIEW.md#sound)

~~~typescript
type SerialDspPreflightInvocation = Omit<SerialDspInvocation, "sidechain"> & { readonly inputFrames: number; readonly sidechain?: Readonly<{ portId: string; channels: 1 | 2 }>; }
~~~

**この型を使う操作 / Used by** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[宣言 / Source](../../../sdk/typescript/src/dsp-render.ts#L515)

## verifyDraftDspFallbackReplacement

**使う場面 / When to use**　古くなったDSPの代替音声を置き換える案を事前点検したい。

**得られるもの / Outcome**　既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。

**仕様分野 / Area**　[Production](../../../docs/OVERVIEW.md#production) · [Expression & DSP](../../../docs/OVERVIEW.md#sound)

Validate one authored fallback replacement and return the captured candidate for host commit.

~~~typescript
verifyDraftDspFallbackReplacement(source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>
~~~

**呼び出し方 / Call** `await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)`

**戻り値 / Returns** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[宣言 / Source](../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [操作の契約 / Guide](../../../sdk/API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
