# Stereo review replay / 保存した警告の再検証 / Verificación de avisos / 重新验证警告

[PCM](ms-pcm.md) · [Review ticks / 試聴区間のSource Tick / Posiciones Source Tick / 回听区间的Source Tick](ms-ticks.md) · [Source](onset_ms_pcm.py) · [Tests](test_onset_ms_recheck.py) · [Index](README.md)

Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
review_record → stereo-wav-review/1 JSON     reviewId → host
                           ↓                            ↓ expected_id
WAV → one snapshot → recheck_wav → full comparison → optional clip
          └───────────────────────────────────────────────↑
```

### 日本語
警告を後日聴き直すときは、保存した条件で元WAVを再解析し、全区間と帯域別の根拠を照合します。警告が0件でも条件が残ります。特定の保存版を指定するには、ホストで別に保管した reviewId を expected_id に渡します。IDは署名ではなく、記録の作成者を証明しません。従来の audition_pcm は再解析しません。

### English
Recompute all intervals and band evidence before revisiting a saved warning. Conditions survive even with zero alerts. To require a specific revision, pass a separately retained host reviewId as expected_id. IDs do not authenticate authors. The existing audition_pcm path skips recomputation.

### Español
Antes de escuchar un aviso guardado se recalculan todos los intervalos y sus evidencias por banda. Las condiciones se conservan incluso sin avisos. Para exigir una versión concreta, use como expected_id el reviewId guardado aparte por el host. El ID no autentica al autor. audition_pcm sigue sin recalcular.

### 中文
回听已保存的警告前，按原条件重新分析所有区间和各频带依据。即使没有警告也保留条件。若要限定保存版本，将宿主另存的 reviewId 传入 expected_id。ID 无法证明作者身份。原有 audition_pcm 不重新分析。

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from onset_ms_pcm import review_record, recheck_wav
from test_onset_ms_pcm import fixture

with TemporaryDirectory() as folder:
    path = Path(folder) / "take.wav"
    pcm = fixture(path, 48000, 3)
    record = review_record(path, 500, 2, windows=1, start=31)
    saved = json.loads(json.dumps(record, allow_nan=False))
    checked = recheck_wav(path, saved, expected_id=record["reviewId"], group_index=0)
    assert checked["clip"]["pcm"] == pcm[2079*6:6175*6]
```

`review_record(path, hz, count, **settings) -> dict` · [review_wav settings and input limits](ms-pcm.md). JSON fields contract, conditions (including defaults), report, reviewId. The ID covers the first three fields using [analysis.identity](analysis.py). Preserve numeric types and precision. No path or PCM in this record.
`recheck_wav(path, record, *, group_index=None, expected_id=None) -> dict` · reviewId, recomputed report and clip (None unless a zero-based group index is supplied). Same snapshot for analysis and extraction. Unsupported record, mismatched ID, changed source, differing results or invalid index → ValueError. A new consistent record can pass without an independent expected_id. Exact comparison may reject results across numerical environments. Legacy reports lack conditions and require fresh analysis.

Windows x64 Python 3.12.16 · synthetic PCM16/24 stereo 44100/48000 Hz · offline reference only · no SDK export or DAW test.

```sh
python -m unittest test_onset_ms_recheck
```
