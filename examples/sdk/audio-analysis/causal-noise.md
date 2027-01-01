# Causal noise tracking / 先読みなしの雑音推定 / Seguimiento causal del ruido / 因果噪声跟踪

[Audio analysis](README.md) · [Centered smoothing](noise-smoothing.md) · [Variable blocks / 可変長ブロック / Bloques variables / 可变长度块](noise-blocks.md) · [Local noise](local-noise.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · 2048 frames/window = 46.44 ms · 0 frames lookahead
noise power                   ┌──── +20 dB ────┐
              ────────────────┘                └────────────────
source frame  0               40960            81920          122880
SNR (dB)             40                20              40

Confirmation windows (median / P90) · steady SD (median dB)
noise       method       rise    fall      initial   high   final
white       single       3/9     3/8         2.13    2.24   2.09
white       trailing     4/5     5/5         1.03    1.03   1.01
white       ema          3/6     9/10        1.03    1.10   1.00
difference  single       3/9     3/9         2.11    2.23   2.05
difference  trailing     4/5     5/5         1.00    1.08   1.00
difference  ema          3.5/6   9/11        1.02    1.09   1.01
```

### 日本語

単窓、現在を含む直近3窓の平均、前回の推定と現在値を半分ずつ混ぜる指数平均を線形パワーで比較。初回は現在値、3窓に満たない間は取得済みの窓で平均する。先読みは不要だが、出力は各窓の終了時に得られる。シーク時は状態をリセットする。

白色雑音と窓内の循環差分雑音を使用。変化後、対象3ビンの理論上の期待雑音パワーから±3 dB以内が3窓続いた時点で確認。最短3窓で、処理の実行時間は含まない。各256件のうち差分雑音の単窓上昇1件は20窓で未確認となり、時間集計から除外した。定常時は各区間末尾10窓の推定値の標本標準偏差を求め、256件の中央値を示す。実録音、DAW、リアルタイム処理性能、雑音除去は未検証。

### English

Compare single-window power, the mean of up to three available windows including the present, and an exponential average mixing previous and current power equally. Start with the first measurement. Output is available at each window end. Reset after seeking.

Use white noise and its circular first difference. Confirm at the end of three consecutive windows within ±3 dB of theoretical expected noise power in the target three bins. The minimum is three windows, excluding execution time. Of 256 cases per direction and method for each noise shape, one single-window rise with differenced noise remained unconfirmed after 20 windows and is excluded from timings. Steady SD is the median sample SD across 256 traces over each plateau’s last ten windows. No recordings, DAW, real-time performance or denoising tests.

### Español

Se comparan la potencia de una ventana, la media de hasta tres ventanas disponibles incluida la actual y una media exponencial con pesos iguales para el estado anterior y la potencia actual. Se inicia con la primera medida. El resultado llega al final de cada ventana. Reiniciar tras un salto.

Se usan ruido blanco y su primera diferencia circular. La confirmación exige tres ventanas consecutivas a ±3 dB de la potencia esperada teórica en las tres celdas objetivo. El mínimo son tres ventanas, sin tiempo de cálculo. De 256 casos por sentido, método y tipo de ruido, una subida con ruido diferenciado y ventana única no se confirmó en 20 ventanas y se excluyó de los tiempos. Se muestra la mediana de las desviaciones estándar muestrales de las últimas diez ventanas de cada tramo. Sin pruebas de grabaciones, DAW, rendimiento en tiempo real ni reducción de ruido.

### 简体中文

在线性功率上比较单窗、含当前窗在内的最近三窗均值，以及前次估计与当前值等权的指数平均。首窗直接输出，未满三窗时按已有窗口平均。无需前瞻，每窗结束时输出。跳转后须重置状态。

采用白噪声及其窗内循环一阶差分。连续三窗与目标三个频点的理论期望噪声功率相差不超过±3 dB时确认。最短三窗，不含计算耗时。每种噪声、方法及方向各256例，差分噪声单窗上升有1例在20窗内未确认，未计入时间统计。稳态指标取每段最后十窗估计值的样本标准差，再取256例中位数。未验证录音、DAW、实时性能或降噪。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_causal_noise.py causal.json
$env:OSTF_CAUSAL_NOISE="causal.json"
python -m unittest test_onset_causal_noise
```

```python
from onset_causal_noise import Tracker

tracker = Tracker(500)
first = tracker.process([0.0] * 2048, 12000)
assert first["availableAtFrame"] == 14048
assert first["power"]["trailing"] == (0.0,) * 4
tracker.reset()
```

`Tracker(hz)` · 330–700 Hz · `process(samples, start) -> dict` · 2048 finite samples · contiguous source frames [start,end) · orders 1,3,5,7 · linear mean square · discontinuity or invalid samples → ValueError · `reset() -> None` · `onset-causal-noise/1` · seed 8130 · `confidence=null` · existing output → FileExistsError · Python reference example only · no SDK export or audio output.
