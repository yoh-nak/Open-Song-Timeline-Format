# Mono fold-down / モノラル化による減衰 / Suma mono / 单声道混合

[Mid/Side](ms-noise.md) · [Mono retention / モノラル残存率 / Potencia retenida / 单声道保留比例](ms-gain.md) · [Source](onset_ms_delay.py) · [Tests](test_onset_ms_delay.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz · 2048 frames · upper probe bins 24 / 64 / 104 / 144
Right delay     Local power retained after (L+R)/2, %
frames          516.80 Hz   1378.13 Hz   2239.45 Hz   3100.78 Hz
  0               100.00       100.00       100.00       100.00
  1                99.86        99.04        97.48        95.20
  8                91.57        50.00         8.43         3.81
 16                69.13         0.00        69.13        85.36
 32                14.64       100.00        14.64        50.00
 64                50.00       100.00        50.00         0.00
-16                69.13         0.00        69.13        85.36
```

### 日本語
ミキサーでモノラル化したときに弱まる帯域を調べます。左右の平均パワーを基準に、同じ局所帯域で残るパワーの割合を返します。両側無音は未定義、打ち消しは0です。表は各帯域の上側に試験音を置いた結果です。正負の遅延で同じ比率になり、遅れの方向は特定できません。実DAW未検証です。

### English
Check which local bands weaken in a mono mix relative to mean channel power. Silence gives an undefined fraction, cancellation gives zero. The table uses the upper probe in each band. Opposite delays can give identical ratios, so direction is ambiguous. No DAW tests.

### Español
Compruebe qué bandas pierden potencia en mono respecto al promedio de ambos canales. En silencio la fracción queda indefinida y con cancelación vale cero. La tabla usa la sonda superior de cada banda. Retardos opuestos pueden dar la misma proporción y no se distingue la dirección. Sin pruebas en DAW.

### 中文
以左右平均功率为基准，检查混合为单声道后各局部频带保留的功率比例。静音时比例未定义，抵消时为零。表中使用各频带的上侧测试音。正负延迟可产生相同比例，无法据此确定方向。未测试实际宿主。

```python
from onset_ms_delay import fold_down, probe

bins, rows = probe(16, 4)
result = fold_down(rows[-1])
assert result["frames"] == [13096, 15144]
assert result["bands"][1]["retained"] < 1e-12
```

Python reference · Windows x64 Python 3.12.16 · no SDK export.
`fold_down(row, method="single") -> dict` · one [MS row](ms-noise.md) · single / trailing / ema · source frames, availableAtFrame, historyWindows, method, bands (orders 1,3,5,7).
Linear local power · monoPower = M/2 · channelMeanPower = (M+S)/2 · retained = M/(M+S) or None at zero total, with M and S denoting powers. Unsupported basis, method or invalid power → ValueError.
`probe(delay, offset)` · integer delay in frames · ±4 bins · periodic equal-level tones at bins 20 × order + offset · 127-frame blocks · 3 windows · expected retained = cos²(π × bin × delay / 2048). No delay inference or correction.

```sh
python onset_ms_delay.py
python -m unittest test_onset_ms_delay
```
