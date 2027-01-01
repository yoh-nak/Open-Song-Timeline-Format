# Variable blocks / 可変長ブロック / Bloques variables / 可变长度块

[Causal noise](causal-noise.md) · [Stereo noise / ステレオ雑音推定 / Ruido estéreo / 立体声噪声估计](stereo-noise.md) · [Source](onset_causal_noise.py) · [Tests](test_onset_noise_blocks.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
44.1 kHz mono · source frames [start,end)
12345                    14393                     24633     24770
  |--- 2048 samples -------|--- 5 more windows -------|-- 137 --|
  | 7 |      2041          | 319 | 8192 | 1 | ...     | pending |
  first estimate ↑ available at 14393                 reset → [24633,24770)
```

### 日本語
再生中に入力長が変わっても、最初の非空ブロックの先頭から2048フレームずつ解析します。結果時刻は元音声の窓の終了位置で、ホストへの返却時刻とは異なります。停止・シーク前に reset で未解析範囲を受け取り、履歴を消去します。ゼロ埋めは行いません。合成24条件で固定窓と完全一致。実DAWと実時間性能は未検証です。

### English
Anchor 2048-frame windows at the first nonempty block even when input size changes during playback. The window end is a source position, not a delivery timestamp. At stop or seek, reset returns the unprocessed tail without padding and clears history. All 24 synthetic cases matched fixed windows exactly. DAW integration and real-time performance remain untested.

### Español
Las ventanas de 2048 muestras empiezan en el primer bloque no vacío aunque cambie el tamaño. El final indica la posición original, no el instante de entrega. Al parar o saltar, reset devuelve la cola sin procesar, sin relleno, y borra el historial. Coincidencia exacta con ventanas fijas en 24 casos sintéticos. Sin pruebas en DAW ni en tiempo real.

### 中文
从首个非空块起每2048帧分析一次，输入块长度可变。窗口末端是源音频位置，并非返回时间。停止或跳转时用 reset 获取未分析的尾部并清空历史，不补零。24组合成测试与固定窗口结果完全一致。未测试实际宿主或实时性能。

```python
from onset_causal_noise import BlockTracker

t = BlockTracker(500)
assert t.process([0.] * 7, 12345) == []
rows = t.process([0.] * 2041, 12352)
assert rows[0]["frames"] == [12345, 14393]
assert rows[0]["availableAtFrame"] == 14393
assert len(t.process([0.] * (5 * 2048 + 137), 14393)) == 5
assert t.reset() == [24633, 24770]
assert t.reset() is None
```

Python reference only · Windows x64 Python 3.12.16 · no SDK export · allocates memory.
`BlockTracker(hz)` 330–700 Hz · `process(samples, start) -> list[dict]` · finite float samples · contiguous nonnegative integer frames · empty block preserves state · 0…n unchanged Tracker rows · invalid frame, gap, overlap or nonfinite input → ValueError · power overflow → OverflowError or ValueError · failed block leaves state unchanged.
`reset() -> list[int] | None` · pending range or None · clears origin, tail and smoothing history.

```sh
python -m unittest test_onset_noise_blocks
```

Seed 8130 × {330, 500, 700} Hz × {1, 64, 127, 512, 2048, 4097, mixed, whole} · 6 full windows + 137 frames per case.
