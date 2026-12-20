# OSTF 6.0.0 · offline-singing/0.2 · --curve-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/bend-hold.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/bend-hold.md) [![Español](../../../../../images/nav/lang-es.svg)](bend-hold.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/bend-hold.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/bend-hold.md)

[Español](#es)


[母音を変えて音高を保つ / Holding pitch across vowels / Mantener el tono entre vocales / 换元音时保持音高](vowel-hold.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_bend_hold.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Bends](curve-join.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_bend_hold.py bend-hold-demo
```

```text
held/split.ostf         み  /mi/         120 → 60 BPM
MIDI × 100              7700 ↗ 7900 ───────── 7900 ↘ 7600
held · frame            24000  35400   36000  36600  60000
brief · frame           24000  25200          27000  28500
split.ostf              bend   —              bend
flat.ostf               bend   0 cents        bend
single.ostf             one continuous curve
extended-ab.wav         curvejoin3 → 500 ms → curvejoin5
compact-ab.wav          curvejoin3 → 500 ms → curvejoin5
extendedsplit/mix.wav   curvejoin5 + harmony
```

measurements.json · 48 kHz · F0 · 20 ms Hann · dBFS

Singer | Frame | A | B
---|---:|---:|---:
extended | 35400 | -31.97 | -13.95
extended | 36600 | -30.82 | -13.61
compact | 35400 | -31.49 | -12.64
compact | 36600 | -30.81 | -12.95
extended | 25200 | -26.94 | -13.13
extended | 27000 | -26.10 | -12.84
compact | 25200 | -26.75 | -11.95
compact | 27000 | -26.47 | -12.64

<a id="ja"></a>
## 日本語

同じ「み」を上げ、ソで保ち、下げます。旧版は片側だけにカーブがあると補強が途切れました。新版は同じ歌詞単位の同じ狭母音が連続し、境界の絶対音高が一致するとき、カーブのない側を0セントとして扱います。終了時刻ちょうどの段階変化は含めません。休符、歌い直し、異なる音高ではこの処理を使いません。スコアは変更せず、旧キャッシュを再生成します。

表は音量調整前の基本波です。試聴音源は主旋律の実効値をそろえました。両声種で1音版、3音版、0セント指定版の主旋律とミックスが一致しました。自然さは未試聴です。

<a id="en"></a>
## English

On the same held close vowel within one lyric unit, a missing curve now means zero cents when the absolute pitches meet. The old renderer broke support at a one-sided bend. Use the left limit at note-off. Gaps, reattacks and pitch mismatches exclude this join. Rebuild caches for curvejoin5 or curveblend5 without changing the score. The table precedes RMS matching. Both singers produced identical leads and mixes for all three spellings. Listening is pending.

<a id="es"></a>
## Español

Antes se interrumpía el refuerzo si faltaba una curva. En la misma vocal cerrada sostenida de una unidad de letra, la curva ausente equivale a cero cents si coinciden las alturas absolutas. Se usa el límite izquierdo al final de la nota. Pausas, nuevos ataques o alturas distintas impiden esta unión. Regenere la caché sin modificar el archivo. La tabla precede al ajuste RMS. Las tres versiones dieron voces y mezclas idénticas para ambos cantantes. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

旧版在仅一侧有曲线时中断增强。新版对同一歌词单元连续的相同闭元音，在边界绝对音高一致时将缺失的曲线视为零音分。音符结束时取左极限。休止、重新起音或音高不同均不适用。请重新生成缓存，无需修改原文件。表中数值取自电平对齐前。两种歌声下，三种写法的主唱和混音均逐采样一致。尚未试听。
