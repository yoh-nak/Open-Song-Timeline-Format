# OSTF 6.0.0 · offline-singing/0.2 · --sibilant + --close-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](s-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-entry.md)

[Español](#es)


[子音長と歌い出し / Consonant length and attack / Duración consonántica y ataque / 辅音时长与起音](fricative-level.md)

[共鳴と音程変化 / Resonance and bends / Resonancia y afinación / 共鸣与滑音](s-resonance.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_s_entry.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [After rests](voiced-entry.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_entry.py si-demo
```

```text
si.ostf (48 kHz)   あ       sí       sí       sí       sí
/s/ frame          —        34800    57000    81000    105000
vowel frame        24000    36000    60000    84000    108000
lead MIDI          64       69       76       79       81
harmony MIDI       52       57       64       67       69
*-ab.wav           A  |  500 ms  |  B (-sentry2/1)
```

| si.ostf · RMS (10–20 ms) − RMS (100–140 ms) | MIDI | A (dB) | B (dB) |
|---|---:|---:|---:|
| extended | 79 | −0.30 | +0.89 |
| extended | 81 | −3.21 | −0.19 |
| compact-wide | 79 | −0.02 | +0.50 |
| compact-wide | 81 | −2.56 | +0.10 |

| measurements.json · register · /s/ 50 ms + /i/ 300 ms · MIDI 72–86 | mean absolute gap A → B (dB) | larger absolute gap (MIDI) |
|---|---:|---|
| extended | 2.26 → 1.25 | — |
| compact-wide | 2.66 → 1.56 | — |

<a id="ja"></a>
## 日本語

/s/ の長さに合わせて高い /i/ の基本波の補強を早めます。新しいフォルダーを指定し、主旋律の全体RMSを合わせた A、B の順で最後の2音を比較してください。表は母音の冒頭と持続部の音量差です。MIDI 81 では差が縮まり、79 では冒頭が強くなりました。子音は音量調整前のPCMで一致しました。日本語とスペイン語の明示IPAを使った例で、聞き取りやすさと自然さは未評価です。

<a id="en"></a>
## English

The /s/ duration controls how early the high /i/ fundamental receives support. Use a new directory and compare the final two notes of the RMS-matched lead in A then B. The table compares vowel onset with sustain. The gap narrowed at MIDI 81 and the attack became louder at 79. Consonant PCM matched before level adjustment. This example uses explicit IPA for Japanese and Spanish. Intelligibility and naturalness remain untested.

<a id="es"></a>
## Español

La duración de /s/ regula el adelanto del refuerzo de la fundamental de /i/ aguda. Use una carpeta nueva y compare las dos últimas notas de la voz principal en A y B con RMS igualado. La tabla compara ataque y sostén. La diferencia se redujo en MIDI 81 y el ataque ganó intensidad en 79. El PCM de las consonantes coincidió antes del ajuste. El ejemplo usa IPA explícito para japonés y español. Quedan por evaluar la inteligibilidad y la naturalidad.

<a id="zh"></a>
## 简体中文

根据 /s/ 的时长提前增强高音 /i/ 的基频。指定新目录，按 A、B 顺序比较整体 RMS 匹配后主旋律的最后两个音。表中比较元音起音和持续段的电平。MIDI 81 的差距缩小，79 的起音更强。调整音量前的辅音 PCM 完全一致。示例使用日语和西班牙语的显式 IPA，尚未评估清晰度和自然度。
