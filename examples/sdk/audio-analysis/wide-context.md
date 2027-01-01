# Upper-only estimates / 上限1,400 Hzのみの推定 / Solo límite alto / 仅高上限的估计

[Audio analysis](README.md) · [Odd harmonics / 奇数次倍音 / Armónicos impares / 奇次谐波](odd-bands.md) · [Ceiling groups](ceiling-groups.md) · [Adjacent periods](adjacent-period.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · 36 / 1730 centers · 72 adjacent windows · 2048 frames each
rule                     changed   gained   false drops   matches / 36
1400 Hz baseline              0        0           0            7
center < 0.2                 24        1           7            1
+ either-better               4        0           1            6
+ both-better                 0        0           0            7

Flute 2203 · center start 6216669 · label 587.33 Hz
normalized difference       before                 after
1161.53 Hz                 ███     0.1187          ███████          0.3220
 582.18 Hz                 █████   0.2604          █████████████████ 0.8684
```

### 日本語

上限700 Hzで推定できず、1,400 Hzで推定できた36件に限定。中央の低い候補の整数遅延での正規化差が0.2未満の24件を切り替え対象とした。中央で測った両周期を固定し、同じ注釈音内の直前と直後で補間後の正規化差を比較した。小さいほど波形の繰り返しが近い。

低い候補の差が片側以上で小さい場合（either-better）、4件が切り替わり、バイオリンの正しい推定1件を1オクターブ下げた。両側で求めると（both-better）切り替えは0件。図の582.18 Hzは注釈の±25セント以内だが、前後とも差が大きく選べなかった。探索的な比較に限り、自動補正なし。

### English

Only 36 centers had an estimate at 1400 Hz but none at 700 Hz. For 24, the lower candidate's integer-lag normalized difference was below 0.2. Hold both center periods fixed and compare interpolated normalized differences immediately before and after within the same labeled note. Smaller values indicate closer repetition.

A smaller difference for the lower candidate on at least one side (either-better) switched four estimates and dropped one correct violin estimate by an octave. Requiring both sides (both-better) switched none. The illustrated 582.18 Hz candidate was within 25 cents of the label but had larger differences on both sides. Exploratory only, no automatic correction.

### Español

Solo 36 centros tenían estimación con límite de 1400 Hz y ninguna con 700 Hz. En 24, la diferencia normalizada del candidato grave con retardo entero fue inferior a 0,2. Se fijaron ambos periodos centrales para comparar las diferencias interpoladas antes y después dentro de la misma nota anotada. Una diferencia menor indica mayor semejanza.

Una diferencia menor del grave en al menos un lado (either-better) cambió cuatro estimaciones y bajó una octava un acierto de violín. Exigir ambos lados (both-better) no produjo cambios. El candidato de 582,18 Hz quedó a menos de 25 cents de la etiqueta, pero ambas diferencias fueron mayores. Comparación exploratoria sin corrección automática.

### 简体中文

36个中心仅在1400 Hz上限有估计，700 Hz上限无估计。其中24个低候选的整数延迟归一化差值低于0.2。固定中央两个周期，在同一标注音符的前后相邻窗比较插值后的归一化差值。数值越小，波形重复越接近。

至少一侧低候选差值较小（either-better）时切换4例，其中1个小提琴正确估计被误降八度。要求两侧均满足（both-better）时未切换。图中582.18 Hz候选在标注±25音分内，但两侧差值均较大，未被选中。仅作探索，不自动校正。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_wide_context.py MUSICNET_DIR wide.json
python onset_ceiling_groups.py MUSICNET_DIR groups.json
$env:OSTF_GROWTH_MUSICNET="MUSICNET_DIR"
$env:OSTF_CEILING_GROUPS="groups.json"
$env:OSTF_WIDE_CONTEXT="wide.json"
python -m unittest test_onset_wide_context
```

`onset-wide-context/1` · WAV/CSV SHA-256 · source frames [start,end) · `requested`, `centers`, `selected[].neighbors[].frames`, `unprocessed` · `votes` before center filter · `chooseLow` after filter · `candidate=null` → no switch · `confidence=null` · incomplete context → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
