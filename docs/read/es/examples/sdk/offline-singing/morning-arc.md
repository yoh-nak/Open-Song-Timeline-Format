# offline-singing/0.2 · 青い朝 · morning_arc.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/morning-arc.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/morning-arc.md) [![Español](../../../../../images/nav/lang-es.svg)](morning-arc.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/morning-arc.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/morning-arc.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/morning_arc.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_morning_arc.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/blue_morning.py" morning
python -B -X utf8 "$d/morning_arc.py" morning balanced
python -B -X utf8 "$d/check_morning_arc.py" morning balanced
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,500880) · 100 → 80 BPM · resume 172800
balanced/{original,reverse}/ · arc.json · compare.wav · RMS 2048 per take
0           9.835    10.335         20.170 s
| soft.wav  | 0.5 s  | arc.wav      |
青い朝         愛を追う           青い朝
0 → 2.700    3.000 → 6.075     6.450 → 9.825 s
mean |Δ RMS| across adjacent vowels (dB, before monitor gain)
                               soft.wav    level.wav   arc.wav
stems ±30 ms            n=40     1.508       0.708      0.572
mix   ±30 ms            n=20     0.924       0.595      0.317
stems 70–100 ms away    n=40     2.953       1.299      1.412
~~~

## ja

[音程移行](morning-pitch.md#ja)

[青い朝](blue-morning.md#ja)の語尾を保ち、声部ごとに各母音の中央100 msを測る。level はフレーズ内で大きい母音を最大4.5 dB下げる。arc は中央に向かって強まる1.5 dBの抑揚も加える。境界の前後30 msの差が増す場合は元の音量比を保つ。合唱では両声部が同時に母音を切り替える場合に限る。

境界の差は全60か所で増加が0.001 dB以内。70〜100 ms離れた測定では声部別に3か所で増加。音量合わせ前の子音・休符・語尾を保持し、両配役で部分合成と全体合成が一致。手入力の日本語IPAで compact は /ɯ/ を /u/ に代替。共通コードの例。自然さ、明瞭さ、日本語全般、実機DAW、リアルタイムは未評価。

## en

[Pitch transitions](morning-pitch.md#en)

Keep [Blue Morning](blue-morning.md#en) releases. Measure each vowel over its middle 100 ms per stem. Level attenuates louder vowels by up to 4.5 dB per phrase. Arc adds a 1.5 dB swell toward the middle. Preserve the original local balance if the difference across the two 30 ms windows grows. On the bus this applies only at shared vowel joins.

No increase exceeded 0.001 dB at the 60 joins. Three stem differences grew 70–100 ms away. Consonants, rests and endings stayed intact before monitor gain. Both resumed casts matched full renders. Manual Japanese IPA with compact /ɯ/ to /u/ fallback. Shared code. Naturalness, intelligibility, general Japanese support, DAWs and real time untested.

## es

[Transiciones de tono](morning-pitch.md#es)

Se conservan los finales de [Mañana azul](blue-morning.md#es). Se miden los 100 ms centrales de cada vocal por voz. Level atenúa las vocales más fuertes hasta 4,5 dB por frase. Arc añade un realce relativo de 1,5 dB hacia el centro. Si aumenta la diferencia entre las dos ventanas de 30 ms, se conserva el equilibrio local. En la mezcla solo se aplica en uniones simultáneas.

Ningún aumento superó 0,001 dB en las 60 uniones. A 70–100 ms aumentaron tres diferencias por voz. Se conservaron consonantes, pausas y finales antes de normalizar. Ambas síntesis parciales coincidieron con las completas. IPA japonés manual, compact sustituye /ɯ/ por /u/. Código común. Sin evaluar naturalidad, inteligibilidad, japonés general, DAW ni tiempo real.

## zh

[音高过渡](morning-pitch.md#zh)

保留[蓝色清晨](blue-morning.md#zh)的尾音。按声部测量每个元音中间的 100 ms。Level 将乐句中较响的元音最多降低 4.5 dB。Arc 加入向乐句中部渐强的 1.5 dB 相对起伏。若交界两侧 30 ms 窗口的差异增大，则保留原有局部音量比。混音中仅处理两声部同时换元音的情况。

60 处交界的增幅均未超过 0.001 dB。距交界 70–100 ms 时有三处声部差异增大。统一试听音量前保留辅音、休止和尾音。两种分配下续算与完整合成一致。日语 IPA 手工标注，compact 将 /ɯ/ 映射为 /u/。共用代码。未评估自然度、清晰度、通用日语支持、实际 DAW 或实时性能。
