# Piano staff selection · ピアノ譜の譜表移動

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/notation-melody/staff.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/notation-melody/staff.md) [![Español](../../../../../images/nav/lang-es.svg)](staff.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/notation-melody/staff.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/notation-melody/staff.md)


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

[Input / 入力](../../../../../../examples/sdk/notation-melody/piano.ostf) · [Python](../../../../../../examples/sdk/notation-melody/move_staff.py) · [TypeScript check](../../../../../../tools/check_piano_staff.mjs)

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

## Edit one beam boundary · 連桁を1か所だけ編集

`edit_beam(source: bytes, expected_sha256: str, event_id: str, action: str) -> bytes`

Select one written note. Split or rejoin the primary beam immediately before its onset. Any chord member selects the same boundary. Other cuts, staff choices and playback remain in place. Secondary beams and hooks follow the SDK grouping rules. The helper reconstructs cuts from visible primary membership, including adjacent isolated notes. It cannot distinguish an ungrouped score from one where all beams were broken.

記譜イベントを1つ選び、その音の直前で連桁を分割（split）または再接続（join）します。和音のどの音を選んでも区切る位置は同じです。別の拍や声部の区切り、表示する譜表、再生位置を保ちます。第2連桁と部分連桁は SDK が組み直します。連桁の指定がない状態とすべての連桁を切った状態は区別できません。どちらも、指定した箇所以外の音はつなぎません。

Seleccione una nota escrita para separar o unir la barra antes de su ataque. Cualquier nota del acorde selecciona el mismo límite. Se conservan los demás cortes, los pentagramas y la reproducción. El SDK recalcula las barras secundarias.

选择一个记谱音符，在其起点之前拆分或重新连接符杠。和弦中各音对应同一边界。保留其他分组、谱表位置及播放时间。SDK 会重新计算次级符杠。

~~~text
python move_staff.py split|join --event-id EVENT_ID --sha256 HEX

Source Tick     0    120    240    360
Staff           U     L      L      U
Before          0=====1======2======3
split                        ↑
After           0=====1      2======3
~~~

~~~python
from hashlib import sha256
from ostf_sdk.core import CoreNotePlacement, stage_piano_score, stage_notation_beams
from move_staff import edit_beam

hand = [CoreNotePlacement(f"r:{i}", i*120, (i+1)*120, 60+i) for i in range(4)]
piano = stage_piano_score(1, hand, [], ["r:1", "r:2"], dotted=True).copy_bytes()
before = stage_notation_beams(piano).copy_bytes()
event = "event:r:2:0"
after = edit_beam(before, sha256(before).hexdigest(), event, "split")
assert after != before
assert edit_beam(after, sha256(after).hexdigest(), event, "join") == before
~~~

Only interior boundaries in the same automatic SDK beam group are eligible. A beat boundary, rest, grace or first onset returns `NOT_BEAM_BOUNDARY`. A redundant request returns `ALREADY_SPLIT` or `ALREADY_JOINED`. Use the new candidate's hash after each edit. Refer to events by ID, since beam span IDs may be renumbered.

自動連桁の同一グループ内だけが対象です。拍をまたぐ接続、休符、装飾音、グループ先頭の指定は拒否します。編集後は候補のハッシュを再計算してください。連桁の ID は振り直される場合があるため、音符のイベント ID を使用します。

## Preview mixed beams · 部分連桁のプレビュー

`preview_beam(source: bytes, expected_sha256: str, event_id: str, action: str) -> dict`

~~~text
python move_staff.py split --event-id event:mix:2:0 --sha256 HEX --preview

6/8 · Source Tick     0       240     360       480
duration              1/8     1/16    1/16      1/8
primary before        |=========|=======|=========|
second before                   |=======|
primary after         |=========|       |=========|
hooks after                  <--|       |-->
~~~

Read one JSON object instead of score bytes with `--preview`. Each row of `removed` and `added` gives the beam `level`, ordered `eventIds` and `hook` (null, backward or forward). IDs of spans may change after a split, so the comparison ignores renumbering. The SDK chooses hook direction. The preview does not draw the score.

`--preview` ではスコアを出力せず、変更前に消える連桁（removed）と変更後に加わる連桁（added）を JSON で返します。段数・音符の並び・部分連桁の向きを比較します。上の例では中央で分割すると、左の16分音符には手前向き、右の16分音符には先向きの部分連桁が付きます。配置の描画や向きの手動指定は含みません。

Con `--preview` se recibe JSON con las barras eliminadas y añadidas. Se compara el nivel, la secuencia de eventos y la dirección de las barras parciales. El SDK decide la dirección. No se dibuja la partitura.

使用 `--preview` 返回 JSON，列出删除和新增的符杠。比较层级、音符事件顺序和短符杠方向，忽略编号变化。方向由 SDK 决定，不渲染乐谱。

~~~python
from hashlib import sha256
from ostf_sdk.core import CoreNotePlacement, stage_piano_score, stage_notation_beams
from move_staff import preview_beam, edit_beam

ticks = [0, 240, 360, 480, 720]
notes = [CoreNotePlacement(f"mix:{i}", a, b, 60+i)
         for i, (a, b) in enumerate(zip(ticks, ticks[1:]))]
base = stage_piano_score(1, notes, [], ["mix:2", "mix:3"],
                         dotted=True, meters=[(0, 6, 8)]).copy_bytes()
source = stage_notation_beams(base).copy_bytes()
args = (source, sha256(source).hexdigest(), "event:mix:2:0", "split")
report = preview_beam(*args)
assert [r["hook"] for r in report["added"] if r["level"] == 2] == ["backward", "forward"]
candidate = edit_beam(*args)
assert sha256(candidate).hexdigest() == report["candidateSha256"]
~~~

For adoption, compare the current score against `sourceSha256` and repeat the same edit on that revision. Verify `candidateSha256` before saving. Preview and edit share the same rejection codes.

採用時は現行スコアと `sourceSha256` の一致を確認し、その版に同じ編集を適用します。保存前に結果を `candidateSha256` と照合してください。

## Inspect beam boundaries · 連桁の操作候補

`inspect_beams(source: bytes) -> dict` · `python move_staff.py inspect`

Read the exact SDK piano score from stdin. No hash is needed for inspection. The JSON result contains `sourceSha256`, `ppq`, `measures` and one row per written event in notation order, not playback order. Use the hash with preview and edit on that same snapshot. Discard the report after any change.

スコアを標準入力から読み取り、変更せずに記譜イベント順の一覧を返します。再生順に表示するときは Source Tick と声部を使います。同じ和音の音符は同じ `boundaryEventId` を共有するので、操作ボタンを1つにまとめられます。編集後は一覧を取り直します。

La consulta devuelve un registro por evento escrito, en orden de notación. Use el tick de origen y la voz para ordenar la vista. Agrupe los miembros de un acorde por `boundaryEventId`. Vuelva a consultar tras cada cambio.

按记谱事件顺序返回操作列表。按播放位置显示时请使用源时间刻度和声部。和弦各音共享同一 `boundaryEventId`。每次编辑后重新读取列表。

| JSON | Meaning / 意味 |
|---|---|
| eventId, measureId, voiceId, staffId | Written event, bar, voice and display staff / 記譜イベント・小節・声部・表示譜表 |
| sourceTick | Integer offset from score start at 480 PPQ, including the actual pickup length / 弱起の実長を含むスコア先頭からの位置 |
| action | split, join or null / 分割・再接続・操作不可 |
| boundaryEventId | Representative event of the selected attack or null / 同時に鳴る和音の代表イベント |
| reason | null for an available action, otherwise REST, GRACE, GROUP_START or OUTSIDE_BEAM_GROUP / 操作可能なら null、不可なら休符・装飾音・自動連桁の先頭・対象グループ外 |

A grace row uses its anchor's written offset. The helper reports legal boundaries for exact SDK piano output. It does not plan performance visits or render controls.

