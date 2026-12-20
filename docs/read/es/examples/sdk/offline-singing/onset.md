# Offline singing 0.2 · Leading s to vowel

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/onset.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/onset.md) [![Español](../../../../../images/nav/lang-es.svg)](onset.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/onset.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/onset.md)

[Español](#es)


[歌手別の発音候補 / Ranked IPA / Opciones IPA / 发音候选](ranked.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/join.ostf) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_onset.py) · [Vowel to s](join.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さす」の先行子音 s がノートの開始位置で終わり、そこから母音が始まる場合に、実験用エンジン continuous.py の `--soft-onset` で母音の立ち上がりを調整できます。調整区間は6 ms、子音の半分、母音の半分のうち最短の長さです。子音と母音の間に休みがあれば適用しません。音素時刻と音高は保持します。

母音から s に移るときの `--soft-s` と併用できます。下表は両方の比較音声で `--soft-s` を有効にし、2番目の母音 u の最初の1 msを測った結果です。聴感上の自然さ、他の子音や言語、リアルタイム動作は未評価です。

<a id="en"></a>
## English

Use the experimental continuous.py option `--soft-onset` to ease voiced excitation when a leading IPA s ends and the vowel begins exactly at note-on. The ramp takes the shortest of 6 ms, half the s and half the vowel, rounded down to whole frames. A gap clears the transition. The score, event boundaries and pitch stay unchanged.

The comparison keeps `--soft-s` enabled for the preceding vowel release. The table measures the first millisecond of the second vowel u. Perceptual quality, other consonants and languages, and real-time performance remain untested.

<a id="es"></a>
## Español

La opción experimental `--soft-onset` de continuous.py suaviza el inicio de la vocal si la s anticipada termina y la vocal empieza justo al comienzo de la nota. Se usa el mínimo entre 6 ms, la mitad de la s y la mitad de la vocal. Una pausa cancela la transición. Se conservan tiempos y altura.

Ambas muestras usan `--soft-s` para la vocal anterior. La tabla mide el primer milisegundo de la segunda vocal u. No se evaluaron la naturalidad, otras consonantes o idiomas ni el rendimiento en tiempo real.

<a id="zh"></a>
## 简体中文

当先行辅音 s 在音符起点结束、元音紧接着开始时，可用 continuous.py 的实验选项 `--soft-onset` 调整元音起音。过渡时长取 6 ms、辅音时长的一半和元音时长的一半三者中的最小值。中间有停顿则不应用。音素时刻和音高保持不变。

两组音频均启用了处理前一个元音的 `--soft-s`。下表测量第二个元音 u 最初 1 ms 的振幅。尚未评估自然度、其他辅音或语言以及实时性能。

### 48 kHz · s16le · song frames

```text
                         72000               78000   78288            108000
125 ms                   [ s                 )[ rise | u                )
 25 ms                                [ s    )[ rise | u                )
  4.17 ms                                  [s)[↑| u                     )
```

| s frames | Ramp frames | Original RMS | --soft-onset RMS | Steady pitch |
|---:|---:|---:|---:|---:|
| 200 | 100 | 935.73 | 134.95 | 349.23 Hz |
| 1200 | 288 | 1795.99 | 40.78 | 349.23 Hz |
| 6000 | 288 | 1785.36 | 42.09 | 349.23 Hz |

RMS uses [78000, 78048). Pitch estimation starts at 82800. The second s was sample-identical across each pair. A separate 200-frame vowel test checked a shorter rise and silence after the event.

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_onset.py" onset-demo
python "$d/negotiate.py" --strict --hold-end-pitch --voice-ends --mix "$d/join.ostf" python-demo python "$d/continuous.py" --singer extended --soft-s --soft-onset
```

Use new directories. In onset-demo compare s-120/0.wav and s-120-soft/0.wav for the lead, or mix.wav in each directory for both voices. The suffix 120 is in ticks. The test routes the lower voice to Node. The second command uses Python for both voices.

### Checkpoints

The option advertises postSAttackFrames = 288 and stateFormat = formant-onset-state-le/1. This engine appends one little-endian unsigned 32-bit count of preceding s frames to its original state. Hosts keep checkpoints opaque. Changing the setting invalidates reuse for that engine. No extra lookahead is needed. With the causal profile, editing u to i and resuming at frame 78000 reproduced the fresh PCM and checkpoints exactly. Omit the flag for the original state and attack.
