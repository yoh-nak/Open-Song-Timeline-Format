# OSTF 6.0.0 · offline-singing/0.2 · --curve-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/curve-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/curve-join.md) [![Español](../../../../../images/nav/lang-es.svg)](curve-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/curve-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/curve-join.md)

[Español](#es)


[母音を変えて音高を保つ / Holding pitch across vowels / Mantener el tono entre vocales / 换元音时保持音高](vowel-hold.md)

[音程を保つ区間 / Held pitch / Altura sostenida / 保持音高](bend-hold.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_curve_join.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Legato](close-join.md) · [Marked lyric boundaries](mixed-curve.md) · [i → y](native-curve.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_curve_join.py bend-demo
```

```text
A  --glottal --legato --nasal-m --close-support --close-join
B  A + --curve-join

split.ostf        み             120 → 60 BPM
frame @ 48 kHz    24000   36000   60000    108000    156000
MIDI gate         77              79       81
cents offset      0   ↗   100  ↗  200 | 0 ↘ −100 | −300 ↗ −100
MIDI × 100        7700    7800    7900     7800      8000

extended-bend-ab.wav    A → 500 ms → B
compact-bend-ab.wav     A → 500 ms → B
```

measurements.json · F0 level before RMS matching · 20 ms Hann · dBFS

Singer | Frame | A | B
---|---:|---:|---:
extended | 60000 | -33.54 | -13.46
extended | 108000 | -35.67 | -15.10
compact | 60000 | -34.66 | -13.09
compact | 108000 | -33.39 | -12.08

<a id="ja"></a>
## 日本語

「み」を3音に伸ばし、主旋律の実効値をそろえて聴き比べます。B は同じ歌詞単位の同じ母音で、指定カーブとノートの高さを合わせた音高が境界で一致するとき（片側にカーブがなければ0セント）に共鳴を保ちます。段階変化では終了時刻の直前の値を使います。同じ歌詞単位内では1セントの段差や歌い直しを接続しません。指定したカーブは変更せず、1音にまとめた場合と全サンプルが一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Compare RMS-matched leads for a dip at either boundary. B requires --close-join. Each supplied curve must start at note-on with all points inside the note or at its end. For a held close vowel or an eligible change of close vowel, an uncurved note contributes zero cents. Compare MIDI × 100 plus cents exactly, using the left limit for a step at note-off. Unequal endpoints and same-unit reattacks remain separate. A marked reattack across distinct lyric units can retain resonance under the dip. The engine ID changes for cache invalidation. Checkpoints retain +close-join/2.

Both leads matched single.ostf sample for sample. At frames 30000, 36000, 48000, 60000, 84000, 108000, 132000 and 144000, the 5-cent search returned 7750, 7800, 7850, 7900, 7850, 7800, 7900 and 7950 for both voices. Listening is pending.

<a id="es"></a>
## Español

Compare las voces principales al mismo nivel RMS. B mantiene la resonancia de la misma vocal en una unidad de letra cuando coinciden las alturas absolutas. Si falta una curva, aporta cero cents. Para un salto al final de la nota se usa el valor inmediatamente anterior. Dentro de esa unidad, un nuevo ataque o un desnivel de un cent impiden la unión. Las muestras coincidieron con una sola nota de curva equivalente. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

比较均方根电平匹配的主唱，留意两个边界处是否变弱。B 在同一歌词单元的相同元音上，边界绝对音高完全一致时延续共鸣，缺失的一侧曲线视为零音分。阶梯曲线取音符结束前的值。同一歌词单元内重新起音或相差一音分时不连接。三音与等效单音的采样完全一致。尚未试听评估。
