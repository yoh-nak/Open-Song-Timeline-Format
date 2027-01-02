# Stereo stability / ステレオ相関の安定性 / Estabilidad estéreo / 立体声相关稳定性

[Polarity response](ms-response.md) · [Weak correlation / 弱い相関の警告 / Correlación débil / 弱相关警告](ms-alerts.md) · [Source](onset_ms_stability.py) · [Tests](test_onset_ms_stability.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Hz     request ms   steady SD   negative/768   confirmation ms
                                              median    P90
44100    100          0.1603       0           185.76   185.76
44100    300          0.0929       0           278.64   325.08
44100    400          0.0756       0           325.08   417.96
48000    100          0.1684       2           128.00   170.67
48000    300          0.0967       0           256.00   298.67
48000    400          0.0861       0           298.67   341.33
```

### 日本語
毎窓異なる雑音で、左右の相関の期待値を+0.6から−0.6へ変えました。集計時間を延ばすと反転前のばらつきは減り、負の値を3回連続で確認するまでの時間は延びました。反転前の負値は個別の測定数です。反転の誤検出件数やホスト表示の遅延を表しません。

### English
Fresh noise in each window changes from nominal correlation +0.6 to −0.6. Longer histories reduced pre-step variation and delayed confirmation of three consecutive negative readings. Pre-step negative counts refer to individual readings, not false reversal events. Times exclude host display delay.

### Español
Con ruido distinto en cada ventana, la correlación nominal pasó de +0,6 a −0,6. Un historial mayor redujo la variación previa y retrasó la confirmación de tres valores negativos consecutivos. Se cuentan lecturas negativas individuales antes del cambio, sin inferir falsas inversiones. No se mide la latencia de pantalla.

### 中文
每窗使用不同噪声，名义相关系数从+0.6变为−0.6。延长统计时间降低了反转前的波动，同时延长了连续三次负值的确认时间。反转前的负值计数指单次读数，不能视为误报次数。未测量显示延迟。

```python
from onset_ms_stability import summary

report = summary(48000, 300)
assert report["stepFrame"] == 58152
assert report["confirmed"] == 64 and report["unconfirmed"] == 0
assert report["medianFrames"] == 12288
```

`summary(rate, duration_ms) -> dict` · [meter settings](ms-duration.md) · 44100/48000 Hz · tested 100/300/400 ms · ValueError if history exceeds 13 warm-up windows.
Seeds 8130–8145 · 500 Hz · orders 1,3,5,7 · 2048 frames/window · 24 before, 16 after. Independent uniform X,Y in [−0.5,0.5]. L=X, R=±(0.6X+0.8Y). Same draws across settings. Population SD and RMS error vs +0.6 pool the final 12 pre-step updates across 16 seeds and 4 bands. Overlapping histories are dependent.
Offsets from stepFrame through the third consecutive reading below −1e−12. Median and nearest-rank P90 exclude unconfirmed traces (None if no hits). All 64 traces per setting confirmed. Source timing only.
Windows x64 Python 3.12.16 · offline reference · no SDK export or DAW test.

```sh
python onset_ms_stability.py
python -m unittest test_onset_ms_stability
```
