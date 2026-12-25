# offline-singing/0.2 · 青い朝 · morning_pitch.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/morning-pitch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/morning-pitch.md) [![Español](../../../../../images/nav/lang-es.svg)](morning-pitch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/morning-pitch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/morning-pitch.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/morning_pitch.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_morning_pitch.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/blue_morning.py" morning
python -B -X utf8 "$d/morning_pitch.py" morning glide
python -B -X utf8 "$d/check_morning_pitch.py" morning glide
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,500880) · 100 → 80 BPM · resume 172800
glide/original.ostf → glide/glide.ostf
glide/{original,reverse}/compare.wav · RMS 2048 per take
0           9.835    10.335         20.170 s
| arc.wav   | 0.5 s  | glide.wav    |
                    note boundary
MIDI 62    −40 ms       0 ms        +40 ms   MIDI 65
cents           0 → +150 | −150 → 0
mean absolute pitch difference (cents, 30 ms autocorrelation)
                         rising              falling
−15 ms vs +15 ms    219.00 → 113.87 (20)   230.12 → 122.21 (14)
gate vs midpoint     36.15 →  12.89 (20)    17.02 →   8.52 (10)
~~~

## ja

[移行時間](morning-timing.md#ja)

[フレーズの抑揚](morning-arc.md#ja)を両方に適用。新しい出力先を使う。連続する母音の1〜4半音の移行を、境界の前後40〜40.625 msに分ける。元のスコアを保存し、既存のカーブがあるノート、休符、子音は対象外。最初の上昇は0.450秒と10.785秒付近。

境界の前後15 msの変化幅は全34か所で減少。境界そのものは旧音声の下降4か所で自己相関のピークが不確かで除外。比較可能な30か所のうち8か所は中間音程との差が増加した。前後60 msの指定音程との差は最大0.105セント。両配役で部分と全体のPCMが一致。手入力の日本語IPA、compact の /ɯ/ → /u/ 代替を含む共通コード例。自然さ、明瞭さ、日本語全般、実機DAW、リアルタイムは未評価。

## en

[Glide timing](morning-timing.md#en)

Use [phrase dynamics](morning-arc.md#en) on both takes and fresh directories. Spread 1–4 semitone moves between adjacent vowels across 40–40.625 ms on each side. Keep the original score and skip notes with existing curves, rests and consonants. Listen near 0.450 and 10.785 s.

All 34 changes across ±15 ms narrowed. Four baseline falling gates had uncertain correlation peaks and were excluded only from the midpoint comparison. Eight of 30 comparable gates moved farther from the midpoint. Maximum deviation at ±60 ms was 0.105 cent. Both resumed casts matched full PCM. Shared code with manual Japanese IPA and compact /ɯ/ to /u/ fallback. Naturalness, intelligibility, general Japanese support, DAWs and real time untested.

## es

[Duración del enlace](morning-timing.md#es)

Use [dinámica de frase](morning-arc.md#es) en ambas tomas y carpetas nuevas. Se reparten cambios de 1–4 semitonos entre vocales contiguas en 40–40,625 ms por lado. Se guarda el original y se omiten notas con curvas, silencios y consonantes. Escuche cerca de 0,450 y 10,785 s.

Disminuyeron los 34 cambios entre ±15 ms. Se excluyeron cuatro descensos originales con picos inciertos solo al comparar el punto medio. Ocho de 30 se alejaron del punto medio. Desviación máxima a ±60 ms de 0,105 cents. Ambas síntesis parciales coincidieron con las completas. Código común con IPA japonés manual y sustitución de /ɯ/ por /u/ en compact. Sin evaluar naturalidad, inteligibilidad, japonés general, DAW ni tiempo real.

## zh

[过渡时长](morning-timing.md#zh)

两段均应用[乐句力度](morning-arc.md#zh)，请使用新目录。连续元音间的 1–4 个半音变化分布在交界两侧各 40–40.625 ms 内。保留原始曲目，跳过已有曲线的音符、休止和辅音。可试听 0.450 和 10.785 秒附近。

34 处交界前后 15 ms 的变化幅度均减小。原音中四处下降交界的相关峰不确定，仅从中间音高比较中排除。可比较的 30 处中有 8 处偏差增大。前后 60 ms 的最大偏差为 0.105 音分。两种分配下续算与完整合成 PCM 一致。共用代码，手工标注日语 IPA，compact 将 /ɯ/ 映射为 /u/。未评估自然度、清晰度、通用日语支持、实际 DAW 或实时性能。
