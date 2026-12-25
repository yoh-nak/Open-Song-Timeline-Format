# Pitch at note boundaries / 音符境界の音高 / Altura en los límites / 音符边界音高

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/period-harmonics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/period-harmonics.md) [![Español](../../../../../images/nav/lang-es.svg)](period-harmonics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/period-harmonics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/period-harmonics.md)


[Audio analysis](README.md) · [Validation / 別区間での検証 / Validación / 分段验证](boundary-validation.md) · [Continuity](period-context.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Cello   center      error     retry     dominant peaks (Hz)                    common  review
take    frame       cents     Hz        before | left  center right | after    orders
2298    3417822    +275.2     182.4      183.3 | 182.6 184.6  181.4 | 155.4    3       before
2298     676318    −395.0     175.1      297.0 | 175.5 170.7  171.4 | 179.5    2,3     —
2217     672222    −175.4     198.8      194.0 | 207.6 198.1  194.2 | 204.0    —       both

Minimum common orders     kept     within ±25 cents   outside
0                          12             9              3
1                           5             3              2
2                           4             3              1
```

### 日本語

前後とピークの照合で追加されたチェロ12件を再測定した。3窓で共通する倍音次数を2つ以上求めると、注釈に一致した9件のうち6件を失う。表の前後は注釈の境界の外側で、中央3窓と連続とは限らない。

隣接音が境界外の窓全体を占め、候補との差が注釈で25セント以内、実測ピークで50セント以内なら確認対象にする。範囲外3件中2件と一致9件中0件が該当した。676318では2音前のMIDI 53に5セントまで近づいたが、直前はMIDI 62で対象外。音の残りや注釈ずれの原因は特定できない。結果を見て設定した条件で、他の録音での精度は未検証。音声だけでの判定や自動修正には使わない。

### English

Replayed the twelve cello additions after both checks. Requiring two common harmonic orders lost six of nine matches. Outer windows lie just outside the annotation and need not touch the inner three.

Flag a side for review when a contiguous neighboring note covers the outer window and the retry agrees with its label within 25 cents and its measured peak within 50. This flagged two of three misses and none of nine matches. At 676318 the retry was within five cents of MIDI 53 two notes back, while the immediate predecessor was 62. Neither lingering sound nor annotation error is established. This post hoc annotation-assisted check has no independent validation and makes no edits.

### Español

Se repitieron las doce estimaciones adicionales de violonchelo. Exigir dos órdenes armónicos comunes perdió seis de nueve aciertos. Las ventanas exteriores están justo fuera de la anotación y pueden estar separadas de las tres interiores.

Se marca un lado si la nota contigua cubre la ventana exterior y la estimación difiere como máximo 25 cents de su anotación y 50 de su pico medido. Se marcaron dos de tres errores y ningún acierto. En 676318 la nota de dos posiciones antes era MIDI 53, a unos cinco cents, pero la anterior era 62. No se demuestra resonancia ni error de anotación. Regla exploratoria con anotaciones, sin validación independiente ni edición.

### 简体中文

复测通过两项校验后新增的12个大提琴窗口。要求三个窗口至少有两个共同谐波阶数会丢失9个命中中的6个。外侧窗口紧靠标注边界外部，未必与内部三个窗口相连。

相邻音符无间隔并覆盖整个外侧窗口，且候选与该标注相差不超过25音分、与实测峰值相差不超过50音分时标记该侧。3个偏差中标记2个，9个命中均未标记。676318处与前两个音符中的较早者MIDI 53相差约5音分，但紧邻的前音是62。无法据此确定余音或标注偏移。规则基于本组观察并依赖标注，未独立验证，不自动编辑。

### PowerShell · Windows x64 · Python 3.12.14

Local pinned MusicNet WAV and CSV pairs for 2298 and 2217 in `OSTF_GROWTH_MUSICNET`. For the selection test set `OSTF_PERIOD_CONTEXT` to the [previous JSON report](period-context.md).

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_HARMONICS_RETRY = Join-Path $env:TEMP "harmonics-$([guid]::NewGuid()).json"
python onset_period_harmonics.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_HARMONICS_RETRY
python -m unittest test_onset_period_harmonics
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_period_harmonics.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_period_harmonics.py) · [Peak measurement](../../../../../../examples/sdk/audio-analysis/onset_harmonics.py) · `onset-period-harmonics/1`

Mono 44100 Hz. Five 2048-frame windows per case, half-open absolute source frames, hashes and unprocessed gaps per excerpt. The middle three repeat the previous decision. A periodic Hann FFT estimates each dominant by log interpolation. Require all three dominants within 50 cents of the retry before intersecting orders 2–5. Local peaks must be at least 5% of dominant magnitude and within one FFT bin of the expected multiple. No common order can also mean the dominant test failed. Neighbors include ties at two distinct boundaries per side. Only the nearest group can trigger review. MIDI labels use A4 = 440 Hz. No calibrated confidence, DAW or SDK export. Hash, selection or window mismatch raises ValueError. Missing files and existing output raise OSError.
