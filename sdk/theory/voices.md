# Voices and fretted courses · Theory 0.25.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)

[Chord resolution and voicing preferences](preferences.md#en)

[Technique constraints and allocation](technique.md#en)

[Ensemble voicing and scoring](ensemble.md#en)
## Voice allocation and fingering

Split notes between two hands or assign one line per player. Each course is one independently fingered string or group of strings. A search can return a useful candidate before its budget runs out. Check truncated before claiming an optimum.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)

[コードの解釈と配置の採点](preferences.md#ja)

[奏法の制約と音の割り当て](technique.md#ja)

[合奏の配置と候補の採点](ensemble.md#ja)
## 声部の割り当てと運指

両手で和音を分ける場合と各奏者に単音を割り当てる場合を分けて扱います。複弦は一緒に押さえる弦を1コースと数えます。探索結果の truncated が true なら、より良い候補が残っている可能性があります。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)

[Interpretación de acordes y puntuación de voces](preferences.md#es)

[Restricciones técnicas y reparto](technique.md#es)

[Disposición y evaluación de conjuntos](ensemble.md#es)
## Distribución de voces y digitación

Reparte las notas entre dos manos o asigna una línea a cada intérprete. Un orden puede contener varias cuerdas pulsadas juntas. Si truncated es true puede haber mejores opciones.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)

[和弦解析与声部评分](preferences.md#zh)

[演奏限制与分配](technique.md#zh)

[合奏声部与候选评分](ensemble.md#zh)
## 声部分配与指法

可将和弦分配给双手，也可为每位演奏者分配一个音。同按的一组复弦视为一个弦组。若 truncated 为 true，仍可能存在更好的方案。

<a id="api"></a>
## API

Use an interval policy to retain important tones when players are limited. A compound second can carry a different cost from a simple second.
人数が限られるときに残したい構成音を指定します。長2度と長9度に別々の重みを設定できます。
Define qué notas conservar con pocos intérpretes. Una segunda y una novena pueden tener costes distintos.
演奏人数有限时，可指定优先保留的和弦音。二度和九度可设置不同权重。

`tonePolicy(bands,{below=0,limited=1}={}) → {weights,penalty}` copies a nonempty ordered array. First match wins. Each band has inclusive semitone bounds min and max (default 0–127), optional zero-based index (0–127, default -1 for any), finite priority and nonnegative omission cost omit, plus optional nonnegative low cost per semitone.
- `weights(intervals,capacity=intervals.length) → {priorities,omission}` accepts up to 128 integer intervals 0–127. When capacity (integer 0–128) is smaller than the input length, multiply omission costs by limited (0–1). Pass priorities to orderTones and omission to evaluateVoicing.
- `penalty(note,interval) → number` ignores index-specific bands. Multiply the distance below the threshold (integer 0–128) by low. Use directly with placeChordTone. Invalid numeric values and uncovered intervals raise RangeError.

```js
import {tonePolicy} from "./voices.mjs";
const policy=tonePolicy([{min:14,priority:7,omit:6,low:2},{priority:1,omit:2}],{below:50,limited:.5});
console.log(policy.weights([0,2,14],2),policy.penalty(46,14));
// semitones    0  2 14
// priorities   1  1  7
// omission     1  1  3     penalty 8
```

Import [voices.mjs](voices.mjs) or rebuild the [embedded script](embed.mjs) with this additional module. No file migration or CLI change. MIDI keys are integers 0–127. Provide tuning in physical course order. Models use fret geometry and supplied costs. They cannot certify comfort or technique. Use searches on a control thread.

### JavaScript

- `orderTones(weights,{defer=-1,count=weights.length}={}) → number[]` orders indices by descending finite weight with stable ties. Defer one index to the end before taking count (0 to length). Use for optional roots.
- `distributeVoices(notes,players,voices=players) → number[]` samples sorted unique keys at equal index intervals and cycles the pool for doublings. One note per player or [] for no notes. Counts 1–128.
- `compactVoicing(notes,range,{capacity=5,span=12}={}) → number[] | null` keeps a feasible set or minimizes octave movement to a close position with the same bass class. Supply [indexPitchRange](voices.md#api). Capacity 1–128. Null means no eligible close position.
- `splitVoicing(notes,{cost,lo=0,hi=127,span=12,capacity=5,limit=200000}) → {parts,score,visited,truncated}` takes at most 32 keys, collapses duplicates and tries each pitch and its immediate octave neighbors in two parts. The inclusive register applies to output. Capacity 1–16 per part. Minimize finite cost(left,right) on sorted arrays with no repeated key. First minimum wins. Limit 1–10000000 counts visited nodes. Null parts and score mean no solution found so far. Check truncated before concluding infeasibility.
- `assignCourses(notes,tuning,{maxFret=24,span=4,positions=4,openOnly=[]}={}) → {frets,courses} | null` finds the first exact placement on 1–8 distinct courses. courses maps each input note to its zero-based course. Frets are indexed by course with null for mute. Positions (0–8) counts distinct stopped frets. Empty input or no assignment returns null.
- `planFingering(frets,{fingers=4,span=4,barre="auto"}={}) → {fingers,bar,stretch} | null` checks 1–16 courses and 1–16 fingers. A single straight barre may cross a higher fret. Mutes and lower frets interrupt it. Auto keeps separate fingers where possible and reports an optional bar. Prefer chooses a feasible barre first. Avoid disallows it. Use lowercase prefer or avoid. Bar fields include first and last course, width, fret, covered, optional and required.
- `courseOptions(pcs,tuning,{lo=0,hi=127,start=0,maxFret=24,span=maxFret,openOnly=[]}={}) → Array<Array<{note,fret,course}>>` finds keys in a fret window for a nonempty set of distinct absolute classes 0–11 on 1–12 courses. Open strings remain eligible. openOnly holds zero-based indices.
- `rankGrips(pcs,tuning,options) → {grips,truncated}` uses the preceding options plus priority(covered,count,pressed), width (1–512, default 100), perGroup (1 to width, default width) and positions (0–12, default 4). Higher finite priority wins. At each course retain up to perGroup states per sounding count and coverage mask, within width. Each grip reports active choices, covered class count, distinct stopped positions, stretch and score. Partial coverage and unison doublings are possible. Pruning sets truncated. Check coverage before adoption.
- Fret and span limits are integers 0–127. Open strings do not increase stretch. MIDI lists default to at most 128 entries. Invalid pitches, nonfinite evaluated costs, out-of-bounds indices and invalid search limits raise RangeError. See [check_voices.mjs](check_voices.mjs).

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {assignCourses,planFingering} from "./voices.mjs";
const grip=assignCourses([65,60],[60,64]);
console.log(grip.frets,planFingering(grip.frets).fingers); // [0,1] 1
```

```text
course    open    fret    MIDI
  0        60       0      60
  1        64       1      65
```

<a id="native"></a>
## C++17 · [review.hpp](review.hpp)

`ostf::theory::rankCourseVoicing(const std::array<int,N>& tuning, Mask required, int low, int high, Cost cost, std::size_t limit=1000000) → CourseResult<N>` chooses one strictly ascending pitch per course and requires exactly the requested pitch classes. Use 1–12 courses, nonzero 12-bit mask, inclusive fret bounds and positive node budget. The callback receives a const pitch array. Lowest finite cost wins with ties resolved by ascending fret traversal. Inspect found before reading pitches and cost. visited counts nodes. If truncated, optimality and absence are unresolved. Invalid tuning, limits, mask or evaluated cost throw std::invalid_argument. See [check.cpp](check.cpp).

```cpp
#include "review.hpp"
#include <cassert>
int main() {
    using namespace ostf::theory;
    const auto pick=rankCourseVoicing(std::array<int,3>{48,52,55},bit(0)|bit(4)|bit(7),
        0,4,[](const auto& p){return p.back()-p.front();});
    assert(pick.found && !pick.truncated && pick.cost==7);
}
```

## Register plans · 音域配置 · Registros · 音区配置

Use one plan for ordered keyboard registers or mallet targets. The bass preference is soft. A drop that collides with a lower note is skipped. Check the final bass after balancing.

鍵盤の左右やマレットごとに目標音を指定します。最低音の指定は優先条件です。オクターブ下げると他の音と重なる場合はそのままにします。両手に振り分けた後で最低音を確認してください。

Define objetivos para el teclado o las baquetas. El bajo es una preferencia. Si bajar una octava duplica otra nota, se conserva la disposición. Comprueba el bajo final tras repartir las voces.

为键盘或琴槌指定目标音。低音是偏好。如果降低八度后与其他音重合，就保留原位。分配双手后请检查最低音。

Import from [voices.mjs](voices.mjs) or use [embed.mjs](embed.mjs). Additive JavaScript API for offline planning. Existing calls and file formats are unchanged. Invalid ranges throw RangeError.

- `placeRegisters(root,intervals,bands,options) → {parts,unfilled,dropped}`. Root is 0–11. Supply 1–128 semitone intervals (integers 0–127) and matching finite options.weights. orderTones uses defer (default -1) and count (default all, minimum 1). lo and hi default to 0 and 127. tolerance and changeCost default to zero as in placeChordTone.
- Each of 1–32 bands has integer size, numeric starting MIDI target start and optional step (default 0). Each size is between zero and the remaining capacity of 32 distinct keys. Unfilled slots consume no capacity. offset (0–127, default 0) shifts the cyclic priority order. prefer overrides individual slots with zero-based interval indices, -1 for no preference. penalty is an optional placeChordTone callback. drop 2 or 3 lowers that voice counted from the top by one octave when there are at least three notes and the key is free and in range. Default 0 disables drops.
- Each part lists successful keys in slot order, sorted after an applied drop. unfilled records zero-based {part,slot} misses. dropped lists changed part indices. No exact MIDI key is reused.
- `balanceRegisters(lower,upper,options={}) → {parts,score,visited,truncated,fallback,omitted}`. Input MIDI keys must be in range, at most 32 per input and 32 distinct overall. Uses splitVoicing with lo=0, hi=127, span=12, capacity=5, limit=200000. Scores absolute distances to input means (centers=[48,65] for empty parts) with distance=1, crossing=0 and empty=[0,0] costs. Use nonnegative finite costs. If no complete split was found, score is null. A greedy pass prefers the lower hand for its first reserve keys (integer 0–16, default 2), then the upper hand. Inspect omitted keys and truncated before adoption. A partial plan provides no optimality guarantee.

```js
import {placeRegisters,balanceRegisters} from "./voices.mjs";
const {parts}=placeRegisters(0,[0,4,7],[
  {size:1,start:48,prefer:[0]},
  {size:3,start:60,step:4,drop:2}
],{lo:36,hi:84,weights:[3,2,1],tolerance:12,changeCost:16});
console.log(parts);
console.log(balanceRegisters(...parts).parts);
// MIDI     48  52  60  64  67
// lower     x
// upper         x   x       x
//                       64 → 52
```

See [executable checks](check_voices.mjs) for collisions and bounded fallback.

[Degree names and grips · 度数と運指 · Grados y digitaciones · 级数与指法](spelling.md#ostfpreferences6) · ostf.preferences/6

[Chord catalog · コード一覧 · Catálogo de acordes · 和弦目录](spelling.md#ostfpreferences7) · ostf.preferences/7

## Movable grips · 運指の移調 · Digitaciones móviles · 指法移调

For a chord browser, transpose saved shapes, test a slash bass and fill open slots with ranked alternatives. For diagrams, inspect an incomplete position without playing it.
コード一覧で登録フォームを移調し、最低音を確認して、残りの枠を探索候補で補えます。指板の範囲外にあるフォームは図示だけに使えます。
En una lista de acordes se pueden transportar posiciones guardadas, comprobar el bajo y completar la lista con alternativas. Las posiciones fuera de rango sirven para diagramas.
和弦列表可移调已保存的指法，检查低音并用搜索结果补足候选。超出指板的指法仅供图示。

### ostf.preferences/8

Send this single JSON object to `node preferences.mjs` on stdin. Optional gripPlan is new in v8. Versions 1–7 reject it. Source and library use absolute pitch classes and physical string order. The target is chord. Supply members for added or required tones, rootless playing and an explicit bass. Invalid fields, invalid positions or limit above 100000 yield an error and exit 1. No callbacks are evaluated from JSON.

```json
{"version":"ostf.preferences/8","chord":{"label":"D"},"gripPlan":{"source":{"root":0,"frets":[null,3,2,0,1,0]},"library":[{"root":0,"frets":[null,3,2,0,1,0]}],"tuning":[40,45,50,55,59,64],"profile":{"weights":{"coverage":30,"moves":-2,"added":-3,"omitted":-4,"stretch":-1,"count":1,"bar":-1}},"keep":3}}
```

Measured result · 実測結果 · Resultado medido · 实测结果

```
String       6  5  4  3  2  1
C            x  3  2  0  1  0
D (+2)       x  5  4  2  3  2    result.gripPlan.items[0]  (index 0)
                                  result.gripPlan.items.length = 3
```

### JavaScript · voices.mjs

- `transposeGrip(frets,sourceRoot,root,{anchor=sourceRoot,octaves=0,maxFret=24}={}) → {frets,base,delta,low,high,complete}`. Use 1–12 strings, null for mute, at least one sounding fret 0–127, roots and anchor 0–11, octaves −10…10, maxFret 0–127. Subtract the source offset from the target offset, each measured upward from the same anchor modulo 12. Only the target adds octaves. Incomplete positions can contain negative frets.
- `gripProfile({fingers=4,span=4,upperSpan=span,upperFrom=0,barre="auto",target=4,edgeCount=5,openThreshold=7,weights={}}={}) → {layout,inspect,compact,score}`. layout(frets) applies upperSpan when no pressed fret lies below upperFrom. inspect(frets) gives plan, low, high and exceedsFingers with barre set to avoid. Other barre values are auto and prefer. Use compact with compactGrip, score(root) with gripVariants. Finite signed weights default to zero. Compact factors are span, deviation from target count and edge (window begins at string index zero and meets edgeCount). Search factors are coverage, count, moves, omitted, added, stretch, fingers minus one, inversion, openHigh (open and at or above openThreshold), skipped and bar. Positive weights reward larger values. Equal scores preserve enumeration order.
- `planGrips(source,tuning,root,tones,options={}) → {items,visited,truncated}`. Pass an already positioned source and MIDI tuning, relative tones, required=tones, minimum=1 and bass=null. Options include library=[] (up to 4096 rows of root and frets), anchor=root, octaves=0, profile={}, search=true, keep=8 (1–512), reach=1, maxFret=24 and limit=100000 (1–10000000). Library positions are shifted from the common anchor, validated, deduplicated and prioritized in input order with index and delta. Remaining slots use scored variants. An empty list is valid. Check truncated before claiming exhaustive search. Invalid bounds or unknown weights throw RangeError. JSON positions source automatically and defaults anchor to source.root.

```js
import {transposeGrip,planGrips} from "./voices.mjs";
const shape={root:0,frets:[null,3,2,0,1,0]};
const {frets}=transposeGrip(shape.frets,0,2);
const {items}=planGrips(frets,[40,45,50,55,59,64],2,[0,4,7],
  {anchor:0,library:[shape],search:false});
if (items[0].frets.join()!==",5,4,2,3,2") throw Error("unexpected position");
```

[Module, embedded and JSON checks](check_voices.mjs)

## Course ensembles · 弦楽器の合奏 · Conjuntos de cuerda · 弦乐合奏

A DAW can distribute a chord among performers, constrain simultaneous stops and rank alternatives by coverage and register. A browser can reward diverse alternatives without executable scoring callbacks.
DAWで弦楽器の重音を選び、音域と構成音の充足度から奏者ごとの配置を決められます。候補一覧では似た配置が続かないように加点できます。
Un DAW puede repartir un acorde entre intérpretes según el registro y las notas cubiertas. La lista puede premiar alternativas distintas.
宿主可以根据音域与和弦音覆盖率分配各声部，限制双音的指位距离，并优先展示不同的配置。

### ostf.preferences/9

Pass one request on stdin to `node preferences.mjs`. Versions 1–8 reject the optional courseParts field. It takes tuning and the planCourseParts options below except assignment. The chord supplies the root and ordered pitch offsets. If members is supplied, its tones include additions. This is a scored search, so missing notes are possible and members.required and members.bass are not hard constraints. Invalid profiles, unknown fields or a worst-case budget over 1000000 visits return an error and exit 1.

```json
{"version":"ostf.preferences/9","chord":{"label":"C"},"courseParts":{"tuning":[48,55,62,69],"minNotes":2,"maxNotes":2,"maxFret":12,"courseSpan":1,"positionGap":7,"weights":{"coverage":30,"center":-0.65,"width":-0.3,"highest":-0.4,"bass":4},"lo":48,"hi":81,"variants":[{"shift":-6},{"shift":6,"bassIndex":1}],"attempts":2,"players":2,"spacing":12}}
```

Measured result · 実測結果 · Resultado medido · 实测结果

```
MIDI       60  64  72
Player 1    C4  E4       [60,64]
Player 2        E4  C5   [64,72]
visited = 140    truncated = false
```

### JavaScript · voices.mjs

- `planCourses(root,intervals,tuning,options={}) → {best,visited,truncated}`. Choose one assignment on 1–12 physical strings with MIDI open pitches, root class 0–11 and 1–128 ordered semitone offsets. Best is null or {notes,active,missing,score}. Use searchCourses bounds lo, hi, minNotes, maxNotes, start, span, maxFret, openOnly, stretch, courseSpan, perCourse and limit. positionGap=127 counts open strings when limiting the largest difference in stops. Optional assignment applies assignCourses constraints (up to eight strings). shift is a semitone offset from midrange, clamped to bounds. Omitting shift preserves ascending fret enumeration. Explicit zero sorts by proximity to midrange. Enumeration order breaks ties.
- Signed weights default to zero. coverage counts distinct chord classes, center measures the distance between the outer pitches' midpoint and target, width is their separation, highest is the highest stop, bass rewards the lowest pitch matching the interval at bassIndex=0 (zero-based, wraps), count counts notes, deviation is the absolute difference from goal=1 and root rewards root presence. Use negative weights for costs.
- `planCourseParts(root,intervals,tuning,options={}) → {parts,visited,truncated}`. Adds players and attempts (each 1–32, default 1) and variants (1–128 objects with optional shift and bassIndex, default [{}]). Select cyclically by startIndex (default 0) plus player×playerStep and attempt×attemptStep (steps default 1). Reuse identical variant indices. Each performer greedily prefers a mean pitch near center (default midrange) adjusted symmetrically by spacing=0 semitones. Set repeatCost=0 or allowRepeat=false to control exact duplicates. Each part includes notes, attempt, score and repeated. Parts is null if any performer cannot be assigned. Check truncated for shortlist or visit limits. Limit is per distinct variant.
- `rankByDiversity(items,{first=0,newGroup=0,distance=0,cap=128,epsilon=0}={}) → Array<{index,score,distance}>`. Supply up to 512 rows with notes, score and optional group and tie. Apply first to the first choice, newGroup to later unseen groups and distance times the capped nearest voicing distance. Invalid bounds or nonfinite weights throw RangeError. Existing callback APIs remain available.

```js
import {planCourseParts} from "./voices.mjs";
const options={"tuning":[48,55,62,69],"minNotes":2,"maxNotes":2,"maxFret":12,"courseSpan":1,"positionGap":7,"weights":{"coverage":30,"center":-0.65,"width":-0.3,"highest":-0.4,"bass":4},"lo":48,"hi":81,"variants":[{"shift":-6},{"shift":6,"bassIndex":1}],"attempts":2,"players":2,"spacing":12};
const {parts}=planCourseParts(0,[0,4,7],options.tuning,options);
if (parts.map(p=>p.notes.join()).join("/")!=="60,64/64,72") throw Error("unexpected notes");
```

[Module, embedded and JSON checks](check_voices.mjs)
