# Written pitch and register · Theory 0.25.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>
## Written pitch and register

Supply the concert MIDI pitch, chromatic shift and letter movement. Only the written name changes. Choose a chord tone near a target while excluding occupied keys. Require the bass when checking scale coverage.

<a id="ja"></a>
## 記譜音と音域

実音の MIDI ノート番号に対して、半音数と音名の移動幅を指定すると記譜音を得られます。再生する音高は変わりません。使用済みの音を避けて目標音に近いコード構成音を探し、ベース音も含むスケールを選べます。

<a id="es"></a>
## Altura escrita y registro

Indica la altura real, el desplazamiento en semitonos y el avance de letras. Solo cambia el nombre escrito. Evita teclas ocupadas al distribuir voces y comprueba que la escala incluya el bajo.

<a id="zh"></a>
## 记谱音与音域

输入实际 MIDI 音高、半音位移和字母步数，仅改变记谱音名。配置声部时避开已用音，选择音阶时可要求包含低音。

<a id="api"></a>
## API

Use [scales.mjs](scales.mjs) and [plan.mjs](plan.mjs) or [embed.mjs](embed.mjs). No score migration or new CLI operation. These calls operate on numbers and metadata without writing a score or playing notes. Hosts own instrument limits, tuning, transpositions and preferences.

### Pitch and register

- `spellMidi(midi,options={}) → {step,alter,octave,name}` spells a MIDI key (integer 0–127). Supply a spelled root and intervals (safe integers, up to 12 distinct classes) to follow the chord. Optional parallel degrees use 1–7. Otherwise toneDegree resolves chord members. Other pitches use sharps or flats when flats is true. Concert-to-written semitones range from −48 to 48. Supply letterSteps (−28 to 28) for non-octave shifts. One letter step moves C to D. Octaves default to seven steps per octave. Both shifts must be integral and yield at most six accidentals. The returned name uses x for double sharp.
- `writtenOctave(midi,name) → number` checks a spelling without an octave, including Unicode accidentals, against a MIDI key and returns the octave of the written letter. B#3 and C4 both sound as MIDI 60.
- `indexPitchRange(lo,hi,{mask,offset=0}={}) → object` snapshots an inclusive MIDI range. Optional Boolean or 0/1 array starts at MIDI offset and must end within 127. Outside the supplied mask all keys are disabled. Frozen keys are ascending, lo and hi are the first and last enabled keys or null. contains(n) tests membership, inBounds(n) ignores the mask. A supplied mask does not establish physical playability.
- `placeChordTone(root,intervals,target,options={}) → {note,index,cost} | null` searches octave equivalents of 1–128 safe integer offsets from a root class. Use a finite MIDI target, inclusive lo and hi (default 0–127), used MIDI keys and allowed(note) predicate. Cost is absolute distance plus penalty(note,interval) and changeCost for leaving a preferred zero-based interval index (−1 disables preference). The preferred minimum wins within tolerance of target. Otherwise the global minimum wins, then earlier interval and lower key. Costs and tolerance are finite nonnegative numbers, default zero. Null means no eligible key. Inputs remain unchanged.

### Scale coverage

- `patternClasses(root,intervals,bass=null) → number[]` transposes nonempty integer semitone offsets from a root class. Duplicates collapse in source order. An absolute bass class is appended when absent.
- `degreeLabel(interval,index) → string` prints the chromatic alteration of a zero-based major-scale degree (0–6) for the specified ascending semitone offset (0–11).
- `selectScalePattern(tones,patterns,{bass=null,rules=[],order}={}) → string | null` uses a common origin for tones, bass and every pattern. Supply nonempty sets as arrays of distinct classes 0–11. Each matching rule contributes its prefer list of IDs before order (default own enumerable keys). Optional all, any and none test chord tones only. Empty conditions impose no constraint. The first pattern containing all tones and optional bass wins. No match returns null. Unknown IDs encountered during search raise RangeError.
- Invalid numeric ranges, inconsistent spellings, malformed masks and invalid pitch classes raise RangeError. Run [check_register.mjs](check_register.mjs).

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {spellMidi,indexPitchRange,placeChordTone} from "./scales.mjs";
import {selectScalePattern} from "./plan.mjs";
console.log(spellMidi(60,{semitones:2,letterSteps:1}).name); // D4
const range=indexPitchRange(60,67,{offset:60,mask:[1,0,0,0,1,0,0,1]});
console.log(placeChordTone(0,[0,4,7],63,{used:[60],allowed:range.contains}).note); // 64
console.log(selectScalePattern([0,4,7],{a:[0,4,7],b:[0,4,7,10]},{bass:10})); // b
```

```text
MIDI      60 61 62 63 64 65 66 67
mask       1  0  0  0  1  0  0  1
used       C
target              ^
chosen                 E
```

<a id="native"></a>
## C++17 · Native pitch masks · 構成音の集計 · Máscaras de notas · 音级掩码

Use [review.hpp](review.hpp) to prepare input for native chord review. Bit 0 represents C. Bit 11 represents B. Repeated offsets collapse. Offsets of 12 or more also mark extensions. A separate bass participates only when the chord has tones.

C をビット 0、B をビット 11 として集計します。12 半音以上の音程はテンションの集合にも記録します。構成音が空の場合、ベース音だけからコードを作りません。

El bit 0 representa C y el 11 representa B. Los intervalos desde 12 semitonos también marcan extensiones. El bajo solo participa si hay notas del acorde.

第 0 位代表 C，第 11 位代表 B。大于等于 12 个半音的音程也计入扩展音。没有和弦音时不单独计入低音。

- `int spelledClass(char step, int alter=0)` returns class 0–11 for uppercase A–G with semitone alteration or −1 for an unknown step.
- `Chord chordFromIntervals(int root, const std::vector<int>& intervals, int bass=-1)` accepts root and bass classes or −1 for unknown. Other classes throw std::invalid_argument. Unknown root yields empty masks. Signed offsets are reduced modulo 12. Use [check.cpp](check.cpp) for standalone tests.

```cpp
#include "review.hpp"
#include <cassert>
int main() {
    using namespace ostf::theory;
    const auto c=chordFromIntervals(spelledClass('C'),{0,4,7,14},11);
    assert(c.extensions==bit(2) && c.mask()==(c.tones|bit(11)));
}
```
