# offline-singing/0.2 · dual_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/dual-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/dual-s.md) [![Español](../../../../../images/nav/lang-es.svg)](dual-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/dual-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/dual-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/dual_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_dual_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/band_s.py" timbre
python -B -X utf8 "$d/dual_s.py" timbre limited
python -B -X utf8 "$d/check_dual_s.py" timbre limited
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
limited/{57,69}/{eau,uoe}/reverse/0/ · band.wav → dual.wav · RMS 2048
24 mixes · 8 resumed pairs · 21 boosted phones · 3 changed
|Δ relative band level| vs joined.wav (dB) · 6.25 ms /s/
MIDI   order   end (s)   5–9 kHz          4–10 kHz         10–14 kHz
57     eau     2.350     .0434 → .0017    .0549 → .0027    .0364 → .0363
57     uoe     2.350     .3439 → .0011    .0979 → .0015    .0187 → .0020
69     uoe     2.450     .5397 → .1821    .3550 → .3385    .1234 → .1494
~~~

## ja

[最高域の補正](upper-s.md#ja)

[前回の比較](band-s.md#ja)を入力に、新しい出力先を指定する。5〜9 kHz帯の割合が inside よりも元の音から離れた場合だけ、合唱の子音内で3.5〜10 kHzの成分を調整する。5〜9 kHzのずれが inside より小さく、4〜10 kHzのずれが band 以下になる場合に採用。音量合わせ前の区間外PCMと両端を保持し、対象のRMS差は0.0005 dB未満。

5〜9 kHzは今回の選択に使用。別測定の10〜14 kHzは1か所でずれが増えた。同じ試験素材で調整・検証した共通コードの2声例。自然さ、明瞭さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Upper band](upper-s.md#en)

Use [prior comparison](band-s.md#en) inputs and a new destination. Adjust 3.5–10 kHz components within the mixed consonant only when the 5–9 kHz share deviates more than inside. Accept if 5–9 kHz drift falls below inside and 4–10 kHz drift does not exceed band. Outside samples and both endpoints stayed exact before monitor gain. Phone RMS changed by less than 0.0005 dB.

Selection now uses 5–9 kHz. A separate 10–14 kHz measurement worsened once. Two voices with shared code, tuned and checked on the same fixtures. Naturalness, intelligibility, general language support, DAWs and real time untested.

## es

[Banda superior](upper-s.md#es)

Use las entradas de la [comparación anterior](band-s.md#es) y un destino nuevo. Se ajustan componentes de 3,5–10 kHz en la consonante mezclada solo si la desviación de 5–9 kHz supera la de inside. Se acepta si esta baja respecto a inside y la de 4–10 kHz no supera la de band. Se conservaron ambos extremos y el PCM exterior antes de normalizar. El RMS varió menos de 0,0005 dB.

La selección usa 5–9 kHz. La medición aparte de 10–14 kHz empeoró una vez. Dos voces con código común, ajustadas y verificadas con los mismos ejemplos. Sin evaluar naturalidad, inteligibilidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[最高频段](upper-s.md#zh)

使用[上次比较](band-s.md#zh)的输入和新输出目录。仅当 5–9 kHz 占比偏差超过 inside 时，调整混音辅音中的 3.5–10 kHz 成分。若 5–9 kHz 偏差小于 inside 且 4–10 kHz 偏差不超过 band 则采用。统一试听音量前，区间外 PCM 与两端采样保持不变，辅音 RMS 变化小于 0.0005 dB。

本次选择使用了 5–9 kHz。另测的 10–14 kHz 有一处偏差增大。两个声部共用代码，调试和验证使用相同样本。未评估自然度、清晰度、通用语言支持、实际 DAW 或实时性能。
