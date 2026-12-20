# Offline singing 0.2 · --glottal --high-vowels

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](high-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-vowels.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_high_vowels.py) · [Vibrato](vibrato-level.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ねえ、きみに」の高い「み」を、extended-control.wav と extended.wav、compact-control.wav と compact.wav で聞き比べられます。各組は同じスコアで主旋律の実効値をそろえました。二声版は extended/mix.wav と compact/mix.wav です。

100ミリ秒以上の母音で、ノートの基音が第1共鳴より十分高く、第2共鳴からも離れている場合に、声帯の振動を使って低い共鳴を補います。図は音量調整前の「み」の第3倍音と基音のレベル差です。正の値は第3倍音が強いことを示します。聞き取りやすさと自然さは未評価です。

<a id="en"></a>
## English

Compare the high み in ねえ、きみに using extended-control.wav and extended.wav, then compact-control.wav and compact.wav. Each RMS-matched lead pair shares a score. Hear both parts in extended/mix.wav and compact/mix.wav.

On vowels lasting at least 100 ms, a low resonance driven by the same glottal pulse supports the note fundamental when it lies well above the first resonance and clear of the second. The chart measures the third harmonic relative to the fundamental before matching. Positive values mean a stronger third harmonic. Intelligibility and naturalness remain unevaluated.

<a id="es"></a>
## Español

Compare la sílaba aguda み de ねえ、きみに en extended-control.wav y extended.wav, luego en compact-control.wav y compact.wav. Cada par usa la misma partitura y el mismo nivel RMS. Escuche ambas voces en extended/mix.wav y compact/mix.wav.

En vocales de al menos 100 ms se añade una resonancia grave con el mismo pulso glótico si la fundamental de la nota está muy por encima de la primera resonancia y lejos de la segunda. El gráfico muestra el nivel del tercer armónico respecto a la fundamental antes de igualar el RMS. Un valor positivo indica que domina el tercer armónico. Falta evaluar la inteligibilidad y la naturalidad.

<a id="zh"></a>
## 简体中文

请听「ねえ、きみに」中的高音「み」。对比 extended-control.wav 和 extended.wav，再对比 compact-control.wav 和 compact.wav。每组主唱使用同一份乐谱，RMS 已对齐。双声部音频为 extended/mix.wav 和 compact/mix.wav。

当元音持续至少 100 毫秒，音符基频明显高于第一共振峰且远离第二共振峰时，用同一声门脉冲补充低频共振。下图为调整音量前第三谐波相对基频的电平差，正值表示第三谐波更强。尚未评估清晰度和自然度。

### み /i/ · MIDI 79 · 48 kHz · Hann 150–230 ms · H3 − H1 (dB)

```text
           control        --high-vowels
extended    +20.64             −2.09
compact     +25.79             +1.00
```

### PowerShell · kimi.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_high_vowels.py $r
```
