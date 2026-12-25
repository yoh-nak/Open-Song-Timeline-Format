# /s/ · 120 → 60 BPM · 48 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/boundaries.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/boundaries.md) [![Español](../../../../../images/nav/lang-es.svg)](boundaries.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/boundaries.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/boundaries.md)

[Español](#es)


[v2 · startFrame](lead-ins.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/phoneme-window/voice_policies.py) · [Python](../../../../../../examples/sdk/phoneme-window/boundaries.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_boundaries.py) · [frame_boundaries](frame-boundaries.md) · [IPA](voice-policies.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_boundaries.py build/phoneme-boundary48
cd build/phoneme-boundary48
$env:PYTHONPATH = "../../sdk/python/src"
python -X utf8 ../../examples/sdk/phoneme-window/voice_policies.py base.ostf edits.json selection.json out --boundaries moves.json
```

```python
# examples/sdk/phoneme-window
from pathlib import Path
import hashlib
from boundaries import adjust_boundaries

raw = Path("../offline-singing/mixed.ostf").read_bytes()
changes = dict(version=1, sourceSha256=hashlib.sha256(raw).hexdigest(),
               moves=[dict(voiceId="voice.lead", left="a.lead.1", right="s.lead.2",
                           fromTick=2760, toTick=2640)])
edited, report = adjust_boundaries(raw, changes)
assert report[0]["toTick"] == 2640 and edited != raw
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · PPQ 960 · CLI fixture · tempo tick 2700 · mono s16le · [21000, 220980)

| voice.lead | tick | frame | ms |
|---|---:|---:|---:|
| /s/ | 2760 → 2640 | 70500 → 66000 | −93.75 |
| /s/ duration | 120 → 240 | 6000 → 10500 | 125 → 218.75 |
| /a/ | 2880 | 76500 | ±0 |

## en

Use the SHA-256 of the exact selected.ostf bytes exported without the option. Move a shared endpoint of two touching events on the same voice in absolute song ticks. The Python example uses the original tempo map. The CLI test moves the tempo change to 2700. The function returns edited bytes and the boundary report (boundaries.json in the CLI). Stale, duplicate or collapsed boundaries and changed note ownership raise ValueError. The lead was fully rendered, the lower stem reused. Both stems and mix matched fresh WAVs. No listening, DAW or real-time test.

## ja

オプションを省いて出力した selected.ostf のバイト列の SHA-256 を指定します。同じ声部で接する2音素の境界を、曲頭からの絶対 tick で移動します。Python例は元のテンポを使い、表のCLI試験ではテンポ変更を2700 tick に移しています。戻り値は編集後のバイト列と境界の記録です。CLIでは記録を boundaries.json に保存します。元データの不一致、重複、長さの消失、所属ノートの変化は ValueError になります。主旋律を全体合成し、コーラスは再利用しました。各声部とミックスが新規合成のWAVと一致しました。試聴、実DAW、リアルタイム動作は未検証です。

## es

Use el SHA-256 de los bytes de selected.ostf exportado sin la opción. Desplace el límite compartido por dos eventos contiguos de la misma voz en ticks absolutos. El ejemplo Python conserva el tempo original. En la prueba CLI el cambio ocurre en 2700. Se devuelven bytes editados e informe (boundaries.json). Un origen distinto, límites duplicados, duraciones nulas o cambios de nota provocan ValueError. Se sintetizó toda la voz principal y se reutilizó el coro. Ambas voces y la mezcla coincidieron con los WAV nuevos. Sin escucha, DAW ni tiempo real.

## zh

使用不带此选项导出的 selected.ostf 字节的 SHA-256。按乐曲绝对 tick 移动同一声部两个相接音素的边界。Python 示例保留原速度，表中 CLI 测试在 2700 tick 变速。函数返回编辑后的字节及边界记录，CLI 将记录保存为 boundaries.json。来源不符、重复边界、时长消失或音符归属改变时抛出 ValueError。主声部完整重合成，和声复用。两个声部和混音均与重新合成的 WAV 一致。未验证听感、实际 DAW 或实时运行。
