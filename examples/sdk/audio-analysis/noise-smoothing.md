# Temporal smoothing / 雑音推定の時間平滑化 / Suavizado temporal / 噪声估计时间平滑

[Audio analysis](README.md) · [Causal estimates / 先読みなしの雑音推定 / Estimación causal / 因果噪声估计](causal-noise.md) · [Local noise](local-noise.md) · [Gain profiles](odd-normalized.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · same frequency band · linear power
source frames     [0,2048)   [2048,4096)   [4096,6144)
single                0           1             0
mean                 1/3         1/3           1/3
triangular           1/4         1/2           1/4
limited             ±6 dB        keep          ±6 dB
reference                         ↑ isolated center noise

Ranges across conditions (dB)
noise     method        signed median    median |error|    median trial SD
steady    single         0.63..0.94       2.41..2.55       2.45..2.51
steady    mean           0.29..0.72       2.30..2.47       1.25..1.34
steady    triangular     0.34..0.67       2.29..2.48       1.30..1.44
steady    limited        0.47..0.70       2.30..2.51       1.49..1.56
rise      single         0.63..0.94       2.41..2.55       2.45..2.51
rise      mean           7.84..8.00       7.84..8.00       1.84..1.90
rise      triangular     6.88..7.03       6.88..7.03       1.79..1.82
rise      limited        0.32..0.94       2.41..2.55       2.76..2.82
accent    single         0.63..0.94       2.41..2.55       2.45..2.51
accent    mean          -4.09..-3.80      4.42..4.49       2.42..2.49
accent    triangular    -2.35..-2.06      3.01..3.05       2.44..2.50
accent    limited        0.63..0.94       2.41..2.55       2.45..2.51
```

### 日本語

同じ帯域の雑音パワーを前後と中央の3窓から推定し、中央窓に加えた雑音だけの実測値と比較した。limited は中央との差が±6 dB以内の隣接窓だけを中央と等重みで平均する。判定には参照値を使わない。後続2048フレーム（約46.4 ms）が必要なオフライン処理。

合成20条件の内訳は雑音一定12条件、上昇（−24、−12、0 dB）とアクセント（−24、0、−24 dB）各4条件。各条件で256件の符号付き誤差と絶対誤差の中央値を求めた。ばらつきは周波数と次数ごとに16試行の推定値の標本標準偏差を求め、その16組の中央値で示す。単純平均は一定時のばらつきを抑えるが、上昇時は過大推定、アクセント時は過小推定になる。実録音と雑音除去は未検証。

### English

Estimate power in the same band across three windows. Score only against isolated center noise. Limited averages the center equally with neighbors within ±6 dB of the center estimate. Reference power never selects neighbors. Offline lookahead is 2048 frames (about 46.4 ms).

There are 12 steady noise conditions, four rises (−24, −12, 0 dB) and four accents (−24, 0, −24 dB). Each uses medians of 256 signed and absolute errors. Trial SD is the median of 16 sample standard deviations of estimates in dB, each over 16 trials at fixed frequency and order. The mean reduces steady variation but overestimates rises and underestimates accents. No recording or denoising tests.

### Español

Se estima la potencia de la misma banda en tres ventanas y se compara solo con el ruido central aislado. Limited promedia el centro con los vecinos a ±6 dB de la estimación central, con pesos iguales y sin usar la referencia para elegirlos. Se requieren 2048 fotogramas posteriores (unos 46,4 ms), sin conexión.

Se probaron 12 condiciones de ruido estable, cuatro subidas (−24, −12, 0 dB) y cuatro acentos (−24, 0, −24 dB). Cada condición usa medianas de 256 errores con signo y absolutos. La dispersión es la mediana de 16 desviaciones estándar muestrales en dB, con 16 ensayos por frecuencia y orden. La media reduce la variación estable, pero sobreestima subidas y subestima acentos. Sin pruebas de grabaciones ni reducción de ruido.

### 简体中文

在三窗内估计同一频带的功率，仅以中央窗单独注入的噪声为评分基准。limited 将与中央估计相差±6 dB以内的邻窗和中央窗等权平均，选择时不使用参考值。离线处理需要后续2048帧（约46.4毫秒）。

合成条件包括12组恒定噪声、4组上升（−24、−12、0 dB）和4组重音（−24、0、−24 dB）。每组计算256个带符号误差与绝对误差的中位数。对每个频率和阶次的16次试验估计值计算样本标准差（dB），再取16组的中位数。均值可降低稳定时的波动，但高估上升噪声、低估重音。未测试录音或降噪。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_local_noise.py local.json
python onset_noise_smoothing.py smooth.json
$env:OSTF_LOCAL_NOISE="local.json"
$env:OSTF_NOISE_SMOOTHING="smooth.json"
python -m unittest test_onset_noise_smoothing
```

`onset-noise-smoothing/1` · seed 8130 · `frames` input context · `processedCenter` output interval · `lookaheadFrames` · `groups[].trials[].bands[]` · linear mean square · zero estimate or reference → null dB error · `confidence=null` · shifted window or bin → ValueError · existing output → FileExistsError · offline example only · no SDK export, DAW or audio output.
