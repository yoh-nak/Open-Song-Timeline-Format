# offline-singing/0.2 · dynamics_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/dynamics-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/dynamics-s.md) [![Español](../../../../../images/nav/lang-es.svg)](dynamics-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/dynamics-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/dynamics-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/dynamics_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_dynamics_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/dynamics_s.py" levels
python -B -X utf8 "$d/check_dynamics_s.py" levels
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
MIDI 81 · /sa se so su/ × 2 voices × 2 assignments
levels/{24,80}/{original,reverse}/ · sliding.wav → local.wav
velocity     phase RMS (°)    mean |peak error| (cent)   max ΔH2–5 (dB, local)
24           4.413 → 1.938       1.782 → 1.386               0.4985
80           2.707 → 1.442       1.662 → 1.363               0.4833

levels/{original,reverse}-levels.wav · peak 24000
0            3.385    3.885          7.270 s
| velocity 24 | 0.5 s | velocity 80 |
RMS Δ dB 35–45 ms       sa      se      so      su
original                6.460   7.000   1.989   7.000
reverse                 6.679   6.999   1.042   7.000
~~~

## ja

[声部の重なり](focus-s.md#ja)

[時刻補正](shift-s.md#ja)を日本語の母音とスペイン語の音節が交互に現れるフレーズで比較。空の出力先を新規作成する。各条件内の比較は RMS 2048 に合わせ、強弱比較ではその倍率を戻して前後を同じ倍率で書き出す。各声部で約7 dBの差があっても、合唱の /so/ では差が小さい。

4種類のカーブで頂点の推定音程差が各強弱で1音ずつ増加。先行子音を保持し、途中再開と全体のPCMは一致。共通コードによるオフライン例。自然さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Overlap](focus-s.md#en)

Compare [time shifts](shift-s.md#en) on alternating Japanese vowels and Spanish syllables. Use a fresh output directory. Within each velocity, compare at RMS 2048. The reels undo that gain and apply one scale across both excerpts. Individual voices differ by about 7 dB but the mixed /so/ shows less contrast.

Across four contours, estimated peak error rose on one note per velocity. Leading consonants survived and resumed PCM matched full renders. Shared offline code only. Naturalness, general language support, DAWs and real time untested.

## es

[Solapamiento](focus-s.md#es)

Compare [ajustes temporales](shift-s.md#es) alternando vocales japonesas y sílabas españolas. Use una carpeta nueva. Compare a RMS 2048 dentro de cada intensidad. Las secuencias deshacen esa ganancia y aplican una escala común. Cada voz cambia unos 7 dB, pero el contraste disminuye en la mezcla de /so/.

Con cuatro curvas, aumentó el error de tono estimado en el extremo de una nota por intensidad. Se conservaron las consonantes anticipadas y coincidieron el PCM parcial y el completo. Código común sin conexión. Sin evaluar naturalidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[声部重叠](focus-s.md#zh)

交替使用日语元音与西班牙语音节比较[时间偏移](shift-s.md#zh)。使用新输出目录。同一力度内按 RMS 2048 比较。试听文件先还原增益，再对两段应用相同倍率。各声部相差约 7 dB，但混音中 /so/ 的差异较小。

四种曲线中，每种力度各有一个音符的峰值音高估计误差增大。保留了提前发音的辅音，分段续算与完整合成的 PCM 一致。仅验证共享代码的离线示例。未评估自然度、通用语言支持、实际 DAW 或实时性能。
