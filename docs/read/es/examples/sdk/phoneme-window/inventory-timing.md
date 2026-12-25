# recall_timing · offline-inventory/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/inventory-timing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/inventory-timing.md) [![Español](../../../../../images/nav/lang-es.svg)](inventory-timing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/inventory-timing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/inventory-timing.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/inventory_exchange.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_inventory_timing.py) · [render_timing](inventory-resume.md) · [Inventory](inventory-exchange.md) · [Frames](frame-boundaries.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 960 PPQ · 120 → 60 BPM

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_inventory_timing.py build/inventory-timing-demo
```

`recall_timing(exported, edited, request, tables, bindings, pins, *, receipt) -> (bytes | None, dict)`

```text
request = dict(sourceSha256=sha256(exported).hexdigest(), rateHz=48000,
               moves=[dict(voiceId="voice.lead", left="a.lead.1", right="s.lead.2",
                           fromFrame=70500, toFrame=66000)])
ipa, report = recall_timing(exported, edited, request, tables, bindings, pins, receipt=receipt)
```

| voice.lead · s.lead.2 | song tick | frame | ms |
|---|---:|---:|---:|
| before.wav | 2760 | 70500 | 1468.75 |
| tempo | 2700 | 67500 | 1406.25 |
| after.wav | 2640 | 66000 | 1375.00 |

## en

Use a new output folder. Supply the original exported bytes, edited bytes and a separately approved frame request. The host replays the moves on IPA and compares the entire re-exported JSON object. Exact frames only. On success retain report.receipt for the edited bytes. Inspect diagnostics on refusal. Invalid inputs and stale requests can raise ValueError. Six negative cases. Both stems and mix matched direct IPA editing over [21000,133000). The lower voice stayed unchanged. Lead differences extended from frame 66001 to 132999, so do not assume suffix reuse. No listening, commercial host or realtime tests.

## ja

新しい出力先を指定します。書き出し時と編集後のバイト列に加え、ホストが別途確認した移動指示を渡します。IPA上で指示を再現して再出力し、JSON全体を照合します。フレームの丸め誤差は許容しません。成功時は編集後のファイルと report.receipt を保存します。拒否時は diagnostics を確認します。入力不正や古い指示では ValueError になる場合があります。拒否6例を確認しました。区間 [21000,133000) で両声部とミックスはIPA直接編集時と一致しました。下声部は編集前とも一致しました。主声部の差は66001～132999フレームに及ぶため、後続音の再利用は保証できません。聴感、市販ホスト、実時間動作は未検証です。

## es

Use una carpeta nueva. Pase los bytes exportados, los editados y una solicitud aprobada por separado. El host reproduce los cambios en IPA y compara el objeto JSON completo tras exportarlo. Solo acepta posiciones exactas. Guarde report.receipt con el archivo editado. Consulte diagnostics en caso de rechazo. Las entradas inválidas o solicitudes desactualizadas pueden generar ValueError. Se comprobaron seis rechazos. Ambas voces y la mezcla coincidieron con la edición directa en IPA en [21000,133000). La voz inferior no cambió. La principal presentó diferencias desde 66001 hasta 132999, sin garantía de reutilizar el final. Sin pruebas de escucha, host comercial ni tiempo real.

## zh

使用新目录。提供原始导出字节、编辑后字节和宿主独立确认的移动请求。在 IPA 上重放编辑并重新导出，比较整个 JSON 对象，只接受精确帧位置。成功后将 report.receipt 与编辑后的文件一起保存。拒绝时查看 diagnostics。无效输入或过期请求可能引发 ValueError。验证了六个拒绝案例。在 [21000,133000) 内，两声部和混音均与直接编辑 IPA 一致。低声部保持不变。主声部差异从 66001 延续到 132999，不能保证后续音频可复用。未验证听感、商业宿主或实时运行。
