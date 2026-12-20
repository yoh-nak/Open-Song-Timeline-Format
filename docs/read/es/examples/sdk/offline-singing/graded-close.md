# OSTF 6.0.0 · offline-singing/0.2 · --short-close-support + --close-join + --vowel-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/graded-close.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/graded-close.md) [![Español](../../../../../images/nav/lang-es.svg)](graded-close.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/graded-close.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/graded-close.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_graded_close.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [i → y](brief-vowel-join.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_graded_close.py graded-demo
```

```text
graded.ostf            sí          ou
IPA                     i           u
MIDI                   79          79
48 kHz frame         79200       81840        86400
                       |--55 ms----|---95 ms----|
extended-ab.wav        A shortclose2 → 500 ms → B shortclose3
compact-wide-ab.wav    A shortclose2 → 500 ms → B shortclose3
extended/mix.wav       B + harmony
```

measurements.json · max |Δ F0 level| (dB) · 20 ms Hann · MIDI 79, 83, 84

Singer | i frames | u frames | A | B
---|---:|---:|---:|---:
extended | 2879 → 2880 | 4560 | 1.385 | 0.006
compact-wide | 2879 → 2880 | 4560 | 3.558 | 0.008
extended | 3600 | 1439 → 1440 | 1.216 | <0.001
compact-wide | 3600 | 1439 → 1440 | 0.751 | <0.001

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律で、スペイン語の「sí」からフランス語の「ou」への移行を聴き比べます。B は前後の狭母音の長さに合わせて2つの声道の混合量を調整します。別試験では片方を1サンプル伸ばし、境界の基本波レベルの変化を3音高で測りました。表は調整前の最大差です。旧キャッシュは再生成してください。聞き取りやすさと自然さは未評価です。

<a id="en"></a>
## English

Compare Spanish sí to French ou in the RMS-matched leads. B blends two vocal tracts according to the available duration of both close vowels. Separate probes extend one vowel by one sample. The table gives the largest absolute change in boundary fundamental level across three pitches before matching. Rebuild old caches. Intelligibility and naturalness await listening tests.

<a id="es"></a>
## Español

Compare el paso del español sí al francés ou en las voces principales con igual nivel RMS. B mezcla dos tractos vocales según la duración de ambas vocales cerradas. En pruebas independientes se alarga una vocal una muestra. La tabla muestra la mayor variación absoluta del nivel de la fundamental en la unión para tres alturas antes del ajuste. Regenere la caché. Quedan por evaluar la inteligibilidad y la naturalidad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，请比较西班牙语 sí 到法语 ou 的过渡。B 根据两个闭元音的时长调整声道混合比例。单独测试时将一个元音延长一个采样点。表中为调平前三个音高下衔接处基波电平变化的最大绝对值。请重新生成旧缓存。可懂度和自然度尚未听评。
