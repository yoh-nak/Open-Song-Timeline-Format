# render_region · offline-singing/0.2 · offline-singer/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/region-ends.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/region-ends.md) [![Español](../../../../../images/nav/lang-es.svg)](region-ends.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/region-ends.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/region-ends.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/offline-singing/render_region.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_ends.py) · [Bank](formant-bank.md) · [PCM](render-region.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48 kHz mono s16le

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_region_ends.py build/region-ends-demo
```

`render_region(folder, source_sha256, routes, start, end, *, singer_bindings=None, pad_ended=False, allow_full=False) -> dict`

| Source | [start, end) | voice.lead paddingFrames | voice.lower paddingFrames |
|---|---|---:|---:|
| alto.demo + extended | [239980, 240600) | 120 | 0 |
| alto.demo + extended | [240480, 252480) | 12000 | 0 |
| Python + Node.js | [155980, 156600) | 120 | 0 |
| Python + Node.js | [156480, 156960) | 480 | 0 |

## en

Use a new directory. Pass host-selected `singer_bindings` by voice ID for all voices to check singer, model and bank before launching engines. With `pad_ended=True`, a verified stem gets zeros only after its tail, up to the latest stem end. A fully padded voice still needs matching capabilities but receives no render call. Its requestId and renderStartFrame are None. Use `allow_full=True` to re-render a deterministic engine without checkpoints from its original start. Defaults retain the common extent and checkpoint requirement. Invalid policies, mismatched pins, unsupported phones and divergent audio raise ValueError. All four mixes matched the original with the same divisor. Trusted prior renders only. No listening, DAW or realtime tests.

## ja

新しい出力先を指定します。ホストが選択した全声部の `singer_bindings` を声部ID別に渡すと、起動前にシンガー、モデル、音源を照合します。`pad_ended=True` では確認済みの余韻が終わった後だけ、最も遅い声部の終端まで無音で補えます。全区間が無音補完になる声部も能力を照合しますが、合成要求は送らず requestId と renderStartFrame は None にします。`allow_full=True` で再開状態を持たない再現可能なエンジンを元の先頭から再合成できます。既定では共通範囲と再開状態が必要です。設定不正、音源不一致、未対応音素、波形不一致は ValueError になります。4区間とも同じ除数で混ぜたPCMが元のミックスと一致しました。信頼できる合成記録が必要です。試聴、実DAW、実時間動作は未検証です。

## es

Use un directorio nuevo. Pase `singer_bindings` para todas las voces por ID para comprobar cantante, modelo y banco antes del arranque. Con `pad_ended=True` se añaden ceros solo tras la cola verificada y hasta el último final. Si toda la región se rellena, se comprueban capacidades sin solicitar síntesis y requestId y renderStartFrame son None. Con `allow_full=True` un motor determinista sin estados vuelve a sintetizar desde el inicio original. Por defecto se requieren el intervalo común y estados. Una política inválida, identidad distinta, fonema no admitido o audio diferente produce ValueError. Las cuatro mezclas coincidieron con el mismo divisor. Se requieren registros fiables. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。按声部 ID 提供所有声部的 `singer_bindings`，启动前核对歌手、模型和音库。`pad_ended=True` 仅在已验证尾音结束后补零，最多补到最后一个声部的终点。整段补零的声部仍需核对能力，但不发送合成请求，requestId 和 renderStartFrame 均为 None。`allow_full=True` 允许没有检查点的确定性引擎从原始起点完整重合成。默认仍要求共同范围和检查点。策略无效、身份不符、音素不支持或波形不同均引发 ValueError。使用相同除数时四段混音与原始结果一致。需要可信的合成记录。未验证听感、实际 DAW 或实时运行。
