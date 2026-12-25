# Attack timing · onset-refinement/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/refinement.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/refinement.md) [![Español](../../../../../images/nav/lang-es.svg)](refinement.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/refinement.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/refinement.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Candidates / 発音候補 / Candidatos / 起音候选](candidates.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

音の立ち上がりに合わせてマーカーを移動できるか調べた。前回と同じ独奏6録音の未使用区間を使い、無補正、一律20 ms前、発音ごとの推定を比較した。急な音量変化があれば波形のしきい値を初めて超えた位置を使い、それ以外はスペクトル変化が始まる付近の静かな区間の末尾を使う。個別推定はピアノで有効だったが、全体では固定補正を下回った。比較専用で、音声や編集候補には反映しない。

<a id="en"></a>
## English

Can attack markers follow individual sound changes? We compared raw peaks, a fixed 20 ms advance and local estimates on unused passages from the same six solo recordings. A sharp level rise selects the first waveform threshold crossing. Otherwise the estimate uses the end of a quiet cell near the start of spectral change. Local estimates helped piano but trailed the fixed shift overall. This comparison leaves audio and guides untouched.

<a id="es"></a>
## Español

En pasajes nuevos de las seis grabaciones anteriores se compararon picos originales, adelanto fijo de 20 ms y ajuste individual. Ante una subida brusca se usa el primer cruce del umbral de amplitud. En otro caso se toma el final de un intervalo de baja energía cercano al inicio del cambio espectral. El ajuste individual ayudó al piano, pero quedó por debajo del fijo en conjunto. No modifica audio ni guías.

<a id="zh"></a>
## 简体中文

在原有六段独奏录音中选取未使用的片段，比较原始峰值、统一提前 20 ms 和逐个起音定位。音量突增时取波形首次达到阈值的位置，否则取频谱开始变化附近低能量短窗的末尾。逐个定位对钢琴有帮助，但总体不及固定偏移。仅供比较，不修改音频或编辑建议。

## Windows x64 · Python 3.12 · 44100 Hz

```text
source    12.0 s   12.1 s                             23.9 s   24.0 s
PCM       [529200 -------------------------------------------- 1058400)
score              [533610 -------------------------- 1053990)
```

| Starts | ±20 ms raw → fixed → local | ±50 ms raw → fixed → local |
|---|---:|---:|
| Piano 104 | 59 → 64 → 70 | 96 → 96 → 97 |
| Flute 25 | 4 → 4 → 3 | 12 → 13 → 14 |
| Violin 135 | 33 → 52 → 41 | 82 → 100 → 96 |
| Cello 141 | 20 → 27 → 23 | 64 → 77 → 74 |
| All 405 | 116 → 147 → 137 | 254 → 286 → 281 |

| Method | ±20 ms TP / FP / FN | ±50 ms TP / FP / FN |
|---|---|---|
| raw | 116 / 255 / 289 | 254 / 117 / 151 |
| fixed | 147 / 224 / 258 | 286 / 85 / 119 |
| local | 137 / 234 / 268 | 281 / 90 / 124 |

## Replay

Use all six SHA-256 pinned pairs from [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json) and [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json). See [MusicNet attribution and file instructions](onsets.md) and [fixed shift study](timing.md). Only the passages are new. Score-aligned labels have uncertainty. No independent performer or DAW validation.

```sh
python onset_refine.py /path/to/pairs new-report.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_refine test_onset_compare test_onset_timing
```

[onset_refine.py](../../../../../../examples/sdk/audio-analysis/onset_refine.py) writes a new JSON file. A changed input or incomplete passage raises ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_refine.py) require OSTF_MUSICNET. Without it they skip.

- evaluate(samples, labels, start) takes 529200 mono samples, absolute annotation frames in the scoring interval and the source start frame. The returned events preserve both peak and estimated frame, the rule, RMS and spectral evidence. Confidence is null. No labels drive estimation.
- Search four 441-frame hops back from each log-flux peak until flux stops declining or drops to a quarter of the peak. Scan 220-frame RMS cells from four hops before the peak to one hop after. For a rise over 3× reaching half the local maximum, find the first absolute sample reaching max(3 × previous RMS, current RMS / 4). Otherwise use the end of the lowest-RMS cell starting within one hop of the spectral foot.
- Crop after adjustment. Re-match within each take and pool TP, FP and FN for overall and byInstrument. F1 = 2 TP / (2 TP + FP + FN), null for a zero denominator. Holding the raw ±50 ms pairs fixed, local absolute errors versus the fixed shift improved for 129, worsened for 124 and tied for 1.
