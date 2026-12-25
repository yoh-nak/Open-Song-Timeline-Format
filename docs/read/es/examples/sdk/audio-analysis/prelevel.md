# Pre-onset level / 発音直前の音量 / Nivel previo / 起音前电平

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/prelevel.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/prelevel.md) [![Español](../../../../../images/nav/lang-es.svg)](prelevel.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/prelevel.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/prelevel.md)


[Audio analysis](README.md) · [Shift audit / 時刻補正 / Ajuste temporal / 时间偏移](shift.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
                 mono 44100 Hz
 −882             −441              0             +441 frames
   | earlier RMS A  | recent RMS B  | candidate     |
                                    ├─ ≥3 dB → hold
                                    └─ <3 dB ──────→ +10 ms
```

### 日本語

ピアノの発音候補がすでに遅れていれば、さらに遅らせると誤差が増える。候補直前の10 msの実効値が、その前の10 msより3 dB以上高い場合に時刻を据え置いた。前回失った同音再発音2件の直前は−0.23 dBと−1.54 dBで、どちらも救えなかった。別区間では、一律補正に比べて20 ms以内の一致が1件減り、50 ms以内では1件増えた。音量だけでは遅れを安定して判別できず、既定の時刻は変更しない。

### English

Delaying an already late piano detection increases its error. Hold the original position when the last 10 ms of RMS exceeds the previous 10 ms by at least 3 dB. The two previously lost repeats showed −0.23 and −1.54 dB, so neither was recovered. On separate passages the rule lost one match at 20 ms and gained one at 50 ms versus a uniform delay. Level alone was unreliable. Defaults remain unchanged.

### Español

Retrasar una detección tardía aumenta su error. Se conserva el instante si el nivel eficaz de los últimos 10 ms supera al de los 10 ms anteriores en al menos 3 dB. Las dos repeticiones perdidas mostraron −0,23 y −1,54 dB y no se recuperaron. En otros pasajes se perdió un acierto a 20 ms y se ganó uno a 50 ms frente al retraso uniforme. El nivel por sí solo no fue fiable. Se mantienen los valores predeterminados.

### 简体中文

继续延后已经偏晚的钢琴候选会增加误差。若候选前 10 ms 的有效值比再往前 10 ms 高至少 3 dB，则保留原时刻。上次丢失的两次同音再发音分别为 −0.23 和 −1.54 dB，均未恢复。其他片段中，相比统一延后，20 ms 内减少一次匹配，50 ms 内增加一次。仅凭电平不能稳定判断延迟，默认处理不变。

### Replay / 再現 / Reproducción / 复现

Use the [13 local piano pairs](growth.md). Set OSTF_GROWTH_MUSICNET to the directory to include recording tests. Use new output files.

```sh
python onset_prelevel.py MUSICNET_DIR previous.json --replay
python onset_prelevel.py MUSICNET_DIR separate.json
python -m unittest -v test_onset_prelevel
```

[onset_prelevel.py](../../../../../../examples/sdk/audio-analysis/onset_prelevel.py) · onset-prelevel/1 · offline Python example only.

`prelevel(samples, frame, *, start=0) -> dict` takes normalized 44100 Hz mono PCM and absolute integer source coordinates. The returned half-open range is [frame−882, frame). Invalid coordinates, insufficient history and nonfinite context raise ValueError. riseDb uses 20 log10(B/A) with each RMS floored at 1e−6. hold is a proposed exception to a 441-frame delay. Confidence is null. The measurement excludes the candidate sample. Candidate detection itself needs future context.

`study(folder, *, replay=False) -> dict` uses the earlier shift passages with --replay. Otherwise take the first 12-second grid interval from 24 s avoiding the shift, attack and balanced calibration passages. Starts are 36 s for 2214 and 2358, 60 s for 2307 and 24 s elsewhere. Same recordings and performers. Score inner 11.8 seconds. As in the previous study, both shifts hold events within 882 frames of the exclusive end (none here). Labels enter scoring only. No SDK exports or automatic edits.

| passages | candidates | held | tolerance | original | +10 ms | selective | repeats +10 ms / selective |
|---|---:|---:|---:|---:|---:|---:|---:|
| previous | 874 | 29 | 20 ms | 403 | 466 | 466 | 17 / 17 |
| previous | 874 | 29 | 50 ms | 736 | 760 | 760 | 31 / 31 |
| separate | 846 | 20 | 20 ms | 389 | 440 | 439 | 12 / 12 |
| separate | 846 | 20 | 50 ms | 717 | 732 | 733 | 30 / 30 |

For fixed50, keep the original matches within 50 ms. On separate passages, 9 of 18 held matches were late. A uniform delay improved 407 and worsened 310. Selective delay improved 402, worsened 297 and left 18 unchanged. Both yielded a median absolute error of 688 frames.

Exploratory check after replay: within each take compare every late detection with every early one among original matches, excluding boundary holds and exact matches. Count a win if the late detection has higher riseDb, half for ties. meanLateRank averages comparable takes equally, or returns null if none qualify. Results were 50.9% and 52.3% (13 takes each). Pairs reuse detections. This is descriptive, not a confidence estimate.