~~~text
Source Tick    0     240   480   | 720   816  880  912  1008  1040  1104
Upper          -     -     split | -          split           split
Lower          rest              | -     split     join split       split
~~~

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_piano_score, stage_notation_beams
from move_staff import inspect_beams, preview_beam, edit_beam
from hashlib import sha256

def hand(prefix, ticks):
    return [CoreNotePlacement(f"{prefix}{i}", a, b, 50+i)
            for i, (a, b) in enumerate(zip(ticks, ticks[1:]))]

right = hand("t", [0, 240, 480, 720, 880, 1040, 1200, 1680])
left = hand("q", [720, 816, 912, 1008, 1104, 1200])
piano = stage_piano_score(2, right, left, ["t4"], pickup_ticks=720,
                          tuplets=[("melody", 720, 3), ("lower", 720, 5)]).copy_bytes()
source = stage_notation_beams(piano, ["event:q2:0"]).copy_bytes()
report = inspect_beams(source)
row = next(e for e in report["events"] if e["sourceTick"] == 912)
assert row["action"] == "join" and row["voiceId"] == "lower-voice"
args = (source, report["sourceSha256"], row["eventId"], row["action"])
plan = preview_beam(*args)
candidate = edit_beam(*args)
assert sha256(candidate).hexdigest() == plan["candidateSha256"]
~~~

## Actual measure ranges · 小節の実範囲

`inspect_beams(source)["measures"]` adds a row per measure. Existing event rows are unchanged. Join them by `measureId`. Use the half-open range `[startTick, endTickExclusive)` on the Source Tick clock. The printed `label` is for display. `nominalTicks` follows the active meter. Read `pickup`, `shortFinal` and `rightBarline` independently.

小節ごとの実範囲を `measures` に追加しました。既存のイベントとは `measureId` で対応させます。開始位置を含み、終了位置を含まない範囲です。拍子上の長さは `nominalTicks`、実際の長さは終了位置と開始位置の差です。弱起は拍子の末尾、短い最終小節は拍子の先頭に合わせて連桁を判定します。終止線だけでは短縮と判定しません。

Cada fila de `measures` indica el intervalo real del compás, con inicio incluido y fin excluido. Use `measureId` para asociar los eventos. La anacrusa, el último compás abreviado y la barra final se indican por separado.

`measures` 按小节返回实际起止位置，包含起点但不包含终点。用 `measureId` 关联事件。弱起、缩短的末小节和终止线分别标记。拍号变化后，`nominalTicks` 以当前拍号为准。

~~~text
Source Tick    0       480                1680          2400
               |  4/4  |       5/8        |     5/8     ||
Actual ticks      480         1200              720
Nominal ticks    1920         1200             1200
               pickup                     shortFinal
~~~

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_piano_score, stage_notation_ending, stage_notation_beams
from move_staff import inspect_beams, edit_beam

notes = [CoreNotePlacement(f"end:{i}", i*240, (i+1)*240, 50+i) for i in range(10)]
piano = stage_piano_score(3, notes, [], ["end:8"], pickup_ticks=480,
                          meters=[(0, 4, 4), (1, 5, 8, [3, 2])]).copy_bytes()
short = stage_notation_ending(piano, 720, "light-heavy").copy_bytes()
source = stage_notation_beams(short, ["event:end:3:0"]).copy_bytes()
report = inspect_beams(source)
last = report["measures"][-1]
assert last["shortFinal"] and last["rightBarline"] == "light-heavy"
assert (last["startTick"], last["endTickExclusive"]) == (1680, 2400)
row = next(e for e in report["events"] if e["sourceTick"] == 1920 and e["action"])
edited = edit_beam(source, report["sourceSha256"], row["eventId"], row["action"])
assert inspect_beams(edited)["measures"] == report["measures"]
~~~

[Measure checks / 小節の境界試験](../../../../../../examples/sdk/notation-melody/check_beam_pickups.py) · Run `python check_beam_pickups.py` with the SDK installed. Windows x64, CPython 3.12.14. Each SDK passed 112 pickup cases, 224 short endings and two single-measure controls across seven meters and two alternate groupings.

公開版 SDK 1.1.27 と開発版で各338例を確認しました。弱起112例、最終小節の短縮224例、弱起または通常の小節だけで構成した対照例2件です。

<a id="split-rest"></a>
## Split a rest · 休符の分割

Select a written rest in a reviewed SDK piano score. Specify an absolute Source Tick strictly inside it. The result replaces only that event with two rests in the same voice. Existing explicit rest groups and beam cuts stay in place. A rest still interrupts a beam. Save the input bytes for exact undo.

確認したピアノ譜の休符を記譜イベント ID で選び、分割位置をスコア先頭からの Source Tick で指定します。選択した休符だけを同じ声部の2つの休符に置き換えます。別の休符や連桁の区切りは保持され、休符を越えて連桁をつなぐことはできません。元に戻す操作には編集前のバイト列を保存します。

Seleccione un silencio por su ID de evento y un tick de origen absoluto en su interior. Se sustituye por dos silencios de la misma voz. Se conservan los demás silencios y cortes de barra. No se unen barras a través de silencios.

按记谱事件 ID 选择休止符，并指定其内部的绝对源时间刻度。仅将该休止符拆成同声部的两个休止符。保留其他休止符和符杠分组，不能跨休止符连接符杠。

`split_rest(source: bytes, expected_sha256: str, event_id: str, source_tick: int) -> bytes`

`preview_rest_split(source: bytes, expected_sha256: str, event_id: str, source_tick: int) -> dict`

~~~text
python move_staff.py split-rest --event-id ID --at-tick 1200 --sha256 HEX [--preview]

Source Tick      0       480           1200          1920
6/8              pickup  |    dotted 1/4 | dotted 1/4 |
Measure offset           0              720           1440
~~~

~~~python
from hashlib import sha256
from ostf_sdk.core import stage_piano_score
from move_staff import inspect_beams, preview_rest_split, split_rest

score = stage_piano_score(2, [], [], [], meters=[(0, 6, 8)], pickup_ticks=480).copy_bytes()
report = inspect_beams(score)
rest = next(e for e in report["events"] if e["reason"] == "REST"
            and e["voiceId"] == "lower-voice" and e["sourceTick"] == 480)
args = (score, report["sourceSha256"], rest["eventId"], 1200)
plan = preview_rest_split(*args)
assert [e["value"]["dots"] for e in plan["added"]] == [1, 1]
candidate = split_rest(*args)
assert sha256(candidate).hexdigest() == plan["candidateSha256"]
~~~

`--preview` returns the two complete events in `added`, the selected `eventId`, `startTick`, `splitTick`, `endTickExclusive` and both hashes. The existing beam reason `REST` disables beam editing only. Inspect again after adoption because the event IDs change.

プレビューは2つの休符の記譜情報、開始・分割・終了位置と編集前後のハッシュを返します。連桁の候補一覧での `REST` は連桁操作だけが対象外という意味です。採用後は ID が変わるので一覧を更新してください。

| Diagnostic | Meaning / 意味 |
|---|---|
| UNKNOWN_EVENT / NOT_REST | Missing event or wrong kind / 不明な ID または休符以外 |
| NOT_INSIDE_REST | Expected an integer strictly inside the rest / 休符の内部の整数位置が必要 |
| TUPLET_REST | Rest inside a tuplet / 連符内の休符は対象外 |
| UNSUPPORTED_REST_SPLIT | SDK cannot write the pair on this grid or beat grouping / 音価・拍の区切りなどが SDK の対応範囲外 |
| UNEXPECTED_REST_CHANGE | Other score data would change / 選択外にも変更が及ぶため拒否 |

[Python checks](../../../../../../examples/sdk/notation-melody/check_rest_split.py) · [TypeScript reconstruction and OSTFP](../../../../../../tools/check_rest_split.mjs)

Run `python check_rest_split.py` here. From the repository root after compiling TypeScript, run `node tools/check_rest_split.mjs sdk/typescript python sdk/python/src`. Windows x64, CPython 3.12.14 and Node 24.19.0, SDK 1.1.27 and development. No rendering or DAW integration tested.

