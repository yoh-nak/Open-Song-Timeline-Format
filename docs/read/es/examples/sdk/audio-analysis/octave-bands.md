# Harmonic bands / 倍音帯域の推移 / Bandas armónicas / 谐波频带

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/octave-bands.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/octave-bands.md) [![Español](../../../../../images/nav/lang-es.svg)](octave-bands.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/octave-bands.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/octave-bands.md)


[Audio analysis](README.md) · [Fixed vote / 固定判定 / Voto fijo / 固定判定](band-validation.md) · [Octave conflicts](ceiling-context.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Flute 2203 · source frame   lower / upper Hz   odd/even > −20 dB (+)
1341918                     434.43 / 868.02    ++++++++----+++++++++
2773982                     438.86 / 875.29    +++++++++++++++++++++
6223070                     498.08 / 997.74    ---------------------
                                                time → 256 frames per step

Matches within 25 cents          prior           extra          vs 1400 Hz
                               all  high       all  high       gained lost
centers                        519   145       124    41
1400 Hz                        265    62        61    24          —    —
center                         263    60        60    23          0    3
sparse                         261    58        60    24          1    6
dense                          262    58        60    23          1    5
flanks (exploratory)           266    62        61    24          1    0
```

### 日本語

上限700 Hzと1,400 Hzで約1オクターブ違った104件について、低い候補の第1〜第8倍音を約5.8 ms間隔で追跡した。奇数次の合計パワーが偶数次の1%を超えた窓を＋で示す。中央1窓、間隔を空けた3窓、重なる21窓の過半数で低い候補を選ぶ。ほかは上限1,400 Hzの値を維持する。高音は注釈が700 Hzを超える内数。

21窓の多数決では約434 Hzの例を回復したが、約875 Hzの例を含む高音5件を失った。結果を見た後で、先頭7窓と末尾7窓のそれぞれ4窓以上で奇数次が偶数次を上回る場合も調べた。この条件は約434 Hzだけを選び直し、高音の一致86件を維持した。約498 Hzの誤りは未解決。追加比較では、全21窓のまま閾値だけを0 dBにすると変化なし。前後7窓ずつでも−20 dBのままでは高音5件を失った。両群とも探索に使用しており独立検証は未実施。

### English

For 104 octave conflicts between 700 and 1400 Hz searches, track orders 1–8 of the lower estimate every 5.8 ms. A plus marks odd power above 1% of even power. Choose low on a strict majority over one central, three separated or 21 overlapping windows. Otherwise retain the wide estimate. High labels above 700 Hz are a subset.

The dense vote recovered the 434 Hz case but lost five high matches including the 875 Hz case. After inspecting both groups we also required odd power greater than even power in at least four of the first seven and four of the last seven windows. This changed only the 434 Hz case and retained 86 high matches. The 498 Hz error remains. Cross-checking both factors, 0 dB across all 21 windows changed nothing. Outer thirds alone at −20 dB still lost five high matches. Independent validation is pending.

### Español

En 104 conflictos entre búsquedas de 700 y 1400 Hz se siguieron los armónicos 1–8 de la opción baja cada 5,8 ms. El signo + indica potencia impar superior al 1% de la par. Se elige la baja por mayoría estricta en una ventana central, tres separadas o 21 solapadas. En otro caso se conserva la búsqueda amplia. Las notas por encima de 700 Hz son un subconjunto.

La votación densa recuperó el caso de 434 Hz pero perdió cinco aciertos agudos, incluido el de 875 Hz. Tras examinar ambos grupos se exigió potencia impar mayor que la par en al menos cuatro de las siete primeras ventanas y cuatro de las siete últimas. Solo cambió el caso de 434 Hz y se conservaron los 86 aciertos agudos. Sigue el error de 498 Hz. Con 0 dB en las 21 ventanas no hubo cambios. Con −20 dB en los extremos se perdieron cinco aciertos agudos. Falta validación independiente.

### 简体中文

对700与1400 Hz上限下的104例八度冲突，每约5.8毫秒跟踪较低候选的第1至8次谐波。＋表示奇次功率超过偶次的1%。分别在中央1窗、间隔3窗或重叠21窗中过半时选择低音，否则保留宽范围估计。高音为标注超过700 Hz的子集。

21窗表决恢复了约434 Hz一例，但丢失包括约875 Hz在内的5个高音命中。观察两组结果后，另试首尾各7窗分别至少4窗奇次功率超过偶次功率的条件。仅约434 Hz一例被改选，保留86个高音命中。约498 Hz偏差仍存在。交叉比较显示，全部21窗改用0 dB时无变化，仅用首尾窗口但仍用−20 dB时仍丢失5个高音命中。尚未独立验证。

### PowerShell · Windows x64 · Python 3.12.14

Use the local pinned MusicNet WAV and CSV pairs for flute 2203/2204 and cello 2298/2217 in `OSTF_GROWTH_MUSICNET`. Set `OSTF_CEILING_CONTEXT` to the [prior JSON report](ceiling-context.md) to verify the replay.

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_OCTAVE_BANDS = Join-Path $env:TEMP "bands-$([guid]::NewGuid()).json"
python onset_octave_bands.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_OCTAVE_BANDS
python -m unittest test_onset_octave_bands
python -c "import json,os; from pathlib import Path; from onset_octave_bands import compare_votes; print(compare_votes(json.loads(Path(os.environ['OSTF_OCTAVE_BANDS']).read_bytes())))"
```

[study(folder) → dict and trace(samples, start, low) → dict](../../../../../../examples/sdk/audio-analysis/onset_octave_bands.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_octave_bands.py) · [FFT](../../../../../../examples/sdk/audio-analysis/onset_compare.py)

`onset-octave-bands/1` · 44100 Hz mono. Source hashes and absolute half-open ranges identify centers, processed windows and gaps. Supply 6144 finite frames, a nonnegative start and a lower candidate in 300–700 Hz. A periodic Hann FFT of 1024 frames advances by 256. Columns contain eight linear mean-square band powers. Sum the nearest bin and its two neighbors per order with scale 2/(1024² × 3/8). The three sparse indices are 2, 10 and 18, zero-based. Zero even power gives a null ratio vote and contributes no positive vote. The exploratory outer comparison uses absolute powers directly. Overlapping columns are correlated. Nominal labels are for evaluation only. No calibrated confidence, automatic edits, SDK export, DAW or singing test. Invalid inputs and mismatched source hashes raise ValueError. Missing files and existing output raise OSError.
