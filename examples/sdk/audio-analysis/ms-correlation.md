# Local stereo correlation / 帯域別ステレオ相関 / Correlación local / 局部立体声相关性

[Power floor](ms-gain.md) · [Rolling correlation / 相関の時間集計 / Correlación móvil / 滑动相关性](ms-rolling.md) · [Stereo rates / 相関のレート指定 / Muestreo estéreo / 立体声采样率](ms-rates.md) · [Measurement bins / 測定点と時間 / Frecuencias y tiempos / 频点与时长](ms-measurement.md) · [Source](onset_ms_correlation.py) · [Tests](test_onset_ms_correlation.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Noise          noise only (32)     + inverted tone (64)
               mean ρ   retained    mean ρ   retained
shared          1.000    100.00%    -0.201     43.11%
independent     0.024     52.46%    -0.566     22.62%
inverted       -1.000      0.00%    -1.000      0.00%
```

### 日本語
左右の音量差があると、モノラル化の残存率だけでは相関を判定できません。片側が無音でも残存率は50%ですが、相関は未定義です。表は各窓の相関の平均と、パワーを合算してから求めた残存率です。右列の相関は逆相の試験音を含む混合信号全体の値です。雑音だけの相関や遅延方向は推定しません。

### English
With unequal levels, mono retention alone cannot determine correlation. A silent channel leaves 50% retention but undefined correlation. The table averages per-window correlations and pools powers before division. The right column measures the entire mixture including the opposite-polarity tone. It cannot isolate noise correlation or determine delay direction.

### Español
Con niveles distintos, la potencia retenida no determina la correlación. Un canal en silencio deja el 50% y la correlación queda indefinida. La tabla promedia las correlaciones y suma potencias antes de dividir. La columna derecha mide toda la mezcla con el tono invertido. No aísla la correlación del ruido ni identifica la dirección del retardo.

### 中文
左右电平不同时，单声道保留比例不能单独确定相关性。单侧静音时保留50%，相关性未定义。表中相关性取各窗平均，功率先求和再相除。右栏测量含反相测试音的整体混合信号，无法单独推断噪声相关性或延迟方向。

```python
from onset_ms_correlation import local_stereo

x = [0.] * 2048
x[1024] = 1.
row = local_stereo(x, [0.] * 2048, 9000, 500, min_power=1e-12)
band = row["bands"][0]
assert band["correlation"] is None and band["correlationStatus"] == "silentChannel"
assert band["retained"] == .5 and row["frames"] == [9000, 11048]
```

`local_stereo(left, right, start, hz, *, min_power=0.0, sample_rate=44100) -> dict` · 2048 finite samples per channel · 44100/48000 Hz · nonnegative integer source frame · 330–700 Hz · finite nonnegative linear power floor · invalid values → ValueError.
[Single-window fold-down fields](ms-delay.md) plus sampleRate, candidateHz and per-band leftPower, rightPower, correlation and correlationStatus.
Periodic Hann · orders 1,3,5,7 · six bins at round(order × hz × 2048 / sample_rate) ± {3,4,5}. Zero-lag ρ = Re Σ(L × conj(R)) / √(Σ|L|² × Σ|R|²). Either channel zero → silentChannel, weaker channel below floor → belowFloor, both yield None. Otherwise measured. Retention uses the mean channel floor separately.

Windows x64 Python 3.12.16 · offline example only · no DAW tests or SDK export.
Seeds 8130–8145 · uniform draws scaled to RMS 0.25 · paired channel swaps · order 3 at candidate 430.6640625 Hz · tone 1378.125 Hz, amplitude 1/32 · both tone polarities to balance cross terms. Matched pooled input power within each column. 288 windows including paired repeats.

```sh
python onset_ms_correlation.py
python -m unittest test_onset_ms_correlation
```
