# Piano staff selection · ピアノ譜の譜表移動

[English](#staff) · [日本語](#staff.ja) · [Español](#staff.es) · [简体中文](#staff.zh)

<a id="staff"></a>
## Move selected notes

Use playback IDs or written event IDs from the reviewed score. Selecting a grace note or any tied segment moves the entire principal note with all its graces. Send one or more notes to the upper or lower staff, or return each to its own voice's default staff with `home`. Every tied segment follows its note. Other crossings remain in place. Review the candidate before adoption and retain the input bytes for undo.

<a id="staff.ja"></a>
## 選択音を別の譜表に移す

確認したスコアの再生用音符 ID または記譜イベント ID を指定します。前打音・後打音やタイの途中を選ぶと、主音とそれに付く装飾音をまとめて移せます。移動先は上段（upper）、下段（lower）、各声部の元の譜表（home）です。タイで結んだ音符は全区間が移動します。選択外の音符は現在の譜表に残ります。元に戻す操作には編集前のバイト列を保存し、候補を確認してから採用します。

<a id="staff.es"></a>
## Mover notas seleccionadas

Use identificadores de reproducción o de eventos escritos. Al seleccionar una nota de adorno o un segmento ligado, se mueve la nota principal con todos sus adornos. Elija el pentagrama superior, inferior o el de origen de cada voz con `home`. Se mueven todos los segmentos ligados de la nota. El resto conserva su pentagrama. Revise el resultado y guarde los bytes originales para deshacer.

<a id="staff.zh"></a>
## 将选中的音符移至另一谱表

使用已检查乐谱的播放音符 ID 或记谱事件 ID。选择倚音或延音线的任一段时，主音及其所有倚音将一起移动。选择上谱表、下谱表，或用 `home` 返回各声部的原谱表。延音线连接的所有片段一起移动。未选音符保留在当前谱表。采用前请检查结果，并保存原始字节以便撤销。

Machine-assisted translations · 翻訳支援あり · Traducción asistida · 机器辅助翻译

[Input / 入力](piano.ostf) · [Python](move_staff.py) · [TypeScript check](../../../tools/check_piano_staff.mjs)

~~~text
Source Tick 2880–3840        before             lower r7
upper / 上段                  r7 + r8            r8
lower / 下段                  resolve            resolve + r7
playback / 再生               r7 = 64            r7 = 64
~~~

Run in this directory with the Python SDK installed. The selection and revision must refer to the same snapshot.

~~~python
from hashlib import sha256
from pathlib import Path
from move_staff import move_staff

source = Path("piano.ostf").read_bytes()
revision = sha256(source).hexdigest()
candidate = move_staff(source, revision, ["r7"], "lower")
assert move_staff(candidate, sha256(candidate).hexdigest(), ["r7"], "home") == source

from ostf_sdk.core import stage_notation_grace_notes
decorated = stage_notation_grace_notes(source, [
    ("tail", "inner:c", "after", 61, "32nd", False)
]).copy_bytes()
revision = sha256(decorated).hexdigest()
moved = move_staff(decorated, revision, [], "home", event_ids=["grace:tail"])
assert moved == move_staff(decorated, revision, [], "home", event_ids=["event:inner:c:1"])
assert moved == move_staff(decorated, revision, ["inner:c"], "home")
~~~

`move_staff(source: bytes, expected_sha256: str, note_ids: list[str], target: str, *, event_ids: list[str] | None = None) -> bytes` is a reference helper. The CLI reads binary OSTF from stdin and writes only candidate bytes to stdout.

~~~text
python move_staff.py upper|lower|home [ID ...] [--event-id EVENT_ID]... --sha256 HEX
~~~

| Error / 診断 | Condition |
|---|---|
| INVALID_SOURCE / UNSUPPORTED_SOURCE | Over 1 MiB, malformed or not exactly reproducible by the piano writer |
| NOT_PIANO | Requires two staves and two tracks |
| STALE_SOURCE | Reviewed SHA-256 differs |
| INVALID_SELECTION / UNKNOWN_NOTE | Empty, repeated, over 1024 IDs total, invalid target or missing playback note |
| UNKNOWN_EVENT / NOT_NOTE | Unknown written event or rest. The entire selection is rejected. |

Distinct IDs resolving to one principal are applied once. Pass an empty playback list for event-only selection. Use complete IDs from the current score. The event ID of the after-grace in this example is `grace:tail`. It points at `event:inner:c:1`, the last segment of `inner:c`.

記譜イベントだけで選択する場合は再生用 ID の一覧を空にします。異なる ID が同じ主音を指す場合、移動は1回です。休符や不明な ID が混ざると選択全体を拒否します。

Edit errors produce JSON on stderr, exit 2 and no candidate. SDK diagnostics may also be returned. An unchanged destination is idempotent. Voice membership determines playback. With an explicit C major key, moving the first C sharp down makes the next upper C sharp require a sharp and the lower C natural require a natural. The plain fixture without an explicit key retains written pitches without adding accidental symbols.

ハ長調を明示した譜例で最初のド♯を下段に移すと、上段の次のド♯にはシャープ、下段の次のドにはナチュラルが付きます。調号を省略した譜例では、記譜音高を維持し、臨時記号を追加しません。

 This helper accepts exact SDK piano outputs, not arbitrary score documents or archive input.

Windows x64, CPython 3.12.14 and Node 24.19.0. SDK 1.1.27 and development source. The TypeScript check reopens each candidate, checks both hands, ties and timing, and packages and reopens one OSTFP. No DAW or renderer was tested.
