# Stereo review markers / 確認用マーカー候補 / Marcadores de revisión / 检查标记候选

[Source Tick](ms-ticks.md) · [Marker PCM / 候補IDで試聴 / PCM por ID / 标记PCM](ms-marker-pcm.md) · [Source](onset_ms_markers.py) · [Tests](test_onset_ms_markers.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
48000 Hz · PPQ 480 · frame 0 → Source Tick 360
frame       1952    2079            6000     6175     6686
tempo                  120 BPM        |     60 BPM
marker              [--------------------------)
audition    [-------------------------------------------)
marker ticks        401.58                  481.75
```

### 日本語
警告の根拠を確認するための範囲をマーカー候補にします。余白は試聴時だけに使い、余白が重なっても別の候補を統合しません。表示前に元WAVとスコアから再計算して照合できます。相関係数から信頼度は推定しません。スコアへの書き込みや音声編集は行いません。

### English
Each review group yields one range marker candidate. Padding only extends the audition range and never merges candidates. Recompute against the WAV and score before display. No confidence is inferred from correlation. The example writes neither score nor audio.

### Español
Cada grupo genera un marcador de intervalo propuesto. Los márgenes solo amplían la escucha y no unen candidatos. Antes de mostrarlo se puede verificar con el WAV y la partitura. No se infiere confianza de la correlación ni se modifica el audio o la partitura.

### 中文
每个检查组生成一个区间标记候选。余量仅扩展回听范围，不合并候选。显示前可根据WAV和时间轴重新计算核对。不根据相关系数推断置信度，不修改音频或工程。

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from fixture import generate
from onset_ms_pcm import review_record
from onset_ms_markers import propose_markers, recheck_markers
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
    doc = review_record(wav, 500, 2, windows=1, start=31, pre_frames=127, post_frames=511)
    p = propose_markers(wav, doc, score, origin=360)
    saved = json.loads(json.dumps(p, allow_nan=False))
    checked = recheck_markers(wav, doc, score, saved, origin=360, expected_proposal_id=p["proposalId"])
    item, = checked["candidates"]
    assert item["marker"]["frames"] == [2079, 6175]
    assert item["marker"]["sourceTicks"] == [["20079","50"], ["1927","4"]]
    assert item["audition"]["frames"] == [1952, 6686]
```

`propose_markers(wav, record, score, *, origin, expected_id=None, expected_mapping_id=None) -> dict` · [clock and input requirements](ms-ticks.md). stereo-review-markers/1 · stage proposal · source and coverage, conditions, reviewId, mappingId, mapping, sourceTicks, candidates, proposalId. No alerts → empty candidates.
Each candidate has a revision-bound id, operation stereo-review-marker, zero-based groupIndex, marker and audition ([start,end) frames and exact numerator/denominator strings), per-band evidence with activatedAtTick and nullable endDecisionTick, confidence null. Pending audio is excluded. No inferred acoustic boundaries.
`recheck_markers(wav, record, score, proposal, *, origin, expected_proposal_id=None) -> dict` · returns a freshly regenerated exact match. Pin a separately retained proposalId to require a prior revision. Mismatch → ValueError. Content IDs are not signatures. No apply operation.
Windows x64 Python 3.12.16 · offline synthetic stereo PCM16/24 at 44100/48000 Hz · no DAW, GUI or SDK export.

```sh
python -m unittest test_onset_ms_markers
```
