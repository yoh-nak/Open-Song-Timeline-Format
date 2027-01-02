# Stereo selection / ステレオ区間測定 / Selección estéreo / 立体声区间测量

[Source](stereo_selection.py) · [Tests](test_stereo_selection.py) · [Marker comparison](ms-marker-pcm.md) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

`measure_stereo_selection(wav, *, start=0, end=None, frames_per_window=None, score=None, origin=None, expected_source_id=None) -> dict`

- EN · Check a chosen stereo passage for cancellation in mono. No pitch, marker or score is required. The summary uses every selected frame once. Provide both score and origin to locate window boundaries on the written timeline.
- JA · 音高やマーカーを指定せず、ステレオ音声の好きな区間でモノラル合成時の打ち消しを確認できます。集計では各フレームを1回ずつ使います。スコアと配置位置を指定すると各窓の境界をSource Tickでも確認できます。
- ES · Compruebe la cancelación al mezclar un pasaje estéreo a mono sin tono, marcador ni partitura. Cada fotograma se cuenta una vez. Indique partitura y origen para obtener las posiciones Source Tick.
- ZH · 无需音高、标记或曲谱即可检查所选立体声区间混合为单声道时的抵消。每帧只统计一次。提供曲谱和起点后，可查看各窗口边界的Source Tick。

```text
WAV frame      0    1    2    3    4    5    6
L              x    x    x    x    x    x    x
R              x   −x   −x    x    x   −x    x
selection          [---------)[---------)[----)
retained                0          1        0
summary                 2 / 5 = 0.4
```

The example excludes frames 0 and 6. The final one-frame window counts once. 両端のフレーム0と6を除き、末尾の1フレームも集計します。 Se excluyen los fotogramas 0 y 6. 排除第0帧和第6帧。

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from stereo_selection import measure_stereo_selection

with TemporaryDirectory() as folder:
    path = Path(folder)/"pair.wav"
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for sign in (1, -1, -1, 1, 1, -1, 1) for v in (8192, sign*8192))
    with wave.open(str(path), "wb") as out:
        out.setparams((2, 2, 48000, 0, "NONE", ""))
        out.writeframes(raw)
    result = measure_stereo_selection(path, start=1, end=6, frames_per_window=2)
    assert result["processedFrames"] == [1, 6]
    assert [w["monoFoldDown"]["retained"] for w in result["windows"]] == [0, 1, 0]
    assert result["summary"]["monoFoldDown"]["retained"] == 0.4
    assert result["summary"]["correlation"] == -0.2
```

## Contract / 仕様 / Contrato / 接口约定

- stereo-selection/1 · offline reference · stereo WAV PCM16/24 at 44100 or 48000 Hz, maximum 64 MiB including header. start and end are absolute integer frames [start,end). Default end is sourceFrames. Out-of-bounds and reversed selections raise ValueError. No clamping.
- sourceId is SHA-256 of the full WAV. Pin expected_source_id to reject changes anywhere in the file. resultId binds all returned fields except itself via the host JSON identity. sampleRate in Hz, sampleBits and layout [L,R] refer to the source.
- requestedFrames and processedFrames match on success, pendingFrames is null. Equal endpoints return summary null and windows []. For nonempty silence, RMS is zero, correlation and retained power ratio are null. Complete cancellation with energy yields retained 0. See [stereo and mono units](ms-marker-pcm.md).
- frames_per_window omitted returns only summary and an empty windows array. Otherwise use a positive integer up to 2147483647 and at most 4096 windows. Invalid widths, excessive counts and stale source IDs raise ValueError. Rectangular windows start at startFrame and include frames samples per channel. The last can be short. RMS, correlation including DC and mono power derive from accumulated sample products, without rounding intermediate windows.
- score and origin are optional together. origin is the Source Tick at WAV frame 0. Without both, mapping and sourceTicks are null. Supplying just one raises ValueError. With both, sourceTicks maps absolute boundary frame strings to exact numerator/denominator strings. mapping records the score digest, PPQ, tempo changes and unwarped timing. [Score requirements](ms-ticks.md) apply.
- Windows x64 Python 3.12.16, synthetic PCM16/24 at both rates. No DAW, realtime, GUI or SDK export.

```sh
cd examples/sdk/audio-analysis
python -m unittest test_stereo_selection
```
