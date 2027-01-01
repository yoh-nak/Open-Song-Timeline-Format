# Rolling stereo correlation / ステレオ相関の時間集計 / Correlación móvil / 滑动立体声相关性

[Single window](ms-correlation.md) · [Stereo blocks / 相関の可変長入力 / Bloques estéreo / 立体声分块](ms-blocks.md) · [Stereo rates / 相関のレート指定 / Muestreo estéreo / 立体声采样率](ms-rates.md) · [Measurement bins / 測定点と時間 / Frecuencias y tiempos / 频点与时长](ms-measurement.md) · [Meter duration / 集計時間の指定 / Duración del medidor / 统计时长](ms-duration.md) · [Source](onset_ms_correlation.py) · [Tests](test_onset_ms_rolling.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44100 Hz · 2048 frames/window · trailing 2 windows · L,R gains
input           source frames       pooled ρ    mono retained
+0.5, −0.5      [9000,11048)         −1.000        0.00%
+1.0, +1.0      [9000,13096)         +0.600       80.00%
+1.0,  0.0      [11048,15144)        +0.707       83.33%
 0.0, +1.0      [13096,17192)         0.000       50.00%
```

### 日本語
メーターで音量変化を反映するため、直近の各帯域の左右パワーと相互成分を集計してから相関を求めます。逆相の窓の振幅が半分なら、同相の窓と合わせた相関は+0.6です。片側無音の窓も集計します。最後の2窓では左右が交互に鳴り、両側にパワーがあるため相関は0です。シーク前に reset を呼びます。

### English
Pool channel powers and cross-products before computing correlation for a level-sensitive meter. A half-amplitude inverted window followed by a full-amplitude identical pair gives +0.6. One-sided windows count. The last two windows alternate sides, so both channels have energy but correlation is zero. Reset before a seek.

### Español
Se agregan las potencias y los productos cruzados antes de calcular la correlación. Una ventana invertida a media amplitud seguida por canales iguales a plena amplitud da +0,6. Se incluyen ventanas con un canal en silencio. Las dos últimas alternan canales, con energía en ambos y correlación cero. Use reset antes de saltar.

### 中文
先汇总各声道功率与交叉乘积，再计算相关性。半幅反相窗口后接全幅同相窗口，相关性为+0.6。单侧静音窗口也参与汇总。最后两个窗口左右交替发声，两侧均有能量，相关性为零。跳转前调用 reset。

```python
from onset_ms_correlation import RollingStereo, matched

meter = RollingStereo(500, windows=2)
_, x, _ = next(matched(8130))
for i, (l, r) in enumerate(((.5, -.5), (1, 1), (1, 0), (0, 1))):
    row = meter.process([v*l for v in x], [v*r for v in x], 9000 + i*2048)
    b = row["bands"][0]
    print(row["frames"], round(b["correlation"], 3), round(100*b["retained"], 2))
meter.reset()
```

`RollingStereo(hz, windows=None, *, duration_ms=None, min_power=0.0, sample_rate=44100)` · positive integer depth or duration in ms · [single-window input and units](ms-correlation.md).
`process(left, right, start) -> dict` · one contiguous non-overlapping window per call · method pooled · requestedWindows = depth · historyWindows = actual count during warm-up · frames [start,end) covers included windows · availableAtFrame = end.
ρ = Σcross / √(ΣleftPower × ΣrightPower). Powers are means over included windows. Floors apply after aggregation, individually for correlation and on mean channel power for mono retention. If either channel stays silent throughout, correlation is None.
Invalid depth, floor, samples or discontinuity → ValueError without advancing. `reset() -> None` clears position and history. Statistics only, O(windows) memory and work per update plus FFT.

Windows x64 Python 3.12.16 · offline reference · 330, 500, 700 Hz × depths 1, 2, 3, 8 × 7 updates · 4 bands · no SDK export, DAW or real-time tests.

```sh
python -m unittest test_onset_ms_rolling
```
