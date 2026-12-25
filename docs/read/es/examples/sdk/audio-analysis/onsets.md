# MusicNet · onset-comparison/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/onsets.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/onsets.md) [![Español](../../../../../images/nav/lang-es.svg)](onsets.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/onsets.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/onsets.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Timing / 時刻補正 / Ajuste temporal / 时间校正](timing.md) · [Español](#es) · [简体中文](#zh) · [Audio Analysis](README.md)

機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

<a id="ja"></a>
## 日本語

連続して演奏する独奏から発音マーカーを提案できるか調べる。各録音の先頭12秒を読み、前後100 msを除いて採点した。楽譜と録音を自動照合した注釈にも誤差がある。開始フレームが同じ和音は1件にまとめた。表は一致、余分な検出、見逃しの順。弦楽器では許容幅の影響が大きい。試作方式は比較専用で、編集候補を変更しない。

<a id="en"></a>
## English

Can continuous solo playing provide reliable attack markers? We read the first 12 seconds per take and excluded 100 ms at each end from scoring. Score-aligned labels can be inaccurate. Chord notes starting on the same frame count once. The table shows matches, extra detections and misses. Timing tolerance matters especially for strings. The experimental detector leaves guide generation unchanged.

<a id="es"></a>
## Español

Se evalúan los marcadores de ataque en solos continuos. De los primeros 12 segundos se excluyen 100 ms en cada extremo al puntuar. Las anotaciones alineadas con la partitura pueden tener errores. Las notas simultáneas cuentan una vez. La tabla muestra coincidencias, detecciones adicionales y omisiones. La tolerancia afecta especialmente a las cuerdas. El detector experimental no cambia las propuestas.

<a id="zh"></a>
## 简体中文

评估连续独奏中的起音标记。每段读取前 12 秒，评分时首尾各排除 100 ms。乐谱与录音对齐的标注也可能有误。同帧开始的和弦只计一次。表中依次为匹配、多检、漏检。弦乐对时间容差尤为敏感。实验方法仅用于比较，不改变编辑建议。

## Windows x64 · Python 3.12 · TP / FP / FN

| MusicNet | Starts | RMS ±50 ms | Flux ±20 ms | Flux ±50 ms | Flux F1 ±50 ms |
|---|---:|---:|---:|---:|---:|
| 2310 Piano | 105 | 1/0/104 | 63/32/42 | 93/2/12 | 0.930 |
| 2204 Flute | 26 | 0/0/26 | 8/15/18 | 17/6/9 | 0.694 |
| 2191 Violin | 64 | 0/0/64 | 13/44/51 | 33/24/31 | 0.545 |
| 2298 Cello | 62 | 0/1/62 | 7/36/55 | 23/20/39 | 0.438 |

```text
log-flux/1 · matched / 257                 1 █ ≈ 10
±20 ms   █████████                 91
±50 ms   █████████████████        166
```

## Replay

[MusicNet, Thickstun et al.](https://zenodo.org/records/5120004) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the dataset. Individual performances have separate Creative Commons or public domain provenance. Check the track sources in musicnet_metadata.csv before reuse. No audio or labels included. [Mirror](https://huggingface.co/datasets/DreamyWanderer/MusicNet) pinned in [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json). Only four passages, including train and test files, for exploratory comparison.

Place the unmodified WAV and CSV pairs under their numeric filenames in a local folder. Expand the manifest mirror pattern using each split, id and extension. Run from this directory with a new output path.

```sh
python onset_compare.py /path/to/pairs comparison.json
python -m unittest test_onset_compare
```

[onset_compare.py](../../../../../../examples/sdk/audio-analysis/onset_compare.py) checks both SHA-256 values and the mono float32 WAV layout before scoring. A mismatch raises ValueError. This reader does not expand SDK PCM support. [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_compare.py) need no downloads.

* Source frames at 44100 Hz, processed [0,529200), scored [4410,524790). Original CSV start_time. No resampling or alignment adjustment.
* rms-rise/1 uses the [existing detector](../../../../../../examples/sdk/audio-analysis/analysis.py). log-flux/1 uses 1024-point periodic Hann windows, hop 441, positive differences of log(1 + magnitude), threshold 1.5 × local 17-hop median + 1, two-hop local peaks and a six-hop hold. Timestamp at the current window center. Offline lookahead required.
* match(reference, detected, tolerance) returns a dict. Pair once within inclusive 882 or 2205 frames, maximize count then minimize total absolute error. Each pair lists reference then detection. Precision = TP / detections, recall = TP / starts, F1 = 2 TP / (detections + starts). Undefined ratios and median absolute error without matches are null. These metrics describe agreement with annotations, not calibrated confidence.
