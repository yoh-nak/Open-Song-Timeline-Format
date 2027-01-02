# Stereo selection / ステレオ区間測定 / Selección estéreo / 立体声区间测量

[Source](stereo_selection.py) · [Tests](test_stereo_selection.py) · [Marker comparison](ms-marker-pcm.md) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

`measure_stereo_selection(wav, *, start=0, end=None, frames_per_window=None, score=None, origin=None, expected_source_id=None, below_retained=None, min_input_power=0.0, min_duration_ms=0) -> dict`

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

## Mono loss intervals / モノラル低下区間 / Pérdidas mono / 单声道损失区间

- EN · Supply frames_per_window and below_retained to find consecutive windows with low mono power retention in a selected passage. No alert or marker is required. Silence separates runs.
- JA · frames_per_window と below_retained を指定すると、選択範囲からモノラル合成後のパワー残存率が指定値を下回る区間を抽出できます。警告やマーカーは不要です。無音の窓で区切り、末尾は実際の長さで判定します。
- ES · Indique frames_per_window y below_retained para localizar ventanas consecutivas con baja potencia mono conservada sin avisos ni marcadores. El silencio separa los tramos.
- ZH · 指定 frames_per_window 和 below_retained 即可提取单声道功率保留率低于阈值的连续窗口，无需警告或标记。静音窗口分隔区间。

```text
WAV frames      1       3       5       7       9   10
retained        [   0   )[silent)[   0   )[  0.5  )[ 0 )
below 0.5       [ 1, 3 )         [ 5, 7 )          [9,10)
minimum 2       [ 1, 3 )         [ 5, 7 )
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from stereo_selection import measure_stereo_selection

with TemporaryDirectory() as folder:
    path = Path(folder)/"selection.wav"
    cancel, silent, left = (8192, -8192), (0, 0), (8192, 0)
    pairs = [silent] + [cancel]*2 + [silent]*2 + [cancel]*2 + [left]*2 + [cancel]
    with wave.open(str(path), "wb") as out:
        out.setparams((2, 2, 48000, 0, "NONE", ""))
        out.writeframes(b"".join(v.to_bytes(2, "little", signed=True) for p in pairs for v in p))
    options = dict(start=1, end=10, frames_per_window=2, below_retained=0.5)
    result = measure_stereo_selection(path, **options)
    assert [r["frames"] for r in result["intervals"]] == [[1, 3], [5, 7], [9, 10]]
    filtered = measure_stereo_selection(path, **options, min_duration_ms=0.04)
    assert filtered["minDurationFrames"] == 2
    assert [r["frames"] for r in filtered["intervals"]] == [[1, 3], [5, 7]]
    assert result["summary"] == filtered["summary"]
```

- Omit below_retained to preserve the original output and resultId. Detection requires a window width and a finite below_retained in [0,1]. Compare strictly against retained power, relative to mean channel power. Complete cancellation qualifies for any positive threshold. Zero finds nothing.
- min_input_power (linear mean channel power, 0–1) and min_duration_ms (0–2147483647) are inclusive. Both default to zero. Invalid settings or positive filters without detection raise ValueError. Below-floor and silent windows break runs. Round duration up to whole source frames and count only actual frames, including a short last window.
- Detection adds belowRetained and intervals. Positive filters also add minInputPower, minDurationMs and minDurationFrames. Summary and evidence windows still cover the original selection. Empty selections and no matches both give intervals = []. Only an empty selection has a null summary.
- Each run includes absolute half-open frames, zero-based half-open windowRange, minRetained and the earliest minWindow in the selection. sourceTicks is null without a score, otherwise it contains exact boundary pairs from the same mapping. Boundaries indicate analysis windows. No edits are applied.
```sh
cd examples/sdk/audio-analysis
python -m unittest test_stereo_selection
```
