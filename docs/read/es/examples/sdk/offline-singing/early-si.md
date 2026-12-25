# offline-singing/0.2 · turn_si.py --early

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/early-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/early-si.md) [![Español](../../../../../images/nav/lang-es.svg)](early-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/early-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/early-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/turn_si.py) · [Mixer](../../../../../../examples/sdk/offline-singing/bend_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_turn_si.py) · [Estimator](../../../../../../examples/sdk/offline-singing/check_approach.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/turn_si.py" early --early
python -B -X utf8 "$d/check_turn_si.py" early --early
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48000 Hz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
early/{original,reverse}/{prior,linear,tracked}.wav · RMS 2048 ±0.1
score (cents)    0     12.5 ms    32.5/37.5 ms    end
lead           −70       +35           0          −90
lower          +70       −35           0          +90

unit sine RMS error · 96 intervals × 15 offsets
 Hz       linear        cubic
1000    0.001142      0.00000361
4000    0.018168      0.000904
8000    0.071375      0.013496

|pitch estimate − center target| (cents) · prior → tracked
turn        mean          max          worse
12.5 ms     9.43 → 8.60   29.62 → 22.73   48/144
25.0 ms     4.10 → 2.31   15.70 →  7.74   28/144
~~~

## ja

[位相差](residual-si.md#ja)

[25 msの例](turn-si.md#ja)の折り返しを12.5 msに早める。prior は周期を重ねる前、linear は従来の線形補間、tracked は4点ラグランジュ補間。母音の外に点が必要なら線形に戻す。指定音程の補間はすべて折れ線のまま。正弦波の試験は補間単体の精度を示す。早い折り返しの linear と tracked の差は16ビットで最大6と小さい。

スペイン語 /si/ の二声で配役を交換し、各条件16音を測定。15 ms幅の自己相関は頂点の前後を含むため、表の差から瞬間音程の精度は判断できない。部分と全体のPCMは一致。共通コードのオフライン例で、自然さ、一般の言語対応、実機DAW、リアルタイムは未評価。

## en

[Phase](residual-si.md#en)

Move the [25 ms turn](turn-si.md#en) to 12.5 ms. Compare prior (before cycle blending), linear (previous interpolation) and tracked (four-point Lagrange, linear at vowel boundaries). Score segments remain linear. The sine test isolates interpolation. The early linear and tracked mixes differ by at most six signed 16-bit units.

Two swapped Spanish /si/ parts give 16 notes per condition. The 15 ms autocorrelation spans the peak, so center differences cannot establish instantaneous pitch accuracy. Resumed and full PCM matched. Shared offline code only. Listening, general language support, DAWs and real time untested.

## es

[Fase](residual-si.md#es)

El [giro de 25 ms](turn-si.md#es) pasa a 12,5 ms. Compare prior (antes de mezclar ciclos), linear (interpolación previa) y tracked (Lagrange de cuatro puntos, lineal en los límites de la vocal). Los segmentos de tono siguen siendo lineales. La prueba sinusoidal aísla la interpolación. Las mezclas tempranas linear y tracked difieren como máximo en seis unidades de 16 bits.

Se midieron 16 notas por condición con dos voces intercambiadas en /si/ español. La autocorrelación de 15 ms incluye ambos lados del giro y no mide el tono instantáneo. El PCM parcial coincidió con el completo. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[相位差](residual-si.md#zh)

将[25 ms 转折](turn-si.md#zh)提前到 12.5 ms。prior 为叠加周期之前，linear 使用原线性插值，tracked 使用四点拉格朗日插值，元音边界处回退到线性插值。音高曲线仍为分段线性。正弦波单独测试插值精度。提前转折时 linear 与 tracked 的 16 位采样差值最大为 6。

西班牙语 /si/ 双声部交换后每种条件测量 16 个音符。15 ms 自相关窗口覆盖转折前后，中心差值无法证明瞬时音高精度。局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
