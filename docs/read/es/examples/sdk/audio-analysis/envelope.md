# Onset envelopes · onset-envelope/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/envelope.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/envelope.md) [![Español](../../../../../images/nav/lang-es.svg)](envelope.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/envelope.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/envelope.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

位相から追加した発音候補の前後で、音量と波形の一次差分を測る。別の6区間では、音量が下がる候補を除くと余分な検出が5件減り、正しい発音も2件失った。音量がほぼ一定で注釈に一致しなかった59件のうち44件は音符の途中だった。音量の変化だけでは個々の音の持続や減衰を断定できないため、編集候補は変更しない。

<a id="en"></a>
## English

We measured level and first differences around phase additions. On six separate passages, rejecting declining levels removed five extras and two correct detections. Of 59 unmatched additions with steady level, 44 were inside annotated notes. Overall level cannot establish the state of a single note. Guides are unchanged.

<a id="es"></a>
## Español

Se midieron el nivel y las primeras diferencias alrededor de los candidatos de fase. En seis pasajes distintos, excluir niveles decrecientes eliminó cinco detecciones adicionales y dos aciertos. De 59 candidatos de nivel estable sin coincidencia, 44 estaban dentro de notas anotadas. El nivel global no determina el estado de una nota individual. Las guías no cambian.

<a id="zh"></a>
## 简体中文

测量相位补入候选前后的音量和波形一阶差分。在另外六个片段中，排除音量下降的候选减少了 5 个多检，也损失了 2 个正确匹配。音量平稳而未匹配的 59 个候选中，44 个位于标注音符内部。整体音量无法确定单个音符的状态。编辑建议保持不变。

## Windows x64 · Python 3.12 · MusicNet

```text
ms     −40     −30     −20     −10       0      10      20      30      40
        |-------|-------|-------|--------|-------|-------|-------|-------|
        [     median before     )        ↑       [     median after      )
                                  candidate frame
```

| Evaluation | TP / FP / FN ±20 ms | TP / FP / FN ±50 ms | Repeats ±50 ms |
|---|---:|---:|---:|
| Guarded | 111 / 212 / 257 | 220 / 103 / 148 | 15/21 |
| Phase | 115 / 283 / 253 | 230 / 168 / 138 | 16/21 |
| Rising only | 111 / 212 / 257 | 220 / 103 / 148 | 15/21 |
| Rising or steady | 114 / 277 / 254 | 228 / 163 / 140 | 16/21 |
| Also allow rising first differences during decay | 114 / 277 / 254 | 228 / 163 / 140 | 16/21 |

| Phase additions ±50 ms | Matched | Inside note | Outside note | Unpaired near start |
|---|---:|---:|---:|---:|
| Steady | 9 | 44 | 15 | 0 |
| Decaying | 2 | 3 | 2 | 0 |

## Replay

Use the [six piano pairs](../../../../../../examples/sdk/audio-analysis/balanced.json) and [MusicNet provenance and rights instructions](onsets.md). The new intervals use the same recordings. No reference audio or annotations are bundled.

```sh
python onset_envelope.py /path/to/six-pairs calibration.json --calibration
python onset_envelope.py /path/to/six-pairs evaluation.json
OSTF_BALANCED_MUSICNET=/path/to/six-pairs python -m unittest test_onset_envelope test_onset_balanced
```

[onset_envelope.py](../../../../../../examples/sdk/audio-analysis/onset_envelope.py) creates a new report. Invalid bindings or overlapping passages raise ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_envelope.py) skip without OSTF_BALANCED_MUSICNET.

* Calibration replays the [balanced comparison](balanced.md). All nine declining additions were unmatched at ±50 ms. In evaluation, use the earliest disjoint whole-second start with the largest repeat count up to four per take. The 12 s intervals start at 62, 59, 42, 49, 117 and 101 s in manifest order. Score the inner 11.8 s. Take 2214 has only one repeat.
* level_context(samples, frame, rate, *, start=0) returns a dict of absolute source bounds, rate, linear RMS per 10 ms cell, first-difference RMS within each cell, two dB changes and a state. Mono normalized PCM at 24000, 44100 or 48000 Hz. The study uses 44100 Hz. Missing context, non-finite samples in the window, invalid clocks or unsupported rates raise ValueError. No padding or resampling.
* Change = 20 log10(after / before) using the outer three-cell medians floored at 0.000001. All cells at or below the floor give quiet. Otherwise ≥3 dB means rising, ≤−3 dB decaying, and intermediate values steady. Confidence is null. Only [phase additions](phase.md) are filtered. The first-difference exception requires a rise of at least 3 dB during decay.
* audit50 compares each original phase addition to its one-to-one match. Unmatched markers within 50 ms of any annotated start are near-start. Remaining markers with any active note in [start, end) are inside-note, otherwise outside-note. These categories use annotations only after detection. The number of paired additions may differ from net new matches because pairs can be reassigned. No voice, realtime or DAW verification.
