# Ceiling groups / 探索上限別の候補 / Grupos por límite / 搜索上限分组

[Audio analysis](README.md) · [Upper-only context / 高い上限だけの推定 / Solo límite alto / 仅高上限](wide-context.md) · [Instrument comparison](period-transfer.md) · [Center search](double-period.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · 42 × 12 s · 2048 frames per center
                          baseline            difference < 0.2
group          centers    matches   high      changed   gained    lost
agreed             970       563      1          869        1      555
different          271       184      2          265        2      184
wideOnly            36         7      1           24        1        7
missing            453         0      0            0        0        0
total             1730       754      4         1158        4      746

high = one octave high (±25 cents) · source frame positions
take     start      group          Hz → lower Hz    difference   cents vs label
2203   1341918    different    868.02 → 434.43        0.0104       −22.05
2203   6216669    wideOnly    1161.53 → 582.18        0.1238       −15.24
2203   6223070    different    997.74 → 498.08        0.0712       +14.65
2659    760798    agreed       589.61 → 294.86        0.0456        +7.03
```

### 日本語

上限700 Hzと1,400 Hzで同じ値、異なる値、1,400 Hzのみ、両方なしの4群。1,400 Hz側の推定があるとき、半分の周波数から±50セント以内で最も近い正規化差の極小点を探す。注釈は区間選択と採点に使用し、±25セント以内を一致とした。

表は整数遅延での正規化差が0.2未満なら一律に低い候補を選ぶ試験。1,400 Hzのみの群で従来の0.1未満では切り替えなし。0.2未満では582.18 Hzを回復したが、正しい7件をすべて失った。4件に一致候補があることと、自動で選べることは別である。既存の判定は変更していない。

### English

Group 700 and 1400 Hz estimates as equal, different, 1400 only or neither. Search for the nearest local minimum of normalized difference within 50 cents of half the wide estimate. Labels select centers and score matches within 25 cents.

The table switches whenever the integer-lag difference is below 0.2. In the wide-only group the original cutoff below 0.1 switched none. Below 0.2 the 582.18 Hz match was recovered at the cost of all seven correct estimates. Four matching candidates do not establish reliable selection. Existing decisions are unchanged.

### Español

Se agrupan las estimaciones de 700 y 1400 Hz en iguales, distintas, solo 1400 o ninguna. Se busca el mínimo local de diferencia normalizada más cercano a la mitad de la frecuencia del límite alto dentro de ±50 cents. Las etiquetas seleccionan centros y puntúan aciertos dentro de ±25 cents.

La tabla aplica el cambio si la diferencia con retardo entero es inferior a 0,2. En el grupo con solo 1400 Hz, el umbral original de 0,1 no produjo cambios. Con 0,2 se recuperó el acierto de 582,18 Hz y se perdieron los siete aciertos originales. Hallar cuatro candidatos correctos no garantiza una selección fiable. Se mantiene la decisión anterior.

### 简体中文

按700和1400 Hz上限的估计分成相同、不同、仅1400和均无四组。在高上限估计的半频±50音分内寻找最近的归一化差值局部极小点。标注用于选择中心和评分，±25音分内算命中。

表中整数延迟差值低于0.2时一律切换。仅1400 Hz组在原阈值0.1下没有切换。放宽至0.2后恢复582.18 Hz，但原有7个命中全部丢失。找到4个正确候选并不能保证可靠选择。保留原有判定。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_ceiling_groups.py MUSICNET_DIR groups.json
python onset_period_transfer.py MUSICNET_DIR transfer.json
python onset_double_period.py MUSICNET_DIR double.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_CEILING_GROUPS="groups.json"
$env:OSTF_PERIOD_TRANSFER="transfer.json"
$env:OSTF_DOUBLE_PERIOD="double.json"
python -m unittest test_onset_ceiling_groups
```

`onset-ceiling-groups/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `rows[].processed`, `unprocessed` · `alternative=null` when absent (no switch) · `anyMinimum` unrestricted difference, `available` < 0.1, `relaxed` < 0.2 · `confidence=null` · duplicate block → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
