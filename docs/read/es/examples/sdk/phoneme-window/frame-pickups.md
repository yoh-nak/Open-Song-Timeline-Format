# Frame pickups · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/frame-pickups.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/frame-pickups.md) [![Español](../../../../../images/nav/lang-es.svg)](frame-pickups.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/frame-pickups.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/frame-pickups.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Shared edges](frame-boundaries.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [gap_plan](gaps.md) · [Converter](../../../../../../examples/sdk/phoneme-window/boundaries.py) · [Python](../../../../../../examples/sdk/phoneme-window/check_frame_pickups.py) · [rest-edge/1](rest-resume.md) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_frame_pickups.mjs)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48 kHz · mono s16le · [12000,220980)  
`frame_boundaries(raw, request, *, tolerance_frames=0) -> (changes, offsets)` · `xsampa_host.render(..., frame_moves=request)`  
`input.ostf` · 120 → 60 BPM @ tick 2700 · `voice.lead` · `alto.demo`  
`intro.json` → v2 · `frames.json` + `before.ostf` + `journal.json` → v3

| 0.wav | first /s/ | rest [start,end) | silent frames | vowel onset |
|---|---:|---|---:|---:|
| base | 21000 | [66000,70500) | 4500 | 76500 |
| intro | 18000 | [66000,69000) | 3000 | 76500 |
| rest | 21000 | [61500,66000) | 4500 | 76500 |

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_frame_pickups.py build/pickup-demo
node examples/sdk/phoneme-window/receive_frame_pickups.mjs build/pickup-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH = absolute `sdk/python/src`

```python
from check_frame_pickups import inputs, frame_boundaries
source, saved, request, first = inputs()
plan, offsets = frame_boundaries(source, request)
assert plan["version"] == 3 and plan["startFrame"] == 12000
assert [m["toTick"] for m in offsets] == [2640, 2460]
```

## en

Use absolute song frames and pin startFrame to the first output sample. eventId moves an isolated onset before a vowel anchored to the note. releaseId moves a note-aligned phone’s end before a rest. The two edges can move together in either order. A stale position, origin conflict, overlap or collapsed rest raises ValueError. Shared boundaries still work without startFrame. The rest take also selects /a/ instead of /i/ to exercise a manual override. Both edits rebuilt the lead and reused the lower voice. Node verified silence in the lead only and exact fresh IPA matches for both stems and mix. One reference engine, no listening, DAW or realtime test.

## ja

曲頭からの絶対フレームを使い、出力先頭を startFrame で固定します。eventId でノート開始に固定した母音の前の独立した子音を、releaseId で休符直前のノート頭から始まる音素の終端を動かします。休符の両端は指定順に依存せず同時に動かせます。古い位置・出力開始位置の不一致・重複・休符の消失は ValueError になります。従来の隣接境界だけなら startFrame は省略できます。rest では試験用に母音も /i/ から /a/ に変更しました。どちらも主声部を全体合成し、下声を再利用しました。Node.jsで主声部の無音を確認し、両声部とミックスがIPAからの全体合成に一致しました。参照エンジン1種で、試聴・実DAW・リアルタイムは未検証です。

## es

Use muestras absolutas desde el inicio y fije startFrame al origen de salida. eventId desplaza el inicio aislado anterior a la vocal anclada a la nota. releaseId ajusta el final del fonema que empieza en la nota antes del silencio. Se pueden mover ambos extremos en cualquier orden. Posiciones obsoletas, orígenes incompatibles, solapamientos o silencios anulados generan ValueError. Los límites compartidos siguen admitiendo omitir startFrame. En rest se cambió también /i/ por /a/. Se regeneró la voz principal y se reutilizó la inferior. Node comprobó el silencio en la principal y la igualdad de pistas y mezcla con IPA completo. Un motor, sin escucha, DAW ni tiempo real.

## zh

使用从歌曲起点算起的绝对帧，以 startFrame 固定输出起点。eventId 移动音符起点元音之前的独立辅音起点，releaseId 调整从音符起点开始且位于休止前的音素终点。两端可按任意顺序一起移动。过期位置、起点冲突、重叠或休止消失触发 ValueError。仅编辑共享边界时仍可省略 startFrame。rest 测试还把 /i/ 改为 /a/。两次均重算主声部并复用低声部。Node 验证主声部静音，并确认分轨及混音与完整 IPA 合成一致。仅一种参考引擎，未验证听感、实际 DAW 或实时处理。
