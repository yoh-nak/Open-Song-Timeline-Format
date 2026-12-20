# OSTF multi-rests 0.1.0-rc.1

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [API](#api)

Machine-assisted guide / 機械支援 / Traducción asistida / 机器辅助

<a id="ja"></a>
## 日本語

DAWのパート譜で複小節休符を提案します。Python 3.11以上でこのフォルダーを開き、下の例を実行します。スコアは変更しません。先頭小節のSource Tickを明示し、候補の小節IDと原本のSHA-256を照合して表示してください。反復後の位置を渡さないでください。保存済みの区切りは保持します。

図の数字は記譜順の添字です。弱起と下声部に音のある小節は除外し、拍子変更と反復の境界で区切ります。4区間をまとめても11小節、21個の休符、1音が残ります。音の位置は原本で10080、反復後で16800です。

公開仕様OSTF 6.0.0で個々の休符、拍子、反復、演奏順を保存できます。複小節休符の表示には開発版D6-113を使います。公開仕様向けに表示を外すと範囲ごとに警告します。MusicXML 4.0では範囲を往復できますが、記号の描き分けは失われます。往復例では元スコアのIDと演奏計画を保持します。別の楽曲や小節の対応が未確認のデータは比較しないでください。

<a id="en"></a>
## English

Run the examples in this folder with Python 3.11 or later. Supply the first written measure’s Source Tick. Match the source digest and measure IDs before displaying suggestions in a part. Saved boundaries stay intact. No score edits are made.

The figure uses written indices. The pickup and lower-voice note interrupt silence. A meter change and repeat edges split runs. The score retains 11 measures, 21 rests and one attack at source tick 10080, performed at 16800.

Published OSTF 6.0.0 carries the individual rests, meter, repeats and play order. Grouped display requires development amendment D6-113. Flattening reports each lost range. MusicXML 4.0 preserves the tested groups but the symbol choice is lost on return. The example retains IDs and the performance plan in the original score. Compare only host-aligned copies of the same music.

<a id="es"></a>
## Español

Use Python 3.11 o posterior en esta carpeta. Indique el tick de origen del primer compás escrito. Compruebe el resumen SHA-256 y los identificadores antes de mostrar las propuestas. La lectura conserva los grupos existentes y no modifica la partitura.

La figura usa índices escritos. Se excluyen la anacrusa y el compás con una nota en la voz inferior. El cambio de compás y las repeticiones separan grupos. Se mantienen 11 compases, 21 silencios y un ataque en el tick 10080 del original, 16800 al reproducir.

OSTF 6.0.0 conserva los silencios, el compás, la repetición y el orden de ejecución. La agrupación requiere D6-113 en desarrollo. Se avisa por cada grupo perdido. MusicXML 4.0 conserva los grupos probados, pero se pierde la selección de símbolos. El ejemplo mantiene los identificadores y el plan en el original. Compare solo copias alineadas.

<a id="zh"></a>
## 简体中文

在本目录用 Python 3.11 或更高版本运行示例。传入首个书写小节的源 Tick。显示建议前核对原文件的 SHA-256 和小节 ID。读取保留已有分组，不修改乐谱。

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
