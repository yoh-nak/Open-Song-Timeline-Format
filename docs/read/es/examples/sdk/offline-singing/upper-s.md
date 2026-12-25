# offline-singing/0.2 · upper_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/upper-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/upper-s.md) [![Español](../../../../../images/nav/lang-es.svg)](upper-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/upper-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/upper-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/upper_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_upper_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/band_s.py" timbre
python -B -X utf8 "$d/upper_s.py" inputs blind timbre prior
python -B -X utf8 "$d/check_upper_s.py" inputs blind timbre prior
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
blind/{62,74}/{aeo,oua}/{original,reverse}/{0,-9,-18}/
prior/{57,69}/{eau,uoe}/{original,reverse}/{0,-9,-18}/
dual.wav → upper.wav · RMS 2048 · 6.25 ms /s/ ending at 2.350 and 2.450 s
mean |Δ relative level| vs joined.wav (dB) · 24 mixes per set
set    changed   4–10 kHz          5–9 kHz           10–14 kHz
blind  13/21     .0888 → .0874     .0580 → .0594     .0776 → .0099
prior  15/21     .1186 → .1165     .0777 → .0791     .0959 → .0095
~~~

## ja

[子音長の比較](varied-s.md#ja)

[2帯域の補正](dual-s.md#ja)後の合唱で10〜14 kHzの割合を調整。新規出力先を使う。新しい母音配列と音域を合成する前に処理を固定した。blind は未使用の入力を表し、試聴試験ではない。各組の補正済み子音21か所を測定。MIDI 74 の /so su sa/ は original/0 の2.350秒直前で比較できる。

音量合わせ前は最高域の偏差が0.01 dB以上縮まり、他2帯域の偏差増加が各0.005 dB以内の候補を採用。子音外と両端は保持し、対象のRMS変化は0.0005 dB以内。WAVでは新規素材の5〜9 kHzの偏差が11か所で増加し、最大増加は0.0051 dB。全16組で途中再開と全体合成が一致。共通コードの2声例。自然さ、明瞭さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Mixed lengths](varied-s.md#en)

Adjust the 10–14 kHz share after [dual-band processing](dual-s.md#en). Use fresh directories. The algorithm was fixed before generating new orders and registers. The blind folder denotes held-out inputs, not a listening test. Measurements include 21 boosted phones per set. Compare MIDI 74 /so su sa/ in original/0 just before 2.350 s.

Before monitor gain, require at least 0.01 dB less upper drift and at most 0.005 dB additional drift in each other band. Outside samples and endpoints stayed intact. Phone RMS changed by at most 0.0005 dB. In new WAVs, 5–9 kHz drift rose on 11 phones by up to 0.0051 dB. All 16 resumed pairs matched full renders. Shared two-voice code. Naturalness, intelligibility, general language support, DAWs and real time untested.

## es

[Duraciones mixtas](varied-s.md#es)

Se ajusta la proporción de 10–14 kHz tras [dos bandas](dual-s.md#es). Use carpetas nuevas. El algoritmo quedó fijado antes de generar nuevas secuencias y registros. La carpeta blind contiene entradas reservadas, sin prueba auditiva. Se midieron 21 consonantes por grupo. Compare MIDI 74 /so su sa/ en original/0 justo antes de 2,350 s.

Antes de normalizar se exige una reducción mínima de 0,01 dB en la desviación superior y un aumento máximo de 0,005 dB en cada otra banda. Se conservaron extremos y muestras exteriores. El RMS varió hasta 0,0005 dB. En los WAV nuevos la desviación de 5–9 kHz subió en 11 casos hasta 0,0051 dB adicionales. Los 16 pares parciales coincidieron con los completos. Dos voces con código común. Sin evaluar naturalidad, inteligibilidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[不同辅音时长](varied-s.md#zh)

在[双频段处理](dual-s.md#zh)后调整 10–14 kHz 占比。请使用新目录。生成新元音序列和音域前已固定算法。blind 目录表示预留输入，未进行盲听。每组测量 21 个已增强的辅音。可在 MIDI 74 的 /so su sa/ 中比较 original/0 下 2.350 秒前的片段。

统一试听音量前，要求最高频段偏差至少减小 0.01 dB，另两段偏差各增加不超过 0.005 dB。保留音素外及两端采样，音素 RMS 变化不超过 0.0005 dB。新 WAV 中 11 处的 5–9 kHz 偏差增大，最大增幅 0.0051 dB。16 组续算与完整合成一致。两个声部共用代码。未评估自然度、清晰度、通用语言支持、实际 DAW 或实时性能。
