# Offline singing 0.2 · --glottal --syllable-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/syllable-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/syllable-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](syllable-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/syllable-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/syllable-slide.md)

[Español](#es)


[短いスライド / Short slides / Deslizamientos breves / 短滑音](brief-slide.md)

[下降と上昇 / Falling and rising / Descenso y ascenso / 下行与上行](slide-close.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_syllable_slide.py) · [Legato](legato.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あおい」の「あ→お」と「お→い」を、実効値をそろえた step.wav と slide.wav で比較できます。音素時刻を保ち、次の音の最大72ミリ秒前から音程を移します。下声は同一です。図は主旋律の波形から推定した音程です。自然さは未試聴です。

異なる歌詞単位の異なる IPA 母音がノート境界で接し、各ノート内で100ミリ秒以上続く場合に使えます。音程差は1オクターブ以内です。どちらかにピッチカーブがある場合、休符や子音を挟む場合は適用しません。

<a id="en"></a>
## English

Compare a → o and o → i in ああ、あおい on RMS-matched step.wav and slide.wav. Pitch approaches the next note up to 72 ms early. Phone timing and lower PCM stay unchanged. The figure estimates pitch from lead PCM. Listening evaluation is pending.

Distinct IPA vowels in separate lyric units must touch at the note boundary, each lasting at least 100 ms within its note. The interval must be within an octave. Curves on either note, rests and intervening consonants prevent this slide.

<a id="es"></a>
## Español

Compare a → o y o → i de ああ、あおい en step.wav y slide.wav con el nivel RMS igualado. El cambio de altura empieza hasta 72 ms antes de la nota siguiente. Se conservan los tiempos de los fonemas y el PCM de la voz grave. La figura estima la altura de la voz principal. Falta la evaluación auditiva.

Las vocales distintas del AFI en unidades de letra diferentes deben coincidir en el límite de las notas y durar al menos 100 ms dentro de cada nota. El intervalo máximo es una octava. Una curva en cualquiera de las notas, una pausa o una consonante intermedia impiden la transición.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 step.wav 和 slide.wav 中「ああ、あおい」的 a → o 和 o → i。音高最多提前 72 毫秒向下一音符过渡。音素时间和低声部 PCM 不变。下图为主旋律波形的音高估计值。尚未听评。

不同歌词单元的不同 IPA 元音须在音符边界相接，在各自音符内至少持续 100 毫秒，音程不超过八度。任一音符带有音高曲线，或中间有停顿或辅音时，均不应用此过渡。

### aoi.ostf · 48 kHz · F0 (Hz) · 15 ms

```text
a → o   ms   −78     −49.5   −33     −16.5   +20
step         328.87  330.77  330.34  322.98  440.05   ▁▁▁▁█
slide        328.87  345.58  378.63  410.35  440.01   ▁▂▄▆█

o → i   ms   −72     −45     −30     −15     +20
step         438.36  437.80  438.68  436.30  349.20   ████▂
slide        438.29  423.49  393.02  360.45  349.30   █▇▅▃▂
```

### PowerShell · aoi.ostf → step.wav / slide.wav / slide/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_syllable_slide.py $r
```
