# Scale spelling and saved assignments · Theory 0.13.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>
## Pitch names and saved scales

For a scale diagram, preserve theoretical letters with limit 6. For short labels, use the default limit 2. Resolve saved choices by scope before comparing pitch classes. Distinct modes may match the same notes.

<a id="ja"></a>
## 音名と保存済みスケール

スケール図では limit に 6 を指定して音名の文字を保ち、短いラベルでは既定値の 2 で読みやすくします。保存済みの指定は適用範囲を調べてから構成音で照合します。同じ音を使う複数のモードが一致する場合があります。

<a id="es"></a>
## Notas y escalas guardadas

Conserva las letras con el límite 6 o simplifica con 2. Comprueba el alcance de cada asignación. Varios modos pueden compartir las mismas notas.

<a id="zh"></a>
## 音名与已存音阶

音阶图可将上限设为 6 以保留字母，短标签默认使用 2。先核对已存设置的范围，再比较音级集合。多个调式可能匹配同一组音。

<a id="api"></a>
## API

Use [scales.mjs](scales.mjs) for notation and [plan.mjs](plan.mjs) for read-only review. The [embedded build](embed.mjs) exposes the same calls. These additions need no file migration and add no CLI commands.

- `readPitch(value) → {step,alter,pc,name}` normalizes an octave-free A–G name (either case, b or # up to three times, Unicode equivalents, x or a double sign) or an uppercase object with integer alter from −3 to 3, default zero. Names use ASCII. Structured score APIs retain their ±2 bound.
- `spellDegree(tonic, degree, interval?, limit=2) → string` chooses the letter from degree 1–13 with up to three flats or sharps. An explicit safe integer semitone offset overrides the pitch. The limit 1–6 selects the largest written accidental before a short sharp spelling is used.
- `scalePattern(id) → {degrees,intervals}` returns fresh parallel arrays for a scaleIds entry, useful for populating menus.
- `modeTonics(tonic, parent, index) → string[]` gives all seven tonic names in parent order for the selected zero-based mode. `stackScale(intervals,size=3) → {indices,offsets}[]` gives a triad or seventh (4) per degree. Indices wrap from 6 to 0, semitone offsets continue into the next octave. Both inputs use seven strictly increasing integer offsets from 0 through at most 11, starting at 0.
- `matchScale({tonic,intervals}, candidates) → {root,pcs,indices}` compares structured tonic and nonempty safe integer semitone offsets modulo 12. Each candidate carries nonempty distinct pcs in 0–11. All equivalent sets are returned by zero-based input index in original order. No tonic preference or automatic selection.
- `savedScaleInfo(chord,entries,candidates=[],target="harmony") → {status,indices,match?,protected?}` inspects a chord against one harmony lane or the supplied track directions for a nonempty track ID. Use unique string IDs and safe nonnegative start and positive duration ticks with safe end. Half-open intersections respect chord targets or filter improvisation directions. Outer indices address entries. Status is none, overlap (multiple or partial), custom (no usable scale), or exact (one equal span). Exact includes match even with zero candidates. Protection marks multiple targets or an indirect pitch source. Check references and host locks separately before edits.
- Invalid pitch, degree, pattern, collection or placement raises RangeError. Use validated score objects. No score validation, write or synthesis occurs here. Run [check_spelling.mjs](check_spelling.mjs).

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {scalePattern,spellDegree,modeTonics,stackScale} from "./scales.mjs";
import {savedScaleInfo} from "./plan.mjs";
const {intervals}=scalePattern("ionian");
console.log(modeTonics("Eb",intervals,1)[0]); // Db
console.log(spellDegree("G##","7",11,6)); // F###
console.log(stackScale(intervals,4)[6].offsets); // 11,14,17,21
const chord={id:"c",start:0,duration:8};
const saved={...chord,id:"s",tonic:{step:"C"},intervals};
console.log(savedScaleInfo(chord,[saved],[{pcs:intervals}]).match.indices); // [0]
```

```text
degree     1   2   3   4   5   6   7  | 1   2   3   4   5   6
offset     0   2   4   5   7   9  11  |12  14  16  17  19  21
stack                              B  |     D       F       A
```
