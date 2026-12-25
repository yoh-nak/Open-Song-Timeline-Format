# Synthetic pitch controls / 合成音の音高検証 / Pruebas de tono sintético / 合成音音高验证

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/tone-controls.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/tone-controls.md) [![Español](../../../../../images/nav/lang-es.svg)](tone-controls.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/tone-controls.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/tone-controls.md)


[Audio analysis](README.md) · [Peak ranks / ピーク順位 / Orden de picos / 峰值排名](string-ranks.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Source frames at 44100 Hz · mono
0             2048     2489             4537
|  initial     | ramp   |  final          |
|<--- 2048 --->| 441    |<---- 2048 ----->|
                 excluded
```

|Final condition|Fundamental|Second harmonic|Raw within ±25 cents|Checked within ±25 cents|Rank reversals|
|---|---:|---:|---:|---:|---:|
|steady|0.6|0.2|15/15|15/15|0|
|gain|0.15|0.05|15/15|15/15|0|
|swap|0.2|0.6|15/15|15/15|7|
|weak|0.02|0.6|2/15|15/15|7|
|pure|0.6|0|15/15|15/15|0|

### 日本語

初期音高165、220、330 Hzに対し、−1200、−100、0、+100、+1200セントの変化と5種類の振幅条件を組み合わせた。音高を維持して基音と第2倍音の強さを入れ替えた3例すべてでピーク順位が逆転した。周期の推定値とその倍の周期を照合すると、音高変化の誤差が25セント以内の例は62件から75件に増えた。別の220 Hz固定試験で振幅を0.002と0.6にすると約1オクターブ高く誤推定した。実録音での精度は未検証。

### English

Three starting frequencies (165, 220, 330 Hz), five shifts (−1200, −100, 0, +100, +1200 cents) and five amplitude settings give 75 cases. All three unchanged-pitch swaps reversed peak ranks. Checking twice the initial lag raised the number of shift estimates within 25 cents from 62 to 75. A separate constant 220 Hz case with amplitudes 0.002 and 0.6 still read about an octave high. Real recording accuracy is unknown.

### Español

Se combinaron tres frecuencias iniciales (165, 220, 330 Hz), cinco cambios (−1200, −100, 0, +100, +1200 cents) y cinco ajustes de amplitud. Los tres intercambios sin cambio de tono invirtieron los picos. Comprobar el doble del periodo elevó de 62 a 75 los casos con error de hasta 25 cents. Otra prueba a 220 Hz con amplitudes 0,002 y 0,6 dio una octava de más. Falta validar con grabaciones reales.

### 简体中文

三个起始频率（165、220、330 Hz）、五种音高变化（−1200、−100、0、+100、+1200音分）与五组振幅组合成75例。三例保持音高并交换基音与第二谐波强度的测试均出现峰值排名反转。复核两倍周期后，变化误差在25音分以内的案例从62个增至75个。另测固定220 Hz、振幅0.002与0.6时仍高估约一个八度。尚未验证真实录音精度。

### Reproduction · Windows x64 · Python 3.12.14

Run in this directory with a new output path. No audio downloads.

```powershell
python onset_tone_controls.py tones.json
python -m unittest -v test_onset_tone_controls
```

[onset_tone_controls.py](../../../../../../examples/sdk/audio-analysis/onset_tone_controls.py) · onset-tone-controls/1 · Offline diagnostic only. No SDK export, automatic edits, DAW or real-time validation.

`study() -> dict` generates the grid. Initial linear amplitudes are 0.6 and 0.2. The phase-continuous ramp interpolates frequency and amplitude. Processed and excluded source frames are half-open. The expected shift enters scoring only. The exploratory thresholds were selected on these controls.

`analyze(samples) -> dict` compares two stationary sections of a 4537-frame mono signal. It reports spectral ranks, raw and checked periods and signed shifts in cents. Invalid length or nonfinite analyzed samples raise ValueError. Silence or no supported period gives a null shift. Confidence is null.

The first normalized squared difference minimum below 0.1 is interpolated over 80–700 Hz. Each lag uses 1495 samples. At the interpolated lag, compare the residual with twice the lag when in range. Double the period only for residual ≥0.001 and a new residual below 10% of the first. A rank reversal alone never triggers correction. The 10 ms transition is excluded. This experiment does not measure onset timing or pitch tracking during transitions.
