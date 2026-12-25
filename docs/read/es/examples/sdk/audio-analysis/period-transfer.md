# Period choices by instrument / 楽器別の周期比較 / Periodos por instrumento / 分乐器周期比较

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/period-transfer.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/period-transfer.md) [![Español](../../../../../images/nav/lang-es.svg)](period-transfer.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/period-transfer.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/period-transfer.md)


[Audio analysis](README.md) · [Shared shifts](shared-drift.md) · [Original passages](octave-bands.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · 18 × 12 s · ±25 cents
                            flute    cello    total
centers                       544       99      643
1400 Hz matches               313       13      326
same 700 / 1400 Hz estimate   346       28      374
  ↳ lower minimum             329       19      348
    ↳ recoverable               0        0        0
    ↳ selected                  3        0        3
      ↳ both-better             1        0        1
        ↳ gained / lost       0/1      0/0      0/1
final matches                 312       13      325

Flute 2203 · center start (source frames) · Hz
1341918   868.02  → 434.43    excluded · different ceilings
4438494   588.48  → 294.01    false drop · all five variants
6216669  1161.53  →   —       excluded · no 700 Hz estimate
6223070   997.74  → 498.08    excluded · different ceilings
```

### 日本語

以前の倍音比較に使った18区間で、上限700 Hzと1,400 Hzの推定が一致したときに限り、半分の周波数から±50セント以内の極小点を探した。回復可能とは、元の不一致がその極小点で注釈の±25セント以内に入ること。該当例がなく、修正効果は評価できない。上限によって推定が異なる2件は700 Hz側で一致しており、別集計とした。

中央の条件を通ったフルート3件に固定周期、個別探索、共通変位3方式を適用した。前後とも低い候補の差が小さい条件（both-better）では、5方式とも同じ1件を誤って下げた。差が半分未満の条件（both-strong）では切り替えなし。チェロでは中央の条件を通った例がなく、方式間の優劣は判断できない。自動補正なし。

### English

Replay the 18 earlier harmonic comparison blocks. Only matching 700 and 1400 Hz estimates trigger a search within 50 cents of half the frequency. A miss is recoverable if the nearest minimum matches the label within 25 cents. None did, so correction efficacy remains unknown. Two correct 700 Hz estimates with disagreeing ceilings are counted separately.

Three flute centers passed selection. Fixed periods, independent searches and all three shared shifts made the same false drop when both neighbors favored the lower candidate (both-better). Requiring less than half the residual (both-strong) made no switches. No cello center passed selection, so the methods cannot be ranked for cello. No automatic correction.

### Español

Se repitieron los 18 bloques del estudio de armónicos. Solo al coincidir las estimaciones de 700 y 1400 Hz se busca un mínimo a ±50 cents de la mitad de la frecuencia. Un fallo es recuperable si el mínimo más cercano queda a ±25 cents de la etiqueta. No hubo casos para evaluar la eficacia. Se cuentan aparte dos aciertos de 700 Hz con estimaciones distintas.

Pasaron tres centros de flauta. Los periodos fijos, la búsqueda independiente y los tres desplazamientos comunes produjeron el mismo descenso erróneo al favorecer ambos lados al candidato grave (both-better). Exigir menos de la mitad del residuo (both-strong) evitó todo cambio. Ningún centro de violonchelo pasó la selección, por lo que no se pueden comparar allí los métodos. Sin corrección automática.

### 简体中文

复用先前谐波比较的18段。仅当700与1400 Hz上限的估计一致时，在半频±50音分内搜索。若最近的极小点能使原本未命中的估计进入标注±25音分，则计为可恢复。没有此类案例，无法评价纠错效果。两个上限结果不同但700 Hz结果正确的2例单独统计。

3个长笛中心通过筛选。当前后窗均支持低候选（both-better）时，固定周期、独立搜索及3种共同偏移均误降同一例。要求残差低于一半（both-strong）时没有切换。大提琴没有通过中央筛选的案例，无法比较方法优劣。无自动校正。

### Python 3.12.14 · Windows x64 · examples/sdk/audio-analysis

```powershell
python onset_period_transfer.py MUSICNET_DIR transfer.json
python onset_octave_bands.py MUSICNET_DIR bands.json
python onset_shared_drift.py MUSICNET_DIR shared.json
$env:OSTF_OCTAVE_BANDS="bands.json"
$env:OSTF_SHARED_DRIFT="shared.json"
$env:OSTF_PERIOD_TRANSFER="transfer.json"
python -m unittest test_onset_period_transfer
```

`onset-period-transfer/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `rows[].processed`, `selected[].neighbors[].frames`, `unprocessed` · `instruments`, `overall`, `recoverable`, `excludedByDisagreement` · `confidence=null` · duplicate block → ValueError · existing output → FileExistsError · exploratory offline example · no SDK export, DAW, edits or audio output.
