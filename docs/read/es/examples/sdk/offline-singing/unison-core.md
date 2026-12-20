# OSTF 6.0.0 · offline-singing/0.2 · --reattack-core

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/unison-core.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/unison-core.md) [![Español](../../../../../images/nav/lang-es.svg)](unison-core.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/unison-core.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/unison-core.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_unison_core.py) · [Pitch slides](reattack-core.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_unison_core.py unison-demo
~~~

~~~text
unison-{60,68,72}.ostf · 48 kHz · 120 → 60 BPM
frame   108000         111600       114000          118200
        | sí · /i/     | 雨 · /y/    | y · /i/        |
                         50 ms
unison-{60,68,72}.wav · RMS matched
0.00       0.30      0.60         1.10       1.40      1.70 s
| control   雨        | silence    | repeatcore3 雨       |

20 ms Hann · −8, −4, 0, +4, +8 ms · max − min (dB)
MIDI    ratio    50 ms         62.5 ms       87.5 ms
60      H6/H9    2.42 → 0.43   2.69 → 0.59   0.50 → 0.50
68      H4/H6    8.02 → 0.99   4.25 → 0.19   0.12 → 0.12
72      H3/H5    9.72 → 1.13   4.47 → 0.24   0.10 → 0.10
~~~

<a id="ja"></a>
## 日本語

同じ高さで「sí・雨・y」と歌うとき、中央の /y/ が早く /i/ に変わっていないか聴き比べます。両側で歌い直しを指定した母音は、次の異なる母音への移行を末尾の3分の1以内に収めます。旧版の30ミリ秒の移行と比較し、1700 Hz と2450 Hz に近い倍音のレベル差の変動幅を測りました。音域ごとに比較してください。聴き取りやすさは未評価です。旧版のキャッシュは再利用しません。

<a id="en"></a>
## English

Listen for an early shift from /y/ to /i/ on three equal pitches. Between two marked reattacks the transition to a different vowel now occupies at most the final third. Compare the previous 30 ms ramp with the new one within each register. The table shows the range of the level difference between harmonics nearest 1700 and 2450 Hz. Intelligibility is untested. Old renders are invalidated.

<a id="es"></a>
## Español

Escucha si /y/ cambia pronto a /i/ en tres notas del mismo tono. Entre dos reataques marcados, el paso a otra vocal se limita al último tercio. Compara la transición anterior de 30 ms con la nueva en cada registro. La tabla muestra el rango de la diferencia de nivel entre los armónicos más próximos a 1700 y 2450 Hz. No se ha evaluado la inteligibilidad. Se invalida la caché anterior.

<a id="zh"></a>
## 简体中文

请比较三个同音高音节中 /y/ 是否过早变成 /i/。两次标记的重新起音之间，向不同元音的过渡仅限于最后三分之一。请在各音区内比较原来的 30 毫秒过渡和新处理。表中显示最接近 1700 和 2450 Hz 的谐波电平差的变化范围。尚未评估歌词辨识度。旧缓存失效。
