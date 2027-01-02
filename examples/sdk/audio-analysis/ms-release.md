# Alert hysteresis / 警告の開始と解除 / Histéresis de avisos / 警告迟滞

[Alerts](ms-alerts.md) · [Alert timing / 警告のフレーム位置 / Posición de avisos / 警告帧位置](ms-alert-frames.md) · [Gate](onset_ms_alerts.py) · [Probe](onset_ms_release.py) · [Tests](test_onset_ms_release.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Hz    ms   release  repeats active held reentry median_ms
44100 100  -1e-12      43     41    0    30      46.4
44100 100   0.1        24     50    0    34      92.9
44100 100   0.2        14     57    0    35      92.9
44100 300  -1e-12      14     59    0     8     185.8
44100 300   0.1         4     62    1     5     232.2
44100 300   0.2         0     63    4     1     278.6
44100 400  -1e-12       9     61    0     4     232.2
44100 400   0.1         0     63    1     0     371.5
44100 400   0.2         0     64   12     0     418.0
48000 100  -1e-12      52     44    0    31      85.3
48000 100   0.1        32     48    0    34      85.3
48000 100   0.2        12     55    0    38      85.3
48000 300  -1e-12       5     60    0    12     170.7
48000 300   0.1         1     61    1     7     256.0
48000 300   0.2         0     64    7     5     298.7
48000 400  -1e-12       6     60    0     6     213.3
48000 400   0.1         1     63    3     2     298.7
48000 400   0.2         0     64    7     2     384.0
```

### 日本語
負の相関が続く間の点滅を抑えるため、開始と解除の境界を分けます。相関の設定値を−0.2から+0.2へ切り替えました。repeats は切替前の2回目以降の警告件数、active は切替時の警告中の系列数、held はそのうち16更新以内に一度も解除されなかった系列数です。解除時間の中央値は解除できた系列のみで計算します。reentry はその後に再警告した系列数です。相関が未定義の場合は警告と確認回数をリセットします。

### English
Separate entry and release thresholds to limit toggling. Nominal correlation changes from −0.2 to +0.2. Repeats counts pre-step activations beyond the first per trace. Active counts alerts at the step. Held counts those never released in 16 updates. Median time to first release excludes held traces. Reentry counts released traces that alerted again. Undefined correlation clears the alert and counter.

### Español
Dos umbrales permiten reducir el parpadeo. La correlación nominal cambia de −0,2 a +0,2. Repeats cuenta activaciones adicionales por serie antes del cambio. Active cuenta avisos activos al cambiar y held los que no se desactivaron en 16 actualizaciones. La mediana excluye estos últimos. Reentry cuenta series reactivadas tras la primera desactivación. Una correlación indefinida borra el aviso y el contador.

### 中文
分别设置触发和解除阈值以减少闪烁。名义相关系数从−0.2切换到+0.2。repeats 为切换前各序列首次以外的触发次数，active 为切换时仍有警告的序列数，held 为其中16次更新内从未解除的序列数。中位时间仅统计已解除序列的首次解除。reentry 为解除后再次触发的序列数。相关性未定义时清除警告和计数。

```python
from onset_ms_alerts import CorrelationAlert

gate = CorrelationAlert(2, enter=-0.1, release=0.1)
assert [gate.update(v) for v in (-.2, -.3, .05, .1)] == [False, True, True, False]
assert not gate.update(None)
gate.reset()
```

`CorrelationAlert(count, *, enter=-1e-12, release=-1e-12)` · positive integer count · −1 < enter ≤ release ≤ 1 · one instance per band.
`update(value) -> bool` · count consecutive readings strictly below enter to activate. Hold until value ≥ release. Feed [band correlation](ms-correlation.md) in [−1,1] or None for silentChannel or belowFloor. Invalid settings or readings → ValueError. `reset() -> None` on seek.
`events(values, count, *, enter=-1e-12, release=-1e-12)` retains previous defaults and index pairs.
`compare_release(rate, duration_ms) -> dict` · 64 traces per row · 16 seeds × 4 bands · same [weak traces](ms-alerts.md) with sign inverted · count 2 · enter −1e−12 · 12 pre-step updates · 2048 frames/update · source times only. Missing correlation tested separately with a silent or below-floor channel. Windows x64 Python 3.12.16 · offline reference only · no DAW or GUI tests.

```sh
python onset_ms_release.py
python -m unittest test_onset_ms_release
```
