# RegionCache · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/cache.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/cache.md) [![Español](../../../../../images/nav/lang-es.svg)](cache.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/cache.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/cache.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [frame_moves / region](edge.md) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_cache.py) · [pitch_edit](edit-r.md) · [Region](score-region.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · IPA · corro

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_region_cache.py build/cache-demo
```

`RegionCache(folder=None)` · `render_score_region(..., cache=None) → (region, audit)` · `audit["regionReuse"][voiceId]["mode"]`

| Input | Lead | Harmony | Render calls |
|---|---|---|---:|
| Empty cache → compact +100 cents | full | full | 2 |
| Original receipt −100 → compact +100 | partial | reused | 1 |
| compact +100 → +40 | partial | reused | 1 |
| [74100,81000) → [73500,85000) | reused | reused | 0 |
| compact → extended +40 | full | reused | 1 |

## en

Use a fresh directory. Pass the same RegionCache to serial previews. Start empty or load a trusted local render folder (Path). Omitting cache retains the original behavior. The cache stores one complete set of stems and checkpoints, replacing it only after a successful mix. Each preview still queries capabilities and validates the source. Two stale reviews and damaged data were rejected. A simulated mix failure preserved the previous take. Requests in JSON, full PCM, checkpoints and cropped audio matched independent renders. No speed, listening, commercial DAW or realtime tests.

## ja

新しい出力先で実行します。空の RegionCache または信頼できるローカル合成結果のフォルダー（Path）から作った同じインスタンスを、順番に試聴へ渡します。省略時の動作は従来どおりです。全声部の音声と再開状態を1回分保持し、ミックス成功後に更新します。試聴位置だけの変更でも対応機能の照会と入力検証は行います。古い確認結果2件と破損データを拒否し、ミックス失敗を模擬した後も直前の合成結果を維持しました。JSON要求、全長PCM、再開状態、切り出し音声を独立した全体合成と照合しました。速度、聴感、市販DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Pase la misma RegionCache a vistas previas sucesivas, vacía o desde una carpeta local de confianza (Path). Sin caché se conserva el comportamiento anterior. Se guarda un conjunto completo de voces y estados y solo se sustituye tras mezclar con éxito. Se consultan las capacidades y se valida la entrada cada vez. Se rechazaron dos revisiones obsoletas y datos dañados. Un fallo de mezcla simulado conservó la toma previa. Las solicitudes JSON, el PCM, los estados y los recortes coincidieron con síntesis independientes. Sin pruebas de velocidad, escucha, DAW comercial ni tiempo real.

## zh

使用新目录。按顺序向试听传入同一个 RegionCache，可从空缓存或可信的本地合成目录（Path）开始。省略时保持原行为。缓存保存一整套声部及恢复状态，仅在混音成功后更新。每次仍查询能力并验证输入。拒绝两次过期审核和损坏数据，模拟混音失败后仍保留上次结果。JSON 请求、完整 PCM、恢复状态与音频切片均和独立完整合成一致。未测速度、听感、商业 DAW 或实时处理。
