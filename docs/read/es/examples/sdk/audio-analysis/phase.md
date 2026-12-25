# Harmonic phase · onset-phase/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/phase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/phase.md) [![Español](../../../../../images/nav/lang-es.svg)](phase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/phase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/phase.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Harmonic coincidence / 位相変化の同時性 / Coincidencia armónica / 谐波同步变化](coincidence.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

しきい値に届かない発音候補から、倍音の位相の進み方が急に変わるものを拾い直した。同じ件数を山の強さで追加する方法とも比較した。評価用4区間で±50 msの同音再発音は27件中20件から22件に増えた。全発音で余分な検出も16件増え、±20 msでは再発音の改善はなかった。編集候補の自動追加には使わない。

<a id="en"></a>
## English

We revisited weak peaks where harmonic phase advance changed abruptly. An equal-count control selected peaks by relative height. At ±50 ms, repeat matches rose from 20 to 22 of 27 across four evaluation passages. Extra detections rose by 16 overall. At ±20 ms repeat matches did not improve. No automatic guide changes.

<a id="es"></a>
## Español

Se revisaron picos débiles con cambios bruscos en el avance de fase de los armónicos. El control añadió igual número de picos por altura relativa. En cuatro pasajes, las repeticiones detectadas a ±50 ms pasaron de 20 a 22 de 27. Hubo 16 detecciones adicionales más. A ±20 ms no mejoraron las repeticiones. Las guías no cambian.

<a id="zh"></a>
## 简体中文

对谐波相位推进突变的弱峰尝试补检，并与按峰值相对高度补入相同数量候选的方法比较。四段评估中，±50 ms 内的同音再发音从 27 次中命中 20 次增至 22 次，但总体多检增加 16 次。±20 ms 内同音命中数没有改善。编辑建议不变。

## Windows x64 · Python 3.12 · 44100 Hz

```text
Hann centers relative to the original peak
−20 ms    −10 ms       0       +10 ms
   w         x         y          z
   └──── residual 1 ───┘
             └──── residual 2 ────┘
```

| Evaluation | All TP / FP / FN ±20 ms | Repeats ±20 ms | All TP / FP / FN ±50 ms | Repeats ±50 ms |
|---|---:|---:|---:|---:|
| Guarded | 93 / 145 / 174 | 11/27 | 195 / 43 / 72 | 20/27 |
| Height | 98 / 167 / 169 | 11/27 | 202 / 63 / 65 | 20/27 |
| Phase | 98 / 167 / 169 | 11/27 | 206 / 59 / 61 | 22/27 |

## Replay

Follow [MusicNet provenance and file instructions](onsets.md). Use [harmonics.json](../../../../../../examples/sdk/audio-analysis/harmonics.json) plus 2203 and 2411 from [transients.json](../../../../../../examples/sdk/audio-analysis/transients.json). All intervals exclude 100 ms at each end. Separate evaluation passages were selected for annotated repeats. Recordings and performers overlap earlier studies.

```sh
python onset_phase.py /path/to/pairs calibration.json --calibration
python onset_phase.py /path/to/pairs evaluation.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_phase test_onset_repeat test_onset_compare
```

[onset_phase.py](../../../../../../examples/sdk/audio-analysis/onset_phase.py) writes a new JSON file. Invalid bindings or incomplete context raise ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_phase.py) skip without OSTF_MUSICNET.

* Calibration replays [the previous four passages](repeat.md) at 48–60 s. Parameters were chosen after inspecting those misses. One of three was recovered at ±50 ms on 2232 (reference 2335198, estimated 2333843). Evaluation spans 2202 at 96–108 s, 2203 and 2411 at 60–72 s, and 2232 at 66–78 s. New repeat matches were 2203 (2874334 → 2873186) and 2411 (2854366 → 2852459).
* evidence(samples, peak) takes mono PCM and a passage-relative peak frame. Four 1024-frame complex spectra use 441-frame hops. Select the largest minimum magnitude across windows (bin center 180–1500 Hz, minimum 0.001). Inspect local maxima within one bin of orders 1–5 of the interpolated peak, requiring ≥5% of its minimum magnitude. This peak need not be the fundamental.
* For three complex values a, b, c in a common bin, the residual is |arg(c × a × conjugate(b)²)| in radians. Take the larger of the two residuals per bin and the median across supported peaks. Fewer than two peaks yield null. Confidence remains null.
* analyze(samples, start) retains the [guarded](harmonics.md) markers. Consider only peaks rejected by threshold at ≥65% of that threshold. Rank by residual ≥0.35 rad or by relative height. Enforce 90 ms spacing from retained and new markers, trim both lists to equal count per passage and keep the original −882 frame adjustment. Neither annotations nor the level diagnostics guide selection.
* Post-hoc diagnostic: use the [dip](repeat.md) routine centered 882 frames after each annotated repeat, including misses. The minimum / earlier maximum RMS must exceed 0.65 for a shallow dip. A zero denominator is unclassified. At ±50 ms the nine shallow repeats yielded 6 guarded, 6 height and 7 phase matches. Candidate-centered levels use a different clock anchor. Both added matches had a deeper candidate-centered dip. No voice, DAW or realtime verification.
