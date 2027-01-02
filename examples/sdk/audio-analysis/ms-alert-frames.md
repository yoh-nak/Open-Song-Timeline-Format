# Stereo alert frames / 相関警告のフレーム位置 / Posición de avisos / 警告帧位置

[Thresholds](ms-release.md) · [Blocks](ms-blocks.md) · [Review intervals / 警告の確認区間 / Intervalos de revisión / 警告检查区间](ms-alert-review.md) · [Source](onset_ms_alert_frames.py) · [Tests](test_onset_ms_alert_frames.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
48000 Hz · count 2 · history 1 · source frames [start,end)
9000          11048         13096          15144    15281
 |   ρ = −1     |   ρ = −1     |   ρ = +1     | 137 |
 | first reading| confirmation| release       |pending
                              ↑ enter         ↑ release
```

### 日本語
警告が出た位置に移動するには atFrame を使います。原因を聴き直すには firstReadingFrames で最初の判定窓を参照します。音声の異常が始まった瞬間を推定する機能ではありません。通常の解除は release、無音や測定下限による解除は unavailable です。シーク前に reset で中断中の警告と未解析末尾を回収します。

### English
Use atFrame for the alert decision and firstReadingFrames to audition the first qualifying window. These do not locate the exact acoustic onset. Release indicates threshold recovery, unavailable indicates a silent or below-floor channel. Before seeking, reset returns interrupted alerts and pending frames.

### Español
Use atFrame para la decisión y firstReadingFrames para escuchar la primera ventana que cumplió la condición. No se estima el inicio acústico exacto. Release indica recuperación y unavailable un canal en silencio o bajo el umbral. Antes de saltar, reset devuelve avisos interrumpidos y el intervalo pendiente.

### 中文
用 atFrame 定位警告判定时刻，用 firstReadingFrames 回听首次满足条件的窗口。这些位置不代表声学变化的精确起点。release 表示恢复，unavailable 表示静音或低于测量下限。跳转前用 reset 取回中断的警告和待分析尾部。

```python
from onset_ms_alert_frames import StereoAlertBlocks

t = StereoAlertBlocks("take-1", 500, 2, windows=1, sample_rate=48000)
x = [0.] * 2048
x[1024] = 1.
r = t.process(x*3 + x[:137], [-v for v in x]*2 + x + x[:137], 9000)
a, b = [e for e in r["transitions"] if e["order"] == 1]
assert a["firstReadingFrames"] == [9000, 11048]
assert (a["kind"], a["atFrame"]) == ("enter", 13096)
assert (b["kind"], b["atFrame"]) == ("release", 15144)
assert r["processedFrames"] == [9000, 15144]
assert t.reset()["pendingFrames"] == [15144, 15281]
```

`StereoAlertBlocks(source_id, hz, count, *, windows=None, duration_ms=None, sample_rate=44100, min_power=0., enter=-1e-12, release=-1e-12)` · nonempty caller source ID · [meter settings](ms-duration.md) · [gate settings](ms-release.md). New instance for a new source.
`process(left, right, start) -> dict` · [block rules](ms-blocks.md) · settings, active snapshot, transitions in time then order, pendingFrames and processedFrames (newly completed windows including prior partial input, None if none). Each transition includes order, kind, correlation, status, firstReadingFrames, activatedAtFrame, frames (current pooled evidence) and atFrame (exclusive source end). The first reading may include older samples in its pooled history. Missing correlation clears the gate when reported by the meter. No release for pending samples.
`reset() -> dict` · settings, interrupted active snapshot and pendingFrames. Clears all histories. Invalid source ID, settings or discontinuity → ValueError. No project edits.
Windows x64 Python 3.12.16 · offline reference · synthetic 44100/48000 Hz stereo · no DAW, GUI or real-time tests.

```sh
python -m unittest test_onset_ms_alert_frames
```
