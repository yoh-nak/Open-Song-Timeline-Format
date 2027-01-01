# Window weight limits / 窓の重みの上限 / Límites de peso por ventana / 分窗权重上限

[Audio analysis](README.md) · [Local noise / 局所雑音の推定 / Ruido local / 局部噪声](local-noise.md) · [Gain profiles](odd-normalized.md) · [Band definition](odd-bands.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · periodic Hann · 2048 frames/window
P = window power · Pmax = max(Pbefore, Pcenter, Pafter)
weighted band = band power / max(P, Pmax × 10^(−cap_dB/10))

4× threshold · false orders / new weak hits per 256 · reference SNR (dB)
profile  noise    SNR     raw    6 dB    12 dB    18 dB    uncapped
flat     scaled   40,20   0/105  0/105   0/105    0/105    0/105
rise     scaled   40,20   1/90   0/89    0/93     0/95     0/105
accent   scaled   40,20   7/91   7/90    6/95     0/105    0/105
rise     fixed    40      0/13   0/0     0/0      1/2      4/0
rise     fixed    20      0/13   0/0     0/0      3/0      3/0
accent   fixed    40,20   0/13   0/1     0/1      1/0      1/0

Recorded · 36 centers · 24 eligible · changed / gained / lost
ratio      raw       6 dB      12 dB     18 dB     uncapped
1.25×      19/0/5    19/0/5    19/0/5    19/0/5    19/0/5
2×         16/0/3    15/0/3    14/0/2    14/0/2    14/0/2
4×         13/0/2    12/0/2    12/0/2    12/0/2    12/0/2
```

### 日本語

最大パワーの窓に対する他の窓の重みを制限し、帯域ごとに3窓を合計した。無音の窓は寄与しない。0 dBでは単純合計と同じ判定になる。音声の音量は変えない。

同じ1024試行を5条件で比較。rise は−24、−12、0 dB、accent は−24、0、−24 dB。新規検出は倍音追加前の対照で反応しなかったもの。雑音も連動するアクセントでは18 dBで誤検出が7件から0件に減った。一方、雑音一定のアクセントでは新規検出が単純合計の13件から0件に減った。録音の582.18 Hzはどの上限でも回復できなかった。既定値は変更していない。

### English

Limit each window's weight relative to the loudest, then sum each band across three windows. Silence contributes zero. A 0 dB cap gives the same decision as the raw sum. Audio gain is untouched.

Repeat the same 1024 trials under five conditions. Rise uses −24, −12, 0 dB and accent uses −24, 0, −24 dB. New hits exclude checks triggered before injection. At 18 dB, false orders fell from seven to zero for the accent with scaled noise. With fixed noise the same accent lost all 13 new hits seen with raw sums. No cap recovered the recorded 582.18 Hz candidate. Defaults unchanged.

### Español

Se limita el peso de cada ventana respecto a la más fuerte y se suman las tres por banda. El silencio aporta cero. Con 0 dB se obtiene la decisión de la suma directa. No se modifica el audio.

Se repiten 1024 ensayos en cinco condiciones. Rise usa −24, −12, 0 dB y accent usa −24, 0, −24 dB. Los aciertos nuevos excluyen detecciones previas a la inyección. Con 18 dB y acento, los falsos positivos bajaron de siete a cero al escalar el ruido. Con ruido fijo se perdieron los 13 aciertos nuevos de la suma directa. Ningún límite recuperó 582,18 Hz en la grabación. Sin cambios predeterminados.

### 简体中文

相对最大功率窗限制各窗权重，再按频带对三窗求和。静音窗贡献为零。0 dB上限的判定与直接求和相同，不改变音频增益。

在五种条件下重复相同的1024次试验。rise 使用−24、−12、0 dB，accent 使用−24、0、−24 dB。新增检出排除注入前已触发的情况。18 dB上限下，重音试验在同步缩放噪声时误报从7降至0，在固定噪声时则丢失直接求和的全部13个新增检出。所有上限均未恢复录音中的582.18 Hz。默认设置未变。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_odd_capped.py synthetic.json
python onset_odd_normalized.py normalized.json
python onset_odd_bands.py MUSICNET_DIR odd.json
python onset_odd_capped.py capped.json --recordings odd.json
$env:OSTF_ODD_CAPPED="capped.json"
$env:OSTF_ODD_NORMALIZED="normalized.json"
$env:OSTF_ODD_BANDS="odd.json"
python -m unittest test_onset_odd_capped
```

`onset-odd-capped/1` · synthetic frames [0,6144) · seed 8130 · `capsDb`, `groups[].cells[].stats` · optional local `onset-odd-bands/1` SHA-256 · `confidence=null` · invalid power or negative cap → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
