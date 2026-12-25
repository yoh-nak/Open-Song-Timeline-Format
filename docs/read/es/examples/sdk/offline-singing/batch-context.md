# offline-singing/0.2 · checkpoint_batch.py --share-context

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/batch-context.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/batch-context.md) [![Español](../../../../../images/nav/lang-es.svg)](batch-context.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/batch-context.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/batch-context.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/checkpoint_batch.py) · [Test](../../../../../../examples/sdk/offline-singing/check_batch_context.py) · [Fixture](../../../../../../examples/sdk/offline-singing/check_repeat_fall.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_repeat_fall.py repeat-test
python -B -X utf8 examples/sdk/offline-singing/check_batch_context.py repeat-test context-test
~~~

~~~text
checkpoint_batch.py --share-context FOLDER INDEX RANGES.json DEST ENGINE [ARGS...]
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · 9 selections
lower / extended / 100 BPM
8 renders → 3 renders    830160 → 411120 PCM body frames
  [24000,149040)      [60000,203040)      [108000,251040)
context-test/ranges.json
context-test/clips/0/excerpt.wav … context-test/clips/8/excerpt.wav
~~~

## ja

[区間の一括合成](batch-pcm.md#ja) に `--share-context` を付けると、同じ声部の離れた区間でも、再開位置と先読みを含む合成範囲が一方に収まる場合は1回の合成で取り出せます。時刻順に処理し、直前の保留中の範囲とだけ比較します。部分的に重なるだけの範囲は別々に合成します。指定しない場合は従来どおりです。

出力は指定順で重複を保持します。JSONの `pcm` は選択範囲、`contextPcm` と診断は共有した合成範囲です。[最初の発音より前](leading-audio.md#ja)も指定できます。余韻は対象外です。主旋律2組と下声部4組の計54件が保存済みPCMと一致しました。上表は同じ入力で両方式の合成呼び出しを数えた結果です。能力照会は別です。所要時間、実DAW、リアルタイム、聴感は未評価です。

## en

Add `--share-context` to the [batch host](batch-pcm.md#en) to share a render when one required context including checkpoint and lookahead contains another on the same stem. In time order, compare only with the pending context. Partial overlaps remain separate. The default is unchanged.

Outputs retain input order and duplicates. JSON `pcm` describes the selection. `contextPcm` and diagnostics cover the shared render. [Leading frames](leading-audio.md#en) are included. Tails are excluded. All 54 selections across two lead and four lower batches matched saved PCM. The table counts render calls for both modes on the same input, excluding capability queries. Elapsed time, DAW use, real-time use and listening remain untested.

## es

Añada `--share-context` al [anfitrión](batch-pcm.md#es) para compartir una síntesis si un contexto con punto de control y anticipación contiene al otro en la misma voz. Se compara en orden temporal solo con el contexto pendiente. Los solapamientos parciales quedan separados. Se mantiene el modo predeterminado.

Se conservan orden y duplicados. En JSON, `pcm` describe la selección. `contextPcm` y los diagnósticos cubren la síntesis compartida. Se admiten los [cuadros iniciales](leading-audio.md#es) y se excluye la cola. Las 54 selecciones de dos lotes principales y cuatro graves coincidieron con el PCM guardado. La tabla cuenta llamadas de síntesis sin consultas de capacidades. No se evaluaron tiempos, DAW, tiempo real ni escucha.

## zh

在[批量宿主](batch-pcm.md#zh)中添加 `--share-context`。同一声部内，若一个包含检查点及前瞻的合成范围完全覆盖另一个，则共享一次合成。按时间顺序仅与当前待处理范围比较。只有部分重叠时分别合成。默认行为不变。

输出保留输入顺序和重复项。JSON的 `pcm` 表示选区，`contextPcm` 和诊断对应共享合成范围。支持[首个检查点前的帧](leading-audio.md#zh)，不含余音。主唱两批和低声部四批共54个选区均与已保存PCM一致。上表统计同一输入的合成调用次数，不含能力查询。尚未评估耗时、实际DAW、实时运行及听感。
