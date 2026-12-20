# Offline singing 0.2 · --glottal --bilabial

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/bilabial.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/bilabial.md) [![Español](../../../../../images/nav/lang-es.svg)](bilabial.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/bilabial.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/bilabial.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_bilabial.py) · [IPA h](aspirate.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ふう、さむい」の冒頭を、実効値をそろえた winter-h.wav（比較用 h）と winter.wav（ɸ）で聴き比べられます。唇の摩擦音が弱まるにつれて次の母音の響きが強まります。winter/mix.wav は母音を歌う下声付きです。

「ふふ」の各子音の中央20ミリ秒で高域の割合を測りました。ɸ は時刻付き IPA で指定します。compact での ɯ → u は明示した近似です。発音の自動選択と聴感評価は未実施です。

<a id="en"></a>
## English

Compare the onset of ふう、さむい on RMS-matched winter-h.wav (control h) and winter.wav (ɸ). Lip friction recedes as the vowel resonances emerge. winter/mix.wav adds a lower vowel harmony.

The chart measures the high-band share in the central 20 ms of each consonant in ふふ. Supply timed IPA ɸ. Compact uses an explicit ɯ → u approximation. Automatic pronunciation selection and listening evaluation remain open.

<a id="es"></a>
## Español

Compare el inicio de ふう、さむい en winter-h.wav (control h) y winter.wav (ɸ) con el nivel RMS igualado. La fricción labial disminuye al aparecer las resonancias de la vocal. winter/mix.wav añade la voz grave con vocales.

El gráfico mide la proporción de energía aguda en los 20 ms centrales de cada consonante de ふふ. Indique ɸ con tiempos explícitos. Compact usa la aproximación explícita ɯ → u. Faltan la selección automática de pronunciación y la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 winter-h.wav（对照 h）和 winter.wav（ɸ）中「ふう、さむい」的开头。随着元音共振增强，双唇摩擦声逐渐减弱。winter/mix.wav 加入了低声部元音和声。

下图测量「ふふ」两个辅音中央 20 毫秒的高频能量占比。需要标明 IPA ɸ 的时间。Compact 使用显式近似映射 ɯ → u。尚未自动选择发音，也未听评。

### ふふ · 48 kHz · 4–12 kHz / non-DC power · Hann 20 ms

```text
             1                       2
h     0.18%  ▏                0.68%  ▏
ɸ    31.82%  ████████        53.48%  █████████████
```

### PowerShell · control.ostf / fufu.ostf → control.wav / fufu.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_bilabial.py $r
```

winter-h.ostf / winter.ostf → winter-h.wav / winter.wav / winter/mix.wav
