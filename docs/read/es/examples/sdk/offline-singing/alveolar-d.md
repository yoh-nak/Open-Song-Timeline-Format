# Offline singing 0.2 · --glottal --alveolar-d

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/alveolar-d.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/alveolar-d.md) [![Español](../../../../../images/nav/lang-es.svg)](alveolar-d.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/alveolar-d.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/alveolar-d.md)

[Español](#es)


[「ばだが」の反復 / Voiced stops / Oclusivas sonoras / 浊塞音](voiced-stop-clock.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_alveolar_d.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「まどのそと」の「ど」を聴き比べます。同じ window.ostf から、未対応の d を無音にした silence.wav、対応後の window.wav と compact.wav を作り、主旋律の実効値をそろえました。二声は window/mix.wav です。

kata.wav と kada.wav は「かた」と「かだ」の比較です。時刻付き IPA d は舌を閉じている間も低い声の成分を残し、最後の最大12 msで開放します。下図は音量調整前の閉鎖中50 msと開放直後5 msの実効値です。聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Compare ど in まどのそと. From window.ostf, silence.wav leaves unsupported d silent while window.wav and compact.wav voice it with two profiles. Lead RMS is matched. Hear both voices in window/mix.wav.

Compare kata.wav and kada.wav on the same note gates. Timed IPA d retains low periodic energy through closure and releases over the last 12 ms or less. The figure shows unscaled RMS over 50 ms of closure and the first 5 ms of release. Intelligibility and naturalness remain unassessed.

<a id="es"></a>
## Español

Compare ど en まどのそと. A partir de window.ostf, silence.wav silencia la d no admitida y window.wav y compact.wav la sintetizan con dos perfiles. Las voces principales tienen igual nivel RMS. La mezcla está en window/mix.wav.

Compare kata.wav y kada.wav con las mismas notas. La d con tiempos explícitos mantiene energía periódica grave durante el cierre y se abre en los últimos 12 ms o menos. La figura muestra el nivel RMS original durante 50 ms de cierre y los primeros 5 ms de apertura. No se evaluaron la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

请对比「まどのそと」中的「ど」。同一份 window.ostf 生成了均方根电平一致的三条主旋律。silence.wav 将不支持的 d 静音，window.wav 和 compact.wav 用两种音色合成该音。双声部混音为 window/mix.wav。

请比较相同音符时序的 kata.wav 和 kada.wav。定时 IPA d 在闭塞时保留低频周期振动，在最后不超过 12 毫秒内释放。下图为电平调整前闭塞期间 50 毫秒及释放后最初 5 毫秒的均方根值。尚未评估可懂度和自然度。

### 48 kHz · PCM16 RMS · a @ 78000

```text
       −75 … −25 ms         release 0 … 5 ms
t                 0.00      ███████████████ 3708.82
d      ████████ 1948.72     ██████████████  3598.70
```

### PowerShell · kata.ostf / kada.ostf / window.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_alveolar_d.py $r
```
