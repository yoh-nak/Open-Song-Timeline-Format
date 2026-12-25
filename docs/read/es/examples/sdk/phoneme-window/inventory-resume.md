# render_timing · offline-inventory/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/inventory-resume.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/inventory-resume.md) [![Español](../../../../../images/nav/lang-es.svg)](inventory-resume.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/inventory-resume.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/inventory-resume.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/inventory_exchange.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_inventory_resume.py) · [switch_inventory](inventory-switch.md) · [Request](inventory-timing.md) · [Pins](inventory-exchange.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 120 → 60 BPM · s.lead.2 · 70500 → 66000

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_inventory_resume.py build/inventory-resume-demo
```

`render_timing(exported, edited, request, tables, bindings, pins, *, receipt, dest, default, routes=None, reuse=None, language_policies=None) -> (reports | None, audit)`

```text
reports, audit = render_timing(exported, edited, request, tables, bindings, pins,
    receipt=receipt, dest=root/"incremental", default=options["default"],
    routes=options["routes"], reuse=root/"base")
```

| Frame | voice.lead | voice.lower |
|---:|---|---|
| 12000 | PCM start | PCM start |
| 24000 | resume | reused |
| 46560 | replace after 22560 verified frames | reused |
| 66001 | first changed sample | reused |
| 220980 | end exclusive | end exclusive |

## en

Use a new output directory and trusted local commands. Supply the original export receipt and optionally the previous render directory. Keep audit.receipt for the edited bytes on success. See diagnostics on rejection. Invalid input or cache can raise ValueError. One lead synthesis request, none for the lower part. A repeat required no synthesis. Capability probes are excluded. Both jobs, checkpoints, stems and mix matched a fresh render of the independently edited IPA score with identical serialization. Whitespace affects source and request IDs. No speed, listening, DAW or realtime claims.

## ja

新しい出力先とホストが信頼する実行コマンドを指定します。書き出し時の照合記録を渡し、必要に応じて前回の合成先を reuse に指定します。成功時は編集後のバイト列と audit.receipt を保管します。拒否時は diagnostics を確認します。不正な入力やキャッシュは ValueError になる場合があります。能力照会を除く合成要求は主声部1回、下声部0回、同じ編集の再実行時は両方0回でした。別途IPAを直接編集して同じ書式で保存し、全体合成と比較すると、合成要求、再開用状態、両声部とミックスが一致しました。空白の変更は入力ハッシュと要求IDに影響します。速度、聴感、実DAW、実時間動作は未検証です。

## es

Use un directorio nuevo y comandos locales de confianza. Pase el comprobante original y, si procede, el directorio anterior en reuse. Guarde audit.receipt con los bytes editados. Consulte diagnostics ante rechazos. Una entrada o caché inválida puede generar ValueError. Sin contar consultas de capacidades, hubo una solicitud de síntesis para la voz principal y ninguna para la inferior. Al repetir no hubo síntesis. Solicitudes, estados, voces y mezcla coincidieron con una síntesis completa de la edición IPA independiente con idéntica serialización. Los espacios afectan a los identificadores. Sin medir velocidad, escucha, DAW ni tiempo real.

## zh

指定新输出目录和可信本地命令。传入原导出记录，按需在 reuse 中指定上次合成目录。成功后将 audit.receipt 与编辑后的字节一起保存。拒绝时查看 diagnostics。无效输入或缓存可能引发 ValueError。不计能力查询，主声部发出一次合成请求，低声部为零。重复时两者均为零。独立编辑 IPA 并以相同格式序列化后，全量合成的请求、恢复状态、两声部及混音均一致。空格会影响输入摘要及请求标识。未验证速度、听感、实际 DAW 或实时运行。
