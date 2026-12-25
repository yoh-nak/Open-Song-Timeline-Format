# Local periods / 周期の再探索 / Periodos locales / 周期重搜

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/period-drift.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/period-drift.md) [![Español](../../../../../images/nav/lang-es.svg)](period-drift.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/period-drift.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/period-drift.md)


[Audio analysis](README.md) · [Shared shifts / 共通の音高変位 / Desplazamiento común / 共同音高偏移](shared-drift.md) · [Adjacent periods](adjacent-period.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · drift from center in cents · original / lower
take    center frame       before 2048       after 2048
2203      3585245          +19.32 / −13.69    −17.23 / −15.21
2659       222686           +4.07 /  +3.60    +19.31 / +19.27
2659       760798          −24.12 / −13.74     +1.94 /  +1.09
2659      1935837           −3.80 /  −3.75     +1.80 /  +1.42
2659      2834910           −5.22 /  −2.96     −7.18 /  −6.13
2659      3382494           −8.76 /  −5.80     +2.60 /  +2.72

2203 · after · lower residual / original residual
fixed     ███████████████████████ 1.1729
local     ██████                  0.3084

rule                   changes   gained   lost   matches / 1087
1400 Hz baseline             0        0      0       428
fixed both-better            4        1      2       427
local both-better            5        1      3       426
local both-strong            3        0      2       426
local both-harmonic          2        0      1       427
```

### 日本語

前回と同じ6件について、中央の2候補それぞれから±50セント以内で最も近い正規化差の極小点を、前後の窓ごとに探す。探索範囲は80～700 Hz。片方でも見つからない窓では切り替えを支持しない。前後12窓すべてで両候補が見つかった。変位は推定値で、ビブラートの判定ではない。

前後とも低い候補の差が小さい場合（both-better）、フルート2203の後ろの窓で比が1を下回り、正しい音高を新たに1オクターブ下げた。バイオリン2659の760798フレームでは修正を維持した。採点は中央の候補と注釈の差が±25セント以内。自動補正なし。

### English

On the same six cases, find the nearest local minimum of normalized difference within 50 cents of each center candidate in each neighboring window, limited to 80–700 Hz. A missing candidate casts no vote for switching. Both were found in all 12 windows. Estimated shifts do not establish vibrato.

Requiring a lower residual on both sides (both-better) caused one extra false octave drop on flute 2203 when the trailing ratio fell below one. The violin correction at frame 760798 remained. Matches use the center candidate within 25 cents of the label. No automatic correction.

### Español

En los mismos seis casos se busca en cada ventana vecina el mínimo local de diferencia normalizada más cercano a cada candidato central dentro de ±50 cents y 80–700 Hz. Si falta un candidato la ventana no apoya el cambio. Ambos aparecieron en las 12 ventanas. El desplazamiento estimado no demuestra vibrato.

Al exigir menor diferencia en ambos lados (both-better), la razón posterior de la flauta 2203 cayó por debajo de uno y se perdió un acierto al bajar una octava. Se mantuvo la corrección del violín en el fotograma 760798. Aciertos a ±25 cents de la etiqueta central. Sin corrección automática.

### 简体中文

在相同6例中，对中央两个候选分别在前后窗寻找±50音分内最近的归一化差值局部极小点，范围为80～700 Hz。缺少任一候选时该窗不支持切换。12窗均找到两个候选。估计偏移不能证明存在颤音。

要求前后两侧低候选差值均较小（both-better）时，长笛2203后窗比值降至1以下，额外误降一个八度。小提琴2659第760798帧的修正得以保留。中央候选与标注相差±25音分内算命中。无自动校正。

### Python 3.12.14 · Windows x64 · examples/sdk/audio-analysis

```powershell
python onset_period_drift.py MUSICNET_DIR drift.json
python onset_adjacent_period.py MUSICNET_DIR adjacent.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_ADJACENT="adjacent.json"
$env:OSTF_PERIOD_DRIFT="drift.json"
python -m unittest test_onset_period_drift
```

`onset-period-drift/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `centers`, `selected[].neighbors[].frames`, `unprocessed` · `driftCents` = 1200 × log₂(local Hz / center Hz) · `confidence=null` · incomplete context → ValueError · existing output → FileExistsError · exploratory offline example · no SDK export, DAW, edits or audio output.
