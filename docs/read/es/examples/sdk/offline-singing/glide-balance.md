# Offline singing 0.2 · --glide-j --glide-w --glide-balance

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/glide-balance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/glide-balance.md) [![Español](../../../../../images/nav/lang-es.svg)](glide-balance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/glide-balance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/glide-balance.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_glide_balance.py) · [IPA j / w](semivowels.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「よわいかぜ」の「よ」と「わ」を breeze-sweep.wav と breeze.wav で聴き比べます。別の歌手では compact-sweep.wav と compact.wav を使います。各組は同じスコアで主旋律の実効値をそろえました。二声は breeze/mix.wav です。新版は半母音と母音の響きを重ね、両者の相関に合わせて音量を補正します。

移行開始から5 msごとに10 ms窓の実効値を測り、dBの変化の絶対値を合計して両端の差の絶対値を引きました。0は測定点で声量の変化が一方向だったことを示します。「かわ」にはまだ揺れがあります。自然さや聞き取りは未評価です。

<a id="en"></a>
## English

Compare よ and わ in the RMS-matched leads breeze-sweep.wav and breeze.wav from the same score. For the second singer use compact-sweep.wav and compact.wav. Hear the duet in breeze/mix.wav. The new mode blends semivowel and vowel resonances and compensates for their correlation.

Starting at the transition, measure 10 ms RMS windows every 5 ms. Sum absolute changes in dB and subtract the absolute difference between endpoints. Zero indicates a monotonic sequence at those samples. Some fluctuation remains in kawa. Naturalness and intelligibility remain unassessed.

<a id="es"></a>
## Español

Compare よ y わ en breeze-sweep.wav y breeze.wav. Para la segunda voz use compact-sweep.wav y compact.wav. Cada par comparte archivo de origen y nivel RMS. La mezcla está en breeze/mix.wav. El nuevo modo combina las resonancias de la semivocal y la vocal y compensa su correlación.

Desde el inicio de la transición se mide el nivel RMS en ventanas de 10 ms cada 5 ms. Se suman los cambios absolutos en dB y se resta la diferencia absoluta entre extremos. Cero indica una serie monótona. Persisten fluctuaciones en kawa. No se evaluaron la naturalidad ni la inteligibilidad.

<a id="zh"></a>
## 简体中文

请在 breeze-sweep.wav 和 breeze.wav 中比较「よ」与「わ」。另一种音色使用 compact-sweep.wav 和 compact.wav。每组来自同一文件，主旋律均方根电平一致。双声部混音为 breeze/mix.wav。新版混合半元音和元音的共鸣，并根据两者的相关性补偿电平。

从过渡开始，每 5 毫秒测量一次 10 毫秒窗口的均方根电平。将各次分贝变化的绝对值相加，减去首尾差的绝对值。零表示采样点的电平单调变化。「かわ」仍有波动。尚未评估自然度和可懂度。

### 48 kHz · Σ|ΔdB| − |ΔdB total| · sweep → balance

```text
                j                 w
kaya / kawa    11.88 → 1.89     11.20 → 4.19
breeze          5.33 → 0.76      2.50 → 0.00
compact         5.85 → 1.27      3.45 → 0.26
```

### PowerShell · breeze.ostf / compact.ostf / kaya.ostf / kawa.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_glide_balance.py $r
```
