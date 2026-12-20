# Offline singing 0.2 · --nasal-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-slide.md)

[Español](#es)


[鼻音の音程 / Nasal pitch / Afinación nasal / 鼻音音高](nasal-curve.md)

[鼻音から母音へ / Nasal release / Apertura nasal / 鼻音到元音](nasal-blend.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_nasal_slide.py) · [IPA m / n](nasal-n.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ねえ、なまえ」の「な」「ま」を、実効値をそろえた step.wav と slide.wav で比較できます。鼻音が母音より125ミリ秒先に始まり、最初の90ミリ秒で前の母音の音程から次の音程へ移ります。下声は同一です。

前の母音に接し、ノート境界で終わる36〜250ミリ秒の m または n が対象です。音程差は1オクターブ以内で、どちらかにピッチカーブがあれば適用しません。図は波形の周期からの推定です。響きが変わる110ミリ秒地点では従来版でも推定値が上がり、この区間の音程精度と自然さは未確認です。

<a id="en"></a>
## English

Compare な and ま in ねえ、なまえ on RMS-matched step.wav and slide.wav. Each nasal starts 125 ms before its vowel and moves from the previous pitch to the next over 90 ms. The lower voice is unchanged.

An m or n lasting 36–250 ms must follow a contiguous vowel and end at the note boundary. Curves on either note or intervals over one octave disable the slide. The chart uses PCM period estimates. Both versions show a rise at 110 ms as resonances change. Pitch accuracy there and perceived naturalness remain unverified.

<a id="es"></a>
## Español

Compare な y ま de ねえ、なまえ en step.wav y slide.wav con el nivel RMS igualado. Cada nasal empieza 125 ms antes de la vocal y pasa de la altura anterior a la siguiente en 90 ms. La voz grave se conserva.

La m o n de 36–250 ms debe seguir a una vocal sin pausa y terminar en el límite de las notas. Las curvas en cualquiera de las notas y los intervalos mayores de una octava desactivan el efecto. La figura estima el período del PCM. Ambas versiones muestran una subida a los 110 ms al cambiar las resonancias. Quedan por evaluar la precisión en ese punto y la naturalidad.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 step.wav 和 slide.wav 中「ねえ、なまえ」的「な」和「ま」。鼻音比元音提前 125 毫秒开始，在前 90 毫秒内从前一个音高过渡到下一个音高。低声部不变。

持续 36 至 250 毫秒的 m 或 n 须紧接前一个元音，在音符边界结束。任一音符带有音高曲线或音程超过八度时禁用。图中数值由 PCM 周期估算。共振变化时，两个版本在 110 毫秒处的估计值均上升。该处音高精度和听感自然度尚未确认。

### 48 kHz · F0 (Hz) · 15 ms

```text
ms       12      30      45      60      80      90     110     140
n       371.13  375.41  380.73  386.05  390.98  391.89  401.08  391.96
        ▁       ▂       ▄       ▆       ▇       █
m       390.05  386.17  381.02  375.88  370.88  370.13  387.04  370.03
        █       ▆       ▅       ▃       ▁       ▁
```

### PowerShell · name.ostf → step.wav / slide.wav / slide/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_nasal_slide.py $r
```

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · --glottal --nasal-m --nasal-n --nasal-slide
