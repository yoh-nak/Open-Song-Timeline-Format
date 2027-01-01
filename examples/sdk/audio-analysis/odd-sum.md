# Three-window power sums / 3窓の帯域パワー合計 / Suma de potencias en tres ventanas / 三窗频带功率求和

[Audio analysis](README.md) · [Window levels / 窓ごとの音量差 / Niveles por ventana / 分窗电平](odd-normalized.md) · [Repeated detection](odd-repeat.md) · [Band definition](odd-bands.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · periodic Hann · 2048 frames per window
                before    center    after
left band          L₁   +   L₂   +   L₃    → L
target band        M₁   +   M₂   +   M₃    → M
right band         R₁   +   R₂   +   R₃    → R
M > max(ratio × L, ratio × R, 10⁻¹² × total power)

Synthetic per SNR · false orders / weak hits / weak new hits · each out of 256
ratio    center          both           summed          centerAndSum
1.25×    57/228/173      5/190/186      54/250/197      28/227/200
2×       31/186/158      0/115/115      13/235/222      10/183/175
4×        7/97/90        0/9/9           0/105/105       0/52/52

Recorded · 36 centers · 24 eligible · changed / gained / lost
ratio    center          both           summed          centerAndSum
1.25×    18/1/3          12/0/2         19/0/5          15/0/3
2×       14/0/2          10/0/1         16/0/3          13/0/2
4×       12/0/2           6/0/0         13/0/2          11/0/2
```

### 日本語

同じ次数について前後と中央の線形パワーを帯域別に合計した。center は中央だけ、both は3窓すべてで検出、summed は合計で検出、centerAndSum は中央と合計で同じ次数を検出する条件。新規検出は倍音を加える前の対照で反応しなかったもの。

前回と同じ合成信号1024試行。弱い倍音は第2倍音に対してS/N比40 dBで−60 dB、20 dBで−40 dB。両条件で雑音列を共有し、表の件数は同じだった。4倍条件では3窓すべての確認に比べ、合計で弱い倍音の検出が9件から105件に増えた。実録音では582.18 Hzを回復できず、正しい2件を1オクターブ下げた。判定の既定値は変更していない。

### English

Sum linear power separately in each band for the same order. Center uses only the middle window. Both requires detection in all three. Summed tests the sums. CenterAndSum requires the same order in the center and the sums. New hits exclude checks that fired before injection.

The same 1024 trials use weak levels of −60 dB at 40 dB SNR and −40 dB at 20 dB SNR relative to harmonic 2. Noise draws were shared across SNRs and the totals matched. At 4× the sum increased weak hits from 9 to 105 versus requiring all three windows. In recordings it missed 582.18 Hz and dropped two correct estimates by an octave. Defaults unchanged.

### Español

Se suma la potencia lineal por banda para el mismo orden. Center usa la ventana central, both exige detección en las tres, summed usa las sumas y centerAndSum exige el mismo orden en el centro y las sumas. Los aciertos nuevos excluyen detecciones previas a la inyección.

Se repitieron 1024 ensayos con niveles débiles de −60 dB a 40 dB de SNR y −40 dB a 20 dB de SNR respecto al segundo armónico. Se compartieron las secuencias de ruido entre SNR y los totales coincidieron. A 4× la suma elevó las detecciones débiles de 9 a 105 frente a exigir las tres ventanas. En grabaciones no recuperó 582,18 Hz y bajó una octava dos aciertos. Sin cambios predeterminados.

### 简体中文

同一阶次的线性功率按频带分别求和。center 只看中央窗，both 要求三窗均检出，summed 根据功率和判定，centerAndSum 要求中央窗与功率和均检出相同阶次。新增检出排除注入前已触发的情况。

重复之前1024次合成试验。相对第2次谐波，弱信号在信噪比40 dB时为−60 dB，在20 dB时为−40 dB。两种信噪比共用噪声序列，汇总数相同。4倍阈值下，相比要求三窗均检出，求和使弱谐波检出从9例增至105例。录音中未恢复582.18 Hz，且误降2个正确估计一个八度。默认设置未变。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_odd_sum.py synthetic.json
python onset_odd_bands.py MUSICNET_DIR odd.json
python onset_odd_repeat.py repeat.json --recordings odd.json
python onset_odd_sum.py sum.json --recordings odd.json
$env:OSTF_ODD_SUM="sum.json"
$env:OSTF_ODD_REPEAT="repeat.json"
$env:OSTF_ODD_BANDS="odd.json"
python -m unittest test_onset_odd_sum
```

`onset-odd-sum/1` · synthetic frames [0,6144) · seed 8130 · `cells[].stats` by ratio and rule · `falseOrders`, `hits`, `newHits` · optional local `onset-odd-bands/1` SHA-256 · `confidence=null` · shifted windows, differing bins or invalid powers → ValueError · existing output → FileExistsError · offline only · no SDK export, DAW, edits or audio output.
