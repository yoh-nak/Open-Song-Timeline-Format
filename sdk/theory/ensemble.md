# Ensemble voicing and scoring · Theory 0.19.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)

[Chord resolution and voicing preferences](preferences.md#en)

[Technique constraints and allocation](technique.md#en)
## Ensemble voicing and scoring

For two strings and three chord tones, inspect which class is missing. A partial choice needs review. Compare candidates with explicit costs. Check truncated before treating a search as complete.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)

[コードの解釈と配置の採点](preferences.md#ja)

[奏法の制約と音の割り当て](technique.md#ja)
## 合奏の配置と候補の採点

弦が2本で構成音が3つなら、どの音を省いたか確認できます。候補ごとに省略や音域のコストを確認し、採用を判断します。truncated が true の場合は未探索の候補があります。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)

[Interpretación de acordes y puntuación de voces](preferences.md#es)

[Restricciones técnicas y reparto](technique.md#es)
## Disposición y evaluación de conjuntos

Si hay dos cuerdas para tres notas, revisa la nota omitida. Compara las penalizaciones de las opciones. Si truncated es true quedan opciones por explorar.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)

[和弦解析与声部评分](preferences.md#zh)

[演奏限制与分配](technique.md#zh)
## 合奏声部与候选评分

两根弦弹三个和弦音时，可检查省略的音级和音域代价。请在采用之前复核。truncated 为 true 表示尚有未搜索的候选。

<a id="api"></a>
## API

Import [voices.mjs](voices.mjs) or rebuild [embed.mjs](embed.mjs). Use a control thread. These read-only operations add no CLI commands or format changes. Pass plain data to evaluateVoicing and checkParts. Keep callback implementations in the host, separate from untrusted input.

MIDI keys are integers 0–127. Each part is a list of up to 128 keys. Classes are distinct integers 0–11 in a nonempty array. Indices are zero-based. Score callbacks return finite numbers, with larger values preferred. Null can reject a choice only where specified. Invalid ranges and nonfinite scores raise RangeError. Tests are in [check_ensemble.mjs](check_ensemble.mjs).

### Search and assignment

- `searchCourses(pcs,tuning,options) → {best,visited,truncated}` uses [courseOptions](voices.md#api) and explores muted or sounding courses in physical order, with distinct MIDI keys. minNotes defaults to 1 and maxNotes to the number of courses. stretch limits stopped positions, courseSpan limits physical index separation. Defaults 127 and 11. Optional target orders each row by distance. perCourse (1–128, default 128) and limit (1–10000000 nodes, default 100000) bound search. score receives notes, active, missing, covered, highestFret and stretch. Return null to exclude a grip. Best contains notes, active choices, missing classes and score, or is null. A grip can omit chord tones. Use a callback to enforce adjacency or technique constraints.
- `voiceEnsemble(pcs,keys,targets,options) → {best,truncated}` searches strictly increasing keys for 1–32 target registers. Keep perClass nearest keys per part (1–128, default 3) and width leading prefixes (1–512, default 40). score receives index, target, note, pc, distinct, gap and prior and returns a cumulative score. Gap is zero for the first voice. Best contains notes, missing classes and score or is null. Either search can truncate before proving feasibility or optimality.
- `chooseParts(players,attempts,candidate,{first=false}={}) → array | null` assigns parts greedily to 1–32 players. candidate(player,attempt) returns null or nonempty notes in an object with optional score (0), allowRepeat (false) and nonnegative repeatCost (0). Each player gets 1–256 attempts. Repeats compare sorted keys, including doublings. First accepts the first eligible part. Otherwise choose the highest adjusted score. Each result has notes, attempt, score and repeated. A missing part rejects the whole assignment.
- `improveRegister(parts,{score,lo=0,hi=127,epsilon=0}) → object | null` compares the input with independent shifts of one whole part by ±12 semitones. Accept 1–32 parts. The callback receives trial parts and can return null. Only gains above nonnegative epsilon replace the incumbent. Result contains parts, index (null for original), delta and score, or null if all trials were rejected.

### Evidence and ranking

- `ensembleProfile(parts) → object` reports sorted keys with duplicates, sizes, spans, occupied part count, cross-part unison count overlap, distinct pcs and adjacent gaps. Up to 128 parts. A doubled pitch in two parts represents two assigned notes. Timing and simultaneous playability require host context.
- `checkParts(parts,options={}) → {ok,total} | {ok,reason,part?,group?}` checks up to 128 parts. Set inclusive lo and hi, unique for no repeated key, maxNotes (0–16384), limits as per-part min, max and span, and groups as arrays of part indices requiring at least one sounding note. Reasons are size, range, duplicate, span, total or silent. Completely empty output fails.
- `evaluateVoicing(pcs,parts,options={}) → {profile,missing,outside,penalties,score}` compares a nonempty voicing with allowed classes. Omission costs follow the order of pcs in omission. For an adjacent gap below lowGap with its upper note below lowBelow, charge the shortfall times lowCost. Above wideGap charge the excess times wideCost. Keys farther than radius from center incur edgeCost. Costs default to zero and must be nonnegative. Gaps use 0–127 semitones, lowBelow 0–128, center 0–127 and radius nonnegative. Each charge has kind, index into pcs, gaps or keys, and amount. Score is the negative sum, or null for an outside class.
- `rankVoicings(items,{bonus,epsilon=0}={}) → array` ranks up to 512 records with notes, score, optional string group and numeric tie. Each round bonus receives index, rank, newGroup and distance to the nearest selected voicing (directed mean nearest-key distance, null on the first round). Bonus defaults to zero. Lower tie wins within epsilon, then original order. Returns index, adjusted score and distance per pick.

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {searchCourses,evaluateVoicing} from "./voices.mjs";
const pcs=[0,4,7];
const result=searchCourses(pcs,[60,64],{maxFret:3,
  score:({covered,highestFret})=>covered*10-highestFret});
console.log(result.best.notes,result.best.missing); // [60,64] [7]
const report=evaluateVoicing(pcs,[result.best.notes],{omission:[3,5,8]});
console.log(report.score,report.penalties[0].index); // -8 2
```

```text
class         0      4      7
MIDI          60     64     --
omission      0      0      8
```
