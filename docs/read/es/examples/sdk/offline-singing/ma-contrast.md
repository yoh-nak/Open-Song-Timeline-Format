# OSTF 6.0.0 · offline-singing/0.2 · --ma-contrast

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/ma-contrast.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/ma-contrast.md) [![Español](../../../../../images/nav/lang-es.svg)](ma-contrast.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/ma-contrast.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/ma-contrast.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_ma_contrast.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Initial na](na-attack.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_ma_contrast.py ma-demo
~~~

`ma-demo/rise/song.ostf` · mi mano、そのまま · `0-compare.wav` lead · `1-compare.wav` lower · RMS matched · off → 0.5 s → on

~~~text
rise / extended / lead                            48 kHz
last /m/     48960     49500     49860   50040   50400 /a/
             |           [ central RMS ]   [release]  |
off                         −0.22 dB rise             |
on                           2.76 dB rise             |
~~~

| BPM | Lead | ma (es) | ま 1 (ja) | ま 2 (ja) |
|---|---|---:|---:|---:|
| 160 → 200 | extended | 7.69 → 7.69 | 2.64 → 3.33 | −0.22 → 2.76 |
| 160 → 200 | compact | 6.71 → 6.71 | 2.13 → 3.23 | −0.21 → 2.76 |
| 200 → 160 | extended | 6.93 → 6.93 | 4.91 → 4.91 | 1.22 → 3.04 |
| 200 → 240 | compact | 6.66 → 6.66 | 1.91 → 2.78 | −0.13 → 1.85 |

`--ma-contrast` · requires `--nasal-m --nasal-blend --nasal-balance` · `maContrast` · `-macontrast/1`

<a id="ja"></a>
## 日本語

短い「ま」が続くときに、唇が閉じてから母音へ開く強弱をつける任意の処理です。同じ歌詞単位とノートに属する IPA /m/ がノート開始で /a/ に続き、ピッチカーブがない場合に使います。表は主声部の鼻音末尾と中央の RMS 差（dB）です。窓幅は鼻音の4分の1、最長8ミリ秒です。差が3.5 dB未満なら不足の8割を目安に中央を最大4 dB下げます。20ミリ秒以下と80ミリ秒以上は対象外です。母音、鼻音末尾、声帯パルスの位相は8声部で一致しました。3.5 dBは作例の設定で、聴感は未評価です。

<a id="en"></a>
## English

This optional control shapes the lip closure in repeated ma syllables. An IPA /m/ must lead directly to /a/ at note onset on the same unit and note without a pitch curve. The table shows lead release minus central nasal RMS in dB, using one quarter of the nasal duration capped at 8 ms. Below 3.5 dB, attenuate the center by up to 80% of the shortfall, capped at 4 dB. Skip durations ≤20 or ≥80 ms. Vowels, nasal release samples and glottal phase matched across eight stems. The target is illustrative. Listening is pending.

<a id="es"></a>
## Español

Este control opcional da relieve al cierre labial en sílabas ma repetidas. La /m/ del AFI debe enlazar con /a/ al inicio de la misma nota y unidad, sin curva de altura. La tabla muestra la diferencia RMS en dB entre el final y el centro de la nasal principal. Cada ventana ocupa un cuarto de la nasal, hasta 8 ms. Si faltan decibelios para llegar a 3,5 dB, se atenúa el centro hasta un 80 % de la diferencia, con un máximo de 4 dB. Se excluyen duraciones ≤20 o ≥80 ms. En ocho pistas se conservaron las vocales, el final nasal y la fase glótica. El objetivo es ilustrativo. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

此可选处理用于突出连续 ma 音节的闭唇和张口变化。IPA /m/ 须在同一歌词单元、同一无音高曲线音符的起点紧接 /a/。表中为主声部鼻音末尾与中部的 RMS 差值（dB）。测量窗口为鼻音时长的四分之一，最长 8 毫秒。低于 3.5 dB 时，中部最多衰减差额的 80%，上限 4 dB。时长不超过 20 毫秒或达到 80 毫秒时跳过。八条声部的元音、鼻音末尾及声门脉冲相位均保持一致。目标值仅为示例，听感尚未验证。
