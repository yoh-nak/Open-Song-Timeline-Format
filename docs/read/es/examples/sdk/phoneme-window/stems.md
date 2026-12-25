# offline-cast/1 · OSTFP · stems

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/stems.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/stems.md) [![Español](../../../../../images/nav/lang-es.svg)](stems.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/stems.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/stems.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Mix](backup.md) · [Hybrid](hybrid.md) · [Host](../../../../../../examples/sdk/phoneme-window/cast_fallback.py) · [Receiver](../../../../../../examples/sdk/phoneme-window/read_cast.mjs) · [Test](../../../../../../examples/sdk/phoneme-window/check_cast_stems.py)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · built `sdk/typescript/dist/index.js`

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_cast_stems.py build/voice-stems
```

`deliver(path, source, saved, registry, *, include_stems=False, **settings) -> str`  
`bounce(source, saved, registry, start, end, *, project, approved, voice_id=None, hybrid=False, **settings) -> dict`  
`voice_id=None` → `mix` · `voice_id="voice.lead"` → `voiceId`, `audio` (bytes)  
`assets/clock.json` → `stems[i]` = `voiceId`, `frameCount`, `wavSha256` · UTF-8 byte order

```text
48 kHz mono s16le         12000    104000..116000    252480
voice.lead   stem.0.wav     |────────── A ─────────────|
voice.lower  stem.1.wav     |────────── B ─────────────|
             mix.wav        |──── floor((A+B)/2) ──────|
```

## en

Use include_stems=True to preserve the isolated, unscaled voices for solo playback. The host returns absolute [start,end) frames. By default, if any route is unavailable, the receiver uses the approved archive for the entire request. It verifies every stem and reconstructs the full mix before slicing. Shorter tails contribute silence. Unknown voices, reordered entries, an altered sample outside the range and solo requests on mix-only projects raised ValueError. Both voices matched 12,000 freshly synthesized frames each. The mix matched all 240,480 frames. Limit 4 MB and 16 voices, tested with two. No commercial DAW, listening or realtime test.

## ja

主旋律やコーラスを単独で再生するには、保存時に include_stems=True を指定します。ミックス前の各声部を元の振幅で保存し、絶対フレームの半開区間 [start,end) を返します。既定では音源が一つでも不足すれば、その要求全体に確認済みの保存音声を使います。受け側は全声部を検証し、短い末尾を無音で補って全体を再ミックスしてから切り出します。未知の声部、順序の入れ替え、指定区間外のサンプル変更、ミックスしかない場合の単独再生は ValueError で拒否しました。再合成と各声部12,000フレームが一致し、ミックスも全240,480フレームが一致しました。上限4 MB・16声部のうち2声部で検証。市販DAW、聴感、リアルタイム動作は未検証です。

## es

Use include_stems=True para conservar cada voz sin atenuar y escucharla por separado en el intervalo absoluto [start,end). Por defecto, si falta una ruta, toda la petición usa el archivo aprobado. El receptor valida cada pista y reconstruye la mezcla completa antes de recortar, añadiendo silencio al final de las pistas cortas. Se rechazaron con ValueError una voz desconocida, el cambio de orden, una muestra alterada fuera del intervalo y la solicitud de una voz sin pistas separadas. Coincidieron 12 000 cuadros por voz y los 240 480 de la mezcla. Límite de 4 MB y 16 voces, probado con dos. Sin DAW comercial, escucha ni tiempo real.

## zh

使用 include_stems=True 保存混音前原始振幅的独立声部，按绝对帧区间 [start,end) 单独播放。默认情况下，缺少任一音源时，整个请求使用已确认的存档。接收端验证全部声部，将较短的尾部补零，重建完整混音后再截取。未知声部、索引顺序变化、区间外样本变化以及从纯混音文件请求独立声部均触发 ValueError。每个声部与重新合成的 12,000 帧一致，混音全部 240,480 帧一致。上限为 4 MB 和 16 个声部，实测两个声部。未验证商业 DAW、听感或实时运行。
