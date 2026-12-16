<a id="typescript--interpret-expression-and-process-audio"></a>
# TypeScript · 演奏表現と信号処理を扱う

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/typescript/audio.md) [![日本語](../../../../../images/nav/lang-ja.svg)](audio.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/reference/typescript/audio.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/typescript/audio.md)

機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください · [原文](../../../../../../sdk/reference/typescript/audio.md)



演奏表現と信号処理を扱う

[この言語の索引](README.md)

| API | 使う場面 | 得られるもの |
|---|---|---|
| [ExpressionVelocityReview](#expressionvelocityreview) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [interpretExpressionVelocity](#interpretexpressionvelocity) | 譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい | 対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。 |
| [preflightPortableDspSerial](#preflightportabledspserial) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [renderPortableDspSerial](#renderportabledspserial) | 保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい | サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。 |
| [sampleExpressionSourceLane](#sampleexpressionsourcelane) | あるtickで表情カーブが指している値を読みたい | 対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。 |
| [SerialDspInvocation](#serialdspinvocation) | 直列DSPに渡すPCMの形式と処理の上限を決めたい | サンプルレート、チャンネル数、テール、処理や遅延の上限を指定できる。必要に応じてサイドチェーンの入力ポートIDとPCMを渡せる。 |
| [SerialDspPreflight](#serialdsppreflight) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [SerialDspPreflightInvocation](#serialdsppreflightinvocation) | 保存済みのDSPグラフを音声の読み込み前に検査したい | 主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。 |
| [verifyDraftDspFallbackReplacement](#verifydraftdspfallbackreplacement) | 古くなったDSPの代替音声を置き換える案を事前点検したい。 | 既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。 |

## ExpressionVelocityReview

[EN](../../../../en/sdk/reference/typescript/audio.md#expressionvelocityreview) · [ES](../../../../es/sdk/reference/typescript/audio.md#expressionvelocityreview) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#expressionvelocityreview)

**使う場面**　譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい。

**得られるもの**　対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound) · [Core](../../../../../OVERVIEW.ja.md#core)

~~~typescript
type ExpressionVelocityReview = Readonly<{ archiveSha256: string; trackId: string; clipId: string; noteId: string; atTick: number; velocity: number; }>
~~~

**この型を使う操作** [interpretExpressionVelocity](audio.md#interpretexpressionvelocity)

[宣言](../../../../../../sdk/typescript/src/expression.ts#L172)

## interpretExpressionVelocity

[EN](../../../../en/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [ES](../../../../es/sdk/reference/typescript/audio.md#interpretexpressionvelocity) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#interpretexpressionvelocity)

**使う場面**　譜面に書かれた強さと表情指定を合わせて、ノートの発音の強さを決めたい。

**得られるもの**　対応するExpressionの条件でベロシティを評価できる。元ノートの値を編集する場合は別の書込操作を使う。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound) · [Core](../../../../../OVERVIEW.ja.md#core)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../../../../../images/api/ja/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。この曲の規則では最初の値0.25からベロシティ60を提案します。譜面に保存された値は80のままです。

単一のソース時計速度マッピングをホストレビューで評価する。

~~~typescript
interpretExpressionVelocity(project: OstfpInspection<CoreReadVersion>, interpretationId: string, reportId: string, maxPoints: number, permits: (review: ExpressionVelocityReview) => boolean): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>
~~~

**呼び出し方** `await interpretExpressionVelocity(project, interpretationId, reportId, maxPoints, permits)`

**戻り値** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; report: { id: string; interpretationId: string; basis: string; evaluations: { value?: number; mappingId: string; status: string; contributingLaneIds: string[]; reasonCodes: string[]; }[]; }; }>`

[宣言](../../../../../../sdk/typescript/src/expression.ts#L177) · [操作の契約](../../API_REFERENCE.md#interpret-a-source-tick-note-velocity) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L475)

## preflightPortableDspSerial

[EN](../../../../en/sdk/reference/typescript/audio.md#preflightportabledspserial) · [ES](../../../../es/sdk/reference/typescript/audio.md#preflightportabledspserial) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#preflightportabledspserial)

**使う場面**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

PCMの供給や処理を行わず、上限付きのオフライン実行を検証します。

~~~typescript
preflightPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, options: SerialDspPreflightInvocation): Promise<SerialDspPreflight>
~~~

**呼び出し方** `await preflightPortableDspSerial(project, graphId, options)`

**戻り値** `Promise<SerialDspPreflight>`

[宣言](../../../../../../sdk/typescript/src/dsp-render.ts#L646) · [実際の呼び出し](../../../../../../examples/sdk/check-dsp-parameter-contract.mjs#L26)

## renderPortableDspSerial

[EN](../../../../en/sdk/reference/typescript/audio.md#renderportabledspserial) · [ES](../../../../es/sdk/reference/typescript/audio.md#renderportabledspserial) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#renderportabledspserial)

**使う場面**　保存済みのDSPグラフで音声を処理し、必要ならコンプレッサーに別の検出信号を渡したい。

**得られるもの**　サンプルレート・チャンネル数を合わせた浮動小数点PCMから、処理後のPCMと補正・テール長を得られる。外部検出信号は入力ポートIDで指定できる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

![直列ゲインとディレイを通した左チャンネルの入力・出力サンプル](../../../../../images/api/ja/serial-delay.svg)

横軸はフレーム番号です。入力の +1 と +0.25 が2フレーム後に −2 と −0.5 になります。図はテールを含む生のレンダー出力です。

新鮮な原料グラフの呼び出しを実行し、明示的に供給されたインターレイバード float64le 入力に。

~~~typescript
renderPortableDspSerial(project: OstfpInspection<CoreReadVersion>, graphId: string, inputF64le: Uint8Array, options: SerialDspInvocation): Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>
~~~

**呼び出し方** `await renderPortableDspSerial(project, graphId, inputF64le, options)`

**戻り値** `Promise<{ compensationFrames: number; output: ByteSequence; sidechainIdentity?: { sha256: string; byteLength: number; portId: string; }; status: "partial" | "complete"; failure: { ...; } | null; ... 8 more ...; completedFrames: number; }>`

[宣言](../../../../../../sdk/typescript/src/dsp-render.ts#L664) · [操作の契約](../../API_REFERENCE.md#render-a-serial-portable-dsp-graph) · [実際の呼び出し](../../../../../../examples/sdk/check-adoption.mjs#L47)

## sampleExpressionSourceLane

[EN](../../../../en/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [ES](../../../../es/sdk/reference/typescript/audio.md#sampleexpressionsourcelane) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#sampleexpressionsourcelane)

**使う場面**　あるtickで表情カーブが指している値を読みたい。

**得られるもの**　対応するレーンを保存された補間規則で評価し、演奏先へ適用する前の値を得られる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

![メロディーのenergyレーンの上昇と、最初の音に対するベロシティ提案](../../../../../images/api/ja/expression.svg)

横軸は譜面上のtick、点はenergyの評価値です。この曲の規則では最初の値0.25からベロシティ60を提案します。譜面に保存された値は80のままです。

目的地の選択または解釈前に、そのソース時計に1つの結合線をサンプルします。

~~~typescript
sampleExpressionSourceLane(project: OstfpInspection<CoreReadVersion>, laneId: string, atTick: number, maxPoints: number): Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>
~~~

**呼び出し方** `await sampleExpressionSourceLane(project, laneId, atTick, maxPoints)`

**戻り値** `Promise<{ archiveIdentity: Readonly<ArtifactIdentity>; expressionSha256: string; path: string; laneId: string; namespace: string; vocabularyVersion: string; dimensionId: string; unit: string; atTick: number; value: number | null; target: Row; }>`

[宣言](../../../../../../sdk/typescript/src/expression.ts#L50) · [操作の契約](../../API_REFERENCE.md#sample-an-expression-source-lane) · [実際の呼び出し](../../../../../../sdk/typescript/tests/bytes.test.mjs#L441)

## SerialDspInvocation

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdspinvocation) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdspinvocation) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdspinvocation)

**使う場面**　直列DSPに渡すPCMの形式と処理の上限を決めたい。

**得られるもの**　サンプルレート、チャンネル数、テール、処理や遅延の上限を指定できる。必要に応じてサイドチェーンの入力ポートIDとPCMを渡せる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~typescript
SerialDspInvocation
~~~

**公開メンバー**

| 宣言 | 説明 |
|---|---|
| `sampleRateHz: number` | — |
| `channels: 1 \| 2` | — |
| `includeTail: boolean` | — |
| `maxFrames: number` | — |
| `maxNodeSamples: number` | — |
| `maxDelaySamples: number` | — |
| `sidechain?: Readonly<{ portId: string; inputF64le: Uint8Array }>` | — |

**この型を使う操作** [renderPortableDspSerial](audio.md#renderportabledspserial)

[宣言](../../../../../../sdk/typescript/src/dsp-render.ts#L505)

## SerialDspPreflight

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdsppreflight) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdsppreflight) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdsppreflight)

**使う場面**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~typescript
SerialDspPreflight
~~~

**公開メンバー**

| 宣言 | 説明 |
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

**この型を使う操作** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[宣言](../../../../../../sdk/typescript/src/dsp-render.ts#L520)

## SerialDspPreflightInvocation

[EN](../../../../en/sdk/reference/typescript/audio.md#serialdsppreflightinvocation) · [ES](../../../../es/sdk/reference/typescript/audio.md#serialdsppreflightinvocation) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#serialdsppreflightinvocation)

**使う場面**　保存済みのDSPグラフを音声の読み込み前に検査したい。

**得られるもの**　主入力と検出入力、フレーム数、資源上限を調べ、オフラインレンダーに使う原本とDSP文書を特定できる。

**関連する仕様分野**　[表現&DSP](../../../../../OVERVIEW.ja.md#sound)

~~~typescript
type SerialDspPreflightInvocation = Omit<SerialDspInvocation, "sidechain"> & { readonly inputFrames: number; readonly sidechain?: Readonly<{ portId: string; channels: 1 | 2 }>; }
~~~

**この型を使う操作** [preflightPortableDspSerial](audio.md#preflightportabledspserial)

[宣言](../../../../../../sdk/typescript/src/dsp-render.ts#L515)

## verifyDraftDspFallbackReplacement

[EN](../../../../en/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [ES](../../../../es/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement) · [ZH](../../../../zh/sdk/reference/typescript/audio.md#verifydraftdspfallbackreplacement)

**使う場面**　古くなったDSPの代替音声を置き換える案を事前点検したい。

**得られるもの**　既存の代替と置換候補の対応を検査し、採用を判断する根拠を得られる。

**関連する仕様分野**　[制作](../../../../../OVERVIEW.ja.md#production) · [表現&DSP](../../../../../OVERVIEW.ja.md#sound)

承認された1回の落下補償を有効にし、ホスト委員会への捕獲候補者を返します。

~~~typescript
verifyDraftDspFallbackReplacement(source: Uint8Array, expected: ArtifactIdentity, candidate: Uint8Array, limits: OstfpLimits, alternativeId: string): Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>
~~~

**呼び出し方** `await verifyDraftDspFallbackReplacement(source, expected, candidate, limits, alternativeId)`

**戻り値** `Promise<Readonly<{ baseIdentity: Readonly<ArtifactIdentity>; alternativeId: string; previousAssetId: string; assetId: string; outputIdentity: Readonly<ArtifactIdentity>; output: ByteSequence; }>>`

[宣言](../../../../../../sdk/typescript/src/dsp-fallback-replacement.ts#L9) · [操作の契約](../../API_REFERENCE.md#portable-dspフォールバック置換の候補検査)
