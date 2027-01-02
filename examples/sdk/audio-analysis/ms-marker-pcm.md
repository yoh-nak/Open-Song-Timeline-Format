# Marker PCM / 候補IDで試聴 / PCM por marcador / 标记回听

[Markers](ms-markers.md) · [Source](onset_ms_markers.py) · [Tests](test_onset_ms_marker_pcm.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
48000 Hz     1952   2079                  6175    6686
marker               [---------------------)
audition      [------------------------------------)
PCM16 stereo  4734 frames × 4 bytes = 18936 bytes
```

- EN · Select a warning by candidate ID after sorting the display. Keep the original proposal intact. The returned PCM includes context while the marker retains its own bounds. Changed placement, audio or settings invalidate the selection.
- JA · 表示を並べ替えても元の提案は変更せず、警告の候補IDを指定します。マーカーの範囲を保ったまま、前後の余白を含むPCMを取得できます。配置・音声・解析条件が変わると古い選択は無効です。
- ES · Tras ordenar la vista, elija el aviso por ID y conserve la propuesta intacta. El PCM incluye contexto y el marcador mantiene sus límites. Cambiar la posición, el audio o los ajustes invalida la selección.
- ZH · 显示排序后，按候选ID选择警告，保留原始提案。PCM包含前后音频，标记范围保持不变。位置、音频或分析条件变化时，旧选择失效。

`audition_marker(wav, record, score, proposal, candidate_id, *, origin, expected_proposal_id=None) -> dict`

Use the [original review and placement](ms-ticks.md) and complete stereo-review-markers/1 proposal. origin is the Source Tick at WAV frame zero. Optionally pin an independently saved proposalId. The offline replay checks the entire proposal and extracts from the same WAV snapshot. A stale proposal, mismatched pin or unknown ID raises ValueError. Content IDs do not authenticate the sender.

Returns candidateId, proposalId, reviewId, mappingId, marker, audition (both with half-open source frames and exact sourceTicks), and clip with interleaved little-endian PCM bytes in clip["pcm"]. Keep binary data outside the JSON proposal. Windows x64 Python 3.12.16 · synthetic stereo PCM16/24 at 44100/48000 Hz · no playback, DAW, edits or SDK export.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from fixture import generate
from test_onset_ms_pcm import fixture
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, audition_marker

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"take.wav"
    raw = fixture(wav, 48000, 2)
    record = review_record(wav, 500, 2, start=31, windows=1, pre_frames=127, post_frames=511)
    proposal = propose_markers(wav, record, score, origin=360)
    candidate, = proposal["candidates"]
    result = audition_marker(wav, record, score, proposal, candidate["id"], origin=360)
    assert result["marker"]["frames"] == [2079, 6175]
    assert result["clip"]["pcm"] == raw[1952*4:6686*4]
```

## Batch / 一括取得 / Lote / 批量提取

`audition_markers(wav, record, score, proposal, candidate_ids, *, origin, expected_proposal_id=None, max_pcm_bytes=64 << 20) -> list[dict]`

- EN · Compare several alerts with one replay. Supply a nonempty list or tuple of unique IDs. Results use the single-selection format in request order. Duplicate, unknown or stale IDs and budget errors raise ValueError before extraction. No partial return.
- JA · 複数の警告を1回の再解析で比較できます。重複のない候補IDを空でないリストまたはタプルで渡すと、単体取得と同じ形式で指定順に返します。重複・不明・古いIDや容量超過は切り出す前にValueErrorとなり、一部だけを返すことはありません。
- ES · Una sola revisión devuelve los resultados individuales en el orden solicitado. Use una lista o tupla no vacía de ID únicos. Un ID repetido, desconocido u obsoleto o un exceso de bytes provoca ValueError antes de la extracción. Sin resultados parciales.
- ZH · 一次复核按选择顺序返回单项结果。传入非空列表或元组，ID必须唯一。重复、未知、过期ID或超出容量会在提取前引发ValueError，不返回部分结果。

max_pcm_bytes ∈ [1, 67108864] · integer · returned PCM only / 仅返回的PCM / 返却PCMのみ / solo PCM devuelto.
Overlaps count per clip / 重なりは各クリップに算入 / Las zonas comunes cuentan por clip / 重叠部分逐段计入。

```text
48 kHz PCM16 L/R
A  [0             6144)
B            [4096           10240)
[B, A] → 2 × 6144 × 4 = 49152 bytes
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, audition_markers

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    results = audition_markers(wav, record, score, proposal, [b["id"], a["id"]],
                               origin=360, max_pcm_bytes=49152)
    assert [r["clip"]["pcm"] for r in results] == [raw[4096*4:], raw[:6144*4]]
```

## Waveform / 波形 / Forma de onda / 波形摘要

`marker_waveforms(wav, record, score, proposal, candidate_ids, *, origin, frames_per_window, expected_proposal_id=None) -> list[dict]`

- EN · Draw the signed envelope of each audition in selection order. Use the earliest absolute WAV frame for tied extrema. A short final window keeps its actual width.
- JA · 試聴区間ごとに左右の波形の上下端を選択順に取得します。同じ極値が続く場合は元WAVで最初のフレームを返します。末尾の短い窓は実際の長さで描画します。
- ES · Dibuje los extremos con signo de cada canal en el orden solicitado. En caso de empate se usa el primer fotograma absoluto del WAV. La última ventana conserva su longitud real.
- ZH · 按选择顺序获取每个回听区间左右声道的带符号极值。极值重复时返回原始WAV中首次出现的帧。末窗保留实际长度。

Same IDs, replay and placement rules as the PCM batch. Each result retains candidateId, proposalId, mappingId, reviewId, marker and audition. It includes sourceId, sampleRate, sampleBits, layout, framesPerWindow and windows without clip bytes. No PCM export budget applies. Integer frames_per_window from 1 to 2147483647. Invalid size or more than 4096 windows across the batch raises ValueError. Count overlapping clips separately.

Windows begin at each audition start. startFrame is absolute, frames is the actual count, end exclusive. L/R arrays minLinear and maxLinear use signed PCM divided by 2^(sampleBits−1). minFrame and maxFrame are absolute sample positions. peakLinear is the larger absolute magnitude, following Portable DSP inspect conventions. These are sample extrema, unsuitable for True Peak or reconstructing phase. No additional tick rounding.

```text
48 kHz   1952                              6052    6686
         [            4100 frames           )[ 634 )
         |----- audition including context --------|
```

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from fixture import generate
from test_onset_ms_pcm import fixture
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_waveforms

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"take.wav"
    raw = fixture(wav, 48000, 2)
    record = review_record(wav, 500, 2, start=31, windows=1, pre_frames=127, post_frames=511)
    proposal = propose_markers(wav, record, score, origin=360)
    candidate, = proposal["candidates"]
    view, = marker_waveforms(wav, record, score, proposal, [candidate["id"]],
                             origin=360, frames_per_window=4100)
    assert [(w["startFrame"], w["frames"]) for w in view["windows"]] == [(1952, 4100), (6052, 634)]
    for w in view["windows"]:
        for ch, frame in enumerate(w["minFrame"]):
            pos = (frame*2+ch)*2
            assert int.from_bytes(raw[pos:pos+2], "little", signed=True)/32768 == w["minLinear"][ch]
```

## Zoom out / 縮小表示 / Reducir escala / 缩小显示

`coarsen_marker_waveform(view, *, frames_per_window) -> dict`

- EN · Merge one trusted marker_waveforms result without reading audio. The new width must be an integer multiple of the current width. Keep the fine view for zooming back in.
- JA · marker_waveforms が返した1候補分の波形を、音声を再読込せずに統合します。新しい窓幅は現在の窓幅の正の整数倍です。再拡大用に元の細かい波形を保持してください。
- ES · Combine las ventanas de un resultado fiable de marker_waveforms sin leer el audio. El ancho debe ser múltiplo entero positivo del actual. Conserve la vista fina para ampliar.
- ZH · 无需再次读取音频即可合并 marker_waveforms 返回的单个可信候选视图。新窗口宽度须为当前宽度的正整数倍。请保留精细视图以便重新放大。

```text
WAV frames       1952                           6052       6686
41 frames          [       100 windows           )[15 + 19f)
410 frames         [        10 windows           )[410 +224)
4100 frames        [          4100               )[   634  )
```

Input and output share the waveform format. Each output window keeps the earliest original frame for each tied extreme. The final window covers only available samples. IDs, marker, audition and Source Tick endpoints are copied unchanged. No mutation, cross-candidate merging or new time mapping. ValueError for invalid widths (including values above 2147483647), gaps, incomplete coverage or inconsistent extrema. This checks window structure only. Refresh with marker_waveforms when the source, score, placement or settings change.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
from fixture import generate
from test_onset_ms_pcm import fixture
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_waveforms, coarsen_marker_waveform

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"take.wav"
    raw = fixture(wav, 48000, 2)
    record = review_record(wav, 500, 2, start=31, windows=1, pre_frames=127, post_frames=511)
    proposal = propose_markers(wav, record, score, origin=360)
    candidate, = proposal["candidates"]
    args = wav, record, score, proposal, [candidate["id"]]
    fine, = marker_waveforms(*args, origin=360, frames_per_window=41)
    medium = coarsen_marker_waveform(fine, frames_per_window=410)
    coarse = coarsen_marker_waveform(medium, frames_per_window=4100)
    # Independent replay for comparison only.
    direct, = marker_waveforms(*args, origin=360, frames_per_window=4100)
    assert coarse == direct
    assert [len(v["windows"]) for v in (fine, medium, coarse)] == [116, 12, 2]
    assert [w["frames"] for w in coarse["windows"]] == [4100, 634]
```

## Recheck saved views / 保存波形の再照合 / Verificar vistas guardadas / 复核已保存波形

`recheck_marker_waveforms(wav, record, score, proposal, candidate_ids, saved_views, *, origin, frames_per_window, expected_proposal_id=None) -> list[dict]`

- EN · Before reusing saved views, supply the current selection and width separately. One offline replay checks the full batch. Only fresh, matching results are returned.
- JA · 保存した波形を再利用するときは、現在の候補IDと窓幅を保存データとは別に指定します。オフラインで一括再解析し、全件一致した場合だけ再計算した波形を返します。
- ES · Indique la selección y el ancho actuales por separado. Un análisis sin conexión verifica todo el lote. Solo se devuelven resultados nuevos si todos coinciden.
- ZH · 复用已保存的波形前，单独指定当前候选ID和窗口宽度。离线批量重算一次，仅在全部匹配时返回新结果。

```text
 saved JSON (2 views)       current IDs + width
           |                        |
           +---- order and size ----+
                       |
 WAV + score + review + proposal → one replay → compare all fields
                                               | match → fresh views
                                               | error → no partial batch
```

saved_views is a nonempty JSON array from marker_waveforms or its per-view zoom results, with one common resolution and at most 4096 windows total. Supply the ordered IDs, origin and width used for the current display. Optionally pin a separately retained proposalId. A changed source (even outside the displayed interval), score bytes, placement, review conditions, selection or saved field raises ValueError. The comparison uses the reference host's sorted JSON identity, including number representation after parsing. Preserve floats without rounding. It does not authenticate a sender. Recheck once when loading, then use coarsen_marker_waveform for local zooms while inputs remain unchanged. No automatic edits or playback.

```python
import json
from onset_ms_markers import recheck_marker_waveforms
from pathlib import Path
from tempfile import TemporaryDirectory
from fixture import generate
from test_onset_ms_pcm import fixture
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_waveforms, coarsen_marker_waveform

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"take.wav"
    raw = fixture(wav, 48000, 2)
    record = review_record(wav, 500, 2, start=31, windows=1, pre_frames=127, post_frames=511)
    proposal = propose_markers(wav, record, score, origin=360)
    candidate, = proposal["candidates"]
    args = wav, record, score, proposal, [candidate["id"]]
    fine, = marker_waveforms(*args, origin=360, frames_per_window=41)
    medium = coarsen_marker_waveform(fine, frames_per_window=410)
    coarse = coarsen_marker_waveform(medium, frames_per_window=4100)
    saved = json.loads(json.dumps([coarse]))
    checked = recheck_marker_waveforms(*args, saved, origin=360, frames_per_window=4100,
                                       expected_proposal_id=proposal["proposalId"])
    assert checked == [coarse]
    saved[0]["windows"][0]["maxFrame"][0] += 1
    try:
        recheck_marker_waveforms(*args, saved, origin=360, frames_per_window=4100)
    except ValueError:
        pass
    else:
        raise AssertionError("Modified position accepted")
```

## Stereo scope / ステレオスコープ / Visor estéreo / 立体声示波

`marker_scope_points(wav, record, score, proposal, candidate_ids, *, origin, frames_per_window, expected_proposal_id=None) -> list[dict]`

- EN · Plot one simultaneous L/R pair per window. Use the earliest frame with the largest absolute sample in either channel. Smaller peaks may be omitted. Compute correlation from full audio.
- JA · 各窓で左右どちらかの絶対値が最大になる最初のフレームを選び、その瞬間の左右を1点として描画できます。小さいピークは省略されるため、相関の測定には元音声を使います。
- ES · Cada punto contiene L/R del primer fotograma con la máxima amplitud absoluta en cualquier canal de la ventana. Se pueden perder picos menores. Calcule la correlación con el audio completo.
- ZH · 每窗选择任一声道绝对值达到最大值的最早帧，返回该帧的左右采样对。较小峰值可能被省略。请用完整音频测量相关性。

```text
48 kHz PCM16    x = 12345 / 32768
B  [4096    5120                     10240)  →  (+x, +x)
A  [0       1024                      6144)  →  (+x, −x)
```

The same ordered IDs, replay checks, metadata and window widths as marker_waveforms apply. selection is first-absolute-channel-peak. Each entry in points includes startFrame and actual frames, absolute WAV sourceFrame and pairLinear [L, R] in signed full-scale units. Windows start at each audition boundary, including context. Silence selects the first frame. Width 1 returns every pair within the limit. Invalid width, stale selection or more than 4096 points across the batch raises ValueError. The points expose actual samples. They represent sample peaks only and do not preserve the distribution of the full signal. No GUI or realtime transport.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_scope_points

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    views = marker_scope_points(wav, record, score, proposal, [b["id"], a["id"]],
                                origin=360, frames_per_window=8192)
    points = [v["points"][0] for v in views]
    x = 12345/32768
    assert [p["sourceFrame"] for p in points] == [5120, 1024]
    assert [p["pairLinear"] for p in points] == [[x, x], [x, -x]]
```

## Stereo metrics / ステレオ測定 / Medición estéreo / 立体声测量

`marker_stereo_metrics(wav, record, score, proposal, candidate_ids, *, origin, frames_per_window, expected_proposal_id=None, include_mono=False) -> list[dict]`

- EN · Check mono compatibility on every frame of each audition, including context. A scope point can show a same-polarity peak while the window has negative correlation.
- JA · 試聴区間の前後の余白を含め、全フレームでモノラルにまとめたときの打ち消しを確認できます。表示用のピークが同極性でも、窓全体の相関が負になる場合があります。
- ES · Compruebe la compatibilidad mono en todos los fotogramas, incluido el contexto. El pico mostrado puede tener la misma polaridad en ambos canales aunque la correlación de la ventana sea negativa.
- ZH · 使用包含前后余量的全部帧检查单声道兼容性。显示的峰值可能左右同极性，但整个窗口的相关性仍为负。

```text
B [4096,10240)     5120     7168     9216       6144 frames
L                    +x       +x       +x
R                    +x       −x       −x
scope                ↑
correlation          (1 − 1 − 1) / 3 = −1/3
sidePowerFraction    2 / 3
```

Same ordered requests, replay checks and source metadata as marker_waveforms. measurement = stereo-rms-zero-lag-dc/1. Nonoverlapping rectangular windows begin at the audition start. startFrame is absolute and frames is the actual count, including a short tail. Invalid width, stale selection or over 4096 windows per batch raises ValueError. Offline Python only.

- leftRms, rightRms, midRms, sideRms are linear full-scale RMS using all samples. M = (L+R)/2 and S = (L−R)/2.
- correlation = Σ(LR)/√(ΣL² × ΣR²), bounded to [−1,1], including DC and zero lag. null when either channel has no energy. Zero is a measured value.
- sidePowerFraction = ΣS²/(ΣM²+ΣS²), dimensionless [0,1]. null for complete silence. A single active channel gives 0.5. This ratio alone does not identify the stereo image.

| L/R | correlation | sidePowerFraction |
|---|---:|---:|
| 0 / 0 | null | null |
| x / 0 | null | 0.5 |
| x / x | 1 | 0 |
| x / −x | −1 | 1 |

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_stereo_metrics

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    views = marker_stereo_metrics(wav, record, score, proposal, [b["id"], a["id"]],
                                  origin=360, frames_per_window=8192)
    for view in views:
        window, = view["windows"]
        assert window["frames"] == 6144
        assert abs(window["correlation"] + 1/3) < 1e-12
        assert abs(window["sidePowerFraction"] - 2/3) < 1e-12
```

## Combined auditions / 複数区間の集計 / Medición conjunta / 多段合并测量

`aggregate_marker_stereo(wav, record, score, proposal, candidate_ids, *, origin, expected_proposal_id=None, scope="audition", include_mono=False) -> dict`

- EN · Measure selected auditions together, including context. Count overlapping frames once and skip gaps. Combine sample energies and cross products before computing RMS and correlation.
- JA · 選択した試聴区間を前後の余白込みでまとめて測定します。重複は1回だけ数え、区間の隙間は除外します。各サンプルの二乗和と左右の積和を集計してからRMSと相関を求めます。
- ES · Mida las selecciones con su contexto. Cuente una sola vez los fotogramas compartidos y excluya los huecos. Acumule energías y productos cruzados antes de calcular RMS y correlación.
- ZH · 合并测量所选回听区间及其前后余量。重叠帧只计一次，跳过间隙。先累加平方和及左右乘积之和，再计算均方根和相关性。

```text
48 kHz       0          4096    6144         10240
A            [-------------------)              r = −1/3
B                        [---------------------) r = −1/3
A ∪ B        [---------------------------------) r = −3/5
             6144 + 6144 − 2048 = 10240 frames
```

Default aggregation = audition-union. candidateIds retain request order. ranges lists the sorted, disjoint half-open source frames and exact sourceTicks of each merged span. Adjacent spans join. frames counts unique samples per channel, excluding gaps. The result retains sourceId, sampleRate, sampleBits, layout, reviewId, mappingId and proposalId. The six measurement fields and null rules follow stereo-rms-zero-lag-dc/1 above. No averaging of individual correlations. The same offline replay and placement checks apply. Empty, duplicate, unknown or stale selections raise ValueError. No timeline edits.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, aggregate_marker_stereo

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    result = aggregate_marker_stereo(wav, record, score, proposal, [b["id"], a["id"]],
                                     origin=360, expected_proposal_id=proposal["proposalId"])
    assert result["frames"] == 10240
    assert [span["frames"] for span in result["ranges"]] == [[0, 10240]]
    assert abs(result["correlation"] + 3/5) < 1e-12
    assert abs(result["sidePowerFraction"] - 4/5) < 1e-12
```

## Compare context / 余白の影響 / Comparar el contexto / 比较上下文

- EN · Use scope="marker" to measure only the warning spans. Use scope="both" to compare those spans with the full auditions from the same verified WAV snapshot.
- JA · scope="marker" で警告区間だけを測定します。scope="both" では同じWAVを一度照合し、前後の余白を含む試聴区間と警告区間の両方を測定します。警告の境界は音の始まりや終わりを示すものではありません。
- ES · Use scope="marker" para medir solo los avisos y scope="both" para compararlos con las escuchas completas de la misma copia verificada del WAV.
- ZH · scope="marker" 只测量警告区间。scope="both" 使用同一份已复核的WAV快照，同时测量警告区间及包含前后余量的回听区间。

| scope | Result | Frames in example | Correlation | Side power fraction |
|---|---|---:|---:|---:|
| marker | marker-union | 8192 | −1 | 1 |
| audition (default) | audition-union | 10240 | −0.6 | 0.8 |
| both | {marker, audition} | 8192 and 10240 | −1 and −0.6 | 1 and 0.8 |

```text
48 kHz      0          4096    6144         10240
marker      [-----------)       [-------------)
audition    [---------------------------------)
                         +2048 in-phase frames
```

The default preserves the original call and result. Each entry in both has the same fields as its single-scope result, with independent ranges and frame counts. Shared frames contribute once to each result. A gap between markers may be covered by audition context. No extra frames are invented across uncovered gaps. Unknown scope raises ValueError. Use the returned ranges for placement.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, aggregate_marker_stereo

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    both = aggregate_marker_stereo(wav, record, score, proposal, [b["id"], a["id"]],
                                   origin=360, scope="both")
    assert [r["frames"] for r in both["marker"]["ranges"]] == [[0, 4096], [6144, 10240]]
    assert both["marker"]["frames"] == 8192
    assert both["marker"]["correlation"] == -1
    assert both["audition"]["frames"] == 10240
    assert abs(both["audition"]["correlation"] + 0.6) < 1e-12
```

## Mono fold-down / モノラル合成 / Mezcla mono / 单声道混合

- EN · Pass include_mono=True to either stereo measurement function to inspect how much power remains after averaging L/R. Use status to distinguish silence from complete cancellation.
- JA · 2つのステレオ測定関数で include_mono=True を指定すると、左右を平均したときのパワー残存率とレベル変化がわかります。無音と完全な打ち消しは status で区別します。音量の知覚や原因の判定には使えません。
- ES · Con include_mono=True en ambas funciones estéreo, consulte la potencia conservada y el cambio de nivel al promediar L/R. El campo status distingue el silencio de la cancelación total.
- ZH · 两个立体声测量函数均可指定 include_mono=True，查看左右声道取平均后的保留功率比例和电平变化。status 区分静音和完全抵消。

```text
L,R → mean((L²+R²)/2)      channelMeanPower
L,R → mean(((L+R)/2)²)     monoPower
          monoPower / channelMeanPower → retained → 10 log10(retained) dB
```

Optional monoFoldDown (method half-sum/1) appears in each window or each aggregate. Boolean only, otherwise ValueError. Omit the flag or use False to keep the previous shape. Full-band, DC included, normalized full-scale samples squared. No output quantization, gain compensation, threshold, loudness weighting or audio edits. The reference is mean channel power, so a single active channel measures −3.01 dB relative to that reference. A change in power alone cannot establish a phase problem.

| L/R (x ≠ 0) | status | retained | changeDb |
|---|---|---:|---:|
| 0 / 0 | silent | null | null |
| x / −x | cancelled | 0 | null |
| x / 0 | measured | 0.5 | −3.0103 |
| x / x | measured | 1 | 0 |

Zero mono power with nonzero input has no finite dB value. Do not display null as 0 dB. The example compares the same two warnings and their surrounding audio.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, aggregate_marker_stereo

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    both = aggregate_marker_stereo(wav, record, score, proposal, [b["id"], a["id"]],
                                   origin=360, scope="both", include_mono=True)
    warning = both["marker"]["monoFoldDown"]
    preview = both["audition"]["monoFoldDown"]
    assert warning["status"] == "cancelled" and warning["changeDb"] is None
    assert preview["status"] == "measured" and preview["retained"] == 0.2
    assert abs(preview["changeDb"] + 6.9897) < 0.0001
```

## Mono loss intervals / モノラル合成時の低下区間 / Intervalos de pérdida mono / 单声道功率下降区间

`marker_mono_loss_intervals(wav, record, score, proposal, candidate_ids, *, origin, frames_per_window, below_retained, expected_proposal_id=None, min_input_power=0.0, min_duration_ms=0) -> list[dict]`

- EN · Find adjacent windows whose retained power is strictly below the chosen fraction. Silence breaks a run. Complete cancellation qualifies for any positive threshold.
- JA · モノラル合成後のパワー残存率が指定値を下回る窓を、候補ごとに連結します。無音やしきい値と同じ窓では区切ります。正のしきい値なら完全な打ち消しも含みます。境界は解析窓単位です。
- ES · Agrupe por candidato las ventanas consecutivas con potencia conservada inferior al umbral. El silencio y la igualdad interrumpen el intervalo. La cancelación total cuenta con cualquier umbral positivo.
- ZH · 按候选合并功率保留率严格低于阈值的连续窗口。静音或等于阈值时分段。正阈值包含完全抵消的窗口。

```text
48 kHz    below_retained = 0.5    frames_per_window = 4000
B         4096                       8096           10240
          [ retained = 0.5           )[ retained = 0 )
                                      ↑ 2144 frames ↑
```

below_retained is a finite fraction in [0,1]. For example 0.5 means less than half the mean channel power remains. Zero returns no intervals. Each candidate keeps the original stereo windows including monoFoldDown evidence, belowRetained and an intervals list (possibly empty). The full audition includes context. Overlapping candidates stay separate. A partly silent window uses its total energy. By default no power floor or minimum duration is applied.

Each interval gives half-open absolute WAV frames, exact Source Tick endpoints (sourceTicks), zero-based half-open windowRange, minRetained and the earliest minWindow index in that candidate. These boundaries resolve to windows, not individual acoustic events. Invalid thresholds, stale placement, a changed score at tick lookup and batches exceeding 4096 windows raise ValueError. Read-only, offline, no automatic correction.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_mono_loss_intervals

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    view, = marker_mono_loss_intervals(wav, record, score, proposal, [b["id"]],
                                       origin=360, frames_per_window=4000, below_retained=0.5)
    loss, = view["intervals"]
    assert loss["frames"] == [8096, 10240]
    assert loss["windowRange"] == [1, 2]
    assert view["windows"][loss["minWindow"]]["monoFoldDown"]["status"] == "cancelled"
```

## Input power and duration / 入力パワーと継続時間 / Potencia y duración / 输入功率和持续时间

- EN · Set min_input_power to exclude quiet windows, then min_duration_ms to skip short runs. A window below the floor breaks the run. Both lower limits are inclusive.
- JA · min_input_power で小さすぎる入力を除外し、min_duration_ms で短い低下区間を除外します。下限未満の窓があれば前後を別区間として扱います。下限ちょうどの値は残します。
- ES · min_input_power excluye ventanas débiles y separa los tramos. min_duration_ms elimina después los tramos breves. Se incluyen los valores iguales a los mínimos.
- ZH · min_input_power 排除低功率窗口并分隔区间，随后 min_duration_ms 排除过短的连续区间。等于下限时保留。

min_input_power uses channelMeanPower in linear full-scale squared units [0,1]. For example, 0.000001 is −60 dB relative to unit power. min_duration_ms accepts fractional milliseconds in [0,2147483647]. Both must be finite numbers excluding booleans, otherwise ValueError. Convert the supplied duration to the minimum whole source frame count by rounding up once. Count actual frames including the last short window. No padding or gap bridging. The strict below_retained comparison is unchanged.

| 45 ms minimum | Required frames | Last 2144 frames | Result |
|---|---:|---:|---|
| 44100 Hz | 1985 | 48.62 ms | keep |
| 48000 Hz | 2160 | 44.67 ms | omit |

With either option positive, each view adds minInputPower, minDurationMs and minDurationFrames. Both default to zero and preserve the previous result shape. The full windows array remains available for comparison, including excluded windows. Filtering only changes the reported intervals and their settings.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, marker_mono_loss_intervals

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    args = wav, record, score, proposal, [b["id"]]
    settings = dict(origin=360, frames_per_window=4000, below_retained=0.5,
                    min_input_power=0.000001)
    short, = marker_mono_loss_intervals(*args, **settings, min_duration_ms=44)
    long, = marker_mono_loss_intervals(*args, **settings, min_duration_ms=45)
    assert short["intervals"][0]["frames"] == [8096, 10240]
    assert long["minDurationFrames"] == 2160 and not long["intervals"]
    assert short["windows"] == long["windows"]
```

## Reuse measurements / 測定値の再利用 / Reutilizar mediciones / 复用测量值

`prepare_mono_loss_review(wav, record, score, proposal, candidate_ids, *, origin, frames_per_window, expected_proposal_id=None) -> dict`

`refilter_mono_loss(review, *, expected_cache_id, current_proposal_id, below_retained, min_input_power=0.0, min_duration_ms=0, intervals_only=False) -> list[dict]`

- EN · Prepare once to tune thresholds without reopening the files. Retain cacheId separately and supply the current proposalId from the host. Rebuild after source, score, placement, selection or window changes.
- JA · 初回に窓別の測定値と全境界のSource Tickを保存すると、ファイルを読み直さずに判定条件を調整できます。cacheIdは保存データと別に保持し、現在のproposalIdはホストから渡します。音源・スコア・配置・選択・窓幅が変わったら再作成してください。
- ES · Prepare una vez para ajustar los umbrales sin volver a leer los archivos. Guarde cacheId por separado y use el proposalId actual del anfitrión. Repita la preparación si cambia el audio, la partitura, la posición, la selección o la ventana.
- ZH · 首次保存各窗口的测量值和边界Source Tick，之后无需重读文件即可调整阈值。单独保留cacheId并由宿主提供当前proposalId。音源、曲谱、位置、选择或窗口变化后请重新生成。

```text
WAV + score + proposal → one replay → mono-loss-review/1
                                         ├─ 44 ms → [8096,10240)
                                         └─ 45 ms → []
```

Preparation uses the same verified audition selection and 4096-window batch limit. The JSON object binds contract, proposalId, ordered views and sourceTicks to cacheId. Keep the entire object and preserve numeric precision. The host must associate its independent cacheId with the active selection, order and window width. A content ID cannot authenticate a sender. If trusted IDs are unavailable, prepare again.

Refiltering checks both supplied IDs and the saved content. By default it returns independent results in the marker_mono_loss_intervals format. Invalid thresholds, changed content or mismatched IDs raise ValueError. The host must invalidate the snapshot when inputs change. No file monitoring or automatic edit. Refiltering copies and checks the full batch, so keep it outside the audio callback.

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, prepare_mono_loss_review, refilter_mono_loss

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    args = wav, record, score, proposal, [b["id"]]
    cache = prepare_mono_loss_review(*args, origin=360, frames_per_window=4000)
    pinned = cache["cacheId"]
    saved = json.loads(json.dumps(cache))
    options = dict(expected_cache_id=pinned, current_proposal_id=proposal["proposalId"],
                   below_retained=0.5, min_input_power=0.000001)
    short, = refilter_mono_loss(saved, **options, min_duration_ms=44)
    long, = refilter_mono_loss(saved, **options, min_duration_ms=45)
    assert short["intervals"][0]["frames"] == [8096, 10240]
    assert long["intervals"] == []
```

## Interval output / 区間のみの出力 / Solo intervalos / 仅输出区间

- EN · Set intervals_only=True for a timeline overlay. Keep the original measurements locally for inspecting any interval.
- JA · タイムラインに低下区間を表示する場合は intervals_only=True を指定します。根拠を確認できるよう、窓別の測定値を含む元の保存データも手元に残します。
- ES · Use intervals_only=True para mostrar los intervalos en la línea de tiempo. Conserve las mediciones originales para consultar la evidencia.
- ZH · 使用 intervals_only=True 在时间线上显示区间。保留本地原始测量值以便查看判定依据。

The default False preserves the full response. Other types raise ValueError. True omits windows and adds cacheId and windowCount to each candidate. The list retains the request order, source and placement IDs, settings, frame and Source Tick ranges and minima. An empty intervals array still identifies the analyzed candidate. After checking the independent cache and current proposal IDs, match candidateId in the saved views. windowRange is a zero-based half-open slice of that candidate's windows. minWindow is also relative to the candidate, not the slice. Never resolve by display order alone.

```text
cacheId → candidateId → windows[first:stop] → monoFoldDown
                      → windows[minWindow] → minRetained
```

### UTF-8 JSON / JSONサイズ / Tamaño JSON / JSON大小

Windows x64 · Python 3.12.16 · synthetic 48 kHz stereo PCM16 · two overlapping auditions of 6144 frames each. Compact separators, no compression. Response bytes only. Both modes still validate and copy the saved measurements. These examples measure neither network traffic nor processing time.

| Frames/window | Total windows | Intervals | Full bytes | Interval bytes | Reduction |
|---:|---:|---:|---:|---:|---:|
| 256 | 48 | 4 | 15013 | 2205 | 85.3% |
| 4000 | 4 | 2 | 3172 | 1947 | 38.6% |

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, prepare_mono_loss_review, refilter_mono_loss

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    ids = [b["id"], a["id"]]
    for size in (256, 4000):
        saved = prepare_mono_loss_review(wav, record, score, proposal, ids,
                                         origin=360, frames_per_window=size)
        options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                       below_retained=0.5, min_input_power=1e-12, min_duration_ms=1)
        full = refilter_mono_loss(saved, **options)
        short = refilter_mono_loss(saved, **options, intervals_only=True)
        def byte_count(rows):
            return len(json.dumps(rows, ensure_ascii=False, allow_nan=False,
                                  separators=(",", ":")).encode("utf-8"))
        print(size, sum(len(r["intervals"]) for r in short), byte_count(full), byte_count(short))
        for row, original in zip(short, full, strict=True):
            assert row["intervals"] == original["intervals"]
            assert row["cacheId"] == saved["cacheId"]
            source, = [v for v in saved["views"] if v["candidateId"] == row["candidateId"]]
            for run in row["intervals"]:
                first, stop = run["windowRange"]
                evidence = source["windows"][first:stop]
                assert min(w["monoFoldDown"]["retained"] for w in evidence) == run["minRetained"]
