# Attack candidates · onset-candidates/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/candidates.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/candidates.md) [![Español](../../../../../images/nav/lang-es.svg)](candidates.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/candidates.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/candidates.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Persistence / 持続性 / Persistencia / 持续性](persistence.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

音符の開始候補を拾う際、近接した山のうち周囲に比べて強いものを優先した。6録音の12〜24秒で調整し、同じ録音の24〜36秒で検証した。図は評価区間の注釈433件に対する結果。±50 msでは見逃しが28件減り、余分な検出が22件増えた。特にフルートでは余分な検出が増えたため、編集候補の既定動作は維持する。各候補について元のピーク、補正後の位置、しきい値、採否、近接して優先されたピークを確認できる。

<a id="en"></a>
## English

We prioritized nearby peaks by height relative to the local threshold. We tuned on seconds 12–24 and evaluated seconds 24–36 of the same six recordings. The diagram covers 433 annotated starts. At ±50 ms there were 28 fewer misses and 22 more extra detections. Flute produced many extra detections, so default guide generation remains unchanged. Each candidate records the original peak, adjusted frame, threshold, decision and any competing peak that took priority.

<a id="es"></a>
## Español

Se priorizaron los picos por su altura relativa al umbral local. El ajuste usó los segundos 12–24 y la evaluación los segundos 24–36 de las mismas seis grabaciones. La figura cubre 433 inicios anotados. A ±50 ms hubo 28 omisiones menos y 22 detecciones adicionales más, especialmente en la flauta. Las guías no cambian. Se conserva el pico, la posición ajustada, el umbral, la decisión y el pico prioritario si lo hay.

<a id="zh"></a>
## 简体中文

在相邻峰值中优先选择相对局部阈值更高的峰。使用六段录音的第 12–24 秒调参，在同一批录音的第 24–36 秒验证。图中有 433 个起音标注。在 ±50 ms 下，漏检减少 28 个，多检增加 22 个。长笛的多检尤其明显，因此保留原有编辑建议。每个候选均记录原始峰值位置、校正位置、阈值、选择结果以及优先保留的相邻峰。

## Windows x64 · Python 3.12 · 44100 Hz

```text
±50 ms             matched        missed       extra
baseline             285            148          91
ranked               313            120         113
change               +28            −28         +22
```

| Evaluation | Baseline TP / FP / FN | Ranked TP / FP / FN |
|---|---:|---:|
| Piano ±50 ms | 92 / 8 / 20 | 91 / 7 / 21 |
| Flute ±50 ms | 27 / 13 / 13 | 29 / 24 / 11 |
| Violin ±50 ms | 76 / 44 / 52 | 82 / 50 / 46 |
| Cello ±50 ms | 90 / 26 / 63 | 111 / 32 / 42 |
| All ±50 ms | 285 / 91 / 148 | 313 / 113 / 120 |
| All ±20 ms | 143 / 233 / 290 | 153 / 273 / 280 |

## Replay

Use the six [MusicNet pairs and rights information](onsets.md) in [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json) and [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json). No recordings or annotations are distributed. Results describe separate passages from these performances only. Score-derived labels can be imprecise.

```sh
python onset_candidates.py /path/to/pairs calibration.json --calibration
python onset_candidates.py /path/to/pairs evaluation.json
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_candidates test_onset_compare test_onset_timing test_onset_refine
```

[onset_candidates.py](../../../../../../examples/sdk/audio-analysis/onset_candidates.py) writes a new JSON file. Inputs use the same SHA-256 and layout checks as [the previous comparison](refinement.md). A missing full interval or baseline mismatch raises ValueError. Without OSTF_MUSICNET the [recording regression](../../../../../../examples/sdk/audio-analysis/test_onset_candidates.py) skips.

* Calibration used [529200,1058400). We compared ranked selection with and without three-hop smoothing (1:2:1), threshold multipliers 1.25, 1.4 and 1.5, and minimum spacings of 60, 90 and 110 ms. Highest pooled ±50 ms F1 on the calibration passages was 0.760, versus 0.737 for baseline. Settings were frozen before evaluation.
* Evaluation reads [1058400,1587600) and scores [1062810,1583190). Both methods use the same log-flux peaks, no smoothing and a −882 frame adjustment. Baseline keeps the first peak above 1.5 × the 17-hop median + 1, with 60 ms spacing. Ranked uses 1.25 × median + 1, orders by flux divided by threshold, then earlier frame, and requires 90 ms spacing. This is offline selection across a whole passage. Relative height is not a probability.
* evaluate(samples, labels, start) returns a dict for a 12 s mono interval with sorted, distinct absolute start labels inside the scoring bounds. peaks lists local maxima in time order. peak and blockedBy are unshifted absolute frames. frame is adjusted. Context peaks participate in selection but only adjusted frames inside the scoring interval enter the counts.
* Each score uses fresh one-to-one matching. A missed annotation is classified in priority order by peaks inside tolerance: already paired, rejected by spacing, below threshold, or no peak. Ranked ±50 ms counts were 13, 19, 79 and 9. Extra detections have a competing annotation inside tolerance (0), a nearest label outside tolerance within 100 ms (88), or none within 100 ms (25). These are traceable categories, not evidence of musical intent.
* overall and byInstrument pool counts after matching each passage separately. F1 = 2 TP / (2 TP + FP + FN), null for an empty denominator. No changes to the SDK, audio or approved guides.
