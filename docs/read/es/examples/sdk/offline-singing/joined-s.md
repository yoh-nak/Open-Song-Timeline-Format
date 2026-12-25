# offline-singing/0.2 · joined_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/joined-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/joined-s.md) [![Español](../../../../../images/nav/lang-es.svg)](joined-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/joined-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/joined-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/joined_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_joined_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/joined_s.py" phrases
python -B -X utf8 "$d/check_joined_s.py" phrases
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
phrases/{joined,rest}/{24,80}/{original,reverse}/{0,-9,-18}/
weighted.wav → joined.wav · RMS 2048 · joined.json

frame     136800       140700   141600         146400
lead      | o          | s      | a            |
lower   o ------------------------------------------->
WAV       2.250        2.33125  2.350          2.450 s
transition [139487,142753) · 4 ms edge taper
24 mixes · 6 connected · 6 skipped · 12 rest (37.5 ms)
mix Δ RMS dB [140700,141600) before monitor gain
velocity   lower dB   original   reverse
24          0          −5.392     −4.739
24         −9          −2.067     −1.445
80          0          −4.437     −4.228
~~~

## ja

[3音節の音量補正](chain-s.md#ja)

新規出力先を指定し、[音節ごとの調整](weighted-s.md#ja)と比較する。主旋律の /so sa/ を同じ下声の母音が支え、両方に減衰が必要なら、間の /s/ をまたいで下声の減衰量を余弦曲線でつなぐ。調整窓の間隔は最大30 ms。休符ではつながない。表は子音区間の合唱全体の変化。主旋律の音源自体は変更しない。

一定入力で下声の調整量が途中で戻らないことを確認。区間外の正規化前PCMを保持し、8組で途中再開と全体合成が一致。既存48条件も通過。共通コードの2声例で、聞き取りやすさ、自然さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Three syllables](chain-s.md#en)

Use a fresh directory and compare [per-syllable attenuation](weighted-s.md#en). When both syllables in /so sa/ need attenuation of the same held lower vowel, interpolate its depth across /s/ with a cosine. Allow up to 30 ms between windows and never bridge rests. The table measures the whole mix during /s/. The lead stem is untouched.

A constant probe confirmed no intervening gain rebound. Pre-normalization PCM outside the transition stayed intact. Eight resumed pairs matched full renders and 48 earlier checks passed. Two voices with shared code. Intelligibility, naturalness, general language support, DAWs and real time untested.

## es

[Tres sílabas](chain-s.md#es)

Use una carpeta nueva y compare la [atenuación por sílaba](weighted-s.md#es). Si ambas sílabas de /so sa/ requieren atenuar la misma vocal inferior sostenida, se interpola la atenuación con un coseno durante /s/. Se permiten hasta 30 ms entre ventanas y se respetan los silencios. La tabla mide la mezcla durante /s/. No se modifica la pista principal.

Una señal constante confirmó que la ganancia no repunta. Se conservó el PCM sin normalizar fuera de la transición. Ocho pares parciales coincidieron con los completos y pasaron las 48 pruebas anteriores. Dos voces con código común. Sin evaluar inteligibilidad, naturalidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[三个音节](chain-s.md#zh)

指定新目录，与[逐音节衰减](weighted-s.md#zh)比较。若 /so sa/ 的两个音节都需要衰减低声部同一个持续元音，则跨越 /s/ 用余弦曲线连接衰减量。窗口间隔最多 30 ms，遇到休止则断开。表中数据为 /s/ 期间的混音变化，主声部音轨保持不变。

恒定信号验证增益中途未回升。过渡区间外归一化前的 PCM 保持不变。8 组续算与完整合成一致，原有 48 项检查通过。两个声部共用代码。未评估清晰度、自然度、通用语言支持、实际 DAW 或实时性能。
