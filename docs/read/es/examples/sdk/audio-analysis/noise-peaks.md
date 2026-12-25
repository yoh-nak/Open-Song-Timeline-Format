# Upper-band peaks / 高域ピーク / Picos de alta frecuencia / 高频峰值

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-peaks.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-peaks.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-peaks.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-peaks.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-peaks.md)


[Audio analysis](README.md) · [Noise fit / 雑音推定 / Ajuste del ruido / 噪声估计](noise-covariance.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
108 windows per row · median absolute noise power error (dB)
                    before → masked     F0 within ±25 cents
                                        original → mask only → projection
no extra partial      0.16 → 0.16           96   →    96     →    96
32nd harmonic        14.31 → 0.11            0   →     0     →    96
48th harmonic        12.74 → 0.15            0   →     0     →    96
```

### 日本語

雑音推定の対象から孤立した高域ピークを外すと、雑音パワーの絶対誤差の中央値は全324窓で9.37 dBから0.16 dBに下がった。音高の誤差が25セント以内の窓は96件のままだった。解析用コピーから最も強い高域の正弦波を推定して引き、周期を求め直すと288件になった。残る36件は約1オクターブ高かった。高域成分を加えていない108窓の推定値は変わらなかった。単一の持続する高域成分を使った合成試験であり、実録音や複数のピークは未検証。原音の編集や雑音除去音声の出力は行わない。

### English

Excluding isolated peaks from the fit reduced median absolute noise power error across 324 windows from 9.37 to 0.16 dB. Pitch stayed within 25 cents in just 96 windows. Subtracting one estimated sinusoid on a private copy before repeating period analysis raised that count to 288. The remaining 36 were about an octave high. All 108 controls without added upper partials retained their estimates. Only a single stationary upper partial was tested. No recordings, multiple peaks, audio edits or denoised output.

### Español

Excluir los picos aislados redujo la mediana del error absoluto de potencia del ruido de 9,37 a 0,16 dB en 324 ventanas. Solo 96 acertaron el tono dentro de 25 cents. Restar una sinusoide estimada en una copia y recalcular el periodo elevó la cifra a 288. Las otras 36 dieron una octava de más. Las 108 ventanas de control conservaron sus estimaciones. Solo se probó un parcial alto estacionario. Sin grabaciones reales, picos múltiples, edición ni salida de audio procesado.

### 简体中文

排除孤立高频峰值后，324个窗口的噪声功率绝对误差中位数从9.37降至0.16 dB，音高误差在25音分以内的仍为96个。在分析副本中减去估计的最强高频正弦分量，再估计周期后增至288个。其余36个高约一个八度。未加高频分量的108个对照窗口结果不变。仅测试单个稳定高频分量，未验证实际录音和多个峰值。未编辑原音或输出降噪音频。

### Reproduction · Windows x64 · Python 3.12.14

PowerShell, new output files, no downloads.

```powershell
python onset_noise_covariance.py covariance.json
python onset_noise_peaks.py peaks.json
$env:OSTF_COVARIANCE = "covariance.json"
$env:OSTF_PEAK_REPORT = "peaks.json"
python -m unittest -v test_onset_noise_peaks
```

[onset_noise_peaks.py](../../../../../../examples/sdk/audio-analysis/onset_noise_peaks.py) · onset-noise-peaks/1 · Offline diagnostic. No SDK export, DAW, device or LLM connection.

`study() -> dict` reuses the [noise shapes](noise-shapes.md) at 165, 220 and 330 Hz. Mono 44100 Hz source frames [0,2048) per window. Order 0 is the control. Orders 32 and 48 add one sinusoid of amplitude 0.12 before gain 0.5. Noise truth is the mean square of the scaled noise alone. Signed power error uses 10 log₁₀(estimate / truth), null for zero estimates. Frequency and noise labels enter scoring only.

`masked_fit(samples) -> (model, excludedBins)` detects strict peaks above 40 times local median power (±16 bins, truncated at band edges) and 1e−14 in bins [233,1024). Exclude ±4 bins per peak. Fall back to the original fit if fewer than half the bins remain. Invalid length or nonfinite samples raise ValueError.

`analyze(samples) -> dict` compares original, masked and projected estimates. For an interior strongest excluded bin, use three-bin Hann interpolation and a complex projection to estimate frequency, amplitude and phase. Repeat period estimation and octave checks on the residual. Otherwise keep the masked estimate. Input PCM is untouched. Missing periods and confidence remain null. Thresholds are experimental.
