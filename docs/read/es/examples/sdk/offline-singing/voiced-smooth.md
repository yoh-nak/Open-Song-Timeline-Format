# Offline singing 0.2 · --voiced-smooth

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voiced-smooth.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voiced-smooth.md) [![Español](../../../../../images/nav/lang-es.svg)](voiced-smooth.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voiced-smooth.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voiced-smooth.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_voiced_smooth.py) · [IPA ɾ](tap-smooth.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かぜのむき」の「ぜ・の・む」を聴き比べます。wind.ostf から作った step.wav と smooth.wav は主旋律の実効値をそろえています。二声は smooth/mix.wav です。新版では子音が20〜52 msの間で直前の音程を引き継ぐ量を増やし、220〜250 msで減らします。z の直前の母音も段階的に弱めます。

下図は別の測定です。子音を1フレーム延ばし、母音開始時の声帯振動の位相差を周期単位で示します。小さいほど編集時のずれが少なくなります。自然さの試聴評価は未実施です。

<a id="en"></a>
## English

Compare ぜ・の・む in the RMS-matched leads step.wav and smooth.wav from wind.ostf. Hear both voices in smooth/mix.wav. As the consonant lengthens, the influence of the preceding pitch increases over 20–52 ms and decreases over 220–250 ms. Attenuation before z also varies gradually.

The separate test below extends the consonant by one frame and measures the resulting pulse phase difference at vowel entry in cycles. Smaller values indicate less sensitivity to editing. Listening quality remains unassessed.

<a id="es"></a>
## Español

Compare ぜ・の・む en step.wav y smooth.wav de wind.ostf, con igual nivel RMS. La mezcla está en smooth/mix.wav. La influencia del tono anterior aumenta entre 20 y 52 ms de duración de la consonante y disminuye entre 220 y 250 ms. La atenuación antes de z también varía gradualmente.

La prueba independiente alarga la consonante una muestra y mide la diferencia de fase en ciclos al inicio de la vocal. Un valor menor indica menos sensibilidad al cambio. No se ha evaluado la naturalidad percibida.

<a id="zh"></a>
## 简体中文

请在 wind.ostf 生成的 step.wav 和 smooth.wav 中比较「ぜ・の・む」。主旋律均方根电平一致，双声部混音为 smooth/mix.wav。辅音时长在 20–52 毫秒内时，前一音高的影响逐渐增强，在 220–250 毫秒内逐渐减弱。z 前的元音衰减也逐渐变化。

下图为独立测试。将辅音延长一帧，测量元音起点的声带振动相位差，单位为周期。数值越小，编辑的影响越小。尚未评估听感自然度。

### 48 kHz · 1727 → 1728 frames · Δ cycles

```text
       step                          smooth
z      █████████████        0.263027  0.000097
n      ████████████████████ 0.398730  0.000048
m      ████████████████████ 0.392848  0.000038
```

### PowerShell · wind.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_voiced_smooth.py $r
```
