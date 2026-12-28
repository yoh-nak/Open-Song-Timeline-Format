# Scale rules and comparison pitches · Theory 0.22.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)
## Scale rules and comparison pitches

Give two scales the same chord backing. Compare the tones unique to each scale first. The host supplies its own style vocabulary, rules, timing and sound.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)
## スケールの判定条件と比較試聴の音選び

同じコードを伴奏にして、二つのスケールの違いが聞き取れる音を優先して選びます。ジャンルの辞書と配点、試聴のタイミング、音色は利用側で指定します。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)
## Reglas de escalas y alturas de comparación

Compara dos escalas con el mismo acorde. Se prefieren las notas que distinguen cada escala. El anfitrión define el vocabulario, los pesos, el ritmo y el sonido.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)
## 音阶规则与对比试听选音

使用同一和弦伴奏，优先比较能听出两个音阶差异的音。宿主提供风格词表、权重、节奏与音色。

<a id="api"></a>
## API

Import [plan.mjs](plan.mjs) or regenerate the embedded build. Use a control thread. These operations return data only. See [tests](check_selection.mjs). Pitch class lists contain 1–12 distinct integers from 0 to 11 unless indicated. Invalid values raise RangeError. Malformed object containers may raise TypeError.

- `matchStyle(text,entries) → string | null` picks the first matching id in up to 128 dictionary entries. Each has a nonempty id and optional words and fragments arrays (up to 128 literal strings each, 1–128 UTF-16 units). Text is limited to 65536 units. Matching ignores case and normalizes common dash variants. Words need non-word boundaries using ASCII letters, digits and underscore. Fragments allow substring matches. This only interprets metadata supplied by the caller.
- `scoreScaleRules({id,pcs},context,policy={}) → {bonus,raw,fit,applied,uncertain}` evaluates one scale without changing its harmonic rank or warnings. Context includes chord family, relative intervals, optional lens (default chord), absolute key and estimate pitch class lists, and boolean cadence, minorResolution, substitute and blues (default false). Policy accepts [scoreScaleFit](preferences.md#api) weight (here default 0), outsideCost, estimateFactor, minimum, maximum and decimals. Set requireThirdOrKey to suppress scoring when both third and authored key are absent. A key estimate never satisfies this requirement.
- Policy rules are an ordered array of up to 128 objects with finite amount. Optional selectors ids, families and lenses each accept 1–128 nonempty strings. Boolean conditions are cadence, minorCadence (cadence and minorResolution), substitute, blues and authored (explicit key). All specified conditions must match. Matching amounts are added to fit.fit in order. Applied lists zero-based indices. Bonus clamps and rounds the raw total. When uncertain, raw and bonus are zero and applied is empty.
- `comparisonTones(pcs,chord,reference=[]) → array` uses absolute classes. Keep non-chord tones outside the reference first. If none exist, return all non-chord tones, then fall back to the whole collection if necessary. Each record has pc, different and chordTone. Source order is preserved. The reference may be empty.
- `selectChordTone(intervals,priority,{fallback=null}={}) → number | null` picks the first requested relative class present. Priority permits 0–128 classes and repeats. An explicit fallback can be absent from the chord.
- `nearestPitch(pc,anchor,low=0,high=127) → number | null` folds a signed safe integer pitch to its class and chooses the closest MIDI key within inclusive bounds. Equal distances favor the lower note. Anchor and bounds are MIDI keys 0–127. No match returns null.
- `approachPitch(target,{step=1,above=false,turnAt=null,low=0,high=127}={}) → number | null` selects an approach below or above a target MIDI key in range. At or above the optional MIDI turnaround key the direction reverses. If a step of 1–127 semitones would leave the range, try the opposite side, then return null.

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {comparisonTones,nearestPitch} from "./plan.mjs";
const pool=comparisonTones([0,2,4,5,7,9,10],[0,4,7],[0,2,4,5,7,9,11]);
console.log(pool[0].pc,nearestPitch(pool[0].pc,72,60,84)); // 10 70
```

```text
class       0  2  4  5  7  9  10  11
reference   x  x  x  x  x  x       x
candidate   x  x  x  x  x  x   x
chord       x     x     x
selected                      70
```

### JSON

The [existing command](preferences.md#example) still accepts ostf.preferences/1 unchanged. To request the additional reports, run `node preferences.mjs` with version ostf.preferences/2. The 65536-byte input and exit status contract still apply. Optional style.context supplies the context above except family and intervals, which come from the resolved chord. Optional style.policy supplies the scoring policy. Each candidate receives preference. Optional comparison takes an anchor and optional low, high and reference. Each candidate receives tones with midi added. A missing register match is null. The caller chooses whether to reorder suggestions.

```json
{"version":"ostf.preferences/2","chord":{"label":"C"},"style":{"policy":{"rules":[{"amount":3,"families":["major"]}]}},"comparison":{"anchor":66,"low":60,"high":72,"reference":[0,4,7]}}
```

Each scale receives a bonus of 3 in this example.
