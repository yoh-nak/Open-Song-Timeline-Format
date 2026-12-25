# offline-mix/2 · stem-suffix/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/mix-resize.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/mix-resize.md) [![Español](../../../../../images/nav/lang-es.svg)](mix-resize.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/mix-resize.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/mix-resize.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/stem_patch.py) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_stem_patch.mjs) · [Host](../../../../../../examples/sdk/phoneme-window/check_mix_resize.py) · [--final-rest-resize](rest-resize.md) · [Receiver](../../../../../../examples/sdk/phoneme-window/check_mix_resize.mjs) · [Fixed](mix-tails.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · mono s16le · 48 kHz · startFrame 12000 · ≤32 s · extended + compact-wide

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_mix_resize.py build/mix-resize-demo
```

```text
make_stem_suffix(before, after, voice_id) -> (header, bytes)
applyMixWithResizes({before, after, mix, stems, patches, hashes}) -> {mix, stems, ranges}
header = {format:"stem-suffix/1", voiceId, origin, frames, beforeId, afterId,
          beforeSha256, afterSha256, startFrame, endFrame}
payload = newPCM[2*(startFrame-origin) : 2*(endFrame-origin)]
```

| Lower IPA ɛ + note (ticks) | Remix [frame, frame) | New mix end |
|---|---|---:|
| 720 → 840 | [239147, 246480) | 252480 |
| 840 → 1080 | [245141, 258480) | 258480 |
| 1080 → 840 | [245141, 252480) | 252480 |
| 840 → 720 | [239147, 246480) | 252480 |

## en

Use a new output directory. After changing a final note, supply verified render directories to Python. Keep the origin and voice IDs fixed. frames counts old samples, startFrame marks the first replaced sample and endFrame is the new exclusive end, including release. Send stem-patch/1 for equal lengths. Supply trusted plans and target hashes separately as in [the fixed receiver](mix-patch.md#en). Invalid bindings, lengths or hashes throw before publication. All four reconstructions matched full renders including the surviving voice after truncation. Ranges cover the new buffer only. Replace the entire buffer and discard any removed tail. Offline reference only, no listening, DAW or realtime tests.

## ja

新しい出力先で実行します。最終音の変更前後で検証済みの合成結果をPythonに渡します。開始位置と声部IDは固定です。framesは元のサンプル数、startFrameは差し替え開始位置、endFrameは余韻を含む新しい終了位置で、その位置のサンプルは含みません。長さが同じ声部にはstem-patch/1を使います。[固定長の例](mix-patch.md#ja)と同様に信頼できる計画と照合用ハッシュを別途渡します。識別子、長さ、ハッシュの不一致は更新前に例外になります。短縮後に残る主声を含め4通りとも全体合成と一致しました。rangesは新しいバッファ内の再計算範囲です。バッファ全体を交換し、短縮時は古い末尾を破棄してください。オフライン参照例で、試聴・DAW・リアルタイム処理は未検証です。

## es

Use una carpeta nueva y dos renders verificados con el mismo origen e identificadores de voz. frames cuenta las muestras anteriores, startFrame inicia el reemplazo y endFrame es el fin exclusivo nuevo con la cola. Use stem-patch/1 para longitudes iguales. Entregue planes y hashes fiables por separado como en el [ejemplo fijo](mix-patch.md#es). Los errores de identidad, longitud o hash lanzan una excepción antes de publicar. Los cuatro casos coinciden con la síntesis completa. ranges solo cubre el nuevo búfer. Sustituya todo el búfer y descarte la cola sobrante. Sin pruebas auditivas, de DAW ni en tiempo real.

## zh

使用新目录，传入两个已验证的渲染目录，保持起点及声部 ID 不变。frames 是原采样数，startFrame 是替换起点，endFrame 是含尾音的新结束位置，不含该帧。等长声部使用 stem-patch/1。按[等长示例](mix-patch.md#zh)独立提供可信计划及哈希。标识、长度或哈希不符时在发布前抛出异常。四种结果均与完整合成一致。ranges 仅覆盖新缓冲区，请整体替换并丢弃旧尾部。离线参考示例，未做听评、DAW 或实时测试。
