# offline-singing/0.2 · cache_velocity.mjs

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cache-velocity.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cache-velocity.md) [![Español](../../../../../images/nav/lang-es.svg)](cache-velocity.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cache-velocity.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cache-velocity.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Receiver cache](../../../../../../examples/sdk/offline-singing/cache_velocity.mjs) · [Checks](../../../../../../examples/sdk/offline-singing/check_cache_velocity.py)

~~~powershell
$d="examples/sdk/offline-singing"
$h=python -B -X utf8 "$d/slice_velocity.py" transfer $pin 28800 86401 stored head
$t=python -B -X utf8 "$d/slice_velocity.py" transfer $pin 100799 191280 replay tail
node "$d/receive_velocity.mjs" head $h stored head.wav
node "$d/receive_velocity.mjs" tail $t replay tail.wav
node "$d/cache_velocity.mjs" $pin 86100 119200 loop.wav part $part rebuilt-part.wav head $h head.wav tail $t tail.wav
~~~

~~~text
Windows x64 · Node.js 24.19.0 · CPython 3.12.14 · 48000 Hz mono s16le
parent SHA-256   start   end   output.wav   (folder rangeSHA256 received.wav)+
range [start,end)             accepted    reused    total
replay  [86237,119037)           32800         0    32800
stored  [28800,86401)            57437       164    90237
replay  [100799,191280)          72243     18238   162480
loop    [86100,119200)            33100 frames
~~~

## ja

[更新](refresh-velocity.md#ja)

先に[区間受信の例](slice-velocity.md#ja)で transfer、$pin、part、$part、rebuilt-part.wav を作ります。同じ全体計画の区間を順不同で渡せます。区間ごとに plan.json、parent.json と受信済みWAVを照合します。重複部分はPCMが一致した場合だけ再利用し、全体が揃った時点で全体のハッシュも確認します。不一致の区間は丸ごと拒否します。

Node.js の参照例で new VelocityCache(pin) を作り、add(folder,pin,wavFile) で登録します。missing(a,b) は不足区間の配列を返します。wav(a,b) は絶対フレームで指定した範囲をWAVの Buffer として返し、不足時は例外になります。2通りの歌手配置で全体とループ範囲のPCMが一致しました。メモリー内の固定長の例です。音源の再合成、聴感、実機DAW、リアルタイム動作は未評価です。

## en

[Reuse](refresh-velocity.md#en)

First create transfer, $pin, part, $part and rebuilt-part.wav with the [range example](slice-velocity.md#en). Submit ranges from one parent in any order. Each received WAV is checked against plan.json and parent.json. Overlaps must match exactly. Completing coverage also checks the full PCM hash. A conflict rejects the entire incoming range.

In Node.js use new VelocityCache(pin) and add(folder,pin,wavFile). missing(a,b) returns missing intervals. wav(a,b) returns a WAV Buffer for absolute frames or throws on gaps. Whole and loop PCM matched for two assignments. Fixed-length in-memory reference only. Voice regeneration, listening, DAWs and real-time operation remain untested.

## es

[Reúso](refresh-velocity.md#es)

Primero genere transfer, $pin, part, $part y rebuilt-part.wav con el [ejemplo de intervalos](slice-velocity.md#es). Envíe intervalos del mismo plan en cualquier orden. Se comprueba cada WAV con plan.json y parent.json. Los solapamientos deben coincidir y al completar la cobertura se verifica el resumen del PCM total. Un conflicto rechaza todo el intervalo entrante.

En Node.js use new VelocityCache(pin) y add(folder,pin,wavFile). missing(a,b) devuelve intervalos pendientes. wav(a,b) devuelve un Buffer WAV para cuadros absolutos o falla si faltan datos. Coincidieron el PCM total y el bucle en dos repartos. Ejemplo de longitud fija en memoria. Sin evaluar nueva síntesis, escucha, DAW ni tiempo real.

## zh

[复用](refresh-velocity.md#zh)

先用[区间示例](slice-velocity.md#zh)生成 transfer、$pin、part、$part 和 rebuilt-part.wav。同一原计划的区间可乱序提交。根据 plan.json 和 parent.json 核对每个已接收的 WAV。重叠采样须完全一致，全部到齐时还要核对完整 PCM 的哈希。冲突时拒绝整个新到区间。

在 Node.js 中使用 new VelocityCache(pin) 和 add(folder,pin,wavFile)。missing(a,b) 返回缺失区间数组。wav(a,b) 按绝对帧返回 WAV Buffer，数据不全时抛出异常。两种声部分配的完整 PCM 和循环区间都一致。仅为固定长度的内存示例。尚未评估重新合成、听感、真实 DAW 和实时运行。
