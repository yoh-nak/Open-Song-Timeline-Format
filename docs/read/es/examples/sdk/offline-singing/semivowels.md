# Offline singing 0.2 · --glottal --glide-j --glide-w

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/semivowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/semivowels.md) [![Español](../../../../../images/nav/lang-es.svg)](semivowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/semivowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/semivowels.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / 机器辅助翻译 / Traducción asistida

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_semivowels.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「よわいかぜ」の breeze.ostf で、未対応の j と w を無音にした silence.wav と、2種類の歌手で合成した breeze.wav、compact.wav の主旋律の実効値をそろえました。二声は breeze/mix.wav です。時刻付き IPA j と w は個別に有効にできます。IPA y は別の母音です。

kaya.wav と kawa.wav では、各歌手の i または u に近い響きから最大70 msで a に移ります。下図は半母音開始後10〜30 msと母音開始後60〜80 msの、第2・3倍音に対する第6・7倍音のエネルギー比です。移行中の声量の揺れが残ります。聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Compare RMS-matched leads from breeze.ostf (よわいかぜ). In silence.wav unsupported j and w are silent. Two singer profiles render breeze.wav and compact.wav. Hear both voices in breeze/mix.wav. Timed IPA j and w are independent options. IPA y remains a distinct vowel.

In kaya.wav and kawa.wav the sound moves from near the singer’s i or u to a over at most 70 ms. The figure compares harmonics 6 and 7 against 2 and 3 by energy, 10–30 ms into the glide and 60–80 ms into a. Some level fluctuation remains. Intelligibility and naturalness remain unassessed.

<a id="es"></a>
## Español

Compare las voces de breeze.ostf (よわいかぜ) con igual nivel RMS. En silence.wav se silencian j y w por falta de soporte. Dos perfiles generan breeze.wav y compact.wav. La mezcla está en breeze/mix.wav. Se activan j y w por separado. La y del AFI sigue siendo una vocal distinta.

En kaya.wav y kawa.wav la resonancia pasa de una posición cercana a i o u a la vocal a en un máximo de 70 ms. La figura compara la energía de los armónicos 6 y 7 con la de los armónicos 2 y 3 entre 10 y 30 ms desde el inicio de la semivocal y entre 60 y 80 ms desde el inicio de a. Persisten fluctuaciones de nivel. No se evaluaron la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

请比较 breeze.ostf「よわいかぜ」生成的三条主旋律，均方根电平一致。silence.wav 将不支持的 j 和 w 静音，breeze.wav 和 compact.wav 使用两种音色。双声部混音为 breeze/mix.wav。定时 IPA j 和 w 可分别启用，IPA y 仍是独立元音。

在 kaya.wav 和 kawa.wav 中，共鸣从接近 i 或 u 的位置过渡至 a，最长 70 毫秒。下图比较半元音开始后 10–30 毫秒及 a 开始后 60–80 毫秒内，第 6、7 次谐波相对第 2、3 次谐波的能量比。过渡中仍有电平波动。尚未评估可懂度和自然度。

### 48 kHz · 10 log₁₀[(E₆ + E₇) / (E₂ + E₃)]

```text
          j / w          a          F₀
kaya    +13.68 dB    −23.16 dB   349.23 Hz
kawa    −14.20 dB    −23.20 dB   349.23 Hz
```

### PowerShell · breeze.ostf / kaya.ostf / kawa.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_semivowels.py $r
```
