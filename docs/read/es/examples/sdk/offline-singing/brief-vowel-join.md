# OSTF 6.0.0 · offline-singing/0.2 · --short-close-support + --close-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-vowel-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-vowel-join.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-vowel-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-vowel-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-vowel-join.md)

[Español](#es)


[短い i → u / Brief i → u / Transición breve i → u / 短元音 i → u](graded-close.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_brief_vowel_join.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Long vowels](plain-vowel.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_brief_vowel_join.py brief-demo
```

```text
brief.ostf                sí         雨
IPA                        i          y
MIDI                      79         79
48 kHz frame           79200      82800      86400
                          |--75 ms---|--75 ms---|
extended-ab.wav        A shortclose → 500 ms → B shortclose2
compact-wide-ab.wav    A shortclose → 500 ms → B shortclose2
extended/mix.wav       B + harmony
```

measurements.json · MIDI 79 · 20 ms Hann · dBFS

Singer | 75 + 75 ms A | 75 + 75 ms B | 4799 → 4800 frames A (L / R), Δ dB | B (L / R), Δ dB
---|---:|---:|---:|---:
extended | −24.99 | −11.53 | 14.99 / 15.01 | <0.001 / <0.001
compact-wide | −27.41 | −11.43 | 17.66 / 17.67 | <0.001 / <0.001

<a id="ja"></a>
## 日本語

主旋律の実効値をそろえたAとBで、「sí」から「雨」へ移る瞬間を聴き比べます。表は調整前の基本波です。右の2列は片側を125 msに固定し、左または右の母音を1サンプル伸ばした別の試験です。Bでは短い方の長さが40 msを超えると低い共鳴を徐々に引き継ぎ、85 msで全量になります。音素の時刻は変わりません。同じ高さで隣接する異なる狭母音が対象で、歌い直しは除きます。旧キャッシュは再生成してください。自然さ、声調、聞き取りやすさは未評価です。

<a id="en"></a>
## English

Listen for the change from sí to 雨 in the RMS-matched leads. The table measures the fundamental before matching. The last two columns separately extend the left or right vowel by one sample with the other fixed at 125 ms. B carries low resonance between adjacent distinct close vowels at equal pitch unless a fresh attack is marked. Carry rises from zero at 40 ms to full at 85 ms of the shorter vowel. Phoneme times stay fixed. Rebuild old caches. Naturalness, tones and intelligibility await evaluation.

<a id="es"></a>
## Español

Escuche el paso de sí a 雨 con el mismo nivel RMS en ambas voces principales. La tabla mide la fundamental antes del ajuste. Las últimas columnas alargan una muestra la vocal izquierda o derecha con la otra fija en 125 ms. B conserva la resonancia baja entre vocales cerradas distintas y contiguas de igual altura, salvo si se marca un nuevo ataque. La continuidad aumenta de cero a plena entre 40 y 85 ms de la vocal más corta. Se mantienen los tiempos de los fonemas. Regenere la caché. Quedan por evaluar la naturalidad, los tonos y la inteligibilidad.

<a id="zh"></a>
## 简体中文

两段主唱已对齐均方根电平，请比较从 sí 到“雨”的过渡。表中为调整前的基波电平。最后两列分别将左侧或右侧元音延长一个采样点，另一侧固定为 125 ms。B 在音高相同的相邻不同闭元音之间延续低频共鸣，标记重新起音时除外。较短元音的时长从 40 ms 增至 85 ms 时，延续比例从零逐渐增至百分之百。音素时刻保持不变。请重新生成旧缓存。自然度、声调和可懂度尚未评估。