<a id="join-rests"></a>
## Join adjacent rests · 隣り合う休符の結合

`join_rests(source: bytes, expected_sha256: str, event_ids: list[str]) -> bytes`

`preview_rest_join(source: bytes, expected_sha256: str, event_ids: list[str]) -> dict`

Select at least two consecutive rests in one measure and voice. Selection order is immaterial. The helper first tries automatic notation, including a full-measure rest. If that changes a neighbor or produces several rests, it tries one explicit value. It rejects the edit if neither works. Keep the original bytes for undo because the same visible rest may have an explicit or automatic spelling.

同じ小節・声部で連続する休符を2つ以上選びます。選択順は自由です。自動表記で1つの休符に戻せる場合はそれを使い、小節全体が休みなら小節休符に戻します。周囲まで変わる場合や複数の休符になる場合は音価を明示して再試行します。どちらでも表現できない場合は結合しません。同じ表示でも手動指定と自動表記が異なることがあるため、取り消し用に編集前のバイト列を保持してください。

Seleccione al menos dos silencios consecutivos del mismo compás y voz, en cualquier orden. Se intenta primero la escritura automática y después una figura explícita. Si no se pueden conservar los demás eventos, se rechaza la edición. Guarde el original para deshacer.

在同一小节和声部中任选顺序选中至少两个连续休止符。先尝试自动记谱，再尝试明确指定时值。无法保留其他事件时拒绝合并。请保留原始字节以便撤销。

~~~text
python move_staff.py join-rests --event-id FIRST --event-id SECOND --sha256 HEX [--preview]

6/8 · Source Tick       480        1200        1920
before / 結合前          | dotted 1/4 | dotted 1/4 |
after  / 結合後          |     full-measure rest   |
~~~

~~~python
from hashlib import sha256
from ostf_sdk.core import stage_piano_score, stage_notation_rests
from move_staff import inspect_beams, preview_rest_join, join_rests

original = stage_piano_score(2, [], [], [], meters=[(0, 6, 8)], pickup_ticks=480).copy_bytes()
source = stage_notation_rests(original, [("lower", 1, 0, 720), ("lower", 1, 720, 720)]).copy_bytes()
review = inspect_beams(source)
ids = [e["eventId"] for e in review["events"] if e["reason"] == "REST"
       and e["voiceId"] == "lower-voice" and e["measureId"] == "bar:1"]
args = source, review["sourceSha256"], ids[::-1]
plan = preview_rest_join(*args)
assert plan["eventIds"] == ids and plan["added"][0]["fullMeasureRest"]
candidate = join_rests(*args)
assert candidate == original and sha256(candidate).hexdigest() == plan["candidateSha256"]
~~~

The preview returns ordered `eventIds`, one event in `added`, `startTick`, `endTickExclusive`, `sourceSha256` and `candidateSha256`. Inspect the new score before selecting again. Each CLI ID needs its own `--event-id`. The join takes no `--at-tick`.

プレビューは譜面順の ID、結合後の休符1つ、開始・終了位置、編集前後のハッシュを返します。採用後は再度一覧を取得します。

| Diagnostic | Condition / 条件 |
|---|---|
| INVALID_SELECTION | Fewer than two unique IDs, duplicate IDs or incompatible arguments / 選択不足・重複・引数の不一致 |
| DIFFERENT_VOICE / DIFFERENT_MEASURE | Crosses a voice or bar boundary / 声部または小節が異なる |
| NONADJACENT_RESTS | Skipped rest or intervening note / 休符の選び漏れまたは音符の介在 |
| UNSUPPORTED_REST_JOIN | Cannot represent the interval as a single supported rest / 1つの休符で表記できない区間 |

The split diagnostics for stale input, missing events, notes, tuplets and unexpected collateral changes also apply.

<a id="inspect-rest-joins"></a>
## Find rest joins · 休符の結合候補

`inspect_rest_joins(source: bytes, event_id: str) -> dict`

`python move_staff.py inspect-rest-joins --event-id ID` reads an exact SDK piano score from stdin and returns JSON. Choose one written rest. The report lists all consecutive selections containing it within the same voice and measure, shortest first and then in score order. Each candidate is checked with the actual join operation. No score is written. Use this on selection changes outside the audio callback. The number of ranges can grow quadratically with the number of rests.

休符を1つ選ぶと、同じ声部・小節でその休符を含む連続範囲を、個数の少ない順、同数なら譜面順に調べます。候補ごとに結合結果を検証し、元のスコアは変更しません。音声処理スレッドを避け、選択が変わった時に呼び出してください。スコアが変わったら一覧を取得し直します。

Seleccione un silencio. Se comprueban todos los grupos contiguos que lo incluyen en la misma voz y compás. Los grupos más cortos aparecen primero. Se devuelven las opciones y los motivos de exclusión sin guardar cambios. Repita la consulta al cambiar la partitura.

选择一个休止符，按从短到长的顺序检查同一声部、同一小节内包含它的所有连续组合。返回可合并的范围和排除原因，不修改原谱。乐谱变化后请重新查询。

~~~text
6/8 · Source Tick   480    720    960    1200          1920
                     |  A   |  B   |  C   | D (selected) |
                                 C + D    excluded
                             B + C + D    excluded
                         A + B + C + D    full-measure rest
~~~

~~~python
from hashlib import sha256
from ostf_sdk.core import stage_piano_score, stage_notation_rests
from move_staff import inspect_beams, inspect_rest_joins, join_rests

base = stage_piano_score(2, [], [], [], meters=[(0, 6, 8)], pickup_ticks=480).copy_bytes()
groups = [("lower", 1, t, 240) for t in (0, 240, 480)] + [("lower", 1, 720, 720)]
source = stage_notation_rests(base, groups).copy_bytes()
key = next(e["eventId"] for e in inspect_beams(source)["events"]
           if e["sourceTick"] == 1200 and e["voiceId"] == "lower-voice")
report = inspect_rest_joins(source, key)
assert len(report["excluded"]) == 2
choice, = report["candidates"]
assert choice["added"][0]["fullMeasureRest"]
candidate = join_rests(source, report["sourceSha256"], choice["eventIds"])
assert sha256(candidate).hexdigest() == choice["candidateSha256"]
~~~

| Field | Meaning / 意味 |
|---|---|
| candidates | Join previews with ordered event IDs, Source Tick range, resulting rest and hashes / 結合可能な範囲、結合後の休符とハッシュ |
| excluded | Attempted selections and their join diagnostics / 結合できない範囲と理由 |
| before, after | What stops the rest run on each side, NOTE, VOICE_EDGE, MEASURE_EDGE or TUPLET_REST / 連続する休符の前後の境界 |
| reason | null when any join is possible. NO_ADJACENT_REST means isolated. NO_SUPPORTED_JOIN means all ranges failed. A TUPLET_REST anchor has no boundary fields. / 候補ありなら null。孤立・全候補が対象外・連符内を区別 |

An unknown ID or a sounding note produces UNKNOWN_EVENT or NOT_REST. To adopt a choice, pass the current bytes, the original report hash and the selected event IDs to `join_rests`. A stale revision fails with STALE_SOURCE.

<a id="inspect-rest-splits"></a>
## Find rest split positions · 休符の分割候補

`inspect_rest_splits(source: bytes, event_id: str) -> dict`

`python move_staff.py inspect-rest-splits --event-id ID` reads an SDK piano score from stdin and returns JSON. Pass one written rest ID. For each internal sixteenth-grid position, the same writer used by the edit checks whether two rests can represent the interval without changing the surrounding notation. Run on selection changes outside the audio callback.

記譜イベント ID で休符を1つ選ぶと、その内部の16分音符単位の位置を調べます。編集と同じ処理で、周囲を変えずに2つの休符で表記できる位置を確認します。各候補の `added` には左・右の順で休符が入り、`value.type` と `value.dots` で音価と付点数を確認できます。選択時に音声処理スレッドの外で呼び出し、編集後は再取得してください。

