# offline-singing/0.2 · envelope_si.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/envelope-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/envelope-si.md) [![Español](../../../../../images/nav/lang-es.svg)](envelope-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/envelope-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/envelope-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/envelope_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_envelope_si.py) · [Score](../../../../../../examples/sdk/offline-singing/residual_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/residual_si.py" compare
python -B -X utf8 "$d/envelope_si.py" compare
python -B -X utf8 "$d/check_envelope_si.py" compare
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
compare/{early,turns,middle}/{original,reverse}/
reinforced.wav → balanced.wav · RMS 2048 ±0.1 · balanced.json
48000 Hz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
mean absolute deviation           before     after     worse
RMS 0–10 ms                       6.717%    0.062%     0/48
RMS 0–5, 5–10, 10–15 ms           9.009%    0.118%     1/144
RMS 2.5–7.5, 7.5–12.5 ms          7.543%    1.501%    12/96
pitch vs center (cents)           5.599     5.746     80/144
phase vs 25 ms (degrees)          1.040     1.050    308/720
~~~

## ja

[重複窓](contour-si.md#ja)

[位相補正例](residual-si.md#ja)の母音で、周期を重ねる前の声部ごとの強弱を目標にする。5 msごとの実効値を4回比較してゲインを滑らかにつなぐ。小音量、16ビットの範囲超過、元のピークの112%を超える場合は従来音を使う。冒頭10 msの実効値比は0.9975〜1.0011、15 ms内のピーク比は最大1.104。音程と位相の平均偏差はわずかに増えた。表は音量合わせ前の声部を測定。音程の推定窓は15 msで、瞬間値の測定には使えない。

スペイン語 /si/ の二声を入れ替え、3種類の折り返しで部分再合成と全体のPCMが一致。参照コードを共有するオフライン例。聴感、言語全般、実機DAW、リアルタイムは未評価。

## en

[Overlap](contour-si.md#en)

Starting with the [phase example](residual-si.md#en), match each stem to its pre-blend RMS in three 5 ms windows using four smooth gain passes. Keep the previous audio for low levels, signed 16-bit overflow or peaks above 112% of the original. First 10 ms RMS ratios were 0.9975–1.0011. Peak ratio reached 1.104 within 15 ms. Mean pitch and phase differences increased slightly. Measurements precede mix normalization. The 15 ms pitch window cannot resolve instantaneous pitch.

Full and resumed PCM matched across three turns and two swapped Spanish /si/ parts. Shared offline reference code only. Listening, general language support, DAWs and real time untested.

## es

[Solape](contour-si.md#es)

A partir del [ejemplo de fase](residual-si.md#es), se ajusta cada voz al RMS previo a la mezcla de ciclos en tres ventanas de 5 ms con cuatro pasadas suaves. Se conserva el audio anterior si el nivel es bajo, se exceden los 16 bits con signo o el pico supera el 112% del original. La razón RMS inicial de 10 ms fue de 0,9975 a 1,0011 y la razón de pico llegó a 1,104 en 15 ms. Las desviaciones medias de tono y fase aumentaron ligeramente. Se midieron las voces antes de normalizar. La ventana de 15 ms no mide el tono instantáneo.

El PCM parcial coincidió con el completo en tres giros al intercambiar dos voces en /si/ español. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[重叠窗](contour-si.md#zh)

在[相位示例](residual-si.md#zh)上，以叠加周期前各声部的均方根为目标，分三个 5 ms 窗口平滑调节四次增益。电平过低、超出有符号 16 位范围或峰值超过原始值的 112% 时保留之前的音频。前 10 ms 均方根比为 0.9975 至 1.0011，15 ms 内峰值比最高为 1.104。音高与相位平均偏差略有增加。测量在混音归一化之前进行。15 ms 窗口无法测出瞬时音高。

西班牙语 /si/ 双声部互换，三种转折的局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
