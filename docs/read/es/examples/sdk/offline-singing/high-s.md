# offline-singing/0.2 · high_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-s.md) [![Español](../../../../../images/nav/lang-es.svg)](high-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/high_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_high_s.py) · [Input](rotate-s.md#en)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/rotate_s.py" rotations
python -B -X utf8 "$d/high_s.py" rotations
python -B -X utf8 "$d/check_high_s.py" rotations
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
rotations/{aeou,eoua,ouae,uaeo}/{original,reverse}/selected.wav → high.wav
high.json · 48000 Hz mono s16 [28800,191280) · RMS 2048 ±0.1
MIDI 81 · 100 → 80 BPM · resume 100800
phase RMS (degrees)      selected    high
/sa/                        4.256    2.765
/se/                        2.966    1.808
/so/                        1.681    0.586
/su/                        3.554    0.487
all 16                      3.255    1.695
mean |peak − target|        4.682    1.397 cents · 2/16 worse
phase weight      0%   12.5%   75%   100%     max H2–H5 change
notes              1       1     2     12          0.498 dB

5 harmonics · 2 profiles × 2 signs × 8 phases × 3 offsets × 3 registers
max |estimate − known pitch| (cents)   MIDI 57   MIDI 69   MIDI 81
Hann · 2 periods                         8.89      9.24      7.82
Blackman · 3 periods                     4.62      1.92      0.64
~~~

## ja

[母音長](length-s.md#ja)

[高音の位相補正](peak-sa.md#ja)を /sa se so su/ で比較する。基本波に対する第2〜第5倍音のレベルを下限−40 dBで測定。5 ms幅の9区間を2.5 msずつずらし、変化が0.5 dBを超える場合は補正を弱めるか見送る。表は見送りも含む。窓外の変化や音色の知覚まで保証しない。

既知の倍音波形288例で推定器を比較。高音の評価には3周期を使う。低音の一部で平均誤差が増えた。実声の瞬間音程は未確定。二声の配役を交換し部分と全体のPCMが一致。共通コードのオフライン例で聴感、言語全般、実機DAW、リアルタイムは未評価。

## en

[Length](length-s.md#en)

Compare [high phase correction](peak-sa.md#en) on /sa se so su/. Measure H2–H5 relative to H1 with a −40 dB floor. Across nine 5 ms windows spaced 2.5 ms apart, reduce or skip correction if any change exceeds 0.5 dB. Results include bypasses. This does not guarantee preservation outside those windows or perceived timbre.

Compare estimators on 288 known harmonic signals. Use three periods for high notes. Mean error increased on some low controls. Instantaneous vocal pitch remains uncertain. Full and resumed PCM matched with swapped parts. Shared offline code only. Listening, general language support, DAWs and real time untested.

## es

[Duración](length-s.md#es)

Se compara el [ajuste de fase agudo](peak-sa.md#es) en /sa se so su/. Se miden H2–H5 respecto a H1 con un mínimo de −40 dB. En nueve ventanas de 5 ms cada 2,5 ms se reduce u omite el ajuste si algún cambio supera 0,5 dB. La tabla incluye las omisiones. No garantiza el timbre percibido ni lo que ocurre fuera de esas ventanas.

Se comparan estimadores con 288 señales armónicas conocidas. Se usan tres periodos para agudos. Aumentó el error medio en algunos graves. El tono vocal instantáneo sigue siendo incierto. Coincidieron el PCM parcial y el completo con voces intercambiadas. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[时长](length-s.md#zh)

在 /sa se so su/ 上比较[高音相位修正](peak-sa.md#zh)。以基频为参照测量第二至第五谐波，最低为 −40 dB。使用九个间隔 2.5 ms、宽 5 ms 的窗口，任一变化超过 0.5 dB 时减弱或跳过修正。表中包含跳过的情况。不能保证窗口外的变化或感知音色不变。

用 288 个已知谐波信号比较估计方法。高音使用三个周期。部分低音的平均误差增大。歌声瞬时音高仍未确定。双声部交换后局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
