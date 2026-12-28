# Interactive scale review · 0.21.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)

[Chord resolution and voicing preferences](preferences.md#en)

[Technique constraints and allocation](technique.md#en)

[Ensemble voicing and scoring](ensemble.md#en)

[Voice allocation and fingering](voices.md#en)

[Written pitch and register](register.md#en)

[Voicings and similar scales](voicing.md#en)

[Pitch names and saved scales](spelling.md#en)

[Scale edits and chord contexts](ranges.md#en)
## Review choices without rescoring the song

parseSymbol now accepts add2 and add4. Added degrees imply no other extensions. Check label-only imports and retain explicit intervals.

For manual edits use indexHarmony to query the authored key at a tick and local candidates by chord ID. Compare any two scales with comparePitchClasses and scaleTransitions. Rebuild after a musical edit. Estimates never replace an authored key. [API](#manual)

Resolve a host's lanes once per edit. Inspect each chord by ID and compare a candidate with a pinned pitch collection. Rebuild the view when notes, scales, preferences or the source revision change. Supply pitched gates separately for track fit. A held note contributes only its overlap with the selection.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)

[コードの解釈と配置の採点](preferences.md#ja)

[奏法の制約と音の割り当て](technique.md#ja)

[合奏の配置と候補の採点](ensemble.md#ja)

[声部の割り当てと運指](voices.md#ja)

[記譜音と音域](register.md#ja)

[ボイシングと類似スケール](voicing.md#ja)

[音名と保存済みスケール](spelling.md#ja)

[スケールの範囲編集とコードの前後関係](ranges.md#ja)
## 曲全体を再計算せずに候補を比較する

parseSymbol は add2 と add4 に対応しました。指定した音だけを追加します。コード名だけの入力では解釈を確認し、明示された音程は保持してください。

手動編集では indexHarmony で指定 tick の調とコード ID ごとの候補を取得します。comparePitchClasses で共通音と差分を、scaleTransitions で次のコードへ進む音を確認できます。編集後は再作成します。推定した調はスコアに書き込みません。 [API](#manual)

ホストが読み込んだコード進行、旋律、調の情報から、編集時に一度だけ候補を計算します。コード ID で区間を選び、比較用に固定した音の集合と候補の差分を確認できます。構成音の不足、指定テンションの欠落、旋律との衝突を区別します。入力や評価方針が変わったらビューを作り直します。トラックの適合率には選択範囲内で鳴った長さだけを使います。無音の場合は −1 です。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)

[Interpretación de acordes y puntuación de voces](preferences.md#es)

[Restricciones técnicas y reparto](technique.md#es)

[Disposición y evaluación de conjuntos](ensemble.md#es)

[Distribución de voces y digitación](voices.md#es)

[Altura escrita y registro](register.md#es)

[Disposiciones y escalas similares](voicing.md#es)

[Notas y escalas guardadas](spelling.md#es)

[Edición de escalas y contexto armónico](ranges.md#es)
## Comparar opciones sin recalcular toda la canción

parseSymbol acepta add2 y add4 sin añadir otras extensiones. Revisa las etiquetas y conserva los intervalos explícitos.

Para editar usa indexHarmony para consultar la tonalidad escrita y las opciones por acorde. Compara notas y movimientos con comparePitchClasses y scaleTransitions. Vuelve a crear el índice tras editar. Las estimaciones no sustituyen la tonalidad escrita. [API](#manual)

Calcula las opciones una vez por edición. Selecciona un acorde por ID y compara las notas con una referencia fija. Vuelve a crear la vista si cambian los datos, la revisión o las preferencias. El ajuste de cada pista cuenta solo la duración dentro del intervalo elegido.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)

[和弦解析与声部评分](preferences.md#zh)

[演奏限制与分配](technique.md#zh)

[合奏声部与候选评分](ensemble.md#zh)

[声部分配与指法](voices.md#zh)

[记谱音与音域](register.md#zh)

[和弦排列与相似音阶](voicing.md#zh)

[音名与已存音阶](spelling.md#zh)

[音阶区间编辑与和弦上下文](ranges.md#zh)
## 比较候选时无需重新计算整曲

parseSymbol 支持 add2 和 add4，只加入指定音。请检查仅有标记的和弦并保留明确写出的音程。

手动编辑时，用 indexHarmony 按 tick 查询已写入的调性，按和弦 ID 读取候选。用 comparePitchClasses 和 scaleTransitions 查看共同音、差异及声部进行。编辑后重建索引。推测的调性不会覆盖原调性。 [API](#manual)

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

<a id="manual"></a>
## Manual selection · 手動選択 · Selección manual · 手动选择

- [keyProfile({tonic, mode}) → {id, tonic, mode, root, pcs}](scales.mjs) expands a spelled tonic and major, minor, diatonic mode, harmonic minor or melodic minor into ordered pitch classes. Use id for the scale catalogue.
- [indexHarmony(lanes) → {keyAt, at, overlapping, sameKey, hasKeyChange}](chart.mjs) takes the same resolved lanes as analyzeLanes. Query any nonnegative safe integer source tick. A tonal key applies from its event tick until the next event. Other states return null. Duplicate event ticks are invalid. Results are detached snapshots.
- at(id) returns a local ranking independent of saved choices and style. Read chord, next, previousId, nextId, adjacent, key, estimate, melody, noteCount, keyChanges inside the interval and candidates. degree and targetDegree count from 1 with 0 for chromatic and null for unavailable. roman is a compact degree and quality hint. role distinguishes unsupported, open, blues, dominant-resolution, possible-substitution, dominant, key-context and local. Resolution requires adjacency. A role is a hypothesis. Unsupported labels produce no candidates.
- [comparePitchClasses(pcs, reference) → {added, common, removed}](plan.mjs) retains input order. [scaleTransitions(chord, pcs, next, nextPcs) → Move[]](plan.mjs) uses explicit chords with root and intervals. It proposes up to eight guide or approach motions of at most two semitones. Each move has from, to, signed delta, kind and inNext. The caller chooses the pair and timing.
- Use distinct integer pitch classes 0–11 in nonempty arrays. Unknown IDs, invalid ticks, unsupported modes and invalid arrays raise RangeError. No file migration or new JSON Lines operation. The [tick diagram](windows.svg) still applies. Run [check_context.mjs](check_context.mjs) with Node.

```js
import {indexHarmony} from "./chart.mjs";
import {comparePitchClasses} from "./plan.mjs";
const view=indexHarmony({song:{key:{state:"tonal",mode:"major",tonic:{step:"C"}}},
  tracks:[],harmony:{chords:[{id:"g",label:"G7",start:0,duration:480},
    {id:"c",label:"C",start:480,duration:480}]}});
console.log(view.at("g").roman, view.at("g").role); // V7 dominant-resolution
console.log(comparePitchClasses([0,4,7],[0,3,7]).added); // [4]
```

## Key events · 調の変更 · Cambios de tonalidad · 调性变化

Use the [index](chart.mjs) to separate phrases even after a return to the initial key. The same snapshot supports comparison in either direction.

調が元に戻っても、途中の調変更でフレーズを分けられます。2地点の調そのものも比較できます。

Separa las frases aunque se vuelva a la tonalidad inicial. También puedes comparar las tonalidades de dos posiciones.

即使回到原调，也能根据中间的调性变化划分乐句。还可比较两处的调性。

- `hasKeyChange(fromTick,toTick) → boolean` tests the half-open source tick interval (fromTick,toTick]. A repeated written key counts as an event. An empty interval returns false.
- `sameKey(a,b) → boolean` compares effective pitch class and mode, ignoring intervening changes. Two unresolved keys compare equal. Either order is valid.
- Both methods use the existing immutable snapshot in O(log n) time. Negative, fractional or unsafe ticks and a reversed event interval raise RangeError. No migration is required. Run [check_context.mjs](check_context.mjs).

```js
import {indexHarmony} from "./chart.mjs";
const key={state:"tonal",tonic:{step:"C"},mode:"major"};
const index=indexHarmony({song:{key},tracks:[],harmony:{chords:[]},
  timeline:{keyChanges:[{at:50,key:{...key,mode:"minor"}},{at:70,key}]}});
console.log(index.sameKey(10,70),index.hasKeyChange(10,70)); // true true
// tick 10       50       70
//      C major  C minor  C major
```
