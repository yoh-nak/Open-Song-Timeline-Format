# Voicing and scale comparison · Theory 0.25.0-rc.1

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

## Playable voicings · 演奏可能な配置 · Disposiciones tocables · 可演奏的配置

Plan a four-note drop or a shell, spell a stack of fourths or fifths and check parts against available keys and technique limits. For strings, compare grips across fret windows. A passing result covers only the supplied constraints.

密集配置からドロップ2・3を作り、楽器の音域や奏法に照らして確認できます。四度・五度堆積の表記、指定した構成音の配置、弦ごとの押さえ方の比較にも使えます。判定は渡された制約の範囲に限ります。

Crea un drop 2 o 3, determina los grados por cuartas o quintas y coloca notas concretas. Compara digitaciones en varios trastes y comprueba solo los límites de registro y técnica indicados.

从密集排列生成 Drop 2 或 3，确定四度或五度叠置的音级，安排指定和弦音并比较不同把位。可演奏性检查只涵盖给定的限制。

### [scales.mjs](scales.mjs)

- `stackedDegrees(count,step,{first=1}={}) → number[]`. Spell 1–128 ordered voices by repeating a diatonic interval (1–8, fourth=4, fifth=5). Degrees wrap within 1–7 starting at first.
- `placeMembers(root,intervals,targets,{lo=0,hi=127,allowed,bassPenalty}={}) → number[] | null`. Choose each requested interval in order near its MIDI target, without key reuse. Supply 1–128 safe integer semitone intervals, the same number of finite targets, root pitch class 0–11 and inclusive MIDI bounds. As with placeChordTone, allowed(note) filters keys and bassPenalty(note,interval) adds nonnegative cost for the first voice. An unavailable member yields null.
- `planDrop(root,intervals,voice,{keys,lo=0,hi=127,bassMax=hi,diminishedSeventh=false}) → {close,notes} | null`. Provide playable MIDI keys (up to 128), ordered semitones, voice 2 or 3 counted from the top, and inclusive source bounds. With a third and seventh shell, use root, third, intervals[2] and seventh. Otherwise take the first four members. Starting with the lowest available note at or below bassMax, use the first strictly ascending realization within one octave. Require the lowered key in keys, even if below lo. No retry at a higher octave. Return null if impossible.

### [voices.mjs](voices.mjs)

- `checkVoicing(root,intervals,parts,{constraints={},keys,fretboard,technique}={}) → {ok,total} | {ok:false,reason,...}`. Pass 1–128 intervals and arrays of MIDI keys. checkParts checks physical constraints first. Reject duplicates in one part, keys outside the optional mask (unavailable) and nonmembers (outside). fretboard accepts tuning and assignCourses options. By default one player covers all parts. Set separate=true for one player per part. Failed assignment reports courses. Optional inspectTechnique settings add a technique check with detail. Reports the first failure, without modifying input.
- `selectGrip(pcs,tuning,options={}) → {best,truncated}`. Use rankGrips options with starts (1–128 fret positions, default [0]) in place of start and a costs object in place of priority. target defaults to tuning length, minimum to 1. Both are positive and at most the number of courses. split defaults to half the courses rounded down. An optional avoid pitch class can increase cost. The best result supplies start, cost, covered, physical active courses and two parts with duplicate keys removed. Equal costs keep the first plan. No grip yields null for best. Check truncated before assuming exhaustive search.

The beam rewards coverage and subtracts size times the absolute difference from target and pressed per stopped course. Minimize missing per absent class, deviation per note from target, stretch per fret, positions per distinct stopped fret, open per open string, full for meeting a full-course target, avoided if avoid occurs, and extra per note beyond the first. coverage, size, missing and deviation default to 1. Other weights default to 0. Use finite weights of magnitude at most 1e9.

Use integer MIDI keys 0–127. Invalid numeric parameters raise RangeError. Use offline or on a control thread. These additions leave existing signatures and formats unchanged.

```js
import {stackedDegrees,placeMembers} from "./scales.mjs";
import {selectGrip} from "./voices.mjs";
console.log(stackedDegrees(4,4)); // 1 4 7 3
console.log(placeMembers(0,[0,4,10],[47,54,59])); // 48 52 58
console.log(selectGrip([0,4,7],[48,52,55],{maxFret:0}).best.parts); // [[48],[52,55]]
```

### JSON

Send one request on stdin to `node sdk/theory/preferences.mjs`. Version 5 adds optional drop (voice plus planDrop options), grip (tuning plus selectGrip options), stack (step and optional first, explicit intervals required), and playability (checkVoicing options, parts required). Explicit intervals preserve order. Labels use resolved chromatic classes and the interpreted fifth for extended drops. Results appear under result.drop, grip, degrees and playability. The check evaluates the supplied parts independently of any generated drop. Unknown fields and malformed requests return error and exit 1. Versions 1–4 retain their contracts.

```json
{"version":"ostf.preferences/5","chord":{"label":"C7"},"drop":{"voice":2,"lo":48,"keys":[43,48,52,55,58]},"parts":[[43],[48,52,58]],"playability":{"constraints":{"unique":true},"technique":{"capacity":3}}}
```

```text
MIDI         43  48  52  55  58
close             C   E   G  Bb
drop 2        G   C   E      Bb
playability   ok, 4 notes
```

[Runnable comparisons and invalid requests](check_voicing.mjs)

[Degree names and grips · 度数と運指 · Grados y digitaciones · 级数与指法](spelling.md#ostfpreferences6) · ostf.preferences/6

[Chord catalog · コード一覧 · Catálogo de acordes · 和弦目录](spelling.md#ostfpreferences7) · ostf.preferences/7

[Movable grips · 運指の移調 · Digitaciones móviles · 指法移调](voices.md#ostfpreferences8) · ostf.preferences/8

[Course ensembles · 弦楽器の合奏 · Conjuntos de cuerda · 弦乐合奏](voices.md#ostfpreferences9) · ostf.preferences/9
