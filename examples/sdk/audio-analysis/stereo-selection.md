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

## Reuse a saved selection / 保存した選択範囲の再判定 / Reutilizar una selección / 复用已保存的选区

`refilter_stereo_selection(saved, *, expected_result_id, current_source_id, below_retained, min_input_power=0.0, min_duration_ms=0) -> dict`

- EN · Adjust mono loss settings on a saved windowed result without reopening the WAV or score. Keep the result ID separately for the active selection and supply the host's current source ID.
- JA · 窓別の測定結果を保存しておくと、WAVやスコアを読み直さずにモノラル低下の判定条件を変えられます。ホストは現在の選択範囲に対応する結果IDを別に保持し、現在の音源IDとともに渡します。
- ES · Ajuste los criterios de pérdida mono sin volver a abrir el WAV ni la partitura. Guarde aparte el ID del resultado de la selección activa y proporcione el ID actual del audio.
- ZH · 复用已保存的分窗测量结果，无需重新打开WAV或曲谱即可调整单声道损失阈值。请单独保存当前选区的结果ID并传入当前音源ID。

```text
48 kHz       [1,3)   [3,5)    [5,7)   [7,9)   [9,10)
retained       0     silent     0       0.5       0
< 0.5          ✓                ✓                 ✓
+ 0.04 ms      ✓                ✓              1 < 2 frames
```

Supply the complete stereo-selection/1 JSON object from a windowed measurement or a previous refilter. Preserve numeric precision. The same threshold, power and duration rules apply. Omitted optional filters reset to zero. The returned independent result has the same fields and resultId as a fresh measurement with those settings. An empty windowed selection is valid. A summary without a window width, a modified result, mismatched IDs or invalid settings raises ValueError.

The host must invalidate saved IDs when the source, placement, score, range or window size changes. Reading both IDs from an untrusted result cannot establish freshness. The content ID is not a signature. Checking and copying the full selection is offline work. No playback callback, file monitoring or automatic edits.

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from stereo_selection import measure_stereo_selection, refilter_stereo_selection

with TemporaryDirectory() as folder:
    path = Path(folder)/"selection.wav"
    cancel, silent, left = (8192, -8192), (0, 0), (8192, 0)
    pairs = [silent] + [cancel]*2 + [silent]*2 + [cancel]*2 + [left]*2 + [cancel]
    with wave.open(str(path), "wb") as out:
        out.setparams((2, 2, 48000, 0, "NONE", ""))
        out.writeframes(b"".join(v.to_bytes(2, "little", signed=True) for p in pairs for v in p))
    settings = dict(start=1, end=10, frames_per_window=2)
    original = measure_stereo_selection(path, **settings)
    pinned = original["resultId"]
    source = original["sourceId"]
    saved = json.loads(json.dumps(original, allow_nan=False))
    direct = measure_stereo_selection(path, **settings, below_retained=.5, min_duration_ms=.04)

# The temporary WAV is no longer available.
result = refilter_stereo_selection(saved, expected_result_id=pinned, current_source_id=source,
                                   below_retained=.5, min_duration_ms=.04)
assert result == direct
assert [r["frames"] for r in result["intervals"]] == [[1, 3], [5, 7]]
assert "intervals" not in saved
```

## Interval audition / 区間試聴 / Escucha por intervalo / 区间试听

`audition_stereo_interval(wav, saved, *, expected_result_id, interval_index, pre_frames=0, post_frames=0) -> dict`

- EN · Compare one loss interval with its mono fold-down. Pin the active result ID separately before saving. Invalidate it on score or placement changes. The WAV is verified in memory, the score is not reopened. Playback belongs to the host.
- JA · モノラル化で弱まる区間の原音と合成音を比較できます。保存前に有効な結果IDを別に保持し、スコアや配置を変更したら無効化してください。WAV全体をメモリ上で照合し、スコアは再読込しません。再生はホスト側で行います。
- ES · Compare un intervalo con su mezcla mono. Conserve el ID activo por separado e invalídelo al cambiar el documento o la posición. Se comprueba todo el WAV en memoria sin releer el documento. El anfitrión reproduce el audio.
- ZH · 比较损失区间的原声与单声道混音。单独保存当前结果ID，修改乐曲或位置后应使其失效。在内存中校验整个WAV，不重读乐曲。由宿主播放。

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| pre_frames, post_frames | source frames · integer ≥ 0 · bool, float, negative → ValueError |
| measuredFrames, contextFrames | processedFrames · [start, end) = [max(measuredStart, intervalStart − pre), min(measuredEnd, intervalEnd + post)) |
| requestedPreFrames, requestedPostFrames | pre_frames, post_frames |
| appliedPreFrames, appliedPostFrames | intervalStart − start, end − intervalEnd |
| resultId, intervalIndex, interval | saved.resultId, 0 ≤ index < len(saved.intervals), saved.intervals[index] including sourceTicks |
| stereo.pcm | [start, end) · L,R · signed PCM16LE / PCM24LE |
| mono.pcm | [start, end) · (L+R)/2 · normalized float32le |
| ValueError | ID/WAV mismatch, changed result, missing interval, invalid index / ID・音源不一致、結果変更、区間なし、添字不正 / ID o WAV distinto, resultado modificado, intervalo ausente o índice inválido / ID或音源不符、结果变更、区间缺失或索引无效 |

- EN · Request lead-in or tail to hear transitions. Only a nonzero request adds the six context fields to the pair. Both clips use contextFrames. The interval and its ticks stay fixed. No silence is added.
- JA · 音の変化を聴くには前後の余白を指定します。片方でもゼロ以外なら戻り値に上記の余白関連6項目が加わり、両方の音声が contextFrames の範囲になります。検出区間とその Source Tick は変わりません。範囲外を無音で補う処理もありません。
- ES · Si se solicita algún margen, se añaden los seis campos de contexto al resultado. Ambos clips usan contextFrames. Se conservan el intervalo y sus ticks, sin añadir silencio.
- ZH · 任一余量非零时，返回值增加上述六个范围字段，两段音频均使用 contextFrames。检测区间及其 Source Tick 保持不变，不补静音。

```text
frame           0   1   2   3
measuredFrames  [-----------)
interval            [---)
contextFrames   [-----------)   pre 2 → 1, post 1 → 1
```

```python
import json, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, audition_stereo_interval

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"comparison.wav"
    raw = struct.pack("<6h", 1, 1, 8192, -8191, 1, 1)
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 44100, 0, "NONE", ""))
        w.writeframes(raw)
    result = measure_stereo_selection(path, frames_per_window=1, below_retained=.5)
    pin = result["resultId"]
    saved = json.loads(json.dumps(result))
    pair = audition_stereo_interval(path, saved, expected_result_id=pin, interval_index=0)
    assert pair["interval"]["frames"] == [1, 2]
    assert pair["stereo"]["pcm"] == raw[4:8]
    assert pair["mono"]["pcm"] == struct.pack("<f", 1/65536)
    wider = audition_stereo_interval(path, saved, expected_result_id=pin, interval_index=0,
                                     pre_frames=2, post_frames=1)
    assert wider["interval"] == pair["interval"]
    assert wider["contextFrames"] == [0, 3]
    assert (wider["appliedPreFrames"], wider["appliedPostFrames"]) == (1, 1)
    assert wider["stereo"]["pcm"] == raw
    assert wider["mono"]["pcm"] == struct.pack("<3f", 1/32768, 1/65536, 1/32768)
