# Pitch under noise / 雑音下の音高推定 / Tono con ruido / 噪声下的音高估计

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/noise-grid.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/noise-grid.md) [![Español](../../../../../images/nav/lang-es.svg)](noise-grid.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/noise-grid.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/noise-grid.md)


[Audio analysis](README.md) · [Octave checks / 周期の照合 / Periodos / 周期核验](tone-controls.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Within ±25 cents · checked → white-noise trial
Noise dB     fundamental amplitude (second harmonic = 0.6)
              0.002   0.01    0.02    0.06    0.18   per cell
clean          0→0     0→0     3→3     3→3     3→3       3
−50            0→0     0→0     9→9     9→9     9→9       9
−40            0→0     0→0     9→9     9→9     9→9       9
−30            0→0     0→0     0→9     9→9     9→9       9
−20            0→0     0→0     0→3     0→9     9→9       9
−10            0→0     0→0     0→0     9→9     9→9       9
 −6             —       —       —       —       —        9
— no initial period
```

|Method|Within ±25 cents|Octave high ±25 cents|Other|Missing|
|---|---:|---:|---:|---:|
|raw|57|180|3|45|
|checked|108|129|3|45|
|trial|129|108|3|45|

### 日本語

165、220、330 Hzの基音と第2倍音に一様分布の白色雑音を加えた。雑音レベルは第2倍音の公称実効値を基準とする。波形から雑音の影響を推定して周期の照合に使うと、従来の108件を維持し、さらに21件が25セント以内に入った。基音振幅0.01以下では全件が許容範囲外または推定不能。−6 dBでは全45件が推定不能だった。雑音で最初の周期候補も変わるため、表から単一の限界値は決められない。実録音の精度や雑音除去の効果は未検証。

### English

Uniform white noise was added to a fundamental at 165, 220 or 330 Hz and its second harmonic. Noise dB is relative to nominal second-harmonic RMS. Estimating the noise contribution from PCM retained 108 correct estimates and added 21 within 25 cents. No case at fundamental amplitude 0.01 or below passed. All 45 cases at −6 dB lacked a period. Noise can change the initial lag, so the table gives no single cutoff. Recording accuracy and audio denoising are untested.

### Español

Se añadió ruido blanco uniforme a fundamentales de 165, 220 o 330 Hz y su segundo armónico. Los dB se refieren al valor eficaz nominal del segundo armónico. La estimación de ruido a partir del PCM conservó 108 aciertos y añadió 21 dentro de 25 cents. Ningún caso con amplitud fundamental de 0,01 o menos pasó. A −6 dB faltó el periodo en los 45 casos. El ruido cambia el retardo inicial y no hay un umbral único. No se evaluaron grabaciones reales ni reducción de ruido.

### 简体中文

对165、220、330 Hz的基音和第二谐波加入均匀分布的白噪声。噪声分贝以第二谐波的标称有效值为基准。从波形估计噪声影响后，保留原有108个正确结果，另有21个进入25音分以内。基音振幅不超过0.01时无一达标。−6 dB时45个样本均未估出周期。噪声会改变初选周期，无法据此确定单一阈值。未验证真实录音精度或音频降噪效果。

### Reproduction · Windows x64 · Python 3.12.14

Use a new output path in PowerShell. No downloads.

```powershell
python onset_noise_grid.py grid.json
$env:OSTF_NOISE_GRID = "grid.json"
python -m unittest -v test_onset_noise_grid
```

[onset_noise_grid.py](../../../../../../examples/sdk/audio-analysis/onset_noise_grid.py) · onset-noise-grid/1 · Offline reference example. No SDK export, automatic edits or DAW test.

`study() -> dict` measures absolute F0 on stationary mono 44100 Hz frames [0,2048) per row. The earlier shift experiment used two windows. Seeds 7, 19 and 43 reuse paired noise across settings. Clean rows occur once per pitch. Noise RMS before the common 0.5 gain is 0.6/√2 × 10^(dB/20). The report records actual noise RMS after gain, source peak, estimates, signed error in cents and null confidence. Each cell includes all missing estimates.

`compensated(samples, initial) -> dict | None` uses the first lag from period(). Third-difference mean square divided by 20 estimates independent noise variance. Subtract the estimated contribution to normalized lag error with linear interpolation weights, flooring at zero. Use twice the lag only when in range, the first adjusted error is at least 0.001 and the second is below one tenth of the first. Missing initial periods remain null. Invalid PCM length or nonfinite input to period() raises ValueError. Thresholds are exploratory. Strong high-frequency content or correlated noise can bias this estimate.
