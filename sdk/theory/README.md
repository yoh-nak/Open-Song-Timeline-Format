# OSTF Theory 0.25.0-rc.1

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [API](#api) · [JSON Schema](request.schema.json)

Machine-assisted guide · 機械支援によるガイド · Guía con asistencia automática · 机器辅助编写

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

[Interactive scale review](review.md#en)


[Plan scales across a song](planning.md#en)

[Chord review, functions and 24 scales](analysis.md#en) · C++17 / JavaScript
## Chords and scales

Send MIDI notes to identify an inversion. Use pitch classes for an unordered set with no known bass. For a project, compare saved notes with the written chords in separate calls. The chart below shows the first four windows of the published example. Both C major and A natural minor cover the whole chart. Coverage measures the share of input weight explained by a candidate. It cannot establish the key. Run the [example](#run) on a control thread and compare the project digest before displaying results.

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

[スケール候補の比較](review.md#ja)


[曲全体のスケール選択と空き区間への提案](planning.md#ja)

[コード候補・和声機能と24種類のスケール](analysis.md#ja) · C++17 / JavaScript
## コードとスケール

鍵盤の最低音から転回形も調べるときは `midi`、オクターブや低音の情報がない構成音には `classes` を使います。例えばミ・ソ・ドの MIDI 入力は C/E、ド・ミ・ソ・ラの構成音集合には C6 と Am7 が候補になります。

プロジェクトでは `notes` が保存したノートの発音区間、`chart` が記載コードのラベルを使います。別々に呼ぶと旋律と伴奏の違いを確認できます。下図は公開例のコード進行の最初の4区間です。全体では C major と A natural minor のどちらにも全音が含まれます。適合率は候補に含まれる音の重みの割合です。調の確定には前後関係も必要です。

[実行例](#run)のように DAW の制御スレッドから呼び出し、結果の SHA-256 が現在の入力と一致することを確認してください。LLM にはホストが選んだファイルだけを渡し、[入力定義](request.schema.json)で要求を検査します。無音では候補が空になり、音が3種類未満の区間ではコードを返しません。対象外のラベルや不正な範囲はエラーです。解析でスコアを書き換えることはありません。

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

[Comparar escalas](review.md#es)


[Planificar escalas para una canción](planning.md#es)

[Acordes, funciones y 24 escalas](analysis.md#es) · C++17 / JavaScript
## Acordes y escalas

Usa MIDI para identificar inversiones o clases de altura cuando se desconoce el bajo. Compara las notas guardadas y las etiquetas de acordes en consultas separadas. La figura muestra las cuatro primeras ventanas del ejemplo. Do mayor y la menor natural cubren toda la progresión. La cobertura mide la proporción del peso explicado por cada candidato y no determina la tonalidad. Ejecuta el [ejemplo](#run) en el hilo de control y comprueba el resumen del proyecto.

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

[比较音阶候选](review.md#zh)


[整曲音阶选择与空白区间提案](planning.md#zh)

[和弦候选、和声功能与24种音阶](analysis.md#zh) · C++17 / JavaScript
## 和弦与音阶

用 MIDI 最低音识别转位，低音未知时使用音级集合。分别查询已保存的音符和和弦标签即可比较两者。下图显示示例的前四个区间。C 大调和 A 自然小调都包含整个和弦进行中的所有音。覆盖率表示候选包含的输入权重比例，无法单独确定调性。在控制线程运行[示例](#run)，显示结果前请核对项目摘要。

![Chart windows in ticks · コード区間 · Intervalos de acordes · 和弦区间](windows.svg)

<a id="run"></a>
## Run · 実行 · Ejecutar · 运行

Python 3.11+ · Windows x64 evidence with Python 3.12.16 and Node 24.19.0. For pitch sets use this directory alone. Project calls require Python SDK 1.1.28 on PYTHONPATH. From the repository root in PowerShell, with Python on PATH, run

```powershell
$env:PYTHONPATH = 'sdk/python/src;sdk/theory'
python sdk/theory/test_theory.py
node sdk/theory/host.mjs python examples/6.0/a-path-into-the-chorus.ostfp chart
node sdk/theory/host.mjs python examples/6.0/a-path-into-the-chorus.ostfp notes
```

```python
from ostf_theory import analyze, VERSION
print(analyze(dict(version=VERSION, op="midi", values=[64, 67, 72]))["chords"][0]["label"])  # C/E
print([c["label"] for c in analyze(dict(version=VERSION, op="classes",
       values=[0, 4, 7, 9], limit=2))["chords"]])  # C6, Am7
```

<a id="api"></a>
## API · ostf.theory/1

[ostf_theory.analyze(request: dict, *, project: bytes | None = None) → dict](ostf_theory.py) · Independent read-only source unit. No change to Core, SDK exports or saved data. No migration. Use the [worker](worker.py) from another language with `python worker.py [--project FILE]`. Each UTF-8 JSON line (64 KiB maximum) yields one line containing `result` or `error` with code and message. Keep one call in flight. Restart to bind another snapshot. The host owns file selection. A model may supply only [request fields](request.schema.json). Example input lines follow.

```jsonl
{"version":"ostf.theory/1","op":"capabilities"}
{"version":"ostf.theory/1","op":"classes","values":[0,4,7,9],"limit":2}
{"version":"ostf.theory/1","op":"midi","values":[64,67,72]}
{"version":"ostf.theory/1","op":"project","evidence":"notes","startTick":0,"endTick":3840,"trackId":"lite.melody"}
{"version":"ostf.theory/1","op":"project","evidence":"chart","windowTicks":3840}
```

| Operation | Input and outcome |
|---|---|
| capabilities | Operations, bound snapshot flag and ordered chord suffix and scale lists. Project access still requires the SDK and a supported snapshot. |
| classes / midi | 1–128 integers, 0–11 (C=0) or 0–127 respectively. Repeated classes count once. Only MIDI provides a bass. |
| project | Core 6.0.0 .ostf or active Score in supported .ostfp. Source ticks [startTick, endTick), default 0 to timeline.duration. Supply endTick if absent. windowTicks defaults to PPQ. Last window clips to endTick. Returns input sha256, ppq, evidence, trackId, windows, aggregate weights and scales. |

- `notes` (default) uses read_core_note_window with optional trackId. Includes sustained notes, enabled gates with positive probability at full weight. Excludes drum tracks, fixed triggers and slots. Clip Choices are unsupported. No playback expansion, expression, audio or probabilistic simulation.
- `chart` uses read_draft_scale_context globally. Parse only intersecting harmony.chords labels, uppercase A–G, optional # or b, exact suffix and optional slash bass. Each chord tone contributes its gate once. The lowest designated bass class wins for overlapping labels. Unsupported labels fail. Structured intervals and authored scales are outside this mode.
- Each window or set returns 12 weights (overlapping note ticks or binary presence), bass class or null, chords and scales. Candidate fields are label, root, tones, outside and coverage (0–1). Flat spellings normalize accidentals. Silence yields empty lists. Chords need all template tones present and more than half the weight. Extra tones are reported. Slash notation requires a member bass.
- Sort by coverage, then chord bass agreement or local exact-chord root agreement for scales, then root weight, lower root number and vocabulary order. Aggregate scales omit the local preference. Equal coverage can reflect several modes. Use limit (default 5, range 1–132) per list. Results are suggestions only.
- Invalid requests, ranges and unsupported data raise ValueError including SDK errors. Missing SDK raises ImportError. Limits include 64 MiB input, 4096 archive members, 128 MiB expanded, 2 million SDK checks and 2 million note/window intersections. Use at most 4096 windows and 32768 for windows × limit. Split longer ranges. No live DAW, LLM, hardware or real-time guarantees.
- [Tests](test_theory.py) include all 12 transpositions, ambiguity, errors, worker recovery, saved gates, chart boundaries and standalone/package agreement. In the independent source directory run `python test_theory.py Theory` without SDK fixtures. Run the full suite from the repository root.

[Ensemble plans · 単音合奏 · Conjuntos · 单音乐器合奏](ensemble.md#api) · planEnsemble · ostf.preferences/4

[Playable voicings · 演奏可能な配置 · Disposiciones tocables · 可演奏的配置](voicing.md#api) · ostf.preferences/5

[Degree names and grips · 度数と運指 · Grados y digitaciones · 级数与指法](spelling.md#ostfpreferences6) · ostf.preferences/6

[Chord catalog · コード一覧 · Catálogo de acordes · 和弦目录](spelling.md#ostfpreferences7) · ostf.preferences/7

[Movable grips · 運指の移調 · Digitaciones móviles · 指法移调](voices.md#ostfpreferences8) · ostf.preferences/8

[Course ensembles · 弦楽器の合奏 · Conjuntos de cuerda · 弦乐合奏](voices.md#ostfpreferences9) · ostf.preferences/9
