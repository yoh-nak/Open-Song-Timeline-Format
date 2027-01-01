# Stereo noise / ステレオ雑音推定 / Ruido estéreo / 立体声噪声估计

[Blocks](noise-blocks.md) · [Estimator](causal-noise.md) · [Mid/Side noise / Mid/Side雑音推定 / Ruido Mid/Side / Mid/Side噪声估计](ms-noise.md) · [Source](onset_causal_noise.py) · [Tests](test_onset_stereo_noise.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz · 2048 frames/window · source [start,end)
           9000                                  17192    17329
L x          |  1      |  2      |  3      |  4      | 137 |
R x / 10     |  1      |  2      |  3      |  4      | 137 |
             independent L/R power histories          reset → [17192,17329)
```

### 日本語
ミキサーで片側の雑音を調べるため、左右を混ぜずに同じ候補周波数で解析します。逆相でも打ち消さず、右の振幅を左の1/10にすると推定パワーは20 dB低下しました。片側が失敗したら両側を同じ位置から再送します。停止・シーク時は reset で共通の未解析範囲を取得し両側の履歴を消去します。実DAW、実時間性能、雑音除去は未検証です。

### English
Inspect each mixer channel at the same candidate frequency without summing. Opposite polarity did not cancel. Scaling right amplitude by 0.1 lowered its estimated power by 20 dB. Retry both channels at the same position after either fails. At stop or seek, reset returns the shared pending range and clears both histories. DAW use, real-time performance and denoising remain untested.

### Español
Analice ambos canales por separado a la misma frecuencia candidata. No hubo cancelación con polaridad opuesta. Con una amplitud derecha diez veces menor, la potencia estimada bajó 20 dB. Si falla un canal, reenvíe ambos desde la misma posición. Al parar o saltar, reset devuelve el intervalo pendiente común y borra ambos historiales. Sin pruebas en DAW, en tiempo real ni de reducción de ruido.

### 中文
用相同候选频率分别分析左右声道。反相时没有抵消，右声道振幅降至左侧的十分之一时估计功率低20 dB。任一声道失败时，从原位置重新提交两个声道。停止或跳转时用 reset 获取共同的未分析范围并清空两侧历史。未验证实际宿主、实时性能或降噪效果。

```python
from onset_causal_noise import StereoBlockTracker

t = StereoBlockTracker(500)
assert t.process([0.] * 64, [0.] * 64, 9000) == []
x = [0.] * 2121
x[960] = 1.
row, = t.process(x, [0.] * len(x), 9064)
assert row["frames"] == [9000, 11048]
assert min(row["power"]["L"]["single"]) > 0
assert row["power"]["R"]["single"] == (0.,) * 4
assert t.reset() == [11048, 11185]
```

Python reference only · Windows x64 Python 3.12.16 · allocates memory · no SDK export.
`StereoBlockTracker(hz)` 330–700 Hz · `process(left, right, start) -> list[dict]` · two equal-length planar finite float blocks · contiguous nonnegative integer source frames.
0…n rows · frames [start,end) · availableAtFrame = end (source clock) · historyWindows 1–3 · power[L/R][single/trailing/ema] linear mean square for orders 1,3,5,7.
Length mismatch, invalid position or nonfinite samples → ValueError · power overflow → ValueError or OverflowError · no advance on failure.
`reset() -> list[int] | None` · unpadded tail or None.

54 cases = 3 frequencies (330, 500, 700 Hz) × 3 block schedules (64, mixed, whole) × 6 pairs (independent, L only, R only, silence, inverted, scaled). Seed 8130 · 4 full windows + 137 frames · exact comparison with independent mono runs. Separate 440 Hz power ratio check.

```sh
python -m unittest test_onset_stereo_noise
```
