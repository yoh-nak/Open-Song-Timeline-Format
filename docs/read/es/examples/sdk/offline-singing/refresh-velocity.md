# offline-singing/0.2 · paired-velocity-blocks/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/refresh-velocity.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/refresh-velocity.md) [![Español](../../../../../images/nav/lang-es.svg)](refresh-velocity.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/refresh-velocity.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/refresh-velocity.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Sender](../../../../../../examples/sdk/offline-singing/refresh_velocity.py) · [Cache](../../../../../../examples/sdk/offline-singing/cache_velocity.mjs) · [Receiver example and checks](../../../../../../examples/sdk/offline-singing/check_refresh_velocity.py)

~~~powershell
$d="examples/sdk/offline-singing"
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 "$d/remix_si.py" duet/original lead clip.lead lead.1 48 revised --then lead.2 48 --then lead.3 32 --then lead.4 24 --then lead.5 72 --then lead.6 32
$newPin=python -B -X utf8 "$d/export_velocity.py" duet/original revised target
$indexPin=python -B -X utf8 "$d/refresh_velocity.py" transfer $pin target $newPin blocks.json
python -B -X utf8 "$d/check_refresh_velocity.py" transfer target
~~~

~~~js
const next = cache.refresh("blocks.json", indexPin, newPin);
const gaps = next.missing(28800, 191280); // [[85920, 97200]]
~~~

~~~text
Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48 kHz mono s16le
lead.4 velocity 64 → 24
28800                       85920 86400          97200                191280
  |========= reuse ===========|----|--- lead.4 ----|======= reuse ========|
                               join
240 frames/block × 677 blocks   630 reused   47 requested   index 49076 bytes
                                 changed samples     before note
original                               11249              467
reverse                                11251              470
~~~

## ja

先に[全体の受信例](receive-velocity.md#ja)で duet、transfer、$pin を作ります。送信側は新旧の補正前ミックスと主旋律のハッシュを照合し、編集後の保存音声から5 msごとの照合用データを作ります。受け側では[元のキャッシュ](cache-velocity.md#ja)に対して refresh を呼びます。信頼できる経路で新旧の計画と照合用データのハッシュを渡します。全フレームが揃い、編集後と一致したブロックだけ新しいキャッシュに移ります。元のキャッシュは保持します。

直前の母音の末尾10 msも再取得範囲に含めます。2通りの歌手配置で151200フレームを再利用し、11280フレームを更新しました。同じ強弱処理を施した新規の全体合成とPCMが一致しました。送信側には編集後の全体音声が必要です。再利用率は受信側の音声フレーム数で、転送量や処理時間の削減率ではありません。固定長の参照例で、聴感、実機DAW、リアルタイム動作は未評価です。

## en

Create duet, transfer and $pin with the [full example](receive-velocity.md#en). The sender checks that both pre-gain mix and lead hashes match across versions, then indexes the complete new monitor every 5 ms. Supply trusted hashes for both plans and the index. Call refresh on the [old cache](cache-velocity.md#en). Only complete matching blocks enter the new cache. The old one stays readable.

The requested interval includes 10 ms of the preceding vowel. Both casts reused 151200 frames and updated 11280. PCM matched fresh full synthesis with the same host gains. The sender requires the full updated monitor. Frame counts do not measure network or time savings. Fixed-length example. Listening, DAWs and real-time use remain untested.

## es

Genere duet, transfer y $pin con el [ejemplo completo](receive-velocity.md#es). El emisor comprueba los resúmenes de la mezcla y la voz previas a la ganancia e indexa la nueva mezcla completa cada 5 ms. Entregue por una vía de confianza los resúmenes de ambos planes y del índice. Llame a refresh en la [caché anterior](cache-velocity.md#es). Solo se copian bloques completos coincidentes. La anterior sigue disponible.

Se incluyen 10 ms de la vocal anterior. Ambos repartos reutilizaron 151200 cuadros y actualizaron 11280. El PCM coincidió con síntesis completa y las mismas ganancias. El emisor requiere la mezcla nueva completa. Los cuadros no miden ahorro de red ni de tiempo. Ejemplo de longitud fija. Sin evaluar escucha, DAW ni tiempo real.

## zh

先通过[完整示例](receive-velocity.md#zh)生成 duet、transfer 和 $pin。发送端核对新旧版本增益处理前的混音和主旋律哈希，再为完整的新监听音频每5毫秒建立索引。通过可信渠道传递新旧计划及索引的哈希。在[旧缓存](cache-velocity.md#zh)上调用 refresh。只有完整且匹配的块才复制到新缓存，旧缓存仍可读取。

更新范围包括前一个元音最后10毫秒。两种声部分配均复用151200帧，更新11280帧。与应用相同增益的全新完整合成 PCM 一致。发送端需要完整的新监听音频。帧数不代表网络或时间节省量。仅为固定长度示例。尚未评估听感、真实 DAW 和实时运行。