```

## Batch comparison / 一括比較 / Comparación por lotes / 批量比较

`audition_stereo_intervals(wav, saved, *, expected_result_id, requests) -> list[dict]`

- EN · Compare several dips in one WAV read. Supply 1–4096 triples in a list or tuple. Each result matches a single call, including order and repeats. The single-call rules above still apply. Invalid requests or more than 128 MiB of returned PCM raise ValueError before extraction.
- JA · 低下区間をまとめて比較できます。WAVの読み込みは1回です。3要素の指定をリストかタプルで1〜4096件渡します。単一区間と同じ条件で、重複も指定順に返します。指定の不備や出力PCM合計が128 MiBを超える場合は、抽出前に ValueError になります。
- ES · Compare varios intervalos con una lectura del WAV. Envíe una lista o tupla de 1 a 4096 ternas. Se aplican las reglas individuales y se conservan el orden y las repeticiones. Las solicitudes inválidas o más de 128 MiB de PCM de salida producen ValueError antes de extraer.
- ZH · 一次读取WAV即可比较多个区间。用列表或元组传入1至4096组三元参数。沿用单区间规则，保留顺序和重复项。参数无效或输出PCM总量超过128 MiB时，在提取前抛出 ValueError。

```text
requests[i] = (interval_index, pre_frames, post_frames)   # list or tuple
pairs[i]    = audition_stereo_interval(...)              # same fields
PCM bytes   = Σ (end − start) × (2 × sampleBits / 8 + 4) ≤ 134217728
```

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, audition_stereo_intervals

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"dips.wav"
    raw = struct.pack("<10h", 2, 2, 2, -2, 1, 1, 4, -4, 3, 3)
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    saved = measure_stereo_selection(path, frames_per_window=1, below_retained=.5)
    pin = saved["resultId"]
    pairs = audition_stereo_intervals(path, saved, expected_result_id=pin,
                                      requests=[(1, 1, 0), (0, 0, 1), (1, 0, 0)])
    assert [p["stereo"]["frames"] for p in pairs] == [[2, 4], [1, 3], [3, 4]]
    assert pairs[2]["mono"]["pcm"] == struct.pack("<f", 0)
```

## Lost energy / 損失エネルギー / Energía perdida / 损失能量

`rank_stereo_intervals(saved, *, expected_result_id, current_source_id) -> dict`

- EN · Review the largest cumulative losses first. Use separately pinned IDs as for refiltering. No file reads. Longer or louder passages can rank above a brief cancellation. This measures signal energy, not perceived loudness or mix quality.
- JA · 保存済みの測定値から、モノラル化で失われるエネルギーの合計が大きい順に確認できます。再判定と同様に別途保持したIDを渡します。ファイルの再読込はありません。短い完全消音よりも長い部分的な低下が上位になる場合があります。聴感上の音量やミックスの良否は判定しません。
- ES · Revise primero las mayores pérdidas acumuladas. Use los ID guardados por separado como en la reevaluación. No se leen archivos. Un pasaje largo puede superar una cancelación breve. No mide sonoridad percibida ni calidad.
- ZH · 按累计损失能量从高到低检查。与复判一样使用单独保存的标识，无需读取文件。长时间的部分损失可能排在短暂完全抵消之前。此值不代表听感响度或混音质量。

```text
S = (L − R) / 2                  L,R normalized to full scale
lostEnergy ≈ Σ S² / sampleRate   FS^2 s
           = Σ (frames × channelMeanPower × sidePowerFraction) / sampleRate
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| method, unit | integrated-side-power/1 · FS^2 s |
| resultId, sourceId, sampleRate | saved.resultId, saved.sourceId, Hz |
| ranked[] | lostEnergy ↓ · equal values → intervalIndex ↑ · interval = saved.intervals[intervalIndex] |
| ranked = [] | No detections / 該当なし / Sin detecciones / 无检出 |
| ValueError | Stale ID, altered result or missing threshold / ID不一致・結果変更・閾値未設定 / ID obsoleto, resultado alterado o sin umbral / 标识失效、结果变更或未设阈值 |

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, rank_stereo_intervals, audition_stereo_intervals

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"energy.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<8h", 2, -2, 2, 2, 3, -1, 3, -1))
    saved = measure_stereo_selection(path, frames_per_window=1, below_retained=.5)
    pin, source = saved["resultId"], saved["sourceId"]
    report = rank_stereo_intervals(saved, expected_result_id=pin, current_source_id=source)
    first, second = report["ranked"]
    assert first["lostEnergy"] == 2 * second["lostEnergy"]
    clips = audition_stereo_intervals(path, saved, expected_result_id=pin,
                                      requests=[(r["intervalIndex"], 0, 0) for r in report["ranked"]])
    assert [c["stereo"]["frames"] for c in clips] == [[2, 4], [0, 1]]
```

## Frequency bands / 帯域別の損失 / Pérdida por banda / 分频带损失

`stereo_loss_bands(wav, saved, *, expected_result_id, interval_index, splits_hz=(250, 4000), include_mono=False, include_levels=False, include_channels=False, include_balance=False, include_correlation=False, correlation_floor_dbfs=None) -> dict`

- EN · Locate lost side energy in a ranked interval. Reopen the verified WAV without audition margins. Use the original intervalIndex, not the rank. Short clips and off-bin tones can spread across bands. Padding adds no frequency detail.
- JA · 順位表の intervalIndex で元の検出区間を選び、WAVを再照合して余白を除くサイド成分のエネルギーを測ります。短い音やFFTの中心周波数から外れた音は複数帯域に広がります。末尾にゼロを補っても周波数の識別能力は上がりません。
- ES · Use el intervalIndex original de la clasificación. Se verifica el WAV y se mide la energía lateral sin márgenes. Los sonidos breves o entre centros pueden repartirse entre bandas. Añadir ceros no mejora la resolución.
- ZH · 用排名表中的原始 intervalIndex 选择区间。重新核对WAV，仅测量不含余量的侧信号能量。短音或偏离频点的声音可能跨越多个频带。补零不会提高实际分辨能力。

