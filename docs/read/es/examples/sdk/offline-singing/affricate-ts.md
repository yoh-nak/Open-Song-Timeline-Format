# Offline singing 0.2 · --glottal --affricate-ts

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/affricate-ts.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/affricate-ts.md) [![Español](../../../../../images/nav/lang-es.svg)](affricate-ts.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/affricate-ts.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/affricate-ts.md)

[Español](#es)


[「ち」「つ」の反復 / Repeated affricates / Africadas repetidas / 重复塞擦音](affricate-clock.md)

[IPA t͡ɕ · ち / Palatal affricate / Africada palatal / 龈腭塞擦音](affricate-tch.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_affricate_ts.py) · [IPA t](alveolar-t.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「つきのこえ」の冒頭を、実効値をそろえた silence.wav（未対応の t͡s を無音化）と moon.wav で比較できます。moon/mix.wav は下声付きです。kasu.wav と katsu.wav は「かす」「かつ」の比較です。

時刻付き IPA t͡s を1音素で指定します。閉鎖後の破裂と摩擦は子音の後ろ3分の2以内で最大76ミリ秒です。図は母音開始前の2区間の実効値です。compact.json は「かつ」の ɯ を u で近似する明示的な指定です。仮名の自動変換と聴感評価は未実施です。

<a id="en"></a>
## English

Compare the start of つきのこえ on RMS-matched silence.wav (unsupported t͡s silenced) and moon.wav. The mix in moon/mix.wav adds lower harmony. Compare かす and かつ in kasu.wav and katsu.wav.

Supply timed IPA t͡s as one event. After closure, the burst and friction occupy at most the final two thirds of the consonant, capped at 76 ms. The chart measures RMS in two windows before vowel onset. compact.json explicitly approximates ɯ with u in かつ. Automatic kana conversion and listening evaluation remain open.

<a id="es"></a>
## Español

Compare el inicio de つきのこえ en silence.wav (t͡s no admitida, silenciada) y moon.wav con el nivel RMS igualado. La mezcla moon/mix.wav incluye la voz grave. Compare かす y かつ en kasu.wav y katsu.wav.

Indique t͡s como un solo evento del AFI con tiempos explícitos. Tras el cierre, la explosión y la fricción ocupan como máximo los últimos dos tercios de la consonante, hasta 76 ms. El gráfico mide el RMS antes de la vocal. compact.json aproxima ɯ con u en かつ de forma explícita. Faltan la conversión automática del kana y la evaluación auditiva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 silence.wav（不支持的 t͡s 静音）与 moon.wav 中「つきのこえ」的开头。moon/mix.wav 加入低声部。kasu.wav 和 katsu.wav 可对比「かす」与「かつ」。

将标明时间的 IPA t͡s 指定为单个事件。闭塞后的爆破和摩擦最多占辅音末尾的三分之二，上限为 76 毫秒。图中为元音开始前两个时段的均方根值。compact.json 明确指定用 u 近似「かつ」中的 ɯ。尚未实现假名自动转换，也未听评。

### 48 kHz · PCM s16le RMS · ɯ = frame 78000

```text
          −100…−85 ms          −55…−35 ms         ɯ (100–200 ms)
t    /tɯ/            0                   0        349.23 Hz
s    /sɯ/  ████████ 2336       ████████ 2384      349.22 Hz
t͡s  /t͡sɯ/           0        █████████ 2701      349.23 Hz
```

### PowerShell · moon.ostf / stop.ostf / kasu.ostf / katsu.ostf → WAV / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_affricate_ts.py $r
```
