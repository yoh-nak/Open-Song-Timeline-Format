# OSTF multi-rests 0.3.0-rc.1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [API](#api)

Machine-assisted guide / 機械支援 / Traducción asistida / 机器辅助

<a id="ja"></a>
## 日本語

0.3の[小節の展開と音符入力](#entry)では、編集する小節だけを長休符から外します。残りが2小節以上なら長休符を保ち、1小節なら通常の全小節休符を表示します。展開は単体で使えます。音符入力の参照例には公開Python SDK 1.1.27が必要です。入力音の開始を含み終了を含まないSource Tick範囲を指定します。展開と入力はまとめて取り消せます。

DAWのパート譜で複小節休符を提案します。Python 3.11以上でこのフォルダーを開き、下の例を実行します。読取APIはスコアを変更しません。先頭小節のSource Tickを明示し、候補の小節IDと原本のSHA-256を照合して表示してください。反復後の位置を渡さないでください。保存済みの区切りは保持します。

0.2の[編集API](#edit)では、表示する候補だけを選んで別のスコア候補を作れます。範囲を変えるには、元の小節ID列を remove に、新しい列を add に指定します。分割・結合も1回の操作として取り消せます。採用前に原本の一致を確認し、採用後は再読込してください。旧拡張は事前に明示的な移行が必要です。

図の数字は記譜順の添字です。弱起と下声部に音のある小節は除外し、拍子変更と反復の境界で区切ります。4区間をまとめても11小節、21個の休符、1音が残ります。音の位置は原本で10080、反復後で16800です。

公開仕様OSTF 6.0.0で個々の休符、拍子、反復、演奏順を保存できます。複小節休符の表示には開発版D6-113を使います。公開仕様向けに表示を外すと範囲ごとに警告します。MusicXML 4.0では範囲を往復できますが、記号の描き分けは失われます。往復例では元スコアのIDと演奏計画を保持します。別の楽曲や小節の対応が未確認のデータは比較しないでください。

<a id="en"></a>
## English

The 0.3 [bar reveal and note entry](#entry) operation exposes only selected measures. Remaining runs of at least two bars stay grouped. A single bar shows its full rest. Reveal works independently. The optional note-entry example uses the published Python SDK 1.1.27 and a half-open Source Tick interval. Undo restores the entire original in one step.

Run the examples in this folder with Python 3.11 or later. Supply the first written measure’s Source Tick. Match the source digest and measure IDs before displaying suggestions in a part. Saved boundaries stay intact. Inspection makes no edits.

The 0.2 [editing API](#edit) stages selected groups as a separate score. For a resize, remove the complete old sequence of IDs and add the new one. A split or merge is one undo step. Check source identity before adoption and inspect again afterwards. Explicitly migrate legacy extensions first.

The figure uses written indices. The pickup and lower-voice note interrupt silence. A meter change and repeat edges split runs. The score retains 11 measures, 21 rests and one attack at source tick 10080, performed at 16800.

Published OSTF 6.0.0 carries the individual rests, meter, repeats and play order. Grouped display requires development amendment D6-113. Flattening reports each lost range. MusicXML 4.0 preserves the tested groups but the symbol choice is lost on return. The example retains IDs and the performance plan in the original score. Compare only host-aligned copies of the same music.

<a id="es"></a>
## Español

La [apertura e inserción de notas](#entry) de 0.3 separa los compases elegidos. Conserva grupos de dos o más y deja el silencio normal en un compás aislado. La apertura es independiente. El ejemplo de inserción requiere el SDK de Python 1.1.27 y usa ticks de origen con fin excluido. Una sola acción deshace ambos cambios.

Use Python 3.11 o posterior en esta carpeta. Indique el tick de origen del primer compás escrito. Compruebe el resumen SHA-256 y los identificadores antes de mostrar las propuestas. La lectura conserva los grupos existentes y no modifica la partitura.

La [API de edición](#edit) 0.2 prepara una copia con los grupos elegidos. Para cambiar el intervalo, quite la secuencia de identificadores anterior y añada la nueva. La división o unión se deshace en un solo paso. Compruebe el original antes de aceptar y vuelva a leer el resultado. Migre primero la extensión antigua de forma explícita.

La figura usa índices escritos. Se excluyen la anacrusa y el compás con una nota en la voz inferior. El cambio de compás y las repeticiones separan grupos. Se mantienen 11 compases, 21 silencios y un ataque en el tick 10080 del original, 16800 al reproducir.

OSTF 6.0.0 conserva los silencios, el compás, la repetición y el orden de ejecución. La agrupación requiere D6-113 en desarrollo. Se avisa por cada grupo perdido. MusicXML 4.0 conserva los grupos probados, pero se pierde la selección de símbolos. El ejemplo mantiene los identificadores y el plan en el original. Compare solo copias alineadas.

<a id="zh"></a>
## 简体中文

0.3 的[展开小节和输入音符](#entry)只展开所选小节。剩余连续两个以上小节仍然分组，单独小节显示整小节休止符。展开功能可独立使用。可选的输入示例需要 Python SDK 1.1.27，源 Tick 范围包含起点、不包含终点。一次撤销可恢复原文件。

在本目录用 Python 3.11 或更高版本运行示例。传入首个书写小节的源 Tick。显示建议前核对原文件的 SHA-256 和小节 ID。读取保留已有分组，不修改乐谱。

0.2 的[编辑接口](#edit)将所选分组写入候选副本。调整范围时，在 remove 中指定原来的完整小节 ID 序列，在 add 中指定新序列。拆分或合并可以一次撤销。采用前核对原文件，采用后重新读取。请先显式迁移旧扩展。

图中使用书写顺序索引。排除弱起和低声部有音符的小节，按拍号变化和反复边界分组。保留 11 个小节、21 个休止符和一个音符。源位置为 10080，反复展开后为 16800。

公开的 OSTF 6.0.0 保存单独休止符、拍号、反复和演奏顺序。分组显示需要开发版 D6-113。每个丢失的分组都会得到诊断。MusicXML 4.0 能保留测试中的范围，但返回时会丢失符号样式。示例在原文件中保留 ID 与演奏计划。只比较已对齐的同一作品。

~~~text
PPQ 480   pickup   |: 4/4      3/4      :| 3/4
index        0     |  1   2  | 3   4    | 5   6  | 7  | 8   9  10 |
upper        r     |  r   r  | r   r    | r   r  | r  | r   r   r |
lower        r     |  r   r  | r   r    | r   r  | C3 | r   r   r |
display      r     | [  2  ] | [ 2 ]    | [ 2 ]  |    | [   3   ] |
Source Tick  0       480       4320       7200    10080 11520      15840
~~~

<a id="api"></a>
## API

[OSTF 6.0.0](acceptance.ostf) · [D6-113](preview.ostf) · [MusicXML 4.0](acceptance.musicxml) · [Probe](check.py) · [Source](multi_rests.py)

~~~sh
python multi_rests.py --origin-tick 0 < acceptance.ostf
python multi_rests.py --origin-tick 0 --target ostf-6.0.0 < preview.ostf
python check.py
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests, compare_display, compare_musicxml

base = Path("acceptance.ostf").read_bytes()
saved = Path("preview.ostf").read_bytes()
xml = Path("acceptance.musicxml").read_bytes()
report = inspect_rests(base, origin_tick=0)
assert [len(c["measureIds"]) for c in report["candidates"]] == [2, 2, 2, 3]
assert len(compare_display(saved, base, origin_tick=0)) == 4
assert compare_musicxml(saved, xml, origin_tick=0, direction="to-xml") == []
~~~

- `inspect_rests(source: bytes, *, origin_tick: int, target: str = "d6-113") -> dict` returns protocol `ostf.multi-rests/0.1`. The other target is `ostf-6.0.0`. It predicts loss of saved groups when exporting individual rests. Candidates are unsaved display options for both targets.
- `compare_display(before: bytes, after: bytes, *, origin_tick: int) -> list[dict]` finds saved ranges missing after reopening, including changed endpoints. Use the same part, PPQ and stable IDs.
- `compare_musicxml(score: bytes, xml: bytes, *, origin_tick: int, direction: str) -> list[dict]` checks ranges in one aligned MusicXML 4.0 score-partwise part with one XML measure per written measure. Use `to-xml` after export or `from-xml` after import. Uncompressed UTF-8 only, no DTD or staff-specific measure styles. The host must establish correspondence. Equal counts alone do not prove it.
- All regions use ordered `measureIds` and half-open Source Ticks `[startTick,endTickExclusive)`. The report separates `saved` and `candidates`. Each row in `measures` includes `blocked` (excluded), `cutBefore` (can start here), and `voices` keyed by voice ID. For example, `VOICE_MISMATCH` can identify a lower voice with `NOT_REST`, while `METER_CHANGE` splits a run. A lone eligible bar reports `TOO_SHORT`.
- `OSTF.MULTI_MEASURE_REST_DISPLAY_LOSS` reports each missing group. `MUSICXML.MULTIPLE_REST_SYMBOL_STYLE_LOSS` reports [use-symbols=yes](https://www.w3.org/2021/06/musicxml40/musicxml-reference/elements/multiple-rest/) on import even if the range survives. Typography, page layout and unrelated XML fields are outside this check.
- Scope is one contiguous part in a standalone OSTF 6.0.0 score with Notation 1.0.0, explicit voices, integral measure ticks and a matching Core meter map. Use already validated scores. One full visible measure rest per voice is required. The former SDK extension 1.0.0 is readable. Mixed or inconsistent groups are rejected. The reader does not infer silence from audio, rewrite projects, render notation or validate all OSTF semantics.
- Inputs are limited to 8 MiB each and 65536 voice-measure pairs. Invalid or unsupported inputs raise ValueError. The CLI reads OSTF bytes on stdin and returns JSON on stdout, exit 2 for rejected scores. Python standard library only. Windows build 22621 with Python 3.12.14 was tested. No DAW host test.

The fixture probe checks MusicXML notes, rests, voice timing, meter, repeat traversal and display ranges before reapplying only the display to the retained original. It is a reference example for this fixture. SDK 1.1.27 can read D6-113 even though its display semantics are not guaranteed by published OSTF 6.0.0. The independent unit has its own version.

<a id="edit"></a>
## Editing · 0.2.0-rc.1

[Python and CLI](edit_rests.py) · [Acceptance host](check_edits.py) · [Features](FEATURES.tsv)

~~~text
Index           1   2      3   4     5   6    7     8   9  10
Select          [ 2 ]      r   r     r   r    C3    [   3   ]
Resize          [ 2 ]      r   r     r   r    C3    r   [ 2 ]
Undo            [ 2 ]      r   r     r   r    C3    [   3   ]
Source Tick                                         11520 12960 → 15840
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests
from edit_rests import stage_rests

source = Path("acceptance.ostf").read_bytes()
report = inspect_rests(source, origin_tick=0)
first, _, _, last = [row["measureIds"] for row in report["candidates"]]
selected = stage_rests(source, report, add=[first, last])
current = selected.redo(source)
updated = inspect_rests(current, origin_tick=0)
resize = stage_rests(current, updated, remove=[last], add=[last[1:]])
assert resize.undo(resize.after) == current
assert selected.undo(current) == source
~~~

~~~text
stage_rests(source: bytes, report: dict, *, remove=(), add=()) -> RestEdit
RestEdit.before: bytes     RestEdit.after: bytes
RestEdit.undo(current: bytes) -> bytes
RestEdit.redo(current: bytes) -> bytes
~~~

Pass the complete unmodified D6-113 inspection report. Each item in remove or add is an ordered list of consecutive measure IDs. Remove an exact saved group, then add any valid disjoint ranges of at least two measures. Omit add to clear just the selected groups. All checks complete before a candidate is returned. Reopen after adoption. Each history item retains both byte snapshots in memory. The host compares the current bytes and swaps the candidate in its own transaction.

~~~sh
python edit_rests.py request.json < acceptance.ostf > candidate.ostf
python check_edits.py
~~~

A manual edit request has keys report (required), remove and add (optional), using the same arrays as Python. For reveal, pass only report and reveal. The CLI writes candidate bytes to stdout. Use a new path and adopt only on exit 0. Rejected edits return exit 2 and a JSON error on stderr. Maximum request size is 32 MiB. The source and candidate each have an 8 MiB limit.

Python raises ValueError. STALE_SOURCE, STALE_REPORT, STALE_UNDO and STALE_REDO require a fresh review. PREVIEW_REQUIRED rejects public-only export requests. MIGRATE_LEGACY_FIRST prevents implicit migration. NOT_SAVED, NONCONTIGUOUS, TOO_SHORT, OVERLAP and the reader's boundary and voice codes identify invalid selections. PROTECTED_SPAN, REFERENCED_SPAN and ID_COLLISION conservatively refuse data loss or ambiguous references. Generated IDs use the zero-based first written index for SDK compatibility. Changing the first measure replaces the span. Rebind selections by measure ID after reviewing the result.

Only the standalone notation spans array is edited. Separators may change within the array. Untouched span tokens and all existing fields outside it keep their original encoding. No project rebinding, general MusicXML editor, DAW rendering, audio edits or automatic adoption. Use a validated score without external span dependencies.

### Changes and evidence

0.2.0-rc.1 adds opt-in D6-113 editing and snapshot history to the unchanged 0.1 reader. No SDK installation or native ABI is required. The programs import only Python standard-library modules and local files. Windows x64 build 22621, Python 3.12.14 CLI and Python host only. A separate comparison against the published Python SDK 1.1.27 reproduced four canonical edits byte for byte. This does not establish general SDK compatibility. Other systems and DAWs remain untested.

<a id="entry"></a>
## Reveal bars and enter a note · 0.3.0-rc.1

[Standalone editor](edit_rests.py) · [Optional Python host](note_entry.py) · [Host test](check_note_entry.py)

~~~text
stage_reveal(source: bytes, report: dict, measure_ids: list[str]) -> RestEdit
stage_note_entry(source: bytes, report: dict, *, voice_id: str, note_id: str,
                 pitch: int, start_tick: int, end_tick_exclusive: int) -> RestEdit
~~~

~~~python
from pathlib import Path
from multi_rests import inspect_rests
from edit_rests import stage_reveal

src = Path("preview.ostf").read_bytes()
report = inspect_rests(src, origin_tick=0)
selection = ["bar:2", "bar:8"]
edit = stage_reveal(src, report, selection)
remaining = inspect_rests(edit.after, origin_tick=0)["saved"]
assert [g["measureIds"] for g in remaining] == [
    ["bar:3", "bar:4"], ["bar:5", "bar:6"], ["bar:9", "bar:10"]]
assert edit.undo(edit.after) == src
~~~

The edit CLI also accepts a JSON object with the original report and a reveal array of IDs. Each ID must be unique and inside a saved group. Multiple groups may be selected together. INVALID_SELECTION, UNKNOWN_MEASURE, DUPLICATE_SELECTION or NOT_SAVED abort the entire request. Combining reveal with add or remove is INVALID_REQUEST. The 0.1 report and 0.2 manual edit requests are unchanged.

### Optional note-entry host

Install [ostf_sdk_development-1.1.27-py3-none-any.whl](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/download/sdk-v1.1.27/ostf_sdk_development-1.1.27-py3-none-any.whl) in a separate Python environment for this example only. Run `python check_note_entry.py` from this directory. The independent inspection and reveal tests require no SDK.

~~~py
from pathlib import Path
from multi_rests import inspect_rests
from note_entry import stage_note_entry

src = Path("preview.ostf").read_bytes()
edit = stage_note_entry(src, inspect_rests(src, origin_tick=0),
                        voice_id="lower-voice", note_id="inserted",
                        pitch=55, start_tick=12960, end_tick_exclusive=13440)
assert edit.undo(edit.after) == src
~~~

~~~text
Piano example in check_note_entry.py · PPQ 480 · 4/4
index            1    2    3   |  4    |  5    |  6    7
before           [                7                    ]
[9120, 9600)     [    3    ]   |   G3  | [     3       ]
[9120,10080)     [    3    ]   |   G3 ─── G3   | [  2  ]
~~~

The example uses public SDK 1.1.27 preview operations read_notation_multi_measure_rests, stage_notation_melody and stage_piano_score. Supply an exact SDK melody or piano score with Source Tick origin 0, a saved D6-113 group, an existing written voice ID, a unique Core note ID and an integer sounding MIDI pitch from 0 to 127. Both endpoints must follow the SDK grid. One note may span several bars inside one group. Repeat visits do not create extra Core notes. Keep the original until the final proposal is accepted. No partially opened score is returned on failure.

ValueError codes include UNSUPPORTED_SDK, UNSUPPORTED_ORIGIN, INVALID_TICKS, INVALID_PITCH, INVALID_NOTE_ID, DUPLICATE_NOTE_ID, UNKNOWN_VOICE and OUTSIDE_GROUP. GROUP_MISMATCH, PLAYBACK_MISMATCH, MISSING_WRITTEN_NOTE or UNRELATED_CHANGE reject unexpected rewrites. SDK validation errors, including unsupported inputs and off-grid positions, propagate as SdkError. The example is outside the SDK exports. No general-purpose note editor, DAW integration or additional MusicXML conversion is included.
