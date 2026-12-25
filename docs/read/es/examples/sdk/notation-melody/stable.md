# Melody notation · 旋律の記譜

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/notation-melody/stable.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/notation-melody/stable.md) [![Español](../../../../../images/nav/lang-es.svg)](stable.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/notation-melody/stable.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/notation-melody/stable.md)


[English](#melody) · [日本語](#melody.ja) · [Español](#melody.es) · [简体中文](#melody.zh)

<a id="melody"></a>
## Stable single voice

Create a candidate or replace the entire note list in an exact prior output of this subset. Review the returned bytes before saving. An empty list writes rests. A sustained note across a barline keeps one playback ID and two tied written notes in the example below. The source stays unchanged.

<a id="melody.ja"></a>
## 単旋律の安定範囲

新しいスコアを作るか、この範囲で生成した元のバイト列を渡して音符一覧を丸ごと差し替えます。戻り値を確認してから保存します。空の一覧にすると全小節が休符になります。下の例では小節線をまたぐ音をタイで結び、再生用の音符は同じ ID の1音に保ちます。元のスコアは変更しません。

<a id="melody.es"></a>
## Una voz estable

Cree una propuesta o sustituya la lista completa en los bytes exactos de una salida anterior de este alcance. Revise el resultado antes de guardar. Una lista vacía produce silencios. En el ejemplo dos notas ligadas comparten una nota de reproducción. Se conserva el original.

<a id="melody.zh"></a>
## 单声部稳定范围

创建候选乐谱，或传入本范围内生成的原始字节并替换完整音符列表。检查结果后再保存。空列表生成休止符。下例中跨小节的两个音符用延音线连接，播放时保留同一 ID 的一个音符。原始数据保持不变。

Machine-assisted translations · 機械翻訳補助あり · Traducción asistida · 机器辅助翻译

| Contract / 契約 / Contrato / 约定 | Value |
|---|---|
| TypeScript | `stageNotationMelody(measureCount, notes, source?) → ByteSequence` |
| Python | `stage_notation_melody(measure_count, notes, source=None) → ByteSequence` |
| Bars / 小節 / Compases / 小节 | 1–64, 4/4, PPQ 480, 1920 ticks per bar |
| Notes / 音符 / Notas / 音符 | 0–512, MIDI 0–127, unique ASCII IDs matching `[A-Za-z0-9][A-Za-z0-9._:-]{0,95}` |
| Source Tick | 0 ≤ start < end ≤ 1920 × bars, end exclusive, multiples of 240, no overlaps |
| `SDK.INVALID_ARGUMENT` | Invalid placements, IDs, grid, count or overlap |
| `SDK.UNSUPPORTED_FORMAT` | Valid JSON with unrecognized additions or changed serialization. Keep the original bytes. |
| Excluded / 対象外 / Fuera de alcance / 不包含 | [Separate stable contract for chords, voices and meter options](voices.md). Arbitrary OSTF, OSTFP and layout remain outside this scope. |

```text
Source Tick         1440        1920        2400
Playback  held        [=======================)
Notation              quarter  ~ | quarter
```

[TypeScript](../../../../../../examples/sdk/notation-melody/edit.mjs) · [Python](../../../../../../examples/sdk/notation-melody/edit.py) · [SDK scope](../../../../../../sdk/SCOPE.json) · [1.1.27 hashes](../../../../../releases/receipts/SDK-1.1.27.json)

[Compatibility check](../../../../../../tools/check_notation_melody.mjs) from the repository root with the npm package directory, Python executable and directory containing `ostf_sdk`. The standard SDK distribution check runs it automatically.

```sh
node tools/check_notation_melody.mjs sdk/typescript python sdk/python/src
```

Windows x64, Node 24.19.0 and CPython 3.12.14. Published 1.1.27 packages and development sources passed 159 cases each, including all 136 eighth-grid intervals in two bars. The test checks rests, bar boundaries, tie endpoints, playback gates, replacement, exact reopening, source preservation and diagnostic codes. The digest pins ordered output hashes and rejection codes. Review any drift against 1.1.27 before updating it. No DAW or engraving engine was tested. No migration or signature change is required.