```text
side-rect-fft/1   S = (L − R) / 2   N = hop = 1024   rectangular
0 Hz         250 Hz          4000 Hz           sampleRate / 2
[            )[              )[                             ]
k → k × sampleRate / N          0 ≤ k ≤ 512
energy = Σ weight(k) × |FFT(S)[k]|² / (N × sampleRate)
weight(0) = weight(512) = 1     weight(1…511) = 2
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| resultId, sourceId, sampleRate, intervalIndex, interval | saved.resultId, saved.sourceId, Hz, original index, saved.intervals[intervalIndex] |
| fftSize, binHz, paddedFrames | 1024, sampleRate / 1024, 0…1023 trailing zeros |
| bands[] | [lowHz, highHz) except inclusive Nyquist · binRange [first, stop) · lostEnergy (FS^2 s) |
| lostEnergy, unit | Σ bands[].lostEnergy · FS^2 s |
| splits_hz | list / tuple · 1…32 · 0 < f₁ < … < fₙ < sampleRate / 2 · ≥ 1 bin per band |
| ValueError | Invalid splits, index or stale data / 境界・添字不正、古い結果や音源 / Límites, índice o datos no válidos / 分界、索引或数据无效 |

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, rank_stereo_intervals, stereo_loss_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"bands.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        for i in range(1024):
            x = round(8192*math.sin(2*math.pi*1500*i/48000))
            w.writeframesraw(struct.pack("<hh", x, -x))
    saved = measure_stereo_selection(path, frames_per_window=256, below_retained=.5)
    pin = saved["resultId"]
    top = rank_stereo_intervals(saved, expected_result_id=pin, current_source_id=saved["sourceId"])["ranked"][0]
    report = stereo_loss_bands(path, saved, expected_result_id=pin, interval_index=top["intervalIndex"])
    assert report["bands"][1]["lostEnergy"] > .999 * report["lostEnergy"]
    assert math.isclose(report["lostEnergy"], top["lostEnergy"], rel_tol=1e-13)
```

## Mono retention / モノラル残存率 / Energía mono conservada / 单声道保留率

- EN · Set `include_mono=True` to compare retained power across bands in a detected interval. The default preserves the original loss-only result. A non-boolean raises ValueError. Silence requires exact zero. Leakage and tiny numerical residues may register as measured.
- JA · 検出区間の帯域別残存率を比較するには `include_mono=True` を指定します。既定では従来の損失のみの形式を維持します。真偽値以外は ValueError です。無音は厳密なゼロで判定するため、周波数の漏れや計算誤差による微小な成分も測定値に現れます。
- ES · Use `include_mono=True` para comparar la energía conservada por banda. Por defecto se mantiene la salida original. Un valor no booleano produce ValueError. El silencio exige cero exacto. La fuga espectral y residuos numéricos pueden aparecer como señal.
- ZH · 设置 `include_mono=True` 比较检出区间各频带保留率。默认保留原有损失结果。非布尔值引发 ValueError。仅精确零判定为静音，频谱泄漏和计算残差可能被测出。

```text
mid-side-rect-fft/1   report.monoFoldDown  ·  report.bands[i].monoFoldDown
M = (L + R) / 2       S = (L − R) / 2
monoEnergy = E(M)     lostEnergy = E(S)                       FS^2 s
channelMeanEnergy = E(M) + E(S) = (E(L) + E(R)) / 2          FS^2 s
retained = E(M) / channelMeanEnergy     lostFraction = E(S) / channelMeanEnergy
changeDb = 10 × log10(retained)                               dB
total retained = Σ monoEnergy / Σ channelMeanEnergy
```

| status | channelMeanEnergy | monoEnergy | retained | lostFraction | changeDb |
|---|---|---|---|---|---|
| silent | 0 | 0 | null | null | null |
| cancelled | > 0 | 0 | 0 | 1 | null |
| measured | > 0 | > 0 | (0, 1] | [0, 1] | ≤ 0 |

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_loss_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"retained.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<4h", 5, -3, 1, 1)*512)
    saved = measure_stereo_selection(path, frames_per_window=1024, below_retained=.5)
    report = stereo_loss_bands(path, saved, expected_result_id=saved["resultId"],
                               interval_index=0, include_mono=True)
    low, gap, high = [b["monoFoldDown"] for b in report["bands"]]
    assert math.isclose(low["retained"], .2) and math.isclose(low["changeDb"], -6.98970004336)
    assert gap["status"] == "silent" and gap["retained"] is None
    assert high["status"] == "cancelled" and high["retained"] == 0
    assert math.isclose(report["monoFoldDown"]["retained"], 1/9)
```

## Whole selection / 選択範囲全体 / Selección completa / 整个选区

`stereo_selection_bands(wav, saved, *, expected_result_id, splits_hz=(250, 4000), blocks_per_point=None, score=None, include_levels=False, include_channels=False, include_balance=False, include_correlation=False, correlation_floor_dbfs=None, below_correlation=None, min_duration_ms=0, group_intervals=False, min_simultaneous_bands=None, pin_history=False) -> dict`

- EN · Check a passage before setting a loss threshold. Supply a saved measurement and its separately pinned ID. The host invalidates it on score or placement changes. This reopens the WAV and measures all selected frames, even when only a summary was saved. Use stereo_loss_bands for a single detection.
- JA · 低下の閾値を決める前に、選択範囲全体の帯域別残存率を確認できます。保存した測定結果と別に保持したIDを渡します。スコアや配置を変更したらホスト側でIDを無効化してください。集計だけを保存した場合もWAVを再照合し、全選択フレームを測ります。検出区間単位の測定には stereo_loss_bands を使います。
- ES · Compruebe la selección antes de fijar un umbral. Pase la medición y su ID guardado aparte. El anfitrión debe invalidarlo si cambia el documento o la posición. Se verifica el WAV y se mide toda la selección incluso con un resumen. Para una detección use stereo_loss_bands.
- ZH · 无需设置损失阈值即可检查整个选区。传入保存的测量结果和单独保留的ID。乐曲或位置变更后由宿主使ID失效。即使只保存了汇总，也会重新核对WAV并测量整个选区。单个检出区间请用 stereo_loss_bands。

```text
source frames    0    1    2    3    4
L                +    +    −    +
R                −    +    −    −
processedFrames       [---------)      [1, 3)
retained              100%             0 dB
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| method, splits_hz, bands, monoFoldDown | mid-side-rect-fft/1 · same 1024-frame FFT, first block at processedFrames[0] |
| resultId, sourceId, sampleRate, sampleBits, layout | saved selection ID, WAV SHA-256, Hz, 16 or 24, [L,R] |
| requestedFrames, processedFrames, pendingFrames | [start, end), [start, end), null |
| mapping, sourceTicks | saved mapping and endpoint ticks only, or null |
| start = end | bands = [], lostEnergy = monoFoldDown = null, paddedFrames = 0 |
| start < end, silent | lostEnergy = 0, monoFoldDown.status = silent |
| ValueError | Stale WAV or result, invalid splits / 音源・結果の不一致、境界不正 / WAV o resultado obsoleto, límites inválidos / 音源或结果失效、分界无效 |

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"center.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<8h", 1, -1, 1, 1, -1, -1, 1, -1))
    saved = measure_stereo_selection(path, start=1, end=3)
    pin = saved["resultId"]
    report = stereo_selection_bands(path, saved, expected_result_id=pin)
    assert report["processedFrames"] == [1, 3]
    assert report["monoFoldDown"]["retained"] == 1
    assert all(b["monoFoldDown"]["changeDb"] == 0 for b in report["bands"])
