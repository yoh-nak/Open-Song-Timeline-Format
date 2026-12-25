# Offline singing 0.2 · --glottal --vibrato

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vibrato.md)

[Español](#es)


[二声の揺れと音量 / Duet vibrato / Vibrato a dúo / 二声部颤音](vibrato-duet.md)

[--phrase-vibrato-depth · 0 / 60 / 100 %](phrase-depth.md)

[長母音の揺れ / Evolving vibrato / Vibrato variable / 长元音颤音](evolving-vibrato.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vibrato.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ねえ、なまえ」の最後の「え」を、主旋律の実効値をそろえた straight.wav と vibrato.wav で比較できます。母音とノートが600ミリ秒以上重なり、ノートにピッチカーブがないときだけ、260ミリ秒後から音程を揺らします。最後の110ミリ秒で揺れを収めます。下声は同じです。自然さは未試聴です。

<a id="en"></a>
## English

Compare the last e in ねえ、なまえ on RMS-matched leads straight.wav and vibrato.wav. Only vowels overlapping a note for at least 600 ms qualify. A pitch curve disables the effect on that note. Motion starts after 260 ms and fades over the last 110 ms. The lower voice stays identical. Listening evaluation is pending.

<a id="es"></a>
## Español

Compare la última e de ねえ、なまえ en straight.wav y vibrato.wav con el nivel RMS igualado. La vocal debe coincidir con la nota al menos 600 ms. Una curva de afinación desactiva el efecto en esa nota. El vibrato comienza tras 260 ms y se atenúa durante los últimos 110 ms. La voz grave se conserva. Falta evaluar la naturalidad de oído.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 straight.wav 和 vibrato.wav，注意「ねえ、なまえ」最后的 e。元音与音符重叠至少 600 毫秒且音符没有音高曲线时，颤音才会在 260 毫秒后开始，在最后 110 毫秒内逐渐消退。低声部保持不变。自然度尚待听评。

### e · 48 kHz · Δ cents (PCM, 25 ms windows / 10 ms step)

```text
ms       0        260       480                 890    1000
±23 ct                       ___________________
                           /                    \
  0 ct   _________________/                      \_____
PCM        100–230 ms         490–880 ms
           |Δ| ≤ 0.24         −22.32 … +22.11
```

### PowerShell · phrase.ostf → straight.wav / vibrato.wav / vibrato/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python "$d/check_vibrato.py" $r
python "$d/negotiate.py" --strict --mix "$r/phrase.ostf" "$r/preview" python "$d/continuous.py" --singer extended --soft-s --soft-onset --glottal --legato --nasal-m --nasal-n --sibilant --vibrato
```

preview/mix.wav · 両声部で有効 / Both voices enabled / Ambas voces activadas / 两个声部均启用
