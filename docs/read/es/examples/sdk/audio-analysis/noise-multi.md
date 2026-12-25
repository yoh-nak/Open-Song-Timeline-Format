# Multiple upper peaks / 複数の高域ピーク / Varios picos altos / 多个高频峰值

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-multi.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-multi.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-multi.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-multi.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-multi.md)


[Audio analysis](README.md) · [Single peak / 単一ピーク / Pico único / 单峰](noise-peaks.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
108 windows per case          peak set matched     F0 within ±25 cents
                                                   single → repeated
control   no upper partial         108                 96 → 96
single    harmonic 32              108                 96 → 96
wide      harmonics 32,48          108                  0 → 96
adjacent  harmonics 32,33          108                  0 → 95
triple    harmonics 32,40,48       108                  0 → 94
twoBins   32 × F0 and +43.07 Hz     72                  0 →  2
oneBin    32 × F0 and +21.53 Hz     72                  0 → 14
```

### 日本語

解析用コピーで高域ピークを1つずつ最大3つまで引いた。倍音を2～3個加えた324窓では音高誤差が25セント以内の窓が0から285に増えた。対照の216窓は前回の推定と一致した。近接する2成分の216窓では、ピーク位置と個数が合った144窓のうち音高も許容内だったのは8窓だけ。位置の一致は音高の信頼度に使えない。全756窓で493窓が許容内、227窓は約1オクターブ高く、36窓にはその他の誤差があった。実録音、音源分離、原音の編集は対象外。

### English

Subtract up to three upper peaks successively on a private copy. In 324 windows with two or three added harmonics, estimates within 25 cents increased from zero to 285. The 216 controls reproduced the prior estimates. Of 216 close pairs, 144 matched the expected peak set, yet only eight of those also passed pitch scoring. Peak agreement cannot establish pitch confidence. Across all 756 windows, 493 passed, 227 were about an octave high and 36 had other errors. No real recordings, source separation or audio edits.

### Español

Se restaron hasta tres picos en una copia. En 324 ventanas con dos o tres armónicos añadidos, los aciertos dentro de 25 cents subieron de cero a 285. Los 216 controles reprodujeron los resultados anteriores. De 216 pares cercanos, 144 coincidieron en picos y solo ocho de esos también acertaron el tono. La coincidencia no garantiza el tono. En total hubo 493 aciertos, 227 estimaciones una octava por encima y 36 errores de otro tipo. Sin grabaciones reales, separación de fuentes ni edición.

### 简体中文

在分析副本中逐次减去最多三个高频峰值。加入两个或三个谐波的324个窗口中，音高误差在25音分以内的从0增至285个。216个对照窗口与此前结果一致。216个近邻双峰窗口中，144个峰值位置与数量匹配，其中仅8个音高也达标。峰值匹配不能代表音高可信度。共756窗，493个达标，227个高约一个八度，36个为其他误差。未验证实际录音、音源分离或音频编辑。

### Reproduction · Windows x64 · Python 3.12.14

Use new output paths in PowerShell. No downloads.

```powershell
python onset_noise_peaks.py peaks.json
python onset_noise_multi.py multi.json
$env:OSTF_PEAK_REPORT = "peaks.json"
$env:OSTF_MULTI_REPORT = "multi.json"
python -m unittest -v test_onset_noise_multi
```

[onset_noise_multi.py](../../../../../../examples/sdk/audio-analysis/onset_noise_multi.py) · onset-noise-multi/1 · Offline experiment. No SDK export, DAW, device or LLM connection.

`study() -> dict` reuses the [single peak conditions](noise-peaks.md) with equal amplitude 0.12 per added component before gain 0.5. Mono 44100 Hz, source frames [0,2048). One FFT bin spans 44100/2048 Hz. The last two rows use a nonharmonic neighbor. Peak matching requires the exact count and sorted frequencies within half a bin each. Truth enters scoring only. No energy normalization between different numbers of peaks.

`project(samples) -> dict` holds the initial noise model fixed, re-detects peaks on each residual and returns estimates after one and up to three passes, removed frequencies in Hz and a stop reason. Stop at the limit, no peak, a band edge or a candidate closer than 1.5 bins to an earlier removal. A close stop leaves the last accepted estimate for inspection. Missing periods and confidence remain null. Invalid length or nonfinite samples raise ValueError. The input remains unchanged.
