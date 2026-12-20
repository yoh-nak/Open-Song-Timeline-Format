# OSTF 6.0.0 · offline-singing/0.2 · み

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/close-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/close-join.md) [![Español](../../../../../images/nav/lang-es.svg)](close-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/close-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/close-join.md)

[Español](#es)


[同じ高さで母音を変える / Equal-pitch vowels / Vocales a la misma altura / 同音高换元音](plain-vowel.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_close_join.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Close vowels](close-support.md) · [50 ms + vibrato](short-vibrato.md) · [25 ms](vowel-chain.md) · [--curve-join](curve-join.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_close_join.py held-demo
```

```text
A   --glottal --legato --nasal-m --close-support
B   A + --close-join
                       frame 60000     108000
split.ostf             79    | 79       | 79
single.ostf            79 ──────────────────
moving.ostf            75   ↗  79      ↘  75
extended-held-ab.wav   A → 500 ms → B     48 kHz mono
extended-moving-ab.wav A → 500 ms → B
compact-held-ab.wav    A → 500 ms → B
compact-moving-ab.wav  A → 500 ms → B
```

moving.ostf · measurements.json · F0 level range (dB) · 20 ms Hann · 5-cent grid · MIDI × 100

Singer | MIDI | A | B | B at −60, −36, −24, −12, +12 ms
---|---|---:|---:|---
extended | 75 → 79 | 8.10 | 0.77 | 7500, 7565, 7700, 7835, 7900
extended | 79 → 75 | 8.94 | 1.09 | 7900, 7835, 7700, 7565, 7500
compact | 75 → 79 | 7.36 | 1.13 | 7500, 7565, 7705, 7835, 7900
compact | 79 → 75 | 8.50 | 0.44 | 7900, 7835, 7700, 7565, 7500

<a id="ja"></a>
## 日本語

「み」を伸ばし、同音の分割と音程の上げ下げを比べます。各組で主旋律の実効値をそろえました。B は同じ歌詞単位の母音が連続し、同音かレガートでつながる場合に共鳴を保ちます。歌い直しやピッチカーブを指定した境界は対象外です。同じ高さで3音に分けた主旋律は1音で伸ばした場合と全サンプルが一致しました。表は上行・下行の5地点で測った基音の音量幅と音程です。自然さは未試聴です。

<a id="en"></a>
## English

Compare the RMS-matched lead pairs for breaks while holding み. B carries two filter samples across contiguous instances of the same close vowel in one lyric unit, at equal pitch or during a legato glide. Depth follows the combined duration. Reattacks and authored pitch curves stay separate. The +close-join/2 checkpoint suffix adds 18 bytes. A single held note and three equal notes produced identical lead PCM. The table measures the fundamental at five points around each glide, before loudness matching. The search covers MIDI 74–80. Listening is pending.

<a id="es"></a>
## Español

Compare las voces principales con el mismo nivel RMS. B mantiene la resonancia de una misma vocal dentro de una unidad de letra, al unísono o en legato. Excluye los nuevos ataques y las curvas de afinación explícitas. Una nota y tres notas iguales dieron muestras idénticas. La tabla muestra la variación del nivel de la fundamental y la afinación en cinco puntos. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的主唱，留意延长「み」时是否出现断音。B 在同一歌词单元、同一元音 的同音或连唱处延续共鸣。重新起音和指定音高曲线的边界除外。单音与三个同音的主唱采样完全一致。表中列出上行和下行五个位置的基频电平变化范围与音高。尚未试听评估。
