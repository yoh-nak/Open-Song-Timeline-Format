# offline-singing/0.2 · varied_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/varied-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/varied-s.md) [![Español](../../../../../images/nav/lang-es.svg)](varied-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/varied-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/varied-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/varied_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_varied_s.py) · [Filter](../../../../../../examples/sdk/offline-singing/upper_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/varied_s.py" mixed listen
python -B -X utf8 "$d/check_varied_s.py" mixed listen
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
listen/{16-32,32-16,8-24,24-8}/{original,reverse}/{0,-9,-18}/
compare.wav · RMS 2048 per take · MIDI 65,63,65 · /so sa se/
0          3.385   3.885       7.270 s
| previous | 0.5 s | upper     |
/s/ ends 2.350, 2.450 s and 6.235, 6.335 s
mean |Δ relative 10–14 kHz level| vs joined PCM (dB, changed phones only)
ticks    ms     frames    count    previous → upper
16      12.50     600       4       .1118 → .0069
24      18.75     900       2       .0610 → .0020
32      25.00    1200       3       .0925 → .0035
~~~

## ja

[青い朝](blue-morning.md#ja)

[最高域の補正](upper-s.md#ja)を300〜1,200フレームに拡張。実測は300、600、900、1,200フレーム。範囲外では補正を見送る。異なる長さの比較入力はエラー。空の出力先を新規作成する。32-16/reverse/0 で長い子音から短い子音への変化を比較できる。

旧版 d85215089 で再計算した24ミックスと前半が一致。6.25 msは従来どおりで、6ミックスの9か所が変化。音量合わせ前の区間外と両端のPCMを保持。8組で途中再開と全体合成が一致。共通コードの2声例。自然さ、明瞭さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Blue morning](blue-morning.md#en)

Extend [upper-band processing](upper-s.md#en) to 300–1,200 frames. Tested at 300, 600, 900 and 1,200 frames. Skip other lengths outside the range and reject unequal input lengths. Use fresh directories. Compare long then short consonants in 32-16/reverse/0.

All 24 first takes matched recalculation with d85215089. The 6.25 ms behavior stayed intact. Nine phones changed across six mixes. Outside samples and endpoints stayed exact before monitor gain. Eight resumed pairs matched full renders. Shared two-voice code. Naturalness, intelligibility, general language support, DAWs and real time untested.

## es

[Mañana azul](blue-morning.md#es)

Se amplía el [ajuste de la banda superior](upper-s.md#es) a 300–1.200 muestras. Se probaron 300, 600, 900 y 1.200. Se omiten duraciones fuera del intervalo y se rechazan entradas de distinta longitud. Use carpetas nuevas. Compare la consonante larga seguida de la corta en 32-16/reverse/0.

Las 24 primeras tomas coincidieron con el cálculo de d85215089. Se mantuvo el comportamiento de 6,25 ms. Cambiaron nueve consonantes en seis mezclas. Se conservaron extremos y muestras exteriores antes de normalizar. Ocho pares parciales coincidieron con los completos. Dos voces con código común. Sin evaluar naturalidad, inteligibilidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[蓝色清晨](blue-morning.md#zh)

将[最高频段处理](upper-s.md#zh)扩展至 300–1,200 帧。实测 300、600、900、1,200 帧。超出范围时跳过，输入长度不一致时报错。使用新目录。在 32-16/reverse/0 中比较先长后短的辅音。

24 个前半段均与 d85215089 重新计算的结果一致。6.25 ms 的处理保持不变。6 个混音中有 9 处辅音变化。统一试听音量前保留区间外和两端的 PCM。8 组续算与完整合成一致。两个声部共用代码。未评估自然度、清晰度、通用语言支持、实际 DAW 或实时性能。
