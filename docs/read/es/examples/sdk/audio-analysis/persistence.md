# Spectral persistence · onset-persistence/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/persistence.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/persistence.md) [![Español](../../../../../images/nav/lang-es.svg)](persistence.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/persistence.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/persistence.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Transients / 瞬間的な立ち上がり / Transitorios / 瞬态](transient.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

発音後に増えたまま残る周波数成分を調べ、短い変化による余分な検出を減らせるか比較した。各録音で注釈直後50 msのRMSが下位25%の発音を低音量の目安とした。評価区間ではこの115件のうち検出済みの81件を維持したが、調整区間では3件を失った。フルートの余分な検出は18件から12件に減った。全体では正しい検出も12件減ったため、編集候補の自動除外には使わない。

<a id="en"></a>
## English

We tested whether spectral increases that persist after a peak help reject brief fluctuations. The lowest quarter by RMS in the first 50 ms after each annotation in each passage serves as a low-level proxy. Evaluation retained the same 81 of 115 quiet starts, while calibration lost three. Flute extras fell from 18 to 12. Overall, 12 matches were lost, so the filter does not remove guide candidates.

<a id="es"></a>
## Español

Se evaluó si los aumentos espectrales persistentes permiten descartar fluctuaciones breves. En cada pasaje se tomó el cuarto inferior por RMS de los 50 ms posteriores a cada anotación como indicador de bajo nivel. La evaluación conservó los mismos 81 de 115 inicios suaves, aunque la calibración perdió tres. En flauta las detecciones adicionales bajaron de 18 a 12. Se perdieron 12 aciertos en total, por lo que no se eliminan propuestas de edición.

<a id="zh"></a>
## 简体中文

比较峰值后持续增强的频率成分能否减少短暂波动造成的多检。每段按标注后 50 ms 的 RMS 排序，最低四分之一作为低音量指标。评估段的 115 个低音量起音中，原先命中的 81 个全部保留，但调参段损失了 3 个。长笛多检从 18 降至 12。整体少匹配了 12 个，因此不自动移除编辑候选。

## Windows x64 · Python 3.12 · MusicNet

```text
FFT centers relative to unshifted spectral peak (ms)
      −40     −20      0    +10     +30     +50
       ●       ●       ▲     ●       ●       ●
       └─ max ─┘             └───── min ──────┘
```

| Evaluation | Ranked TP / FP / FN | Persistent TP / FP / FN | Quiet matches before → after |
|---|---:|---:|---:|
| Piano ±50 ms | 98 / 5 / 76 | 94 / 4 / 80 | 25 → 25 of 43 |
| Flute ±50 ms | 17 / 18 / 4 | 16 / 12 / 5 | 5 → 5 of 5 |
| Violin ±50 ms | 107 / 36 / 25 | 104 / 32 / 28 | 26 → 26 of 32 |
| Cello ±50 ms | 104 / 30 / 38 | 100 / 22 / 42 | 25 → 25 of 35 |
| All ±50 ms | 326 / 89 / 143 | 314 / 70 / 155 | 81 → 81 of 115 |
| All ±20 ms | 159 / 256 / 310 | 154 / 230 / 315 | 33 → 33 of 115 |

## Replay

Use the six pinned [MusicNet pairs](onsets.md) from [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json) and [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json). These are new passages from the same recordings. Score alignment is approximate. No voice or DAW testing.

```sh
python onset_persistence.py /path/to/pairs calibration.json --calibration
python onset_persistence.py /path/to/pairs evaluation.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_persistence test_onset_candidates
```

[onset_persistence.py](../../../../../../examples/sdk/audio-analysis/onset_persistence.py) checks the original WAV and annotation hashes and writes a new JSON file. Altered inputs and incomplete passages raise ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_persistence.py) skip without OSTF_MUSICNET.

* Calibration used seconds 24–36. Of thresholds 0, 0.02, 0.04, 0.06, 0.08 and 0.10, 0.04 gave the fewest extras while keeping at least 95% of the original quiet matches by count at ±50 ms (73/76). Evaluation used seconds 36–48, scoring [1592010,2112390) at 44100 Hz.
* [Ranked selection](candidates.md) stays fixed. For each selected peak, persistence(before, after) returns the sum of positive per-bin differences between the minimum later and maximum earlier log magnitudes, divided by the mean later sum. Zero denominator yields zero. All five 1024-frame windows use the original peak clock. The offline comparison retains scores ≥ 0.04 before re-matching. All events remain available. Confidence is null.
* Quiet labels are selected independently of detection by ascending RMS then absolute frame, taking floor(N/4) per passage. RMS includes any overlapping sounds. It cannot establish note velocity. quietLost and quietGained compare matched annotation frames per take, not aggregate counts. Quiet recall and pooled F1 are null for empty denominators.
