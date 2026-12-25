# offline-singing/0.2 · --cycle-release=balanced

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/register-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/register-release.md) [![Español](../../../../../images/nav/lang-es.svg)](register-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/register-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/register-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host and test](../../../../../../examples/sdk/offline-singing/check_register_release.py) · [Range requests](../../../../../../examples/sdk/offline-singing/checkpoint_excerpt.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_register_release.py register-test
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz · s16le · /i/ · 3 → 15 dB (ms)
                        extended           compact
G4   100 BPM             8.0 → 12.5         8.5 → 11.5
G4    90 BPM edit        8.0 → 12.0         8.0 → 11.5

Fixed-state probe · 100 BPM
A2, A3, A5              PCM identical      PCM identical
E4                      10.5 → 12.5        10.0 → 12.5
A4                       9.0 → 12.0         8.5 → 12.5
C5                      11.0 → 11.5        11.0 → 11.5
register-test/compare.html
~~~

## ja

[低音の語尾](cycle-release.md#ja) の条件はそのままで、下声部を10半音上げたスコアを合成します。値なしの `--cycle-release` は従来通りです。`=balanced` は別のエンジンIDを使い、減衰時間の下限をA4まで28 ms、A4からA5で滑らかに18 msまで戻します。

上段は音量が基準から3 dB下がってから15 dB下がるまでの時間です。末尾50 ms前からの基準と各測定窓に、5 ms以上となる最小の整数周期分を使い、0.5 ms刻みで2回連続の通過を確認します。下段は再開状態を固定し最後の音だけを変えた内部試験です。外部の末尾50 ms、再開した余韻、テンポ編集後の2声部とミックスが全曲合成と一致しました。聴感、言語別の明瞭度、実DAW、リアルタイムは未評価です。

## en

Transpose the lower part of the [low release example](cycle-release.md#en) up ten semitones. Bare `--cycle-release` keeps its behavior and prerequisites. `=balanced` uses a new engine ID and a 28 ms release floor through A4, easing back to 18 ms at A5.

The top table measures the time between 3 and 15 dB drops. Use the fewest whole nominal cycles covering 5 ms, a reference starting 50 ms before gate end and two consecutive crossings at 0.5 ms steps. The lower table varies only the last pitch with fixed incoming state. External final 50 ms excerpts, resumed tails, edited stems and mix matched full renders. Listening, intelligibility, DAW and real-time use remain untested.

## es

Suba diez semitonos la voz grave del [ejemplo](cycle-release.md#es). Se mantienen los requisitos y el comportamiento de `--cycle-release` sin valor. `=balanced` cambia el ID y fija un mínimo de 28 ms hasta A4 que vuelve gradualmente a 18 ms en A5.

La primera tabla mide el intervalo entre caídas de 3 y 15 dB. Se usan ciclos enteros que cubran al menos 5 ms, referencia desde 50 ms antes del fin y dos cruces consecutivos cada 0,5 ms. La segunda varía solo la última nota con estado inicial fijo. Coincidieron los últimos 50 ms externos, las colas reanudadas, las voces editadas y la mezcla con la síntesis completa. Faltan pruebas de escucha, inteligibilidad, DAW y tiempo real.

## zh

将[低音示例](cycle-release.md#zh)的低声部升高十个半音。`--cycle-release` 不带值时行为和前提不变。`=balanced` 使用新引擎ID，A4及以下衰减下限为28 ms，到A5逐渐恢复为18 ms。

上表为下降3至15 dB的时间。采用覆盖至少5 ms的最少整数周期，从结束前50 ms开始取基准，每0.5 ms测量一次，连续两次越过阈值才计入。下表固定初始状态，仅改变末音音高。外部进程的最后50 ms、续算尾音、变速后的声部和混音均与完整合成一致。尚未评估听感、语言清晰度、实际DAW及实时运行。
