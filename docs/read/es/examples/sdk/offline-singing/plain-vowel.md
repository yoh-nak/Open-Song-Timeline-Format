# OSTF 6.0.0 · offline-singing/0.2 · --close-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/plain-vowel.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/plain-vowel.md) [![Español](../../../../../images/nav/lang-es.svg)](plain-vowel.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/plain-vowel.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/plain-vowel.md)

[Español](#es)


[下降と上昇 / Falling and rising / Descenso y ascenso / 下行与上行](slide-close.md)

[短い母音の連結 / Brief vowel joins / Enlaces breves / 短元音衔接](brief-vowel-join.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_plain_vowel.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [One-sided bend](vowel-hold.md) · [IPA policy](../../../../../../examples/sdk/offline-singing/compact.json) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_plain_vowel.py plain-demo
```

```text
plain.ostf             sí                雨
IPA                     i                y
MIDI                   79               79
48 kHz frame                            156000
extended-ab.wav        closejoin3 → 500 ms → closejoin4
compact-wide-ab.wav    closejoin3 → 500 ms → closejoin4
extended/mix.wav       closejoin4 + harmony
mapped/mix.wav         compact · i → i · reattack + harmony
```

measurements.json · F0 at frame 156000 · 20 ms Hann · dBFS

Singer | A | B
---|---:|---:
extended | -28.06 | -13.10
compact-wide | -30.76 | -13.12

compact · i → i · 10 ms RMS · dBFS

Reattack | −50 ms | 0 ms | +50 ms
---|---:|---:|---:
off | -13.48 | -17.16 | -13.07
on | -13.48 | -25.84 | -13.07

<a id="ja"></a>
## 日本語

スペイン語の「sí」から中国語の「雨」へ、ピッチカーブを使わず同じ高さで歌います。比較音源では主旋律の実効値をそろえました。表は調整前の測定値です。新版は同音高で連続する異なる狭母音の低い共鳴を保ちます。各母音は100 ms以上で、[共鳴の条件](native-curve.md)を満たす必要があります。休符、歌い直し、音高差は対象外です。旧キャッシュは再生成してください。

compact は明示した近似で y を i に置き換えます。元の歌詞とIPAは保ち、次の音節を発音し直す位置をホストが指定します。表の2段目はこの指定による音量差です。聞き取りやすさ、声調、自然さは未評価です。

<a id="en"></a>
## English

The RMS-matched leads move from Spanish sí to Mandarin 雨 at equal pitch without curves. The tables use levels before matching. B retains the low resonance for adjacent distinct close vowels lasting at least 100 ms each under the [resonance conditions](native-curve.md). Gaps, reattacks and pitch changes exclude this join. Rebuild previous caches. Compact explicitly maps y to i while preserving the source IPA. The host marks a fresh onset for the second syllable. The second table measures that articulation. Intelligibility, tones and naturalness await evaluation.

<a id="es"></a>
## Español

Compare sí y 雨 al mismo nivel RMS y sin curvas de afinación. Las tablas usan niveles previos al ajuste. B mantiene la resonancia baja entre vocales cerradas distintas y contiguas de igual altura, de al menos 100 ms cada una, según las [condiciones de resonancia](native-curve.md). Se excluyen pausas, nuevos ataques y cambios de altura. Regenere la caché. Compact aproxima y con i sin cambiar el AFI original. La segunda tabla mide el nuevo ataque que el programa anfitrión marca para la segunda sílaba. Quedan por evaluar la inteligibilidad, los tonos y la naturalidad.

<a id="zh"></a>
## 简体中文

从西班牙语 sí 到普通话“雨”使用相同音高，不写音高曲线。主唱已对齐均方根电平，表中为调平前的测量值。相邻的不同闭元音各持续至少 100 ms、音高相同并符合[共振条件](native-curve.md)时，新版会延续低频共鸣。休止、重新起音或音高变化不适用。请重新生成缓存。compact 按明确规则以 i 近似 y，保留原始 IPA。第二张表测量宿主标记第二个音节重新起音后的电平变化。可懂度、声调和自然度尚未评估。
