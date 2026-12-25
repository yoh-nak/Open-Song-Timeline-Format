# Offline singing 0.2 · --glottal --tap-r

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-r.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-r.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-r.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-r.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-r.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_tap_r.py) · [r](../phoneme-window/trill.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「そらのこえ」の「ら」を聴き比べます。同じ sky.ostf から、未対応の ɾ を無音にした silence.wav と、声をつないで舌の接触を表した sky.wav を作り、主旋律の実効値をそろえます。二声は sky/mix.wav です。子音は54,000フレーム、母音は60,000フレームから始まります。

下図は「から」の母音「ら」の a を基準に、接触前・接触中・開放後の音量を測ったものです。時刻付き IPA ɾ の終盤に最大22 msの接触を置きます。巻き舌 r、歌詞からの発音推定、自然さの試聴評価は対象外です。

<a id="en"></a>
## English

Listen to ら in そらのこえ. The RMS-matched leads from sky.ostf compare silence for unsupported ɾ (silence.wav) with a voiced tap (sky.wav). Both voices are in sky/mix.wav. The tap begins at frame 54,000 and the vowel at 60,000.

The figure measures から before, during and after contact relative to the second vowel. Contact lasts up to 22 ms near the end of timed IPA ɾ. The trill r, automatic pronunciation and perceptual evaluation are outside this test.

<a id="es"></a>
## Español

Escuche ら en そらのこえ. Las voces principales de sky.ostf tienen el mismo nivel RMS. En silence.wav se silencia ɾ por falta de soporte y en sky.wav se mantiene la voz. La mezcla está en sky/mix.wav. La consonante empieza en la muestra 54 000 y la vocal en la 60 000.

La figura mide から antes, durante y después del contacto con respecto a la segunda vocal. El contacto dura hasta 22 ms al final del intervalo indicado para ɾ. No se evalúan la vibrante múltiple r, la pronunciación automática ni la naturalidad percibida.

<a id="zh"></a>
## 简体中文

请对比「そらのこえ」中的「ら」。同一份 sky.ostf 生成了均方根电平一致的两条主旋律。silence.wav 将不支持的 ɾ 静音，sky.wav 在舌尖短暂接触时保持发声。双声部混音为 sky/mix.wav。辅音和元音分别从第 54,000 帧和第 60,000 帧开始。

下图以「から」的第二个元音起点为基准，测量接触前、接触中和释放后的电平。舌尖接触位于定时 IPA ɾ 的末段，最长 22 毫秒。未评估颤音 r、自动注音或听感自然度。

### から · PCM16 RMS · 48 kHz · 6 ms

```text
             −42 ms             −20 ms           +10 ms
extended     ██████████ 8440    ██ 1964          ██████████ 8343
compact      █████████  7750    ██ 1791          ████████   6947
```

### PowerShell · sky.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_tap_r.py $r
```
