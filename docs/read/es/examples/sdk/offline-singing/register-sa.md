# offline-singing/0.2 · register_sa.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/register-sa.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/register-sa.md) [![Español](../../../../../images/nav/lang-es.svg)](register-sa.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/register-sa.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/register-sa.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/register_sa.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_register_sa.py) · [Estimator](../../../../../../examples/sdk/offline-singing/check_approach.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/register_sa.py" register
python -B -X utf8 "$d/check_register_sa.py" register
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
register/{57,69,81}/{original,reverse}/paired.ostf
あ sí え sa い se お so う su · 100 → 80 BPM · resume 100800
/sa/ vowel starts 72000,73440 · 2880 frames · velocity 32
register/{original,reverse}-{original,fixed,selected}.wav
48000 Hz mono s16 · each 600 ms RMS 2048 ±0.1 + 400 ms silence
0 s MIDI 57       1 s MIDI 69       2 s MIDI 81
phase RMS (degrees)                   sine estimate |cents|
MIDI   original   fixed   selected    target 55 at +18.75 ms
57        0.401   0.516     0.374     38.00–39.50
69        0.602   0.358     0.416     38.81–39.66
81        8.119   4.304     4.304     39.05–39.52
~~~

## ja

[高音](peak-sa.md#ja)

[母音順の例](rotate-s.md#ja)で両声部の /sa/ の音高だけを変更。ファイル名の前半は配役、後半は周期補正前・固定補正・補正量選択を表す。各音域で同じ区間 [57600,86400) を切り出し、先頭10 msをフェードイン。低音では選択方式、中音では固定方式で位相差が小さく、高音では同じ補正を選んだ。

右列は同じカーブの正弦波を両方向、各8初期位相で測った結果。15 ms幅の自己相関は折り返しを含むため、瞬間値との差を合成誤差とみなせない。二声と配役交換で12音を比較し、部分と全体のPCMが一致。共通コードのオフライン例。聴感、言語全般、実機DAW、リアルタイムは未評価。

## en

[High](peak-sa.md#en)

Change only the /sa/ pitches in both parts of the [rotation example](rotate-s.md#en). Filename prefix selects the assignment. Suffix selects pre-blend, fixed or adaptive processing. Each excerpt uses [57600,86400) with a 10 ms fade-in. Adaptive had lower phase deviation at 57, fixed at 69. Both chose the same correction at 81.

The last column measures sine waves following the same curve in both directions with eight initial phases each. A 15 ms autocorrelation window spans the reversal, so its difference from the instantaneous peak cannot establish synthesis error. Full and resumed PCM matched across 12 notes with swapped parts. Shared offline code only. Listening, general language support, DAWs and real time untested.

## es

[Agudo](peak-sa.md#es)

Solo cambia el tono de /sa/ en ambas voces del [ejemplo de rotación](rotate-s.md#es). El prefijo identifica el reparto y el sufijo indica la señal previa, fija o adaptativa. Cada fragmento usa [57600,86400) con entrada gradual de 10 ms. La desviación de fase fue menor con el ajuste adaptativo en 57 y el fijo en 69. En 81 coincidieron.

La última columna mide sinusoides con la misma curva en ambos sentidos y ocho fases iniciales por sentido. La ventana de autocorrelación de 15 ms abarca el giro. La diferencia respecto al pico instantáneo no determina el error de síntesis. Coincidieron el PCM parcial y el completo en 12 notas con voces intercambiadas. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[高音](peak-sa.md#zh)

仅改变[轮换示例](rotate-s.md#zh)中两个声部的 /sa/ 音高。文件名前半表示声部分配，后半表示周期混合前、固定修正或自适应修正。每段截取 [57600,86400)，开头淡入 10 ms。57 音的自适应相位偏差较小，69 音的固定修正较小，81 音两者相同。

末列用相同曲线的正弦波测量，两个方向各用八个初相位。15 ms 自相关窗口覆盖转折，不能将其与瞬时峰值的差异当作合成误差。交换声部共比较 12 个音符，局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
