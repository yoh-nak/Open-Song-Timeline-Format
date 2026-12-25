# Period thresholds / 周期検出のしきい値 / Umbrales de período / 周期检测阈值

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/period-limits.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/period-limits.md) [![Español](../../../../../images/nav/lang-es.svg)](period-limits.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/period-limits.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/period-limits.md)


[Audio analysis](README.md) · [Continuity / 前後の音高 / Continuidad / 音高连续性](period-context.md) · [Recording selection](search-transfer.md) · [Tone controls](tone-controls.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
                         prior (370)                separate (416)
                   hit  miss  gain loss oct    hit  miss  gain loss oct
default  0.1        69   229     0    0   0     89   247     0    0   0
direct   0.2       111   153    31    3   6    150   138    48    0  12
direct   0.3       142    82    63    4   7    175    89    70    1  12
direct   0.4       154    47    78    6   8    193    38    88    2  14
fallback 0.2       100   153    31    0   4    137   138    48    0  11
fallback 0.3       132    82    63    0   4    159    89    70    0  11
fallback 0.4       147    47    78    0   5    177    38    88    0  13
guard    0.2        80   202    11    0   0    112   212    23    0   0
guard    0.3        91   175    22    0   0    119   199    30    0   0
guard    0.4        92   170    23    0   1    123   179    34    0   1
```

### 日本語

弦の音高を推定できないときに、どこまで周期の条件を緩められるか調べた。表は左から注釈の±25セント以内、推定なし、推定なしから一致に転じた件数、従来の一致を失った件数、新たに1オクターブ外れた件数。direct は全件に新しいしきい値を使う。fallback は既定の推定がない場合だけ再判定する。guard はさらに、最も強いスペクトルピークと50セント以内で一致することを求める。ピークが倍音なら基音を見送る可能性がある。

0.3で再試行した場合、ピーク照合で新たなオクターブ誤りは15件から0件に減った。追加の102件中、注釈に一致したのは52件で、50件は範囲外。基準は平均律の注釈であり、演奏時の周波数とはずれ得る。同じ4録音の別区間で、既定動作は変更していない。

### English

How much can we relax the period test on strings? Columns count matches within 25 cents of the label, missing estimates, missing converted to matches, lost matches and new octave errors. Direct applies a looser limit everywhere. Fallback retries missing estimates only. Guard also requires the dominant spectral peak within 50 cents. A strong harmonic can veto the fundamental.

At 0.3 the peak check reduced new octave errors from 15 to zero. Of 102 additional estimates, 52 matched the labels and 50 fell outside tolerance. Performed pitch may differ. Defaults unchanged.

### Español

¿Cuánto se puede flexibilizar la detección del período en cuerdas? Las columnas indican aciertos a ±25 cents de la anotación, ausencias, ausencias recuperadas como aciertos, aciertos perdidos y nuevos errores de octava. Direct cambia el umbral siempre. Fallback solo reintenta las ausencias. Guard exige además que el pico dominante esté a 50 cents o menos. Un armónico fuerte puede excluir la fundamental.

Con 0,3 la comprobación del pico redujo de 15 a cero los nuevos errores de octava. De 102 estimaciones adicionales, 52 coincidieron con la anotación y 50 quedaron fuera del margen. La interpretación puede diferir. Se conserva el ajuste inicial.

### 简体中文

弦乐周期检测可放宽到什么程度？各列为与标注相差不超过25音分、无估计、从无估计转为命中、丢失原有命中、新增八度错误的数量。direct 全部放宽阈值，fallback 仅在原先无估计时重试，guard 还要求与最强频谱峰相差不超过50音分。强谐波可能使基频被排除。

以0.3重试时，峰值校验将新增八度错误从15例降至0例。新增102例估计中52例命中标注，50例超差。演奏音高可能与标注不同。默认设置不变。

### PowerShell · Windows x64 · Python 3.12.14

Use the local [MusicNet WAV and CSV pairs](instruments.md) for violin 2191 and 2659 and cello 2298 and 2217. Set `OSTF_GROWTH_MUSICNET` to the input directory.

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_PERIOD_LIMITS = Join-Path $env:TEMP "period-$([guid]::NewGuid()).json"
python onset_period_limits.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_PERIOD_LIMITS
python -m unittest test_onset_period_limits test_onset_tone_controls
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_period_limits.py) · [period_minima(samples)](../../../../../../examples/sdk/audio-analysis/onset_tone_controls.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_period_limits.py)

`onset-period-limits/1` uses raw 2048-frame mono centers at 44100 Hz before noise compensation or projection. Each take contributes [72,96) s prior and [12,36) s separate, split into 12 s excerpts. Same takes, different frames. As in the [previous check](search-transfer.md), a single annotation must span three windows. Only the center is processed. Source ranges are absolute and half-open. The WAV and CSV hashes bind each excerpt. MIDI at A4 = 440 Hz supplies nominal references only. No calibrated confidence or automatic edits.

First local minimum in lag order strictly below the normalized squared difference limit, interpolated within 80–700 Hz. Peak comparison uses a Hann window. Octave errors are within 25 cents of ±1200 cents. Counts compare each method with default, so gains exclude corrections to existing wrong estimates. See transitions for all outcomes. Invalid window length, nonfinite samples or hash mismatch raise ValueError. Missing inputs and existing output raise OSError. Offline example only, no SDK export or DAW test.
