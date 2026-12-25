# Harmonic continuity · onset-harmonics/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/harmonics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/harmonics.md) [![Español](../../../../../images/nav/lang-es.svg)](harmonics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/harmonics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/harmonics.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Repeats / 同音再発音 / Repeticiones / 同音再发音](repeat.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

波形の急な変化から拾い直した発音に対し、前後で強い周波数とその整数倍の成分が続き、音量の落ち込みも小さい場合だけ除外を試した。別録音4本の±50 msの照合で正しい対応232件を維持し、余分な検出が4件減った。減ったのはピアノ2232だけで、フルートでは変化がなかった。同音再発音は9件中6件が両方式で一致した。持続音の揺れやビブラートを確定する機能ではなく、編集候補は変更しない。

<a id="en"></a>
## English

We tested removing only transient recoveries with a stable dominant peak, a shared harmonic and no deep level dip. At ±50 ms all 232 matched pairs survived across four separate recordings. Four extras disappeared, all on piano 2232. Flute was unchanged. Both methods matched six of nine repeated starts. This experiment identifies neither vibrato nor musical intent and leaves guides unchanged.

<a id="es"></a>
## Español

Solo se probó descartar recuperaciones transitorias con pico dominante estable, un armónico común y sin caída profunda de nivel. En cuatro grabaciones distintas se conservaron los 232 pares a ±50 ms. Las cuatro detecciones adicionales eliminadas pertenecían al piano 2232. La flauta no cambió. Ambos métodos detectaron seis de nueve repeticiones. El ensayo no identifica vibrato ni modifica las guías.

<a id="zh"></a>
## 简体中文

仅对瞬态规则找回的候选试验过滤。当主峰稳定、存在共同谐波且音量没有明显下降时才排除。另四段录音在 ±50 ms 下保留全部 232 对匹配，减少的 4 个多检均来自钢琴 2232，长笛无变化。两种方法都匹配了 9 个同音再发音中的 6 个。实验不判定颤音，不修改编辑建议。

## Windows x64 · Python 3.12 · MusicNet

```text
                   unshifted spectral peak
                            ↓
FFT centers (ms)    −40   −20   +20   +40
level (10 ms RMS)   | | | | | | | | |
                        |← dip →|
```

| Evaluation | Combined TP / FP / FN | Guarded TP / FP / FN | Repeat matches before → after |
|---|---:|---:|---:|
| Piano ±50 ms | 185 / 30 / 39 | 185 / 26 / 39 | 6 → 6 of 8 |
| Flute ±50 ms | 47 / 11 / 9 | 47 / 11 / 9 | 0 → 0 of 1 |
| All ±50 ms | 232 / 41 / 48 | 232 / 37 / 48 | 6 → 6 of 9 |
| All ±20 ms | 125 / 148 / 155 | 125 / 144 / 155 | 2 → 2 of 9 |

## Replay

Follow [MusicNet attribution and file instructions](onsets.md). Use [harmonics.json](../../../../../../examples/sdk/audio-analysis/harmonics.json) with the mirror in [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json) for evaluation and [transients.json](../../../../../../examples/sdk/audio-analysis/transients.json) for calibration. The study checks recording IDs and WAV and CSV hashes against earlier manifests. Performers can overlap. No recording or annotation files included.

```sh
python onset_harmonics.py /path/to/pairs evaluation.json
python onset_harmonics.py /path/to/pairs calibration.json --calibration
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_harmonics test_onset_transient
```

[onset_harmonics.py](../../../../../../examples/sdk/audio-analysis/onset_harmonics.py) creates a new report. Overlapping inputs, asset mismatches, invalid durations and insufficient context raise ValueError. Without OSTF_MUSICNET the [recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_harmonics.py) skip.

* The first 12 seconds of the four new takes had no qualifying repeats. We selected seconds 48–60 using annotations before scoring. Scored bounds are [2121210,2641590) at 44100 Hz. This sample favors repeated starts. Calibration replays the previous five takes at 0–12 s. At ±50 ms it kept all 272 matches and reduced extras from 58 to 57.
* continuity(samples, peak) takes mono float samples and a passage-relative spectral peak frame. Four 1024-frame Hann spectra yield interpolated dominant peaks in 180–1500 Hz. A common multiple from 2 to 5 must have a local peak within one bin at ≥5% of the dominant magnitude in every window. Dominant frequency is not necessarily the fundamental.
* The continuous state requires that common multiple, ≤55 cents total spread and a minimum central RMS at least half the maximum across eight 441-frame cells. Otherwise the result is insufficient, pitch-change or level-dip. classify(samples, events, start) records these features at absolute source peaks. Only [transient exceptions](transient.md) marked continuous are suppressed for comparison. The −882 frame placement stays fixed. No confidence or edits are inferred.
* For scoring only, adjacent distinct annotated starts must share a MIDI note with the earlier note ending between 100 ms before and 50 ms after the later start. Chords count once. This proxy can miss repeated notes in interleaved parts. Matching is one-to-one per take. Counts do not establish a cause for an unmatched peak. No voice, DAW or realtime validation.
