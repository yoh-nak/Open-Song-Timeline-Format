# singing-transfer/2 · stored_ranges.mjs

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stored-ranges.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stored-ranges.md) [![Español](../../../../../images/nav/lang-es.svg)](stored-ranges.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stored-ranges.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stored-ranges.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Receiver](../../../../../../examples/sdk/offline-singing/stored_ranges.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_stored_ranges.py) · [Verification](../../../../../../examples/sdk/offline-singing/receive_variants.mjs) · [IPA](../../../../../../examples/sdk/offline-singing/compact.json)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
$pin=python -B -X utf8 "$d/make_transfer.py" voices.ostfp --mixed
python -B -X utf8 "$d/check_stored_ranges.py" voices.ostfp $pin stored-test
node "$d/stored_ranges.mjs" voices.ostfp $pin extended compact allow-approximation stored-test/mixed.json stored-output
~~~

~~~text
node stored_ranges.mjs OSTFP SHA256 LEAD LOWER POLICY RANGES.json NEW_DEST
Windows x64 · Node 24.19.0 · TypeScript SDK 1.1.27 · 48 kHz · mono s16le
[[21000,24000],[192000,204000],[251760,252480]]
21000       24000         192000       204000       252000        252480
| lead /s/  | vowels ...  | rest       | vowel ...  | 480 tail    |
NEW_DEST/0/{lead.wav,lower.wav,mix.wav,selection.json}
~~~

## ja

[tickで指定](stored-ticks.md#ja)

[ローカルWAVへの切り替え](empty-playback.md#ja) とは別に、保存音声を直接選ぶ受け側の例です。対象は2声部の `singing-transfer/2` です。実運用では信頼できる経路で別途取得したOSTFPのSHA-256を渡します。上のPythonは試験データの作成と検査用です。再生側はビルド済みTypeScript SDK、依存パッケージ、検証用の `compact.json` を使います。歌声エンジンは不要です。

各声部に保存済みのシンガーを指定します。発音置換は `exact` では拒否し、明示した `allow-approximation` で許可します。絶対フレームの半開区間を入力順に出力し、重複と余韻を保持します。JSONには `route: stored`、開始位置、長さ、余韻の長さ、声部ごとの置換履歴とPCM検証値を記録します。ミックスは両声部の平均を切り下げます。16区間で32声部ファイルと16ミックスが一致し、不正な入力8件を拒否しました。再合成、実DAW、リアルタイム、聴感はこの試験の対象外です。

## en

[Tick ranges](stored-ticks.md#en)

This playback-only receiver selects audio directly from a two-voice `singing-transfer/2` OSTFP, independently of [local WAV fallback](empty-playback.md#en). Supply an independently trusted archive SHA-256. Python above creates and tests the fixture. Playback uses the built TypeScript SDK with dependencies and the local `compact.json` rules. No singing engine is needed.

Select one stored singer per voice. Use `exact` to reject IPA substitutions or explicitly approve with `allow-approximation`. Absolute half-open ranges retain order, duplicates and tail frames. JSON records the stored route, start, length, tail count, per-voice substitutions and PCM hashes. The mix rounds the mean down. Sixteen selections matched 32 stem files and 16 mixes. Eight invalid inputs were rejected. Resynthesis, DAW operation, real-time use and listening were outside this test.

## es

[Intervalos en ticks](stored-ticks.md#es)

Este receptor reproduce directamente dos voces de un OSTFP `singing-transfer/2`, aparte del [WAV local](empty-playback.md#es). Use un SHA-256 fiable obtenido por separado. Python crea y comprueba el ejemplo. La reproducción usa el SDK TypeScript compilado con sus dependencias y las reglas de `compact.json`. No requiere motor de canto.

Elija un cantante guardado por voz. `exact` rechaza sustituciones IPA y `allow-approximation` las permite. Los intervalos absolutos con fin excluido conservan orden, duplicados y cola. El JSON registra ruta, inicio, longitud, cola, sustituciones por voz y huellas PCM. La mezcla redondea la media hacia abajo. Coincidieron 32 archivos de voz y 16 mezclas en 16 selecciones. Se rechazaron ocho entradas inválidas. No se evaluaron resíntesis, DAW, tiempo real ni escucha.

## zh

[按tick指定](stored-ticks.md#zh)

此接收端从双声部 `singing-transfer/2` OSTFP直接读取音频，独立于[本地WAV回退](empty-playback.md#zh)。请使用从可信渠道单独获取的归档SHA-256。Python用于生成并验证示例。回放需要已构建的TypeScript SDK、依赖项及本地 `compact.json` 规则，无需歌声引擎。

每个声部选择已保存的歌手。`exact` 拒绝IPA替换，`allow-approximation` 明确允许。绝对帧区间左闭右开，保留顺序、重复项及余音。JSON记录回放路径、起点、长度、余音帧数、各声部替换及PCM摘要。混音取两声部平均值并向下取整。16个选区的32个声部文件和16份混音均匹配，拒绝8个无效输入。本次未评估重新合成、实际DAW、实时运行及听感。
