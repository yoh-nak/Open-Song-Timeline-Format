# OSTF 6.0.0 · offline-singing/0.2 · --nasal-curve

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-curve.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-curve.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-curve.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-curve.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-curve.md)

[Español](#es)


[短い鼻音 / Short nasals / Nasales breves / 短鼻音](short-nasal.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_curve.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Nasal slide](nasal-slide.md) · [Tap pitch](tap-curve.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_curve.py nasal-demo
```

```text
bent.ostf             さ       め       た       な       ら
IPA                   sa      me       ta      na      ɾa
MIDI                  63      70       70      63      62
BPM                   120  →  60
A                     --nasal-m --nasal-n --nasal-slide --tap-curve (see check_tap_curve.py)
B                     A + --nasal-curve
extended-ab.wav       A → 500 ms → B
compact-wide-ab.wav   A → 500 ms → B
after/mix.wav         B + harmony
```

measurements.json · MIDI · 48 kHz · 0% = nasal onset · 100% = vowel onset

Singer | IPA | Frames | A 10% | B 10% | B 50% | B 90% | B 140%
---|---|---|---:|---:|---:|---:|---:
extended | m | [33300,36000) | 70.33 | 63.95 | 66.23 | 68.86 | 69.01
extended | n | [45200,48000) | 63.14 | 68.86 | 66.51 | 64.19 | 63.95
compact-wide | m | [33300,36000) | 70.33 | 63.95 | 66.23 | 68.70 | 69.01
compact-wide | n | [45200,48000) | 63.14 | 68.86 | 66.51 | 64.19 | 63.95

<a id="ja"></a>
## 日本語

「さめたなら」の「め」で音が上がり、「な」で下がるところを、実効値をそろえた主旋律で比較できます。B は --nasal-slide と対象の --nasal-m または --nasal-n が必要です。異なる歌詞単位の境界で前の母音に続き、ノート開始で終わる鼻音が対象です。直前のカーブの左極限から次のノート冒頭の指定音高へ移ります。鼻音開始と同時の段階変化は前の母音に含めません。表は8 ms窓での推定です。自然さと明瞭さは未試聴です。

<a id="en"></a>
## English

Listen for the rise on me and the fall on na in the RMS-matched leads. B needs --nasal-slide and the corresponding --nasal-m or --nasal-n. A contiguous pre-note nasal between lyric units takes the left limit of the departing curve at nasal onset and approaches the receiving pitch at note-on. A step exactly at nasal onset is excluded. The estimates use 8 ms windows. Naturalness and intelligibility await listening.

<a id="es"></a>
## Español

Compare la subida en me y la bajada en na con el mismo nivel RMS. B requiere --nasal-slide y --nasal-m o --nasal-n según el sonido. Si la nasal enlaza dos unidades de letra sin pausa y termina al inicio de la nota, parte del límite izquierdo de la curva anterior y se acerca al tono inicial de la nota siguiente. Se excluye el salto justo al empezar la nasal. Las estimaciones usan ventanas de 8 ms. Falta evaluar de oído la naturalidad y la claridad.

<a id="zh"></a>
## 简体中文

两段主唱的均方根电平已对齐，可比较 me 的上行和 na 的下行。B 需要 --nasal-slide 和相应的 --nasal-m 或 --nasal-n。鼻音紧接前一歌词单元且在下一音符开始时结束时，从鼻音起点处前一曲线的左极限移向下一音符的起始音高。鼻音开始时的阶跃不计入前一元音。表中采用 8 ms 窗口估算音高。自然度和清晰度尚未试听评估。
