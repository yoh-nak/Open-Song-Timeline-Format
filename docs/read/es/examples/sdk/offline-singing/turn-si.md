# offline-singing/0.2 · turn_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/turn-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/turn-si.md) [![Español](../../../../../images/nav/lang-es.svg)](turn-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/turn-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/turn-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/turn_si.py) · [Mixer](../../../../../../examples/sdk/offline-singing/bend_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_turn_si.py) · [Estimator](../../../../../../examples/sdk/offline-singing/check_approach.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/turn_si.py" turns
python -B -X utf8 "$d/check_turn_si.py" turns
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
turns/{original,reverse}/prior.wav → linear.wav   RMS 2048 ±0.1
bends.wav [28800,191280) · 48000 Hz mono s16 · bends.json
MIDI 57, 62, 69, 81 · 100 → 80 BPM · resume 100800
cents (score)     entry   25 ms   45/50 ms    end
lead               −70     +35       0        −90
lower              +70     −35       0        +90
16 × 3 centers × 3 offsets (−0.75, 0, +0.75 ms)
max |error| (cents)   prior   tracked
12.5 ms               12.17     6.44
15.0 ms               15.70     4.51
20.0 ms                9.42     7.74
~~~

## ja

[早い折り返し](early-si.md#ja) · linear.wav @ ebd648074 → tracked.wav

[直線の例](bend-si.md#ja)を拡張し、スペイン語 /si/ の母音で音程が折り返す二声を合成する。音符全体を覆う単調増加のフレーム位置と ±100 セント以内の折れ線が対象。各区間の位相をつないで後続周期を重ね、冒頭10 msの実効値の差が大きい場合はゲインを滑らかに調整する。15 ms以降は元の波形を保つ。

配役を交換した計16音で入り、折り返し、語尾の音程の符号を確認。平均絶対誤差は4.10→2.31セント、144点中27点で悪化。冒頭の実効値比は0.926〜1.082。部分再合成と全体のPCMは一致。参照実装を共有するオフライン例で、実機DAW、言語全般、自然さ、リアルタイムは未評価。

## en

[Early turn](early-si.md#en) · linear.wav @ ebd648074 → tracked.wav

The [linear example](bend-si.md#en) now follows reversals on two Spanish /si/ parts. Use strictly increasing frames spanning the note and linear segments within ±100 cents. Phase accumulates across knots. A tapered gain limits large RMS changes in the first 10 ms. Samples from 15 ms onward stay intact.

Entry, turn and release signs matched on 16 notes across swapped assignments. Mean absolute error fell from 4.10 to 2.31 cents with 27 of 144 probes worse. Entry RMS ratios ranged from 0.926 to 1.082. Resumed and full PCM matched. Shared offline reference code only. No DAW, general language, listening or real-time evaluation.

## es

[Giro rápido](early-si.md#es) · linear.wav @ ebd648074 → tracked.wav

El [ejemplo lineal](bend-si.md#es) sigue cambios de dirección en dos voces con /si/ en español. Los puntos cubren la nota en orden estricto, con segmentos lineales dentro de ±100 cents. La fase se acumula entre segmentos. La ganancia gradual limita grandes diferencias de RMS en los primeros 10 ms. Desde los 15 ms se conservan las muestras.

Con dos repartos se verificó el signo al inicio, giro y final de 16 notas. El error absoluto medio bajó de 4,10 a 2,31 cents y aumentó en 27 de 144 mediciones. Razón de RMS inicial de 0,926 a 1,082. El PCM parcial coincidió con el completo. Código común de referencia sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[提前转折](early-si.md#zh) · linear.wav @ ebd648074 → tracked.wav

在[直线示例](bend-si.md#zh)上增加西班牙语 /si/ 双声部音高转折。控制点按帧严格递增，覆盖整个音符，分段线性插值范围为 ±100 音分。跨段累计相位，前 10 ms 的均方根变化较大时平滑调节增益。15 ms 后保留原始采样。

交换声部后共检查 16 个音符，起音、转折和尾音的音高偏差方向均符合预期。平均绝对误差从 4.10 降至 2.31 音分，144 个测量点中有 27 个变差。起音均方根比为 0.926 到 1.082。局部重合成与完整 PCM 一致。仅验证共享代码的离线示例，未评估实际 DAW、通用语言支持、听感或实时性能。
