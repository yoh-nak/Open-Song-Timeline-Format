# Voices and fretted courses · Theory 0.17.0-rc.1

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
