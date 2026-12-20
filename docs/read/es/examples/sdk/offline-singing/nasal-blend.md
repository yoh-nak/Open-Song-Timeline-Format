# Offline singing 0.2 · --nasal-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-blend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-blend.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-blend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-blend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-blend.md)

[Español](#es)


[4言語の鼻音 / Mixed-language nasals / Nasales en cuatro idiomas / 四种语言的鼻音](mixed-nasal.md)

[そのままに / Fast nasals / Nasales rápidas / 快速鼻音](nasal-flow.md)

[母音から鼻音へ / Nasal closure / Cierre nasal / 元音到鼻音](nasal-closure.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_nasal_blend.py) · [Nasal pitch](nasal-slide.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ねえ、なまえ」の「な」「ま」を、実効値をそろえた sweep.wav と blend.wav で比較できます。後者では同じ声帯音源から鼻音と母音の響きを別々に作り、鼻音の末尾で最大24ミリ秒かけて混ぜます。下声は同一です。

図は鼻音開始後90〜140ミリ秒を5ミリ秒間隔で測った、声帯の周期と出力波形の推定音程の最大差です。音源の周期はこの区間で一定でした。聴感上の音程や自然さは未評価です。

<a id="en"></a>
## English

Compare な and ま in ねえ、なまえ on RMS-matched sweep.wav and blend.wav. The latter drives separate nasal and vowel resonators with the same source and crossfades them over the final 24 ms or less of the nasal. Lower PCM is identical.

The chart gives the largest absolute difference between source frequency and PCM period estimates sampled every 5 ms from 90 to 140 ms after nasal onset. Source frequency stayed constant over that interval. Perceived pitch and naturalness await listening evaluation.

<a id="es"></a>
## Español

Compare な y ま de ねえ、なまえ en sweep.wav y blend.wav con el nivel RMS igualado. En blend.wav una fuente común alimenta resonadores nasales y vocálicos separados que se mezclan durante los últimos 24 ms o menos de la nasal. La voz grave se conserva.

El gráfico muestra la diferencia máxima absoluta entre la frecuencia de la fuente y la estimación del PCM cada 5 ms entre 90 y 140 ms desde el inicio de la nasal. La frecuencia de la fuente permaneció constante. Falta evaluar de oído la altura y la naturalidad.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 sweep.wav 和 blend.wav 中「ねえ、なまえ」的「な」与「ま」。后者用同一声源分别激励鼻音和元音共振器，在鼻音末尾最多用 24 毫秒交叉淡化。低声部保持一致。

图中为鼻音开始后 90 至 140 毫秒内，每隔 5 毫秒测得的声源频率与 PCM 周期估计值之间的最大绝对差。该段声源频率保持不变。实际听感音高与自然度尚未评估。

### 48 kHz · max |Δ Hz| · 15 ms period fit

```text
         sweep                       blend
n → a    ███████████████  15.13       ▌    0.54
m → a    █████████████████████████ 24.77   ███ 3.07
```

### PowerShell · name.ostf → sweep.wav / blend.wav / blend/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_nasal_blend.py $r
```

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · --glottal --nasal-m --nasal-n --nasal-slide --nasal-blend