```

## Band history / 帯域別の時間変化 / Historial por banda / 频带时间序列

- EN · For a time plot, set `blocks_per_point` to the number of consecutive FFT blocks per point. The default None keeps the original summary. Use actual source frames for the last point. Sum energies before computing ratios. Without score, only stored boundary ticks are returned.
- JA · 時系列を取得するには `blocks_per_point` に1点にまとめる連続FFTブロック数を指定します。既定の None では従来の集計結果だけを返します。末尾の表示には実際のフレーム範囲を使い、残存率の再集計では先にエネルギーを合計します。スコアを省略すると、保存済みの境界だけに Source Tick を返します。
- ES · Para una gráfica temporal, indique en `blocks_per_point` los bloques FFT consecutivos por punto. None conserva el resumen anterior. Use los cuadros reales del último punto. Sume energías antes de calcular proporciones. Sin el documento solo se devuelven los ticks de límites guardados.
- ZH · 用 `blocks_per_point` 指定每个时间点包含的连续FFT块数。默认 None 保持原汇总。末点使用实际帧范围。先累计能量再计算比例。省略乐曲时仅返回已保存的边界时刻。

```text
blocksPerPoint = 1         0            1024          2048  2049
frames                     [            )[            )[    )
monoFoldDown.status         measured      silent        cancelled
paddedFrames                0             0             1023
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| blocks_per_point | integer 1…2147483647 · step = 1024 × blocksPerPoint frames |
| points | 0…4096 · ceil((end − start) / step) |
| points[i].frames | [start + i × step, min(end, start + (i + 1) × step)) |
| points[i].sourceTicks | score=None → null without mapping, saved endpoint keys or {} · score supplied → both endpoint keys |
| points[i].bands, lostEnergy, monoFoldDown, paddedFrames | mid-side-rect-fft/1 · FS^2 s · final padding excluded from frames |
| ValueError | Invalid step or >4096 points / 指定不正または4096点超過 / Paso inválido o más de 4096 puntos / 步长无效或超过4096点 |

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"history.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 44100, 0, "NONE", ""))
        w.writeframes(struct.pack("<hh", 8, 8)*1024 + bytes(4096) + struct.pack("<hh", 1, -1))
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"], blocks_per_point=1)
    rows = report["points"]
    assert [r["monoFoldDown"]["status"] for r in rows] == ["measured", "silent", "cancelled"]
    assert rows[-1]["frames"] == [2048, 2049] and rows[-1]["paddedFrames"] == 1023
    assert rows[-1]["lostEnergy"] == report["lostEnergy"]
```

## Source Tick / 時系列とスコア / Historial y documento / 时间序列与乐曲

- EN · To align every point with the written timeline, pass the same score file used by measure_stereo_selection and specify blocks_per_point. The saved frame-zero placement is reused. The host must invalidate the pinned result if placement changes.
- JA · 各点の両端をスコアに合わせるには、measure_stereo_selection で使ったスコアと blocks_per_point を指定します。元音声のフレーム0に対応する保存済みの Source Tick を起点にします。配置変更時はホスト側で保存結果を無効化してください。
- ES · Para situar ambos extremos de cada punto, indique blocks_per_point y el mismo archivo que en measure_stereo_selection. Se reutiliza la posición del cuadro cero. El anfitrión debe invalidar el resultado si cambia la posición.
- ZH · 指定 blocks_per_point 和 measure_stereo_selection 使用的同一乐曲文件即可定位每个时间点的两端。沿用已保存的第0帧位置。若位置改变，宿主应使原结果失效。

```text
48000 Hz · PPQ 480 · frameZeroSourceTick 360
frame          5120       6000        6144     6145
tempo           120 BPM    | 60 BPM
Source Tick    462.4       480        481.44   481.45
points         [                     )[       )
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| score | optional Core path · same SHA-256 · written-unwarped · no rounding |
| pointTickSource | verified-score when score supplied · otherwise omitted |
| points[i].sourceTicks | absolute frame string → [numerator, denominator] · global PPQ |
| sourceTicks | selection endpoints only / 選択範囲の両端のみ / extremos de selección / 仅选区两端 |
| ValueError | Missing step or mapping, changed score / 間隔・対応情報なし、スコア変更 / Falta paso o correspondencia, archivo cambiado / 缺少步长或映射、乐曲变更 |

```python
import json, tempfile, wave
from fractions import Fraction
from pathlib import Path
from fixture import generate
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)/"guide"
    generate(folder, 48000)
    score = folder/"guide.ostf"
    core = json.loads(score.read_bytes())
    core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
    score.write_text(json.dumps(core), encoding="utf8")
    path = folder/"stereo.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(bytes(6145*4))
    saved = measure_stereo_selection(path, start=5120, score=score, origin=360)
    history = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     blocks_per_point=1, score=score)
    a, b = history["points"]
    assert a["sourceTicks"]["6144"] == b["sourceTicks"]["6144"]
    assert Fraction(*map(int, b["sourceTicks"]["6144"])) == Fraction("481.44")
    assert Fraction(*map(int, b["sourceTicks"]["6145"])) == Fraction("481.45")
```

## RMS and dBFS / 帯域別レベル / Niveles por banda / 分频带电平

- EN · Set `include_levels=True` on either band function to compare absolute levels across selections, points and detected intervals. This also enables mono analysis on stereo_loss_bands. The default preserves existing results. Use actual frames without padding. Short signals may spread across bands.
- JA · どちらの帯域解析でも `include_levels=True` を指定すると、選択範囲・各測定点・検出区間の絶対レベルを比較できます。stereo_loss_bands ではモノラル解析も有効になります。既定の戻り値は従来どおりです。ゼロ埋めを除いた実フレーム数を使います。短い音は複数帯域に広がることがあります。
- ES · Active `include_levels=True` en ambas funciones para comparar niveles absolutos por selección, punto o intervalo. En stereo_loss_bands activa también el análisis mono. La salida predeterminada se conserva. Se excluye el relleno. Las señales breves pueden repartirse entre bandas.
- ZH · 两个函数均可设置 `include_levels=True` 来比较选区、各测量点及检出区间的绝对电平。stereo_loss_bands 同时启用单声道分析。默认输出不变。按实际帧数计算，不含补零。短音可能分散到多个频带。

```text
levels.input    E = (E(L) + E(R)) / 2
levels.mid      E = E((L + R) / 2)
levels.side     E = E((L − R) / 2)
rms = √(E × sampleRate / actualFrames)       E in FS² s
dbfs = 20 × log10(rms)                       1 FS RMS → 0 dBFS
```

| Scope / 対象 / Ámbito / 范围 | Result / 結果 / Resultado / 结果 |
|---|---|
| report, bands[i], points[j], points[j].bands[i] | levels.{input, mid, side}.{rms, dbfs} |
| Empty / 空範囲 / Vacío / 空选区 | levels = null |
| Zero / 無音 / Silencio / 静音 | rms = 0, dbfs = null |
| include_levels | bool · otherwise ValueError |

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"levels.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<hh", 16384, 16384)*1025)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     blocks_per_point=1, include_levels=True)
    full, tail = report["points"]
    assert tail["frames"] == [1024, 1025]
    for point in (full, tail):
        assert math.isclose(point["levels"]["mid"]["dbfs"], -6.02059991328)
        assert point["levels"]["side"]["dbfs"] is None
    assert full["bands"][0]["levels"]["input"]["rms"] == .5
