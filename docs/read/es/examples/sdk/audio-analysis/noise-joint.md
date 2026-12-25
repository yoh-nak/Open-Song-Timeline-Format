# Joint peak estimation / 近接ピークの同時推定 / Estimación conjunta de picos / 相邻峰值联合估计

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-joint.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-joint.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-joint.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-joint.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-joint.md)


[Audio analysis](README.md) · [Sequential method / 逐次推定 / Método secuencial / 逐次估计](noise-multi.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Synthetic mono · pitch error within ±25 cents
                                     sequential     joint when close
21.53 Hz gap                            14 / 108   →    87 / 108
43.07 Hz gap                             2 / 108   →    96 / 108
other five cases                       477 / 540   →   477 / 540
total                                  493 / 756   →   660 / 756
```

### 日本語

逐次推定が近接ピークで停止した206窓で、元のスペクトルから2成分の周波数、振幅、位相を同時に推定した。解析用コピーでその2成分を引いて周期を再推定すると、近接する2成分を含む216窓中183窓が25セント以内に収まった。従来の正解はすべて維持した。全756窓でピークの個数と位置は許容範囲内だったが、音高は96窓で約1オクターブ高かった。合成試験の2成分は等振幅で、位相の初期値も同じ。実録音での精度、音源分離、リアルタイム処理は未検証。

### English

In 206 windows where sequential estimation stopped on close peaks, two frequencies and complex amplitudes were fitted jointly to the original spectrum. Subtracting both on a private copy before period estimation brought 183 of 216 close pairs within 25 cents without losing previous passes. All 756 peak sets matched within tolerance, yet 96 pitch estimates were about an octave high. The grid used equal amplitudes and initial phases. No real recording, source separation or real-time validation.

### Español

En 206 ventanas con picos cercanos se estimaron conjuntamente dos frecuencias y amplitudes complejas sobre el espectro original. Tras restar ambas en una copia, 183 de 216 pares quedaron dentro de 25 cents sin perder aciertos previos. Los 756 conjuntos de picos coincidieron dentro de la tolerancia, pero 96 tonos quedaron una octava por encima. Se usaron amplitudes y fases iniciales iguales. Sin validación con grabaciones reales, separación de fuentes ni tiempo real.

### 简体中文

在逐次估计因峰值过近而停止的206个窗口中，从原始频谱联合估计两个频率和复振幅。在分析副本中减去两者并重新估计周期后，216个近邻双峰窗口中183个音高误差在25音分以内，保留了此前的正确结果。756窗的峰值数量和位置均在容差内，但96窗的音高仍高约一个八度。测试采用相同振幅和初相位。尚未验证实际录音、音源分离或实时处理。

### Reproduction · Windows x64 · Python 3.12.14

Use fresh output names in PowerShell. No downloads.

```powershell
python onset_noise_multi.py multi.json
python onset_noise_joint.py joint.json
$env:OSTF_MULTI_REPORT = "multi.json"
$env:OSTF_JOINT_REPORT = "joint.json"
python -m unittest -v test_onset_noise_joint
```

[onset_noise_joint.py](../../../../../../examples/sdk/audio-analysis/onset_noise_joint.py) · onset-noise-joint/1 · Offline diagnostic. No SDK export, DAW, device or LLM connection, audio export or automatic edits.

`study() -> dict` reuses the [seven cases](noise-multi.md) and scores original F0 on mono 44100 Hz source frames [0,2048). Each expected peak must match within half a bin with equal counts. The two close cases add a nonharmonic neighbor to harmonic 32. Ground truth is used for scoring only.

`analyze(samples) -> dict` retains the sequential result unless it stopped at too-close after one or two removals spanning at most three bins. If a fit or its period estimate is unavailable, keep that result. The original stop reason stays visible. Missing pitch and confidence remain null. Invalid length or nonfinite samples raise ValueError. Input samples are unchanged.

`fit_pair(samples, anchor) -> dict | None` searches a 13-bin neighborhood of the anchor in Hz. The model uses a centered Hann response and complex least squares. Start at quarter-bin steps, refine to 1/128 bin, and allow 0.75–3 bins between peaks. Reject edge neighborhoods, negligible energy, residual power above 10% or an amplitude ratio below 0.15. Coefficients are real/imaginary pairs referenced to frame 1024. Experimental cutoffs have no calibrated confidence.
