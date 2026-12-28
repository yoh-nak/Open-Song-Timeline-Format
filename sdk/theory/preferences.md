# Chord resolution and voicing preferences · Theory 0.25.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)
## Chord resolution and voicing preferences

Review a chord before applying a scale. Explicit intervals take precedence. Compare a rootless voicing with an unintentional omission by checking the individual terms. An outside note still needs review.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)
## コードの解釈と配置の採点

保存済みの構成音を優先してコードを読み、次のコードに合うスケール候補を確認します。根音を意図して省いた場合と、弾けずに省いた場合の点差を確認できます。コード外の音は別に確認してください。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)
## Interpretación de acordes y puntuación de voces

Revisa las escalas según el acorde siguiente. Se respetan los intervalos escritos. Compara la omisión deliberada de la fundamental con una omisión forzada. Revisa las notas ajenas.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)
## 和弦解析与声部评分

先读取已写入的音程，再参考下一个和弦查看音阶候选。可比较有意省略根音和被迫省略时的分数差异。请单独检查和弦外音。

<a id="api"></a>
## API

Use [chart.mjs](chart.mjs), [plan.mjs](plan.mjs) and [voices.mjs](voices.mjs) on a control thread or regenerate the [embedded script](embed.mjs). Existing callers, the project format and the Python worker are unchanged. The [independent tests](check_preferences.mjs) cover both builds and the separate Node command.

- `resolveChord(row,{aliases={},maxAlter=3}={}) → object` accepts label-only rows or explicit root and intervals. A string or spelled root accepts up to maxAlter accidentals (0–3). Explicit intervals take priority, including when malformed. Optional colors use relative classes. Aliases map complete suffixes to replacements after an ASCII note letter and up to two # or b signs. Accidentals are consumed first. No alias or source label is written back. Returns supported, label, authored, resolvedLabel, tonic, altered and profile with base, offsets, pcs, family, essential and colors. Unsupported musical input returns supported=false and reason. Invalid row containers and options raise RangeError.
- `scoreScaleFit(pcs,options={}) → {source,inside,outside,fit,raw,bonus}` compares 1–12 distinct pitch classes with an explicit key or a lower-confidence estimate. Supply key and estimate in the same array format. The key takes precedence. Source is key, estimate or none. Without a reference the counts are null and fit is zero. Multiply the fraction inside by weight (default 1), subtract outside times weight times outsideCost (default 0), then multiply by estimateFactor (0–1, default 0) for estimates only. Both weight and outsideCost must be nonnegative. Add base (0) to get raw, clamp to minimum and maximum (defaults ±Number.MAX_VALUE), then optionally round to decimals (0–6, default null). Invalid classes, reversed limits and nonfinite scores raise RangeError. The host decides whether this preference affects ranking.
- `scoreVoicing(parts,options={}) → {score,metrics,intervals,terms}` accepts up to 128 parts of up to 128 MIDI keys (0–127) each. Compare proposed assignments after [checking playability](technique.md#api). Set root (0–11, default 0), finite base (0), wideGap (0–127 semitones, default 24), and up to 128 rules. Supply constrained and intentional as disjoint arrays of omitted relative pitch classes, excluding sounding classes. Both default to empty. The 12 finite omission costs default to zero. Only constrained omissions subtract costs. Intervals are sorted unique relative classes. Silence has null score. Invalid numeric values, conflicts and unknown metrics or modes raise RangeError.
- A rule contains metric and finite weight. Optional mode defaults to value. min and max test inclusive bounds, distance is absolute difference, excess and shortfall count only positive differences from the specified side. Threshold at defaults to zero. requireBoth defaults to false and can require both leading parts to sound. Each nonzero term has kind, zero-based rule index or omitted class, and signed amount. Sum these amounts with base to reproduce a nonempty score. Larger scores rank higher.
- Metrics include notes, occupied parts, distinct classes, cross-part unison pairs (overlap), low MIDI key, total span, number of adjacent gaps above wideGap (wide), sizes first and second, both and crossed flags for those parts, root and third flags (minor or major), tone0 through tone11, and intentional and constrained counts. Flags use 0 or 1. An absent low key is null and skips its rules.

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {resolveChord} from "./chart.mjs";
import {scoreVoicing} from "./voices.mjs";
const {profile}=resolveChord({label:"G7"});
const report=scoreVoicing([[55],[59,65]],{root:profile.base,constrained:[7],
  rules:[{metric:"third",weight:5}]});
console.log(report.score,report.intervals); // 5 [0,4,10]
```

```text
relative class     0    4    7   10
MIDI              55   59    -   65
rule                    +5
```

### JSON · DAW / LLM

Run `node preferences.mjs` from this directory with one UTF-8 JSON request on stdin (65536 bytes maximum). No paths, scripts or edits. Use the exact version below and chord. Optional next uses the same shape. Supply label or root and intervals, with optional colors and altered for explicit chords. Optional aliases apply to both chords. Melody is an array of up to 128 pitch classes. Optional scaleFit accepts scoreScaleFit options and adds a fit report to each scale without reordering. Without parts the result contains view and ranked scales. With parts (1–128 keys total) it also contains structure and evaluation. Optional boolean rootless and partial control intentional omissions. Optional preferences accepts only base, rules, wideGap and omission. Inspect structure.outside separately from the preference score. The command returns version with result on success, or version with error and exit status 1 on invalid input. The Python worker's request schema applies only to that worker.

```json
{"version":"ostf.preferences/1","chord":{"label":"G7"},"next":{"label":"Cm"},"scaleFit":{"key":[0,2,3,5,7,8,11]},"parts":[[55],[59,65]],"preferences":{"rules":[{"metric":"third","weight":5}]}}
```

The first scale is phrygian_dominant with all seven classes inside the given key, the omitted relative class is 7 and the score is 5.

[Ensemble plans · 単音合奏 · Conjuntos · 单音乐器合奏](ensemble.md#api) · planEnsemble · ostf.preferences/4

[Playable voicings · 演奏可能な配置 · Disposiciones tocables · 可演奏的配置](voicing.md#api) · ostf.preferences/5

[Degree names and grips · 度数と運指 · Grados y digitaciones · 级数与指法](spelling.md#ostfpreferences6) · ostf.preferences/6

[Chord catalog · コード一覧 · Catálogo de acordes · 和弦目录](spelling.md#ostfpreferences7) · ostf.preferences/7

[Movable grips · 運指の移調 · Digitaciones móviles · 指法移调](voices.md#ostfpreferences8) · ostf.preferences/8

[Course ensembles · 弦楽器の合奏 · Conjuntos de cuerda · 弦乐合奏](voices.md#ostfpreferences9) · ostf.preferences/9
