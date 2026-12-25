# offline-singing/0.2 · envelope_si.py --contour

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/contour-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/contour-si.md) [![Español](../../../../../images/nav/lang-es.svg)](contour-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/contour-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/contour-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/envelope_si.py) · [Cycle blend](../../../../../../examples/sdk/offline-singing/bend_si.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_envelope_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/residual_si.py" compare
python -B -X utf8 "$d/envelope_si.py" compare
python -B -X utf8 "$d/envelope_si.py" compare --contour
python -B -X utf8 "$d/check_envelope_si.py" compare --contour
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
compare/{early,turns,middle}/{original,reverse}/
balanced.wav → contour.wav · RMS 2048 ±0.1 · contour.json
48000 Hz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
mean absolute deviation            balanced    contour    worse
RMS 0–10 ms                         0.062%     0.011%      4/48
RMS 5 ms · start 0,5,10 ms          0.118%     0.025%     16/144
RMS 5 ms · start 2.5,7.5 ms         1.501%     0.962%     33/96
RMS 5 ms · start 1.25+2.5k ms       1.393%     0.872%     67/192
pitch vs center (cents)             5.746      5.683      62/144
phase vs 25 ms (degrees)            1.050      0.917     146/720
~~~

## ja

[連続母音](s-vowels.md#ja)

[従来の強弱補正](envelope-si.md#ja)と比較する。後続周期を重ね始める相関の閾値を0.88から0.85に下げ、元の波形へ戻す時間を7から5 msに短縮。5 msの区間を2.5 msずつずらしてゲインを調整し、従来の補正で仕上げる。表の4行目は調整に使わない区間。音程の最大偏差は21.88→22.14セントに増加。両方式とも音量調整だけではサンプルの正負とゼロの位置は変わらなかった。15 ms幅の音程推定は瞬間値を示さない。

スペイン語 /si/ の二声を交換し3種類の折り返しで48音を測定。部分と全体のPCMが一致。共通コードのオフライン例で、実機DAW、聴感、言語全般、リアルタイムは未評価。

## en

[Vowels](s-vowels.md#en)

Compare with the [previous envelope](envelope-si.md#en). Lower the cycle blend correlation threshold from 0.88 to 0.85 and shorten the fade back from 7 to 5 ms. Fit 5 ms windows every 2.5 ms before the previous gain pass. Row four uses windows outside the fit. Maximum pitch deviation increased from 21.88 to 22.14 cents. Gain alone preserved sample signs and zero positions in both modes. The 15 ms pitch window cannot resolve instantaneous pitch.

48 notes across three turns with swapped Spanish /si/ parts. Full and resumed PCM matched. Shared offline code only. DAWs, listening, general language support and real time untested.

## es

[Vocales](s-vowels.md#es)

Frente al [ajuste anterior](envelope-si.md#es), el umbral de correlación baja de 0,88 a 0,85 y el retorno dura 5 ms en vez de 7. Se ajustan ventanas de 5 ms cada 2,5 ms antes del ajuste anterior. La cuarta fila usa ventanas externas al ajuste. La desviación máxima de tono subió de 21,88 a 22,14 cents. La ganancia conservó signos y ceros en ambos modos. La ventana de 15 ms no mide el tono instantáneo.

48 notas en tres giros con dos voces intercambiadas en /si/ español. El PCM parcial coincidió con el completo. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[元音](s-vowels.md#zh)

相比[原增益调整](envelope-si.md#zh)，周期混合相关阈值从 0.88 降至 0.85，回到原波形的过渡从 7 ms 缩至 5 ms。先每隔 2.5 ms 调节一个 5 ms 窗口，再执行原调整。第四行使用未参与调节的窗口。最大音高偏差从 21.88 增至 22.14 音分。两种模式单独调节增益时均保留了采样符号与零点位置。15 ms 窗口无法测出瞬时音高。

西班牙语 /si/ 双声部互换，三种转折共 48 个音符。局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估实际 DAW、听感、通用语言支持或实时性能。
