# Chords and voices · 和音・複声部などの記譜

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
| Rhythm / 音価 / Ritmo / 节奏 | 240 ticks, 120 with dotted mode. Triplets and quintuplets divide one complete 480-tick beat in 3/4 or 4/4 on melody or lower. Pickup in multiples of 240 shorter than bar 1. |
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

[Compatibility test](../../../tools/check_notation_voices.mjs) · [Single voice and ID rules](stable.md) · [Published 1.1.27 hashes](../../../docs/releases/receipts/SDK-1.1.27.json)

Run `node tools/check_notation_voices.mjs sdk/typescript python sdk/python/src` after compiling TypeScript.
Windows x64, Node 24.19.0 and CPython 3.12.14. Both published 1.1.27 packages and development sources passed 72 cases. The test compares score hashes and diagnostic codes, checks note gates, written pitches, stems, rest coverage, ties and meter positions, and reverses four edits. No signature or file migration is required.
