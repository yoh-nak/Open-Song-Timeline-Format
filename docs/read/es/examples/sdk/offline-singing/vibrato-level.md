# Offline singing 0.2 · --glottal --vibrato --vibrato-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vibrato-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vibrato-level.md) [![Español](../../../../../images/nav/lang-es.svg)](vibrato-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vibrato-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vibrato-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vibrato_level.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ねえ、きみに」の「み」で、高い「い」を伸ばすときの音量に注目してください。extended-control.wav と extended.wav、compact-control.wav と compact.wav は、それぞれ同じスコアから作った主旋律の実効値をそろえています。二声版は extended/mix.wav と compact/mix.wav です。

長い母音のビブラート中に、音量の短期平均と長期平均の差が0.22 dBを超えた分を最大1.4 dB補正します。フレーズの強弱を付ける前に処理し、ピッチカーブがある音は対象外です。下表は音量調整前の主旋律で測った振れ幅です。自然さの試聴評価は未実施です。

<a id="en"></a>
## English

Listen to the high /i/ in み in ねえ、きみに. Compare extended-control.wav with extended.wav and compact-control.wav with compact.wav. Each lead pair uses the same score with matched RMS. Both parts are in extended/mix.wav and compact/mix.wav.

During sustained vibrato, correct part of the short versus long term power difference above 0.22 dB, capped at 1.4 dB. The correction precedes phrase dynamics and skips notes with pitch curves. The table reports peak-to-peak level variation before RMS matching. Perceived naturalness remains untested.

<a id="es"></a>
## Español

Escuche la /i/ aguda de み en ねえ、きみに. Compare extended-control.wav con extended.wav y compact-control.wav con compact.wav. Cada par usa la misma partitura y el mismo nivel RMS. Las dos voces están en extended/mix.wav y compact/mix.wav.

Durante el vibrato sostenido se compensa parte de la diferencia de potencia a corto y largo plazo que supera 0,22 dB, con un límite de 1,4 dB. El ajuste precede a la dinámica de frase y excluye las notas con curvas de tono. La tabla muestra la variación de nivel entre el máximo y el mínimo antes de igualar el RMS. Falta evaluar la naturalidad de oído.

<a id="zh"></a>
## 简体中文

请听「ねえ、きみに」中「み」的高音 /i/。对比 extended-control.wav 和 extended.wav、compact-control.wav 和 compact.wav。每组主唱使用相同的乐谱，RMS 已对齐。双声部音频为 extended/mix.wav 和 compact/mix.wav。

在持续颤音期间，对短期和长期平均功率差超过 0.22 dB 的部分进行适度补偿，上限为 1.4 dB。处理位于乐句力度调整之前，跳过带音高曲线的音符。下表为对齐 RMS 之前的电平峰谷差。尚未进行自然度听评。

### 48 kHz · Hann 40 ms · 500–740 ms · Δ 10 ms · max − min (dB)

```text
     MIDI    extended           compact
え    67     0.29 → 0.29        0.29 → 0.29
き    75     1.20 → 0.82        2.31 → 1.20
み    79     2.52 → 1.29        2.22 → 1.14
に    71     0.22 → 0.22        1.72 → 0.92
```

### PowerShell · kimi.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_vibrato_level.py $r
```