```

## Left and right / 左右チャンネル / Izquierda y derecha / 左右声道

- EN · Set `include_channels=True` on either band function to locate a one-sided signal. It enables levels and mono analysis and adds two direct FFTs per block. The default leaves the output unchanged.
- JA · 左右どちらの帯域に音があるかを調べるには、どちらの帯域解析でも `include_channels=True` を指定します。レベル測定とモノラル解析も有効になり、1ブロックごとに左右のFFTを2回追加します。既定の出力は変わりません。
- ES · Use `include_channels=True` en cualquiera de las dos funciones para localizar señales de un solo canal. Activa los niveles y el análisis mono y añade dos FFT por bloque. La salida predeterminada se conserva.
- ZH · 在任一频带函数中设置 `include_channels=True` 可定位单侧信号，同时启用电平和单声道分析。每块增加两次独立FFT。默认输出保持不变。

| Scope / 対象 / Ámbito / 范围 | Result / 結果 / Resultado / 结果 |
|---|---|
| report, bands[i], points[j], points[j].bands[i] | channelEnergy.{left, right} (FS² s), levels.{left, right}.{rms, dbfs} |
| Empty / 空範囲 / Vacío / 空选区 | levels = null · no channelEnergy |
| Silent channel / 無音チャンネル / Canal silencioso / 静音声道 | rms = 0 · dbfs = null |
| include_channels | bool · otherwise ValueError |

```text
48000 Hz · 1024 frames · RMS dBFS
             0–250 Hz      250–4000 Hz     4000–24000 Hz
L (DC)        −6.02            —                 —
R (Nyquist)     —              —              −12.04
```

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"channels.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<4h", 16384, 8192, 16384, -8192)*512)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     include_channels=True)
    low, gap, high = [b["levels"] for b in report["bands"]]
    assert math.isclose(low["left"]["dbfs"], -6.02059991328)
    assert math.isclose(high["right"]["dbfs"], -12.04119982656)
    assert low["right"]["dbfs"] is high["left"]["dbfs"] is None
    assert gap["left"]["rms"] == gap["right"]["rms"] == 0
```

## Energy balance / 左右バランス / Balance de energía / 左右能量平衡

- EN · Set `include_balance=True` on either band function to compare channels across the selection, interval, points and bands. This enables channel levels. Positive values indicate more energy on the right. Equal energy can occur even with complete mono cancellation.
- JA · どちらの帯域解析でも `include_balance=True` を指定すると左右のレベル測定が有効になり、選択範囲・検出区間・測定点・各帯域の左右差を比較できます。正は右側のエネルギーが大きい場合です。逆相でモノラル化すると完全に消える音も、左右のエネルギーが等しければ中央を示します。
- ES · Use `include_balance=True` para activar niveles por canal y comparar la selección, los intervalos, los puntos y las bandas. Los valores positivos indican mayor energía a la derecha. Puede haber equilibrio incluso con cancelación mono total.
- ZH · 两个函数均可用 `include_balance=True` 启用左右电平并比较选区、检出区间、测量点和各频带。正值表示右侧能量较大。即使混为单声道时完全抵消，左右能量也可能相等。

```text
L = channelEnergy.left         R = channelEnergy.right
channelBalance.balance = (R − L) / (R + L)
channelBalance.rightMinusLeftDb = 10 × log10(R / L)
left −1  ──────────  0  ──────────  +1 right
```

| channelBalance.status | balance | rightMinusLeftDb |
|---|---|---|
| measured | −1 … +1 | dB |
| left-only | −1 | null |
| right-only | +1 | null |
| silent | null | null |

`include_balance` · bool (default False) · invalid → ValueError · empty selection → `channelBalance = null`

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"balance.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<hh", 8192, 16384)*1024)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     include_balance=True)
    low = report["bands"][0]["channelBalance"]
    assert math.isclose(low["balance"], .6)
    assert math.isclose(low["rightMinusLeftDb"], 6.02059991328)
    assert report["bands"][1]["channelBalance"]["status"] == "silent"
```

## Zero-lag correlation / 時間差ゼロの左右相関 / Correlación sin retardo / 零延迟相关性

- EN · Set `include_correlation=True` on either band function to distinguish matching and inverted waveforms at equal balance. This enables channel levels and balance. DC is included. There is no time shift or mean subtraction. Weak bands can be sensitive to spectral leakage.
- JA · どちらの帯域解析でも `include_correlation=True` を指定すると、左右バランスが同じ音の同相と逆相を区別できます。左右レベルとバランスも取得できます。直流を含め、時間をずらしたり平均を引いたりせずに計算します。微弱な帯域では他の帯域からの漏れに注意してください。
- ES · Active `include_correlation=True` para distinguir señales iguales e invertidas con el mismo balance. Incluye niveles y balance, sin desplazar las señales ni restar la media. La fuga espectral puede afectar a bandas débiles.
- ZH · 两个函数均可用 `include_correlation=True` 区分平衡相同的同相和反相信号，同时返回左右电平及平衡。保留直流，不移位、不减均值。弱频带容易受到频谱泄漏影响。

```text
report · bands[i] · points[j] · points[j].bands[i]
crossEnergy = Σ weight(k) × Re(L[k] × conj(R[k])) / (1024 × sampleRate)   FS² s
correlation = crossEnergy / √(channelEnergy.left × channelEnergy.right)
−1  opposite polarity           0  orthogonal           +1  same polarity
```

| Case / 状態 / Caso / 情况 | crossEnergy | correlation |
|---|---|---|
| Two active channels / 両側あり / Ambos activos / 双侧有信号 | signed | [−1, +1] |
| Either side silent / 片側以上が無音 / Algún canal en silencio / 任一侧静音 | 0 | null |
| Empty / 空範囲 / Vacío / 空选区 | null | null |

`include_correlation` · bool (default False) · invalid → ValueError

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"polarity.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<hh", 8192, 8192)*1024 + struct.pack("<hh", 4096, -4096)*1024)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     blocks_per_point=1, include_correlation=True)
    a, b = [p["bands"][0] for p in report["points"]]
    assert a["channelBalance"]["balance"] == b["channelBalance"]["balance"] == 0
    assert math.isclose(a["correlation"], 1) and math.isclose(b["correlation"], -1)
    assert math.isclose(report["correlation"], .6)
```

## Correlation level check / 相関のレベル判定 / Nivel de correlación / 相关性电平检查

- EN · Pass `correlation_floor_dbfs` to either band function to flag weak channels while keeping the raw correlation. This enables correlation analysis. The floor is a display criterion chosen by the host. It does not estimate confidence or noise.
- JA · どちらの帯域解析でも `correlation_floor_dbfs` を指定すると相関解析が有効になり、相関値を保持したまま微弱なチャンネルを識別できます。下限はホストが選ぶ表示の判断基準です。信頼度やノイズ量は推定しません。
- ES · Use `correlation_floor_dbfs` en ambas funciones para activar el análisis y marcar canales débiles conservando la correlación original. El anfitrión elige el umbral para la presentación. No estima confianza ni ruido.
- ZH · 任一频带函数指定 `correlation_floor_dbfs` 即启用相关分析，在保留原始相关值的同时标记微弱声道。下限由宿主选择，仅用于显示判断，不估算置信度或噪声。