```

## Inspect one interval / 区間の測定根拠 / Inspeccionar un intervalo / 查看区间测量依据

`mono_loss_evidence(review, summary, interval, *, expected_cache_id, current_proposal_id, below_retained, min_input_power=0.0, min_duration_ms=0) -> dict`

- EN · Select a compact candidate row and one of its intervals. Pass the original row unchanged even if the display is sorted. Supply the host's current settings and independently retained IDs.
- JA · 軽量出力の候補1件と、その中の区間1件を指定します。並べ替えは表示側で行い、元の候補データはそのまま渡します。ホストが保持する現在の判定条件と、別途管理したIDで照合します。
- ES · Elija una fila compacta y uno de sus intervalos. Conserve la fila original al ordenar la vista. Use los ajustes actuales y los identificadores guardados por separado.
- ZH · 选择精简结果中的一个候选及其一个区间。显示排序时保持原始候选记录不变。传入宿主当前的判定条件和单独保存的标识符。

```text
B  [4096,10240)    24 windows × 256 frames
   windowRange     [20,21)  →  frames [9216,9472)
   minWindow       20       →  minWindowOffset 0 in windows
```

The result preserves the compact row metadata including candidate-wide windowCount and cacheId. It replaces intervals with one interval, a windows slice and its zero-based minWindowOffset. The original windowRange and minWindow remain candidate-relative. The sample returns one window in 1345 bytes of compact UTF-8 JSON on Windows x64 Python 3.12.16 (synthetic 48 kHz stereo PCM16).

The lookup verifies and refilters the entire pinned snapshot without reading WAV or score files. Only the response is narrowed. Use the same numeric representation of settings as the compact request. Invalid pins, changed settings, modified summaries and intervals absent from the regenerated row raise ValueError. The host remains responsible for source freshness. Keep the operation outside the audio callback.

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, prepare_mono_loss_review, refilter_mono_loss, mono_loss_evidence

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    ids = [b["id"], a["id"]]
    saved = prepare_mono_loss_review(wav, record, score, proposal, ids,
                                     origin=360, frames_per_window=256)
    options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                   below_retained=0.5, min_input_power=1e-12, min_duration_ms=1)
    rows = refilter_mono_loss(saved, **options, intervals_only=True)
    row = next(r for r in rows if r["candidateId"] == b["id"])
    selected = row["intervals"][-1]
    detail = mono_loss_evidence(saved, row, selected, **options)
    assert detail["interval"]["frames"] == [9216, 9472]
    assert detail["windowCount"] == 24 and len(detail["windows"]) == 1
    worst = detail["windows"][detail["minWindowOffset"]]
    assert worst["monoFoldDown"]["status"] == "cancelled"
```

