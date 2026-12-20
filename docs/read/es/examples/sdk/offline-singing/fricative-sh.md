# Offline singing 0.2 · --glottal --fricative-sh

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/fricative-sh.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/fricative-sh.md) [![Español](../../../../../images/nav/lang-es.svg)](fricative-sh.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/fricative-sh.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/fricative-sh.md)

[Español](#es)


[「し」の反復 / Repeated し / Repetición de し / 重复的 し](sh-clock.md)

[し と sí / Comparing し and sí / Comparar し y sí / 对比 し 和 sí](shi-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_fricative_sh.py) · [IPA t͡ɕ](affricate-tch.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

実効値をそろえた kasa.wav、kasha.wav、kacha.wav の2音目で「さ」「しゃ」「ちゃ」を比較できます。時刻付き IPA ɕ は閉鎖を挟まず摩擦音から母音へ移ります。stars/mix.wav は「ほしのこえ」の二声合成です。

「し ah sí 雨 est」を extended.wav と compact.wav で比較できます。後者では compact-sh.json で ɑ → a、y → i、ɛ → e と近似します。両声部の音素時刻を保ち、「し」と「sí」の摩擦音の高域比を測りました。5言語の自由な歌詞変換や自然さは未評価です。

<a id="en"></a>
## English

Compare the second syllables of RMS-matched kasa.wav, kasha.wav and kacha.wav. Timed IPA ɕ goes from continuous friction into the vowel without closure. The two voices in stars/mix.wav sing ほしのこえ.

Compare し ah sí 雨 est in extended.wav and compact.wav. The latter uses explicit approximations ɑ → a, y → i and ɛ → e in compact-sh.json. Both voices retain phoneme timing. The chart measures high-band friction energy in し and sí. Free-text conversion and perceived naturalness in the five languages remain unverified.

<a id="es"></a>
## Español

Compare la segunda sílaba de kasa.wav, kasha.wav y kacha.wav con el nivel RMS igualado. La ɕ del AFI con tiempos explícitos pasa de la fricción continua a la vocal sin cierre. La mezcla stars/mix.wav contiene dos voces para ほしのこえ.

Compare し ah sí 雨 est en extended.wav y compact.wav. La segunda versión usa las aproximaciones explícitas ɑ → a, y → i y ɛ → e de compact-sh.json. Ambas voces conservan los tiempos de los fonemas. La figura mide la energía aguda relativa de la fricción en し y sí. Faltan la evaluación auditiva y la conversión de texto libre en los cinco idiomas.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 kasa.wav、kasha.wav 和 kacha.wav 的第二个音节。标明时间的 IPA ɕ 从持续摩擦直接过渡到元音，没有闭塞。stars/mix.wav 为「ほしのこえ」的双声部合成。

对比 extended.wav 和 compact.wav 中的「し ah sí 雨 est」。后者通过 compact-sh.json 明确使用 ɑ → a、y → i、ɛ → e 三种近似映射。两个声部均保留音素时间。图中为「し」和「sí」的摩擦声高频能量占比。尚未评估五种语言的自由文本转换与自然度。

### mixed-sh.ostf · 48 kHz · 4–12 kHz / non-DC power · Hann 20 ms

```text
                 し /ɕ/                sí /s/
extended   ████████  41.21%     █████████████████  87.38%
compact    ████████  41.16%     █████████████████  87.38%
```

### PowerShell · stars.ostf / mixed-sh.ostf / kasa.ostf / kasha.ostf / kacha.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_fricative_sh.py $r
```
