# Offline singing 0.2 · --glottal --vowel-blend --short-vowels

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-vowels.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-vowels.md) [![Español](../../../../../images/nav/lang-es.svg)](short-vowels.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-vowels.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-vowels.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_short_vowels.py) · [Vowel blend](vowel-blend.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「sí 雨」の y を25 msに短縮した short.ostf で、主旋律の実効値をそろえた step.wav と smooth.wav を比較します。二声は smooth/mix.wav です。30 msの移行では、前の母音が30〜60 ms、後の母音が15〜30 msの間で、短い側の余裕に応じて響きを重ねる割合を増やします。

下図は別の試験です。片方の母音を1フレーム延ばし、境界直前30 msの波形差を測りました。値が小さいほど編集の影響が少なくなります。自然さと短い歌詞の聞き取りは未評価です。

<a id="en"></a>
## English

Compare RMS-matched step.wav and smooth.wav from short.ostf, with a 25 ms y in sí 雨. Both voices are in smooth/mix.wav. For a 30 ms transition the blend increases over 30–60 ms of available left vowel and 15–30 ms of right vowel, limited by the smaller relative allowance.

The separate test below extends one vowel by one frame and measures the RMS waveform difference in the 30 ms before the boundary. Smaller values indicate less sensitivity to editing. Naturalness and intelligibility remain unassessed.

<a id="es"></a>
## Español

Compare step.wav y smooth.wav de short.ostf, con el mismo nivel RMS y una y de 25 ms en sí 雨. La mezcla está en smooth/mix.wav. Para una transición de 30 ms, la mezcla aumenta entre 30 y 60 ms de la primera vocal y entre 15 y 30 ms de la segunda. Se usa el menor margen relativo.

La prueba independiente alarga una vocal una muestra y mide la diferencia RMS en los 30 ms anteriores al límite. Un valor menor indica menos sensibilidad a la edición. No se evaluaron la naturalidad ni la inteligibilidad.

<a id="zh"></a>
## 简体中文

在 short.ostf 中，「sí 雨」的 y 缩短到 25 毫秒。请比较均方根电平一致的 step.wav 和 smooth.wav。双声部混音为 smooth/mix.wav。过渡时长为 30 毫秒时，前一元音在 30–60 毫秒、后一元音在 15–30 毫秒范围内逐步增加混合比例，以两者中较小的相对余量为准。

下图为独立测试。将一个元音延长一帧，测量边界前 30 毫秒波形差的均方根值。数值越小，编辑的影响越小。尚未评估自然度和可懂度。

### i → y · 48 kHz · PCM16 RMS Δ

```text
                frames             step      smooth
i  60 ms     2879 → 2880        2217.90  →    2.51
y  30 ms     1439 → 1440        2773.50  →    0.12
```

### PowerShell · short.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_short_vowels.py $r
```