```text
correlation_floor_dbfs = −60
left RMS       right RMS      correlation   correlationLevel.status
−6.02 dBFS     −90.31 dBFS       −1         below
−6.02 dBFS     −60.00 dBFS       −1         meets
−6.02 dBFS     silence           null       silent
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| correlation_floor_dbfs | None → disabled · one number or [left, right] (list/tuple) · finite dBFS ≤ 0 · invalid → ValueError |
| report.correlationFloorDbfs | {left, right} · RMS dBFS |
| report, bands[i], points[j], points[j].bands[i] | correlationLevel.{left, right, status} |
| left, right | silent if RMS = 0 · below if dbfs < floor · meets if dbfs ≥ floor |
| status | either silent → silent · otherwise either below → below · otherwise meets |
| Empty / 空範囲 / Vacío / 空选区 | status = unmeasured · left = right = null |

```python
import math, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"weak.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<hh", 16384, -1)*1024)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     correlation_floor_dbfs=(-60, -60))
    low = report["bands"][0]
    assert math.isclose(low["correlation"], -1)
    assert low["correlationLevel"] == dict(status="below", left="meets", right="below")
    assert report["bands"][1]["correlationLevel"]["status"] == "silent"
```

## Negative intervals / 負の相関が続く区間 / Intervalos negativos / 负相关区间

- EN · To review sustained negative correlation, set `below_correlation` on stereo_selection_bands. Supply a point size and RMS floor. Only consecutive points with both channels meeting the floor and correlation strictly below the threshold join within each band. Boundaries follow points. No edit is applied.
- JA · stereo_selection_bands の `below_correlation` に閾値を指定し、測定間隔とRMS下限を設定します。左右とも下限以上で、相関が閾値を下回る測定点だけを帯域ごとに連結します。区間の境界は測定点単位です。検出による自動編集は行いません。
- ES · En stereo_selection_bands, indique `below_correlation`, el tamaño del punto y el mínimo RMS. Se unen por banda los puntos consecutivos con ambos canales al menos en el mínimo y correlación estrictamente inferior al umbral. Los límites siguen los puntos. No se edita el audio.
- ZH · 在 stereo_selection_bands 中指定 `below_correlation`、测量间隔及RMS下限。各频带仅合并左右均达到下限且相关值严格低于阈值的连续测量点。区间边界按测量点划分，不自动编辑。

```text
frames          0         1024      2048      3072      4096      5120
low band        [   −1    |   −1    )[ silent )[   −1    |   −1    )
pointRange      [0, 2)                         [3, 5)
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| below_correlation → belowCorrelation | None → disabled · [−1, 0] · requires blocks_per_point and correlation_floor_dbfs |
| min_duration_ms → minDurationMs | [0, 2147483647] ms · nonzero requires below_correlation |
| minDurationFrames | ceil(minDurationMs × sampleRate / 1000) |
| correlationIntervals | ordered by startFrame then bandIndex · [] if none |
| bandIndex | zero-based index into bands |
| frames, pointRange | [start, end) source frames · [first, stop) point indices |
| minCorrelation, minPoint | minimum value and first corresponding point index |
| sourceTicks | endpoint map as in points · score supplied → both endpoints |
| ValueError | Missing options or invalid bounds / 設定不足・範囲外 / Faltan opciones o límites inválidos / 缺少参数或超出范围 |

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"runs.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        signal = struct.pack("<hh", 8192, -8192)*2048
        w.writeframes(signal + bytes(4096) + signal)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     blocks_per_point=1, correlation_floor_dbfs=-60,
                                     below_correlation=-.5, min_duration_ms=40)
    runs = report["correlationIntervals"]
    assert [(r["bandIndex"], r["frames"]) for r in runs] == [(0, [0, 2048]), (0, [3072, 5120])]
```

## Overlapping bands / 帯域間の重なり / Bandas superpuestas / 频带重叠

- EN · Use `group_intervals=True` to review connected intervals after the per-band duration filter. Touching endpoints stay separate. Singletons are retained. Only `overlaps` identifies simultaneous detections. A new span starts when the active set changes.
- JA · `group_intervals=True` を指定すると、帯域ごとの最短時間判定後に、重なりでつながる区間をまとめます。端が接するだけの区間は分け、単独の区間も残します。複数帯域の同時検出範囲は `overlaps` で確認できます。検出帯域の組み合わせが変わるたびに範囲を分けます。
- ES · Use `group_intervals=True` para agrupar intervalos conectados tras filtrar la duración por banda. Se separan los que solo se tocan y se conservan los aislados. `overlaps` indica la coincidencia simultánea y se divide al cambiar las bandas activas.
- ZH · 指定 `group_intervals=True` 后，先按频带过滤持续时间，再合并重叠相连的区间。仅端点相接时保持分开，保留单独区间。`overlaps` 标明同时检出的范围，活动频带组合变化时分段。

```text
point              0    1    2    3    4
low                ×    ×
mid                     ×    ×    ×
high                              ×    ×
active bands       1    2    1    2    1
group [0, 5)       overlaps [1, 2), [3, 4)    maxSimultaneousBands = 2
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| group_intervals | bool · False → omitted · True requires below_correlation · invalid → ValueError |
| correlationGroups | source order · [] if no surviving intervals |
| bandIndices | sorted unique indices into bands |
| maxSimultaneousBands | peak count within group · 1 for a singleton |
| overlaps | spans with ≥ 2 active bands and unchanged interval membership |
| group / overlap | frames, pointRange, sourceTicks as for correlationIntervals |
| intervalIndices | zero-based references into the same report's correlationIntervals, including minCorrelation and minPoint |

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"overlap.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        for active in ({0}, {0, 1}, {1}, {1, 2}, {2}):
            a, b, c = [-1 if i in active else 1 for i in range(3)]
            cycle = [(1, 1), (0, -1), (-1, 1), (0, -1)]
            w.writeframes(b"".join(struct.pack("<hh", 4096*(1+x+y), 4096*(a+b*x+c*y))
                                   for x, y in cycle)*256)
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     splits_hz=(4000, 16000), blocks_per_point=1,
                                     correlation_floor_dbfs=-60, below_correlation=-.5,
                                     group_intervals=True)
    group, = report["correlationGroups"]
    assert group["maxSimultaneousBands"] == 2
    assert [s["pointRange"] for s in group["overlaps"]] == [[1, 2], [3, 4]]
    assert [report["correlationIntervals"][i]["bandIndex"] for i in group["intervalIndices"]] == [0, 1, 2]
