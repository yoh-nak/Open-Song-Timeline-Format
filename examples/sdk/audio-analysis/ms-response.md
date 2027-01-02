# Polarity response / 極性反転への応答 / Respuesta a la inversión / 极性反转响应

[Duration](ms-duration.md) · [Stereo stability / 相関の安定性 / Estabilidad estéreo / 相关稳定性](ms-stability.md) · [Source](onset_ms_response.py) · [Tests](test_onset_ms_response.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Hz     request   windows     sign (ms)               settled (ms)
         ms             aligned   min     max     aligned    min     max
44100   100        2      92.880  58.050  92.880    92.880  92.880 127.710
44100   300        6     185.760 150.930 185.760   278.639 267.029 313.469
44100   400        9     232.200 208.980 243.810   417.959 406.349 452.789
48000   100        2      85.333  21.333  85.333    85.333  85.333 117.333
48000   300        7     170.667 149.333 192.000   298.667 298.667 330.667
48000   400        9     213.333 192.000 234.667   384.000 373.333 416.000
```

### 日本語
再生中に右の極性を反転したとき、相関が新しい符号になった時点と、目標値の±0.01以内に落ち着いた時点を比較します。aligned は解析窓の先頭で反転した場合、最小・最大は反転位置4通り、両方向、4帯域を含む実測範囲です。音声上の経過時間で、CPU処理やホストの表示遅延は含みません。

### English
Compare the first new sign with settling within 0.01 of the target after reversing the right channel. Aligned means a window boundary. Min and max span four offsets, both directions and four bands. These are source times, excluding CPU and host display latency.

### Español
Se compara el primer cambio de signo con la estabilización a 0,01 del objetivo tras invertir el canal derecho. Aligned indica el inicio de ventana. Los extremos abarcan cuatro posiciones, ambos sentidos y cuatro bandas. Los tiempos de audio excluyen el procesamiento y la visualización.

### 中文
右声道极性反转后，比较首次出现新符号与稳定在目标值±0.01以内的时间。aligned 表示窗口起点反转，最小和最大值覆盖四个位置、两个方向和四个频带。均为音频时间，不含处理及显示延迟。

```python
from onset_ms_response import response

case = response(48000, 300)
band = case["bands"][0]
assert band["firstSignFrames"] == 8192
assert band["settledFrames"] == 14336
assert case["stepFrame"] + band["settledFrames"] == 37672
```

`response(rate, duration_ms, phase_frames=0, target=-1) -> dict` · 44100/48000 Hz · 100/300/400 ms · integer offset 0…2047 frames · target ±1 · invalid settings → ValueError.
`sweep()` yields 48 cases. Repeated 2048-frame synthetic noise, seed 8130, candidate 500 Hz, full history before step, offsets 0/512/1024/1536, 127-frame blocks after warm-up. Repeated windows isolate the effect of the step. Results do not bound arbitrary material.
Source frames [start,end) · stepFrame absolute · trace pairs [availableAtFrame − stepFrame, correlation]. First sign requires target × correlation > 1e-12. Settled means the first update in a final run of at least two in-tolerance updates through the end of the probe. It is retrospective. Missing events → None. Convert offsets to ms by multiplying by 1000/sampleRate.
Windows x64 Python 3.12.16 · offline reference only · no SDK export or DAW tests.

```sh
python onset_ms_response.py
python -m unittest test_onset_ms_response
```
