# OSTF 6.0.0 · offline-singing/0.2 · --syllable-slide + --close-join + --vowel-blend

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-slide.md)

[Español](#es)


[s と母音の共鳴 / s and vowel resonance / s y resonancia / s 与元音共鸣](sibilant-support.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_brief_slide.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [200 ms](slide-close.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_brief_slide.py brief-slide-demo
```

```text
slide.ostf              su          い           ou
IPA                      u           i            u
MIDI                    81   ↘      79     ↗     81
48 kHz frame          79200        82800        86400
extended-ab.wav       A slide2 → 500 ms → B slide3
compact-wide-ab.wav   A slide2 → 500 ms → B slide3
extended/mix.wav      B + harmony
```

measurements.json · B · 75 ms · local peak (MIDI × 100) · 20 ms Hann · 4 cents

Singer | IPA | −32 ms | −11 ms | +20 ms
---|---|---:|---:|---:
extended | u → i | 8100 | 8016 | 7900
compact-wide | u → i | 8100 | 7988 | 7900
extended | i → u | 7900 | 7992 | 8100
compact-wide | i → u | 7900 | 8004 | 8100

1 frame · max |Δ| · pitch at −800 frames · target F0 level at 0

Frames | Side | n | cents A → B | dB A → B
---|---|---:|---:|---:
2879 → 2880 | L | 4 | 12 → 0 | 4.612 → 0.043
4799 → 4800 | L / R | 8 | 108 → 0 | 29.566 → 0.002

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律で、短い「い」の前後を聴き比べます。B は異なる母音の短い方に合わせてスライド時間を調整します。40 ms 以下では滑らせず、85 ms で通常の長さになります。明示したピッチカーブや歌い直しにはこの短縮処理を適用しません。別試験では片側を125 msに固定し、もう片側を1サンプル伸ばしました。表は音量調整前の最大変化です。0 は4セント刻みで差を検出しなかったことを示します。旧キャッシュは再生成してください。自然さと聞き取りやすさは未評価です。

<a id="en"></a>
## English

Compare both sides of い in the RMS-matched leads. B scales the slide duration with the shorter of two distinct vowels, from no slide at 40 ms or less to normal duration at 85 ms. Explicit pitch curves and marked reattacks exclude this shortening. Separate probes extend one vowel by one sample with the other fixed at 125 ms. Values are maximum changes before matching. Zero means no difference detected at 4-cent resolution. Rebuild old caches. Naturalness and intelligibility await listening tests.

<a id="es"></a>
## Español

Compare ambos lados de い con las voces principales igualadas en RMS. B adapta el deslizamiento a la vocal más corta de dos vocales distintas. Hasta 40 ms no hay deslizamiento y a los 85 ms alcanza la duración normal. Se excluyen curvas explícitas y nuevos ataques marcados. En pruebas independientes se alarga una vocal una muestra y se fija la otra en 125 ms. La tabla indica cambios máximos antes del ajuste. El cero indica que no se detectó diferencia con una resolución de 4 cents. Regenere la caché. Quedan por evaluar la naturalidad y la inteligibilidad.

<a id="zh"></a>
## 简体中文

主唱已对齐均方根电平，请比较“い”前后的过渡。B 根据两个不同元音中较短者的时长调整滑音。40 ms 及以下无滑音，85 ms 时达到正常长度。显式音高曲线和标记的重新起音不适用。另一次测试将一侧固定为 125 ms，另一侧延长一个采样点。表中为调平前的最大变化。零表示在 4 音分的分辨率下未检测到差异。请重新生成旧缓存。自然度和可懂度尚未听评。
