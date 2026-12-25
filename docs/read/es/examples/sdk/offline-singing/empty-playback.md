# offline-singing/0.2 · --empty-exit-code

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/empty-playback.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/empty-playback.md) [![Español](../../../../../images/nav/lang-es.svg)](empty-playback.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/empty-playback.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/empty-playback.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Single selection](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py) · [Batch](../../../../../../examples/sdk/offline-singing/checkpoint_batch.py) · [Adapter test](../../../../../../examples/sdk/offline-singing/check_empty_playback.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_repeat_fall.py" repeat-test
python -B -X utf8 "$d/check_leading_audio.py" repeat-test pickup-test
python -B -X utf8 "$d/check_empty_playback.py" pickup-test/delayed refusal-test
python -B -X utf8 "$d/checkpoint_excerpt.py" --empty-exit-code 42 pickup-test/delayed 1 21001 24000 playback-test python -B "$d/check_empty_playback.py" adapter empty
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · voice.lower
selection             context                 source
[21001,24000)         [21000,96000)           verified-stem
[22000,22500)         [21000,96000)           verified-stem
[108000,109000)       first onset 108000      resynthesized
~~~

## ja

[最初の発音より前](leading-audio.md#ja) の要求で、先読み内にも音素がない場合に限り、信頼するアダプターが専用に予約した終了コードを `--empty-exit-code N`（1〜125）で指定できます。42はこの試験用の値です。既定はエラーです。能力照会に成功し、合成時に指定コードで拒否された場合だけ、元の要求・PCM・再開データと検証情報が一致したローカルWAVから切り出します。OSTFPの直接読み込みや発行元の認証は行いません。

指定時はJSONの `source` で保存音声と再合成を区別します。保存時の `contextRequestId` は拒否された要求です。`renderSha256` は元の声部の検証値です。別の終了コード、音素がある要求の拒否、WAVの改変、再合成の不一致はエラーです。試験用の外部プロセスで確認しました。実DAW、リアルタイム、聴感は未評価です。

## en

For [leading audio](leading-audio.md#en) with no events even in lookahead, set `--empty-exit-code N` (1–125) only to a code reserved by a trusted adapter for this refusal. The test uses 42. Default behavior is failure. Only after matching capabilities and that specific render exit may the host slice a trusted local WAV verified against the original request, PCM and checkpoints. This does not open OSTFP or authenticate the publisher.

With this option, JSON `source` distinguishes playback and synthesis. For playback, `contextRequestId` identifies the rejected request and `renderSha256` is the original stem receipt. Other exits, refusals with events, changed WAV bytes and synthesis mismatches fail. Tested with an external fixture process. DAW, real-time use and listening remain untested.

## es

Para [audio inicial](leading-audio.md#es) sin eventos incluso en la anticipación, indique en `--empty-exit-code N` (1–125) el código reservado por un adaptador fiable para este rechazo. Se probó con 42. Por defecto falla. Solo tras verificar capacidades y recibir ese código al sintetizar se usa un WAV local verificado con la solicitud original, PCM y puntos de control. No abre OSTFP ni autentica al editor.

El campo JSON `source` distingue reproducción y síntesis. En reproducción, `contextRequestId` identifica la solicitud rechazada y `renderSha256` verifica la voz original. Otros códigos, rechazos con eventos, WAV alterados y diferencias de síntesis fallan. Se probó un proceso externo de ejemplo. Faltan pruebas de DAW, tiempo real y escucha.

## zh

对于[起始音频](leading-audio.md#zh)，仅当前瞻内也没有音素时，才可通过 `--empty-exit-code N`（1至125）指定可信适配器为此拒绝情况保留的退出码。测试使用42，默认报错。能力匹配且合成返回指定退出码时，才会从按原请求、PCM和检查点验证的本地WAV截取。不直接打开OSTFP，也不认证发布者。

JSON的 `source` 区分回放与合成。回放时 `contextRequestId` 指向被拒绝的请求，`renderSha256` 是原声部的校验值。其他退出码、含音素请求被拒、WAV改动或合成不一致均报错。已测试示例外部进程。尚未评估实际DAW、实时运行及听感。
