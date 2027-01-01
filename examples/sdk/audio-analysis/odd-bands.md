# Odd harmonics / 奇数次倍音と周辺帯域 / Armónicos impares / 奇次谐波与邻近频带

[Audio analysis](README.md) · [Detection limits / 検出限界 / Límites de detección / 检测限度](odd-limits.md) · [Upper-only estimates](wide-context.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · periodic Hann · 2048 frames · 21.53 Hz/bin
relative bin   −5 −4 −3   −2   −1  0 +1   +2   +3 +4 +5
                left     gap     main    gap    right

Flute 2203 · center frame 6216669 · 582.18 Hz candidate
power ratio = main / max(left, right)        required > 4
order                before     center     after
1                     0.056      0.001     0.050
3                     0.013      0.156     0.092
5                     0.072      1.339     0.383
7                     0.762      0.089     0.724

rule                    changed   gained   lost    matches / 36
1400 Hz baseline              0        0      0         7
relaxed                      24        1      7         1
centerOne / repeatOne        12        0      2         5
centerTwo / repeatTwo         0        0      0         7
```

### 日本語

上限1,400 Hzのみで推定できた36件を対象に、低い候補の第1・3・5・7倍音を前後と中央の計108窓で測った。各3ビンのパワーを合計し、中央帯域が左右それぞれの4倍を超え、かつ窓の総パワーの10⁻¹²倍を超えた場合を検出とした。総パワーは直流とナイキスト成分を除く。

中央の正規化差が0.2未満の24件で判定。centerOne は中央で1種類以上、repeatOne はそのうち少なくとも1種類が前後どちらかでも検出された場合に切り替える。Two は2種類以上を要求する。一致は注釈の±25セント以内。1種類ではバイオリン2件を誤って下げ、2種類では切り替えなし。図のフルートはどの帯域も条件に届かず、修正できなかった。自動補正なし。

### English

For the 36 upper-only estimates, measure orders 1, 3, 5 and 7 of the lower candidate in 108 windows before, at and after the center. Sum three bins per band. Detection requires main power above four times each side and above 10⁻¹² of total power excluding DC and Nyquist.

Only 24 centers with normalized difference below 0.2 can switch. CenterOne requires at least one order at the center. RepeatOne requires at least one of those orders in either neighbor too. Two requires at least two distinct orders. Matches are within 25 cents of labels. One order caused two false violin drops. Two produced no switches. No band passed for the pictured flute candidate. No automatic correction.

### Español

En los 36 casos con solo el límite alto se midieron los órdenes 1, 3, 5 y 7 del candidato grave en 108 ventanas anteriores, centrales y posteriores. Se suman tres celdas por banda. La potencia central debe superar cuatro veces cada lateral y 10⁻¹² de la potencia total sin continua ni Nyquist.

Solo se consideran los 24 centros con diferencia normalizada inferior a 0,2. CenterOne exige al menos un orden central y RepeatOne al menos uno también en una ventana vecina. Two exige dos órdenes distintos como mínimo. Aciertos dentro de ±25 cents. Con un orden se perdieron dos aciertos de violín y con dos no hubo cambios. Ninguna banda superó el umbral en el ejemplo de flauta. Sin corrección automática.

### 简体中文

对仅高上限有估计的36例，在前、中、后共108窗测量低候选的第1、3、5、7次谐波。每个频带合计3个频点的功率。中央频带功率须超过左右两侧各自的4倍，并超过去除直流与奈奎斯特分量后总功率的10⁻¹²倍。

仅中央归一化差值小于0.2的24例允许切换。centerOne 要求中央至少检出一个阶次，repeatOne 要求其中至少一个阶次也在前窗或后窗出现。Two 要求至少两个不同阶次。标注±25音分内算命中。要求一个阶次时误降2个小提琴音高，要求两个时未切换。图中长笛各频带均未达标。无自动校正。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_odd_bands.py MUSICNET_DIR odd.json
python onset_wide_context.py MUSICNET_DIR wide.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_ODD_BANDS="odd.json"
$env:OSTF_WIDE_CONTEXT="wide.json"
python -m unittest test_onset_odd_bands
```

`onset-odd-bands/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `centers`, `selected[].oddWindows[].frames`, `unprocessed` · `bands[].bin` = round(order × Hz × 2048 / 44100) · linear mean square · `confidence=null` · incomplete context → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
