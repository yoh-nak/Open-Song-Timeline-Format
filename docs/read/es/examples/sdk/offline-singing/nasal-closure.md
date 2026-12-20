# Offline singing 0.2 · --nasal-closure

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-closure.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-closure.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-closure.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-closure.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-closure.md)

[Español](#es)


[鼻音への移行 / Nasal entry / Entrada nasal / 进入鼻音](nasal-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_nasal_closure.py) · [Nasal release](nasal-blend.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ねえ、なまえ」の「え→な」「あ→ま」を、実効値をそろえた sweep.wav と close.wav で比較できます。後者では母音の末尾で最大24ミリ秒かけて鼻音の響きを重ねます。下声は同一です。逆方向は --nasal-blend で切り替えます。

図は鼻音開始の35ミリ秒前から15ミリ秒後まで、5ミリ秒ごとに測った声帯音源と出力波形の推定音程の最大差です。聴感上の音程や自然さは未評価です。

<a id="en"></a>
## English

Compare e → n and a → m in ねえ、なまえ on RMS-matched sweep.wav and close.wav. The latter blends in fixed nasal resonances over the final 24 ms or less of the vowel. Lower PCM stays identical. Use --nasal-blend for the reverse direction.

The chart shows the maximum absolute difference between glottal frequency and PCM period estimates sampled every 5 ms from 35 ms before to 15 ms after nasal onset. Perceived pitch and naturalness await listening evaluation.

<a id="es"></a>
## Español

Compare e → n y a → m en ねえ、なまえ con el nivel RMS igualado en sweep.wav y close.wav. La segunda versión introduce resonancias nasales fijas durante los últimos 24 ms o menos de la vocal. La voz grave se conserva. Use --nasal-blend para el sentido inverso.

La figura muestra la diferencia máxima absoluta entre la frecuencia glótica y la estimación del PCM cada 5 ms desde 35 ms antes hasta 15 ms después del inicio nasal. Falta evaluar de oído la altura y la naturalidad.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 sweep.wav 和 close.wav 中「ねえ、なまえ」的 e → n 和 a → m。后者在元音末尾最多用 24 毫秒混入固定鼻音共振。低声部保持一致。反向过渡使用 --nasal-blend。

图中为鼻音开始前 35 毫秒至开始后 15 毫秒内，每隔 5 毫秒测得的声源频率与 PCM 周期估计值之间的最大绝对差。实际听感音高与自然度尚未评估。

### 48 kHz · max |Δ Hz| · 15 ms period fit

```text
         sweep                                  close
e → n    ██████████                       9.77  █████  5.24
a → m    ███████████████████████████████ 31.31  █      1.25
```

### PowerShell · name.ostf → sweep.wav / close.wav / close/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_nasal_closure.py $r
```

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · --glottal --nasal-m --nasal-n --nasal-closure
