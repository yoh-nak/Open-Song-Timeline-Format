# Noise and upper partials / 相関雑音と高次倍音 / Ruido y parciales / 相关噪声与高次谐波

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-shapes.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-shapes.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-shapes.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-shapes.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-shapes.md)


[Audio analysis](README.md) · [White noise / 白色雑音 / Ruido blanco / 白噪声](noise-grid.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Within ±25 cents per 36 windows · checked → compensated
Noise              no extra     5th harmonic    12th harmonic
white                9 → 30       36 → 36          9 → 30
sum                  9 →  9       36 → 36          9 →  9
difference           9 → 27       36 → 36          9 → 24
```

### 日本語

隣接サンプルの和と差を使い、白色雑音と実効値を揃えた。324件中、25セント以内の推定は162件から237件に増え、従来の正解は維持した。残る87件は約1オクターブ高かった。隣接和の雑音では改善しなかった。第5倍音を加えた108件は補正前からすべて許容範囲内だった。実録音や雑音除去の性能は未検証。

### English

Adjacent sums and differences were matched to white noise RMS. Estimates within 25 cents rose from 162 to 237 of 324 with no losses. The other 87 were about one octave high. Adjacent sums showed no improvement. All 108 fifth-harmonic cases already passed before compensation. Recording accuracy and denoising are untested.

### Español

Se igualó el valor eficaz de sumas y diferencias adyacentes al del ruido blanco. Los aciertos dentro de 25 cents subieron de 162 a 237 de 324 sin pérdidas. Los otros 87 quedaron una octava por encima. Las sumas no mejoraron. Los 108 casos con quinto armónico ya pasaban antes. No se evaluaron grabaciones reales ni reducción de ruido.

### 简体中文

对相邻样本求和或求差，再将有效值调至与白噪声一致。324例中，25音分以内的从162增至237，原有正确结果全部保留。其余87例高约一个八度。相邻求和的噪声组没有改善。加入第五谐波的108例在补偿前已全部达标。未验证实际录音精度或降噪效果。

### Reproduction · Windows x64 · Python 3.12.14

Use new output paths in PowerShell. No downloads.

```powershell
python onset_noise_grid.py grid.json
python onset_noise_shapes.py shapes.json
$env:OSTF_NOISE_GRID = "grid.json"
$env:OSTF_NOISE_SHAPES = "shapes.json"
python -m unittest -v test_onset_noise_shapes
```

[onset_noise_shapes.py](../../../../../../examples/sdk/audio-analysis/onset_noise_shapes.py) · onset-noise-shapes/1 · Offline example, no SDK export, external connection, DAW or automatic edits.

`study() -> dict` uses mono 44100 Hz frames [0,2048). Each cell combines 165/220/330 Hz, fundamental amplitudes 0.02/0.06, noise −30/−20 dB relative to second-harmonic RMS and seeds 7/19/43. Second harmonic amplitude 0.6, optional upper partial 0.42, final gain 0.5. White cases without extra partials reuse 36 earlier controls.

`background(seed, db, shape) -> list` pairs each white draw with x[n] ± x[n−1], using zero before frame 0 and normalizing RMS. Unknown shapes raise KeyError. `measure(hz, amp, bg, order) -> dict` uses order 0, 5 or 12 in the study. Wrong background length raises ValueError. The unchanged white-noise estimator receives PCM alone. Missing periods remain null. Results do not establish a general noise threshold.
