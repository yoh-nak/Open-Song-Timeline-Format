# offline-singing/0.2 · parallel_vowels.py --graded-s

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/graded-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/graded-s.md) [![Español](../../../../../images/nav/lang-es.svg)](graded-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/graded-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/graded-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_graded_s.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_graded_s.py" gates/mixed-lengths.ostf comparison
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map comparison/map.json --mix comparison/pickup.ostf result python "$d/parallel_vowels.py" --singer compact --graded-s
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · tail 480
formants-{compact,extended}-parallel-graded-s/1
lookahead 7392 frames = 66 ms /s/ + 40 ms vowel + 48 ms filter
gain weight    0 → 1        full          1 → 0
/s/            6–7.5 ms     7.5–60 ms     60–66 ms
vowel          32–40 ms     ≥40 ms
/s/ PCM16 RMS  128–256      ≥256
/s/ → /a/ · MIDI 59 · max adjacent gain step (dB), gate −1 / 0 / +1 frame
gate                 extended             compact
                     balanced → graded    balanced → graded
/s/     6 ms         2.96811 → 0.00175    2.96785 → 0.00175
/s/    60 ms         0.63271 → 0.00048    0.63381 → 0.00043
/a/    40 ms         2.94818 → 0.00011    2.94496 → 0.00009
comparison/{A,B}-{balanced,graded-s}.wav · 6.25 ms pickup · RMS 2048 ± 0.1
A = extended lead + compact lower    B = compact lead + extended lower
~~~

## ja

[音程編集で変化したPCM](pitch-dependency.md#ja)

[母音に合わせる補正](relative-s.md#ja)を音素の長さと子音の実効値に応じて徐々に増減します。6.25ミリ秒の先行子音では補正が弱くなるので、冒頭の /s/ を比較してください。音源IDごとに置換表を確認します。先読みは154ミリ秒です。

表は補正前後の子音実効値の差を、境界前後で比較したものです。2歌手、6境界、各3点で母音PCMと再開状態が一致しました。2声の編集試験は両方式合計8回で全体合成と一致しました。聴感、歌詞の明瞭度、実機DAW、リアルタイムは未評価です。

## en

[PCM changes after pitch edits](pitch-dependency.md#en)

Fade the [relative gain](relative-s.md#en) according to both durations and consonant RMS. Compare the opening /s/ where the 6.25 ms pickup receives less gain. Check the engine-specific map. Lookahead is 154 ms.

The table compares changes in applied RMS gain, measured against the uncorrected consonant. Vowel PCM and checkpoints matched across two singers, six edges and three positions per edge. Eight duet edits across both modes matched full PCM. Listening, intelligibility, DAWs and real-time use remain untested.

## es

[Cambios de PCM](pitch-dependency.md#es)

La [ganancia relativa](relative-s.md#es) varía gradualmente con ambas duraciones y el RMS de la consonante. Compare la /s/ inicial de 6,25 ms que recibe menos ganancia. Revise el mapa del motor. La anticipación es de 154 ms.

La tabla compara variaciones de ganancia RMS respecto a la consonante sin corregir. El PCM vocálico y los estados coincidieron para dos cantantes, seis límites y tres posiciones por límite. Ocho ediciones del dúo en ambos modos igualaron el PCM completo. Sin evaluar escucha, inteligibilidad, DAW ni tiempo real.

## zh

[音高编辑后的 PCM 变化](pitch-dependency.md#zh)

根据两个音素的长度和辅音有效值渐变[相对增益](relative-s.md#zh)。请对比开头6.25毫秒的 /s/，其增益较小。请核对引擎映射表。前瞻为154毫秒。

表中比较相对于未补偿辅音的 RMS 增益变化。两位歌手、六个边界、每个边界三个位置的元音 PCM 和恢复状态均一致。两种模式共八次双声部编辑均与完整合成 PCM 一致。尚未评估听感、歌词清晰度、实际 DAW 和实时运行。
