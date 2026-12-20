# OSTF 6.0.0 · offline-singing/0.2 · --syllable-slide + --close-join + --vowel-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/slide-close.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/slide-close.md) [![Español](../../../../../images/nav/lang-es.svg)](slide-close.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/slide-close.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/slide-close.md)

[Español](#es)


[短いスライド / Short slides / Deslizamientos breves / 短滑音](brief-slide.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_slide_close.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch](syllable-slide.md) · [Equal notes](plain-vowel.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_slide_close.py slide-demo
```

```text
slide.ostf             su            い            ou
IPA                     u             i             u
MIDI                   81    ↘       79     ↗      81
48 kHz frame         79200          88800         98400
extended-ab.wav        A slide → 500 ms → B slide3
compact-wide-ab.wav    A slide → 500 ms → B slide3
extended/mix.wav       B + harmony
```

measurements.json · dBFS · F0 (20 ms Hann, ±80 cents, 2-cent steps) · RMS (10 ms)

Singer | MIDI | F0 A → B | RMS A → B
---|---|---:|---:
extended | 81 → 79 | −32.14 → −12.42 | −17.71 → −12.99
compact-wide | 81 → 79 | −34.62 → −12.47 | −15.91 → −12.14
extended | 79 → 81 | −8.10 → −7.88 | −11.02 → −10.79
compact-wide | 79 → 81 | −9.35 → −9.25 | −12.17 → −12.03

<a id="ja"></a>
## 日本語

音量をそろえた主旋律で、下降して「い」に入る瞬間と、上昇して「ou」に戻る瞬間を比較します。表は調整前の境界の値です。B は隣接する異なる狭母音で、音節間のスライドが実際に働く場合にも低い共鳴を引き継ぎます。明示したピッチカーブや歌い直しは対象外です。各境界の −70、−24、0、30、70 ms で目標音程付近のピークを調べ、B の最大偏差は12セントでした。旧キャッシュは再生成してください。自然さと発音の明瞭さは未試聴です。

<a id="en"></a>
## English

Compare the descent into い and the ascent into ou in the RMS-matched leads. The table uses boundary levels before matching. B also carries low resonance when a syllable slide connects adjacent distinct close vowels. Explicit pitch curves and reattacks exclude this new path. The local peak near the target deviated by at most 12 cents in B at −70, −24, 0, 30 and 70 ms around each boundary. Rebuild old caches. Naturalness and intelligibility await listening tests.

<a id="es"></a>
## Español

Compare la bajada hacia い y la subida hacia ou con las voces principales igualadas en RMS. La tabla muestra los niveles antes del ajuste. B conserva la resonancia baja cuando un deslizamiento une vocales cerradas distintas y contiguas. Se excluyen curvas de afinación explícitas y nuevos ataques. En B, el pico local cercano a la altura prevista se desvió como máximo 12 cents a −70, −24, 0, 30 y 70 ms de cada unión. Regenere la caché. Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

主唱已对齐均方根电平，请比较降至“い”和升至 ou 的过渡。表中为调平前的衔接处电平。B 在音节滑音连接相邻不同闭元音时延续低频共鸣。显式音高曲线和重新起音不适用。在各衔接点前后 −70、−24、0、30、70 ms 处，B 的目标音高附近局部频谱峰值最大偏差为 12 音分。请重新生成旧缓存。自然度和可懂度尚未听评。