Seleccione un silencio por su ID escrito. La consulta comprueba cada posición interior de semicorchea y devuelve las dos figuras y sus puntillos en orden. Se conserva la notación circundante. Repita la consulta tras editar.

用记谱事件 ID 选择一个休止符。按十六分音符网格检查内部位置，依次返回两侧休止符的时值和附点数。保留周围记谱。编辑后请重新查询。

~~~text
480 PPQ · 480-tick pickup · 5/8
Source Tick      480         960    1200         1680
3 + 2             | dotted quarter    | quarter    |
2 + 3             | quarter    | dotted quarter    |
~~~

~~~python
from hashlib import sha256
from ostf_sdk.core import stage_piano_score
from move_staff import inspect_beams, inspect_rest_splits, split_rest

for groups, tick, dots in [([3, 2], 1200, [1, 0]), ([2, 3], 960, [0, 1])]:
    score = stage_piano_score(2, [], [], [], pickup_ticks=480,
                              meters=[(0, 5, 8, groups)]).copy_bytes()
    rest = next(e for e in inspect_beams(score)["events"]
                if e["measureId"] == "bar:1" and e["voiceId"] == "voice")
    report = inspect_rest_splits(score, rest["eventId"])
    choice, = report["candidates"]
    assert choice["splitTick"] == tick
    assert [e["value"]["dots"] for e in choice["added"]] == dots
    candidate = split_rest(score, report["sourceSha256"], choice["eventId"], tick)
    assert sha256(candidate).hexdigest() == choice["candidateSha256"]
~~~

| Field | Meaning / 意味 |
|---|---|
| startTick, endTickExclusive, gridTicks | Absolute Source Tick range and 120-tick grid step / スコア先頭からの休符の範囲と刻み幅 |
| candidates | Complete split previews in increasing splitTick order, including both written values and candidateSha256 / 位置順の分割結果とハッシュ |
| excluded | Rejected internal grid positions with the same diagnostic as the edit / 対象外の位置と診断 |
| reason | null when any cut is possible. NO_INTERIOR_GRID_POINT for no interior position, NO_SUPPORTED_SPLIT when every tested position failed, TUPLET_REST for a tuplet / 候補あり・内部位置なし・全位置が対象外・連符内を区別 |

Endpoints are never offered. UNKNOWN_EVENT and NOT_REST indicate invalid selections. A changed input fails adoption with STALE_SOURCE. The [Python checks](../../../../../../examples/sdk/notation-melody/check_rest_split.py) cover 216 positions per SDK across seven meters, two voices and two 5/8 groupings. All 22 accepted positions round-trip exactly on this fixture set. [TypeScript replay](../../../../../../tools/check_rest_split.mjs) checks a 6/8 pickup, the candidate hash and rejection of stale input.

<a id="rest-meter"></a>

### Meter at a rest / 休符の位置で有効な拍子 / Compás del silencio / 休止符所在小节的拍号

EN · Both rest inspections return the same `measure` as the corresponding row of `inspect_beams(source)["measures"]`. Use `startTick` for the bar and `meter.at` for the last meter change. `printedBeats` preserves the written numerator. Plain 6/8 gives `[6]`. Read valid cuts from `candidates`.

JA · 分割・結合候補の `measure` は小節一覧の該当行と同じです。`startTick` は小節の先頭、`meter.at` は直前の拍子指定の位置です。`printedBeats` は分子の表記を保つので、通常の6/8は `[6]` になります。実際に分割できる位置は `candidates` で確認します。

ES · En ambas consultas, `measure` coincide con la fila del compás. `startTick` indica su inicio y `meter.at` el último cambio. `printedBeats` conserva el numerador escrito, por ejemplo `[6]` en 6/8. Consulte `candidates` para los cortes válidos.

ZH · 拆分和合并查询中的 `measure` 与小节列表对应行一致。`startTick` 是小节起点，`meter.at` 是最近一次拍号指定的位置。`printedBeats` 保留原分子写法，普通 6/8 返回 `[6]`。可拆分位置见 `candidates`。

| Source Tick · startTick | meter.at | meter.printedBeats / 分子 | splitTick / 分割位置 |
|---:|---:|:---:|---:|
| 480 | 480 | [3, 2] | 1200 |
| 1680 | 480 | [3, 2] | 2400 |
| 2880 | 2880 | [2, 3] | 3360 |
| 4080 | 4080 | [6] | 4800 |

~~~python
from ostf_sdk.core import stage_piano_score
from move_staff import inspect_beams, inspect_rest_splits

meters = [(0, 4, 4), (1, 5, 8, [3, 2]), (3, 5, 8, [2, 3]), (4, 6, 8)]
source = stage_piano_score(5, [], [], [], meters=meters, pickup_ticks=480).copy_bytes()
view = inspect_beams(source)
bar = view["measures"][2]
key = next(e["eventId"] for e in view["events"]
           if e["measureId"] == bar["measureId"] and e["voiceId"] == "lower-voice")
report = inspect_rest_splits(source, key)
assert report["measure"]["meter"] == dict(numerator=5, denominator=8, printedBeats=[3, 2], at=480)
assert [c["splitTick"] for c in report["candidates"]] == [2400]
~~~

<a id="rest-key"></a>

### Written key and clefs / 調号と音部記号 / Armadura y claves / 调号与谱号

EN · In the bar list and both rest queries, `keySignature` is null when absent. Explicit zero fifths means no sharps or flats. Positive values count sharps and negative values count flats. The written key and meter each have their own Source Tick. `clefsByStaff` maps staff IDs to fixed clefs. Mid-score clef changes fail with `UNSUPPORTED_SOURCE`.

JA · 小節一覧と休符の分割・結合候補で、調号の指定がなければ `keySignature` は null です。`fifths` の正はシャープ、負はフラットの数、0 はどちらもない明示指定です。調号と拍子の指定位置は独立しています。`clefsByStaff` は譜表 ID ごとの固定の音部記号です。曲中の音部記号変更は `UNSUPPORTED_SOURCE` で拒否します。

ES · En la lista de compases y ambas consultas, una armadura ausente da null. El signo de `fifths` indica sostenidos (+) o bemoles (−) y cero es explícito. Armadura y compás tienen posiciones independientes. Las claves son fijas por pentagrama. Cambiarlas durante la obra produce `UNSUPPORTED_SOURCE`.

ZH · 小节列表和两种休止符查询中，未指定调号时返回 null。`fifths` 的正负分别表示升号和降号的数量，0 表示明确指定无升降号。调号和拍号各有独立的起始位置。每个谱表的谱号固定，曲中变更谱号会返回 `UNSUPPORTED_SOURCE`。

| Source Tick | meter / 拍子 | keySignature.fifths / 調号 | keySignature.at |
|---:|---|---:|---:|
| 0 | 4/4 | 0 | 0 |
| 480 | (3+2)/8 | +2 | 480 |
| 1680 | (3+2)/8 | −1 | 1680 |
| 2880 | (3+2)/8 | −1 | 1680 |

~~~python
from ostf_sdk.core import stage_piano_score, stage_notation_spelling
from move_staff import inspect_beams, inspect_rest_splits

piano = stage_piano_score(4, [], [], [], meters=[(0, 4, 4), (1, 5, 8, [3, 2])],
                          pickup_ticks=480).copy_bytes()
score = stage_notation_spelling(piano, [(0, 0), (1, 2), (2, -1)], []).copy_bytes()
rest = next(e for e in inspect_beams(score)["events"]
            if e["measureId"] == "bar:2" and e["voiceId"] == "lower-voice")
scan = inspect_rest_splits(score, rest["eventId"])
assert scan["measure"]["keySignature"] == {"fifths": -1, "at": 1680}
assert scan["measure"]["meter"]["at"] == 480
assert scan["measure"]["clefsByStaff"]["bass"] == {"sign": "F", "line": 4}
assert [c["splitTick"] for c in scan["candidates"]] == [2400]
~~~

<a id="rest-transposition"></a>

