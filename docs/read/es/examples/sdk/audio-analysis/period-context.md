# Pitch continuity / 音高の連続性 / Continuidad de la altura / 音高连续性

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/period-context.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/period-context.md) [![Español](../../../../../images/nav/lang-es.svg)](period-context.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/period-context.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/period-context.md)


[Audio analysis](README.md) · [Note boundaries / 音符境界 / Límites de nota / 音符边界](period-harmonics.md) · [Period thresholds](period-limits.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
New decisions only        prior (229)               separate (247)
                      hit other octave gap       hit other octave gap
retry                  63   80     4    82        70   77    11    89
peak                   22   32     0   175        30   18     0   199
temporal                3    9     0   217         9   11     0   227
combined                1    1     0   227         8    2     0   237
```

### 日本語

弦楽器の音高を推定できなかったとき、前後の窓から再試行の候補を確認する。既定の推定がない476件だけを集計した。表は注釈の±25セント以内、その他の範囲外、1オクターブ誤り、推定なしの順。retry は周期のしきい値を0.1から0.3に緩める。peak は中央の最強ピークとの差を50セント以内に限定する。temporal は3窓すべてに推定値があり、最高と最低の差が50セント以内なら中央の候補を残す。combined は両条件を使う。

前後照合だけで残った32件のうち、注釈に一致したのは12件。範囲外の20件中17件は差が100セントを超えた。両条件で残った12件のうち9件が一致し、3件は100セント超。オクターブ誤りは±1200セントから25セント以内に限るため、例えば−1171.8セントは「その他」に入る。平均律の注釈は演奏周波数の実測値ではない。

### English

Check a retried pitch against both neighbors. Counts cover only the 476 missing defaults. Columns show matches within 25 cents of the label, other errors, octave errors and remaining gaps. Retry relaxes the period threshold from 0.1 to 0.3. Peak requires agreement with the strongest center peak within 50 cents. Temporal requires all three estimates with a total span at most 50 cents. Combined requires both checks.

Temporal matched 12 of 32. Of the other 20, 17 differed by more than 100 cents. Combined matched 9 of 12, with all three misses over 100 cents. Only errors within 25 cents of ±1200 count as octave errors, so −1171.8 cents falls under other. Equal-tempered labels are nominal.

### Español

Se comparan solo las 476 ventanas sin estimación inicial. Las columnas muestran aciertos a ±25 cents de la anotación, otros errores, errores de octava y ausencias. Retry relaja el umbral de período de 0,1 a 0,3. Peak exige una diferencia máxima de 50 cents con el pico dominante central. Temporal exige tres estimaciones con una separación total máxima de 50 cents. Combined exige ambas comprobaciones.

Temporal acertó en 12 de 32. De los otros 20, 17 se desviaron más de 100 cents. Combined acertó en 9 de 12 y los tres errores superaron 100 cents. Solo cuentan como octavas los errores a 25 cents o menos de ±1200. Por ello −1171,8 figura entre los demás. Las alturas anotadas son nominales.

### 简体中文

仅统计默认未估计的476例。各列为与标注相差不超过25音分、其他偏差、八度错误及仍无估计。retry 将周期阈值从0.1放宽至0.3。peak 要求与中央最强峰相差不超过50音分。temporal 要求三个窗口都有估计且最高与最低相差不超过50音分。combined 同时要求两项条件。

仅核对前后窗口时32例中12例命中，其余20例中17例偏差超过100音分。两项条件并用时12例中9例命中，3例偏差均超过100音分。八度错误限于与±1200音分相差不超过25音分，因此−1171.8归入其他偏差。平均律标注为名义音高。

### PowerShell · Windows x64 · Python 3.12.14

Set `OSTF_GROWTH_MUSICNET` to the local directory with pinned WAV and CSV pairs for violin 2191 and 2659 and cello 2298 and 2217.

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_PERIOD_LIMITS = Join-Path $env:TEMP "limits-$([guid]::NewGuid()).json"
$env:OSTF_PERIOD_CONTEXT = Join-Path $env:TEMP "context-$([guid]::NewGuid()).json"
python onset_period_limits.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_PERIOD_LIMITS
python onset_period_context.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_PERIOD_CONTEXT
python -m unittest test_onset_period_context
python -c "import os,json; from pathlib import Path; from onset_period_context import deviations; print(deviations(json.loads(Path(os.environ['OSTF_PERIOD_CONTEXT']).read_bytes())))"
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_period_context.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_period_context.py) · `onset-period-context/1`

Same four takes and [isolation rules](search-transfer.md) as the threshold comparison. Prior [72,96) s and separate [12,36) s use disjoint frames. Each excerpt binds WAV and CSV hashes. Mono 44100 Hz, 2048 frames per window. Half-open absolute source ranges distinguish requested excerpts, scored centers, processed PCM and unprocessed gaps. Existing estimates are preserved. Only a missing center with a retry reads both adjacent windows. Each neighbor independently uses 0.1 then 0.3 without propagation. `context.checked` distinguishes skipped neighbors from failed estimates. No calibrated confidence.

`analyze(samples, offset)` takes a center start relative to the excerpt and returns estimates and context. Reserve one full window on each side. Incomplete context, nonfinite analyzed PCM or mismatched hashes raise ValueError. Missing files and existing output raise OSError. Offline reference only. No SDK export, DAW test or audio edits.
