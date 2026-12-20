# OSTF 6.0.0 · offline-singing/0.2 · --short-close-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/short-close.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/short-close.md) [![Español](../../../../../images/nav/lang-es.svg)](short-close.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/short-close.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/short-close.md)

[Español](#es)


[円唇母音と短い高音 / Rounded vowels and short high notes / Vocales redondeadas y agudos breves / 圆唇元音与短高音](rounded-line.md)

[短い母音の連結 / Brief vowel joins / Enlaces breves / 短元音衔接](brief-vowel-join.md)

[音程を保つ区間 / Held pitch / Altura sostenida / 保持音高](bend-hold.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_short_close.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Long vowels](close-support.md) · [IPA mapping](mixed-nasal.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_close.py short-close-demo
```

```text
short-close.ostf      す       mi       女       mais     ね
IPA · extended        sɯ       mi       ny       mɛ       ne
IPA · compact         su       mi       ni       me       ne
MIDI                  72       79       79       74       69
BPM                   120   →  100
A                     --close-support
B                     A + --short-close-support
extended-ab.wav       A → 500 ms → B
compact-ab.wav        A → 500 ms → B
after/mix.wav         extended B + harmony
small/mix.wav         compact B + harmony
```

measurements.json · 48 kHz · MIDI 79 · 50 ms · 20 log₁₀(H1 / max(H2 … H7))

Singer | IPA | A (dB) | B (dB) | B (Hz)
---|---|---:|---:|---:
extended | mi | -20.85 | 2.65 | 783.94
extended | ny | -14.07 | 1.36 | 783.97
compact | mi | -25.68 | -0.38 | 783.93
compact | ni | -25.31 | -0.39 | 783.95

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律で「mi」と「女」を聴き比べます。B は --close-support が必要です。基本周波数が440 Hzを超える短い狭母音で、補強の強さと立ち上がりを母音の長さに合わせます。12 ms以下は補強せず、100 ms以上は従来の処理を使います。表は中央20 msで基本波と第2〜7倍音のうち最も強い成分を比較しています。負の値では倍音の方が強くなります。compact は明示した近似で y を i に置き換えます。自然さ、声調、発音の明瞭さは未評価です。

<a id="en"></a>
## English

Compare mi and 女 in the RMS-matched leads. B requires --close-support. Above 440 Hz, the strength and ramp adapt to the close vowel length. Support is silent at 12 ms or less and unchanged from A at 100 ms or more. The middle 20 ms compares the fundamental with the strongest harmonic from 2 through 7. Negative values indicate a stronger overtone. Compact explicitly approximates y with i. Naturalness, tones and intelligibility await evaluation.

<a id="es"></a>
## Español

Compare mi y 女 al mismo nivel RMS. B requiere --close-support. Por encima de 440 Hz, la intensidad y la entrada del refuerzo se adaptan a la duración de la vocal cerrada. No hay refuerzo hasta 12 ms y se conserva A desde 100 ms. Los 20 ms centrales comparan la fundamental con el armónico más fuerte del segundo al séptimo. Un valor negativo indica que domina el armónico. Compact aproxima y con i de forma explícita. Quedan por evaluar la naturalidad, los tonos y la inteligibilidad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，可比较 mi 和“女”。B 需要 --close-support。基频超过 440 Hz 时，根据闭元音时长调整增强幅度和起音时间。时长不超过 12 ms 时不增强，达到 100 ms 后沿用 A 的处理。表中比较中间 20 ms 的基波和第 2 至 7 次谐波中最强的分量，负值表示谐波更强。compact 按明确规则用 i 近似 y。自然度、声调和可懂度尚未评估。
