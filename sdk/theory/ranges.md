# Range analysis · Theory 0.23.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>
## Scale edits and chord contexts

To replace a scale over part of a song, mark protected entries first. Only the writable pieces receive new IDs from the host. Check missing chord tones and concrete notes before accepting. A possible approach note is a listening hint. Compare repeated chords with the same neighbours, duration and written key. Use stacked thirds for a chord palette.

<a id="ja"></a>
## スケールの範囲編集とコードの前後関係

指定区間のスケールを変更する前に、参照中の項目や適用先の指定がある項目を保護します。例では 30～45 tick を残し、その前後だけを編集します。コードの不足音と実際の演奏音を別々に確認できます。経過的に使える可能性のある音は試聴して判断してください。前後のコード、長さ、明示された調が一致する箇所を探せます。各音から3度ずつ積み上げた和音をコード選択に利用できます。

<a id="es"></a>
## Edición de escalas y contexto armónico

Protege las entradas vinculadas antes de sustituir una escala. En el ejemplo se conserva el tramo entre los ticks 30 y 45. Revisa por separado los sonidos del acorde ausentes y las notas interpretadas. Las aproximaciones son hipótesis. Compara pasajes con acordes vecinos, duración y tonalidad escrita iguales. Obtén acordes por terceras.

<a id="zh"></a>
## 音阶区间编辑与和弦上下文

替换音阶前先保护被引用的条目。示例保留第 30 到 45 tick 之间的片段，只编辑两侧。分别检查缺失的和弦音与实际演奏音。经过音提示需要试听确认。可按相邻和弦、时值及明确写入的调性查找重复片段，并用三度叠置生成候选和弦。

<a id="api"></a>
## API

Use [resolved lanes](review.md#api) on a control thread. All intervals are half-open source ticks. A window is {start,end} with nonnegative safe integers and end greater than start. Pitch classes are distinct integers from 0 through 11.

- [planScaleRange(window, entries, mode="fill") → plan](plan.mjs). Each entry needs unique string id, start, positive duration and explicit boolean locked. The caller selects one lane and resolves locks, targets and references. Fill blocks all hits. Replace blocks locked hits. Inspect protectedRanges, writable, hits, protectedIds, writtenTicks, protectedTicks and complete. For each changed entry retained gives id and surviving pieces, empty for full removal. Unchanged entries are omitted. Exceeding two million candidate intersections raises RangeError. The caller must recheck freshness, preserve metadata, allocate IDs, maintain bindings and handle undo.
- [subtractRanges(window, cuts) → Window[]](plan.mjs) merges and clips exclusions for a range preview. [inspectScaleRange(index, window, pcs) → Row[]](plan.mjs) reports clipped chord spans, absolute missing pitch classes, interior keyChanges and open or unsupported issues. Use [indexHarmony(lanes).overlapping(start,end)](chart.mjs) for the original chord bounds and key at chord onset.
- [indexNoteEvidence(gates, ppq) → query](plan.mjs) takes resolved {trackId,clipId,start,end,pitch} gates, string IDs, MIDI 0–127 and positive integer PPQ. query(window, chordClasses, scaleClasses, track=null) returns notes with input index, overlapStart, overlapEnd and carried, counts and missingChordTones. Supply null for unknown chord or scale. Each sounding gate counts once. Status is inside, chordGap, unresolved, approach or outside. A possible approach lasts up to half a quarter note and lies within two semitones of an adjacent in-scale note in the same clip, separated by at most a third of a quarter note without overlap. Rebuild after edits.
- [groupChordContexts(chords, keyAt) → {rows,repeated}](chart.mjs) compares adjacent labels, durations and authored tonic class and mode. Pass indexHarmony(lanes).keyAt. Use unique IDs and nonoverlapping labelled spans. Spaces and accidental glyphs are normalized. A gap breaks adjacency. Signatures describe labels, not structural equivalence. Recheck the actual notes before batch edits.
- [scaleConnection(chord,scale,next,nextScale,strategy="balanced") → metrics](plan.mjs) compares a selected adjacent pair within one key event. Supply structured chords and scales with pcs and mode. Strategies smooth, balanced and tension return total, shared, sharedChord, chromatic, resolved and dominant. [scaleFocus(scale,approach="chord",context={})](plan.mjs) returns bonus, overlap, outside and source for an id and pcs. Pass chord, key or performance and optional key or estimate with pcs, cadence and minorResolution. No optimization is run.
- [diatonicChords(tonic,mode) → Chord[]](scales.mjs) builds alternating triads and sevenths from a tonic class and a [supported mode](review.md#manual). Each result has degree, roman, root, quality, intervals and pcs.
- Invalid windows, missing locks, invalid pitch-class sets and unsupported strategies raise RangeError. No file migration, new CLI operation or change to existing plan APIs. [Embedded script](embed.mjs) exposes the same functions. Run [check_ranges.mjs](check_ranges.mjs).

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {planScaleRange} from "./plan.mjs";
import {diatonicChords} from "./scales.mjs";
const result=planScaleRange({start:10,end:90},[
  {id:"held",start:30,duration:15,locked:true}
],"replace");
console.log(result.writable); // [10,30) and [45,90)
console.log(diatonicChords(0,"major")[9].roman); // V7
```

```text
10        30      45                       90
|  write  | keep  |          write         |
```
