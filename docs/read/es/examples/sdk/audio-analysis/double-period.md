# Double period / 2倍周期の候補 / Periodo doble / 双倍周期

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/double-period.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/double-period.md) [![Español](../../../../../images/nav/lang-es.svg)](double-period.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/double-period.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/double-period.md)


[Audio analysis](README.md) · [Adjacent periods / 前後の周期 / Periodos vecinos / 相邻周期](adjacent-period.md) · [Fixed vote](band-validation.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Violin 2659 [760798,762846) · 44100 Hz mono · MIDI 62 ≈ 293.66 Hz
                    lag (frames)    Hz       normalized difference
700 / 1400 Hz           74.795    589.61     ██████████████████ 0.08928
alternative            149.563    294.86     ████████           0.04179

1087 centers · 428 matches at 1400 Hz · ±25 cents
596 agreed estimates · 545 nearby minima
mode          changed    gained    lost    matches
available         426         1     291        138
better             78         1      55        374
strong             14         1      10        419
supported           6         1       4        425
```

### 日本語

前回と同じ24区間で探索上限700 Hzと1,400 Hzの推定が一致したとき、半分の周波数から±50セント以内で最も近い周期差の極小点を探す。注釈は区間の選定と採点に使う。図はバイオリンの元フレーム位置と補間後の正規化差を示す。値が小さいほど波形の繰り返しが近い。

整数周期での正規化差が0.1未満の候補を available とする。補間後の差が元より小さい場合を better、半分未満を strong、さらに奇数次パワーが偶数次の1％を超える場合を supported とした。supported では図の1件が一致に戻ったが、フルート1件とバイオリン3件を誤って1オクターブ下げた。同じ録音での探索結果であり、自動補正には使わない。

### English

On the same 24 blocks, when both ceilings return the same estimate, take the nearest local difference minimum within 50 cents of half the frequency. Labels select centers and score outcomes. The plot shows source frames and interpolated normalized differences. Smaller values mean closer waveform repetition.

Require integer-lag difference below 0.1 (available). Compare interpolated differences below the original (better), below half (strong), and strong with odd power above 1% of even power (supported). The supported rule recovered the example but dropped one correct flute and three correct violin estimates by an octave. Exploratory on the same recordings, no automatic correction.

### Español

En los mismos 24 bloques, si ambos límites dan la misma estimación, se busca el mínimo local de diferencia más cercano a la mitad de la frecuencia dentro de ±50 cents. Las etiquetas seleccionan centros y puntúan resultados. El gráfico muestra posiciones originales y diferencias normalizadas interpoladas. Un valor menor indica mayor semejanza.

Se exige diferencia inferior a 0,1 con retardo entero (available). Se compara la diferencia interpolada con la original (better si disminuye), con la mitad (strong si es menor) y se exige además potencia impar superior al 1 % de la par (supported). La regla supported recuperó el ejemplo pero bajó una octava un acierto de flauta y tres de violín. Prueba exploratoria con las mismas grabaciones, sin corrección automática.

### 简体中文

在相同的24段中，若两个上限得出相同估计，则在一半频率的±50音分内寻找最接近的差值局部极小点。标注用于选取中心和评分。图示原始帧位置和插值后的归一化差值，数值越小，波形重复越接近。

整数延迟差值须低于0.1（available）。插值差值小于原值为 better，低于一半为 strong，另要求奇次功率超过偶次功率的1%为 supported。supported 恢复了图中的命中，但误将1个长笛和3个小提琴的正确估计降低一个八度。仅在相同录音上探索，不自动校正。

### Python 3.12.14 · Windows x64 · examples/sdk/audio-analysis

```powershell
python onset_band_validation.py MUSICNET_DIR validation.json
python onset_double_period.py MUSICNET_DIR double.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_BAND_VALIDATION="validation.json"
$env:OSTF_DOUBLE_PERIOD="double.json"
python -m unittest test_onset_double_period
```

`onset-double-period/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `processed`, `unprocessed` · `alternative=null` if skipped or absent · `confidence=null` · mismatched input → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
