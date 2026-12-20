# Offline singing 0.2 · --glottal --fricative-z --z-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/z-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/z-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](z-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/z-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/z-slide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_z_slide.py) · [IPA z](fricative-z.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かぜのこえ」の「ぜ」に入る音程を、上行は up-step.wav と up.wav、下行は down-step.wav と down.wav で聞き比べられます。各組の主旋律は同じスコアを使い、実効値をそろえています。二声版は up/mix.wav と down/mix.wav です。

隣り合うノートの境界に先行する IPA z が36〜250ミリ秒で、音程差が1オクターブ以内の場合、直前の母音から最長90ミリ秒で次の音程へ移ります。どちらかのノートにピッチカーブがあれば補間しません。図は子音開始後の音程の推定値です。自然さは未試聴です。

<a id="en"></a>
## English

Compare the second syllable of かぜのこえ in up-step.wav and up.wav, then down-step.wav and down.wav. Each RMS-matched lead pair shares one score. Both parts are in up/mix.wav and down/mix.wav.

For a 36–250 ms IPA z ending at a contiguous note boundary within an octave, glide from the previous vowel over at most 90 ms. A pitch curve on either note disables the glide. The chart estimates pitch after consonant onset. Perceived naturalness remains untested.

<a id="es"></a>
## Español

Compare la segunda sílaba de かぜのこえ en up-step.wav y up.wav, luego en down-step.wav y down.wav. Cada par de voces principales comparte una partitura y el mismo nivel RMS. Escuche ambas voces en up/mix.wav y down/mix.wav.

Si la z del IPA dura entre 36 y 250 ms y termina en la unión de dos notas contiguas separadas como máximo por una octava, el tono pasa de la vocal anterior a la nueva nota en 90 ms como máximo. Una curva de tono en cualquiera de las notas desactiva la transición. El gráfico estima el tono desde el inicio de la consonante. Falta evaluar la naturalidad de oído.

<a id="zh"></a>
## 简体中文

对比「かぜのこえ」第二个音节的上行（up-step.wav 和 up.wav）与下行（down-step.wav 和 down.wav）。每组主唱使用同一份乐谱，RMS 已对齐。双声部音频为 up/mix.wav 和 down/mix.wav。

如果 IPA z 持续 36 至 250 毫秒，结束于两个相邻音符的交界处，且音程不超过一个八度，音高会从前一个元音开始在 90 毫秒内过渡。任一音符带有音高曲线时均不插值。下图为辅音开始后的基频估计值。尚未进行自然度听评。

### 48 kHz · z 0–125 ms → e · F0 (Hz)

```text
ms         14      30      45      60      76      96     155
↑ step   368.48  370.00  369.99  370.05  370.02  369.97  369.91
↑ slide  332.33  337.97  347.11  356.68  365.31  369.83  370.01
↓ step   295.17  293.76  293.61  293.72  293.50  293.81  293.59
↓ slide  329.00  321.26  312.70  303.67  296.82  293.75  293.62
```

### PowerShell · up.ostf / down.ostf → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_z_slide.py $r
```
