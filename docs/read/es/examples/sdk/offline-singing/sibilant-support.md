# OSTF 6.0.0 · offline-singing/0.2 · --sibilant + --close-support

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/sibilant-support.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/sibilant-support.md) [![Español](../../../../../images/nav/lang-es.svg)](sibilant-support.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/sibilant-support.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/sibilant-support.md)

[Español](#es)


[摩擦音後の母音 / Vowels after /s/ / Vocales tras /s/ / 摩擦音后的元音](s-entry.md)

[弱い母音への移行 / Quiet vowel onsets / Inicio suave / 轻起音](s-balance.md)

[s の末尾 / End of s / Final de s / s 的尾部](s-release.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_sibilant_support.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [s](sibilant.md) · [75 ms](brief-slide.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_sibilant_support.py su-demo
```

```text
su.ostf                 す                 su
IPA                    s → ɯ              s → u
48 kHz vowel frame     24000              79200
extended-ab.wav        A sibilant → 500 ms → B sibilant2
compact-wide-ab.wav    A sibilant → 500 ms → B sibilant2
extended/mix.wav       B + harmony
```

measurements.json · 4–12 kHz / AC · 20 ms Hann · 48 kHz PCM16

Singer | IPA | Band % A → B | First vowel ms RMS A → B | Periodic window ms A → B
---|---|---:|---:|---:
extended | s → ɯ | 19.7 → 87.1 | 2 → 397 | 4 → 4
compact-wide | s → ɯ | 19.7 → 87.1 | 2 → 396 | 3 → 4
extended | s → u | 16.4 → 88.2 | 17 → 189 | 0 → 0
compact-wide | s → u | 16.4 → 88.2 | 19 → 222 | 0 → 0

<a id="ja"></a>
## 日本語

実効値をそろえた主旋律で、日本語「す」とスペイン語「su」を比較します。旧版では共鳴補強を併用するとエンジン名の末尾が変わり、s の摩擦音処理と母音に移る息の成分が無効になりました。B は併用時も設定を保持します。旧キャッシュは再生成してください。表は音量調整前の値です。子音中央の帯域比と母音冒頭1 msの実効値を示します。周期性の欄は、1周期ずらした8 msの相関が1 ms刻みで4回続けて0.95を超える最初の窓の開始時刻です。聴感上の発声開始や明瞭さは未評価です。

<a id="en"></a>
## English

Compare Japanese す and Spanish su in the RMS-matched leads. Adding resonance support changed the engine ID suffix and disabled the s filter and breath into the vowel. B preserves both. Rebuild combined caches. Before matching, the table measures the middle consonant band share and first millisecond of vowel RMS. The last column gives the first of four 8 ms windows spaced 1 ms apart with correlation above 0.95 at one written period. Perceived onset and intelligibility await listening tests.

<a id="es"></a>
## Español

Compare す y su con las voces principales igualadas en RMS. Al reforzar la resonancia cambiaba el sufijo del motor y se perdían el filtro de s y el aire al entrar en la vocal. B conserva ambos. Regenere la caché combinada. La tabla mide la proporción de energía en el centro de la consonante y el nivel RMS del primer milisegundo de la vocal antes del ajuste. La última columna indica la primera de cuatro ventanas de 8 ms separadas por 1 ms con correlación superior a 0,95 al desplazar un periodo de la nota. El inicio percibido y la inteligibilidad quedan por evaluar.

<a id="zh"></a>
## 简体中文

主唱已对齐均方根电平，请比较日语“す”和西班牙语 su。旧版开启共鸣增强后引擎标识后缀改变，导致 s 滤波和元音起音的气声失效。B 保留两项处理。请重新生成组合模式的缓存。表中为调平前辅音中央的频带能量占比和元音首毫秒的均方根值。末列为连续四个间隔 1 ms、长 8 ms 的窗口中首个窗口的起点，各窗口按音符周期平移后的相关系数均超过 0.95。实际听到的起音时刻和可懂度尚未听评。
