# Odd harmonic sensitivity / 奇数次倍音の検出限界 / Sensibilidad a armónicos impares / 奇次谐波检测灵敏度

[Audio analysis](README.md) · [Repeated detection / 倍音の再検出 / Detección repetida / 重复检测](odd-repeat.md) · [Detector and recordings](odd-bands.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · periodic Hann · 2048 samples · 4× power threshold
detections / 256 per column · dB relative to harmonic 2 (peak amplitude)
SNR       −20   −30   −40   −50   −60   −70   −80  −100  −120
clean     256   256   256   256   256   256   256   192    63
40 dB     256   256   256   256    97    14     9     7     7
20 dB     256   256    97    14     9     7     7     7     7

no odd harmonic · false detections per 256 checks at each noisy SNR
1.25×   ████████████████████████████  57
2×      ████████████████              31
4×      ████                           7

recorded centers (36)     changed    gained    lost
1.25×                       18          1       3
2×                          14          0       2
4×                          12          0       2
```

### 日本語

第2倍音だけの信号に第1・3・5・7倍音を1種類ずつ加えた。基本周波数はFFTビン位置27、27.25、27.5と582.18 Hzの4通り。各16試行で、同じ位相と雑音を使った追加前の信号も測定した。S/N比は第2倍音と一様乱数雑音の実効値比。各列の256判定は独立した録音数ではない。

4倍条件で全件検出した最も弱い試験レベルは無雑音で−80 dB、S/N比40 dBで−50 dB、20 dBで−30 dB。雑音ありでは256件中7件が追加前から反応し、新規検出は249件。無雑音の−100 dBではビン位置27と27.5で各64件、27.25と582.18 Hzで各32件を検出。試験点間の限界は未測定。実録音の中央窓で条件を1.25倍に緩めると582.18 Hzを回復したが、正しい3件を失った。判定の既定値は変更していない。

### English

Add one order (1, 3, 5 or 7) to harmonic 2. Use fundamental bin positions 27, 27.25, 27.5 and a fourth frequency of 582.18 Hz. Each of 16 trials pairs the same phases and noise with an uninjected control. SNR compares harmonic 2 and uniform noise by RMS. The 256 checks per column are correlated.

At 4×, the weakest tested levels with all detections were −80 dB clean, −50 dB at 40 dB SNR and −30 dB at 20 dB SNR. In each noisy case seven controls already fired, leaving 249 new detections. At −100 dB clean the four frequencies gave 64, 32, 64 and 32 hits respectively. Limits between test points are unknown. Replaying the recorded center rule at 1.25× recovered 582.18 Hz but lost three correct estimates. Defaults unchanged.

### Español

Se añade un orden (1, 3, 5 o 7) al segundo armónico. Se usan posiciones de celda 27, 27,25 y 27,5 y una cuarta frecuencia de 582,18 Hz. Cada uno de los 16 ensayos comparte fases y ruido con el control sin añadir el armónico. La SNR compara valores eficaces del segundo armónico y del ruido uniforme. Las 256 pruebas por columna están correlacionadas.

Con 4×, los niveles más débiles probados con detección completa fueron −80 dB sin ruido, −50 dB con SNR de 40 dB y −30 dB con SNR de 20 dB. En cada caso con ruido ya respondían siete controles, dejando 249 detecciones nuevas. A −100 dB sin ruido hubo 64, 32, 64 y 32 detecciones respectivamente. No se midieron puntos intermedios. En grabaciones, 1,25× recuperó 582,18 Hz pero perdió tres aciertos. Sin cambios predeterminados.

### 简体中文

在第2次谐波上分别加入第1、3、5或7次谐波。基频取FFT频点位置27、27.25、27.5以及582.18 Hz。每组16次试验，与未加入奇次谐波的对照共用相位和噪声。信噪比按第2次谐波和均匀噪声的有效值计算。每列256个判定并非相互独立。

4倍阈值下全部检出的最低测试电平为无噪声−80 dB、信噪比40 dB时−50 dB、20 dB时−30 dB。两种含噪条件下均有7个对照已触发，新增249个检出。无噪声−100 dB时四个频率分别检出64、32、64和32个。未测量测试点之间的极限。录音中央窗采用1.25倍阈值恢复582.18 Hz，但丢失3个正确估计。默认判定未变。

### Windows x64 · Python 3.12.16 · examples/sdk/audio-analysis

```powershell
python onset_odd_limits.py synthetic.json
python onset_odd_bands.py MUSICNET_DIR odd.json
python onset_odd_limits.py limits.json --recordings odd.json
$env:OSTF_ODD_LIMITS="limits.json"
$env:OSTF_ODD_BANDS="odd.json"
python -m unittest test_onset_odd_limits
```

`onset-odd-limits/1` · frames [0,2048) · seed 8130 · `cells[].hits` / `newHits` (control negative) / `falseByRatio` · optional local `onset-odd-bands/1` JSON with SHA-256 recorded in output · `confidence=null` · incompatible report → ValueError · existing output → FileExistsError · offline only · no audio export, edits, DAW or SDK export.
