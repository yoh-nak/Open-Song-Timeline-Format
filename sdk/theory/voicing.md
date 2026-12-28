# Voicing and scale comparison · Theory 0.18.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>
## Voicings and similar scales

Inspect the bass and omissions before accepting a chord. Drop 2 lowers the second voice from the top by an octave. Rank related pitch sets by changes, shared tones and nearest replacements.

<a id="ja"></a>
## ボイシングと類似スケール

コードの最低音と省略音を確認できます。Drop 2 は上から2番目の音を1オクターブ下げます。類似スケールは変更音数、共通音数、置換先との距離の順で比較します。

<a id="es"></a>
## Disposiciones y escalas similares

Revisa el bajo y las omisiones. Drop 2 baja una octava la segunda voz desde arriba. Compara escalas por cambios, notas comunes y distancia.

<a id="zh"></a>
## 和弦排列与相似音阶

检查低音和省略音。Drop 2 将从上往下第二个音降低一个八度。按变化数、共同音数和替换距离比较音阶。

<a id="api"></a>
## API

Use the ES modules below or [embed.mjs](embed.mjs). These read-only additions require no score migration. Hosts still own instrument ranges, fingering, dictionaries and presets. No new CLI command.

### [scales.mjs](scales.mjs)

- `toneDegree(interval,quality="") → number` gives the one-based letter degree (1–7) for a safe integer semitone interval. Quality text can distinguish #9, #11, b13 and diminished sevenths. Interval 15 is a raised ninth. For ambiguous spellings supply explicit degrees to the inspector.
- `inspectVoicing(root,intervals,notes,options={}) → object` compares MIDI notes with a root class 0–11 and 1–12 semitone offsets (safe integers, distinct modulo 12). Use parallel letter degrees or the default toneDegree mapping. Optional flags rootless, partial and tertian default to false, false and true. Rootless treats a missing root as intentional. Partial accepts all omissions. Disable tertian to suppress named inversions. Returns bassMidi, relative bass, span in semitones, position (root, first, second, third, member or nonChord), rootOmitted, intentionalRootless and relative classes missing, intentional, constrained and outside. Doublings count once for membership.
- `voicingDistance(from,to) → number` averages the distance in semitones from each source note to its nearest destination. Multiple voices may use one destination. This measure is directional.
- `chordShell(intervals,diminishedSeventh=false) → number[] | null` finds root, third and seventh in nonempty integer offsets. Simple offsets 0, 3 or 4, and 10 or 11 must occur. Enable 9 for a diminished seventh. Compound extensions stay separate.
- `dropVoicing(close,voice) → number[] | null` returns ascending MIDI notes for Drop 2 or 3. Returns null unless four strictly ascending notes span less than an octave and the lowered note stays in range. MIDI arrays in these calls contain 1–128 integers in 0–127.

### [chart.mjs](chart.mjs) and [plan.mjs](plan.mjs)

- `chordLabelView(row,aliases) → object` interprets a label-only row using an own-property dictionary of exact suffix strings. The root consumes A–G (either case) and up to two ASCII # or b signs. The replacement must parse. Returns a shallow copy on a match. Rows with root or intervals, and unmatched labels, retain object identity. Store the original row separately.
- `rankScaleNeighbors(pcs,collections,options={}) → object[]` ranks nonempty arrays of distinct pitch classes 0–11 relative to a common origin. Each row has input index, shared, outgoing, incoming, changes and closest. Changes is the larger difference count. Closest sums the shortest circular distance from each outgoing class to an incoming class, zero if either set is empty. Sort by fewer changes, more shared tones, lower distance, optional tieBreak(aIndex,bIndex) comparator and then input order. Defaults are sameSize true, includeExact false and maxChanges 12 (integer 0–12).
- Invalid values such as empty voices, duplicate pitch classes or invalid drop numbers raise RangeError. Run [check_voicing.mjs](check_voicing.mjs).

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {inspectVoicing,dropVoicing} from "./scales.mjs";
import {rankScaleNeighbors} from "./plan.mjs";
import {chordLabelView} from "./chart.mjs";
const notes=dropVoicing([60,64,67,71],2);
console.log(notes,inspectVoicing(0,[0,4,7,11],notes).position); // [55,60,64,71] second
console.log(rankScaleNeighbors([0,4,7],[[2,4,7],[11,4,7]])[0].index); // 1
console.log(chordLabelView({label:"Dbopen"},{open:"maj7"}).label); // Dbmaj7
```

```text
MIDI        55    60    64    67    71
close              C     E     G     B
Drop 2       G     C     E           B
```
