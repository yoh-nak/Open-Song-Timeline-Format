# Local noise power / 局所雑音のパワー推定 / Potencia de ruido local / 局部噪声功率估计

[Audio analysis](README.md) · [Noise smoothing / 雑音推定の平滑化 / Suavizado de ruido / 噪声估计平滑](noise-smoothing.md) · [Band definition](odd-bands.md) · [Window weights](odd-capped.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · periodic Hann · 2048 frames · odd orders 1, 3, 5, 7
FFT bin k    −5 −4 −3  ·  −1  0 +1  ·  +3 +4 +5
mixture        left       excluded       right   → local = (left + right) / 2
noise only                  target               → reference
pooled = mean of four local estimates

20 conditions · range across 10 conditions per noise shape · dB
noise          estimate    median |error|    P90 |error|     median error span
white          local       2.56–2.57         6.48            6.46
white          pooled      2.30              5.88            5.62
difference     local       2.52–2.60         6.43–6.57       6.34–6.54
difference     pooled      4.96–4.99        14.75            5.59–5.66

difference · flat gain · 40 dB SNR · signed median error (dB)
order             1         3         5         7
local           +0.82     +1.49     +0.19     +0.04
pooled         +13.66     +5.17     −0.19     −3.18
```

### 日本語

第2倍音と雑音を混ぜた信号だけから、奇数次の各帯域に含まれる雑音パワーを推定する。採点では、加えた雑音だけを同じ窓で測った値と比較する。誤差は10 log₁₀(推定値 / 参照値)。正は過大推定。各条件で768帯域を採点し、同じ次数の前後と中央の3窓で誤差の最大値と最小値の差を256組求めた。

一様乱数の白色雑音と、窓内で循環差分を取り実効値を戻した高域の強い雑音を比較。基準S/N比は20、40 dB。音量一定と、上昇・アクセントの各々で雑音連動または雑音一定の計5通り。同じ乱数列を再利用した。8帯域平均は変動が小さくても基本周波数付近を過大評価する場合がある。実録音は未検証。窓の重み変更や雑音除去は行わない。

### English

Only the mixture of harmonic 2 and noise enters the estimate. Score against the injected noise alone in the same target bins and window. Error is 10 log₁₀(estimate / reference). Positive means overestimation. Each condition covers 768 bands and 256 same-order error spans (maximum minus minimum over three windows).

Compare uniform white noise and its circular first difference rescaled to the original RMS. Reference SNRs are 20 and 40 dB. The five profiles are flat gain plus rise and accent with either scaled or fixed noise. Draws are reused across conditions. Pooling can reduce variation while overestimating noise near the fundamental. No recording tests, weight changes or denoising.

### Español

Solo la mezcla del segundo armónico y ruido entra en la estimación. La referencia es el ruido añadido por separado en las mismas celdas y ventana. El error es 10 log₁₀(estimación / referencia). Un valor positivo indica sobreestimación. Cada condición incluye 768 bandas y 256 rangos de error del mismo orden (máximo menos mínimo de tres ventanas).

Se compara ruido blanco uniforme con su primera diferencia circular ajustada al valor eficaz original. SNR de referencia de 20 y 40 dB. Se prueban nivel constante, subida y acento, estos dos con ruido fijo o escalado. Se reutilizan las secuencias. Promediar puede reducir la variación y sobreestimar el ruido cerca de la fundamental. Sin pruebas de grabaciones, cambios de pesos ni reducción de ruido.

### 简体中文

仅用第2次谐波与噪声的混合信号进行估计。参考值为同一窗、同一目标频点中单独注入的噪声功率。误差为10 log₁₀(估计值 / 参考值)，正值表示高估。每种条件统计768个频带和256组同阶三窗误差极差（最大值减最小值）。

比较均匀白噪声和在窗内循环一阶差分后恢复原有效值的高频增强噪声。参考信噪比为20和40 dB。五种条件为恒定电平，以及上升和重音各自配固定或同步缩放噪声。各条件复用随机序列。平均可能降低波动，但高估基频附近的噪声。未验证录音，未修改窗权重或降噪。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_local_noise.py noise.json
$env:OSTF_LOCAL_NOISE="noise.json"
python -m unittest test_onset_local_noise
```

`onset-local-noise/1` · seed 8130 · synthetic frames [0,6144) · `groups[].trials[].windows[]` · linear mean square · `local[].power`, `pooledPower`, `local[].referencePower` · zero estimate or reference → null dB error · `confidence=null` · incomplete window → ValueError · existing output → FileExistsError · offline example only · no DAW, SDK export or audio output.
