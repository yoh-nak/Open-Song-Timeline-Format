# Weak correlation alerts / 弱い相関の警告 / Avisos de correlación débil / 弱相关警告

[Stability](ms-stability.md) · [Alert hysteresis / 警告の開始と解除 / Histéresis de avisos / 警告迟滞](ms-release.md) · [Source](onset_ms_alerts.py) · [Tests](test_onset_ms_alerts.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Hz    ms  N  false  active  cross  noFresh  median ms  P90 ms
44100 100 1    89     12      0       0        92.9     232.2
44100 100 2    42      5      6       0       139.3     325.1
44100 100 3    17      1      8       1       185.8     371.5
44100 100 5     2      0      5       8       371.5     696.6
44100 300 1    33      2      0       1       185.8     278.6
44100 300 2    17      1      1       1       232.2     371.5
44100 300 3     8      1      1       1       278.6     418.0
44100 300 5     2      1      1       3       371.5     510.8
44100 400 1    16      1      0       0       232.2     418.0
44100 400 2     4      1      0       0       278.6     464.4
44100 400 3     3      1      0       1       325.1     510.8
44100 400 5     1      1      0       3       464.4     603.7
48000 100 1   102     10      0       0        85.3     170.7
48000 100 2    45      4      5       1       128.0     256.0
48000 100 3    13      2      5       1       170.7     384.0
48000 100 5     2      1      2       8       277.3     554.7
48000 300 1    20      2      0       1       170.7     256.0
48000 300 2    14      1      1       1       213.3     298.7
48000 300 3    12      1      1       2       256.0     341.3
48000 300 5     7      0      2       3       341.3     426.7
48000 400 1    17      2      0       2       213.3     298.7
48000 400 2    14      2      0       3       256.0     341.3
48000 400 3    11      2      0       3       298.7     384.0
48000 400 5     5      0      2       6       384.0     469.3
```

### 日本語
相関の設定値を+0.2から−0.2へ変え、負値がN回連続した時点で1件だけ警告します。false は反転前の警告件数で、同じ系列で複数回発生します。各行64系列のうち、反転時に警告中の系列を active、前後にまたがる連続値で警告した系列を cross、反転後に始まる新規警告がない系列を noFresh とします。検出時間は新規警告のみで集計します。

### English
Nominal correlation changes from +0.2 to −0.2. Alert once per run of N negative readings. False counts pre-step events, possibly multiple per trace. Of 64 traces per row, active counts alerts already active at the step, cross counts runs confirmed across it, and noFresh counts traces without a new post-step run. Delays use fresh confirmations only.

### Español
La correlación nominal pasa de +0,2 a −0,2. Se avisa una vez por racha de N lecturas negativas. False cuenta avisos previos, incluso varios por serie. De 64 series por fila, active indica avisos activos al cambiar, cross rachas confirmadas entre ambos lados y noFresh series sin aviso nuevo iniciado después. Los tiempos incluyen solo avisos nuevos.

### 中文
名义相关系数从+0.2变为−0.2。连续N次负值只触发一次警告。false 为反转前警告次数，同一序列可多次触发。每行64个序列中，active 表示反转时已有警告，cross 表示跨越反转点才确认，noFresh 表示没有反转后才开始的新警告。延迟仅统计新警告。

```python
from onset_ms_alerts import events, evaluate

assert events([-.2, -.3, -.4, None, -.1, -.2], 2) == [(0, 1), (4, 5)]
row = evaluate([.2]*12 + [-.2]*16, 3)
assert row["freshFrame"] == 58152 + 3*2048
```

`events(values, count, *, enter=-1e-12, release=-1e-12) -> list[tuple[int,int]]` · zero-based (start, confirmation) · positive integer N · values in [−1,1] or None · default thresholds only: None or value ≥ −1e−12 resets the run · invalid inputs → ValueError.
`evaluate(trace, count) -> dict` · 12 pre-step + 16 post-step readings · confirmation frames are exclusive window ends · last pre-step end equals stepFrame 58152. Active or crossing traces may later give a fresh event. Counts overlap.
`compare(rate, duration_ms) -> dict` · 44100/48000 Hz · tested 100/300/400 ms · 500 Hz candidate · 16 seeds × 4 bands · identical readings across N · median and nearest-rank P90 in frames, None without hits. Each update spans 2048 source frames. Histories overlap. Observation times differ by rate.
Windows x64 Python 3.12.16 · synthetic offline reference only · no DAW, display latency or real recording tests.

```sh
python onset_ms_alerts.py
python -m unittest test_onset_ms_alerts
```
