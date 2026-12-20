# Offline singing 0.2 · --glottal --aspirate

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/aspirate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/aspirate.md) [![Español](../../../../../images/nav/lang-es.svg)](aspirate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/aspirate.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/aspirate.md)

[Español](#es)


[IPA k · 破裂音 / Velar stop / Oclusiva velar / 软腭塞音](velar-k.md)

[IPA ɸ · ふ / Lip friction / Fricción labial / 双唇摩擦音](bilabial.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_aspirate.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「はな」の冒頭を、実効値をそろえた legacy.wav（未対応の h を無音化）と hana.wav で比べられます。時刻付き IPA h の末尾から次の母音の響きに移り、母音開始後も最長18ミリ秒かけて息から声へ移ります。下図は「はは」の実測です。ひ・ふなどの発音の自動選択や聴感評価は含みません。

<a id="en"></a>
## English

Compare the onset of はな in RMS-matched legacy.wav (unsupported h silenced) and hana.wav. Timed IPA h anticipates the next contiguous vowel's resonances and blends into voicing for up to 18 ms after onset. The figure measures はは. No automatic Japanese allophone selection or listening evaluation.

<a id="es"></a>
## Español

Compare el comienzo de はな en legacy.wav (h no admitida, silenciada) y hana.wav con igual nivel RMS. La h del AFI con tiempos explícitos anticipa las resonancias de la vocal contigua y se mezcla con la voz hasta 18 ms tras el inicio de la vocal. La figura mide はは. Quedan pendientes la selección de alófonos japoneses y la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 legacy.wav（不支持的 h 静音）和 hana.wav 中「はな」的开头。标明时间的 IPA h 提前引入相邻元音的共振，在元音开始后最多 18 毫秒内由气声过渡到发声。下图为「はは」的测量值。尚未自动选择日语音位变体，也未听评。

### はは · 48 kHz · PCM s16le · RMS

```text
frame    21000    24000                   72000          78000
IPA      | h      | a                     | h            | a
RMS        3033     7433                    2957           8264
ms         62.5                             125            349.23 Hz
```

### PowerShell · hana.ostf → legacy.wav / hana.wav / hana/mix.wav

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_aspirate.py $r
```

[check_aspirate.py](../../../../../../examples/sdk/offline-singing/check_aspirate.py) · haha.ostf → silence.wav / haha.wav / measurements.json · [continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · --glottal --aspirate · glottal-air-state-le/1
