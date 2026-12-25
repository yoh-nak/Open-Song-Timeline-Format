# Chords and voices · 和音・複声部などの記譜

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/notation-melody/voices.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/notation-melody/voices.md) [![Español](../../../../../images/nav/lang-es.svg)](voices.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/notation-melody/voices.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/notation-melody/voices.md)


[English](#voices) · [日本語](#voices.ja) · [Español](#voices.es) · [简体中文](#voices.zh)

<a id="voices"></a>
## Stable scope

Change one chord without moving the bass. Submit both complete lists and the exact prior output. Omit the lower voice only for a single voice. An empty list silences that voice. Review the returned candidate before saving. Notes in one chord share start and end ticks and have distinct pitches. Voices may overlap, cross or play in unison. IDs must be unique across both.

<a id="voices.ja"></a>
## 安定範囲

低音を保ったまま上声の和音を差し替えます。直前に生成したスコアのバイト列と、変更しない声部を含む両方の音符一覧を渡します。下声の省略は単声の場合だけです。空の一覧を渡すとその声部が休符になります。戻り値を確認してから保存します。同じ和音の各音は開始と終了をそろえ、音高を重複させません。異なる声部では音域の交差や同音の重なりが可能です。音符 ID は両声部を通して一意にします。

<a id="voices.es"></a>
## Alcance estable

Para cambiar el acorde sin mover el bajo, entregue ambas listas completas junto con los bytes originales. Omita la voz inferior solo para una voz única. Una lista vacía escribe silencios. Revise el resultado antes de guardarlo. Cada acorde reúne alturas distintas con igual inicio y fin. Las voces pueden cruzarse o sonar al unísono. Use identificadores únicos entre ambas voces.

<a id="voices.zh"></a>
## 稳定范围

保留低音并替换上声部和弦时，请传入上次生成的原始字节和两个声部的完整音符列表。仅单声部可省略下声部。空列表将该声部改为休止符。保存前请检查结果。和弦各音起止一致且音高不同。不同声部可以交叉或同度重叠。两个声部间的音符 ID 必须唯一。

Machine-assisted translations · 翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~text
Source Tick    1200   1440      1920      2400    2640
Upper                   [60 61 62 ~ 60 61 62)
Lower           [48 49            ~ 48 49           )
                                  ↑ bar 2
~~~

| Contract / 契約 / Contrato / 约定 | Stable values |
|---|---|
| TypeScript | `stageNotationMelody(measureCount, notes, source?, allowChords?, lowerVoice?, dotted?, tuplets?, meters?, pickupTicks?) → ByteSequence` |
| Python | `stage_notation_melody(measure_count, notes, source=None, *, allow_chords=False, lower_voice=None, dotted=None, tuplets=None, meters=None, pickup_ticks=None) → ByteSequence` |
| Voices / 声部 / Voces / 声部 | 1 staff, 1–2 voices, 0–512 notes per voice, MIDI 0–127, 1–64 measures, PPQ 480 |
| Chord / 和音 / Acorde / 和弦 | 2–8 simultaneous notes per voice with chord mode enabled. No overlap within a voice outside a chord. |
| Meter / 拍子 / Compás / 拍号 | 3/4, 4/4, 5/8, 6/8, 7/8, 9/8, 12/8. Ordered changes from measure index 0. Eighth-note groups of 2 or 3 must sum to the numerator. |
| Rhythm / 音価 / Ritmo / 节奏 | 240 ticks, 120 with dotted mode. Triplets and quintuplets divide one complete 480-tick beat in 3/4 or 4/4 on melody or lower. [Additional develop placements](#grouped-tuplets). Pickup in multiples of 240 shorter than bar 1. |
| `SDK.INVALID_ARGUMENT` | Duplicate ID, bad placement, incompatible chord, invalid meter, pickup or tuplet |
| `SDK.UNSUPPORTED_FORMAT` | Missing lower list for a two-voice source, disabled chord mode on a chord source, or unsupported score structure |
| Outside / 対象外 / Fuera / 不包含 | Arbitrary OSTF, piano cross-staff writing, OSTFP, nested tuplets, layout, rendering, DAW integration |

~~~javascript
import { stageNotationMelody } from "ostf-sdk-development/core";
const notes = (pitches, id, startTick, endTickExclusive) =>
  pitches.map((pitch, i) => ({ id: id+i, pitch, startTick, endTickExclusive }));
const bass = notes([48,49], "l", 1200, 2640);
const before = stageNotationMelody(2, notes([60,61,62], "u", 1440, 2400), undefined, true, bass);
const after = stageNotationMelody(2, notes([72,73,74], "u", 1440, 2400), before.copyBytes(), true, bass);
~~~

~~~python
from ostf_sdk.core import CoreNotePlacement, stage_notation_melody
def notes(pitches, prefix, start, end):
    return [CoreNotePlacement(prefix + str(i), start, end, p) for i, p in enumerate(pitches)]
bass = notes([48,49], "l", 1200, 2640)
before = stage_notation_melody(2, notes([60,61,62], "u", 1440, 2400), allow_chords=True, lower_voice=bass)
after = stage_notation_melody(2, notes([72,73,74], "u", 1440, 2400), before.copy_bytes(),
                              allow_chords=True, lower_voice=bass)
~~~

[Compatibility test](../../../../../../tools/check_notation_voices.mjs) · [Single voice and ID rules](stable.md) · [Published 1.1.27 hashes](../../../../../releases/receipts/SDK-1.1.27.json)

Run `node tools/check_notation_voices.mjs sdk/typescript python sdk/python/src` after compiling TypeScript.
Windows x64, Node 24.19.0 and CPython 3.12.14. Use the installed package paths and append `--sdk-1.1.27` for the 72 published cases. Develop runs 117 cases, including one intentional change to the old rejection set (see below). The test compares score hashes and diagnostic codes, checks note gates, written pitches, stems, rest coverage, ties and meter positions, and reverses four edits. No signature or file migration is required.

<a id="grouped-tuplets"></a>

## Tuplets in grouped meters / 変拍子の連符 / Grupos irregulares / 分组拍号中的连音

[TypeScript · tuplets.mjs](../../../../../../examples/sdk/notation-melody/tuplets.mjs) · [Python · tuplets.py](../../../../../../examples/sdk/notation-melody/tuplets.py) · [Comparison · 比較試験](../../../../../../tools/check_grouped_tuplets.mjs)

EN · Development SDKs accept triplets and quintuplets in complete two-eighth groups of full 5/8, 6/8, 7/8, 9/8 and 12/8 bars. Pass the absolute group start in Source Ticks. Three-eighth groups, pickups and shortened eighth-meter bars are excluded. In default 6/8 both groups have three eighths. Specify [2, 2, 2] only if that grouping is intended. Published 1.1.27 rejects the new placement.

JA · 開発版では、5/8・6/8・7/8・9/8・12/8 の通常の長さの小節で、八分音符2個分のまとまりに3連符・5連符を置けます。まとまりの先頭を絶対 Source Tick で指定します。八分音符3個分のまとまり、弱起、分母が8の短縮小節は対象外です。通常の6/8は3＋3なので、2＋2＋2と記譜する場合に限り [2, 2, 2] を指定します。公開版1.1.27では新しい配置は使えません。

ES · En develop se admiten tresillos y quintillos en grupos de dos corcheas de compases completos de 5/8, 6/8, 7/8, 9/8 y 12/8. Indique el inicio absoluto en Source Ticks. Se excluyen grupos de tres, anacrusas y compases abreviados de denominador 8. El 6/8 habitual agrupa 3+3. La versión 1.1.27 rechaza estas posiciones.

ZH · 开发版支持在完整的 5/8、6/8、7/8、9/8、12/8 小节中，把三连音或五连音放在两个八分音符组成的拍组内。用绝对 Source Tick 指定拍组起点。三个八分音符组成的拍组、弱起和分母为 8 的缩短小节不适用。默认 6/8 按 3+3 分组。公开版 1.1.27 不支持这些新位置。

~~~text
5/8 (3+2)   0 ─────────────── 720 ─────────────── 1200
3           ·                 720   880   1040   │
5           ·                 720 816 912 1008 1104 │
~~~

| Score / スコア | Group start / 拍の先頭 | Triplet break / 3連符の切れ目 | Quintuplet break / 5連符の切れ目 |
|---|---:|---:|---:|
| 480-tick pickup → 5/8 (3+2) | 1200 | 1360 | 1296 |
| → 7/8 (2+3+2) | 2880 | 3040 | 2976 |

Run `node tools/check_grouped_tuplets.mjs sdk/typescript PYTHON sdk/python/src` after building TypeScript. Replace PYTHON with the interpreter path. Windows x64, Node 24.19.0 and CPython 3.12.14. The two SDKs matched on 118 written and split scores and rejected 76 placements in groups of three. / TypeScript のビルド後に PYTHON を実行ファイルのパスに置き換えて実行します。両 SDK で118通りの分割前後のバイト一致と完全復元、76通りの対象外指定の拒否を確認しました。

<a id="partial-chord"></a>

## Partial chord ties / 和音の一部をタイでつなぐ / Ligaduras parciales / 和弦中部分音的延音线

[MusicXML 4.0 · partial-chord.musicxml](../../../../../../examples/sdk/musicxml-playback/partial-chord.musicxml) · OSTF Core 6.0.0 · TypeScript / Python (develop)

| Source Tick | 480–720 | 720–960 | 960–1200 |
|---|---|---|---|
| 1 · C4 | C4 | — | — |
| 1 · E4 | E4 → | E4 | E4 |
| 2 · E4 | E4 → | E4 | — |

**JA** 弱起の終わりで上声のC4だけを離します。上下のE4はそれぞれ1200、960 Tickまで続きます。和音は同じ位置から始め、早く離す音の終了位置を小節線に合わせます。最後の音が終わるまで同じ声部に別の音を入れると `SDK.INVALID_ARGUMENT` になります。公開版1.1.27で編集する場合は和音の終了位置をそろえる必要があります。開発版では音ごとの長さをOSTFに保存します。

**EN** Release only C4 at the pickup boundary. The two E4s sustain independently until ticks 1200 and 960. Chord members start together. Early releases must land on barlines. A new attack in the same voice before the final release returns `SDK.INVALID_ARGUMENT`. Published SDK 1.1.27 requires equal releases. Develop keeps each original gate in OSTF.

**ES** Al terminar la anacrusa se suelta solo el do4. Los dos mi4 se prolongan hasta los ticks 1200 y 960. Las notas del acorde empiezan juntas y las salidas anticipadas coinciden con barras de compás. Un nuevo ataque en la misma voz antes del último final devuelve `SDK.INVALID_ARGUMENT`. El SDK 1.1.27 exige finales iguales. Develop conserva cada duración en OSTF.

**ZH** 弱起结束时只释放 C4。两个 E4 分别持续到第 1200 和 960 Tick。和弦各音须同时起音，提前结束的音须在小节线上结束。同声部在最后一个音结束前再次起音会返回 `SDK.INVALID_ARGUMENT`。已发布的 SDK 1.1.27 要求同时结束，开发版将每个音的时长保存在 OSTF 中。

~~~javascript
import { stageNotationMelody } from "ostf-sdk-development/core";
const n = (id, endTickExclusive, pitch) => ({ id, startTick: 480, endTickExclusive, pitch });
const score = stageNotationMelody(2, [n("a",720,60), n("b",1200,64)], undefined, true,
  [n("c",960,64)], undefined, undefined, undefined, 720).copyBytes();
~~~

~~~python
from ostf_sdk import CoreNotePlacement as N, stage_notation_melody
score = stage_notation_melody(2, [N("a",480,720,60), N("b",480,1200,64)],
    lower_voice=[N("c",480,960,64)], allow_chords=True, pickup_ticks=720).copy_bytes()
~~~

Windows x64 · Node 24.19.0 / CPython 3.12.14 · [117 cases](../../../../../../tools/check_notation_voices.mjs) · [28 MusicXML cases](../../../../../../sdk/python/tests/test_musicxml_export.py) · [XSD 4.0 + Verovio 5.6.0](../musicxml-playback/roundtrip.md#pickup-reader)
