# /s/ · 48 kHz · startFrame

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/lead-ins.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/lead-ins.md) [![Español](../../../../../images/nav/lang-es.svg)](lead-ins.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/lead-ins.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/lead-ins.md)

[Español](#es)


[v3 · releaseId](releases.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [CLI](../../../../../../examples/sdk/phoneme-window/voice_policies.py) · [Python](../../../../../../examples/sdk/phoneme-window/boundaries.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_lead_ins.py) · [v1](boundaries.md) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_lead_ins.py build/phoneme-lead-in48-ab
cd build/phoneme-lead-in48-ab
$env:PYTHONPATH = "../../sdk/python/src"
python -X utf8 ../../examples/sdk/phoneme-window/voice_policies.py base.ostf edits.json selection.json out --boundaries moves.json
```

```python
# examples/sdk/phoneme-window
import hashlib
from pathlib import Path
from boundaries import adjust_boundaries

raw = Path("../offline-singing/mixed.ostf").read_bytes()
changes = dict(version=2, sourceSha256=hashlib.sha256(raw).hexdigest(), startFrame=12000,
               moves=[dict(voiceId="voice.lead", eventId="s.lead", fromTick=840, toTick=720)])
edited, report = adjust_boundaries(raw, changes)
assert report[0]["toFrame"] == 18000 and report[0]["pcm"]["startFrame"] == 12000
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · CLI · 120 → 60 BPM · mono s16le

| eventId | tick | /s/ frame | Δ ms | vowel frame |
|---|---:|---:|---:|---:|
| s.lead | 840 → 720 | 21000 → 18000 | −62.5 | 24000 |
| s.lead.2 | 2760 → 2640 | 70500 → 66000 | −93.75 | 76500 |

## en

Version 2 of the local edit file requires a fixed startFrame. Hash the unedited selected.ostf bytes. Set eventId to the pre-note IPA event after a gap or at the start, followed by a same-unit event at note onset. Absolute ticks may move in either direction. Overlap, closing the gap, stale inputs, moving the anchor in the same edit or clipping an onset raises ValueError. Shared boundaries still use left and right. Version 1 remains unchanged.

Use the same host option `--start-frame 12000` on both renders. The origin is a host setting. Each boundaries.json entry reports the body PCM (208500 frames here), excluding the 480-frame engine tail. The lead was rerendered, the lower stem reused. Both stems and the mix matched a fresh render. The test writes two RMS-matched WAVs. No listening, DAW or real-time test.

## ja

ローカル編集ファイルの第2版は固定の startFrame が必須です。編集前の selected.ostf のバイト列で照合値を計算します。歌い出しまたは空白後の先行IPAイベントを eventId で選びます。直後には同じ歌詞単位でノート開始に揃うイベントが必要です。絶対 tick で前後に移動できます。重なり、空白の消失、入力の不一致、同じ編集での母音開始の移動、先頭の欠落は ValueError になります。隣接境界には従来の left と right を使います。第1版はそのまま使用できます。

ホストでは変更前後とも `--start-frame 12000` を指定します。開始位置はホストの設定です。boundaries.json の各項目に記録される本体はこの例では208500フレームで、音源の余韻480フレームを別途加えます。主旋律は全体を再合成し、コーラスは再利用しました。両声部とミックスが新規合成と一致し、比較用に実効値を揃えたWAVも出力します。試聴、実DAW、リアルタイム動作は未検証です。

## es

La versión local 2 exige startFrame fijo y el resumen de los bytes originales de selected.ostf. Elija con eventId un evento AFI inicial o tras una pausa seguido por otro de la misma unidad en el inicio de la nota. Use ticks absolutos. Se rechazan con ValueError solapamientos, eliminación de la pausa, datos obsoletos, cambios simultáneos del anclaje y recortes. Se mantienen left y right y la versión 1.

Use `--start-frame 12000` en ambas síntesis. Es una opción del anfitrión. boundaries.json indica 208500 muestras sin la cola de 480. Se regeneró la voz principal y se reutilizó el coro. Voces y mezcla coincidieron con la síntesis completa. Dos WAV con RMS igualado. Sin escucha, DAW ni tiempo real.

## zh

本地编辑文件第 2 版要求固定 startFrame，并校验未编辑的 selected.ostf 字节。用 eventId 指定开头或停顿后的先行 IPA 事件，下一事件必须属于相同歌词单元且与音符起点对齐。用绝对 tick 前后移动。重叠、消除间隙、来源不符、同时移动锚点或截断起音均抛出 ValueError。相接边界仍用 left 和 right，第 1 版保持可用。

两次合成都在宿主设置 `--start-frame 12000`。boundaries.json 记录的主体长 208500 帧，另加引擎尾音 480 帧。主声部全部重新合成，和声复用。各声部及混音与完整合成一致。输出两份 RMS 匹配的 WAV。未验证听感、实际 DAW 或实时运行。
