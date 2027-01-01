# Repeated odd harmonics / 奇数次倍音の再検出 / Detección repetida de armónicos impares / 奇次谐波重复检测

[Audio analysis](README.md) · [Power sums / 帯域パワー合計 / Suma de potencias / 频带功率求和](odd-sum.md) · [Single window](odd-limits.md) · [Detector and recordings](odd-bands.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · 3 × 2048 frames · same harmonic order
            before     center     after
center         ·          ✓         ·
either         ✓          ✓         ·     or     ·  ✓  ✓
both           ✓          ✓         ✓

Synthetic · per SNR · center / either / both
power ratio    false orders / 256    weak hits / 256    weak new hits / 256
1.25×             57 / 31 / 5         228 / 226 / 190      173 / 197 / 186
2×                31 /  5 / 0         186 / 177 / 115      158 / 174 / 115
4×                 7 /  0 / 0          97 /  60 /   9       90 /  60 /   9

Recorded · 36 centers · 24 eligible · changed / gained / lost
power ratio       center        either        both
1.25×             18 / 1 / 3    15 / 0 / 3    12 / 0 / 2
2×                14 / 0 / 2    13 / 0 / 2    10 / 0 / 1
4×                12 / 0 / 2    12 / 0 / 2     6 / 0 / 0
```

### 日本語

前回の中央窓を保ち、正弦波の位相を前後へ連続させ、窓ごとに別の乱数列で一様雑音を加えた。表の✓は同じ次数の検出が必要な窓。第2倍音に対する追加成分はS/N比40 dBで−50、−60 dB、20 dBで−30、−40 dB。弱い方の検出数と、追加前には反応しなかった新規検出数を示す。強い方は全条件で256件すべてを検出した。

各S/N比で4周波数×16試行×4次数を判定。両S/N比で同じ乱数列を拡大縮小しており、表の集計値は同じだった。実録音の582.18 Hz候補は1.25倍で中央の第5倍音のみ検出。前後確認では回復できなかった。4倍で両側を求めても6件の切り替えはすべて注釈の±25セント外。既定値は変更していない。

### English

Keep the original center window, extend sinusoidal phases continuously and draw uniform noise from separate streams per window. Checks require the same order. Added levels relative to harmonic 2 are −50 and −60 dB at 40 dB SNR, −30 and −40 dB at 20 dB SNR. Weak hits use the lower level. New hits exclude positive controls before injection. The stronger level yielded 256 hits throughout.

Each SNR covers four frequencies, 16 trials and four orders. Rescaled noise draws are shared across SNRs and both yielded the same totals. In recordings, the 582.18 Hz candidate passed only at order 5 in the center at 1.25×. Neighbor confirmation rejected it. At 4× with both sides, all six switches still missed the labels by more than 25 cents. Defaults unchanged.

### Español

Se conservó la ventana central, con fases continuas y ruido uniforme independiente por ventana. Se exige el mismo orden. Los niveles añadidos respecto al segundo armónico fueron −50 y −60 dB con SNR de 40 dB, y −30 y −40 dB con SNR de 20 dB. La tabla muestra el nivel débil. Las detecciones nuevas excluyen las ya presentes sin inyección. El nivel fuerte dio 256 detecciones en todos los casos.

Cada SNR incluye cuatro frecuencias, 16 ensayos y cuatro órdenes. Se reutilizó el ruido a distinta escala entre SNR y los totales coincidieron. En grabaciones, solo el quinto armónico central a 1,25× apoyó 582,18 Hz. Los vecinos no lo confirmaron. A 4× con ambos lados, los seis cambios siguieron fuera de ±25 cents. Sin cambios en la configuración predeterminada.

### 简体中文

保留原中央窗，前后正弦波相位连续，各窗使用独立均匀噪声。勾选的窗口须检出相同阶次。相对第2次谐波的注入电平在信噪比40 dB时为−50、−60 dB，在20 dB时为−30、−40 dB。表中列出较弱电平的检出数，新增检出排除注入前已触发的情况。较强电平在所有条件下均检出256例。

每个信噪比包含4个频率、16次试验和4个阶次。不同信噪比共用缩放后的噪声序列，汇总数相同。录音中582.18 Hz候选仅在1.25倍阈值下中央窗的第5次谐波达标，邻窗未确认。在4倍且要求两侧确认时，6次切换仍全部超出标注±25音分。默认设置未变。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_odd_repeat.py synthetic.json
python onset_odd_limits.py limits.json
python onset_odd_bands.py MUSICNET_DIR odd.json
python onset_odd_repeat.py repeat.json --recordings odd.json
$env:OSTF_ODD_REPEAT="repeat.json"
$env:OSTF_ODD_LIMITS="limits.json"
$env:OSTF_ODD_BANDS="odd.json"
python -m unittest test_onset_odd_repeat
```

`onset-odd-repeat/1` · synthetic frames [0,6144) · seed 8130 · `falseOrders` per order · `falseTriplets` any order per three windows · `hits` / `newHits` in `levelsDb` order · optional local `onset-odd-bands/1` JSON identified by SHA-256 · `confidence=null` · shifted windows → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
