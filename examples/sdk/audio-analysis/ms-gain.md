# Mono retention / モノラル化の残存率 / Potencia retenida / 单声道功率保留比例

[Fold-down](ms-delay.md) · [Band correlation / 帯域別相関 / Correlación local / 局部相关性](ms-correlation.md) · [Source](onset_ms_delay.py) · [Probe](onset_ms_gain.py) · [Tests](test_onset_ms_gain.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Pooled local power retained (%) · 1378.125 Hz · R tone = −g × L tone
g       noise RMS 0       0.05       0.25
1.0            0.00       1.53      21.97
0.5           10.00      12.59      33.70
0.0           50.00      50.73      52.53
```

### 日本語
ミキサーで微小な帯域を打ち消しと誤認しないよう、左右の平均パワーが指定値未満なら比率を保留します。雑音は左右独立で、右の試験音がゼロでも残ります。表は雑音込みの比率です。しきい値は利用側が線形パワーで指定します。雑音の自動推定や除去は行いません。

### English
Suppress ratios in faint bands by setting a floor on mean channel power. Independent noise remains even when the right tone is muted. The table includes this noise. Choose the floor in linear power units. No automatic noise estimation or removal by the gate.

### Español
Para evitar interpretar bandas débiles como cancelación, fije un umbral de potencia media lineal. El ruido independiente sigue presente aunque se silencie el tono derecho. La tabla incluye ese ruido. El umbral no estima ni elimina ruido automáticamente.

### 中文
为避免将微弱频带误判为抵消，可设置左右平均线性功率下限。即使右侧测试音静音，独立噪声仍在。表中比例包含噪声。此阈值不会自动估计或去除噪声。

```python
from onset_ms_delay import fold_down, probe

_, rows = probe(16, 4)
band = fold_down(rows[-1], min_power=1e-12)["bands"][1]
assert band["status"] == "measured" and band["retained"] < 1e-12
```

`fold_down(row, method="single", *, min_power=None) -> dict` · [MS input and units](ms-delay.md).
None preserves previous output. Finite nonnegative linear mean square required when supplied, otherwise ValueError. Returns minPower and status per band. Zero total → silent, positive below threshold → belowFloor, otherwise measured (including equality). Only measured returns a numeric retained fraction. Raw powers remain available. Example threshold only.

Windows x64 Python 3.12.16 · offline reference · no SDK export or DAW test.
44100 Hz stereo · 2048 frames · amplitude 1/32 · independent uniform noise per channel at nominal RMS · seeds 8130–8145 · 16 trials per cell · sum of mono powers divided by sum of mean channel powers. Direct Hann DFT comparison at bins 55–57 and 63–65. ratioOfExpectedPowers is a model prediction, not a measured fraction.

```sh
python onset_ms_gain.py
python -m unittest test_onset_ms_gain
```
