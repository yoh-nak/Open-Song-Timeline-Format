# String attacks · onset-timing/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/timing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/timing.md) [![Español](../../../../../images/nav/lang-es.svg)](timing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/timing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/timing.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Refinement / 個別推定 / Ajuste individual / 逐个定位](refinement.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

弦楽器の発音マーカーを一律に早めてよいかを調べた。前回の2録音で検出が注釈より約20 ms遅れたため、別の2録音を採点する前に補正量を−882フレームに固定した。下図は評価用録音の注釈121件との一致数。再照合では一致が増えたが、元の対応を固定すると60件のうち20件で誤差が増えた。注釈にもずれがあり得るため、自動補正や編集候補には使わない。

<a id="en"></a>
## English

Should string attack markers move earlier? Two previous passages suggested a delay near 20 ms. We froze a −882 frame shift before scoring two different recordings. The chart counts matches against 121 annotated starts. Re-matching found more pairs, but 20 of the original 60 pairs became less accurate. Score alignment can also be imperfect. The study changes no guides or audio.

<a id="es"></a>
## Español

¿Conviene adelantar los ataques de cuerda? Dos pasajes anteriores indicaron un retraso de unos 20 ms. Se fijó un ajuste de −882 fotogramas antes de evaluar otras dos grabaciones. El gráfico cuenta coincidencias con 121 inicios anotados. El nuevo emparejamiento encontró más coincidencias, pero empeoraron 20 de los 60 pares originales. Las anotaciones también pueden tener errores. No se modifican las guías ni el audio.

<a id="zh"></a>
## 简体中文

弦乐起音标记是否应统一提前？原有两段录音显示约 20 ms 的延迟，因此在评估另两段录音前将偏移量固定为 −882 帧。下图以 121 个起音标注为参照。重新配对后匹配数增加，但原有 60 对中有 20 对误差变大。标注本身也可能有偏差。本实验不会修改编辑建议或音频。

## Evaluation · 44100 Hz · Windows x64 · Python 3.12

```text
           raw                 −882 frames          1 █ ≈ 5 matches
±20 ms     ████           19   ███████          34
±50 ms     ████████████   60   ██████████████   70
```

| Take | Starts | ±20 ms TP/FP/FN | ±50 ms TP/FP/FN | ±50 ms median signed frames | Fixed pairs better / worse |
|---|---:|---|---|---|---|
| Violin 2659 | 56 | 12/46/44 → 23/36/33 | 39/19/17 → 41/18/15 | +1083 → +275 | 25 / 14 |
| Cello 2217 | 65 | 7/30/58 → 11/26/54 | 21/16/44 → 29/8/36 | +1494 → +988 | 15 / 6 |

## Replay

Follow the [MusicNet provenance, rights and file instructions](onsets.md). Use 2191 and 2298 from [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json) and 2659 and 2217 from [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json) with the same pinned mirror. Each WAV and CSV is checked by SHA-256. The study roles are local to this experiment and independent of the mirror's train/test paths. One 11.8 s scoring interval per track. No performer independence assumed.

```sh
python onset_timing.py /path/to/pairs timing.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_compare test_onset_timing
```

[onset_timing.py](../../../../../../examples/sdk/audio-analysis/onset_timing.py) reads the first 12 s and writes a new file. A changed asset or repeated recording raises ValueError. Without OSTF_MUSICNET the [recording regression](../../../../../../examples/sdk/audio-analysis/test_onset_timing.py) skips. [Expected summaries](../../../../../../examples/sdk/audio-analysis/timing_expected.json) use raw 20/50 ms followed by shifted 20/50 ms, each with TP, FP, FN, signed and absolute median frame errors.

* compare_timing(reference, hits) returns a dict of source frames. Peaks are shifted before cropping to [4410,524790). One violin peak enters at the end. Each tolerance uses a fresh one-to-one match.
* Signed error = detection − annotation. Positive is late. Medians exclude unmatched events and are null without pairs. The original ±50 ms median signed errors on 2191 and 2298 were +888 and +963 frames.
* fixedPairs retains those original ±50 ms assignments within each take, including peaks that shift outside tolerance. It compares absolute errors without finding substitutes. Equal errors contribute to count only. No score, confidence or proposal is inferred from a timing shift.
