# offline-singing/0.2 · 青い朝 · blue_morning.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blue-morning.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blue-morning.md) [![Español](../../../../../images/nav/lang-es.svg)](blue-morning.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blue-morning.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blue-morning.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/blue_morning.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_blue_morning.py) · [IPA](../../../../../../examples/sdk/offline-singing/compact.json)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/blue_morning.py" morning
python -B -X utf8 "$d/check_blue_morning.py" morning
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,500880) · 100 → 80 BPM · resume 172800
morning/{original,reverse}/ · paired.ostf · release.json
compare.wav · RMS 2048 per take
0            9.835    10.335          20.170 s
| plain.wav  | 0.5 s  | soft.wav      |
青い朝          愛を追う           青い朝
0 → 2.700     3.000 → 6.075     6.450 → 9.825 s
|Δ sample| at rest entry · before monitor gain
original   5383 → 0    9439 → 0
reverse    2072 → 0    7389 → 0
~~~

## ja

[母音のつながり](morning-arc.md#ja)

[子音長の比較](varied-s.md#ja)から新しい15音のスコアを作る。新規出力先を指定する。「青い朝／愛を追う／青い朝」の2声を入れ替えて比較。発音は手入力で、compact は /ɯ/ を /u/ に置換する。母音が300 ms以上続き、次の音素まで120 ms以上空く場合に、末尾の4分の1を上限120 msで減衰させる。曲末は10 msの余韻も含める。補正後の休符は13.035秒と16.410秒から。

両配役で途中再開と全体合成のPCMが一致。音量合わせ前の休符と次の歌い出しを保持。減衰開始後60 msの自己相関による推定音程差は最大1.14セント未満。共通コードのオフライン例。自然さ、歌詞の明瞭さ、日本語全般、実機DAW、リアルタイムは未評価。

## en

[Vowel joins](morning-arc.md#en)

Derive a new 15-note score from the [mixed-length example](varied-s.md#en). Use a fresh directory. Swap the duet voices for “Blue morning / chasing love / blue morning”. Pronunciations are manual. Compact maps /ɯ/ to /u/. For vowels at least 300 ms long followed by at least 120 ms of rest, fade the final quarter, capped at 120 ms. Include the 10 ms tail at song end. The second take enters rests at 13.035 and 16.410 s.

Resumed and full PCM matched in both casts. Rests and subsequent attacks stayed exact before monitor gain. Autocorrelation pitch estimates in the first 60 ms of each fade differed by less than 1.14 cents. Shared offline code. Naturalness, intelligibility, general Japanese support, DAWs and real time untested.

## es

[Uniones vocálicas](morning-arc.md#es)

Se crea una canción de 15 notas a partir del [ejemplo de duraciones](varied-s.md#es). Use un destino nuevo. Se intercambian las voces del dúo «Mañana azul / persiguiendo el amor / mañana azul». Pronunciación manual. Compact sustituye /ɯ/ por /u/. Si la vocal dura al menos 300 ms y le sigue un silencio de 120 ms o más, se atenúa el último cuarto hasta 120 ms. Al final se incluyen 10 ms de cola. Los silencios de la segunda toma empiezan en 13,035 y 16,410 s.

Coincidieron el PCM parcial y completo en ambos repartos. Se conservaron silencios y ataques siguientes antes de normalizar. La diferencia de tono estimada por autocorrelación en los primeros 60 ms de la atenuación fue inferior a 1,14 cents. Código común sin conexión. Sin evaluar naturalidad, inteligibilidad, japonés general, DAW ni tiempo real.

## zh

[元音衔接](morning-arc.md#zh)

基于[不同时长示例](varied-s.md#zh)创建 15 个音符的新曲目。使用新目录，交换二重唱《蓝色清晨／追寻爱／蓝色清晨》的声部。手工标注发音，compact 将 /ɯ/ 映射为 /u/。元音持续至少 300 ms 且随后休止至少 120 ms 时，淡出末尾四分之一，最长 120 ms。曲末包含 10 ms 尾音。第二段的休止始于 13.035 和 16.410 秒。

两种分配下续算与完整合成 PCM 一致。统一试听音量前保留休止及下一次起音。淡出前 60 ms 的自相关音高估计差小于 1.14 音分。仅验证共用代码的离线示例。未评估自然度、歌词清晰度、通用日语支持、实际 DAW 或实时性能。