### Written and sounding keys / 記譜と実音の調号 / Armaduras escrita y real / 记谱与实音调号

EN · Use `keySignature` on the staff and `soundingKeySignature` in a concert-pitch view. Both are null without an explicit key. `writtenToSounding` is null without transposition. The two staves share one fixed interval. Octaves affect register only.

JA · 譜表には `keySignature`、実音表示には `soundingKeySignature` を使います。調号の指定がなければ両方とも null です。`writtenToSounding` は記譜から実音への移調量で、移調指定がなければ null です。上下の譜表に共通の固定移調を扱います。オクターブ移動だけでは調号は変わりません。

ES · Use `keySignature` en el pentagrama y `soundingKeySignature` para la vista en tono de concierto. Sin armadura explícita ambas son null. Sin transposición, `writtenToSounding` es null. Los dos pentagramas comparten un intervalo fijo. Las octavas solo afectan al registro.

ZH · 谱表显示使用 `keySignature`，实音显示使用 `soundingKeySignature`。未指定调号时两者均为 null。未指定移调时 `writtenToSounding` 为 null。两个谱表共用固定移调音程。八度变化只影响音区。

| Written → sounding / 記譜 → 実音 | Written fifths / 記譜の調号 | Sounding fifths / 実音の調号 | splitTick |
|---|---:|---:|---:|
| −2 semitones | +1 | −1 | 2400 |
| −9 semitones | +2 | −1 | 2400 |
| +1 octave | −1 | −1 | 2400 |
| +2 semitones − 1 octave | −3 | −1 | 2400 |

~~~python
from ostf_sdk.core import stage_piano_score, stage_notation_spelling, stage_notation_transposition
from move_staff import inspect_beams, inspect_rest_splits

piano = stage_piano_score(4, [], [], [], meters=[(0, 4, 4), (1, 5, 8, [3, 2])],
                          pickup_ticks=480).copy_bytes()
concert = stage_notation_spelling(piano, [(0, 0), (2, -1)], []).copy_bytes()
score = stage_notation_transposition(concert, -1, -2).copy_bytes()
rest = next(e for e in inspect_beams(score)["events"]
            if e["measureId"] == "bar:2" and e["voiceId"] == "lower-voice")
scan = inspect_rest_splits(score, rest["eventId"])
bar = scan["measure"]
assert bar["keySignature"] == {"fifths": 1, "at": 1680}
assert bar["soundingKeySignature"] == {"fifths": -1, "at": 1680}
assert bar["writtenToSounding"] == {"diatonic": -1, "chromaticSemitones": -2, "octaveChange": 0}
assert [c["splitTick"] for c in scan["candidates"]] == [2400]
~~~

<a id="rest-linked-notes"></a>

### Ties and staff moves / タイと譜表移動 / Ligaduras de prolongación y cambios de pentagrama / 延音线与跨谱表

EN · Use `measure.linkedNotes` to highlight tied or cross-staff notes while editing a rest. It covers both voices throughout the bar, excluding grace notes. A note on the same staff can belong to another voice. Select the rest by event ID.

JA · 休符の編集中に、同じ小節でタイが付いた音符や別の譜表に移した音符を強調表示できます。`measure.linkedNotes` は小節全体の両声部を対象とし、装飾音を除きます。同じ譜表に別の声部の音符も表示されるため、休符はイベント ID で選びます。

ES · Use `measure.linkedNotes` para resaltar notas ligadas o desplazadas de pentagrama en ambas voces de todo el compás. Se excluyen las notas de adorno. Seleccione el silencio por su ID de evento, pues el pentagrama puede mostrar otra voz.

ZH · 编辑休止符时，可用 `measure.linkedNotes` 高亮本小节两个声部中带延音线或跨谱表的音符，不含装饰音。同一谱表可能显示其他声部的音符，请按事件 ID 选择休止符。

| Source Tick | eventId | tieFromEventId | tieToEventId | homeStaffId → staffId |
|---:|---|---|---|---|
| 1440 | event:held:a:0 | null | event:held:a:1 | staff → bass |
| 1920 | event:held:a:1 | event:held:a:0 | event:held:a:2 | staff → bass |
| 3840 | event:held:a:2 | event:held:a:1 | null | staff → bass |

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_piano_score, stage_notation_transposition
from move_staff import inspect_beams, inspect_rest_splits, split_rest, join_rests, inspect_rest_joins

held = CoreNotePlacement("held:a", 1440, 4320, 60)
piano = stage_piano_score(3, [held], [], ["held:a"]).copy_bytes()
score = stage_notation_transposition(piano, -1, -2).copy_bytes()
rest = next(e for e in inspect_beams(score)["events"]
            if e["measureId"] == "bar:1" and e["voiceId"] == "lower-voice")
scan = inspect_rest_splits(score, rest["eventId"])
segment, = scan["measure"]["linkedNotes"]
assert segment["noteId"] == "held:a" and segment["voiceId"] == "voice"
assert segment["staffId"] == rest["staffId"] == "bass"
choice = next(c for c in scan["candidates"] if c["splitTick"] == 2880)
cut = split_rest(score, scan["sourceSha256"], rest["eventId"], choice["splitTick"])
pair = [e["id"] for e in choice["added"]]
review = inspect_rest_joins(cut, pair[0])
assert review["measure"]["linkedNotes"] == [segment]
assert join_rests(cut, review["sourceSha256"], pair) == score
~~~

<a id="chord-selection"></a>

### Select a chord member / 和音の一音を選ぶ / Seleccionar una nota del acorde / 选择和弦中的单音

EN · Each written segment has its own `chordGroup`. Select a member by `eventId` to move its entire tie chain. Use `noteId` to follow it across bars. `mixedStaves` is true only when members appear on different staves.

JA · 和音の `chordGroup` はタイで区切られた各位置で変わります。構成音の `eventId` を選ぶと、その音だけがタイの全区間で移動します。小節をまたいで追うには `noteId` を使います。`mixedStaves` は構成音が複数の譜表に分かれているときだけ true です。

ES · Cada segmento escrito tiene su propio `chordGroup`. Seleccione el `eventId` de una nota para mover toda su cadena de ligaduras. Use `noteId` para seguirla entre compases. `mixedStaves` indica si el acorde se reparte entre pentagramas.

ZH · 延音线连接的每段和弦各有独立的 `chordGroup`。选择某音的 `eventId` 可移动该音的整条延音链。跨小节追踪使用 `noteId`。仅当同一和弦分布在不同谱表时，`mixedStaves` 才为 true。

| noteId | Before / 移動前 | After / 移動後 | Source Tick |
|---|---|---|---|
| held:a | bass | bass | 1440, 1920, 3840 |
| held:b | bass | staff | 1440, 1920, 3840 |
| held:c | staff | staff | 1440, 1920, 3840 |

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_piano_score, stage_notation_transposition
from move_staff import inspect_beams, move_staff

notes = [CoreNotePlacement("held:" + letter, 1440, 4320, pitch)
         for letter, pitch in zip("abc", (60, 64, 67))]
piano = stage_piano_score(3, notes, [], ["held:a", "held:b"]).copy_bytes()
score = stage_notation_transposition(piano, -1, -2).copy_bytes()
view = inspect_beams(score)
group, = view["measures"][1]["chordGroups"]
assert group["mixedStaves"] and group["sourceTick"] == 1920
member = next(m for m in group["members"] if m["noteId"] == "held:b")
result = move_staff(score, view["sourceSha256"], [], "home", event_ids=[member["eventId"]])
for bar in inspect_beams(result)["measures"]:
    chord, = bar["chordGroups"]
    assert {m["noteId"]: m["staffId"] for m in chord["members"]} == {
        "held:a": "bass", "held:b": "staff", "held:c": "staff"}
~~~

<a id="manual-ties"></a>

### Split a chord with ties / 和音のタイ分割と解除 / Dividir un acorde con ligaduras / 用延音线拆分和弦

EN · Select the playback `noteId` from a chord member. Add or remove its request at an absolute Source Tick. The chord shares a rhythm. Other requests and automatic notation can keep the tie visible. Reinspect after each edit because written event IDs can change.