```

## Simultaneous duration / 同時検出時間 / Duración simultánea / 同时检出时长

- EN · Set `min_simultaneous_bands` to count each source frame once when at least that many bands qualify after per-band filtering. Adjacent qualifying spans stay continuous even if membership changes. A count of zero active bands includes silent or excluded points.
- JA · `min_simultaneous_bands` に同時検出の最小帯域数を指定します。帯域別の絞り込み後、条件を満たすフレームを1回ずつ数えます。帯域の組み合わせが変わっても、条件を満たす範囲が連続する限り継続時間を合算します。検出帯域数ゼロには無音や判定対象外の点も含みます。
- ES · Indique `min_simultaneous_bands` para contar cada cuadro una sola vez si alcanza el mínimo tras filtrar por banda. Se unen tramos contiguos aunque cambien las bandas. Cero bandas incluye puntos silenciosos o excluidos.
- ZH · 用 `min_simultaneous_bands` 指定最少同时检出频带数。逐频带筛选后，每个达标帧只计一次。只要连续达标，即使频带组合改变也保持连续。零频带包含静音和排除的测量点。

```text
active bands          0      2      3      2      1      3      3
source frames      1024   1024   1024   1024   1024   1024      1
minimum 2                 [     3072        )        [   1025    )   4097
minimum 3                        [1024)              [   1025    )   2049
```

| simultaneousDuration | Contract / 仕様 / Contrato / 约定 |
|---|---|
| min_simultaneous_bands → minBands | None → omitted · integer 2…number of configured bands · requires group_intervals=True · invalid → ValueError |
| framesByBandCount[k] | source frames with exactly k active bands · sum = end − start |
| framesByGroup[i] | qualifying frames in correlationGroups[i] |
| totalFrames, totalMs | Σ framesByGroup · 1000 × totalFrames / sampleRate |
| ranges | continuous qualifying frames · frames, pointRange, frameCount, sourceTicks |
| longestIndex | first longest range index · null if ranges = [] |

```python
import struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"duration.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(bytes(4096) + struct.pack("<hh", 16384, -16384))
    saved = measure_stereo_selection(path)
    report = stereo_selection_bands(path, saved, expected_result_id=saved["resultId"],
                                     blocks_per_point=1, correlation_floor_dbfs=-80,
                                     below_correlation=0, group_intervals=True,
                                     min_simultaneous_bands=2)
    duration = report["simultaneousDuration"]
    assert duration["framesByBandCount"] == [1024, 0, 0, 1]
    assert duration["totalFrames"] == 1
    assert duration["ranges"][duration["longestIndex"]]["frames"] == [1024, 1025]
```

## Saved band history / 帯域別履歴の再判定 / Reevaluar el historial / 频带历史复判

`refilter_band_history(saved, *, expected_history_id, current_source_id, correlation_floor_dbfs=None, below_correlation=None, min_duration_ms=0, group_intervals=False, min_simultaneous_bands=None) -> dict`

- EN · To compare detection settings without file reads or FFTs, request `pin_history=True` with blocks_per_point. This enables correlation. Keep historyId separately and pass the active source ID. Replace all settings on each call. Omitted options reset. Invalidate the pin on audio, score or placement changes. New band edges or point size require fresh measurements.
- JA · ファイル読込やFFTなしで検出条件を比較するには、最初の測定で blocks_per_point と `pin_history=True` を指定し、相関解析を有効にします。historyId を別に保持し、現在の音源IDとともに渡します。毎回すべての検出条件を指定してください。省略した条件は初期値に戻ります。音源・スコア・配置の変更時はホスト側で履歴IDを無効化します。帯域境界や測定間隔の変更には再測定が必要です。
- ES · Para comparar ajustes sin leer archivos ni repetir FFT, use blocks_per_point y `pin_history=True`. Se activa la correlación. Guarde historyId por separado y pase el ID de la fuente activa. Los ajustes omitidos vuelven al valor inicial. Invalide el ID si cambia el audio, documento o posición. Cambiar bandas o paso requiere medir de nuevo.
- ZH · 首次测量指定 blocks_per_point 和 `pin_history=True` 开启相关分析，即可在不读取文件或重做FFT的情况下比较检测条件。单独保留 historyId 并传入当前音源ID。每次重新指定条件，省略项恢复默认。音源、乐曲或位置改变时由宿主使旧标识失效。更改频带边界或时间步长须重新测量。

```text
stereo_selection_bands(pin_history=True) → historyId A + splitsHz + points
refilter_band_history(A, settings)        → historyId B + same points with new level flags
refilter_band_history(B)                  → unfiltered measurements
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| pin_history | bool · False → unchanged contract · True requires blocks_per_point |
| resultId / sourceId | original selection ID / WAV SHA-256 |
| historyId | analysis.identity(report excluding historyId) · includes settings and decisions |
| splitsHz | fixed list of band boundaries in Hz |
| saved | pinned report or JSON round trip · input preserved |
| ValueError | Missing or stale pin, changed report, invalid options / ID不一致・履歴変更・設定不正 / ID obsoleto, cambios o ajustes inválidos / 标识失效、历史变更或设置无效 |

```python
import json, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands, refilter_band_history

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"history.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(struct.pack("<hh", 8192, -8192)*2048)
    selection = measure_stereo_selection(path)
    source = selection["sourceId"]
    args = dict(expected_result_id=selection["resultId"], blocks_per_point=1, pin_history=True)
    original = stereo_selection_bands(path, selection, **args)
    pin = original["historyId"]
    saved = json.loads(json.dumps(original, allow_nan=False))
    settings = dict(correlation_floor_dbfs=-60, below_correlation=-.5, min_duration_ms=40)
    direct = stereo_selection_bands(path, selection, **args, **settings)

# The temporary WAV is gone.
review = refilter_band_history(saved, expected_history_id=pin, current_source_id=source, **settings)
assert review == direct
assert review["correlationIntervals"][0]["frames"] == [0, 2048]
assert "correlationIntervals" not in saved
```

## Compare simultaneous ranges / 同時検出区間の試聴 / Escucha de coincidencias / 同时检出区间试听

`audition_band_ranges(wav, saved, *, expected_history_id, requests) -> list[dict]`

- EN · Select indices from `simultaneousDuration.ranges` in a pinned or refiltered history. Keep the active history ID separately. One verified WAV read supplies full-band original stereo and synchronized mono. No FFT, score read or playback. Invalidate the ID on placement or score changes.
- JA · 保存時または再判定後の `simultaneousDuration.ranges` から試聴する区間の番号を選びます。有効な履歴IDを別途保持し、配置やスコアを変更したら無効化します。WAVを1回読み込んで照合し、全帯域の原音とモノラル音声を同じ範囲で返します。FFT、スコアの再読込、再生は行いません。
- ES · Seleccione índices de `simultaneousDuration.ranges` del historial guardado o reevaluado. Conserve el ID activo por separado e invalídelo al cambiar el documento o la posición. Una lectura verificada del WAV entrega el estéreo original de banda completa y el mono sincronizado. Sin FFT, lectura del documento ni reproducción.
- ZH · 从保存或复判后的 `simultaneousDuration.ranges` 选择区间编号。单独保存当前历史标识，位置或乐曲变更后使其失效。读取并核对一次WAV，返回全频带原始立体声及同步单声道。不执行FFT、不重读乐曲、不播放。

```text
frames          0       1024                3072       4096
range                   [===================)
pre / post           128                     256
stereo & mono        [896                       3328)
```

| Field / 項目 / Campo / 字段 | Contract / 仕様 / Contrato / 约定 |
|---|---|
| requests | 1…4096 × (rangeIndex, pre_frames, post_frames) · list/tuple · ordered · repeats allowed |
| historyId, resultId, minBands | active history, original selection, simultaneous band threshold |
| rangeIndex, range | zero-based · copy of the detection with original frames and sourceTicks |
| stereo, mono | same PCM and clipped context rules as audition_stereo_interval · 128 MiB total output PCM |
| ValueError | Missing ranges, stale WAV or history, invalid request or excess PCM / 区間なし、音源・履歴不一致、指定不正、容量超過 / Sin rangos, WAV o historial obsoleto, solicitud inválida o exceso de PCM / 无区间、音源或历史失效、请求无效或超出容量 |

