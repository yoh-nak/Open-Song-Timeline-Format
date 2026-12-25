# offline-singing/0.2 · length_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/length-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/length-s.md) [![Español](../../../../../images/nav/lang-es.svg)](length-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/length-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/length-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/length_s.py) · [Processor](../../../../../../examples/sdk/offline-singing/high_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_length_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/length_s.py" lengths
python -B -X utf8 "$d/check_length_s.py" lengths
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
lengths/{64,128,320}/{aeou,eoua,ouae,uaeo}/{original,reverse}/
selected.wav → high.wav / sliding.wav · RMS 2048 ±0.1 · sliding.json
48000 Hz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
MIDI 81 · /sa se so su/ · two parts × two assignments
ticks              64        128       320
frames           2400       4800     12000
ms                 50        100       250
per duration · 16 entries      selected    high    sliding
max H2–H5 change (dB)             0.000   0.756     0.486
phase RMS (degrees)               3.255   1.695     1.779
mean |peak − target| (cents)      4.682   1.397     1.741
~~~

## ja

[時刻補正](shift-s.md#ja)

[高音の補正例](high-s.md#ja)で音符・母音の長さとカーブの終端だけを変更。各長さ16音で冒頭の測定結果は一致した。前回の9区間を、5 ms幅の窓を1サンプルずつ動かす方式で再測定。基本波に対する第2〜第5倍音のレベルを下限−40 dBで比較し、1,441か所すべてで変化が0.5 dB以内になる補正量を1/16刻みで選ぶ。表の基準は selected。倍音比の最大変化は減ったが、high より音程と位相の偏差が増えた。

先行子音、母音の30 ms以降、次の音符は補正前の声部と一致。部分再合成と全体のPCMも一致。共通参照実装のオフライン例で、音色の知覚、言語全般、実機DAW、リアルタイムは未評価。

## en

[Shift](shift-s.md#en)

Vary only note and vowel length and the final curve endpoint in the [high vowel example](high-s.md#en). The 16 entries per duration gave identical onset measurements. Recheck the previous nine-window method using 5 ms windows at one-sample hops. Compare H2–H5 relative to H1 with a −40 dB floor. Choose a blend in sixteenths that keeps changes within 0.5 dB at all 1,441 centers. Relative to selected, sliding reduced maximum harmonic change but increased phase and pitch deviations compared with high.

Leading consonants, the vowel from 30 ms onward and subsequent notes stayed intact in the stems. Full and resumed PCM matched. Shared offline reference code only. Perceived timbre, general language support, DAWs and real time untested.

## es

[Ajuste](shift-s.md#es)

En el [ejemplo agudo](high-s.md#es) solo cambian las duraciones de nota y vocal y el extremo final de la curva. Las 16 entradas por duración dieron las mismas mediciones iniciales. Se vuelve a medir el método anterior de nueve ventanas con ventanas de 5 ms cada muestra. Se comparan H2–H5 respecto a H1 con mínimo de −40 dB. Se elige la mezcla en pasos de 1/16 para limitar el cambio a 0,5 dB en los 1.441 centros. Respecto a selected, sliding redujo el cambio armónico máximo, pero aumentó las desviaciones de fase y tono frente a high.

Se conservaron las consonantes, la vocal desde 30 ms y las notas siguientes. El PCM parcial coincidió con el completo. Código común sin conexión. Sin evaluación perceptiva, lingüística general, en DAW ni en tiempo real.

## zh

[时移](shift-s.md#zh)

仅改变[高音示例](high-s.md#zh)的音符与元音时长及曲线终点。每种时长的 16 个音符起音测量结果一致。使用每次移动一个采样点的 5 ms 窗口重新测量之前的九窗口方法。比较第二至第五谐波相对基频的电平，下限 −40 dB。按 1/16 步长选择混合比例，确保 1,441 个中心的变化均不超过 0.5 dB。以 selected 为基准，sliding 降低了最大谐波变化，但相位和音高偏差高于 high。

先行辅音、元音 30 ms 之后的波形及后续音符保持不变。局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估音色听感、通用语言支持、实际 DAW 或实时性能。
