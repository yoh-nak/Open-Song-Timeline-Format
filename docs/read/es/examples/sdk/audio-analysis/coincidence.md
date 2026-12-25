# Harmonic coincidence · onset-coincidence/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/coincidence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/coincidence.md) [![Español](../../../../../images/nav/lang-es.svg)](coincidence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/coincidence.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/coincidence.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[Balanced takes / 録音別比較 / Comparación por toma / 分录音比较](balanced.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

異なる周波数成分で位相の進み方が同じ時間帯に変わるかを調べた。前回の位相方式に緩い条件を加えると、別区間で±50 msの一致211件をすべて維持し、余分な検出を72件から66件に減らせた。同音再発音は19件中16件のまま。位相による追加を行わない場合は余分な検出が49件にとどまるため、自動編集には使わない。

<a id="en"></a>
## English

We checked whether phase advance changed in different frequency bins during the same interval. A relaxed rule preserved all 211 pairs at ±50 ms and reduced extras from 72 to 66 on separate passages. Repeat matches stayed at 16 of 19. Without phase additions there were only 49 extras, so guides remain unchanged.

<a id="es"></a>
## Español

Se comprobó si el avance de fase cambiaba en varias bandas en el mismo intervalo. La regla flexible conservó los 211 pares a ±50 ms y redujo las detecciones adicionales de 72 a 66 en otros pasajes. Se mantuvieron 16 de 19 repeticiones. Sin añadir candidatos por fase hubo solo 49 detecciones adicionales. Las guías no cambian.

<a id="zh"></a>
## 简体中文

检验不同频率分量的相位推进是否在同一时间段内变化。较宽松的条件在其他片段中保留了 ±50 ms 内的全部 211 对匹配，多检从 72 降至 66。同音再发音仍为 19 次中命中 16 次。不按相位补入候选时仅有 49 次多检，因此不更改编辑建议。

## Windows x64 · Python 3.12 · 44100 Hz

```text
2203 · calibration · flute · frame 2873186
                       step 1       step 2
bin A                   0.179        0.674 rad
bin B                   0.221        0.012 rad
≥ 0.175 rad               2            1
≥ 0.350 rad               0            1
```

| Evaluation | TP / FP / FN ±20 ms | TP / FP / FN ±50 ms | Repeats ±50 ms |
|---|---:|---:|---:|
| Guarded, no additions | 106 / 148 / 174 | 205 / 49 / 75 | 16/19 |
| Previous phase | 109 / 174 / 171 | 211 / 72 / 69 | 16/19 |
| Strict | 108 / 163 / 172 | 208 / 63 / 72 | 16/19 |
| Strict count control | 107 / 164 / 173 | 207 / 64 / 73 | 16/19 |
| Relaxed | 109 / 168 / 171 | 211 / 66 / 69 | 16/19 |
| Relaxed count control | 108 / 169 / 172 | 208 / 69 / 72 | 16/19 |

## Replay

Use the four [MusicNet pairs and attribution instructions](onsets.md) for 2202 and 2232 in [harmonics.json](../../../../../../examples/sdk/audio-analysis/harmonics.json) and 2203 and 2411 in [transients.json](../../../../../../examples/sdk/audio-analysis/transients.json). No audio or annotation files included.

```sh
python onset_coincidence.py /path/to/pairs calibration.json --calibration
python onset_coincidence.py /path/to/pairs evaluation.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_coincidence test_onset_phase
```

[onset_coincidence.py](../../../../../../examples/sdk/audio-analysis/onset_coincidence.py) writes a new JSON file. Invalid asset bindings, incomplete context and overlapping calibration and evaluation passages raise ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_coincidence.py) skip without OSTF_MUSICNET.

* Calibration replays the [previous phase evaluation](phase.md). The strict rule lost one of 22 repeat matches at ±50 ms. The relaxed rule kept all 22 and reduced extras from 59 to 57. We inspected these matches to choose the thresholds. Evaluation uses 2202 at 84–96 s, 2203 at 96–108 s, 2232 at 24–36 s and 2411 at 72–84 s. Scoring excludes 100 ms per edge. The same recordings are reused, and 15 of 19 repeat labels come from 2411.
* The phase detector initially selects by the median of per-bin maxima. With include_steps=True each partial also records both absolute wrapped phase residuals. With FFT centers at −20, −10, 0 and +10 ms relative to the peak, the two overlapping triplets span −20 to 0 and −10 to +10 ms. Coincidence means a shared triplet, not sample-accurate simultaneity.
* coincidence(partials, threshold) returns distinct qualifying FFT bin numbers for each triplet and passes when either contains at least two. Gates are inclusive at 0.35 rad and 0.175 rad. filter_peaks(analysis) removes only phase additions. Controls retain the same number of additions per passage by descending original phase score, breaking ties by earlier source frame. No gaps are refilled.
* The original detector and its default JSON are unchanged. Every method re-matches one-to-one within each recording. gained and lost compare repeat labels with guarded. gainedVsPhase and lostVsPhase compare with the previous phase method. Neither simultaneous phase changes nor annotations prove musical intent. No calibrated confidence, DAW, voice or realtime testing.
