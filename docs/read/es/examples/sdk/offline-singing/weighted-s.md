# offline-singing/0.2 · weighted_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/weighted-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/weighted-s.md) [![Español](../../../../../images/nav/lang-es.svg)](weighted-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/weighted-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/weighted-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/weighted_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_weighted_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/weighted_s.py" offsets
python -B -X utf8 "$d/check_weighted_s.py" offsets
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
offsets/{-48,0,96,120}/{24,80}/{original,reverse}/{0,-9,-18}/
ticks      -48      0       96      120
lower ms   -37.5    0      +75      +93.75
lead /so/  2.250 s · RMS 2048 · local.wav / fixed.wav / weighted.wav
depthDb = clamp(20 log10(lowerRms / leadRms) + 6, 0, 6)
48 mixes · 24 skipped · 10 × 0 dB · 4 × 0.992–4.638 dB · 10 × 6 dB

lower −9 dB · Δ RMS dB (80 vs 24) at 35–45 ms
RMS(WAV[109680:110160]) / weighted.json.gains[name]
ticks    cast          local    fixed   weighted
 96      original      5.145    6.269    6.462
 96      reverse       4.235    5.671    6.298
120      original      5.145    6.382    6.580
120      reverse       3.611    5.465    6.188
~~~

## ja

[連続発音](joined-s.md#ja)

[固定処理](focus-s.md#ja)との比較用に、新しい出力先を指定する。下声のノート、/s/、母音、ピッチを一緒に移動する。下声のフェーダー設定後に重なりの両端15 msを除いて声部ごとのRMSを測る。無音の声部がある場合や下声が6 dB以上小さい場合は追加で下げない。独自の名前空間がある音素も除外する。

下声が先行・同時の24条件と下声が弱い10条件では調整前のPCMを保持。下声−18 dBでは強弱差をさらに広げず元のバランスを保つ。全16組で途中再開と全体合成が一致。共通コードの2声例で、自然さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Connected syllables](joined-s.md#en)

Use a fresh directory to compare [fixed attenuation](focus-s.md#en). Move the lower note, /s/, vowel and pitch together. Measure each stem after the fader, excluding 15 ms at both overlap edges. Skip silent pairs, lower levels at least 6 dB below the lead and namespaced phones.

Earlier or simultaneous entries (24) and quiet backing (10) retained unprocessed PCM. At −18 dB the original balance takes priority over further contrast. Full and resumed renders matched for all 16 pairs. Two voices with shared code. Naturalness, general language support, DAWs and real time untested.

## es

[Sílabas continuas](joined-s.md#es)

Use una carpeta nueva para comparar la [atenuación fija](focus-s.md#es). Desplace juntos la nota inferior, /s/, vocal y tono. Mida el RMS de cada voz tras ajustar el nivel, excluyendo 15 ms de cada extremo del solapamiento. Se omiten voces en silencio, acompañamiento al menos 6 dB más bajo y fonemas con espacio de nombres.

Las entradas anticipadas o simultáneas (24) y el acompañamiento débil (10) conservaron el PCM original. A −18 dB se conserva el equilibrio sin ampliar el contraste. Coincidieron la síntesis parcial y completa en los 16 pares. Dos voces con código común. Sin evaluar naturalidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[连续音节](joined-s.md#zh)

使用新目录比较[固定衰减](focus-s.md#zh)。同步移动低声部音符、/s/、元音和音高曲线。推子调整后，去掉重叠两端各 15 ms，测量各声部 RMS。任一声部静音、低声部至少低 6 dB 或音素带命名空间时跳过。

低声部提前或同时进入的 24 种情况和较弱的 10 种情况保留原始 PCM。−18 dB 时保留原有平衡，不再扩大力度差。16 组局部续算与完整合成一致。两个声部共用代码。未评估自然度、通用语言支持、实际 DAW 或实时性能。
