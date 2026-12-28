# Scale review and reference selection · Theory 0.24.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)
## Scale review and reference selection

Review a scale against a chord with no third. When no authored key is present either, show a provisional interpretation. A saved scale can serve as the reference even outside the ranked list.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)
## スケールの確認と比較候補の選択

第3音がなく、キーも指定されていなければ、スケールの解釈を暫定とします。保存済みのスケールは候補一覧になくても比較の基準にできます。音の並びだけが異なる候補は比較相手から外します。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)
## Revisión y selección de escalas de referencia

Si faltan la tercera y la tonalidad escrita, la interpretación es provisional. Una escala guardada puede usarse como referencia aunque no esté en la lista. El orden de las notas no cambia la colección.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)
## 音阶复核与参照选择

如果和弦没有三音且未指定调性，分析结果仅供参考。已保存的音阶即使不在候选列表中，也可用作参照。仅音序不同的候选不会被选作对比。

<a id="api"></a>
## API

Use [plan.mjs](plan.mjs) on a control thread or regenerate the embedded script. These functions do not edit scores. See [tests](check_choice.mjs). Pitch class lists contain 1–12 distinct integers from 0 to 11. Options and candidates use plain data. Invalid classes, duplicate candidate ids or invalid flags and indices raise RangeError. Malformed object containers may raise TypeError.

- `scaleRoles(id) → string[]` maps a nonempty scale id to phrase or harmony and optional color, passing, reduced, modal and key tags. Unrecognized ids default to harmony. Use these tags for filtering.
- `reviewScaleChoice(scale,options={}) → object` accepts a candidate with id, missing and extra relative classes, and melOutside absolute classes (each array has 0–128 entries). Pass null when no candidate exists. Set intervals to the relative classes of the chord, or null for unsupported harmony. Boolean authoredKey, keyChange, performance and allowExpressive default to false. A key estimate is not an authored key.
- The report has third, tentative (no third or authored key present on a supported chord), stable (both present), coreFit (no missing or extra), fit (coreFit and no melody conflict), roles and expressive. Expressive indicates a phrase vocabulary on an opted-in performance track without extra or melody conflicts. Check ambiguity and key changes separately. A true flag alone never authorizes a write. The first applicable reason wins in this order: unsupported, key-change, ambiguous, no-scale, melody, chord, provisional, clear. A clear result only describes the supplied evidence.
- `selectScaleComparison(items,{pinned=null,saved=null,selected=null,preferred=[]}={}) → {source,index,contrast,difference}` accepts up to 512 ordered candidates with unique nonempty string id and absolute pcs. A matching pinned id wins. Otherwise use the saved object with id and pcs unless its id equals selected. Next try preferred indices in order (up to 512) skipping candidates with nonempty missing. Finally use the first item if present. A stale pin falls through. Source is pinned, saved, preferred, first or none. The reference index is null for saved and none.
- Contrast is the first item index with a different id and a different pitch set. Difference contains added, common and removed absolute classes relative to the reference. Both fields are null if no contrast exists. All indices start at zero. Tie order follows the input.

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {selectScaleComparison} from "./plan.mjs";
const items=[{id:"a",pcs:[0,4,7]},{id:"b",pcs:[7,0,4]},{id:"c",pcs:[0,3,7]}];
const result=selectScaleComparison(items,{pinned:"a"});
console.log(result.index,result.contrast,result.difference.added); // 0 2 [3]
```

```text
class    0   3   4   7
a        x       x   x
b        x       x   x
c        x   x       x
change       +   -
```

### JSON

The [existing command](preferences.md#example) accepts versions 1 and 2 unchanged. Set version to ostf.preferences/3 for a review on every scale and a selection object on result. The optional review field accepts authoredKey, keyChange, performance, allowExpressive, pinned, selected, preferred and saved (id and pcs only). The chord supplies intervals. Pass authoredKey explicitly when the source confirms a key. A scale fit hint alone does not set it. Run `node preferences.mjs` with one UTF-8 JSON object on stdin (65536 bytes maximum).

```json
{"version":"ostf.preferences/3","chord":{"label":"C5"},"review":{"saved":{"id":"previous","pcs":[0,2,4,5,7,9,11]}}}
```

The reference source is saved and all scale suggestions are tentative.
