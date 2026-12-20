# Offline singing 0.2 · --glottal --bilabial-p --bilabial-b

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/lip-stops.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/lip-stops.md) [![Español](../../../../../images/nav/lang-es.svg)](lip-stops.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/lip-stops.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/lip-stops.md)

[Español](#es)


[「ばだが」の反復 / Voiced stops / Oclusivas sonoras / 浊塞音](voiced-stop-clock.md)

[「ぱたか」の反復 / Repeated stops / Oclusivas repetidas / 重复塞音](stop-clock.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_lip_stops.py) · [IPA map](../../../../../../examples/sdk/offline-singing/compact.json) · [Index](README.md)

<a id="ja"></a>
## 日本語

「パパとぼく」の同じ papa.ostf から主旋律の実効値をそろえた3音源を作ります。silence.wav は未対応の p と b を無音にした例です。papa.wav は両方を合成し、compact.wav は別の歌手で「く」の ɯ を u に近似します。二声は papa/mix.wav です。

kapa.wav と kaba.wav で唇を閉じている間の声の違いを比べます。時刻付き IPA p と b は個別に有効にできます。開放はそれぞれ最後の最大24 msと11 msです。図は音量調整前の実効値です。聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Compare the RMS-matched leads from papa.ostf (パパとぼく). In silence.wav unsupported p and b are silent. Both are voiced or released as appropriate in papa.wav. A second singer in compact.wav approximates ɯ as u in く. Hear both parts in papa/mix.wav.

Compare the closure in kapa.wav and kaba.wav. Enable timed IPA p and b independently. Release occupies at most the last 24 ms and 11 ms respectively. The figure shows unscaled RMS. Intelligibility and naturalness remain unassessed.

<a id="es"></a>
## Español

Compare las voces de papa.ostf (パパとぼく) con igual nivel RMS. En silence.wav se silencian p y b por falta de soporte. En papa.wav se sintetizan ambas. En compact.wav otra voz aproxima ɯ por u en く. La mezcla está en papa/mix.wav.

Compare el cierre en kapa.wav y kaba.wav. Se pueden activar p y b por separado con tiempos explícitos. La apertura ocupa como máximo los últimos 24 y 11 ms respectivamente. La figura muestra el nivel RMS original. No se evaluaron la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

请对比 papa.ostf「パパとぼく」生成的三条主旋律，均方根电平一致。silence.wav 将不支持的 p 和 b 静音，papa.wav 合成这两个音。compact.wav 使用另一种音色，将「く」的 ɯ 近似为 u。双声部混音为 papa/mix.wav。

请比较 kapa.wav 和 kaba.wav 在双唇闭合时的发声差异。定时 IPA p 和 b 可分别启用，释放音分别位于最后不超过 24 和 11 毫秒内。下图为调整音量前的均方根值。尚未评估可懂度和自然度。

### 48 kHz · PCM16 RMS · a @ 78000

```text
       −75 … −37.5 ms       release 0 … 5 ms
t                0.00       █████████      3708.82
p                0.00       ██████████     4031.69
b         ████ 1800.06      ███████████    4534.48
```

### PowerShell · papa.ostf / kata.ostf / kapa.ostf / kaba.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_lip_stops.py $r
```
