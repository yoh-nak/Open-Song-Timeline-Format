# offline-singing/0.2 · residual_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/residual-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/residual-si.md) [![Español](../../../../../images/nav/lang-es.svg)](residual-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/residual-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/residual-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/residual_si.py) · [Mixer](../../../../../../examples/sdk/offline-singing/bend_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_residual_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/residual_si.py" compare
python -B -X utf8 "$d/check_residual_si.py" compare
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
compare/{early,turns,middle}/{original,reverse}/
paired.ostf → tracked.wav / reinforced.wav · RMS 2048 ±0.1
reinforced.json · 48000 Hz mono s16 [28800,191280)
100 → 80 BPM · resume 100800 · 16 notes × 15 centers per row
phase (degrees)      RMS             peak           worse
early   12.50 ms     1.205 → 0.800    6.75 →  2.32   29/240
turns   25.00 ms     2.854 → 2.223   16.74 → 10.17   23/240
middle  18.75 ms     1.690 → 1.160   11.60 →  4.67   35/240
~~~

## ja

[強弱](envelope-si.md#ja)

[折り返しの例](early-si.md#ja)で、似ている後続周期を重ねる比率の上限を70%から90%に変更。相関0.88以下では重ねず、0.96で上限に達する。従来の設定も維持。middle は調整後に追加した確認用で、主声は−50から+55セント、下声は逆向き。

スコアの周波数を積算し、基本波の位相を2周期のハン窓で推定。25 ms地点を基準に6〜20 msを1 msごとに測った。表の右端はずれが増えた測定点。スペイン語 /si/ の二声で配役を交換し、全体と部分再合成のPCMが一致。参照コードを共有するオフライン例で、自然さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Levels](envelope-si.md#en)

In the [turn example](early-si.md#en), the optional blend increases the maximum contribution of similar later cycles from 70% to 90%. It starts above correlation 0.88 and saturates at 0.96. The middle case was added after tuning, with −50 to +55 cents on lead and the opposite on lower.

Integrate score frequency and estimate fundamental phase with a two-cycle Hann window. Compare 6–20 ms at 1 ms steps relative to 25 ms. The last column counts increased absolute deviations. Full and resumed PCM matched with two swapped Spanish /si/ parts. Shared offline reference code only. Listening, general language support, DAWs and real time untested.

## es

[Nivel](envelope-si.md#es)

En el [ejemplo de giros](early-si.md#es), la mezcla opcional aumenta del 70% al 90% la contribución máxima de ciclos posteriores similares. Empieza por encima de una correlación de 0,88 y llega al máximo en 0,96. Se añadió middle tras el ajuste, de −50 a +55 cents en la voz principal e inverso en la inferior.

Se integra la frecuencia indicada y se estima la fase fundamental con una ventana Hann de dos ciclos. Se comparan 6–20 ms cada milisegundo respecto a 25 ms. La última columna cuenta las desviaciones absolutas que aumentaron. El PCM parcial coincidió con el completo al intercambiar dos voces en /si/ español. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[强弱](envelope-si.md#zh)

在[转折示例](early-si.md#zh)中，可选混合将相似后续周期的最大占比从 70% 提至 90%。相关性超过 0.88 开始混合，达到 0.96 时取上限。调节完成后新增 middle，主声部从 −50 到 +55 音分，下声部相反。

对指定频率积分，用两个周期的 Hann 窗估计基频相位。以 25 ms 为基准，在 6–20 ms 每毫秒测量一次。末列为绝对偏差增大的测量点数。西班牙语 /si/ 两声部互换后，局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
