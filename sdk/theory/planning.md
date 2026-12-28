# Scale planning · Theory 0.21.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [Examples](#examples)

Machine-assisted guide · 機械支援 · Traducción asistida · 机器辅助编写

<a id="en"></a>

[Audio triad evidence](audio.md#en)

[Scale review and reference selection](choice.md#en)

[Scale rules and comparison pitches](selection.md#en)

[Chord resolution and voicing preferences](preferences.md#en)

[Technique constraints and allocation](technique.md#en)

[Ensemble voicing and scoring](ensemble.md#en)

[Voice allocation and fingering](voices.md#en)

[Written pitch and register](register.md#en)

[Voicings and similar scales](voicing.md#en)

[Pitch names and saved scales](spelling.md#en)

[Scale edits and chord contexts](ranges.md#en)
## Choose scales across a progression

A melody can stay in one pitch collection while the chord roots change. Compare a whole-song path with each chord's local ranking. Written key changes and gaps stop continuity rewards. Review protected, ambiguous and conflicting rows before editing. The host supplies genre preferences. For a selected range, fill only uncovered portions and recheck the source identity before staging the proposal.

<a id="ja"></a>

[音声からの三和音推定](audio.md#ja)

[スケールの確認と比較候補の選択](choice.md#ja)

[スケールの判定条件と比較試聴の音選び](selection.md#ja)

[コードの解釈と配置の採点](preferences.md#ja)

[奏法の制約と音の割り当て](technique.md#ja)

[合奏の配置と候補の採点](ensemble.md#ja)

[声部の割り当てと運指](voices.md#ja)

[記譜音と音域](register.md#ja)

[ボイシングと類似スケール](voicing.md#ja)

[音名と保存済みスケール](spelling.md#ja)

[スケールの範囲編集とコードの前後関係](ranges.md#ja)
## コード進行全体でスケールを選ぶ

例えば Dm7 → G7 → Cmaj7 では、D Dorian → G Mixolydian → C Ionian を選ぶと、主音が変わっても同じ7音を使えます。曲全体で選んだ候補は `choice`、前後の候補を固定して比較した順位は `ranked` に入ります。休符でコードが途切れるときや明記された転調では、前の区間と音を共有することへの加点を止めます。

既定の `fill` は保存済みの指定を保持します。部分的な重複、コード途中の転調、旋律との衝突は結果の `action` と `issues` を確認してください。演奏トラックに限り、明示的な指定でフレーズ向けの音階を許可できます。ジャンル別の好みはホストから渡します。選択範囲の空きだけを埋める場合は `proposeScales` を使い、元のスコアの識別情報を照合してから SDK で追加案を作成します。解析はプロジェクトを変更しません。

<a id="es"></a>

[Estimación de tríadas en audio](audio.md#es)

[Revisión y selección de escalas de referencia](choice.md#es)

[Reglas de escalas y alturas de comparación](selection.md#es)

[Interpretación de acordes y puntuación de voces](preferences.md#es)

[Restricciones técnicas y reparto](technique.md#es)

[Disposición y evaluación de conjuntos](ensemble.md#es)

[Distribución de voces y digitación](voices.md#es)

[Altura escrita y registro](register.md#es)

[Disposiciones y escalas similares](voicing.md#es)

[Notas y escalas guardadas](spelling.md#es)

[Edición de escalas y contexto armónico](ranges.md#es)
## Elegir escalas para una progresión

Compara la secuencia global con las opciones de cada acorde. Las pausas y los cambios de tonalidad escritos interrumpen la puntuación de continuidad. Revisa las asignaciones protegidas y los conflictos. El anfitrión aporta las preferencias de género. Para completar huecos, verifica la identidad del original antes de preparar las adiciones.

<a id="zh"></a>

[音频三和弦估计](audio.md#zh)

[音阶复核与参照选择](choice.md#zh)

[音阶规则与对比试听选音](selection.md#zh)

[和弦解析与声部评分](preferences.md#zh)

[演奏限制与分配](technique.md#zh)

[合奏声部与候选评分](ensemble.md#zh)

[声部分配与指法](voices.md#zh)

[记谱音与音域](register.md#zh)

[和弦排列与相似音阶](voicing.md#zh)

[音名与已存音阶](spelling.md#zh)

[音阶区间编辑与和弦上下文](ranges.md#zh)
## 为和弦进行选择音阶

比较整曲方案和每个和弦的局部候选。遇到和弦间的空白或已标明的转调时停止连续性加分。检查受保护的区间和冲突。曲风偏好由宿主提供。仅填补所选范围中的空白时，先核对源文件的标识，再准备添加方案。分析不会修改项目。

![Four source ranges · コードの4区間 · Cuatro intervalos · 四个区间](windows.svg)

<a id="examples"></a>
## Examples · 実行例 · Ejemplos · 示例

From this directory run `node --input-type=module` with the following input. Use a parsed, validated Core 6.0.0 Score in the host. The example supplies a minimal analysis view.

```js
import {planScales, inspectSelection} from "./plan.mjs";
const chords = ["Dm7","G7","Cmaj7"].map((label,i) =>
  ({id:"h"+i, label, start:i*480, duration:480}));
const score = {format:"OSTF", version:"6.0.0", ppq:480, tracks:[], timeline:{},
  song:{key:{state:"tonal", tonic:{step:"C",alter:0}, mode:"major"}},
  harmony:{chords,scales:[]}};
const rows = planScales(score, {strategy:"smooth", approach:"key"});
console.log(rows.map(r=>r.choice?.id)); // dorian, mixolydian, ionian
console.log(inspectSelection(rows,"h1","mixolydian").moves);
```

[check_plan.mjs](check_plan.mjs) exercises the ES modules and the single script. Run `node check_plan.mjs`. For an embedded engine, capture the UTF-8 stdout of `node embed.mjs` and evaluate it once. Call `globalThis.ostfTheory.planScales(score)`. The [generator](embed.mjs) needs Node only at build time. Keep computation off the audio thread.

<a id="api"></a>
## API

[plan.mjs](plan.mjs) accepts immutable input views. Core declarations and the earlier Python JSON Lines protocol stay unchanged.

- `planScales(score, options={}, style=null) → Row[]` returns time-ordered choices. A dynamic program compares common tones, semitone approaches and guide-tone resolutions. `strategy` is balanced (default), smooth or tension. `approach` is chord (default), key or performance. Use `target` harmony (default) or a pitched track ID. `mode` fill locks existing exact assignments by default. Replace mode (`replace`) unlocks them by default. Override using boolean `lockExisting`. Use `adherence` preferred or strict. Only an explicit `allowExpressive:true` with performance on a track can relax missing tones for phrase scales. Strict adherence, melody conflicts, explicit colors and song-mode omissions remain protected.
- The optional `styleWeights` table maps chord IDs to candidate IDs to finite bonuses in [−100,100]. Alternatively a trusted host callback `style(context, candidate, approach) → number` receives copies of the family, intervals, resolution flags, key or hypothesis, chord ID, candidate ID and pitch classes. Use one source of preferences. Defaults are neutral. No genre presets or executable code come from a Score. Preferences can affect ordering without authorizing edits.
- Each row carries `id`, half-open source ticks, `choice`, `ranked` with component scores, `saved`, `review`, `issues`, `action` and `proposal`. Only apply and replace produce a proposal. Preserved, overlap, referenced, caution and unsupported rows require no automatic write. A fixed saved collection can be the choice without appearing in the ranking. Unknown labels leave a gap. Invalid structural input, duplicate IDs, overlapping chords, unsupported options, missing targets or excessive work raise errors. At most 4096 chords, two million melody intersections and eight million placement comparisons.
- `selectAssignments(score,catalog,options={},style=null) → Assignment[]` selects the highest ranked supported interval array for each chord in original Score order. Catalogues hold 1–1024 ascending pitch-class offset arrays starting at zero. Results carry the source chord index, root class and zero-based mode index. A missing match fails the whole selection. This is a host compatibility preview. Check conflicts and the separate plan before writing.
- `inspectSelection(rows,id,candidateId,pinned=null) → object` compares pitch classes with a saved or top-ranked reference or an explicit pinned set. Returns common, added and removed classes, adjacent chord and scale sets and up to eight guide or approach motions in semitones. Check adjacent before treating motion as contiguous.
- `proposeScales(context) → Scale[]` accepts the revision 1 harmony context (ppq, startTick, endTick, chords, scales). It uses the top local candidate from the supplied harmony only. It clips each placement, excludes every occupied interval and allocates IDs unique within the context. Empty array means no edit. The [stdin example](proposal.mjs) accepts one SDK-encoded context up to 65536 bytes. A proposal exceeding 65536 bytes fails. Only the host can confirm global IDs, freshness and applicability.
- [chart.mjs](chart.mjs) adds `analyzeHarmony(chords) → Row[]` for harmony-only input and optional `{includeContext,skipUnknown}` flags on `analyzeChart`. Both flags default to false. [scales.mjs](scales.mjs) exports `chordProfile(chord) → object` for the family, root, intervals, chord classes and essential and color offsets. Null entries in chartContext represent unknown chords.
- [check_proposal.py](check_proposal.py) demonstrates the complete Python SDK 1.1.28 add-only path. From the repository root with sdk/python/src on PYTHONPATH run `python sdk/theory/check_proposal.py`. It checks the first two intervals of the published example, reopens a draft, checks gap filling and rejects stale input. Track replacement, saving and undo remain host responsibilities. No new format binding or automatic adoption.
