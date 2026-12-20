# Offline singing 0.2 · --glottal --tap-r --tap-carry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-carry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-carry.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-carry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-carry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-carry.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_tap_carry.py) · [IPA ɾ](tap-r.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「そらのこえ」の「お」を聴き比べます。rise.ostf から作った rise-early.wav と rise.wav は、どちらも有声の「ら」で主旋律の実効値をそろえています。後者では直前の母音から舌の接触に向けて最大32 msかけて響きを変えます。隣接する時刻付き IPA ɾ が46 ms以上の場合に使えます。二声は rise/mix.wav です。

下図は同音高の level.ostf で「お」を伸ばした対照波形と最初に異なるサンプルを示します。0は子音の開始です。聴感上の自然さは未評価です。

<a id="en"></a>
## English

Compare the o in そらのこえ. Both RMS-matched leads from rise.ostf use voiced taps. In rise.wav the preceding vowel moves toward contact over up to 32 ms, later than in rise-early.wav. This requires an adjacent timed IPA ɾ lasting at least 46 ms. Hear both parts in rise/mix.wav.

The figure marks the first sample differing from a sustained o control at equal pitch in level.ostf. Zero is the tap onset. Perceived naturalness remains unassessed.

<a id="es"></a>
## Español

Compare la o de そらのこえ en rise-early.wav y rise.wav. Ambas voces de rise.ostf tienen el mismo nivel RMS y una vibrante simple sonora. En rise.wav la vocal anterior se conserva hasta una transición de hasta 32 ms hacia el contacto. Se requiere una ɾ contigua de al menos 46 ms. La mezcla está en rise/mix.wav.

La figura marca la primera muestra que difiere de una o sostenida al mismo tono en level.ostf. El cero indica el inicio de ɾ. La naturalidad percibida sigue sin evaluarse.

<a id="zh"></a>
## 简体中文

请比较「そらのこえ」的 o。rise.ostf 生成的 rise-early.wav 和 rise.wav 主旋律均使用浊闪音，均方根电平一致。后者保留前一元音，在舌尖接触前用最多 32 毫秒过渡。相邻的定时 IPA ɾ 须至少持续 46 毫秒。双声部混音为 rise/mix.wav。

下图标出 level.ostf 中与同音高持续元音 o 首次不同的采样点。零点为 ɾ 起点。尚未评估听感自然度。

### level.ostf · 48 kHz PCM16 · ɾ → a

```text
                   ɾ 0                                    a +6000
early       ●        |                                       |   −854  (−17.79 ms)
carry                |                    ●                  |  +3132  (+65.25 ms)
```

### PowerShell · level.ostf / rise.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_tap_carry.py $r
```
