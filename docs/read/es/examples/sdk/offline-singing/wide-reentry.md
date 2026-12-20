# OSTF 6.0.0 · offline-singing/0.2 · --wide-reentry-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wide-reentry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wide-reentry.md) [![Español](../../../../../images/nav/lang-es.svg)](wide-reentry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wide-reentry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wide-reentry.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[移動後の音量 / Slide level / Nivel tras el salto / 滑音后的音量](slide-landing.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_wide_reentry.py) · [Semitone](reattack-slide-support.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wide_reentry.py wide-demo
~~~

~~~text
す / ah / sí / 雨 / est · compact · mono PCM16 · 48 kHz
up7.ostf / down7.ostf / up12.ostf / down12.ostf → matching .wav excerpts
0 s                  0.9 s       1.4 s                  2.3 s
| fixed 48 ms        | silence   | interval-dependent   |
  0.40 s · sí → 雨                  1.80 s · sí → 雨

|Δ cents| · −12 ms → +12 ms · 20 ms Hann · 10-cent grid
              MIDI       fixed     adjusted   duration
up7           75 → 82      490        350       72 ms
down7         75 → 68      510        370       72 ms
up12          75 → 87      690        460       96 ms
down12        75 → 63      790        420       96 ms
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。各WAVの0.40秒と1.80秒で「sí」から「雨」へ移る速さを聴き比べてください。表は音節境界の前後12 msで測った基音の移動幅です。後半は音程差に応じて移動を前後に広げます。--reentry-slide と併用し、既定では無効です。2半音までは48 msのまま、12半音で96 msに達します。12半音を超える場合と明示した曲線には適用しません。

5言語のIPA付きスコアから、/y/ を /i/ に近似する主声をメモリ上で合成しました。上下の完全5度と1オクターブで、境界からの再開と全合成の波形を比較しました。聴感、発音精度、他のシンガー、外部接続、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Compare “sí” to “雨” at 0.40 and 1.80 s. The table measures fundamental pitch travel between probes 12 ms before and after the boundary. The second half spreads wider slides across more time. This option defaults off and requires --reentry-slide. Duration stays at 48 ms through two semitones and reaches 96 ms at an octave. Larger intervals and explicit curves are excluded.

The in-memory lead render approximates /y/ with /i/ in a five-language IPA score. The test compares boundary resumes with full renders for fifths and octaves in both directions. Listening, pronunciation accuracy, other singers, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Compara «sí» y «雨» a los 0,40 y 1,80 s. La tabla mide el cambio de la frecuencia fundamental entre 12 ms antes y después del límite. La segunda mitad prolonga los saltos amplios. La opción está desactivada por defecto y requiere --reentry-slide. Dura 48 ms hasta dos semitonos y alcanza 96 ms en la octava. Se excluyen intervalos mayores y curvas explícitas.

La voz principal sintetizada en memoria aproxima /y/ con /i/ en un ejemplo con IPA en cinco idiomas. Se comparan las reanudaciones y síntesis completas de quintas y octavas en ambas direcciones. Quedan sin evaluar escucha, pronunciación, otras voces, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比 0.40 秒和 1.80 秒处从「sí」到「雨」的过渡。表中列出音节交界前后各 12 毫秒处的基频音高差。后半段随音程增大延长滑音。此选项默认关闭，需要 --reentry-slide。两半音以内保持 48 毫秒，八度时达到 96 毫秒。超过八度或有显式音高曲线时不适用。

在内存中合成五种语言 IPA 示例的主声部，用 /i/ 近似 /y/。测试比较了上下行纯五度和八度在交界处恢复合成与完整合成的波形。尚未评估听感、发音准确度、其他歌手、外部引擎、格式转换和实时运行。
