# offline-singing/0.2 · remix_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/remix-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/remix-si.md) [![Español](../../../../../images/nav/lang-es.svg)](remix-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/remix-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/remix-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/remix_si.py) · [Independent full render](../../../../../../examples/sdk/offline-singing/check_remix_si.py) · [Velocity](../../../../../../examples/sdk/offline-singing/velocity_host.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/intent_si.py" phrases
python -B -X utf8 "$d/remix_si.py" phrases/original lower clip.lower lower.7 32 remix
python -B -X utf8 "$d/check_remix_si.py" phrases
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · mono s16 48000 Hz
folder track_id clip_id note_id velocity dest
lower.7 velocity 64 → 32      −4 → −8 dB      [141300,146100)
                            changed frames    first…last inclusive
original                          4736        141311…146092
reverse                           4694        141309…146051
remix/edited.ostf     remix/remix.json      remix/monitor.wav
remix/before.wav → remix/after.wav          RMS 2048 ±0.1
~~~

## ja

[弱音の接続](legato-velocity.md#ja)

[強弱と音程の例](intent-si.md#ja)の保存済み声部を使い、ホストで1音の velocity を変更します。最初のコマンドによる素材作成と最後の比較検査にはエンジンが必要です。remix_si.py はエンジンを起動しません。元の paired.ostf と edit 内の要求、PCM、再開用の状態を照合し、スコアのハッシュと要求ID以外の合成入力が同じ場合だけ再利用します。新しい出力先を指定してください。

参照例の書式で保存した信頼済み入力が対象です。1〜127の整数を指定します。96以上では弱音処理を解除します。PCMに差がない変更は拒否します。監査用JSONに新旧の識別情報と差分を記録します。表は音量合わせ前のミックスの値です。2通りで全体合成と一致し、元の音程、音素、PCMの不一致は拒否しました。共通コードを使う参照実装での検証です。聴感、他社エンジン、実機DAW、リアルタイム動作は未評価です。

## en

[Legato](legato-velocity.md#en)

Edit one note velocity using trusted stems from the [dynamics example](intent-si.md#en). Setup and full verification run engines. The remix command launches none. It checks paired.ostf against saved requests, PCM and checkpoints under edit. Engine inputs must match except for source hash and request ID. Use a new destination.

Requires the example encoding and an integer from 1 to 127. Values from 96 clear attenuation. Edits without a PCM difference are rejected. JSON records old and new bindings and differences. Counts precede listening normalization. Both assignments matched full synthesis. Stale pitch, phoneme and PCM were rejected. The reference processes share code. Listening, third-party engines, DAWs and real-time operation remain untested.

## es

[Legato](legato-velocity.md#es)

Edite una velocidad con las pistas de confianza del [ejemplo de dinámica](intent-si.md#es). La preparación y la verificación completa ejecutan motores. La remezcla no los inicia. Se contrasta paired.ostf con solicitudes, PCM y estados en edit. Solo pueden cambiar el resumen del archivo y el ID de solicitud en la entrada del motor. Use un destino nuevo.

Se requiere la codificación del ejemplo y un entero de 1 a 127. Desde 96 se elimina la atenuación. Se rechazan cambios sin diferencia de PCM. El JSON registra identificadores y diferencias antes del ajuste de escucha. Ambas asignaciones coincidieron con la síntesis completa. Se rechazaron discrepancias de tono, fonema y PCM. Los procesos comparten código. Sin evaluar escucha, motores de terceros, DAW ni tiempo real.

## zh

[弱音连接](legato-velocity.md#zh)

使用[力度示例](intent-si.md#zh)的可信声部修改一个音符的力度。准备和完整验证需要引擎，重新混音无需启动引擎。将 paired.ostf 与 edit 中的请求、PCM 和检查点核对。引擎输入仅允许源文件哈希与请求ID变化。请指定新目录。

要求使用示例编码，力度为1至127的整数。96及以上取消衰减。拒绝无PCM差异的修改。JSON记录新旧绑定及差异。表中数据在试听音量匹配前测量。两种分配均与完整合成一致，音高、音素或PCM不匹配时拒绝复用。两个参考进程共享部分代码。尚未评估听感、第三方引擎、真实 DAW 和实时运行。
