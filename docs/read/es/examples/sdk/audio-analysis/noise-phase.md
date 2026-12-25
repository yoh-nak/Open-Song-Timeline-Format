# Level and phase / 振幅比と位相差 / Amplitud y fase / 振幅比与相位差

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-phase.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-phase.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-phase.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-phase.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-phase.md)


[Audio analysis](README.md) · [Joint estimation / 同時推定 / Ajuste conjunto / 联合估计](noise-joint.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Seed 7 · pitch within ±25 cents · sequential → joint when accepted
36 windows per cell · phase of higher component at frame 0
amplitude ratio      0°         90°        180°       270°
1                 2 → 26     10 → 29      5 → 28     9 → 29
1/2              14 → 23     19 → 29     19 → 28    23 → 29
1/4              25 → 25     26 → 28     24 → 25    26 → 28
1/8              28 → 28     27 → 27     28 → 28    28 → 28
```

|Seed|Sequential|Conditional|Gained / lost|Matched fits|Median absolute ratio / phase errors|
|---|---:|---:|---:|---:|---:|
|7|313/576|438/576|127 / 2|222|0.187 dB / 3.85°|
|101|286/576|395/576|109 / 0|236|0.183 dB / 4.19°|

### 日本語

上側の成分を弱め、初期位相を変えた合成音で、音高誤差が25セント以内の窓は1,152窓中599窓から833窓に増えた。振幅比1/4で従来の正解2窓が約1オクターブ高くなった。確認フラグ19件にはこの2件と改善17件が含まれる。自動で従来値に戻す根拠には使えない。振幅比1/8で同時推定を採用したのは288窓中2窓だけ。振幅比と位相差の誤差は周波数が一致した窓に限る。実録音は未検証。

### English

For synthetic upper pairs with varying levels and phases, pitch within 25 cents rose from 599 to 833 of 1,152 windows. Two prior passes at ratio 1/4 became octave-high. The 19 flags covered these two and 17 improvements, so automatic rollback would discard valid estimates. At 1/8 only two of 288 windows used joint fits. Ratio and phase errors cover matched fits only. No real recordings were tested.

### Español

Con amplitudes y fases variables, los aciertos dentro de 25 cents subieron de 599 a 833 en 1152 ventanas sintéticas. Con razón 1/4 se perdieron dos aciertos por una octava de más. Las 19 alertas incluyeron ambos fallos y 17 mejoras, por lo que no se revierte el resultado automáticamente. Con 1/8 solo se aceptaron dos ajustes conjuntos de 288. Los errores de amplitud relativa y fase solo cubren ajustes coincidentes. Sin grabaciones reales.

### 简体中文

调整高频双峰的振幅和初相位后，1152个合成窗口中音高误差在25音分以内的从599增至833。振幅比为1/4时，两个原本正确的窗口高估一个八度。19个复核标记包含这两例及17个改善案例，因此不自动回退。振幅比为1/8时，288窗中仅2窗采用联合估计。振幅比和相位差误差只统计频率匹配的窗口。尚未验证实际录音。

### Reproduction · Windows x64 · Python 3.12.14

Use new output names in PowerShell. No downloads.

```powershell
python onset_noise_joint.py joint.json
python onset_noise_phase.py phase.json
$env:OSTF_JOINT_REPORT = "joint.json"
$env:OSTF_PHASE_GRID = "phase.json"
python -m unittest -v test_onset_noise_phase
```

[onset_noise_phase.py](../../../../../../examples/sdk/audio-analysis/onset_noise_phase.py) · onset-noise-phase/1 · Offline diagnostic. No SDK export, automatic edits, real-time processing, DAW or external connection.

`study() -> dict` tests two noise seeds, 7 and 101, separately. Each grid combines mono 44100 Hz frames [0,2048), F0 165/220/330 Hz, fundamental amplitude 0.02/0.06, three [noise shapes](noise-shapes.md) at −20 dB relative to nominal second-harmonic RMS, one or two FFT bins of separation, four amplitude ratios and four phases. Each row includes sequential and conditional F0 estimates. The two seeds reuse the same synthesis model.

`add_pair(base, hz, gap, ratio, degrees) -> (samples, tones)` adds harmonic 32 at amplitude 0.12 before gain 0.5, plus a higher neighbor at the stated amplitude ratio. Higher-component power varies with ratio. Unsupported controls or window lengths raise ValueError.

`pair_errors(pair, tones, ratio, degrees) -> dict | None` requires both fitted frequencies within half a bin of their targets. It moves the complex amplitudes from the window center to frame zero, then reports signed amplitude-ratio error in dB and wrapped phase error in degrees. Missing or unmatched pairs are excluded from these medians and retained in pitch scoring.

`review(obs) -> bool` flags a fitted weaker/stronger amplitude ratio below 1/3 and a disagreement of 1200 ±50 cents between estimates. This exploratory flag was chosen after inspecting seed 7. It never changes pitch. Absence of a flag cannot establish correctness. Confidence stays null.
