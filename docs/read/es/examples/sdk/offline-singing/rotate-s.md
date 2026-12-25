# offline-singing/0.2 · rotate_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rotate-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rotate-s.md) [![Español](../../../../../images/nav/lang-es.svg)](rotate-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rotate-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rotate-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/rotate_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_rotate_s.py) · [Stem verification](../../../../../../examples/sdk/offline-singing/check_s_vowels.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/rotate_s.py" rotations
python -B -X utf8 "$d/check_rotate_s.py" rotations
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
rotations/{aeou,eoua,ouae,uaeo}/{original,reverse}/
paired.ostf → fixed.wav / selected.wav · RMS 2048 ±0.1 · selected.json
48000 Hz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
                                    original    fixed   selected
phase RMS (degrees) · first sa ×4     0.401     0.516    0.374
phase RMS (degrees) · all 64          5.105     1.852    1.834
mean |pitch − target| (cents)        16.610    15.567   15.800
worse vs fixed · phase 6/64 · pitch 20/64
candidate weight     0%   25%   50%   75%   100%
notes                16     2     5     3     38
~~~

## ja

[音域](register-sa.md#ja)

[前回のフレーズ](s-vowels.md#ja)の4か所で母音を順に入れ替え、二声の配役も交換する。元の波形と従来の補正を25%刻みで混ぜ、指定音程に沿った基本波の位相差が小さい候補を選ぶ。MIDI 55〜96が対象。冒頭10 msの実効値差が1%以上、または5 msごとの移動窓で5%を超える候補は除く。基本波が弱ければ元の音を使う。

選択用とは別の窓で位相を検査。先行子音は変わらず、部分と全体のPCMが一致。音程差は18.75 msを中心とする15 ms幅の推定値と指定値の差。音高、長さ、前後の音が同時に変わるため、音域だけの影響は特定できない。参照コードを共有するオフライン例で、聴感、実機DAW、言語全般、リアルタイムは未評価。

## en

[Range](register-sa.md#en)

Rotate four vowels in the [previous phrase](s-vowels.md#en) and swap both parts. Mix the original and previous correction in 25% steps, minimizing fundamental phase deviation against score pitch. MIDI 55–96 only. Reject candidates with at least 1% RMS change over the first 10 ms or more than 5% over moving 5 ms windows. Keep the original when the fundamental is weak.

Verify phase with separate windows. Leading consonants stayed intact and resumed PCM matched full PCM. Pitch differences use a 15 ms estimate centered at 18.75 ms. Pitch, duration and neighbors vary together, so register effects cannot be isolated. Shared offline code only. Listening, DAWs, general language support and real time untested.

## es

[Registro](register-sa.md#es)

Se rotan cuatro vocales de la [frase anterior](s-vowels.md#es) y se intercambian las dos voces. Se mezcla el original con la corrección previa en pasos del 25% para minimizar la desviación de fase fundamental según el tono indicado. Solo MIDI 55–96. Se descartan cambios de RMS de al menos 1% en los primeros 10 ms o superiores al 5% en ventanas móviles de 5 ms. Se conserva el original si la fundamental es débil.

Se verifica la fase con ventanas distintas. Se conservaron las consonantes y coincidieron el PCM parcial y el completo. Se estima el tono en 15 ms centrados en 18,75 ms. El tono, la duración y los sonidos vecinos varían juntos, sin aislar el registro. Código común sin conexión. Sin evaluación auditiva, lingüística general, en DAW ni en tiempo real.

## zh

[音区](register-sa.md#zh)

轮换[原短句](s-vowels.md#zh)中四个元音的位置并交换双声部。按 25% 步长混合原音和之前的修正音，选择相对指定音高的基频相位偏差较小的候选。仅适用于 MIDI 55–96。前 10 ms 均方根变化达到 1% 或任一 5 ms 滑动窗口变化超过 5% 时排除候选。基频较弱时保留原音。

使用不同的窗口验证相位。先行辅音不变，局部与完整合成 PCM 一致。音高偏差使用以 18.75 ms 为中心的 15 ms 窗口估计。音高、时长与相邻音同时变化，无法单独确定音区的影响。仅验证共享代码的离线示例，未评估听感、实际 DAW、通用语言支持或实时性能。
