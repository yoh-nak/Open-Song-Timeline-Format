# OSTF 6.0.0 · offline-singing/0.2 · --falling-no

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/falling-no.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/falling-no.md) [![Español](../../../../../images/nav/lang-es.svg)](falling-no.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/falling-no.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/falling-no.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_falling_no.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Input](phrase-v2.md) · [Rising no](linked-no.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_v2.py lines-demo
python examples/sdk/offline-singing/check_falling_no.py lines-demo fall-demo
~~~

~~~text
fall-demo/lead/lower.wav     --phrase-v2 → 0.5 s → --phrase-v2 --falling-no
fall-demo/swap/duet.wav      RMS matched, singers exchanged
48 kHz                       /n/ in mi mano                /o/
frame                        22560   22800   23856   24000
                             | 5 ms | shaped | 3 ms | vowel …
~~~

| Lower | Line | /n/ frames | Δ5 off (dB) | Δ5 on (dB) |
|---|---:|---:|---:|---:|
| compact | 1 | 1440 | 3.74 | 3.16 |
| extended | 1 | 1440 | 3.66 | 3.18 |
| compact | 3 | 1636 | 3.32 | 3.04 |
| extended | 3 | 1636 | 3.39 | 3.08 |

`--falling-no` · requires `--nasal-curve --nasal-n-support --nasal-balance` · `fallingNo` · `-fallingno/1`

<a id="ja"></a>
## 日本語

下行する /no/ の鼻音中央にだけ強弱をつける任意の処理です。同じ歌詞単位とノートで、ピッチカーブのない /o/ がノート開始時に続く場合に使います。下行幅が100セントを超え、鼻音が20ミリ秒より長く48ミリ秒未満で、末尾5ミリ秒が冒頭5ミリ秒より4 dBを超えて強い場合が候補です。ピークが増えず、4、5、7、8ミリ秒の各測定幅で隣接区間の最大絶対音量差が小さくなる場合だけ採用します。

表の Δ5 は5ミリ秒の隣接窓を0.5ミリ秒刻みで動かした最大上昇量です。速い設定の下声部で4区間が変わりました。主声部と遅い設定は元の波形と一致しました。1行目は改善後も旧設定 v1 の上昇量を上回ります。自然さは未評価です。

<a id="en"></a>
## English

This optional control shapes the middle of a descending /n/ leading into /o/ on the same unit and note at note onset, with no receiving pitch curve. It considers descents over 100 cents, gates strictly between 20 and 48 ms and rises over 4 dB from the first to the last 5 ms. The peak must not increase. The largest absolute level step must decrease for adjacent 4, 5, 7 and 8 ms windows.

Δ5 measures the largest rise between adjacent 5 ms windows stepped by 0.5 ms. Four fast lower-line intervals changed. Lead and slow PCM stayed identical. The first line still rises more sharply than v1. Listening is pending.

<a id="es"></a>
## Español

Este control opcional ajusta el centro de /n/ en un descenso hacia /o/ al inicio de la misma nota y unidad, sin curva de altura en la nota receptora. Se consideran descensos de más de 100 cents, duraciones superiores a 20 e inferiores a 48 ms y subidas de más de 4 dB entre los primeros y últimos 5 ms. El pico no debe aumentar y el máximo salto absoluto debe reducirse en ventanas contiguas de 4, 5, 7 y 8 ms.

Δ5 mide la subida máxima en ventanas contiguas de 5 ms desplazadas cada 0,5 ms. Cambiaron cuatro intervalos de la voz inferior rápida. La voz principal y las versiones lentas conservaron el PCM. En la primera línea la subida sigue superando a v1. Falta la escucha.

<a id="zh"></a>
## 简体中文

该可选处理调整下行 /no/ 中鼻音的中段。要求同一歌词单元和音符，/o/ 在音符起点开始，目标音符无音高曲线。下行超过 100 音分，鼻音时长大于 20 且小于 48 毫秒，末尾 5 毫秒比开头 5 毫秒高出 4 dB 以上时才尝试调整。峰值不得增加，4、5、7、8 毫秒相邻窗口的最大绝对音量差均须减小。

Δ5 表示相邻 5 毫秒窗口的最大升幅，步长 0.5 毫秒。快速版本的低声部有四处变化，主声部和慢速版本的 PCM 完全不变。第一句的升幅仍高于 v1。听感尚未评估。
