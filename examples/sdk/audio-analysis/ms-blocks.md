# Stereo correlation blocks / ステレオ相関の可変長入力 / Bloques de correlación estéreo / 立体声相关性可变块输入

[Rolling statistics](ms-rolling.md) · [Stereo rates / 相関のレート指定 / Muestreo estéreo / 立体声采样率](ms-rates.md) · [Measurement bins / 測定点と時間 / Frecuencias y tiempos / 频点与时长](ms-measurement.md) · [Meter duration / 集計時間の指定 / Duración del medidor / 统计时长](ms-duration.md) · [Source](onset_ms_correlation.py) · [Tests](test_onset_ms_blocks.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44100 Hz · source frames [start,end) · trailing 3 windows
9000       11048       13096       15144       17192       19240    19377
 |--- 1 -----|--- 2 -----|--- 3 -----|--- 4 -----|--- 5 -----|--137--|
                         |-------- last result -------------|pending|
```

### 日本語
ホストから左右別の可変長ブロックを受け取り、2048フレームがそろうたびに結果を返します。最後の結果の対象は直近3窓で、末尾137フレームは未解析です。再生中は pending_frames で保留範囲を参照できます。停止・シーク時は reset で保留範囲を取得し、ゼロ埋めせず左右の入力と集計履歴を破棄します。

### English
Feed variable planar blocks and receive one result per complete 2048 frames. The last result spans three windows, with 137 frames pending. Inspect the tail using pending_frames during playback. On stop or seek, reset returns the pending range and clears both channels and history without padding.

### Español
Envíe bloques variables con canales separados. Cada 2048 muestras por canal se obtiene un resultado. El último abarca tres ventanas y quedan 137 muestras por canal. Consulte pending_frames durante la reproducción. Al parar o saltar, reset devuelve el intervalo pendiente y borra los canales y el historial sin rellenar.

### 中文
左右声道分开输入可变长度块，每满2048帧返回一项结果。最后一项覆盖最近三个窗口，尾部137帧待分析。播放时可通过 pending_frames 查询。停止或跳转时 reset 返回待分析范围并清除双声道缓存与历史，不补零。

```python
from onset_ms_correlation import RollingStereoBlocks, matched

meter = RollingStereoBlocks(500, windows=3)
_, x, _ = next(matched(8130))
audio = x * 5 + x[:137]
rows = []
for i in range(0, len(audio), 127):
    block = audio[i:i+127]
    rows.extend(meter.process(block, block, 9000+i))
assert len(rows) == 5
assert rows[-1]["frames"] == [13096, 19240]
assert rows[-1]["availableAtFrame"] == 19240
assert meter.pending_frames() == [19240, 19377]
assert meter.reset() == [19240, 19377]
assert meter.pending_frames() is None
```

`RollingStereoBlocks(hz, windows=None, *, duration_ms=None, min_power=0.0, sample_rate=44100)` · [rolling parameters and output fields](ms-rolling.md).
`process(left, right, start) -> list[dict]` · equal-length finite float blocks · contiguous nonnegative integer source frames · first nonempty block sets origin · empty block preserves state · 0…n complete results · availableAtFrame is a source position, not host delivery time.
Invalid frame, discontinuity, unequal length or nonfinite samples → ValueError. Power overflow → OverflowError or ValueError. Retry entire rejected block at the same position.
`pending_frames() -> list[int] | None` · unprocessed range without mutation.
`reset() -> list[int] | None` · same range before clearing position, tail and history.

Windows x64 Python 3.12.16 · offline reference · memory allocation · no SDK export, DAW or real-time tests.
63 cases = {330, 500, 700} Hz × {1, 3, 8} windows × {1, 64, 127, 2048, 4097, mixed, whole} frames · 5 results each · exact fixed-window comparison.

```sh
python -m unittest test_onset_ms_blocks
```
