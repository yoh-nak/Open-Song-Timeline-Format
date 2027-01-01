# Mid/Side noise / Mid/Side雑音推定 / Ruido Mid/Side / Mid/Side噪声估计

[Stereo](stereo-noise.md) · [Mono fold-down / モノラル化による減衰 / Suma mono / 单声道混合](ms-delay.md) · [Source](onset_causal_noise.py) · [Tests](test_onset_ms_noise.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
M = (L + R) / √2     S = (L − R) / √2
Local power / 局所パワー / Potencia local / 局部功率
L,R         Mid share    M      S
x, x        ██████████ 100%     0%
x,-x                     0%   100%
x, 0        █████       50%    50%
0, x        █████       50%    50%
x, x/2      █████████   90%    10%
```

### 日本語
ミキサーで左右に共通する雑音と差分を比較するため、パワー計算前に左右のサンプルを変換します。左だけの信号でも半分がSideに現れます。Sideの値だけで残響や音源の位置は判定できません。表は合計が正の帯域の比率です。実DAWと実時間性能は未検証です。

### English
Compare common and differential noise in a mixer by transforming samples before estimating power. Even a left-only signal puts half its power in Side. Side alone cannot identify reverb or source position. Shares require positive total power. DAW use and real-time performance remain untested.

### Español
Para comparar ruido común y diferencial en el mezclador, se transforman las muestras antes de estimar la potencia. Una señal solo izquierda aporta la mitad a Side. Side por sí solo no identifica la reverberación ni la posición. Los porcentajes requieren potencia total positiva. Sin pruebas en DAW ni en tiempo real.

### 中文
先变换采样再估算功率，以比较混音器中的公共与差分噪声。仅左声道有信号时，Side也占一半。不能只凭Side判断混响或声源位置。比例要求总功率为正。未验证实际宿主或实时性能。

```python
from onset_causal_noise import StereoBlockTracker

t = StereoBlockTracker(500, basis="MS")
x = [0.] * 2048
x[1024] = 1.
row, = t.process(x, x, 9000)
assert row["frames"] == [9000, 11048]
assert min(row["power"]["M"]["single"]) > 0
assert row["power"]["S"]["single"] == (0.,) * 4
assert t.reset() is None
```

Python reference · Windows x64 Python 3.12.16 · planar L/R input 44100 Hz · allocates memory · no SDK export.
`StereoBlockTracker(hz, *, basis="LR")` · 330–700 Hz · LR (default, unchanged) or MS, otherwise ValueError.
`process(left, right, start) -> list[dict]` · same [input, timing, error and reset rules](stereo-noise.md).
MS → power[M/S][single/trailing/ema] · linear mean square · orders 1,3,5,7 · no clipping · no percentage output.

36 cases = 3 frequencies (330, 500, 700 Hz) × 2 schedules (127 frames, whole) × 6 pairs (table + independent noise). Seed 8130 · 4 windows + 137 frames · relative tolerance 1e-12 for M+S versus L+R power per band, window and method.

```sh
python -m unittest test_onset_ms_noise
```
