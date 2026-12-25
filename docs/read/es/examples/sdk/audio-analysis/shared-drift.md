# Shared pitch shifts / 共通の音高変位 / Desplazamiento común / 共同音高偏移

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/shared-drift.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/shared-drift.md) [![Español](../../../../../images/nav/lang-es.svg)](shared-drift.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/shared-drift.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/shared-drift.md)


[Audio analysis](README.md) · [Instrument comparison / 楽器別の周期比較 / Por instrumento / 分乐器比较](period-transfer.md) · [Local periods](period-drift.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · 2048 frames/window · six selected centers
                         shared midpoint (cents)     lower / original residual
take   center frame       before     after             before     after
2203     3585245           +2.81    −16.22             0.0880     0.3139
2659      222686           +3.83    +19.29             0.4730     1.0457
2659      760798          −18.93     +1.52             0.9219     0.1596
2659     1935837           −3.78     +1.61             0.3799     0.6731
2659     2834910           −4.09     −6.66             0.1454     0.1377
2659     3382494           −7.28     +2.66             0.2831     0.2851

both-better                 changed    gained    lost    matches / 1087
1400 Hz baseline                  0         0       0       428
fixed                             4         1       2       427
independent                       5         1       3       426
shared midpoint                   5         1       3       426
shared original                   5         1       3       426
shared lower                      5         1       3       426
```

### 日本語

前後の各窓で、元の候補の変位、低い候補の変位、両者の平均の3通りを比較した。変位は中央から±50セントの範囲で測る。中央の2候補を同じセント数だけ動かし、実測した周波数比を保つ。極小点が欠ける場合や移動後に80～700 Hzを外れる場合、その窓は切り替えを支持しない。

前後とも表の比が1未満なら低い候補を選ぶ。注釈から±25セント以内を一致とする。3方式すべてで、個別探索と同じくバイオリンの1件を修正したが、フルート1件とバイオリン2件を誤って下げた。同じ6件での探索的な比較に限り、自動補正には使わない。

### English

In each neighbor, use the original candidate's displacement, the lower candidate's displacement or their mean in cents. Search within 50 cents of each center estimate. Moving both by the same number of cents preserves their measured frequency ratio. Missing minima or shifted frequencies outside 80–700 Hz give no vote for switching.

Both ratios must be below one to select the lower candidate. Matches are within 25 cents of labels. All three methods reproduced the independent decisions, correcting one violin estimate but dropping one correct flute and two correct violin estimates. Exploratory on the same six cases. No automatic correction.

### Español

En cada ventana vecina se aplica a ambos candidatos el desplazamiento del original, el del grave o la media en cents. Se busca dentro de ±50 cents del centro y se conserva la razón de frecuencias medida. Si falta un mínimo o se sale de 80–700 Hz, la ventana no apoya el cambio.

Se elige el grave si ambas razones son inferiores a uno. Aciertos dentro de ±25 cents de la etiqueta. Las tres variantes coincidieron con la búsqueda independiente, corrigieron un caso de violín y perdieron un acierto de flauta y dos de violín. Comparación exploratoria en los mismos seis casos. Sin corrección automática.

### 简体中文

在每个相邻窗口中，分别用原候选、低候选的偏移或两者的音分平均值同时移动两个候选。搜索范围为中央估计的±50音分，保持实测频率比。若缺少极小点或移动后超出80～700 Hz，该窗不支持切换。

前后两个比值均小于1时选择低候选。与标注相差±25音分内算命中。三种方式与独立搜索结果一致，修正1例小提琴，但误降1例长笛和2例小提琴。仅对相同6例进行探索，不自动校正。

### Python 3.12.14 · Windows x64 · examples/sdk/audio-analysis

```powershell
python onset_shared_drift.py MUSICNET_DIR shared.json
python onset_period_drift.py MUSICNET_DIR local.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_PERIOD_DRIFT="local.json"
$env:OSTF_SHARED_DRIFT="shared.json"
python -m unittest test_onset_shared_drift
```

`onset-shared-drift/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `centers`, `selected[].sharedNeighbors[].midpoint.frames`, `unprocessed` · shifted Hz = center Hz × 2^(shiftCents / 1200) · `fixedModes`, `modes` (independent), `sharedModes` · `confidence=null` · incomplete context → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
