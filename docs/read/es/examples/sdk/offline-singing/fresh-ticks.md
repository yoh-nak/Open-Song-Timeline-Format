# singing-transfer/2 · stored_ranges.mjs · --require-fresh

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/fresh-ticks.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/fresh-ticks.md) [![Español](../../../../../images/nav/lang-es.svg)](fresh-ticks.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/fresh-ticks.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/fresh-ticks.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[CLI](../../../../../../examples/sdk/offline-singing/stored_ranges.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_fresh_ticks.py) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_variants.mjs)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_fresh_ticks.py" fresh-test
$p="fresh-test/960"
$pin=Get-Content "$p/pin.txt"
$py=python -c "import sys; print(sys.executable)"
node "$d/stored_ranges.mjs" "$p/voices.ostfp" $pin extended extended exact "$p/ticks.json" new-export --require-fresh $py
~~~

~~~text
Windows x64 · Node 24.19.0 · CPython 3.12.14 · TypeScript SDK 1.1.27
PPQ       frames [19688,167792)       WAV = stored     resumedAt != null
960       /s/ → 97.5 BPM → rest → end  22 stems + 11 mix   21/22
960000    /s/ → 97.5 BPM → rest → end  22 stems + 11 mix   21/22
~~~

## ja

[区間ごとの発音置換](cast-ranges.md#ja)

[保存音声の区間指定](stored-ticks.md#ja)に `--require-fresh PYTHON` を追加すると、ホストが指定した信頼できるPythonで両声部を再合成します。既定は保存音声の再生です。実運用では別経路で確認したアーカイブのSHA-256を渡してください。保存PCMと一致することが必須なので、音源を差し替えて新しい歌声を作る用途には使えません。

`selection.json` の `route` は `resynthesized`、`render` は声部別の処理範囲（contextPcm）と再開フレーム（resumedAt、状態未使用ならnull）を記録します。Pythonがない場合を含め、片方でも再合成できないと異常終了します。完了済みの区間は残るため、終了コードが0の場合だけ一括採用してください。実機DAW・リアルタイム・聴感・言語ごとの自然さは未評価です。

## en

[IPA by selection](cast-ranges.md#en)

Append `--require-fresh PYTHON` to a [stored selection](stored-ticks.md#en) to regenerate both voices using trusted host Python. Playback remains the default. Supply an independently verified archive SHA-256 in production. Exact stored PCM is required, so this checks reproducibility and cannot audition a different engine.

In selection.json, route is resynthesized and render gives each contextPcm and resumedAt frame (null without state). Either voice failing, including missing Python, exits nonzero. Earlier windows remain. Accept the batch only on exit zero. DAW, real-time, listening and language quality remain untested.

## es

[Sustituciones por intervalo](cast-ranges.md#es)

Añada `--require-fresh PYTHON` a la [selección guardada](stored-ticks.md#es) para regenerar ambas voces con un Python de confianza del anfitrión. Por defecto se reproduce el audio guardado. Verifique el SHA-256 del archivo por otra vía. El PCM debe coincidir exactamente, por lo que no sirve para probar otro motor.

En selection.json, route vale resynthesized y render indica contextPcm y el fotograma resumedAt por voz (null sin estado). Si falla una voz o falta Python, el código de salida es distinto de cero. Los intervalos anteriores se conservan. Acepte el lote solo con código cero. No se evaluaron DAW, tiempo real, escucha ni calidad por idioma.

## zh

[选区发音替换](cast-ranges.md#zh)

在[保存音频选区](stored-ticks.md#zh)后添加 `--require-fresh PYTHON`，使用宿主指定的可信 Python 重新合成两个声部。默认播放保存音频。实际使用时请独立核验归档 SHA-256。PCM 必须完全一致，因此不能用来试听其他引擎。

selection.json 的 route 为 resynthesized，render 记录各声部的 contextPcm 和恢复帧 resumedAt（未使用状态时为 null）。任一声部失败或缺少 Python 时返回非零退出码。之前完成的区间会保留，仅在退出码为零时接受整批结果。尚未评估实际 DAW、实时运行、听感和各语言的自然度。
