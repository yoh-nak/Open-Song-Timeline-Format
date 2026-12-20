# OSTF 6.0.0 · offline-singing/0.2 · ひゅうー · C4 → G4 → F4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/palatal-rise.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/palatal-rise.md) [![Español](../../../../../images/nav/lang-es.svg)](palatal-rise.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/palatal-rise.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/palatal-rise.md)

[Español](#es)


[歌声のブラインド試聴 / Blind listening / Escucha a ciegas / 歌声盲听](blind-turn.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Phrase](carry-arrival.md) · [Palatal flow](palatal-flow.md) · [Entry](settle-entry.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_palatal_rise.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_palatal_rise.py opening-demo
```

```text
opening.ostf · 48 kHz · PCM 24000 + 208800 frames + 480 tail
frame  33600          36000         37536              42000     48000
         ç ──────────── ɯ ═══════════│───────────────── ɯ ─────── ɯ
                         C4          +32 ms             G4        F4
compact                  u                              u         u
*-lead-ab.wav · *-duet-ab.wav
A 0–4.36 s (C4 0.250 s)   | 0.50 s |   B 4.86–9.22 s (C4 5.110 s)
```

| measurements.json | peak − body (dB) A → B | peak − minimum (dB) A → B | estimated C4 (Hz) A → B |
|---|---:|---:|---:|
| extended | 2.62 → 0.48 | 3.04 → 0.92 | 261.91 → 261.84 |
| compact | 2.42 → 0.64 | 2.75 → 0.97 | 261.89 → 261.84 |
| compact-wide | 2.68 → 0.47 | 3.13 → 0.93 | 261.88 → 261.82 |

<a id="ja"></a>
## 日本語

新しい出力先を指定し、音量をそろえた主旋律と二声で「ひゅ」の出だしが強く飛び出すか、子音が聞き取れるかを比べます。B は主旋律に `--palatal-rise` を追加。既存の `--palatal-flow` と `--settle-entry` が必要です。口蓋音から /ɯ/ または /u/ に開くとき、10～22 ms の RMS が32～48 ms より0.45 dB を超えて強ければ、冒頭32 ms を最大3 dB 抑えます。100 ms 以下の母音とピッチカーブ付きの音は対象外です。

表は音量合わせ前の PCM を10 ms のハン窓で1 ms ごとに測定。10～25 ms の最大値と、37～50 ms の平均値および25～40 ms の最小値との差です。3設定×11音高のうち21条件で突出が減り、A4以上で試した12条件は同一波形でした。途中再開と編集後の差分合成が全体合成と一致。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Use a new directory. Compare the initial accent and clarity of ひゅ in the level-matched lead and duet. B adds only `--palatal-rise` to the lead, requiring `--palatal-flow` and `--settle-entry`. During a palatal opening into /ɯ/ or /u/, if RMS at 10–22 ms exceeds 32–48 ms by more than 0.45 dB, attenuate the first 32 ms by up to 3 dB. Curved notes and vowels of 100 ms or less are excluded.

Before matching, measure 10 ms Hann windows every millisecond. Subtract the mean level at 37–50 ms and the minimum at 25–40 ms from the peak at 10–25 ms. Of three profiles × eleven pitches, 21 reduced the excess and the 12 tested at or above A4 were byte-identical. Resumed and incremental renders matched full output. Listening and intelligibility remain unassessed.

<a id="es"></a>
## Español

Usa un directorio nuevo. Compara el acento inicial y la claridad de ひゅ en la voz principal y el dúo con niveles igualados. B añade solo `--palatal-rise` a la voz principal. Requiere `--palatal-flow` y `--settle-entry`. Al abrir hacia /ɯ/ o /u/ tras una palatal, si el RMS de 10–22 ms supera al de 32–48 ms en más de 0,45 dB, se atenúan los primeros 32 ms hasta 3 dB. Se excluyen notas con curva y vocales de 100 ms o menos.

Antes de igualar niveles se usan ventanas de Hann de 10 ms cada milisegundo. Al máximo de 10–25 ms se le resta la media de 37–50 ms o el mínimo de 25–40 ms. En 21 de 33 casos se redujo el exceso y los 12 probados desde A4 quedaron idénticos. La reanudación y la síntesis parcial coincidieron con la completa. Faltan la escucha y la evaluación de la claridad.

<a id="zh"></a>
## 简体中文

请选择新目录。在电平匹配的独唱和二重唱中比较「ひゅ」起音是否突出、辅音是否清晰。B 仅在主旋律增加 `--palatal-rise`，需要 `--palatal-flow` 和 `--settle-entry`。从腭音过渡到 /ɯ/ 或 /u/ 时，如果 10–22 ms 的 RMS 比 32–48 ms 高出 0.45 dB 以上，则将前 32 ms 最多衰减 3 dB。带音高曲线的音符和不超过 100 ms 的元音不参与处理。

匹配电平前，每毫秒用 10 ms 的汉恩窗测量一次。从 10–25 ms 的峰值分别减去 37–50 ms 的均值和 25–40 ms 的最小值。33 种情况中有 21 种的突出程度降低，测试的 A4 及以上 12 种波形完全一致。断点续算和增量合成与完整合成一致。尚未试听，未评估自然度和清晰度。
