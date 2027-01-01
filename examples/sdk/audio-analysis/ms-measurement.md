# Stereo measurement geometry / ステレオ相関の測定点と時間 / Frecuencias y tiempos / 立体声测量频点与时长

[Rates](ms-rates.md) · [Meter duration / 集計時間の指定 / Duración del medidor / 统计时长](ms-duration.md) · [Source](onset_ms_correlation.py) · [Tests](test_onset_ms_measurement.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
500 Hz · order 1 · 48000 Hz · FFT 2048
bin        16        17        18          21        24        25        26
Hz        375     398.4375   421.875   492.1875    562.5    585.9375   609.375
           ●         ●         ●           ○          ●         ●         ●
         measured / 測定 / medido / 测量      ○ center / 中心 / centro / 中心

9000             11048             13096     13233
 |--- 42.67 ms ----|--- 42.67 ms ----|-- 137 --|
 |-------- pooled 85.33 ms ----------| pending
```

### 日本語
相関メーターの周波数表示には frequenciesHz の6点を使います。targetHz は指定した候補の倍音周波数、centerHz は最寄りのビンで、中心自体は集計に含みません。windowSeconds は1窓の時間、durationSeconds は実際にそろった窓の合計時間です。未解析の末尾は除きます。

### English
Use the six frequenciesHz points for the meter. targetHz is the requested harmonic frequency. centerHz identifies the nearest bin, excluded from the measurement. windowSeconds covers one window. durationSeconds spans the windows already pooled and excludes pending frames.

### Español
Use los seis puntos de frequenciesHz para el medidor. targetHz es la frecuencia armónica solicitada. centerHz indica el bin más cercano, excluido del cálculo. windowSeconds mide una ventana y durationSeconds abarca las ventanas acumuladas sin la cola pendiente.

### 中文
仪表使用 frequenciesHz 中的六个频点。targetHz 是目标谐波频率，centerHz 为最近的中心频点，不参与计算。windowSeconds 表示单窗时长，durationSeconds 表示已汇总的实际时长，不包含待分析尾部。

```python
from onset_ms_correlation import RollingStereoBlocks, stereo_measurement

meter = RollingStereoBlocks(500, 3, sample_rate=48000)
x = [0.] * 4233
rows = meter.process(x, x, 9000)
info = stereo_measurement(rows[-1])
assert info["frames"] == [9000, 13096]
assert info["durationSeconds"] == 4096 / 48000
assert info["bands"][0]["bins"] == [16, 17, 18, 24, 25, 26]
assert meter.pending_frames() == [13096, 13233]
```

`stereo_measurement(row) -> dict` · optional helper for [single](ms-correlation.md), [pooled](ms-rolling.md) and [block](ms-blocks.md) result rows. Existing output unchanged. Missing or inconsistent clock, rate, candidate or band order → ValueError. Geometry only, no audio or power validation.
Periodic Hann · binSpacingHz = sampleRate / windowFrames · centerBin rounded to nearest, ties to even · bins indexed from DC = 0 · Hz = bin × sampleRate / windowFrames.
Source frames [start,end) · exact duration = (end − start) / sampleRate · hopFrames = windowFrames = 2048 · availableAtFrame is a source position. Keep integer frames for timing.
Windows x64 Python 3.12.16 · 44100/48000 Hz × 330/500/700 Hz × 4 bands × 6 points · offline reference only · no SDK export, GUI or DAW test.

```sh
python -m unittest test_onset_ms_measurement
```
