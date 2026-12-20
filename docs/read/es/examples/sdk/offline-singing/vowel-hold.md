# OSTF 6.0.0 · offline-singing/0.2 · --curve-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-hold.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-hold.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-hold.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-hold.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-hold.md)

[Español](#es)


[同じ高さで母音を変える / Equal-pitch vowels / Vocales a la misma altura / 同音高换元音](plain-vowel.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_vowel_hold.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Two bends](native-curve.md) · [Held i](bend-hold.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_hold.py vowel-hold-demo
```

```text
vowel-hold.ostf        sí                  雨
IPA                     i                  y
MIDI                   77                  79
cents                   0 ↗ +200           —
48 kHz frame                               156000
extended-ab.wav        curvejoin4 → 500 ms → curvejoin5
compact-wide-ab.wav    curvejoin4 → 500 ms → curvejoin5
extended/mix.wav       curvejoin5 + harmony
```

measurements.json · F0 at frame 156000 · 20 ms Hann · dBFS

Singer | A | B | B pitch (MIDI × 100)
---|---:|---:|---:
extended | -28.39 | -13.32 | 7900
compact-wide | -30.48 | -12.92 | 7900

<a id="ja"></a>
## 日本語

スペイン語の「sí」から中国語の「雨」に移ります。主旋律の実効値をそろえた音源で、音高を保ったまま i と y の響きが変わるかを比較できます。表は音量調整前の基本波です。新版は片側だけにカーブがある場合も、指定した音高が一致すれば低い共鳴を引き継ぎます。カーブのない側は0セントとして計算し、スコアは変更しません。

対象は100 ms以上ずつ連続する異なる狭母音で、[共鳴の条件](native-curve.md)を満たす場合です。休符や歌い直しは除きます。旧キャッシュは再生成してください。i→u は合成処理の単体試験です。声調、発音の明瞭さ、自然さは未評価です。

<a id="en"></a>
## English

Compare Spanish sí and Mandarin 雨 in the RMS-matched leads. The table uses levels before matching. For adjacent distinct close vowels lasting at least 100 ms each and meeting the [resonance conditions](native-curve.md), B carries low resonance when the absolute pitches meet. A single missing curve contributes zero cents without changing the score. Gaps and reattacks are excluded. Rebuild caches for curvejoin5 or curveblend5. The i→u case is a renderer probe. Tones, clarity and naturalness await evaluation.

<a id="es"></a>
## Español

Compare sí y 雨 con el mismo nivel RMS. La tabla usa niveles previos al ajuste. Para vocales cerradas distintas y contiguas de al menos 100 ms cada una que cumplen las [condiciones de resonancia](native-curve.md), B mantiene la resonancia baja si coinciden las alturas absolutas. Una curva ausente aporta cero cents sin modificar el archivo. Se excluyen pausas y nuevos ataques. Regenere la caché. La transición i→u se probó en el motor. Quedan por evaluar los tonos, la claridad y la naturalidad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，可比较从西班牙语 sí 到普通话“雨”的过渡。表中为调平前的基波电平。相邻的不同闭元音各持续至少 100 ms 并符合[共振条件](native-curve.md)时，若边界绝对音高一致，新版会延续低频共鸣。缺少曲线的一侧按零音分计算，不改写原文件。休止和重新起音不适用。请重新生成缓存。i→u 仅在合成引擎中测试。声调、清晰度和自然度尚未评估。
