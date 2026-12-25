# singing-transfer/2 · stored_ranges.mjs · tick

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/stored-ticks.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/stored-ticks.md) [![Español](../../../../../images/nav/lang-es.svg)](stored-ticks.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/stored-ticks.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/stored-ticks.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Receiver](../../../../../../examples/sdk/offline-singing/stored_ranges.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_stored_ticks.py) · [Clock](../../../../../../examples/sdk/offline-singing/receive_transfer.mjs)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_stored_ticks.py" ticks-test
$p="ticks-test/960"
$pin=Get-Content "$p/pin.txt"
node "$d/stored_ranges.mjs" "$p/voices.ostfp" $pin extended extended exact "$p/ticks.json" export-ticks
~~~

~~~json
{"unit":"tick","ppq":960,"ranges":[[840,960],[960,1111],[1111,1440],[1440,5760]]}
~~~

~~~text
Windows x64 · Node 24.19.0 · TypeScript SDK 1.1.27 · 48 kHz
PPQ 960    840       960      1111     1440      2832     3840      5760
BPM        128                97.5     83.25     123.456  101.1
frame      19688     22500    26039    36162     86324    110819    167792
           | /s/     | vowel ...                                   | tail
~~~

## ja

[再合成を必須にする](fresh-ticks.md#ja)

[フレーム指定](stored-ranges.md#ja) に加え、元のスコアのPPQと絶対tickの半開区間を渡せます。テンポごとの時間を分数で積算し、各端点を最も近いフレームに丸めます。ちょうど半分の場合は偶数側です。出力の `ticks` は元の指定、`pcm` は配置用の開始フレームと長さです。PPQ不一致、音符・音素の全体範囲外、丸め後に空になる区間はエラーです。余韻はフレームで指定します。

例の検証値は試験用です。実際の受け渡しでは信頼できる経路で別途入手したSHA-256を使います。PPQ 960と960,000で各11区間に分け、両声部を再結合すると元の148,104フレームに一致しました。再合成、実DAW、リアルタイム、聴感は未評価です。

## en

[Require fresh audio](fresh-ticks.md#en)

Alongside [frame lists](stored-ranges.md#en), accept half-open absolute tick ranges with the original score PPQ. Sum rational durations across tempos and round each absolute endpoint once to the nearest frame, ties to even. Output `ticks` preserves the selection and `pcm` gives placement and length. Reject mismatched PPQ, ranges outside the combined note and phoneme span and intervals rounding to zero frames. Select tails by frame.

Use an independently trusted SHA-256 outside this fixture. At PPQ 960 and 960000, rejoining 11 selections per score reproduced all 148104 body frames of both stems. Resynthesis, DAW use, real-time operation and listening remain untested.

## es

[Exigir resíntesis](fresh-ticks.md#es)

Además de [cuadros](stored-ranges.md#es), se admiten intervalos absolutos de ticks con fin excluido y PPQ original. Se suman duraciones racionales y se redondea cada extremo al cuadro más cercano, al par en caso de empate. `ticks` conserva la selección y `pcm` da posición y longitud. Se rechazan PPQ distintos, intervalos fuera de la extensión conjunta de notas y fonemas o de cero cuadros. La cola se selecciona en cuadros.

Fuera del ejemplo use un SHA-256 fiable obtenido por separado. Con PPQ 960 y 960000, unir 11 selecciones por ejemplo reprodujo los 148104 cuadros de ambas voces. No se evaluaron resíntesis, DAW, tiempo real ni escucha.

## zh

[要求重新合成](fresh-ticks.md#zh)

除[按帧指定](stored-ranges.md#zh)外，也可使用原始PPQ和左闭右开的绝对tick区间。按分数累加各段时长，各端点只舍入一次，取最近帧，正好一半时取偶数。`ticks` 保留原选区，`pcm` 给出起始帧和长度。拒绝PPQ不匹配、超出音符和音素总体范围或舍入后为空的区间。余音请按帧指定。

实际使用时请单独取得可信SHA-256。PPQ 960和960000各拼接11个选区，两声部均与原始主体148104帧一致。尚未评估重新合成、实际DAW、实时运行及听感。
