# Audition groups / 試聴区間の統合 / Grupos de escucha / 回听区间合并

[Review intervals](ms-alert-review.md) · [Audition context / 試聴の前後の余白 / Márgenes de escucha / 回听前后余量](ms-context.md) · [Source](onset_ms_auditions.py) · [Tests](test_onset_ms_auditions.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
source frames × 2048     0   1   2   3   4   5   6   7
order 1                  |===============|
order 3                      |===|
order 5                              |===========|
order 7                                          |===|
audition                 [0,12288)               [12288,14336)
```

### 日本語
複数帯域が同じ箇所を指すとき、重なりが続く範囲を一度に聴き直せます。例では1・3・5次の根拠をまとめ、端点だけ接する7次は別に残します。全ブロックの結果と停止・シーク時の reset の結果を順番に渡します。空の reset も境界になります。元音声やプロジェクトは変更しません。

### English
Audition overlapping bands once. Orders 1, 3 and 5 form a group, while order 7 only touches its end and stays separate. Supply every block and stop/seek reset result in order, including empty resets. No audio or project changes.

### Español
Escuche una sola vez los intervalos superpuestos. Los órdenes 1, 3 y 5 forman un grupo. El 7 solo toca el extremo y queda separado. Pase en orden los resultados de cada bloque y de cada reset al parar o saltar, incluso vacíos. No se modifica el audio ni el proyecto.

### 中文
重叠频带合并回听一次。第1、3、5阶归为一组，第7阶仅端点相接，单独保留。依次传入所有块和停止或跳转时的 reset 结果，空重置也算边界。不修改音频或项目。

```python
from onset_ms_alert_review import StereoAlertReview
from onset_ms_auditions import group_auditions

meter = StereoAlertReview("take-A", 500, 2, windows=1, sample_rate=48000)
x = [0.] * 2048
x[1024] = 1.
rows = [meter.process(x*2, [-v for v in x]*2, 9000), meter.reset("stop")]
group, = group_auditions(rows)
assert group["auditionFrames"] == [9000, 13096]
assert [v["order"] for v in group["evidence"]] == [1, 3, 5, 7]
```

`group_auditions(rows, *, pre_frames=0, post_frames=0) -> list[dict]` · ordered [StereoAlertReview](ms-alert-review.md) results · closed intervals only. Include reset to close interrupted alerts. Each group carries source and settings, zero-based passIndex within this call, auditionFrames [start,end) and independent copies of the original evidence sorted by start, end and order. Reset, source/settings changes and discontinuous processed ranges start separate passes. Invalid interval alignment, coverage or source mismatch → ValueError. Pending frames never extend a group.
Windows x64 Python 3.12.16 · synthetic 44100/48000 Hz stereo · offline reference only · no playback, DAW or SDK export.

```sh
python -m unittest test_onset_ms_auditions
```
