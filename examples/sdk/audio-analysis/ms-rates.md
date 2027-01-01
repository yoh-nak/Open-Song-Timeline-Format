# Stereo sample rates / ステレオ相関のサンプルレート / Frecuencias de muestreo / 立体声采样率

[Single window](ms-correlation.md) · [Rolling](ms-rolling.md) · [Blocks](ms-blocks.md) · [Measurement bins / 測定点と時間 / Frecuencias y tiempos / 频点与时长](ms-measurement.md) · [Source](onset_ms_correlation.py) · [Tests](test_onset_ms_rates.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
500 Hz candidate · 2048 source frames · periodic Hann
rate      window      FFT spacing     odd-order centers (bins)   max |Δρ|*
44100 Hz  46.44 ms    21.5332 Hz        23   70  116  163          1.38e-14
48000 Hz  42.67 ms    23.4375 Hz        21   64  107  149          1.63e-14
* upper bounds vs direct DFT · 330, 500, 700 Hz × 4 bands per rate
```

### 日本語
元音声のレートを指定すると、そのレートで解析帯域を選びます。リサンプリングは行いません。窓の長さは2048フレームで共通ですが、時間幅と周波数幅が変わります。ホストのレート変更時は未解析範囲を回収し、新しいレートで集計器を作り直してください。

### English
Set the source rate to select the analysis bins without resampling. A fixed 2048-frame window spans different durations and frequency spacings. On a host rate change, collect the pending range and construct a new meter.

### Español
Indique la frecuencia de origen para elegir las bandas sin remuestreo. Con 2048 muestras cambian la duración y el espaciado espectral. Si cambia la frecuencia del host, recupere el intervalo pendiente y cree otro medidor.

### 中文
按源采样率选择分析频带，不重采样。固定2048帧时，窗口时长和频率间隔随采样率改变。宿主切换采样率时先取回待分析范围，再创建新实例。

```python
from onset_ms_correlation import RollingStereoBlocks

meter = RollingStereoBlocks(500, 2, sample_rate=48000)
x = [0.] * 2100
x[1024] = 1.
row, = meter.process(x, x, 9000)
assert row["sampleRate"] == 48000 and row["frames"] == [9000, 11048]
assert abs(row["bands"][0]["correlation"] - 1) < 1e-12
assert meter.reset() == [11048, 11100]
```

Keyword sample_rate · integer 44100 (default) or 48000 · ValueError otherwise · reset preserves rate · sampleRate in Hz. Source frames [start,end). No change to previous 44100 output.
Windows x64 Python 3.12.16 · offline reference only · no SDK export, DAW or real-time test.
Independent projection on six bins per band, seed 8111. Left, right and mono powers, retention and correlation compared with relative tolerance 1e-10 or absolute 1e-14. Block tests at 500 Hz with 127, 4097 and whole-input schedules.

```sh
python -m unittest test_onset_ms_rates
```
