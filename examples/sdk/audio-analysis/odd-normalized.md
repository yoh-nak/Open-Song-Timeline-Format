# Window power normalization / 窓ごとのパワー正規化 / Normalización por ventana / 分窗功率归一化

[Audio analysis](README.md) · [Weight limits / 重みの上限 / Límites de peso / 权重上限](odd-capped.md) · [Linear sums](odd-sum.md) · [Band definition](odd-bands.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · periodic Hann · 2048 frames/window
gain (dB)       before   center   after
flat               0        0       0
rise             −24      −12       0
accent           −24        0     −24

4× power threshold · false orders / weak hits / weak new hits · each out of 256
profile    noise      reference SNR      summed       normalized
flat       scaled        40,20           0/105/105    0/105/105
rise       scaled        40,20           1/91/90      0/105/105
accent     scaled        40,20           7/98/91      0/105/105
rise       fixed         40              0/13/13      4/4/0
rise       fixed         20              0/13/13      3/3/0
accent     fixed         40              0/13/13      1/1/0
accent     fixed         20              0/13/13      1/1/0

Recorded · 36 centers · 24 eligible · changed / gained / lost
ratio         summed         normalized
1.25×         19/0/5         19/0/5
2×            16/0/3         14/0/2
4×            13/0/2         12/0/2
```

### 日本語

各窓の帯域パワーをその窓の総パワー（直流とナイキスト成分を除く）で割ってから3窓を合計する。無音の窓の寄与は0。音声自体の音量は変えない。前回と同じ1024試行を5条件で比較した。第2倍音に対する弱い倍音のレベルは基準S/N比40 dBで−60 dB、20 dBで−40 dB。新規検出は倍音を加える前に反応しなかったもの。

音と雑音を同じ比率で変えた場合（scaled）は検出数を維持した。雑音だけ一定（fixed）の場合、音の小さい窓はS/N比も低く、4倍条件で正規化後の弱い倍音の検出はすべて追加前にも反応した。録音の2倍条件では誤った引き下げが3件から2件に減ったが、582.18 Hzは回復できなかった。歌声や実際のフェードでの検証は未実施。既定値は変更していない。

### English

Divide each band by its window's total power excluding DC and Nyquist, then sum across windows. Silent windows contribute zero. Audio levels are untouched. Repeat the same 1024 trials under five conditions. Weak levels relative to harmonic 2 are −60 and −40 dB at reference SNRs of 40 and 20 dB respectively. New hits exclude detections before injection.

Counts were preserved when signal and noise scaled together. With fixed noise, quiet windows had lower SNR. At 4× all normalized weak hits also triggered before injection. In recordings at 2×, false drops fell from three to two without recovering 582.18 Hz. No singing or real fade tests. Defaults unchanged.

### Español

Se divide cada banda por la potencia total de su ventana sin continua ni Nyquist y se suman las tres ventanas. Las silenciosas aportan cero. No se modifica el audio. Se repiten 1024 ensayos en cinco condiciones. Los niveles débiles respecto al segundo armónico son −60 y −40 dB para SNR de referencia de 40 y 20 dB respectivamente. Los aciertos nuevos excluyen detecciones previas a la inyección.

Los recuentos se mantuvieron al variar juntos señal y ruido. Con ruido fijo, las ventanas débiles tuvieron menor SNR. A 4×, todas las detecciones débiles normalizadas ya aparecían sin inyección. En grabaciones a 2× los descensos erróneos bajaron de tres a dos sin recuperar 582,18 Hz. Sin pruebas de canto ni fundidos reales. Sin cambios predeterminados.

### 简体中文

各频带功率除以本窗总功率（不含直流与奈奎斯特分量）后对三窗求和。静音窗贡献为零，不改变音频电平。在五种条件下重复相同的1024次试验。参考信噪比为40和20 dB时，弱谐波相对第2次谐波分别为−60和−40 dB。新增检出排除注入前已触发的情况。

信号与噪声一起缩放时检出数保持不变。噪声固定时，弱音窗的信噪比更低。4倍阈值下归一化后的弱谐波检出在注入前均已触发。录音中2倍阈值下误降从3例减至2例，但未恢复582.18 Hz。未验证歌声或实际淡入淡出。默认设置未变。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_odd_normalized.py synthetic.json
python onset_odd_sum.py sum.json
python onset_odd_bands.py MUSICNET_DIR odd.json
python onset_odd_normalized.py levels.json --recordings odd.json
$env:OSTF_ODD_NORMALIZED="levels.json"
$env:OSTF_ODD_SUM="sum.json"
$env:OSTF_ODD_BANDS="odd.json"
python -m unittest test_onset_odd_normalized
```

`onset-odd-normalized/1` · synthetic frames [0,6144) · seed 8130 · `groups[].gainDb`, `fixedNoise`, `cells[].snrDb` at 0 dB gain · optional local `onset-odd-bands/1` SHA-256 · `confidence=null` · invalid band power → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
