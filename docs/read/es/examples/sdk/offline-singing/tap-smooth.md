# Offline singing 0.2 · --glottal --tap-r --tap-smooth

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-smooth.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-smooth.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-smooth.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-smooth.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-smooth.md)

[Español](#es)


[「ひろ」の音量 / Tap level / Nivel de la vibrante simple / 闪音音量](tap-level.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_tap_smooth.py) · [--tap-carry](tap-carry.md) · [さらさらと](short-tap.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「そらのこえ」の「ら」を上行させた rise.ostf から、従来の rise-step.wav と新版の rise.wav を作り、主旋律の実効値をそろえます。子音は両方とも2,200フレームです。二声は rise/mix.wav です。新版は子音の長さが28〜60 msの間で直前の母音を徐々に長く保ち、音程移行の深さを6〜12 msで増やし、220〜250 msで減らします。

下図は別の波形試験です。母音開始を固定し、ɾ を1フレーム延ばしたときの差分を直前100 msで測りました。小さいほど編集による変化が小さくなります。自然さの試聴評価は未実施です。

<a id="en"></a>
## English

Compare the RMS-matched rising leads rise-step.wav and rise.wav from rise.ostf (そらのこえ). Both taps last 2,200 frames. Hear the duet in rise/mix.wav. As tap duration increases, vowel retention grows over 28–60 ms. Pitch carry increases over 6–12 ms and decreases over 220–250 ms.

The separate waveform test below extends ɾ by one frame with the following vowel fixed. Smaller RMS differences over the preceding 100 ms indicate less sensitivity to the edit. Listening quality remains unassessed.

<a id="es"></a>
## Español

Compare las voces ascendentes rise-step.wav y rise.wav de rise.ostf (そらのこえ), con igual nivel RMS y 2.200 muestras de ɾ. La mezcla está en rise/mix.wav. La conservación de la vocal aumenta entre 28 y 60 ms de duración de ɾ. La influencia del tono anterior aumenta entre 6 y 12 ms y disminuye entre 220 y 250 ms.

La prueba independiente alarga ɾ una muestra sin mover la vocal siguiente. Una diferencia RMS menor en los 100 ms anteriores indica menos sensibilidad al cambio. No se ha evaluado la naturalidad percibida.

<a id="zh"></a>
## 简体中文

比较 rise.ostf「そらのこえ」生成的上行主旋律 rise-step.wav 和 rise.wav。两者均方根电平一致，ɾ 均持续 2,200 帧。双声部混音为 rise/mix.wav。随着 ɾ 时长增加，前一元音的保留程度在 28–60 毫秒内增加，前一音高的影响在 6–12 毫秒内增强，在 220–250 毫秒内减弱。

下图为独立波形测试。保持后续元音起点不变，将 ɾ 延长一帧。此前 100 毫秒内差值的均方根越小，说明编辑带来的变化越小。尚未评估听感自然度。

### 48 kHz · PCM16 RMS Δ · ɾ +1 frame

```text
                           --tap-carry                --tap-smooth
level   2207 → 2208        █████████     2296.84       ▏  3.04
rise    1727 → 1728        █████████████████████ 5254.59  ▏ 16.22
```

### PowerShell · level.ostf / rise.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_tap_smooth.py $r
```
