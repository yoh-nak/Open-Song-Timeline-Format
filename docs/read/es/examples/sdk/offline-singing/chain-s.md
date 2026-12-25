# offline-singing/0.2 · chain_s.py

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/chain-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/chain-s.md) [![Español](../../../../../images/nav/lang-es.svg)](chain-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/chain-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/chain-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/chain_s.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_chain_s.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/chain_s.py" takes
python -B -X utf8 "$d/check_chain_s.py" takes
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
48 kHz mono s16 [28800,191280) · 100 → 80 BPM · resume 100800
takes/{chain,rest}/{24,80}/{original,reverse}/{0,-9,-18}/
weighted.wav → joined.wav → supported.wav · RMS 2048 · supported.json

chain     136800    140700 141600    145500 146400
lead      | o       | s    | a       | s    | u ...
WAV       2.250     2.33125 2.350    2.43125 2.450 s
rest      +37.5 ms before /su/
24 mixes · 16 unchanged · 18 connected transitions · 12 corrected
/s/ RMS vs weighted, before monitor gain (12 corrected)
joined            −5.392 to −3.175 dB
supported         −3.000 ± 0.001 dB
4–10 kHz mix      +0.176 to +2.392 dB vs joined
4–10 kHz isolated lead / backing    +26.392 to +34.375 dB
~~~

## ja

[短い子音](short-s.md#ja)

新しい出力先で[連続発音](joined-s.md#ja)を /so sa su/ に拡張。音節別の調整を基準に、連続処理で /s/ の合唱RMSが3 dBを超えて下がった分だけ、合唱全体を最大3 dB持ち上げる。前後10 msで滑らかに変え、16ビットの余裕を超えず、無音は保持する。3 dBはこの例の試験値。休符をまたぐ補正はしない。

声部比は合唱前に各声部を分けて測定。合唱後の共通倍率で声部比の改善は主張しない。8組で途中再開と全体合成のPCMが一致。共通コードによる2声例。聞き取りやすさ、自然さ、言語全般、実機DAW、リアルタイムは未評価。

## en

[Short consonants](short-s.md#en)

Use a fresh directory. Extend [connected syllables](joined-s.md#en) to /so sa su/. If joined mix RMS during /s/ drops by more than 3 dB relative to per-syllable processing, restore the excess loss on the whole mix. Use 10 ms shoulders, at most 3 dB and available s16 headroom. Keep silence and skip transitions across rests. The threshold is experimental.

Measure the voice ratio on separate stems before mixing. Common gain makes no claim of improved separation. Eight resumed pairs matched full PCM. Two voices with shared code. Intelligibility, naturalness, general language support, DAWs and real time untested.

## es

[Consonantes breves](short-s.md#es)

Use una carpeta nueva. Se amplían las [sílabas continuas](joined-s.md#es) a /so sa su/. Si el RMS de la mezcla durante /s/ cae más de 3 dB frente al ajuste por sílaba, se compensa el exceso en toda la mezcla. Transiciones de 10 ms, máximo 3 dB y límite s16. Se conserva el silencio y no se enlazan pausas. El umbral es experimental.

La relación entre voces se mide antes de mezclar. La ganancia común no demuestra mayor separación. Ocho pares parciales coincidieron con el PCM completo. Dos voces con código común. Sin evaluar inteligibilidad, naturalidad, cobertura lingüística general, DAW ni tiempo real.

## zh

[短辅音](short-s.md#zh)

使用新目录，将[连续音节](joined-s.md#zh)扩展为 /so sa su/。与逐音节处理相比，若 /s/ 期间混音 RMS 下降超过 3 dB，则对整个混音补偿超出部分。两端各平滑过渡 10 ms，增益最多 3 dB，受 s16 余量限制。保留静音，不跨休止连接。阈值仅供本例试验。

声部比在混音前分别测量。共同增益不代表声部分离度提高。8 组续算与完整合成 PCM 一致。两个声部共用代码。未评估清晰度、自然度、通用语言支持、实际 DAW 或实时性能。
