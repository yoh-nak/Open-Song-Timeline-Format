# Offline singing 0.2 · --rest-entry --breath-variation

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/breath-variation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/breath-variation.md) [![Español](../../../../../images/nav/lang-es.svg)](breath-variation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/breath-variation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/breath-variation.md)

[Español](#es)


[母音の気流音 / Vowel airflow / Aire en las vocales / 元音气流声](glottal-air.md)

[長いフレーズの強弱 / Long phrase dynamics / Dinámica de frases largas / 长乐句的强弱](long-breath.md)

[息継ぎと音程 / Breath and pitch / Aire y altura / 换气与音高](breath-curve.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_breath_variation.py) · [Rest entry](rest-entry.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あまい」の最初の3音を同じ高さで歌います。amai.ostf から作った fixed.wav と varied.wav は主旋律の実効値をそろえています。二声は varied/mix.wav です。新版では声部と音素イベントの ID から、息の波形、息の量（±1 dB）、声が立ち上がる速さを決めます。ID を変えると息も変わります。

下図は2回目と3回目の「あ」の冒頭5 msの波形の類似度（正規化内積）です。従来版は42 msにわたり完全一致しました。数値は自然さの評価ではありません。試聴評価は未実施です。

<a id="en"></a>
## English

Compare the first three equal-pitch vowels in the RMS-matched leads fixed.wav and varied.wav from amai.ostf. Hear both parts in varied/mix.wav. Voice and phoneme event IDs determine the aspiration waveform, air level (±1 dB) and speed of voicing. Changing IDs can change the breath.

The figure compares the first 5 ms of the second and third a by normalized dot product. The original attacks were identical for 42 ms. Similarity does not measure perceived naturalness, which remains unassessed.

<a id="es"></a>
## Español

Compare las tres primeras vocales a la misma altura en fixed.wav y varied.wav de amai.ostf, con igual nivel RMS. La mezcla está en varied/mix.wav. Los identificadores de voz y evento fonético determinan el ruido de aspiración, su nivel (±1 dB) y la rapidez del inicio de la voz. Cambiarlos puede modificar la aspiración.

La figura compara los primeros 5 ms de la segunda y tercera a mediante el producto escalar normalizado. Los ataques originales coincidían durante 42 ms. No se ha evaluado la naturalidad percibida.

<a id="zh"></a>
## 简体中文

请比较 amai.ostf 生成的 fixed.wav 和 varied.wav 中前三个同音高的元音。主旋律均方根电平一致，双声部混音为 varied/mix.wav。声部和音素事件的 ID 决定气声波形、气声电平（±1 dB）和起声速度。更改 ID 可能改变气声。

下图用归一化点积比较第二和第三个 a 的前 5 毫秒。原版前 42 毫秒的波形完全一致。尚未评估听感自然度。

### a₂ / a₃ · 48 kHz · 0–5 ms · 240 samples

```text
fixed    ████████████████████  1.000
varied   █████████             0.436
```

### PowerShell · amai.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_breath_variation.py $r
```
