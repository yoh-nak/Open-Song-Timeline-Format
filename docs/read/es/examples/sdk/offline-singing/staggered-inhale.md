# OSTF 6.0.0 · offline-singing/0.2 · --protect-voices

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/staggered-inhale.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/staggered-inhale.md) [![Español](../../../../../images/nav/lang-es.svg)](staggered-inhale.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/staggered-inhale.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/staggered-inhale.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[三声の息継ぎ / Three-part breathing / Respiración a tres voces / 三声部换气](chorus-inhale.md)

[Host](../../../../../../examples/sdk/offline-singing/inhale_preview.py) · [Example](../../../../../../examples/sdk/offline-singing/check_staggered_inhale.py) · [Single voice](inhale-preview.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_staggered_inhale.py relay-demo
~~~

~~~text
python examples/sdk/offline-singing/inhale_preview.py FOLDER INDEX LEFT_EVENT RIGHT_EVENT OUTPUT --protect-voices

relay.ostf · きみと、pasito a paso、きみと · 48 kHz · start 21600 · 175560 frames
voice       rest [start, end)      inhale [start, end)   ms     RMS dBFS
compact     139800…151800           141000…150264         193    −40.00
extended    151800…163800           155880…162312         134    −44.10
lead /kʲ/   151800…154680          both final /o/ vowels start at 182280
lower breath without protection     153000…162312         194    −40.00

duet.wav · protected mix 3.6575 s
compare.wav · RMS matched · independent 3.6575 s | silence 0.5 s | protected 3.6575 s
lead /kʲ/                   2.7125 s                               6.8700 s
lead/inhale.wav + lead/inhale.json · lower/inhale.wav + lower/inhale.json
~~~

<a id="ja"></a>
## 日本語

「so」の後に主声、下声の順で息継ぎし、最後の「と」で再びそろう。compare.wav の前半は各声部の休符だけで吸気を配置する。後半は下声の吸気を主声の「き」の後へ移し、35ミリ秒の重なりを解消した。どちらも合成ノイズを使用。聴感は未評価。

単独コマンドの引数は単声版と同じ。オプション指定時は同じスコア、同じPCM配置の2〜8声を読み、他声部の対応IPA母音以外の音素を避ける。残る最長区間が120ミリ秒以下なら拒否し、同じ長さなら後ろを選ぶ。配置JSONの clearStartFrame と clearEndFrame は選択区間、protectedRequests は参照した他声部の要求ID。原音を再利用しても他声部の時刻が変われば吸気を再計算する。

<a id="en"></a>
## English

The lead breathes first, then the lower part. Both return together on the final to. In compare.wav the first half places each inhale independently. Protection in the second half removes 35 ms of overlap with the lead /kʲ/. Both use synthetic noise. Listening is pending.

The standalone command takes the single-voice arguments. With the option, 2–8 aligned stems from one score are checked. Only silence and supported IPA vowels in the other voices are available. The longest clear span must exceed 120 ms. Ties favor the later span. The JSON records clearStartFrame, clearEndFrame and the other request IDs in protectedRequests. Recompute when another voice changes timing even if the dry stem is reused.

<a id="es"></a>
## Español

Primero respira la voz principal y luego la grave. Coinciden de nuevo en «to». La primera mitad de compare.wav coloca cada inhalación por separado. En la segunda se evitan 35 ms de solapamiento con /kʲ/. Ambas usan ruido sintético. Falta la evaluación auditiva.

Se usan los argumentos de la versión individual. La opción comprueba de 2 a 8 voces alineadas del mismo archivo. Solo se permite coincidir con silencios o vocales IPA compatibles. Se elige el tramo libre más largo, superior a 120 ms, y en caso de empate el último. El JSON registra clearStartFrame, clearEndFrame y protectedRequests. Si cambia el tiempo de otra voz, se recalcula la inhalación aunque se reutilice la pista original.

<a id="zh"></a>
## 简体中文

主唱先换气，低声部随后换气，在最后的「と」重新对齐。compare.wav 前半段独立安排吸气，后半段避免了与主唱 /kʲ/ 重叠的 35 毫秒。两段均使用合成噪声，尚未进行听感评价。

独立命令沿用单声部参数。开启选项后检查同一文件中对齐的 2 至 8 个声部，只允许与其他声部的静音或支持的 IPA 元音重叠。最长可用区间须超过 120 毫秒，等长时选择较晚的区间。JSON 记录 clearStartFrame、clearEndFrame 和 protectedRequests。其他声部时间改变后，即使复用原声也要重新计算吸气。
