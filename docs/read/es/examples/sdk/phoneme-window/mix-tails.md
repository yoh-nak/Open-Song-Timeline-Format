# offline-mix/2 · --smooth-tail-end

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/mix-tails.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/mix-tails.md) [![Español](../../../../../images/nav/lang-es.svg)](mix-tails.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/mix-tails.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/mix-tails.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_mix_tails.py) · [stem-suffix/1](mix-resize.md) · [Node.js](mix-patch.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · mono s16le · 48 kHz · startFrame 12000

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_mix_tails.py build/mix-tails-demo
```

| Voice | Singer | Changed interval [frame, frame) | End | Last 288 samples Σ PCM² off → on |
|---|---|---|---:|---:|
| lower | compact-wide | [240207, 240456) | 240480 | 380863 → 318247 |
| lead | extended | [252235, 252419) | 252480 | 13575 → 12149 |

## en

In a new output directory, the host shortens the final lower note and its IPA event in memory to 720 ticks. The optional reference engine flag multiplies the last 6 ms of the 10 ms release by a cubic smoothstep falling to zero. The engine ID changes. Only the affected voice is rendered again. The independent Node receiver applies each edit, both together and undo. Both stems and the mix match the targets byte for byte, including the lead after the lower voice ends. Restart from the last event also matches. Fixed layout across edits. No SDK API or ABI change, listening test, commercial DAW or realtime evidence.

## ja

新しい出力先で実行します。ホストは下声の最後のノートとIPAイベントをメモリ上で720 tickに短縮します。参照エンジンのオプションを有効にすると、10 msの余韻の最後の6 msに三次曲線でゼロに下がるゲインを掛けます。エンジンIDが変わり、指定した声部だけを再合成します。独立したNode.js受信側で各声部の変更、両方の変更、取り消しを検証しました。下声終了後の主声を含め、各声部とミックスは比較対象とバイト単位で一致しました。最終音素からの再開も一致しました。編集前後の配置と長さは固定です。SDKのAPI・ABI変更はありません。試聴、商用DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. El host acorta en memoria la última nota inferior y su evento IPA a 720 ticks. La opción del motor de referencia atenúa hasta cero los últimos 6 ms de una cola de 10 ms mediante una curva cúbica. Cambia el ID del motor y se vuelve a sintetizar solo la voz seleccionada. El receptor Node independiente comprobó cada cambio, ambos juntos y la reversión. Las voces y la mezcla coinciden byte por byte, incluso después de terminar la voz inferior. También coincide la reanudación desde el último evento. Posiciones y longitudes fijas entre ediciones. Sin cambios de API o ABI del SDK ni pruebas auditivas, en DAW comerciales o en tiempo real.

## zh

请使用新目录。宿主在内存中将低声部末音符及其 IPA 事件缩短至 720 tick。参考引擎可选用三次曲线将 10 ms 尾音的最后 6 ms 渐弱至零。引擎 ID 随之改变，只有指定声部需要重新合成。独立 Node 接收端验证了单独修改、同时修改和撤销。声部和混音均与目标逐字节一致，包括低声部结束后的主声部。从最后一个事件恢复也一致。编辑前后位置和长度固定。SDK API 和 ABI 未变。未做听评、商用 DAW 或实时验证。
