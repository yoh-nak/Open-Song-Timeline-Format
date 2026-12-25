# /ɑ/ → /s/ · 48 kHz · releaseId

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/releases.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/releases.md) [![Español](../../../../../images/nav/lang-es.svg)](releases.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/releases.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/releases.md)

[Español](#es)


[25 ms · 120 → 60 BPM](short-rest.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [v2](lead-ins.md) · [CLI](../../../../../../examples/sdk/phoneme-window/voice_policies.py) · [Python](../../../../../../examples/sdk/phoneme-window/boundaries.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_releases.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_releases.py build/phoneme-release48-ab
cd build/phoneme-release48-ab
$env:PYTHONPATH = "../../sdk/python/src"
python -X utf8 ../../examples/sdk/phoneme-window/voice_policies.py base.ostf edits.json selection.json out --boundaries moves.json
```

```python
# examples/sdk/phoneme-window
import hashlib, json
from pathlib import Path
from boundaries import adjust_boundaries

doc = json.loads(Path("../offline-singing/mixed.ostf").read_bytes())
doc["tracks"][0]["clips"][0]["vocalPerformances"][0]["phonemeEvents"][2]["duration"] = 720
raw = json.dumps(doc, ensure_ascii=False).encode()
changes = dict(version=3, sourceSha256=hashlib.sha256(raw).hexdigest(), startFrame=12000,
               moves=[dict(voiceId="voice.lead", releaseId="a.lead.1", fromTick=2640, toTick=2520),
                      dict(voiceId="voice.lead", eventId="s.lead.2", fromTick=2760, toTick=2700)])
edited, report = adjust_boundaries(raw, changes)
assert report[0]["gapFrames"] == 9000
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono s16le · [12000, 252480)

| CLI | tick | frame |
|---|---:|---:|
| /ɑ/ end | 2640 → 2520 | 96000 → 90000 |
| /s/ start | 2760 → 2700 | 102000 → 99000 |
| gap | 120 → 180 | 6000 → 9000 |

`continuous.py --singer extended --glottal --phrase-dynamics --soft-ending --breath-release --gradual-release --breath-tail --early-breath-tail`

| RMS · lead | 60 ms | 40 ms | 20 ms | 10 ms |
|---|---:|---:|---:|---:|
| Δ dB | −0.867 | −1.725 | −1.869 | +1.172 |

## en

Local edit v3 adds releaseId for an IPA event starting at the note onset before an existing gap to a different note. Move its end in absolute ticks within the note. Use the host’s fixed startFrame. A stale source, closed gap, changed anchor or end beyond the note raises ValueError. The optional reference engine flag requires --breath-tail and allows a taper inside an early vowel ending. It adds no inhalation in the gap. Both WAVs use the same edited timing. Only the last 60 ms of the lead vowel changed. The 187.5 ms gap in that stem stayed silent, and the lower voice was reused. The mix matched a fresh render. No listening, DAW or real-time test.

## ja

ローカル編集ファイルの第3版では、ノート開始に揃ったIPAイベントと次の別ノートの発音の間に空白があるとき、releaseId で終端を指定できます。曲頭からの絶対 tick でノートの範囲内を移動し、ホストの startFrame は固定します。元データの不一致、空白の消失、開始位置の変更、ノート末尾を越える指定は ValueError です。

参照エンジンの --early-breath-tail には --breath-tail が必要です。ノートより早く終わる母音の中で声と息の配分を変えます。休符中に吸気音は追加しません。同じ編集済み時刻のWAVを比較すると、主旋律の差は母音末尾60 ms以内に収まり、その後の187.5 msは無音でした。コーラスを再利用し、ミックスは全体合成と一致しました。試聴、実DAW、リアルタイム動作は未検証です。

## es

La versión local 3 añade releaseId para un evento AFI que empieza con su nota antes de una pausa hacia otra nota. Mueva el final en ticks absolutos dentro de la nota con startFrame fijo. Un origen obsoleto, la eliminación de la pausa, cambiar el inicio o exceder la nota produce ValueError. --early-breath-tail requiere --breath-tail y modifica el aire dentro de la vocal sin insertar inhalaciones. Con los mismos tiempos editados solo cambiaron los últimos 60 ms. Se conservaron 187,5 ms de silencio en la voz principal, se reutilizó el coro y la mezcla coincidió con la síntesis completa. Sin escucha, DAW ni tiempo real.

## zh

本地编辑文件第 3 版新增 releaseId，适用于从音符起点开始、与下一音符的发音之间已有空隙的 IPA 事件。用绝对 tick 在音符内移动终点，固定 startFrame。来源不符、消除空隙、改变起点或超出音符时抛出 ValueError。--early-breath-tail 需要 --breath-tail，在元音内调整气声，不在休止处添加吸气声。用相同的已编辑时刻对比，仅主声部元音末尾 60 ms 内有变化，之后保持 187.5 ms 静音。和声复用，混音与完整合成一致。未验证听感、实际 DAW 或实时运行。
