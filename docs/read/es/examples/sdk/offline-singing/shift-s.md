# offline-singing/0.2 · shift_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/shift-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/shift-s.md) [![Español](../../../../../images/nav/lang-es.svg)](shift-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/shift-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/shift-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/shift_s.py) · [Phase](../../../../../../examples/sdk/offline-singing/peak_sa.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_shift_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/length_s.py" lengths
python -B -X utf8 "$d/shift_s.py" lengths
python -B -X utf8 "$d/check_shift_s.py" lengths
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
lengths/320/ouae/original/   /sa/    lengths/320/eoua/reverse/   /su/
sliding.wav → local.wav · RMS 2048 ±0.1 · local.json
48000 Hz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
MIDI 81 · /sa se so su/ · two parts × two assignments
50, 100, 250 ms · 16 per duration      sliding    local
max H2–H5 change (dB)                   0.486    0.464
phase RMS (degrees)                     1.779    1.328
mean |peak − target| (cents)            1.741    0.747
~~~

## ja

[強弱](dynamics-s.md#ja)

[母音長の比較](length-s.md#ja)と同じ入力を使用。倍音比の変化が0.5 dBを超えた場合、最大の変化を示す窓の中心から前後3.75 msだけ、読み出し時刻のずらし幅を滑らかに縮める。1,441か所の再検査を含め最大33回試し、条件を満たせなければ位相補正を見送る。補正前の selected を倍音比の基準とする。local.json の minShiftScale は時刻補正の最小倍率を表す。

比較音声の対象は2.250秒と2.344秒付近。各長さで4音の位相差と推定音程差がともに減り、12音は同じ。3条件で同じ歌い出しを使うため独立した48種類の発音ではない。先行子音と母音の30 ms以降は保持し、部分と全体のPCMが一致。共通コードのオフライン例で、聴感、言語全般、実機DAW、リアルタイムは未評価。

## en

[Dynamics](dynamics-s.md#en)

Use the [length comparison](length-s.md#en) inputs. If harmonic change exceeds 0.5 dB, smoothly attenuate the time shift within 3.75 ms of the worst window center. Try up to 33 times, checking 1,441 centers each time. Bypass if no candidate qualifies. Measure harmonic change against selected. In local.json, minShiftScale is the minimum time-shift multiplier.

Listen near 2.250 and 2.344 s. Both phase and estimated pitch deviations fell on four notes per duration and were unchanged on twelve. The same 16 attacks recur at three lengths. Consonants and samples from 30 ms onward stayed intact. Resumed and full PCM matched. Shared offline code only. Listening, general language support, DAWs and real time untested.

## es

[Dinámica](dynamics-s.md#es)

Se usan las entradas de la [comparación de duraciones](length-s.md#es). Si el cambio armónico supera 0,5 dB, se reduce suavemente el desplazamiento temporal a ±3,75 ms del centro con mayor cambio. Se prueban hasta 33 ajustes de 1.441 centros y se omite la corrección si ninguno cumple. La referencia armónica es selected. En local.json, minShiftScale indica el factor mínimo del desplazamiento.

Escuche cerca de 2,250 y 2,344 s. Por duración, bajaron las desviaciones de fase y tono estimado en cuatro notas y se mantuvieron en doce. Se repiten los mismos 16 ataques en tres duraciones. Se conservaron las consonantes y las muestras desde 30 ms. Coincidieron el PCM parcial y el completo. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[强弱](dynamics-s.md#zh)

使用[时长比较](length-s.md#zh)的输入。若谐波变化超过 0.5 dB，在变化最大的窗口中心前后 3.75 ms 内平滑减小时间偏移。每次检查 1,441 个中心，最多尝试 33 次，若均不满足条件则跳过相位修正。以 selected 为谐波基准。local.json 中的 minShiftScale 表示最小时间偏移倍率。

试听位置约为 2.250 和 2.344 秒。每种时长有四个音符的相位与估计音高偏差均减小，十二个保持不变。三种时长重复使用相同的 16 个起音。辅音及 30 ms 后的采样保持不变，局部与完整合成 PCM 一致。仅验证共享代码的离线示例，未评估听感、通用语言支持、实际 DAW 或实时性能。