JA · 和音の構成音の演奏 ID（`noteId`）と絶対 Source Tick を指定します。分割位置は和音全体に反映されます。指定を解除しても、ほかの音の指定や自動記譜によってタイが残ることがあります。編集で記譜イベント ID が変わる場合があるため、毎回スコアを読み直します。

ES · Elija el `noteId` de reproducción y un Source Tick absoluto. El acorde comparte el ritmo. Otras solicitudes o la notación automática pueden mantener la ligadura. Vuelva a consultar los ID de eventos tras cada edición.

ZH · 选择和弦成员的演奏 `noteId` 和绝对 Source Tick。和弦共享节奏。撤销指定后，其他音的指定或自动记谱仍可能保留延音线。编辑后请重新读取记谱事件 ID。

| Action / 操作 | noteId | Source Tick | manualSplits at 2400 / 指定した音 | tieAfter / タイ |
|---|---|---:|---|---|
| split-note | held:a | 2400 | held:a | true |
| split-note | held:b | 2400 | held:a, held:b | true |
| join-note | held:a | 2400 | held:b | true |
| join-note | held:b | 2400 | — | false |

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_piano_score
from move_staff import inspect_beams, edit_tie, preview_tie

notes = [CoreNotePlacement("held:a", 1440, 4320, 60), CoreNotePlacement("held:b", 1440, 4320, 64)]
original = stage_piano_score(3, notes, [], ["held:a"]).copy_bytes()
score = original
for action, member, remains in [("split-note", "held:a", True), ("split-note", "held:b", True),
                                ("join-note", "held:a", True), ("join-note", "held:b", False)]:
    view = inspect_beams(score)
    args = score, view["sourceSha256"], member, 2400, action
    report = preview_tie(*args)
    assert report["tieAfter"] == remains
    score = edit_tie(*args)
    assert inspect_beams(score)["sourceSha256"] == report["candidateSha256"]
assert score == original
~~~

CLI · `move_staff.py split-note held:a --at-tick 2400 --sha256 HASH --preview` or `join-note`. Read score bytes from stdin. Omit `--preview` to receive candidate bytes on stdout. / 標準入力からスコアを読み、プレビューを外すと編集候補のバイト列を標準出力へ返します。

`inspect` lists all manual requests as `manualSplits` (noteId, sourceTick). The SDK offset in this example is 2400 − 1440 = 960 ticks. / SDK 内部では音の開始位置からの差分 960 Tick に変換します。

