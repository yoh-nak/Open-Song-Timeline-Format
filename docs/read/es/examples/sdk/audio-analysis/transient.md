# Transients · onset-transient/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/transient.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/transient.md) [![Español](../../../../../images/nav/lang-es.svg)](transient.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/transient.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/transient.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · [Harmonics / 倍音 / Armónicos / 谐波](harmonics.md) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

持続性の判定で除外した発音を、波形の急な変化から拾い直せるか調べた。別録音5本で±50 ms以内の一致が5件増え、余分な検出も6件増えた。フルートは余分な検出だけが増えた。音の長さは採点にだけ使い、同時に始まる音に150 ms以下のものがあれば短い発音と数える。これは波形の立ち上がり時間とは異なる。比較専用で編集候補は変更しない。

<a id="en"></a>
## English

We tested whether rapid waveform changes recover starts rejected by persistence. Five separate recordings gained five matches and six extra detections at ±50 ms. Flute gained only extras. Duration is used for scoring only. An onset is short if any simultaneous annotated note lasts at most 150 ms. This does not measure waveform rise time. Guide generation is unchanged.

<a id="es"></a>
## Español

Se evaluó si los cambios bruscos recuperan ataques descartados por persistencia. En cinco grabaciones distintas se ganaron cinco coincidencias y seis detecciones adicionales a ±50 ms. En flauta solo aumentaron las detecciones adicionales. La duración solo interviene en la evaluación. Un inicio es breve si alguna nota simultánea dura hasta 150 ms. Esto no mide el tiempo de subida. Las guías no cambian.

<a id="zh"></a>
## 简体中文

检验波形突变能否找回因持续性不足而被排除的起音。在另五段录音中，±50 ms 内多匹配了 5 个，同时多检增加 6 个。长笛只增加了多检。时长仅用于评分，同帧开始的音符中只要有一个标注时长不超过 150 ms，就计作短音起点。该时长并非波形上升时间。编辑建议不变。

## Windows x64 · Python 3.12 · MusicNet

```text
first differences around the original spectral peak · 44100 Hz
−1320             −440       0       +440             +1320 frames
  |  before × 4     |  center × 4      |   after × 4     |
       median           maximum             median
```

| Evaluation | Ranked TP / FP / FN | Persistent TP / FP / FN | Combined TP / FP / FN | Short matches, persistent → combined |
|---|---:|---:|---:|---:|
| Piano ±50 ms | 243 / 46 / 79 | 233 / 40 / 89 | 238 / 41 / 84 | 96 → 98 of 153 |
| Flute ±50 ms | 34 / 22 / 9 | 34 / 12 / 9 | 34 / 17 / 9 | 18 → 18 of 21 |
| All ±50 ms | 277 / 68 / 88 | 267 / 52 / 98 | 272 / 58 / 93 | 114 → 116 of 174 |
| All ±20 ms | 157 / 188 / 208 | 149 / 170 / 216 | 152 / 178 / 213 | 63 → 63 of 174 |

## Replay

Follow [MusicNet attribution and file instructions](onsets.md). For evaluation use [five pairs](../../../../../../examples/sdk/audio-analysis/transients.json) with the mirror in [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json). For calibration use the six pairs in that manifest and [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json). IDs and WAV and CSV hashes must be distinct across sets. Performers may overlap. No recordings, annotations or models are distributed.

```sh
python onset_transient.py /path/to/pairs evaluation.json
python onset_transient.py /path/to/pairs calibration.json --calibration
OSTF_MUSICNET=/path/to/pairs python -m unittest test_onset_transient test_onset_persistence
```

[onset_transient.py](../../../../../../examples/sdk/audio-analysis/onset_transient.py) writes a new JSON file. Overlapping or changed assets, invalid durations and insufficient context raise ValueError. [Recording tests](../../../../../../examples/sdk/audio-analysis/test_onset_transient.py) skip without OSTF_MUSICNET.

* Calibration used seconds 36–48 from the [persistence study](persistence.md). At ±50 ms, 7 of 12 lost matches were short. The exception restored 5 of those 7 and 6 of 12 overall. Evaluation used seconds 0–12 of other recordings, scoring [4410,524790). Only 2 of 6 short losses were recovered at ±50 ms and 0 of 4 at ±20 ms.
* transient(samples, peak) takes a mono passage and a passage-relative peak index. It returns RMS levels of first differences in 220-frame cells as shown above. Ratio = center maximum / max(before median, after median, 0.000001). The experiment fixed 1.08 after inspecting calibration levels. It is a heuristic with no calibrated confidence.
* rescue(samples, events, start) accepts absolute peaks from the ranked detector. It preserves the −882 frame placement and keeps persistence ≥ 0.04 or ratio ≥ 1.08. Each event retains evidence and a decision. No duration or annotation is used by this step.
* compare(events, lengths, start) re-matches each method independently. Changes compare sets of matched annotation starts within each take. Lost = ranked minus persistent. Recovered = lost intersect combined. Displaced tracks persistent matches missing from combined. Other gains were absent from both earlier sets. Individual frames are absolute. No realtime, voice or DAW testing.
