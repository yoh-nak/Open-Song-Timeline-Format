# Offline singing 0.2 · --glottal --velar-g

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/velar-g.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/velar-g.md) [![Español](../../../../../images/nav/lang-es.svg)](velar-g.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/velar-g.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/velar-g.md)

[Español](#es)


[「ばだが」の反復 / Voiced stops / Oclusivas sonoras / 浊塞音](voiced-stop-clock.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_velar_g.py) · [IPA d](alveolar-d.md) · [Index](README.md) · [風の歌 / Wind song / Canción del viento / 风之歌](wind-song.md)

<a id="ja"></a>
## 日本語

「かげのなか」の「げ」を聴き比べます。shade.ostf から主旋律の実効値をそろえた3音源を作ります。silence.wav は未対応の ɡ を無音にした例です。shade.wav と compact.wav は2種類の歌手で、shade/mix.wav は二声です。

時刻付き IPA ɡ（U+0261）に対応します。ASCII g は自動変換しません。閉鎖中の声を残し、最後の最大17 msで次の母音に合わせて開放します。図は kaka.wav、kada.wav、kaga.wav の音量調整前の閉鎖中の実効値と開放直後5 msの高域比です。聞き取りや自然さは未評価です。

<a id="en"></a>
## English

Compare げ in かげのなか. The three RMS-matched leads from shade.ostf are silence.wav (unsupported ɡ silenced), shade.wav and compact.wav (two singer profiles). Hear both voices in shade/mix.wav.

Timed IPA ɡ (U+0261) retains voicing during closure and releases toward the next vowel over at most 17 ms. ASCII g remains distinct. The figure compares raw closure RMS and the high-frequency share of the first 5 ms of release in kaka.wav, kada.wav and kaga.wav. Intelligibility and naturalness remain unassessed.

<a id="es"></a>
## Español

Compare げ en かげのなか. Las tres voces de shade.ostf tienen igual nivel RMS. En silence.wav se silencia la ɡ no admitida. shade.wav y compact.wav usan dos perfiles. La mezcla está en shade/mix.wav.

La ɡ del AFI (U+0261) con tiempos explícitos mantiene la voz durante el cierre y se abre hacia la vocal siguiente en un máximo de 17 ms. La g ASCII sigue siendo distinta. La figura compara el nivel RMS original del cierre y la proporción de agudos al inicio de la apertura (5 ms) en kaka.wav, kada.wav y kaga.wav. No se evaluaron la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

请对比「かげのなか」中的「げ」。shade.ostf 生成三条均方根电平一致的主旋律。silence.wav 将不支持的 ɡ 静音，shade.wav 和 compact.wav 使用两种音色。双声部混音为 shade/mix.wav。

定时 IPA ɡ（U+0261）在闭塞时保留声带振动，最后不超过 17 毫秒的释放音随下一元音调整。不会自动转换 ASCII g。下图比较 kaka.wav、kada.wav 和 kaga.wav 调整音量前的闭塞均方根值和释放后最初 5 毫秒的高频占比。尚未评估可懂度和自然度。

### 48 kHz · a @ 78000 · PCM16 RMS / 4–12 kHz (Hann 5 ms)

```text
      −75 … −37.5 ms      0 … 5 ms
k            0.00         ███████████  22.83%
d         1960.54         ████████████ 23.35%
ɡ         1860.79         ████          7.86%
```

### PowerShell · shade.ostf / kaka.ostf / kada.ostf / kaga.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_velar_g.py $r
```
