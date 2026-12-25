# offline-singing/0.2 · bend_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/bend-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/bend-si.md) [![Español](../../../../../images/nav/lang-es.svg)](bend-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/bend-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/bend-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host and score](../../../../../../examples/sdk/offline-singing/bend_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_bend_si.py) · [Pitch estimator](../../../../../../examples/sdk/offline-singing/check_approach.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/bend_si.py" bends
python -B -X utf8 "$d/check_bend_si.py" bends
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · 48000 Hz mono s16
bends/{original,reverse}/prior.wav → linear.wav    RMS 2048 ±0.1
bends.wav [28800,191280)   bends.json    MIDI 57, 69, 81
linear cents     −60 → +60    +60 → −60    12 vowels
max absolute error (cents) · 15 ms autocorrelation window
center         −0.75 ms           center            +0.75 ms
+12.5 ms       11.63 → 4.98       10.37 → 4.42       8.55 → 2.54
+15.0 ms        9.78 → 2.33        5.54 → 1.58       6.66 → 2.04
+20.0 ms        1.95 → 1.32        2.71 → 2.39       2.45 → 2.07
~~~

## ja

[早い折り返し](early-si.md#ja) · linear.wav @ ebd648074 → tracked.wav

[折り返し](turn-si.md#ja)

[母音の立ち上がり](settle-si.md#ja)で従来は見送っていたピッチカーブ付きのスペイン語 /si/ を比較します。指定周波数をフレームごとに積算し、同じ母音内で整数周期先の波形を補間して重ねます。対象はノート両端に1点ずつある線形の cents カーブで、各点が±100以内の場合です。最初の1.5 msと15 ms以降は保持します。

2通りの配置で12音すべての上昇・下降方向を維持しました。表は測定窓の中心での指定値との比較です。108点中13点で差が広がりました。差分と全体のPCMは一致しました。共通コードを使う参照実装で、聴感、言語別の明瞭度、他社製品、実機DAW、リアルタイム動作は未評価です。

## en

[Early turn](early-si.md#en) · linear.wav @ ebd648074 → tracked.wav

[Turns](turn-si.md#en)

Compare curved Spanish /si/ entries previously skipped by the [onset example](settle-si.md#en). Accumulate cycles from the requested frequency each frame. Interpolate later samples at an integer cycle offset within the same vowel. Only two-point linear cents curves at note endpoints within ±100 qualify. Preserve the first 1.5 ms and audio from 15 ms onward.

All 12 bends across two assignments retained their direction. The table compares windowed estimates with targets at the window center. Error increased at 13 of 108 probes. Partial and full PCM matched. The reference processes share code. Listening, language intelligibility, third-party products, DAWs and real-time use remain untested.

## es

[Giro rápido](early-si.md#es) · linear.wav @ ebd648074 → tracked.wav

[Giros](turn-si.md#es)

Compare los ataques de /si/ en español con curvas omitidas por el [ejemplo anterior](settle-si.md#es). Se acumulan ciclos según la frecuencia indicada en cada cuadro y se interpolan muestras posteriores de la misma vocal a un número entero de ciclos. Solo se admiten curvas lineales en cents con dos puntos en los extremos de la nota dentro de ±100. Se conservan los primeros 1,5 ms y la señal desde 15 ms.

Las 12 curvas en dos repartos mantuvieron la dirección. Se compara el tono estimado con el objetivo en el centro de la ventana. El error aumentó en 13 de 108 mediciones. Coincidieron el PCM parcial y completo. Los procesos comparten código. Sin evaluar escucha, inteligibilidad por idioma, terceros, DAW ni tiempo real.

## zh

[提前转折](early-si.md#zh) · linear.wav @ ebd648074 → tracked.wav

[转折](turn-si.md#zh)

比较[旧起音示例](settle-si.md#zh)跳过的带音高曲线的西班牙语 /si/。逐帧按指定频率累积周期，在同一元音内向后偏移整数个周期并插值混合。仅处理音符首尾各有一点、范围在±100音分内的线性曲线。保留前1.5毫秒及15毫秒以后的波形。

两种分配的12个音符均保留了升降方向。表中比较窗口估计值与窗口中心的目标值。108个测量点中13个误差增加。局部与完整合成PCM一致。两个参考进程共享部分代码。尚未评估听感、各语言清晰度、第三方产品、真实 DAW 和实时运行。
