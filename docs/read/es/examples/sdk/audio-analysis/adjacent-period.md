# Adjacent periods / 前後の周期比較 / Periodos vecinos / 相邻周期比较

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/adjacent-period.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/adjacent-period.md) [![Español](../../../../../images/nav/lang-es.svg)](adjacent-period.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/adjacent-period.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/adjacent-period.md)


[Audio analysis](README.md) · [Local periods / 周期の再探索 / Periodos locales / 周期重搜](period-drift.md) · [Double period](double-period.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono       [before 2048][center 2048][after 2048]
                       ↑             │             ↑
                       └── fixed center periods ───┘

take   center start   lower / original residual    both-better   center change
                       before       after
2203      3585245      0.0807       1.1729          no           lost
2659       222686      0.4940       2.4470          no           lost
2659       760798      0.9491       0.1601          yes          gained
2659      1935837      0.4840       0.7162          yes          lost
2659      2834910      0.1490       0.1862          yes          other → other
2659      3382494      0.2961       0.3483          yes          lost

rule                       changed    gained    lost    matches / 1087
1400 Hz baseline                  0         0       0      428
center or any either rule         6         1       4      425
both-better                       4         1       2      427
both-strong or both-harmonic      2         0       1      427
```

### 日本語

同じ24区間のうち、中央の倍音条件を満たした6件で、両候補の周期を固定して同じ注釈音内の直前・直後で比較した。表は低い候補と元の候補の正規化差の比。低い候補の差が元より小さい場合を better、半分未満を strong、さらに奇数次パワーが偶数次の1％を超える場合を harmonic とした。either は片方以上、both は両方で条件を満たす場合に限り切り替える。

注釈の±25セント以内を一致とする。both-better ではバイオリンの294.86 Hzへの修正を維持し、誤った引き下げを4件から2件に減らした。厳しい条件ではこの修正も失う。どの条件でも元の428件を上回らず、自動補正には採用していない。

### English

For the six centers passing the harmonic check on the same 24 blocks, hold both periods fixed in the preceding and following windows of the same labeled note. The table divides the lower candidate's normalized difference by the original's. Require a smaller difference (better), less than half (strong), or strong plus odd power above 1% of even power (harmonic). Require at least one side (either) or both.

Matches fall within 25 cents of labels. Both-better retained the 294.86 Hz violin correction and reduced false drops from four to two. Stricter bilateral checks lost that correction. No rule beat the original 428 matches. No automatic correction.

### Español

En los seis centros que superaron la prueba armónica de los mismos 24 bloques, se fijaron ambos periodos en las ventanas anterior y posterior de la misma nota anotada. Se divide la diferencia normalizada del candidato grave por la original. Se exige una diferencia menor (better), inferior a la mitad (strong) o además potencia impar superior al 1 % de la par (harmonic), en al menos un lado (either) o en ambos (both).

Aciertos dentro de ±25 cents. Both-better conservó la corrección del violín a 294,86 Hz y redujo los descensos falsos de cuatro a dos. Las pruebas bilaterales más estrictas perdieron esa corrección. Ninguna superó los 428 aciertos originales. Sin corrección automática.

### 简体中文

在相同24段中，对通过中央谐波检查的6例固定两个周期，在同一标注音符的前后相邻窗比较。表中为低候选与原候选的归一化差值之比。低候选差值较小为 better，低于一半为 strong，另要求奇次功率超过偶次功率的1%为 harmonic。either 要求至少一侧满足，both 要求两侧均满足。

标注±25音分内算命中。both-better 保留小提琴294.86 Hz的修正，误降从4例减少到2例。更严格的双侧条件也失去了该修正。均未超过原有428个命中，不自动校正。

### Python 3.12.14 · Windows x64 · examples/sdk/audio-analysis

```powershell
python onset_adjacent_period.py MUSICNET_DIR adjacent.json
python onset_double_period.py MUSICNET_DIR double.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_DOUBLE_PERIOD="double.json"
$env:OSTF_ADJACENT="adjacent.json"
python -m unittest test_onset_adjacent_period
```

`onset-adjacent-period/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `centers`, `selected[].neighbors[].frames`, `unprocessed` · `confidence=null` · incomplete context → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
