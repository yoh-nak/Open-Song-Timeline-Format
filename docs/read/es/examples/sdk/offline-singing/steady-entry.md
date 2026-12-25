# offline-singing/0.2 · parallel_vowels.py --steady-entry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/steady-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/steady-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](steady-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/steady-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/steady-entry.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_steady_entry.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_graded_s.py" gates/mixed-lengths.ostf pickup
python -B -X utf8 "$d/check_pitch_dependency.py" pickup/pickup.ostf pitch
python -B -X utf8 "$d/check_rest_release.py" pitch/before.ostf rests
python -B -X utf8 "$d/check_steady_entry.py" rests/before.ostf levels
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48000 Hz mono s16le · lookahead 7392 · tail 480
formants-{compact,extended}-parallel-steady-entry/1
attack      0 ms    2 ms    4 ms           8 ms          16 ms
            | RMS 1 | RMS 2 | gain → 1     | original breath | vowel
MIDI 48 59 69 76 × /a i u/ × 2 singers · 2 voice IDs × 8 attacks per group
first 2 ms RMS in dB · population SD       --phrase-entry → --steady-entry
mean across 24 groups                         2.085 → 0.460
compact /u/ MIDI 59                           3.951 → 1.199
extended /u/ MIDI 59                          3.981 → 0.905
levels/{compact,extended}-{before,after}.wav · /u/ × 8 · 60 ms each
levels/{compact,extended}/{dry,wet}.wav · duet · RMS 2048 ± 0.1
~~~

## ja

[持続母音のビブラート](sustain-preview.md#ja)

[母音開始時の息](phrase-entry.md#ja)と有声音の重なりで音量がばらつくため、最初の2区間で両者のパワーを別々に見積もり、最大±5 dBで補正します。補正は8ミリ秒以内で終わります。音量を合わせた before / after は反復音、dry / wet は同一スコアの2声です。

2声の休符後に最初の2区間の差は extended で10.00から7.79 dBに縮まり、compact では6.85から6.97 dBに増えました。両歌手で41760フレーム目からの再開と差分合成が全体合成に一致しました。聴感、明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Sustained vowels](sustain-preview.md#en)

Estimate separate voiced and [breath](phrase-entry.md#en) powers in the first two windows to limit level variation. Correction stays within ±5 dB and ends within 8 ms. The matched before / after files repeat a vowel. The dry / wet pairs use the same duet score.

After the duet rest, the first step fell from 10.00 to 7.79 dB for extended and rose from 6.85 to 6.97 dB for compact. Both singers matched full PCM on resume at frame 41760 and on partial edits. Listening, intelligibility, DAWs and real-time use remain untested.

## es

[Vocales sostenidas](sustain-preview.md#es)

Se estiman por separado la potencia de la voz y del [aire](phrase-entry.md#es) en las dos primeras ventanas. La corrección se limita a ±5 dB y termina en 8 ms. Los archivos igualados before / after repiten una vocal. Los pares dry / wet usan el mismo dúo.

Tras el silencio del dúo, el primer salto bajó de 10,00 a 7,79 dB en extended y subió de 6,85 a 6,97 dB en compact. Ambos cantantes coincidieron con el PCM completo al retomar el fotograma 41760 y tras ediciones parciales. Sin evaluar escucha, inteligibilidad, DAW ni tiempo real.

## zh

[持续元音](sustain-preview.md#zh)

在前两个窗口分别估计有声音和[气声](phrase-entry.md#zh)的功率，补偿限制在±5 dB以内，最长8毫秒。音量匹配的 before / after 为重复元音，dry / wet 使用同一双声部文件。

双声部休止后前两个窗口的电平差在 extended 从10.00降至7.79 dB，在 compact 从6.85升至6.97 dB。两位歌手从第41760帧恢复及局部编辑后均与完整合成 PCM 一致。尚未评估听感、清晰度、实际 DAW 和实时运行。
