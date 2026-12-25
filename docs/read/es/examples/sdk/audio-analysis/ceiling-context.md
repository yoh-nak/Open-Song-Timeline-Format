# High pitch context / 高音域の前後照合 / Contexto de notas agudas / 高音相邻窗口核对

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/ceiling-context.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/ceiling-context.md) [![Español](../../../../../images/nav/lang-es.svg)](ceiling-context.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/ceiling-context.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/ceiling-context.md)


[Audio analysis](README.md) · [Harmonic bands / 倍音帯域 / Bandas armónicas / 谐波频带](octave-bands.md) · [Ceilings](pitch-ceiling.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Matches within 25 cents        prior                 extra
                          all 519  high 145     all 124  high 41
700 Hz                      200        0          36        0
1400 Hz                     265       62          61       24
keepLow                     246       44          49       13
keepHigh                    264       61          61       24
defer                       245       44          48       13

Octave conflicts          total   both high   both low   unresolved
prior                        74       47          1          26
extra                        30       13          0          17

Flute 2203 · Hz         center candidates    wide neighbors
source frame    label    low      high        left     right
1341918         440.00   434.43   868.02       —       433.49
2773982         880.00   438.86   875.29     442.43    434.57
6223070         493.88   498.08   997.74     996.15   1053.86
```

### 日本語

上限700 Hzと1,400 Hzで中央の推定が約1オクターブ違う場合だけ、前後を上限1,400 Hzで調べる。両窓が互いに、かつ同じ候補に50セント以内で一致すれば、その候補を選ぶ。決められない場合は低い側を残す、高い側を残す、保留する3方式を比較した。表の高音は注釈が700 Hzを超える内数。追加群は同じフルート2録音の別区間である。

低い側を残すと434 Hzと498 Hzの例は一致するが、高音の一致を合計29件失った。前後がともに低い側を示した唯一の例では、注釈は880 Hzだった。どちらか一方でも低い側に近ければ確認用に印を付けると、5件中2件は注釈と一致していた。434 Hzの例は拾えても498 Hzの例は見逃した。この印は推定値を変更しない。自動補正は行わない。

### English

Only octave conflicts between the 700 and 1400 Hz center scans trigger 1400 Hz neighbor scans. Both neighbors must agree with each other and one candidate within 50 cents. Without agreement, keep the lower estimate, keep the higher estimate or abstain. High counts are a subset with labels above 700 Hz. Extra passages come from the same two flute takes.

Keeping the lower estimate when unresolved restored the 434 and 498 Hz cases but lost 29 high matches. The only unanimous low vote had an 880 Hz label. Separately flagging either neighbor near the lower candidate marked five cases, including two label matches. It caught the 434 Hz case and missed the 498 Hz case. Flags do not change estimates. No automatic correction.

### Español

Solo se analizan vecinos hasta 1400 Hz cuando las dos búsquedas centrales difieren una octava. Ambos vecinos deben concordar entre sí y con una opción dentro de 50 cents. Sin acuerdo se conserva la baja, la alta o se aplaza. Las notas agudas son el subconjunto anotado por encima de 700 Hz. Los pasajes adicionales proceden de las mismas dos tomas de flauta.

Conservar la baja en caso de duda recuperó los casos de 434 y 498 Hz pero perdió 29 aciertos agudos. El único voto bajo unánime tenía anotados 880 Hz. Marcar vecinos cercanos a la opción baja señaló cinco casos, incluidos dos aciertos. Detectó el caso de 434 Hz y omitió el de 498 Hz. Las marcas no modifican estimaciones. Sin corrección automática.

### 简体中文

仅当中央窗口在700与1400 Hz上限下的估计相差约八度时，用1400 Hz上限分析前后窗口。两侧彼此及与同一候选的差距均须在50音分以内。无法决定时比较保留低音、保留高音或暂缓三种方式。高音为标注超过700 Hz的子集。新增区间来自同两段长笛录音。

无法决定时保留低音可恢复434和498 Hz两例，但损失29个高音命中。唯一两侧均支持低音的例子标注为880 Hz。任一侧接近低音则另行标记，5例中2例原本命中。检出434 Hz一例，漏掉498 Hz一例。标记不改变估计，不自动校正。

### PowerShell · Windows x64 · Python 3.12.14

Use the pinned local MusicNet WAV/CSV pairs for flute 2203/2204 and cello 2298/2217 in `OSTF_GROWTH_MUSICNET`. Set `OSTF_CEILING` to the [prior report](pitch-ceiling.md) for the matched replay test.

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_CEILING_CONTEXT = Join-Path $env:TEMP "context-$([guid]::NewGuid()).json"
python onset_ceiling_context.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_CEILING_CONTEXT
python -m unittest test_onset_ceiling_context
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_ceiling_context.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_ceiling_context.py) · [Two-sided support](../../../../../../examples/sdk/audio-analysis/onset_octave_context.py)

`onset-ceiling-context/1` · mono 44100 Hz. Extra ranges [120,156) s for 2203 and [120,132) s for 2204. Each hash-bound excerpt records absolute half-open frame ranges. Center length is 2048 frames. Processed length is 6144 on conflicts, otherwise 2048. Gaps are the complement. Both center estimates must exist and differ by 1200 ±25 cents. All three policies retain the wide result outside conflicts. Gains and losses use the wide result as baseline and include abstentions. Evaluated against nominal labels only. No calibrated confidence.

`context.vote` identifies the lower (previous), higher (estimate) or unresolved (null) choice. `context.reason` separates bothLow, bothHigh, lowEvidence, incomplete and disagreement. A lower neighbor within 50 cents takes precedence over missing data on the opposite side for the review flag. This exploratory flag was designed after inspecting both groups. No independent validation, SDK export, DAW or singing test. Invalid source hashes, layouts or incomplete context raise ValueError. Missing input or existing output raises OSError.
