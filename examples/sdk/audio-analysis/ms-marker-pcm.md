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

```sh
cd examples/sdk/audio-analysis
python -m unittest test_onset_ms_marker_pcm
```
