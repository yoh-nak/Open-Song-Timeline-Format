# Audition context / 試聴の前後の余白 / Márgenes de escucha / 回听前后余量

[Groups](ms-auditions.md) · [Audition PCM / 試聴用PCM / PCM para escucha / 回听PCM](ms-pcm.md) · [Source](onset_ms_auditions.py) · [Tests](test_onset_ms_context.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
source frames · [start,end) · pre 1201 · post 1503
measured   [9000,19240)                     pending [19240,19377)
             |------------------------------------|---|
group 1      [9000,13096)  → [9000,14599)    applied 0 / 1503
group 2      [15144,19240) → [13943,19240)   applied 1201 / 0
```

### 日本語
警告の前後を聴き直すため、元音声のフレーム数で前後の余白を指定できます。試聴には contextFrames、警告の確認には auditionFrames を使います。例では最初の区間の前と最後の区間の後に解析済み音声がなく、余白は0です。余白だけが重なっても区間を統合しません。シークや停止を含む結果を順に渡してください。

### English
Request context in source frames. Use contextFrames for listening and auditionFrames for the original review range. Here the first group has no measured lead-in and the last has no measured tail. Overlap from padding alone never joins groups. Include seek and stop resets in sequence.

### Español
Indique los márgenes en fotogramas de origen. Use contextFrames para escuchar y auditionFrames para la revisión original. No hay audio analizado antes del primer grupo ni después del último. Los márgenes solapados no unen grupos. Incluya en orden los reinicios por salto o parada.

### 中文
用源帧数指定前后余量。contextFrames 用于回听，auditionFrames 保留原检查区间。首组之前和末组之后没有已分析音频。仅余量重叠时不合并区间。请依次传入跳转和停止时的重置结果。

```python
from onset_ms_alert_review import StereoAlertReview
from onset_ms_auditions import group_auditions

meter = StereoAlertReview("take-A", 500, 2, windows=1, sample_rate=48000)
x = [0.] * 2048
x[1024] = 1.
y = [-v for v in x]
rows = [meter.process(x*5 + x[:137], y*2 + x + y*2 + x[:137], 9000),
        meter.reset("stop")]
a, b = group_auditions(rows, pre_frames=1201, post_frames=1503)
assert a["contextFrames"] == [9000, 14599]
assert b["contextFrames"] == [13943, 19240]
assert a["appliedPreFrames"] == b["appliedPostFrames"] == 0
assert rows[-1]["pendingFrames"] == [19240, 19377]
```

`group_auditions(rows, *, pre_frames=0, post_frames=0) -> list[dict]` · nonnegative integer source frames only, otherwise ValueError. Two zeros preserve the original output. With either value positive, each group adds requestedPreFrames, requestedPostFrames, appliedPreFrames, appliedPostFrames, measuredFrames (contiguous pass), contextFrames (clipped range). No sample synthesis. Supply later blocks for post-roll. Reset, source/settings changes and discontinuities limit context. A measured silent window can be included.
Windows x64 Python 3.12.16 · synthetic 44100/48000 Hz stereo · offline reference only · no playback, DAW or SDK export.

```sh
python -m unittest test_onset_ms_context
```