```python
import json, struct, tempfile, wave
from pathlib import Path
from stereo_selection import measure_stereo_selection, stereo_selection_bands, audition_band_ranges

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp)/"review.wav"
    signal = struct.pack("<4h", 12288, -6144, 4096, -2048)*1024
    raw = bytes(4096) + signal + bytes(4096)
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    selection = measure_stereo_selection(path)
    report = stereo_selection_bands(path, selection, expected_result_id=selection["resultId"],
                                     blocks_per_point=1, pin_history=True, correlation_floor_dbfs=-60,
                                     below_correlation=-.5, group_intervals=True, min_simultaneous_bands=2)
    pin = report["historyId"]
    saved = json.loads(json.dumps(report))
    pair, = audition_band_ranges(path, saved, expected_history_id=pin, requests=[(0, 128, 256)])
    assert pair["range"]["frames"] == [1024, 3072]
    assert pair["stereo"]["frames"] == pair["mono"]["frames"] == [896, 3328]
    assert pair["stereo"]["pcm"] == raw[896*4:3328*4]
    assert struct.unpack_from("<f", pair["mono"]["pcm"], 128*4)[0] == 3072/32768
```

## Band marker proposals / 帯域マーカー候補 / Propuestas de marcadores / 频带标记候选

`propose_band_markers(wav, saved, score, *, expected_history_id, origin) -> dict`

- EN · Keep the history ID separately. Reuse the original WAV, score and frame-zero tick. A mismatch raises `ValueError`. Each simultaneous range gives one read-only candidate with exact ticks and local minima per active band. No matches gives an empty list.
- JA · 履歴IDを別途保管し、元のWAV、スコア、先頭フレームのTickを指定します。不一致は `ValueError` です。同時検出区間ごとに正確な時刻と帯域別の最低相関値を持つ候補を返します。該当なしは空配列で、編集は行いません。
- ES · Guarde el ID del historial por separado. Use el WAV, el archivo de partitura y el tick inicial originales. Las discrepancias producen `ValueError`. Cada coincidencia genera una propuesta con tiempos exactos y mínimos locales por banda. Sin coincidencias la lista queda vacía. No se edita.
- ZH · 单独保存历史标识，使用原始WAV、曲谱和首帧Tick。不一致时抛出 `ValueError`。每个同时检出区间返回一个候选，含精确时间和各频带的局部最低相关值。无匹配时返回空列表，不执行编辑。

```text
stereo-band-markers/1
[1024,1025) frames → [512/25,41/2) Source Tick
  candidates[0].rangeIndex → audition_band_ranges
  evidence[] → bands[] → minPoint, minCorrelation, leftDbfs, rightDbfs
  confidence = null
```

```python
import tempfile, struct, wave
from pathlib import Path
from fixture import generate
from stereo_selection import measure_stereo_selection, stereo_selection_bands
from onset_ms_markers import propose_band_markers

with tempfile.TemporaryDirectory() as tmp:
    folder = Path(tmp)/"guide"
    generate(folder, 48000)
    score, path = folder/"guide.ostf", folder/"test.wav"
    with wave.open(str(path), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(bytes(4096)+struct.pack("<hh", 16384, -16384))
    selection = measure_stereo_selection(path, score=score, origin=0)
    report = stereo_selection_bands(path, selection, expected_result_id=selection["resultId"],
                                    blocks_per_point=1, pin_history=True, correlation_floor_dbfs=-80,
                                    below_correlation=0, group_intervals=True, min_simultaneous_bands=2)
    pin = report["historyId"]
    proposal = propose_band_markers(path, report, score, origin=0, expected_history_id=pin)
    candidate, = proposal["candidates"]
    import json
    from onset_ms_markers import audition_band_markers
    proposal_pin = proposal["proposalId"]
    saved = json.loads(json.dumps(proposal))
    pair, = audition_band_markers(path, report, score, saved, expected_history_id=pin,
                                  expected_proposal_id=proposal_pin, origin=0,
                                  requests=[(candidate["id"], 8, 8)])
    assert pair["stereo"]["frames"] == pair["mono"]["frames"] == [1016, 1025]
    assert pair["marker"] == candidate["marker"]
    assert candidate["marker"]["frames"] == [1024, 1025]
    assert candidate["marker"]["sourceTicks"] == [["512", "25"], ["41", "2"]]
```

### Audition by ID / 候補IDで試聴用PCMを取得 / Escucha por ID / 按标识提取试听PCM

`audition_band_markers(wav, saved, score, proposal, *, expected_history_id, expected_proposal_id, origin, requests) -> list[dict]`

`requests = [(candidateId, preFrames, postFrames), ...]` · 1–4096 · ≤128 MiB PCM

- EN · Keep both IDs independently of the saved history and proposal. The example above adds eight frames on each side, clipped to the processed range. Full-band stereo and mono follow request order, including repeats. A stale proposal, unknown ID or excess size raises `ValueError` for the whole batch.
- JA · 履歴と提案のIDは保存データと別に保管します。上例では前後8フレームを処理済み範囲内で追加します。全帯域の原音とモノラルPCMを重複も含めて指定順に返します。提案の不一致、未知のID、容量超過は全件 `ValueError` です。
- ES · Conserve ambos ID aparte del historial y la propuesta. El ejemplo añade ocho cuadros por lado dentro del rango procesado. El PCM estéreo y mono de banda completa conserva el orden y las repeticiones. Una discrepancia, un ID desconocido o exceso de tamaño causa `ValueError` para todo el lote.
- ZH · 历史与提案的标识应另存。上例在已处理区间内前后各扩展八帧。按请求顺序返回全频带立体声和单声道PCM，允许重复。提案不一致、未知标识或超限会使整批请求抛出 `ValueError`。

```sh
cd examples/sdk/audio-analysis
python -m unittest test_stereo_selection
```

### Two impulses · 2つのインパルス · Dos impulsos · 双脉冲

[test_channel_bands_two_impulse_reference](test_stereo_selection.py) · 44.1/48 kHz · PCM16/24

```text
                 0                 d
L                A                 B
R                A                −B
|X[k]|² = A² + B² ± 2AB cos(2πkd/1024)   L (+)   R (−)
bins [0,1) [1,37) [37,38) [38,256) [256,512) [512,513)
```

- EN · Both channels have equal total power but different spectra. Check six bands against the formula, doubling only interior bins. Use 1024 and 73 actual frames for the two points.
- JA · 左右の総パワーが同じでも周波数分布は異なります。直流とナイキスト以外を2倍し、6帯域を式と照合します。各点の実フレーム数は1024と73です。
- ES · Ambos canales tienen igual potencia total y espectros distintos. Se comprueban seis bandas con la fórmula, duplicando solo los bins interiores. Los puntos contienen 1024 y 73 muestras por canal.
- ZH · 左右声道总功率相同，频谱不同。按公式核对六个频带，仅将直流和奈奎斯特以外的频点加倍。两段实际长度为1024帧和73帧。
