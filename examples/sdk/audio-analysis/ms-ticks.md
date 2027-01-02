# Source Tick lookup / 試聴区間のSource Tick / Posiciones Source Tick / 回听区间的Source Tick

[Review](ms-recheck.md) · [Review markers / 確認用マーカー候補 / Marcadores de revisión / 检查标记候选](ms-markers.md) · [Source](onset_ms_ticks.py) · [Tests](test_onset_ms_ticks.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
48000 Hz · PPQ 480 · frame 0 → Source Tick 360
tempo                120 BPM          |      60 BPM
source frame   0       1952      5999 6000 6001        6686
Source Tick  360     399.04    479.98 480  480.01    486.86
                       [----------- context ------------)
```

### 日本語
再検証した警告や試聴範囲をスコア上で参照するため、WAV全体のフレーム0を置くSource Tickを指定します。選択範囲の先頭を起点にしません。テンポ変更をまたぐ場合も分数のまま返します。対応するのはスコアに記載されたテンポに従うワープなしの配置です。未解析末尾の位置も返しますが、警告や試聴区間には含めません。

### English
Specify where frame zero of the full WAV falls in the score, even for a partial selection. Rechecked review boundaries retain exact fractional ticks across tempo changes. Only written, unwarped placement is supported. Pending tail boundaries are mapped separately from alerts and clips.

### Español
Indique el Source Tick del fotograma cero del WAV completo, incluso para una selección parcial. Los límites verificados conservan fracciones exactas al cambiar el tempo. Solo se admite la posición sin deformación según el tempo escrito. La cola pendiente queda separada de los avisos y fragmentos.

### 中文
即使只分析选区，也要指定整个WAV第零帧的Source Tick位置。重新验证后的边界跨越速度变化时保留精确分数。仅支持按书面速度映射且不变速的放置。待分析尾部的边界单独映射，不计入警告和回听区间。

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_ticks import map_review_ticks
from test_onset_ms_pcm import fixture

with TemporaryDirectory() as folder:
    root = Path(folder)
    generate(root/"guide", 48000)
    score = root/"guide"/"guide.ostf"
    core = json.loads(score.read_bytes())
    core["timeline"]["tempoChanges"].append(dict(at=480, bpm=60))
    score.write_text(json.dumps(core), encoding="utf8")
    wav = root/"take.wav"
    fixture(wav, 48000, 3)
    doc = review_record(wav, 500, 2, start=31, windows=1, pre_frames=127, post_frames=511)
    result = map_review_ticks(wav, doc, score, origin=360)
    frames = result["report"]["groups"][0]["contextFrames"]
    assert [result["sourceTicks"][str(f)] for f in frames] == [["9976","25"],["24343","50"]]
```

`map_review_ticks(wav, record, score, *, origin, expected_id=None, expected_mapping_id=None) -> dict` · [recheck inputs and limits](ms-recheck.md) · Core score path ≤ 1,000,000 bytes · nonnegative integer origin in global PPQ ticks · read_core_source_tick_positions budget 50,000 checks.
stereo-review-ticks/1 returns the rechecked report, reviewId, mapping (scoreSha256, frameZeroSourceTick, ppq, tempoChanges, mode, rounding, sourceTickUnit), sourceTicks (decimal frame keys → numerator and denominator strings) and mappingId. Lookup covers frame 0, requested, processed, pending, audition, context, measurement, evidence and decision boundaries. Half-open intervals. No interpolation between table entries.
Pin the host's previous reviewId and mappingId with expected_id and expected_mapping_id to reject revision changes, including score byte changes. Mismatches, invalid origin or selection beyond authored duration → ValueError. SDK clock errors propagate. No score edits.
Windows x64 Python 3.12.16 · synthetic stereo PCM16/24 at 44100/48000 Hz · offline reference only · no DAW or SDK export.

```sh
python -m unittest test_onset_ms_ticks
```
