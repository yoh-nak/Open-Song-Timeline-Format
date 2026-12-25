# singing-transfer/2 · approach_preview.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/approach.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/approach.md) [![Español](../../../../../images/nav/lang-es.svg)](approach.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/approach.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/approach.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Preview](../../../../../../examples/sdk/offline-singing/approach_preview.py) · [PCM](../../../../../../examples/sdk/offline-singing/check_approach.py) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_transfer.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_approach_receiver.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/approach_preview.py" audition
python -B -X utf8 "$d/check_approach.py" audition
python -B -X utf8 "$d/check_approach_receiver.py" audition
~~~

~~~text
Windows x64 · CPython 3.12.14 · Node 24.19.0 · TypeScript SDK 1.1.27
48 kHz · PCM16 · 148584 frames · RMS 2048 ± 0.1
A-before.wav / A-after.wav   compact lead  + extended lower
B-before.wav / B-after.wav   extended lead + compact lower
|F0(+20 ms) − F0(−11 ms)| in cents, autocorrelation near the note
frame    voice    singer     wideband          low pass
 87491   lower    extended   194.02 → 113.46   149.66 → 65.42
 87491   lower    compact    204.27 →  98.57   126.12 → 47.11
110819   lead     extended    80.48 →   1.13   104.40 → 17.47
110819   lead     compact     99.94 →  15.59   100.13 → 14.43
110819   lower    extended    98.72 →  15.83   106.15 → 23.49
110819   lower    compact     99.93 →  16.86    99.95 → 17.19
~~~

## ja

[母音の響きの比較](parallel.md#ja)

[歌手を交換した例](cast-ranges.md#ja)の試聴用コピーに、約48ミリ秒の音程移行を3か所追加します。別音節の母音が連続し、各200ミリ秒以上、音程差が1〜3半音で、両音に既存カーブがない場合が対象です。元の指定、先行子音、休符は維持します。受信例では2音目以降も pitchCurves の at をクリップ先頭から数えるよう修正しました。

差分合成4本と全体合成が一致し、独立受信側で3区間を再合成しました。表は境界前後の2時点の推定音程差です。下声の上昇は母音変化の影響で測定法による差が大きく、連続性は未確定です。聴感、言語別の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Parallel vowel filters](parallel.md#en)

The [two casts](cast-ranges.md#en) use a preview copy with three roughly 48 ms approaches. Adjacent vowels in distinct units must each last at least 200 ms, differ by 1–3 semitones and have no authored curve on either note. Existing curves, pickups and rests remain intact. The receiver now counts pitchCurves at from the clip start even for later notes.

Four partial WAVs matched full renders. The independent receiver regenerated three ranges. The table compares two F0 estimates across each gate. The lower rise varies strongly by estimator during the vowel change. Continuous motion, listening quality, intelligibility by language, DAWs and real-time use remain unverified.

## es

[Filtros vocálicos](parallel.md#es)

Las [dos combinaciones](cast-ranges.md#es) usan una copia con tres transiciones de unos 48 ms. Se requieren vocales contiguas de unidades distintas de al menos 200 ms cada una, separadas por 1–3 semitonos y sin curvas en ambas notas. Se conservan curvas, anticipaciones y silencios. El receptor mide at desde el inicio del clip también en notas posteriores.

Cuatro WAV parciales coincidieron con la síntesis completa. El receptor independiente regeneró tres intervalos. La tabla compara dos estimaciones de F0 por transición. El ascenso inferior depende mucho del estimador durante el cambio de vocal. Quedan sin verificar la continuidad, la escucha, la inteligibilidad por idioma, DAW y tiempo real.

## zh

[元音滤波器](parallel.md#zh)

[两组歌手](cast-ranges.md#zh)使用试听副本，在三处加入约48毫秒的音高过渡。相邻元音须来自不同单元，各至少200毫秒，相差1至3个半音，两个音符均无已有曲线。保留原曲线、先行辅音和休止。接收端对后续音符也从片段起点计算 at。

四份局部合成 WAV 与完整合成一致。独立接收端重新合成了三个区间。表中比较边界前后两个时点的基频估计值。元音变化时下声部上行结果受估计方法影响较大。连续性、听感、各语言清晰度、实际 DAW 和实时运行仍待验证。
