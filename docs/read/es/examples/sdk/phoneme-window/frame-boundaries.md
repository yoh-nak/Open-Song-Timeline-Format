# Frame boundaries · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/frame-boundaries.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/frame-boundaries.md) [![Español](../../../../../images/nav/lang-es.svg)](frame-boundaries.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/frame-boundaries.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/frame-boundaries.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Batch](saved-batch.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [frame_moves / region](edge.md) · [Ticks](../../../../../../examples/sdk/phoneme-window/boundaries.py) · [eventId / releaseId](frame-pickups.md) · [Python](../../../../../../examples/sdk/phoneme-window/check_frame_boundaries.py) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_frame_boundaries.mjs)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48000 Hz · mono s16le  
`boundaries.frame_boundaries(raw, request, *, tolerance_frames=0) -> (changes, offsets)`  
`xsampa_host.render(..., frame_moves=None, tolerance_frames=0) -> (reports, audit)`  
`input.ostf` + `frames.json` + `journal.json` + `before.ostf` → `edited/mix.wav` · [23040,272640)  
`offsets.json` · `audit["frameEdits"]["moves"]` · errorFrames = actualFrame − toFrame  
`voice.lead` · /n/ → /i/ · PPQ 960 · 125 → 60 BPM @ tick 3840 · frame 92160

| edge | fromFrame → toFrame | fromTick → toTick | Δ frame | Δ tick |
|---|---|---|---:|---:|
| /n/ start | 90360 → 90960 | 3765 → 3790 | +600 | +25 |
| /i/ start | 92760 → 93360 | 3852 → 3864 | +600 | +12 |

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_frame_boundaries.py build/frame-demo
node examples/sdk/phoneme-window/receive_frame_boundaries.mjs build/frame-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH = absolute `sdk/python/src`

```python
from hashlib import sha256
from check_frame_boundaries import inputs, frame_boundaries
raw, saved, _ = inputs()
request = dict(sourceSha256=sha256(raw).hexdigest(), rateHz=48000, moves=[
    dict(voiceId="voice.lead", left="p.lead.5", right="pre.lead.6",
         fromFrame=90360, toFrame=90961)])
changes, offsets = frame_boundaries(raw, request, tolerance_frames=1)
assert changes["moves"][0]["toTick"] == 3790 and offsets[0]["errorFrames"] == -1
```

## en

Move shared adjacent phoneme edges in absolute song frames, using an explicit timeline duration and the score tempo map. Pass the request as frame_moves with saved_pronunciation. Use either frame_moves or the existing boundaries parameter. Default conversion requires an exact tick. A nonnegative integer tolerance allows a unique nearest tick. Stale input, ties, collapsed phones and out-of-range edits raise ValueError. Review covers the original request and rounding even when two edits land on the same tick. Four pronunciation choices and both moves resumed the lead at frame 70920 and reused the lower voice. Both stems and mix matched fresh IPA. Node checked 82 events and all 249600 mix frames. One reference engine, no listening, real DAW or realtime test.

## ja

隣接する音素の境界を曲頭からの絶対フレームで指定します。スコアに明記した曲の長さとテンポ変更を使います。発音の一括指定 saved_pronunciation と一緒に frame_moves を渡せます。既存のティック指定 boundaries とは併用できません。既定はティックに正確に一致する位置だけを受け付けます。許容幅を0以上の整数フレームで指定すると、最も近い位置が一意なら丸められます。古い入力、同距離、音素の消失、範囲外は ValueError になります。丸め先が同じでも元の指定と誤差を事前確認に含めます。発音4件と境界2か所を変更し、主声部は70920フレームから部分合成、下声は再利用しました。両声部とミックスがIPAからの全体合成と一致し、Node.jsで82音素とミックス全249600フレームを照合しました。参照エンジン1種で、試聴・実DAW・リアルタイムは未検証です。

## es

Indique los límites compartidos en muestras desde el inicio de la canción. Se requiere duración explícita y se aplica el mapa de tempo. Combine frame_moves con saved_pronunciation o use boundaries para pulsos. Por defecto se exige coincidencia exacta. Una tolerancia entera no negativa permite el pulso más cercano si es único. Datos obsoletos, empates, fonemas anulados y posiciones fuera de rango generan ValueError. La revisión incluye el redondeo y la posición solicitada. Cuatro pronunciaciones y dos límites reanudaron la voz principal en 70920 y reutilizaron la inferior. Pistas y mezcla coincidieron con IPA completo. Node verificó 82 eventos y 249600 muestras. Un motor, sin escucha, DAW ni tiempo real.

## zh

使用从歌曲起点算起的绝对帧移动相邻音素的共享边界。要求明确的歌曲长度并使用速度图。frame_moves 可与 saved_pronunciation 组合，不能同时使用 boundaries。默认要求精确匹配。指定非负整数帧容差后，仅可舍入到唯一最近的 tick。过期输入、等距、音素消失或越界触发 ValueError。预览核对包含原始位置和舍入误差。修改4个发音及2个边界后，主声部从70920帧续算，低声部复用。分轨及混音与完整 IPA 合成一致。Node 核对了82个音素及全部249600个混音帧。仅一个参考引擎，未验证听感、实际 DAW 或实时处理。
