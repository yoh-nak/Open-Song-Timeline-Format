# Half-period evidence / 半周期の検証 / Medio período / 半周期验证

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/half-period.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/half-period.md) [![Español](../../../../../images/nav/lang-es.svg)](half-period.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/half-period.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/half-period.md)


[Audio analysis](README.md) · [Pitch ceiling / 音高探索の上限 / Límite de frecuencia / 音高上限](pitch-ceiling.md) · [Focus](signed-offsets.md) · [Comparison](period-context.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Octave-low centers · focus
take   frame     estimate Hz   near half Hz   minimum   odd/even dB   both
2203   1819870       218.06         435.83     0.1133     −13.22        —
2204   2350558       349.52         701.20     0.0144     −45.76        +
2204   2455006       349.29         700.89     0.0222     −40.67        +
2217   4425182        98.11         195.49     0.7126      −1.72        —
2217   4478942        98.39         196.85     0.5040      −4.86        —
2217   4738270        86.28         172.97     0.2682      −9.92        —
2217   4786398       164.69         328.90     0.1816     −13.97        —
2217   5248222        98.44         197.16     0.3499      −7.52        —

                           focus                    comparison
centers / estimated        345 / 153                786 / 322
eligible / matched          75 / 45                 188 / 90
                         fixed lost other         fixed lost other
half only                  4    0     0             12    2    12
even only                  2    0     1              3    0     4
both                       2    0     0              3    0     3
```

### 日本語

既存の推定周波数を2倍にした場合を比較した。下表の各組は低いオクターブから注釈の±25セント以内に入った件数、元の一致を失った件数、ほかに印が付いて範囲外のまま残った件数。対象群で一致した111件のうち、2倍にしても700 Hz以下なのは45件。別区間では同じ条件で90件。両条件でこれらの一致は維持されたが、対象群の低いオクターブ8件中6件は未解決。

最初の表の周波数は半周期近くの極小点から求めた診断値。フルート2204の2件は差が0.1未満でも補間後に700 Hzを超えた。テスト中だけ上限を710 Hzにすると両候補が選ばれた。ほかの6件は差が0.1以上だった。倍音条件は奇数次と偶数次のパワー比が−20 dB以下、半周期条件は補間残差が0.2未満。原因の切り分けに使い、上限も音声も変更しない。

### English

Score the hypothetical doubled estimate. Each triplet counts low octaves brought within 25 cents of the label, lost matches and other flagged estimates still outside tolerance. Only 45 of 111 focus matches could double within 700 Hz. There were 90 eligible matches in the comparison. Both gates together preserved these matches but left six of eight low octaves unresolved in the focus set.

Near-half frequency describes a local minimum, distinct from the doubled estimate. Two flute 2204 minima below 0.1 interpolated above 700 Hz. A test-only ceiling of 710 Hz selected both. Six others failed the 0.1 limit. Compare odd/even power at or below −20 dB and interpolated half-period residual below 0.2. No default or audio changes.

### Español

Se evalúa la frecuencia estimada duplicada. Las ternas cuentan octavas bajas que pasan a ±25 cents de la anotación, aciertos perdidos y otros casos marcados aún fuera del margen. Solo 45 de 111 aciertos podían duplicarse sin superar 700 Hz y otros 90 en la comparación. Las dos condiciones conservaron esos aciertos pero dejaron seis de ocho octavas bajas sin resolver en el grupo inicial.

La frecuencia cercana al medio período procede de un mínimo local. Dos mínimos de la flauta 2204 inferiores a 0,1 superaron 700 Hz tras interpolar. Con un límite de 710 Hz solo en la prueba se eligieron ambos. Los otros seis no cumplieron el límite de 0,1. Se exige potencia impar/par de −20 dB o menos y residuo interpolado inferior a 0,2. Sin cambios en los valores iniciales ni el audio.

### 简体中文

评估估计频率加倍后的结果。下表每组三列为低八度转为命中标注±25音分、原有命中丢失、其他被标记但仍超差的数量。目标组111个命中中仅45个加倍后不超过700 Hz，对照组有90个。两项条件同时使用时保留这些命中，但目标组8个低八度中仍有6个未解决。

半周期附近的频率来自局部极小值，区别于估计频率加倍。长笛2204的两例极小值低于0.1，插值后超过700 Hz。仅测试时将上限改为710 Hz，两例均被选中。其余6例未满足0.1阈值。奇偶次功率比要求不超过−20 dB，半周期插值残差小于0.2。默认设置和音频均不变。

### PowerShell · Windows x64 · Python 3.12.14

Use the [local WAV and CSV pairs](instruments.md) for flute 2203/2204, cello 2298/2217 and violin 2191/2659. Set the two input report variables using [signed offsets](signed-offsets.md) and [period context](period-context.md).

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_HALF_PERIOD = Join-Path $env:TEMP "half-$([guid]::NewGuid()).json"
python onset_half_period.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_SIGNED_OFFSETS $env:OSTF_PERIOD_CONTEXT $env:OSTF_HALF_PERIOD
python -m unittest test_onset_half_period
```

[study(folder, signed, context) → dict](../../../../../../examples/sdk/audio-analysis/onset_half_period.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_half_period.py) · [Detector](../../../../../../examples/sdk/audio-analysis/onset_tone_controls.py)

`onset-half-period/1` · mono 44100 Hz. Source hashes, annotated centers and stored scores are checked. The earlier estimates are inputs. Each scored center uses 2048 frames of original PCM. Absolute half-open processed and unprocessed intervals exclude missing centers from measurement. Same cello recordings across disjoint selections. Nominal labels are evaluation references only.

At lag T = 44100 / estimated Hz, compare normalized differences at T and T/2 using linear interpolation. Search within ±50 cents of twice the estimate for the nearest interpolated minimum and log the integer-lag difference. Sum squared Hann amplitude projections at orders 1–8 separately by parity. No ratio decision with zero even power. A missing estimate, flat signal or doubled estimate above 700 Hz cannot trigger a flag. No calibrated confidence, automatic edit, SDK export or DAW test. Mismatched bindings or invalid windows raise ValueError. Missing files and existing output raise OSError.
