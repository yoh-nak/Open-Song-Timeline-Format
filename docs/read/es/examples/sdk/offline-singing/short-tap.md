# OSTF 6.0.0 · offline-singing/0.2 · さらさらと

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-tap.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-tap.md) [![Español](../../../../../images/nav/lang-es.svg)](short-tap.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-tap.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-tap.md)

[Español](#es)


[連続する弾き音 / Repeated taps / Vibrantes sucesivas / 连续闪音](repeated-taps.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_short_tap.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Duration](tap-smooth.md) · [--tap-curve](tap-curve.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_tap.py tap-demo
```

```text
stream.ostf       さ     ら     さ     ら     と
IPA               sa    ɾa     sa    ɾa     to
MIDI              64 ↗  69     69 ↘  64     62
BPM               120 → 60
A                 --tap-r --tap-carry
B                 --tap-r --tap-smooth
extended-ab.wav      A → 500 ms → B
compact-wide-ab.wav  A → 500 ms → B
after/mix.wav        B + harmony
```

measurements.json · MIDI · 48 kHz · 0% = ɾ onset · 100% = vowel onset

Singer | Notes | Frames | A 10% | B 10% | B 50% | B 140% | B RMS ratio
---|---|---:|---:|---:|---:|---:|---:
extended | 64 → 69 | 600 | 66.92 | 64.19 | 67.79 | 69.01 | 0.28
extended | 69 → 64 | 1600 | 64.56 | 68.7 | 66.92 | 63.95 | 0.33
compact-wide | 64 → 69 | 600 | 66.92 | 64.19 | 67.64 | 69.01 | 0.22
compact-wide | 69 → 64 | 1600 | 64.56 | 68.7 | 66.92 | 63.95 | 0.32

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律で、二つの「ら」の入り方を聴き比べます。B は舌先が触れる間に音程を移します。直前の母音から引き継ぐ音程差を、子音長6〜12 msで徐々に増やします。表は8 msの窓で推定した音程と、子音中央と後続母音の実効値の比です。短い窓には周囲の音も含まれます。自然さと聞き取りやすさは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched lead pairs for the rising and falling taps. B carries pitch through eligible pre-note taps with no authored pitch curves. Carry increases over 6–12 ms of tap duration, previously 20–52 ms. Regenerate caches for tapsmooth2. The 8 ms correlation windows can include adjacent sounds. The ratio compares the central 5 ms with 10–20 ms into the following vowel. Listening is pending.

For a separate version comparison, the same B requests replayed through b72136682 gave 10% estimates of 66.92 and 66.23 for extended, 66.92 and 66.10 for compact-wide. The example generates the two current modes.

<a id="es"></a>
## Español

Compare las dos entradas de «ら» en las voces principales con el mismo nivel RMS. B desplaza la altura durante el contacto de la lengua. La influencia de la nota anterior crece entre 6 y 12 ms de duración de la consonante. Las ventanas de 8 ms pueden incluir sonidos vecinos. La última columna compara el nivel RMS del contacto con el de la vocal siguiente. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的主唱中两次「ら」的起音。B 在舌尖接触时过渡音高。辅音时长从 6 到 12 ms 时，前一音高的影响逐渐增强。8 ms 测量窗可能包含相邻声音。末列比较接触中央与后续元音的均方根电平。尚未试听评估。
