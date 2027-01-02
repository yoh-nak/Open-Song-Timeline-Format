# Stereo duration / ステレオ相関の時間指定 / Duración estéreo / 立体声相关时长

[Rolling](ms-rolling.md) · [Blocks](ms-blocks.md) · [Measurement](ms-measurement.md) · [Polarity response / 極性反転への応答 / Inversión de polaridad / 极性反转响应](ms-response.md) · [Source](onset_ms_correlation.py) · [Tests](test_onset_ms_duration.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
requestedMs   sampleRate   windows   plannedMs   roundingErrorMs
      64          44100        1       46.440       -17.560
      64          48000        2       85.333       +21.333
     100.5        44100        2       92.880        -7.620
     100.5        48000        2       85.333       -15.167
     300          44100        6      278.639       -21.361
     300          48000        7      298.667        -1.333
     400          44100        9      417.959       +17.959
     400          48000        9      384.000       -16.000
```

### 日本語
メーターの集計時間をミリ秒で指定すると、最も近い整数窓に丸めます。最小は1窓で、ちょうど中間なら長い方を選びます。300 msを指定しても、48 kHzで最初の結果が含む音声は42.67 msです。履歴がそろうまで measuredMs を表示し、historyComplete で判別できます。集計時間を変更しても更新間隔は2048フレームです。

### English
Choose the meter history in milliseconds. The nearest whole window count is used, at least one, with ties rounded up. A 300 ms request at 48 kHz initially covers 42.67 ms. Use measuredMs and historyComplete during warm-up. Updates remain 2048 frames apart.

### Español
Indique el historial en milisegundos. Se usa el número entero de ventanas más cercano, con un mínimo de una y empates hacia arriba. Para 300 ms a 48 kHz, el primer resultado cubre 42,67 ms. Consulte measuredMs e historyComplete durante el arranque. La actualización sigue siendo cada 2048 muestras por canal.

### 中文
以毫秒指定统计时长，取最近的整数窗口数，最少一窗，恰好居中时向上取整。48 kHz下指定300 ms时，首个结果仅覆盖42.67 ms。用 measuredMs 和 historyComplete 判断实际时长和历史是否完整。每2048帧更新一次。

```python
from onset_ms_correlation import RollingStereoBlocks

meter = RollingStereoBlocks(500, duration_ms=300, sample_rate=48000)
x = [0.] * (7 * 2048 + 13)
rows = meter.process(x, x, 9000)
assert not rows[0]["historyComplete"]
assert rows[-1]["historyComplete"]
assert rows[-1]["plannedFrames"] == 14336
assert rows[-1]["measuredMs"] == rows[-1]["plannedMs"]
assert meter.reset() == [23336, 23349]
```

`RollingStereo(hz, windows=None, *, duration_ms=None, min_power=0.0, sample_rate=44100)` and `RollingStereoBlocks` share the same parameters. Choose one positive integer windows or positive finite int/float duration_ms. Invalid or conflicting settings → ValueError. Existing window-count output unchanged.
In time mode the result adds requestedMs, plannedFrames, plannedMs, roundingErrorMs (planned minus requested), measuredMs (historyWindows × 2048000 / sampleRate), historyComplete (historyWindows equals requestedWindows). Reset keeps the plan and clears history. Source frames exclude pending samples.

Windows x64 Python 3.12.16 · offline reference · synthetic stereo · no SDK export, DAW or real-time tests.

```sh
python -m unittest test_onset_ms_duration
```
