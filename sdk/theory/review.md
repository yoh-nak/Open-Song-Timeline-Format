# Interactive scale review · 0.4.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>
## Review choices without rescoring the song

Resolve a host's lanes once per edit. Inspect each chord by ID and compare a candidate with a pinned pitch collection. Rebuild the view when notes, scales, preferences or the source revision change. Supply pitched gates separately for track fit. A held note contributes only its overlap with the selection.

<a id="ja"></a>
## 曲全体を再計算せずに候補を比較する

ホストが読み込んだコード進行、旋律、調の情報から、編集時に一度だけ候補を計算します。コード ID で区間を選び、比較用に固定した音の集合と候補の差分を確認できます。構成音の不足、指定テンションの欠落、旋律との衝突を区別します。入力や評価方針が変わったらビューを作り直します。トラックの適合率には選択範囲内で鳴った長さだけを使います。無音の場合は −1 です。

<a id="es"></a>
## Comparar opciones sin recalcular toda la canción

Calcula las opciones una vez por edición. Selecciona un acorde por ID y compara las notas con una referencia fija. Vuelve a crear la vista si cambian los datos, la revisión o las preferencias. El ajuste de cada pista cuenta solo la duración dentro del intervalo elegido.

<a id="zh"></a>
## 比较候选时无需重新计算整曲

每次编辑后计算一次，按和弦 ID 查看候选并与固定的音级集合比较。音符、音阶、偏好或源版本改变时请重新创建视图。各音轨只统计所选区间内的发声时长。

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {reviewScales, indexPitchGates} from "./plan.mjs";
const view = reviewScales({tracks:[], harmony:{chords:[
  {id:"a", start:0, duration:480, label:"G7"},
  {id:"b", start:480, duration:480, label:"Cm"}
]}});
const top = view.candidates("a").ranked[0];
console.log(top.scale.id); // phrygian_dominant
console.log(view.inspect("a", top.scale.id, [7,11,2,5]).added);
const fit = indexPitchGates([{id:"part", gates:[
  {pitch:60,startTick:0,endTick:100}, {pitch:61,startTick:40,endTick:60}
]}]);
console.log(fit(50,80,[0])[0].percent); // 75
```

<a id="api"></a>
## API

- [analyzeLanes(lanes) → Row[]](chart.mjs) accepts a host-resolved analysis view. Supply tracks and harmony.chords, plus optional song, timeline, harmony.scales, lyrics and specialTracks. File format, version, Clip Choices and unknown top-level fields are rejected. The caller owns validation, edition support and take selection. Never strip a file header to bypass a reader.
- [reviewScales(lanes, options={}, style=null) → view](plan.mjs) accepts the [planning options](planning.md#api). Read summaries in tick order. Call `view.candidates(id)` for a detached row with ranked results, spelled notes, intervals, warnings, missingClasses, missingColors and melody evidence. originalIndex is zero-based. rankChange is positive for an improved rank. Ties retain the initial ordering. Unknown labels yield empty rankings. Invalid IDs throw RangeError.
- `view.inspect(id,candidateId,pinned=null)` returns the pitch differences, three-chord matrix and possible motions described in [inspectSelection](planning.md#api). A pin is an array of unique pitch classes. Selection changes do not invoke style scoring. The host owns the source identity, rendering, preview and undo.
- [indexPitchGates(parts) → (startTick,endTick,pcs) → Fit[]](plan.mjs) receives unique nonempty string IDs and arrays of resolved MIDI gates (pitch 0–127, half-open nonnegative safe integer source ticks). Each part returns inside and total note ticks, sorted outside classes and nearest integer percent with halves rounded up. Silence returns −1. Concurrent notes contribute separately. Invalid spans, duplicate IDs or classes, unsafe totals and pitches outside the supported range throw RangeError.
- Run `node check_review.mjs` for [snapshot, overlap and embedded tests](check_review.mjs). [embed.mjs](embed.mjs) exposes the same functions through globalThis.ostfTheory. Existing file readers and JSON Lines requests retain their contracts. No new storage fields or migration. The [source interval diagram](windows.svg) still applies because source ticks and placement boundaries are unchanged.
