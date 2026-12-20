# OSTF 6.0.0 · offline-singing/0.2 · --linked-no

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/linked-no.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/linked-no.md) [![Español](../../../../../images/nav/lang-es.svg)](linked-no.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/linked-no.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/linked-no.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_linked_no.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short nasals](short-nasal.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_linked_no.py no-demo
~~~

`no-demo/fall/song.ostf` · mi mano、そのまま · 48 kHz · RMS matched · 0.5 s gap
`lead.wav`, `lower.wav` · plain → linked · `level.wav` · glide → linked (lead)

~~~text
                         /n/ 30 ms                /o/
                          0        15        30 ms
lead   plain            +500      +500      +500 cents
       glide, linked       0      +250      +500
lower  plain            −700      −700      −700
       glide, linked       0      −350      −700
~~~

| BPM | Lead | plain (dB) | glide (dB) | linked (dB) |
|---|---|---:|---:|---:|
| 160 → 200 | extended | 8.882 | 5.308 | 3.915 |
| 160 → 200 | compact | 8.611 | 4.354 | 3.611 |
| 200 → 160 | extended | 11.339 | 6.278 | 5.246 |
| 200 → 240 | compact | 12.479 | 5.169 | 4.799 |

`plain` = [test settings](../../../../../../examples/sdk/offline-singing/check_linked_no.py) · `glide` = plain + `--nasal-curve --nasal-n-support` · `linked` = glide + `--linked-no` (requires `--nasal-balance` too) · `linkedNo` · `-linkedno/1`

<a id="ja"></a>
## 日本語

上行する「no」で鼻音が急に大きくなる場合に使います。図は最初の /n/ の直前を基準にした声帯パルスの音程です。音程移行は既存の glide 設定が担当します。表は鼻音内で隣接する5ミリ秒窓を0.5ミリ秒刻みで動かした主声部の最大上昇量です。新しい処理は同じ歌詞単位・ノートの /n/ がノート開始時に /o/ へ続き、受け側にピッチカーブがない場合に限ります。20～60ミリ秒の範囲内で先頭と末尾の8ミリ秒の差が5 dBを超えると、中央の強弱を最大±2.5 dB調整します。両端4ミリ秒と母音を維持します。聴感は未評価です。

<a id="en"></a>
## English

Use for a steep nasal rise into /o/. The diagram measures glottal pitch relative to the sample before the first /n/. The existing glide settings handle pitch. The table gives the largest lead increase between adjacent 5 ms windows stepped by 0.5 ms inside /n/. The new control requires the same unit and note, /o/ at note onset, and no receiving pitch curve. For gates longer than 20 ms and shorter than 60 ms, a rise over 5 dB between the first and last 8 ms permits up to ±2.5 dB of shaping. Both 4 ms edges and the vowel are preserved. Listening is pending.

<a id="es"></a>
## Español

Para una subida brusca de la nasal hacia /o/. El diagrama mide la altura glótica respecto a la muestra anterior a la primera /n/. Los ajustes glide existentes controlan la altura. La tabla muestra la mayor subida de la voz principal entre ventanas contiguas de 5 ms desplazadas cada 0,5 ms. Se exige la misma unidad y nota, /o/ al inicio de la nota y ausencia de curva de altura en la nota receptora. Para duraciones entre 20 y 60 ms sin incluir los extremos, si la subida entre los primeros y últimos 8 ms supera 5 dB, se ajusta el interior hasta ±2,5 dB. Se conservan los 4 ms de cada extremo y la vocal. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

用于缓和 /n/ 过渡到 /o/ 时过快的音量上升。图中声门音高以首个 /n/ 前一采样点为基准，音高过渡由已有的 glide 设置处理。表中为主声部鼻音内部相邻 5 毫秒窗口的最大升幅，步长 0.5 毫秒。要求同一歌词单元和音符，/o/ 从音符起点开始，目标音符无音高曲线。鼻音时长大于 20 且小于 60 毫秒，首尾各 8 毫秒的升幅超过 5 dB 时，中段最多调整 ±2.5 dB。两端各 4 毫秒和元音保持不变。听感尚未评估。