## Audition a loss interval / 検出区間の試聴 / Escuchar un intervalo / 回听损失区间

`audition_mono_loss(wav, review, summary, interval, *, expected_cache_id, current_proposal_id, below_retained, min_input_power=0.0, min_duration_ms=0, max_pcm_bytes=64 << 20, include_mono=False) -> dict`

- EN · Retrieve only the selected interval of the original stereo WAV. Even when mono cancels completely, the two original channels remain available to the host.
- JA · 選択した低下区間だけを元のステレオWAVから取得します。モノラルで完全に打ち消される場合も、左右の音声をそのまま確認できます。再生はホストが担当します。
- ES · Recupere solo el intervalo elegido del WAV estéreo original. Aunque la mezcla mono se anule por completo, el anfitrión puede reproducir ambos canales originales.
- ZH · 只提取原始立体声WAV中选中的损失区间。即使单声道混合完全抵消，宿主仍可播放原始左右声道。

```text
B audition   [4096                                   10240)
loss                                  [9216    9472)
PCM16 L/R                              256 × 2 × 2 = 1024 bytes
```

Use the same pinned selection and settings as mono_loss_evidence. Its result gains a clip containing sourceId, frames, sampleRate, sampleBits, layout and pcm. Frames are absolute and half-open, with Source Tick endpoints in interval.sourceTicks. pcm holds interleaved little-endian L/R bytes without a header, gain, padding or fold-down. Keep the bytes separate from JSON.

