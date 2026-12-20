# Offline singing 0.2 · Vowel to leading s

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/join.md) [![Español](../../../../../images/nav/lang-es.svg)](join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/join.md)

[Español](#es)


[母音の立ち上がり / Vowel onset / Inicio de la vocal / 元音起音](onset.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/join.ostf) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_join.py) · [Pitch after note-off](coda.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さす」の「さ」を音符の終わりから250 ms伸ばし、次の音符より125 ms早く「す」の s を始めます。実験用エンジン continuous.py の `--soft-s` は、母音の最後の最大12 msで声帯振動を模した信号を徐々に弱めます。音素時刻と子音の長さは変えません。短い母音では後半だけを対象にします。

対象は、次の歌詞単位の別ノートに属する先行子音 s が母音に隙間なく続く場合です。休みがある場合、同じ音符の語尾の s、母音同士の接続は変更しません。試聴は original/0.wav と soft/0.wav が主旋律、各フォルダーの mix.wav が二声です。測定値はこの例の波形の変化を示し、自然さの評価は行っていません。

<a id="en"></a>
## English

In this two-voice example the first vowel continues 250 ms past note-off. The next s begins 125 ms before its note. The experimental continuous.py option `--soft-s` reduces voiced excitation over at most 12 ms and at most half the vowel. It preserves event positions and consonant duration.

The next IPA s must be contiguous, assigned to a different note and lyric unit, and start before that note. Gaps, same-note codas and vowel transitions are unchanged. Compare original/0.wav with soft/0.wav for the lead or mix.wav in each folder for both voices. The sample measurements do not assess perceived naturalness.

<a id="es"></a>
## Español

La primera vocal se prolonga 250 ms después de su nota. La s siguiente empieza 125 ms antes de la suya. En continuous.py, `--soft-s` reduce la excitación sonora durante un máximo de 12 ms y de la mitad de la vocal. Se conservan los tiempos y la duración de la consonante.

La s debe seguir sin pausa, pertenecer a otra nota y unidad de letra, y empezar antes de esa nota. No se alteran las pausas, las codas de la misma nota ni las transiciones entre vocales. Compare original/0.wav y soft/0.wav o los dos mix.wav. No se evaluó la naturalidad perceptiva.

<a id="zh"></a>
## 简体中文

第一个元音在音符结束后延续 250 ms，下一个 s 比所属音符提前 125 ms 开始。continuous.py 的 `--soft-s` 在元音末尾逐渐减弱模拟声带振动的信号，最长 12 ms，且不超过元音时长的一半。音素时刻和辅音长度保持不变。

s 必须紧接元音，属于另一个歌词单元和音符，并在该音符之前开始。有间隔、同一音符的尾辅音以及元音之间的过渡不受影响。比较 original/0.wav 和 soft/0.wav 可听主声部，两个 mix.wav 可听双声部。尚未评估听感自然度。

### 48 kHz · song frames

```text
frame        24000          60000       71424    72000       78000       108000
notes        [ MIDI 69      )                               [ MIDI 65    )
phones       [ a            | 466.16 Hz | ease   )[ s       )[ u          )
                                         576      6000
```

| Lead · s16le | Original | --soft-s |
|---|---:|---:|
| RMS [71904, 72000) | 6936.85 | 365.68 |
| Absolute sample difference 71999 → 72000 | 135 | 10 |
| RMS [74000, 76000) | 2286.96 | 2286.96 |

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_join.py" join-demo
python "$d/negotiate.py" --strict --hold-end-pitch --voice-ends --mix "$d/join.ostf" python-demo python "$d/continuous.py" --singer extended --soft-s
```

Use new output directories. The test routes the lower voice to Node. The second command uses Python for both voices. Pass --soft-s after the engine command. Omit it for the previous behavior.

The engine advertises preSReleaseFrames = 576 and keeps vowelLookaheadFrames separate. The host uses the declared timing.lookaheadFrames, 576 for the basic engine or 1440 for the anticipatory profiles. The capability change invalidates old render receipts for this engine. The example retains the previous score and engine request format. Only the synthetic IPA s transition was tested. Other consonants, general language accuracy and real-time performance remain unverified.
