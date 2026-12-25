# offline-singing/0.2 · parallel_vowels.py --sibilant

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/parallel-sibilant.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/parallel-sibilant.md) [![Español](../../../../../images/nav/lang-es.svg)](parallel-sibilant.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/parallel-sibilant.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/parallel-sibilant.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_sibilant_vowels.py) · [DSP](../../../../../../examples/sdk/offline-singing/continuous.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_sibilant_vowels.py" gates/mixed-lengths.ostf hiss
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map hiss/map.json --mix gates/mixed-lengths.ostf voiced python "$d/parallel_vowels.py" --singer compact --sibilant
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · lookahead 2304 · tail 480
formants-{compact,extended}-parallel-sibilant/1
formant-onset-state-le/1+vowel-blend/1+short-vowels/1
/s/ + a i u · 60 / 250 ms vowels · 2 singers · --adaptive → --sibilant
/s/ ms   4–<12 kHz %      /s/ RMS dBFS       vowel 0–2 ms dBFS
 7.50    14.2 → 90.5      −24.76 → −27.63     −21.07 → −29.74
15.00    12.2 → 88.7      −23.50 → −25.14     −21.30 → −30.07
31.25    11.4 → 84.3      −23.19 → −24.91     −22.19 → −31.63
60.00    12.1 → 88.0      −23.06 → −24.63     −20.64 → −25.88
hiss/{A,B}-{adaptive,sibilant}.wav · RMS 2048 ± 0.1
A = extended lead + compact lower     B = compact lead + extended lower
frame    24000             26520     26880           29760
lead     | vowel           | /s/     | /i/           |
resume   ↑                           ↑
~~~

## ja

[母音に合わせた子音の音量](relative-s.md#ja)

[母音別の調整](adaptive.md#ja)に /s/ の帯域整形、母音直前の息と緩やかな立ち上がりを加える選択肢です。再開状態には直前の子音の長さを含めます。音源IDと状態形式を確認し、compact の置換表は明示的に渡します。

表は中央5ミリ秒のハン窓で測った帯域電力の割合と、各区間の実効値の平均です。/s/ 全体の音量は下がりました。母音開始20〜40ミリ秒の差は全48条件で0.2 dB未満です。別の2声の試験では8回の差分合成が全体合成と一致しました。聴感、言語別の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Relative consonant level](relative-s.md#en)

This option adds filtered /s/, a breath into the vowel and a softer attack to [adaptive vowels](adaptive.md#en). Resume state includes the previous consonant length. Match engine ID and state format and explicitly supply the compact map.

The table averages band power share in a central 5 ms Hann window and RMS levels over the indicated intervals. Overall /s/ level fell. Vowel RMS at 20–40 ms differed by less than 0.2 dB in all 48 cases. Eight partial renders matched full PCM in a separate two-voice test. Listening, language intelligibility, DAWs and real-time use remain untested.

## es

[Nivel relativo de la consonante](relative-s.md#es)

Esta opción añade /s/ filtrada, aire antes de la vocal y un ataque suave a las [vocales adaptativas](adaptive.md#es). El estado conserva la duración de la consonante previa. Compruebe el identificador y formato de estado y proporcione el mapa de compact.

La tabla promedia la proporción de potencia en una ventana Hann central de 5 ms y los niveles RMS indicados. Bajó el nivel global de /s/. La diferencia RMS entre 20 y 40 ms de la vocal fue inferior a 0,2 dB en los 48 casos. Ocho síntesis parciales de dos voces coincidieron con el PCM completo. Sin evaluar escucha, inteligibilidad por idioma, DAW ni tiempo real.

## zh

[辅音相对音量](relative-s.md#zh)

该模式在[自适应元音](adaptive.md#zh)基础上增加 /s/ 滤波、进入元音前的气流和柔和起音。恢复状态包含前一辅音时长。请匹配引擎标识和状态格式，并明确提供 compact 映射表。

表中为中央5毫秒汉恩窗的频带功率占比和各区间 RMS 电平的平均值。/s/ 整体音量降低。48个条件下元音开始后20至40毫秒的 RMS 差均小于0.2 dB。另一次双声部测试中8次局部合成 PCM 与完整合成一致。尚未评估听感、各语言清晰度、实际 DAW 和实时运行。
