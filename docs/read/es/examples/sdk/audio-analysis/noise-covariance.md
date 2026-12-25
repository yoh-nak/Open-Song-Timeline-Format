# Noise correlation / 雑音の相関 / Correlación del ruido / 噪声相关性

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-covariance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-covariance.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-covariance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-covariance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-covariance.md)


[Audio analysis](README.md) · [Conditions / 試験条件 / Condiciones / 测试条件](noise-shapes.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Within ±25 cents · first 324 windows
                    previous    always fit    conditional
white                 96/108        98/108         96/108
adjacent sum          54/108        97/108         97/108
adjacent difference   87/108        99/108         99/108
```

|Seeds|Windows|Previous|Always fit|Conditional|Gained / lost vs previous|
|---|---:|---:|---:|---:|---:|
|7, 19, 43|324|237|294|292|55 / 0|
|101, 211, 307|324|240|287|293|53 / 0|

### 日本語

隣接サンプルの和で作った雑音では、音高誤差が25セント以内の例が54件から97件に増えた。一律に相関補正を使うと白色雑音の既存正解5件を失ったため、相関が弱い窓では従来方式を使う。両組とも従来の正解を維持し、合計63件は約1オクターブ高く推定した。追加試験は同じ合成条件で乱数だけを変更した。5 kHz以上の楽音を雑音と誤認する可能性がある。実録音では未検証。

### English

For adjacent sums, estimates within 25 cents increased from 54 to 97. Always applying the fit lost five previously correct white-noise cases. Retaining the previous estimate for weak correlation avoided losses in both sets. The other 63 estimates were about one octave high. Only noise seeds changed in the second set. Musical content above 5 kHz can bias the noise estimate. No real recordings were tested.

### Español

Con sumas adyacentes, los aciertos dentro de 25 cents subieron de 54 a 97. Aplicar siempre el ajuste perdió cinco aciertos con ruido blanco. Mantener el método anterior con correlación débil evitó pérdidas en ambos grupos. Los otros 63 resultados quedaron una octava por encima. Solo cambiaron las semillas del ruido. Los componentes musicales por encima de 5 kHz pueden sesgar la estimación. Sin pruebas en grabaciones reales.

### 简体中文

在相邻求和噪声组，误差在25音分以内的从54增至97。始终应用相关补偿会失去5个原本正确的白噪声案例。弱相关时保留原方法，两组均未损失原有正确结果。其余63例高约一个八度。第二组只更换噪声种子。5 kHz以上的音乐成分可能被误判为噪声。尚未验证真实录音。

### Reproduction · Windows x64 · Python 3.12.14

PowerShell, fresh output files, no downloads.

```powershell
python onset_noise_shapes.py shapes.json
python onset_noise_covariance.py covariance.json
$env:OSTF_NOISE_SHAPES = "shapes.json"
$env:OSTF_COVARIANCE = "covariance.json"
python -m unittest -v test_onset_noise_covariance
```

[onset_noise_covariance.py](../../../../../../examples/sdk/audio-analysis/onset_noise_covariance.py) · onset-noise-covariance/1 · Offline experiment. No SDK export, automatic edit, DAW test, device or LLM connection.

`study() -> dict` replays the [paired synthetic grid](noise-shapes.md) with two seed sets. Each row measures mono 44100 Hz source frames [0,2048). Initial, previous and fitted estimates are stored separately. Trial scores use the conditional selection. Confidence stays null.

`fit(samples) -> dict` regresses Hann power divided by window energy on 1 and twice the cosine of angular frequency for FFT bins [233,1024). The intercept estimates variance and the second coefficient estimates lag-one covariance, bounded to ±half the nonnegative variance for this one-lag model. Invalid length or nonfinite samples raise ValueError.

`correct(samples, initial) -> dict | None` subtracts the estimated noise contribution to normalized lag error. For interpolated delays with fractional part f, include 2f(1−f) times covariance in delayed noise power. The existing double-period thresholds are unchanged. No initial period yields null.

`select(old, new) -> dict | None` uses the fit if variance is positive and the absolute covariance/variance ratio is at least 0.25. Otherwise keep the previous result. The cutoff is experimental. The estimator receives no noise type or target pitch.
