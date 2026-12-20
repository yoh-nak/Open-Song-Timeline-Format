# Offline singing 0.2 · --glottal --phrase-dynamics

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/dynamics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/dynamics.md) [![Español](../../../../../images/nav/lang-es.svg)](dynamics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/dynamics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/dynamics.md)

[Español](#es)


[母音の歌い出し / Vowel entry / Ataque vocal / 元音起唱](vowel-entry.md)

[語尾の声と息 / Soft ending / Final suave / 柔和收尾](soft-ending.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_dynamics.py) · [IPA ɸ](bilabial.md) · [Index](README.md)

![「ふう、さむい」の主旋律の強弱 / Lead RMS / Nivel RMS de la voz / 主旋律电平](../../../../../../examples/sdk/offline-singing/dynamics.svg)

<a id="ja"></a>
## 日本語

「ふう、さむい」の歌い出しと最後の「い」を、実効値をそろえた steady.wav と shaped.wav で比較できます。図は音量調整前の20ミリ秒ごとの実効値です。橙が強弱付きで、最後の母音が終わる75〜35ミリ秒前の音量は従来より8.67 dB低くなりました。

連続する音素をひと息として扱い、休符でリセットします。長い母音の中央を少し強め、末尾の母音・鼻音を最大260ミリ秒かけて弱めます。下声は同一です。自然さは未試聴です。

<a id="en"></a>
## English

Compare the opening and final i of ふう、さむい in RMS-matched steady.wav and shaped.wav. The graph shows raw 20 ms RMS before matching. Orange shows dynamics enabled. The 40 ms window beginning 75 ms before the final vowel ends measured 8.67 dB lower.

Contiguous phones form one breath. A gap resets it. Long vowels swell in the middle and final vowels or nasals taper over up to 260 ms. Lower PCM is identical. Listening evaluation is pending.

<a id="es"></a>
## Español

Compare el inicio y la i final de ふう、さむい en steady.wav y shaped.wav con el nivel RMS igualado. El gráfico muestra el RMS cada 20 ms antes de igualar niveles. Con dinámica (naranja), el nivel bajó 8,67 dB entre 75 y 35 ms antes del final de la vocal.

Los fonemas contiguos comparten una respiración hasta la pausa. Las vocales largas ganan intensidad en el centro y las vocales o nasales finales se atenúan durante un máximo de 260 ms. La voz grave es idéntica. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 steady.wav 和 shaped.wav 中「ふう、さむい」的开头和最后的 i。图中为调整电平前每 20 毫秒的均方根值。橙线表示启用力度变化，最后一个元音结束前 75 至 35 毫秒内的电平降低了 8.67 dB。

连续音素视为一口气，停顿后重新开始。长元音中段略微增强，结尾的元音或鼻音最多用 260 毫秒渐弱。低声部完全一致。尚未听评。

### PowerShell · winter.ostf → steady.wav / shaped.wav / shaped/mix.wav / dynamics.svg / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_dynamics.py $r
```

48 kHz · glottal-phrase-state-le/1 · lookaheadFrames = 12480 · latencyFrames = 0 · tailFrames = 480
