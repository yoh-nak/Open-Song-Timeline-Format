# Linked pitch preview · OSTF 5.2.0

[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[Two tracks · linked-pitch-52.ostf](linked-pitch-52.ostf) · [Python tests](../../../sdk/python/tests/test_authored_notation.py) · [Implementation](../../../sdk/python/src/ostf_sdk/_authored_notation.py)

<a id="en"></a>
## Change a linked pitch

Python source preview on develop, outside the public SDK 1.1.29 API. Change one natural pitch on a standard staff in 4/4 and C major. The clip start plus note start must match the absolute Source Tick. The target must be the sole pitched event on that staff in that measure. An authored musical object and a confirmed full realization must explicitly link one performed note to one written event. Only the pitch, step and octave tokens may change. Review the candidate before saving.

<a id="ja"></a>
## 既存スコアの音高を変更

開発版Pythonの内部試作です。公開SDK 1.1.29には含まれません。4/4拍子・調号なしの通常五線で、対象の小節にその五線の音符が1つだけある場合に、幹音から幹音へ変更します。クリップ開始位置と音符の相対開始位置の合計をSource Tickで指定します。演奏音と記譜音が明示的に一対一で結び付いている必要があります。候補では音高、音名、オクターブ以外のバイトを保持します。保存前に候補を確認してください。

<a id="es"></a>
## Cambiar la altura vinculada

Prototipo interno de Python en develop, fuera del SDK público 1.1.29. Admite notas naturales en 4/4 sin alteraciones de armadura. Debe haber una sola nota en ese pentagrama y compás, vinculada explícitamente a una nota de interpretación. El Source Tick suma el inicio del clip y el inicio relativo de la nota. Solo cambian la altura, el nombre de la nota y la octava. Revise el resultado antes de guardar.

<a id="zh"></a>
## 修改关联音高

开发版 Python 内部原型，未包含在公开 SDK 1.1.29 中。仅适用于 4/4 拍、无升降号的普通五线谱，目标小节在该谱表上只有一个音符，且与演奏音明确一对一关联。Source Tick 是片段起点与音符相对起点之和。只修改音高、音名及八度。保存前请检查候选结果。

~~~python
from hashlib import sha256
from pathlib import Path
from ostf_sdk._authored_notation import stage_authored_pitch

raw = Path("examples/sdk/notation-melody/linked-pitch-52.ostf").read_bytes()
candidate = stage_authored_pitch(raw, sha256(raw).hexdigest(),
                                 "track-main", "clip-main", "note-main", 0, 74)
changed = candidate.copy_bytes()
assert stage_authored_pitch(changed, sha256(changed).hexdigest(),
                            "track-main", "clip-main", "note-main", 0, 60).copy_bytes() == raw
~~~

| 960 PPQ | Before | Candidate |
|---|---|---|
| track-main / note-main | C4 · 60 | D5 · 74 |
| track-other / note-other | C4 · 60 | C4 · 60 |
| Source Tick | 0–3840 | 0–3840 |

- EN · No insertion, deletion, timing changes or tied targets. Transposition, grace, TAB and lyrics are excluded. No schema certification or DAW test.
- JA · 挿入・削除・移動・音価変更・タイ付き音符は対象外です。移調、装飾音、TAB、歌詞は扱いません。スキーマ全体と実機DAWは未検証です。
- ES · Sin inserción, borrado, cambios de tiempo, ligaduras, transposición, adornos, TAB ni letra. Sin validación completa del esquema ni pruebas en DAW.
- ZH · 不支持插入、删除、移动、时值修改、延音线、移调、装饰音、TAB 或歌词。未验证完整模式或实际 DAW。

Windows x64 · CPython 3.12.16 · 5 tests · inherited OSTF 5.2.0 `examples/score/20-linked-notation-midi.ostf` and a two-part test adaptation. Machine-assisted translations.

~~~powershell
$env:PYTHONPATH = (Resolve-Path sdk/python/src).Path
python -B -m unittest discover -s sdk/python/tests -p test_authored_notation.py -v
~~~
