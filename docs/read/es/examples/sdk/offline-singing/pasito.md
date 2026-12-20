# OSTF 6.0.0 · offline-singing/0.2 · --bent-air-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/pasito.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/pasito.md) [![Español](../../../../../images/nav/lang-es.svg)](pasito.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/pasito.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/pasito.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[語尾の上行と下行 / Final bends / Curvas finales / 尾音滑音](bent-sustain.md)

[Example](../../../../../../examples/sdk/offline-singing/check_pasito.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short air](little-star.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_pasito.py pasito-demo
~~~

~~~text
--bent-air-level requires --short-air-level
pasito.ostf · きみと、pasito a paso · 48 kHz · PCM start 21600 + 124200 frames + 480 tail
                             pa     si     to     a     pa     so
vowel frame                60000  70200  81000  91800 109800 120600
first pa                     0      120       192       264 ticks
frame                     60000    63000     65160     67320
tempo (BPM)                 120      100       100       100
lead (cents)                  0    18.75        30         0
lower (cents)                 0  −15.625       −25         0

RMS 15–40 ms minus RMS 70–105 ms, dB
                         pa 1             to             pa 2
compact lead         0.212 → 0.212   1.675 → 0.792   1.328 → 0.749
extended lower       1.206 → 0.743   1.477 → 0.747   1.033 → 0.727
RMS matched WAVs        2.5975 s     silence 0.5 s      2.5975 s
lead.wav / duet.wav       off                              on
singers.wav             compact lead                    extended lead
                        extended lower                  compact lower
~~~

<a id="ja"></a>
## 日本語

新規フォルダにスコアと比較WAVを出力する。最初の「pa」の途中でテンポが変わる。主声と二声の比較では、スペイン語の「to」と2度目の「pa」の出だしを聴く。表は音量合わせ前の値。singers.wav は前後とも補正ありで、二声のシンガーを入れ替える。

任意指定の補正はノート先頭の0セントから始まり、母音の終わりまでに0に戻る線形カーブに限る。カーブの最高値と最低値の差が35セントを超えると補正を弱め、60セント以上では無効にする。音程は声帯音源の位相で照合した。聴感は未評価。

<a id="en"></a>
## English

Listen to the Spanish to and second pa in the lead and duet pairs. Tempo changes inside the first pa. The table precedes RMS matching. Both halves of singers.wav enable the correction and swap the two singers. Optional leveling accepts linear bends starting at zero at note-on and returning to zero by vowel end. It fades above a 35-cent range and stops at 60 cents. Pitch was checked from glottal phase. Listening is pending.

<a id="es"></a>
## Español

Compare «to» y el segundo «pa» en la voz principal y el dúo. El tempo cambia dentro del primer «pa». La tabla precede al ajuste de RMS. En singers.wav se intercambian las voces con la corrección activa. Se admiten curvas lineales que parten de cero al inicio de la nota y vuelven a cero antes o al final de la vocal. La corrección disminuye a partir de 35 cents de recorrido y cesa a los 60. Se midió la altura mediante la fase glótica. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

在主唱和二声部音频中比较西班牙语的 to 和第二个 pa。第一个 pa 中途变速。表中数据在 RMS 匹配前测量。singers.wav 前后均开启补偿，交换两位歌手。仅支持从音符起点的零音分开始、在元音结束前或结束时回到零的线性曲线。音高范围超过 35 音分后逐渐减少补偿，达到 60 音分时关闭。音高通过声门相位核对，尚未进行听感评价。