| Error / 診断 | Meaning / 意味 |
|---|---|
| INVALID_SELECTION, UNKNOWN_NOTE | Invalid arguments or unknown playback ID / 引数不正または演奏 ID 不明 |
| OUTSIDE_NOTE, BARLINE | Outside the open note interval or new split on a barline / 音の両端・範囲外、または小節線上の新規指定 |
| ALREADY_SPLIT, NO_MANUAL_SPLIT | Duplicate request or no request by that member / 指定済み、または選択音の指定なし |
| UNSUPPORTED_TIE_EDIT | Unsupported grid or reconstruction / 対応外の位置または再構築不可 |
| COURTESY_ANCHOR_CONFLICT | [A marked tie segment would disappear / 注意喚起の臨時記号の付いた音符が消える](#partial-chord-anchors) |
| STALE_SOURCE | Review the latest score / 最新スコアを再確認 |

<a id="inspect-ties"></a>

### Inspect tie positions / タイの編集候補 / Consultar ligaduras / 查询延音线编辑位置

EN · Select a written note to inspect its playback note within that bar. The scan tests sixteenth positions from the bar start and existing tie boundaries. Check `tieAfter` before offering to remove a visible tie. `manualNoteIds` lists the chord members requesting that position.

JA · 記譜音符を選ぶと、対応する演奏音のうち選択小節に入る範囲を調べます。対象は小節頭から16分音符ごとの位置と既存のタイの境界です。`manualNoteIds` はその位置を指定した構成音です。解除後にタイが残るかは `tieAfter` で確認できます。

ES · Seleccione una nota escrita para consultar su sonido en ese compás. Se prueban las posiciones de semicorchea y las ligaduras existentes. `manualNoteIds` identifica las notas que solicitaron el corte. `tieAfter` indica si se conservará la ligadura.

ZH · 选择记谱音符后，仅检查对应演奏音在本小节的部分。检查位置包括从小节起点计算的十六分音符网格和现有延音线边界。`manualNoteIds` 列出指定此位置的和弦成员，`tieAfter` 表示编辑后是否仍有延音线。

| 480 PPQ · [0, 480) | Candidate Source Ticks / 候補 | OFF_TUPLET_GRID / 連符の区切り以外 |
|---|---|---|
| Ordinary / 通常 | 120, 240, 360 | — |
| Triplet / 3連符 | 160, 320 | 120, 240, 360 |
| Quintuplet / 5連符 | 96, 192, 288, 384 | 120, 240, 360 |

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_piano_score
from move_staff import inspect_ties, edit_tie

score = stage_piano_score(1, [CoreNotePlacement("held", 0, 480, 60)], [], [],
                          tuplets=[("melody", 0, 3)]).copy_bytes()
scan = inspect_ties(score, "event:held:0")
assert [c["sourceTick"] for c in scan["candidates"]] == [160, 320]
assert all(e["reason"] == "OFF_TUPLET_GRID" for e in scan["excluded"])
choice = scan["candidates"][0]
cut = edit_tie(score, choice["sourceSha256"], choice["noteId"], choice["sourceTick"], choice["action"])
review = inspect_ties(cut, "event:held:0")
release = next(c for c in review["candidates"] if c["sourceTick"] == 160)
assert release["action"] == "join-note" and release["tieAfter"]
assert release["candidateSha256"] == scan["sourceSha256"]
~~~

CLI · `move_staff.py inspect-ties --event-id event:held:0` reads score bytes on stdin and returns JSON. / 標準入力からスコアを読み、JSON を返します。

| Diagnostic / 診断 | Meaning / 意味 |
|---|---|
| UNKNOWN_EVENT, NOT_PRINCIPAL_NOTE | Unknown ID, rest or grace / ID 不明、休符または装飾音 |
| BARLINE, OFF_TUPLET_GRID, UNSUPPORTED_TIE_EDIT | Barline, between tuplet divisions, or rejected by writer / 小節線、連符の区切り以外、または書き出し不可 |
| NO_INTERIOR_GRID_POINT, NO_SUPPORTED_EDIT | No position to test, or every position rejected / 内部位置なし、または全位置が対象外 |

<a id="tie-attachments"></a>

### Keep beam breaks and grace notes / 連桁と装飾音の保持 / Conservar barras y adornos / 保留断梁和装饰音

EN · The Python example reapplies primary beam breaks by voice and position when a tie changes segment IDs. Before-graces follow the attack and after-graces follow the release. If a join removes a required break, review the beam first. The example leaves the original score intact.

JA · Python 参照例では、タイ編集で音符の ID が変わっても、声部と位置を基に連桁の切れ目を保ちます。前打音は主音の開始、後打音は終了に追従します。結合で切れ目が失われる場合は、先に連桁を確認してください。元のスコアは変更されません。

ES · El ejemplo de Python conserva las separaciones de barra por voz y posición. Las notas de adorno siguen el inicio o el final de la nota principal. Si la unión elimina una separación, revise primero las barras. Se conserva el original.

ZH · Python 示例按声部和位置保留主符杠的断点。前倚音跟随主音起点，后倚音跟随主音终点。如合并会移除断点，请先检查符杠。原始乐谱保持不变。

| Source Tick | Before / 分割前 | After / 分割後 |
|---|---|---|
| 0 | event:held:a:0 | event:held:a:0 |
| 120 | — | event:held:a:1 |
| 240 | event:held:a:1 | event:held:a:2 |
| 360 | event:tail:0 | event:tail:0 |

~~~python
from ostf_sdk.core import (CoreNotePlacement, stage_piano_score, stage_notation_splits,
                           stage_notation_grace_notes, stage_notation_beams)
from move_staff import inspect_beams, inspect_ties, edit_tie

notes = [CoreNotePlacement("held:a", 0, 360, 60), CoreNotePlacement("tail", 360, 480, 62)]
piano = stage_piano_score(1, notes, [], ["held:a"], dotted=True).copy_bytes()
ornate = stage_notation_grace_notes(piano, [("post", "held:a", "after", 61, "eighth", False)])
split = stage_notation_splits(ornate.copy_bytes(), [("held:a", 240)])
score = stage_notation_beams(split.copy_bytes(), ["event:held:a:1", "event:tail:0"]).copy_bytes()
scan = inspect_ties(score, "event:held:a:0")
assert [(e["sourceTick"], e["reason"]) for e in scan["excluded"]] == [(240, "BEAM_BREAK_CONFLICT")]
cut = edit_tie(score, scan["sourceSha256"], "held:a", 120, "split-note")
view = inspect_beams(cut)
assert [e["sourceTick"] for e in view["events"] if e["action"] == "join"] == [240, 360]
assert edit_tie(cut, view["sourceSha256"], "held:a", 120, "join-note") == score
~~~

| Diagnostic / 診断 | Meaning / 意味 |
|---|---|
| BEAM_BREAK_CONFLICT | A manual primary break cannot be reapplied / 手動の連桁の切れ目を保持できない |
| GRACE_ANCHOR_CONFLICT | A grace attachment or its notation would change / 装飾音の取り付け先または表記が変わる |

<a id="direct-tie-beams"></a>

### Direct SDK calls / SDK からの直接編集 / Edición directa con el SDK / 直接调用 SDK

[TypeScript · splits.mjs](../../../../../../examples/sdk/notation-melody/splits.mjs) · [Python · splits.py](../../../../../../examples/sdk/notation-melody/splits.py) · [Comparison / 比較試験](../../../../../../tools/check_rest_split.mjs)

EN · On develop, `stageNotationSplits` and `stage_notation_splits` retain primary beam breaks by voice, measure and local tick. If a break would disappear, the call fails with `SDK.INVALID_ARGUMENT` at `/notation/spans`. Review the break before retrying. Published 1.1.27 callers can use the reference example above. No score migration is required.

JA · 開発版の両 SDK では、声部・小節・小節内の位置で連桁の切れ目を保持します。切れ目を維持できない場合は `SDK.INVALID_ARGUMENT` と `/notation/spans` を返します。連桁の指定を確認してから再実行してください。公開版 1.1.27 では上の Python 参照例を利用できます。既存スコアの移行は不要です。

ES · En develop, ambos SDK conservan las separaciones de barra principal por voz, compás y posición. Si se pierde una separación, devuelven `SDK.INVALID_ARGUMENT` en `/notation/spans`. Revise las barras antes de reintentar. Para 1.1.27 use el ejemplo anterior. No se requiere migración.

ZH · 开发版的两个 SDK 均按声部、小节和小节内位置保留主符杠断点。无法保留时返回 `SDK.INVALID_ARGUMENT`，并指向 `/notation/spans`。请先检查断点。公开版 1.1.27 可使用上方的 Python 示例，无需迁移已有文件。

| Direct call / 直接呼び出し | Split / 分割 (Tick) | Primary breaks / 連桁の切れ目 (Tick) |
|---|---:|---|
| 1.1.27 | 120 | 120, 240, 360 |
| develop | 120 | 360 |

Run `node tools/check_rest_split.mjs NPM_ROOT PYTHON PYTHON_SITE` from the repository root. Append `--expect-legacy-beams` only when comparing the published 1.1.27 pair. / 公開版 1.1.27 同士を比較する場合だけ末尾に `--expect-legacy-beams` を付けます。

<a id="partial-chord-beams"></a>

## Beams after a partial tie / 部分タイと連桁 / Barras tras una ligadura parcial / 部分延音线与符杠

[32 cases · TypeScript + Python](../../../../../../tools/check_partial_chord_beams.mjs) · [Partial chord example](voices.md#partial-chord)

| Source Tick · 480 PPQ | 1440–1920 | 1920–2160 | 2160–2400 |
|---|---|---|---|
| Before / 編集前 | early + held | held | tail |
| After / 編集後 | early + held | early + held | tail |
| Primary beam / 主連桁 | — | start | end |

JA · 低い音 `early` を小節線の先まで伸ばすと、次の小節の和音の先頭が変わります。開発版は残った音 `held` から連桁を引き継ぎます。2160 Tickで手動で切ってあれば、そのまま切れた状態を保ちます。音符IDを変えずに編集してください。元の連桁を一つに特定できない場合は接続しません。

EN · Extend the lower pitch `early` across the barline. The first head changes, but `held` retains the beam to `tail` unless a break was set at tick 2160. Keep note IDs stable. Develop inherits only a single unambiguous primary group.

ES · Al prolongar la nota grave `early` cambia la primera cabeza. La nota `held` conserva la barra hasta `tail`, salvo si se separó en el tick 2160. Mantenga los identificadores. Develop solo hereda un grupo primario inequívoco.

ZH · 将低音 `early` 延长到下一小节后，和弦的首个符头改变。`held` 保留与 `tail` 的符杠连接。若在第 2160 Tick 手动断开，则保持断开。请保留音符 ID。开发版仅继承能唯一确定的主符杠组。

~~~sh
node tools/check_partial_chord_beams.mjs sdk/typescript python sdk/python/src
~~~

Windows x64 · Node 24.19.0 · CPython 3.12.14 · 2 × 2 × 2 × 2 × 2 = 32

| Axis / 条件 | A | B |
|---|---|---|
| Staff / 五線 | single | piano |
| Voice / 声部 | 1 | 2 |
| First bar / 先頭小節 | 1920 | 480 (pickup) |
| Early release / 先に終了する音 | lower | higher |
| Beam / 連桁 | joined | broken |

SDK 1.1.27 requires equal chord releases. / SDK 1.1.27 では和音の各音を同時に終了させる必要があります。 / El SDK 1.1.27 exige finales iguales. / SDK 1.1.27 要求和弦各音同时结束。

<a id="partial-chord-anchors"></a>

## Courtesy signs on tied chords / タイと注意喚起の臨時記号 / Accidentales de cortesía / 延音线与提示性变音记号

[TypeScript + Python · 16 cases](../../../../../../tools/check_partial_chord_anchors.mjs) · develop · 480 PPQ

| Source Tick | 0 | 240 | 480 | 960 |
|---|---|---|---|---|
| early | attack | manual split | end | |
| held | attack | (♯) | [♯] | end + grace |

JA · 弱起で `early` に指定した分割は、同じ和音の `held` にも効きます。再結合で240 Tickの括弧付き臨時記号の対象が消えるため、`inspect-ties` は候補から外し、`join-note` は保存前に止まります。再結合したい場合は残す記号の一覧を指定して、240 Tickの記号だけを解除し、新しいスコアのハッシュで再確認します。480 Tickの角括弧付き記号と後打ちの装飾音は譜表移動後も `held` に残ります。

EN · Splitting early also divides held. Joining would remove the parenthesized accidental's target at tick 240. Inspection excludes the join and applying it fails before saving. To proceed, replace the courtesy list with just the marks to retain and review the new hash. The bracket at 480 and the after-grace follow held across staves.

ES · Al dividir early se divide también held. Unir eliminaría el destino de la accidental entre paréntesis en el tick 240. Se excluye la unión y se bloquea el guardado. Conserve las demás indicaciones al reemplazar la lista y revise el hash nuevo. Los corchetes en 480 y la nota de adorno posterior siguen a held al cambiar de pentagrama.

ZH · 拆分 early 也会拆分同一和弦的 held。合并将移除第 240 Tick 圆括号变音记号的目标，因此检查时排除此操作，执行时拒绝保存。如需合并，请用要保留的记号替换列表并重新检查哈希。第 480 Tick 的方括号记号和后倚音随 held 移至另一谱表。

- SDK · `SDK.INVALID_ARGUMENT` · `/notation/events` · `Missing courtesy accidental target for held at bar:0, offset 240 ticks.`
- Python example · `inspect-ties` → `excluded[].reason` · `join-note` → `error` · `COURTESY_ANCHOR_CONFLICT`

~~~sh
node tools/check_partial_chord_anchors.mjs sdk/typescript python sdk/python/src
~~~

Windows x64 · Node 24.19.0 · CPython 3.12.14 · 2 voices × 2 openings × 2 pitch orders × 2 selection targets

<a id="courtesy-rebar"></a>

## Meter edits and courtesy signs / 拍子変更と注意喚起の臨時記号 / Compás y accidentales de cortesía / 拍号与提示性变音记号

[TypeScript + Python · 48 cases](../../../../../../tools/check_courtesy_rebar.mjs) · develop · OSTF Core 6.0.0 · 480 PPQ

| Pickup (ticks) | Source Tick | Measure (0-based) | Offset (ticks) | Result |
|---|---:|---:|---:|---|
| 480 | 480 | 1 | 0 | original |
| 960 | 480 | 0 | 480 | retained |
| 720 | 480 | 0 | 480 | rejected without a continuation |
| 720 | 480 | 0 | 480 | retained with a prior manual split at tick 480 |

JA · 音符の開始と終了を固定して弱起を延ばすと、480 Tick の記号は新しい小節頭に移らず、同じ音符IDの同じ演奏位置に残ります。タイの継続音が消える場合は保存前に停止します。記号が必要な場合は拍子変更の前に元の位置で手動分割を指定してください。720 Tick の例では[操作順と連桁](#beam-rebar)も確認できます。

EN · With playback gates fixed, the sign stays on the same note ID at tick 480. If that continuation disappears, the edit fails. To keep the sign, explicitly split at its original position before changing meter. See [beam grouping after a pickup edit](#beam-rebar).

ES · Si se mantienen los tiempos de la nota, el signo permanece en el mismo ID y tick 480. Si desaparece la continuación, se rechaza la edición. Para conservar el signo, divida la nota en esa posición antes de cambiar el compás. Consulte [las barras al editar la anacrusa](#beam-rebar).

ZH · 保持音符起止位置时，记号仍附在同一音符 ID 的第 480 Tick。若延音线的后续音消失，编辑会被拒绝。要保留记号，请先在原位置手动拆分，再改拍号。参见[弱起编辑与符杠](#beam-rebar)。

~~~sh
node tools/check_courtesy_rebar.mjs sdk/typescript python sdk/python/src
~~~

Windows x64 · Node 24.19.0 · CPython 3.12.14 · 36 exact round trips / 12 missing continuations / 4 additional truncation checks · `SDK.INVALID_ARGUMENT` · `/notation/events`

<a id="beam-rebar"></a>

## Pickup edits and beams / 弱起の長さと連桁 / Anacrusa y barras / 弱起与符杠

[TypeScript + Python · check_beam_rebar.mjs](../../../../../../tools/check_beam_rebar.mjs) · develop · 480 PPQ

| Source Tick | 0–240 | 240–480 | 480–720 | 720 |
|---|---|---|---|---|
| Split → resize | eighth | beam start | beam end | barline |
| Resize → split | eighth | beam start | beam end | barline |

JA · 4/4拍子で弱起を480から720 Tickに延ばし、両声部の持続音を480 Tickで手動分割します。どちらを先に行っても、240 Tickと480 Tickから始まる八分音符は同じ連桁に入ります。分割を含むスコアで拍の区切りを変えると、元の拍内の主連桁の切れ目を声部とSource Tickで引き継ぎます。切れ目を新しい小節線と区別して保持できない場合は変更を止めます。

EN · In 4/4, extend a pickup from 480 to 720 ticks and split both held notes at tick 480. Either order beams the eighths starting at 240 and 480 together. When the beat grid changes with manual splits present, existing within-beat primary breaks follow voice and Source Tick. A break that would be indistinguishable from the new barline blocks the edit.

ES · En 4/4, alargue la anacrusa de 480 a 720 ticks y divida las notas sostenidas de ambas voces en el tick 480. En ambos órdenes se unen las corcheas que empiezan en 240 y 480. Con divisiones manuales, las separaciones de barra primaria dentro del pulso siguen la voz y el Source Tick. Si una separación coincide con la nueva línea de compás y no se puede conservar, se rechaza el cambio.

ZH · 在 4/4 拍中将弱起从 480 延长至 720 Tick，并在 480 Tick 拆分两个声部的长音。两种顺序都会把始于 240 和 480 Tick 的八分音符连在一起。有手动拆分时，改变拍组会按声部和 Source Tick 保留拍内主符杠断点。如果断点与新小节线重合而无法单独保留，则拒绝编辑。

~~~sh
node tools/check_beam_rebar.mjs sdk/typescript python sdk/python/src
~~~

Windows x64 · Node 24.19.0 · CPython 3.12.14 · 16 exact reversals · 4 conflicts

`SDK.INVALID_ARGUMENT` · `/notation/spans` · `Cannot retain primary beam break in lower-voice at Source Tick 720.`

<a id="beam-regroup"></a>

## Regrouping 5/8 and 7/8 / 変拍子の連桁 / Reagrupar 5/8 y 7/8 / 变拍号符杠重组

[TypeScript + Python · check_beam_regroup.mjs](../../../../../../tools/check_beam_regroup.mjs) · [MusicXML · test_regroup_existing_eighth_beams](../../../../../../sdk/python/tests/test_musicxml_export.py) · develop · 480 PPQ

| 5/8 | Source Tick · beam groups |
|---|---|
| 3+2 | [0, 240, 480] [720, 960] |
| 2+3 | [0, 240] [480, 720, 960] |
| 2+3 · break at 240 | 0 · 240 · [480, 720, 960] |

JA · 5/8の3+2を2+3に変えると、後半の3音がつながります。7/8では2+2+3、2+3+2、3+2+2の間で変更できます。小節線を動かさず、元のスコアに主連桁がある場合は、手動分割がなくても新しい拍に合わせて組み直します。元の拍内の切れ目は声部とSource Tickで保持します。切れ目が新しい拍の境界と重なる場合は変更前に手動の指定を見直してください。連桁も手動分割もない場合は連桁を追加しません。

EN · Switch 5/8 between 3+2 and 2+3 or 7/8 between 2+2+3, 2+3+2 and 3+2+2. With unchanged barlines and existing primary beams, the new beats guide grouping even without manual splits. Within-beat breaks follow voice and Source Tick. Review any break that coincides with a new beat boundary before retrying. A score without beams or manual splits stays unbeamed.

ES · Cambie entre 3+2 y 2+3 en 5/8 o entre 2+2+3, 2+3+2 y 3+2+2 en 7/8. Con compases de igual duración y barras primarias existentes, las barras siguen los pulsos nuevos incluso sin divisiones manuales. Las separaciones internas conservan voz y Source Tick. Revise las que coincidan con el inicio de un nuevo pulso. Si no hay barras ni divisiones manuales no se añaden barras.

ZH · 5/8 可在 3+2 与 2+3 间切换，7/8 可在 2+2+3、2+3+2 和 3+2+2 间切换。小节线不变且已有主符杠时，即使没有手动拆分，也按新拍组重排。拍内断点按声部和 Source Tick 保留。若断点与新拍组边界重合，请先检查断点。没有符杠和手动拆分的谱面不会自动添加符杠。

~~~sh
node tools/check_beam_regroup.mjs sdk/typescript python sdk/python/src
~~~

Windows x64 · Node 24.19.0 · CPython 3.12.14 · 64 exact reversals · 40 conflicts (`SDK.INVALID_ARGUMENT`, `/notation/spans`) · [MusicXML 4.0 XSD + Verovio 5.6.0](../musicxml-playback/roundtrip.md#pickup-reader) · 16 eighth-note cases
