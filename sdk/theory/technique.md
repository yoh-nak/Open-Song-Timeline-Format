# Technique constraints and allocation · Theory 0.19.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Example](#example)

Machine-assisted text · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)

[Chord resolution and voicing preferences](preferences.md#en)
## Technique constraints and allocation

Check whether the requested voices fit before generating a voicing. Two performers can each play two strikes, but may have only two independent lines together. Review dropped notes before displaying a shortened part.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)

[コードの解釈と配置の採点](preferences.md#ja)
## 奏法の制約と音の割り当て

配置を作る前に、指定の声部数が演奏できるかを確認します。2人が各2音を鳴らせても、1人1声部なら独立声部は合計2つです。表示用に音を減らすときは、省いた音を確認します。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)

[Interpretación de acordes y puntuación de voces](preferences.md#es)
## Restricciones técnicas y reparto

Comprueba las voces antes de asignarlas. Dos músicos pueden tocar dos notas cada uno y aun así llevar solo dos líneas independientes. Revisa las notas omitidas.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)

[和弦解析与声部评分](preferences.md#zh)
## 演奏限制与分配

先检查声部数量。两人各演奏两个音时，若每人只负责一个声部，则共两个独立声部。显示前请检查省略的音。

<a id="api"></a>
## API

Import [voices.mjs](voices.mjs) or regenerate the [embedded script](embed.mjs). Additive JavaScript operations for control threads. Existing callers need no changes. No format or CLI change. Keep callbacks in trusted host code. See [tests](check_technique.mjs).

Use dense arrays of up to 128 parts with up to 128 integer MIDI keys (0–127) each. Indices start at zero. Integer options outside their limits and invalid modes raise RangeError. Malformed objects can raise TypeError. Physical limits and timing come from the caller.

- `techniqueCapacity(players,slots,{ceiling=16384,independent=false,target=0}={}) → {notes,lines,reason}` checks a requested voice count before search. Players and slots per player are 1–128. Ceiling and target are 0–16384. With independent enabled, at most one line per player counts. Exceeding notes takes priority over lines. Otherwise reason is null.
- `inspectTechnique(parts,options={}) → {ok,reason,index,total,lines}` verifies a completed assignment. Check maxNotes (default 16384), hand (any, left, right or both) across the leading pairs of parts (default 0 pairs, required for a specific hand), then capacity (0–128) and span (0–127 semitones) across the first count parts (default all, limits default to maxima). Finally compare target with occupied parts among the first count parts when independent, otherwise with total keys including unisons. Same target and independent defaults as above. Reasons are notes, hand, capacity, span, lines or null. Index identifies the part or first part of a pair, otherwise −1. Silence may pass. Use checkParts to require sound.
- `routeParts(parts,routes,{size=routes.length,truncate=false}={}) → {parts,dropped}` creates display lanes. Each route concatenates sources (up to 128 indices), optionally sorts and deduplicates with merge=true, then applies capacity (0–128, default 128). Overflow returns null parts unless truncate is enabled. Dropped records contain index and excess notes after merging. Unrouted inputs and merged duplicates are excluded from this report.
- `allocateHands(parts,pairs,hand,range,options={}) → parts | null` moves each leading pair to left or right using [compactVoicing](voices.md#api). Specify at least one complete pair and an indexed pitch range. Unused pairs stay unchanged. An impossible or empty grip rejects the assignment.
- `allocateStrikes(notes,players,capacity,{size=players,alternate=true}={}) → parts | null` distributes ascending unique keys among 1–128 players in rotation or fills consecutive parts when alternate is false. Capacity is 1–128 per player. Overflow rejects the allocation. For both routing and strikes, size is 1–128, at least the route or player count. Extra parts are silent.
- `selectVoicing(attempts,accept) → {index,parts} | null` tries up to 128 synchronous generators in priority order. Each returns parts or null to skip. The first passing accept(parts,index) is returned by reference, preserving metadata. No match yields null. Callback errors propagate.

<a id="example"></a>
## Example · 実行例 · Ejemplo · 示例

```js
import {allocateStrikes,inspectTechnique} from "./voices.mjs";
const parts=allocateStrikes([60,64,67,72],2,2);
console.log(parts); // [[60,67],[64,72]]
console.log(inspectTechnique(parts,{independent:true,target:3}).reason); // lines
```

```text
MIDI      60    64    67    72
A          x           x
B                x           x
```
