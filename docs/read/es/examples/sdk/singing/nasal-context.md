# ん · ン · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/nasal-context.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/nasal-context.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-context.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/nasal-context.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/nasal-context.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_nasal_context.py) · [ɴ → ɴ → ɴ](../../../../../../examples/sdk/singing/check_nasal_split.py) · [IPA ɴ](nasal.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_nasal_context.py build/nasal-context24
python -X utf8 examples/sdk/singing/check_nasal_split.py build/nasal-split24
```

```text
walk.ostf     ぎ    ん   が   の    さ    ん   ぽ   だ
                    ↘ ɡ                   ↘ p
frames        [13080,15000)         [58080,60000)
warm ΔPCM         1877                  1858
bright ΔPCM       1861                  1865
```

```text
split.ostf      7500               13500    14250   15000
frame           |─────── ɴ ──────────|── ɴ ───|── ɴ ──| ɡ
blend                         13080├──────────────────┘
rising.ostf     65                   68       71
warm / bright   ΔPCM = 0 / 120000 × 3  (65 → 65 → 65)
```

## en

Compare warm-fixed.wav (explicit IPA ɴ) with warm.wav (automatic kana), or the bright pair. Each WAV targets RMS 3000. Counts show changed samples before normalization. Only the last third of the continuous nasal, capped at 80 ms, blends toward a lip closure before p/b/m or a velar closure before k/ɡ. Rests and track boundaries stop the effect. With one alignment, three same-pitch subdivisions matched the unsplit PCM exactly in both timbres. Splitting alone reused the audio. Compare the constant pitch in warm-split.wav with two rising steps in warm-rising.wav. Pitch changes retain the shared blend clock. Tested at fixed tempo. No listening or DAW test.

## ja

「銀河の散歩だ」の warm-fixed.wav（明示IPA ɴ）と warm.wav（かなから生成）、または bright の組を比較できます。各WAVの目標実効値は3000です。表は音量調整前の差分サンプル数です。連続する撥音全体の末尾3分の1、最長80ミリ秒だけ、p/b/m の前では両唇、k/ɡ の前では軟口蓋を閉じる響きに近づけます。休符と声部を越えません。同じ歌詞割り当てのまま同じ高さで3通りに分割しても、両声質で未分割の波形と完全一致し、再合成は不要でした。warm-split.wav は同じ高さ、warm-rising.wav は3半音ずつ上行します。高さが変わっても響きの変化は分割前と同じ時間幅です。一定テンポで検証し、試聴と実DAWは未検証です。

## es

Compare warm-fixed.wav (AFI ɴ explícito) con warm.wav (kana automático) o el par bright. Cada WAV apunta a un valor eficaz de 3000. La tabla cuenta muestras distintas antes de normalizar. Solo el último tercio de la nasal continua, hasta 80 ms, se acerca al cierre bilabial ante p/b/m o velar ante k/ɡ. Se detiene en pausas y cambios de pista. Con una sola asignación, tres divisiones sin cambio de altura conservaron el PCM exacto en ambos timbres y se reutilizó el audio. Compare warm-split.wav con los dos ascensos de tres semitonos de warm-rising.wav. La transición conserva su duración. Prueba a tempo fijo. Sin escucha ni DAW.

## zh

对比 warm-fixed.wav（显式 IPA ɴ）和 warm.wav（假名自动生成），也可使用 bright 组。各 WAV 的目标均方根为 3000。表中为归一化前不同的采样点数。仅在连续鼻音的末尾三分之一内（最长 80 毫秒），在 p/b/m 前渐变到双唇闭合音色，在 k/ɡ 前渐变到软腭闭合音色。不跨休止或音轨。同一歌词分配下，三种同音高拆分在两种音色中均与原始 PCM 完全一致，可复用音频。对比同音高的 warm-split.wav 和两次上行三个半音的 warm-rising.wav，过渡时长保持不变。本例采用固定速度，未试听或验证实际 DAW。

Machine-assisted translations · 机器辅助翻译 · Traducciones asistidas · 機械翻訳補助