The host supplies the current proposal ID and invalidates stale score or placement references. After verifying the selection, the function reads the whole WAV once (64 MiB file cap), checks its identity and extracts from that snapshot. max_pcm_bytes is an integer from 1 through 67108864 and limits returned PCM only. An invalid selection, source mismatch, bad limit or over-budget clip raises ValueError. Offline Python, no automatic playback.

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, prepare_mono_loss_review, refilter_mono_loss, audition_mono_loss

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    ids = [b["id"], a["id"]]
    saved = prepare_mono_loss_review(wav, record, score, proposal, ids,
                                     origin=360, frames_per_window=256)
    options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                   below_retained=0.5, min_input_power=1e-12, min_duration_ms=1)
    rows = refilter_mono_loss(saved, **options, intervals_only=True)
    row = next(r for r in rows if r["candidateId"] == b["id"])
    selected = row["intervals"][-1]
    result = audition_mono_loss(wav, saved, row, selected, **options, max_pcm_bytes=1024)
    clip = result["clip"]
    assert clip["frames"] == [9216, 9472]
    assert clip["pcm"] == raw[9216*4:9472*4]
    assert clip["pcm"] != bytes(1024)
    assert result["interval"]["minRetained"] == 0
```

## Synchronized mono preview / 同期モノラル試聴 / Escucha mono sincronizada / 同步单声道回听

- EN · Set include_mono=True to compare the original stereo interval with its arithmetic half-sum on the same source frames. Playback and channel routing belong to the host.
- JA · include_mono=True を指定すると、元のステレオ区間と同じフレーム位置で左右を平均したモノラル音声も取得できます。再生とチャンネルの割り当てはホスト側で行います。
- ES · Con include_mono=True se obtiene también la semisuma mono de los mismos fotogramas estéreo. El anfitrión controla la reproducción y el enrutamiento.
- ZH · 设置 include_mono=True，同步获取相同帧范围的左右平均单声道音频。播放和声道路由由宿主负责。

```text
48 kHz    4096                  8096           10240
stereo    [ 4000 frames         )[ 2144 frames  )   24576 bytes PCM16 L/R
mono      [ 4000 frames         )[ 2144 frames  )   24576 bytes float32le
power       nonzero                cancelled
```

Default False keeps the original result shape. True adds monoClip with sourceId, frames and sampleRate matching clip, method half-sum/1, layout ["M"], sampleBits 32 and sampleFormat float32le. Its pcm contains one headerless little-endian binary32 sample per frame. For signed B-bit integer input, output = (L + R) / 2^B. No gain matching, resampling, dither or integer rounding. A 24-bit pair summing to one yields 2^−24. Both clips share interval.sourceTicks.

max_pcm_bytes limits the sum of the two returned payloads. Non-boolean flags and over-budget selections raise ValueError. The original clip remains byte-exact. Send the two buffers to the appropriate decoders. A mono sample is not an interleaved stereo pair.

```python
from struct import iter_unpack
from math import fsum
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import wave
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, prepare_mono_loss_review, refilter_mono_loss, audition_mono_loss

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 44100)
    score = root/"guide"/"guide.ostf"
    wav = root/"pair.wav"
    x = [0]*2048
    x[1024] = 12345
    raw = b"".join(v.to_bytes(2, "little", signed=True)
                   for g in (-1, -1, 1, -1, -1) for a in x for v in (a, a*g))
    with wave.open(str(wav), "wb") as w:
        w.setparams((2, 2, 48000, 0, "NONE", ""))
        w.writeframes(raw)
    record = review_record(wav, 500, 2, windows=1, pre_frames=2048, post_frames=2048)
    proposal = propose_markers(wav, record, score, origin=360)
    a, b = proposal["candidates"]
    ids = [b["id"], a["id"]]
    saved = prepare_mono_loss_review(wav, record, score, proposal, [b["id"]],
                                     origin=360, frames_per_window=4000)
    options = dict(expected_cache_id=saved["cacheId"], current_proposal_id=proposal["proposalId"],
                   below_retained=0.6)
    row, = refilter_mono_loss(saved, **options, intervals_only=True)
    run, = row["intervals"]
    result = audition_mono_loss(wav, saved, row, run, **options,
                                include_mono=True, max_pcm_bytes=49152)
    clip, mono = result["clip"], result["monoClip"]
    assert clip["frames"] == mono["frames"] == [4096, 10240]
    assert clip["pcm"] == raw[4096*4:10240*4]
    samples = [x for x, in iter_unpack("<f", mono["pcm"])]
    assert len(samples) == 6144
    for w in result["windows"]:
        start = w["startFrame"] - mono["frames"][0]
        window = samples[start:start+w["frames"]]
        power = fsum(x*x for x in window)/len(window)
        assert power == w["monoFoldDown"]["monoPower"]
```

```sh
cd examples/sdk/audio-analysis
python -m unittest test_onset_ms_marker_pcm
```
