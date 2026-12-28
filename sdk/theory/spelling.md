# Scale spelling and saved assignments · Theory 0.25.0-rc.1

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

## Degree names and grips · 度数と運指 · Grados y digitaciones · 级数与指法

A DAW can spell added tones and harmonize a scale. A guitar view can check required tones and rank nearby shapes. Search may stop early.
DAWで追加音の度数とスケール上の和音を表示できます。ギターでは必須音を確認し、近い運指を順位付けできます。探索上限に達した場合は全候補を調べていません。
Un DAW puede nombrar las tensiones y armonizar una escala. La guitarra admite validar notas y ordenar digitaciones cercanas. La búsqueda tiene límite.
宿主可标注扩展音并为音阶配和弦。吉他视图可检查必需音并对邻近指法排序。搜索次数有限。
Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

### ostf.preferences/6

Run `node preferences.mjs` with this JSON on stdin. Versions 1–5 do not accept the two new sections. Invalid fields or sizes return an error and exit 1. Both sections are optional. Supply members.quality for special spellings and members.extended for compound intervals. Added tones use tension names.

```json
{"version":"ostf.preferences/6","chord":{"label":"C7"},"members":{"added":[6],"bass":4},"harmonization":{"tonic":"F","intervals":[0,2,4,5,7,9,11],"size":4}}
```

Measured output · 実測結果 · Resultado medido · 实测结果

```
C7 + 6 semitones → result.members.labels
 1    3    5    b7    #11
F major → result.harmonization[].label
 I      II    III   IV      V    VI    VII
 Fmaj7  Gm7   Am7   Bbmaj7  C7   Dm7   Em7b5
```

### JavaScript

- `chordDegreeLabel(interval,quality="",{extended=false,tension=false}={}) → string` distinguishes altered tones, suspensions and sixths. `scaleDegreeLabel(interval,intervals,{diatonic=false,overrides={}}={}) → string|null` returns null outside the scale. Overrides map intervals to matching degree names.
- `chordMembers(root,intervals,{added=[],required=intervals,rootless=false,bass=null}={}) → {tones,required,pcs}` merges relative semitones. Rootless removes the mandatory root. Absolute pitch classes include the optional bass.
- `harmonizeScale(intervals,size=3) → Array<{indices,offsets,intervals,quality,suffix}>` stacks thirds on seven increasing steps from 0, size 3 or 4. Empty suffix means major, null means unrecognized.
- `inspectGrip(frets,tuning,root,tones,{required=tones,bass=null,minimum=1,layout=planFingering}={}) → {present,bass,coverage,layout}|null` accepts relative classes 0–11 and absolute root and bass classes. An extra bass is allowed only once at the lowest pitch. Use MIDI tuning in physical string order and null for mute. A layout callback returns fingers and stretch or null.
- `compareGrips(a,b,tuning) → {sharedFrets,sharedPitches}` compares identical string positions and MIDI pitches independently.
- `gripVariants(source,tuning,root,tones,options) → {items,visited,truncated}` extends inspection options with reach=1, maxFret=24, exclude=[], limit=100000 (1–10000000), keep=8 (1–512) and required score. Rank by descending finite score using coverage, moves, added, omitted, skipped and count. Check truncated before treating the result as exhaustive within the window.
- `compactGrip(frets,tuning,pcs,{minimum=3,layout=planFingering,score}) → {frets,score}|null` maximizes score({span,count,start,end}) over contiguous windows containing every absolute class. Invalid bounds, inconsistent required tones and nonfinite scores throw RangeError. No matching grip yields null or empty items.

```js
import {chordMembers} from "./scales.mjs";
import {gripVariants} from "./voices.mjs";
const {tones}=chordMembers(0,[0,4,7]);
const result=gripVariants([null,3,2,0,1,0],[40,45,50,55,59,64],0,tones,
  {score:({count,moves})=>count-moves});
if (!result.items.length) throw Error("missing grip");
```

[Degree checks](check_spelling.mjs) · [Grip checks](check_voices.mjs)

## Chord catalog and sounding notes · コード一覧と実音 · Catálogo y notas · 和弦目录与实际音高

A DAW can distinguish scale membership from stacked thirds. A guitar tutor can identify missing and extra tones even when a shape is incomplete.
DAWではスケール内の全候補と三度堆積の候補を区別できます。ギターの運指から不足音と追加音を確認できます。
Un DAW distingue acordes de la escala y acordes por terceras. Una aplicación de guitarra detecta notas ausentes y adicionales.
宿主可区分音阶内和弦与三度叠置和弦。吉他工具可检测缺失音与额外音。
Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

### ostf.preferences/7

Send one JSON object on stdin to `node preferences.mjs`. The optional catalog is independent of chord. played uses chord and includes members.added if supplied. Earlier versions reject both new fields. Invalid parameters or unknown fields return an error and exit 1.

```json
{"version":"ostf.preferences/7","chord":{"label":"C7"},"catalog":{"pcs":[0,2,4,5,7,9,11],"patterns":[{"quality":"M","intervals":[0,4,7]},{"quality":"sus","intervals":[0,5,7]}],"filter":"stacked"},"played":{"frets":[null,3,2,0,1,0],"tuning":[40,45,50,55,59,64]}}
```

Measured result · 実測結果 · Resultado medido · 实测结果

```
C major → result.catalog[].root → 0 (C), 5 (F), 7 (G)
C7       C    E    G    Bb
played   C    E    G    —   → result.played.missing = [10]
```

- `chordCatalog(pcs,patterns,{filter="all",order="root"}={}) → Array<{root,quality,degree,pcs,outside}>` in scales.mjs. Supply 1–12 distinct absolute classes (0–11) in scale order and up to 256 patterns with unique quality labels (1–128 UTF-16 units) and 1–32 integer semitone intervals. The filter accepts all, inside (every pitch in scale), outside (at least one outside), or stacked (exact triads and sevenths by alternating scale steps). Order by root, quality in input order or degree then size. Degrees start at 1 or are null outside the scale.
- `describeGrip(frets,tuning,root=0,tones=[]) → {notes,bass,present,missing,extra}` in voices.mjs. Use 1–12 MIDI open pitches and matching nonnegative frets or null for mute. MIDI notes remain in string order. Bass is the lowest pitch class or null for silence. Up to 32 integer offsets are reduced modulo 12. Present, missing and extra are distinct relative classes. Both APIs throw RangeError for invalid bounds.

```js
import {chordCatalog} from "./scales.mjs";
import {describeGrip} from "./voices.mjs";
const rows=chordCatalog([0,2,4,5,7,9,11],[{quality:"M",intervals:[0,4,7]}],{filter:"stacked"});
const report=describeGrip([null,3,2,0,1,0],[40,45,50,55,59,64],0,[0,4,7,10]);
if (rows.map(x=>x.root).join()!=="0,5,7"||report.missing.join()!=="10") throw Error("unexpected result");
```

[Catalog and JSON tests](check_spelling.mjs) · [Grip tests](check_voices.mjs)

[Movable grips · 運指の移調 · Digitaciones móviles · 指法移调](voices.md#ostfpreferences8) · ostf.preferences/8

[Course ensembles · 弦楽器の合奏 · Conjuntos de cuerda · 弦乐合奏](voices.md#ostfpreferences9) · ostf.preferences/9
