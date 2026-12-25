# offline-singing/0.2 · parallel_vowels.py --phrase-entry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-entry.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_phrase_entry.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_graded_s.py" gates/mixed-lengths.ostf pickup
python -B -X utf8 "$d/check_pitch_dependency.py" pickup/pickup.ostf pitch
python -B -X utf8 "$d/check_rest_release.py" pitch/before.ostf rests
python -B -X utf8 "$d/check_phrase_entry.py" rests/before.ostf attack
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48000 Hz mono s16le · lookahead 7392 · tail 480
formants-{compact,extended}-parallel-phrase-entry/1
lead frame    40560         41760              42528
              | rest 25 ms  | onset 16 ms      | original PCM
max |Δ RMS| · PCM16 · silence then nine 2 ms windows
                  --rest-release → --phrase-entry
compact                 4892 → 2596
extended                4928 → 2271
attack/{compact,extended}/{dry,wet}.wav · matched RMS 2048 ± 0.1
MIDI 48 59 69 76 × a i u × 60 / 250 ms × 2 singers × vowel / s + vowel
~~~

## ja

[母音を繰り返すときの音量](steady-entry.md#ja)

[休符前の減衰](rest-release.md#ja)に加え、発振器と共鳴が初期状態の母音に弱い息を重ねます。声部IDと絶対位置から息の波形を決め、母音の共鳴を通します。対象は曲頭や休符後の最初の母音の最大16ミリ秒、音素長の3分の1以内です。dry と wet は同じスコアの処理前後です。

母音開始48条件で最初の4ミリ秒の実効値が6.57〜8.85 dB下がり、先行 /s/ ありの48条件はPCMが一致しました。表の差は線形値です。extended の最初の2区間の差は9.57から10.00 dBに増えました。両歌手で41760フレーム目から再開したPCMと差分合成がそれぞれ全体合成に一致しました。聴感、明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Repeated attack levels](steady-entry.md#en)

In addition to [rest release](rest-release.md#en), vowels with a reset oscillator and tract receive a breath filtered through their resonances. Voice ID and absolute frame determine the noise. The effect lasts at most 16 ms and one third of the phone, including at song start. Compare dry and wet on the same score.

First 4 ms RMS fell by 6.57–8.85 dB in 48 vowel entries. All 48 /s/ controls had identical PCM. The table uses linear units. The first two extended windows differed by 9.57 then 10.00 dB. Both singers matched full PCM on resume at frame 41760 and after partial edits. Listening, intelligibility, DAWs and real-time use remain untested.

## es

[Ataques repetidos](steady-entry.md#es)

Además del [final de vocal](rest-release.md#es), se añade aire filtrado por las resonancias de la vocal al reiniciarse el oscilador y el tracto. La voz y el fotograma absoluto determinan el ruido. Dura como máximo 16 ms y un tercio del fonema, incluido el inicio de la canción. Compare dry y wet.

El RMS inicial de 4 ms bajó 6,57–8,85 dB en 48 entradas. Los 48 controles con /s/ conservaron el PCM. La tabla usa unidades lineales. La diferencia inicial de extended pasó de 9,57 a 10,00 dB. Ambos cantantes igualaron el PCM completo al retomar el fotograma 41760 y tras ediciones parciales. Sin evaluar escucha, inteligibilidad, DAW ni tiempo real.

## zh

[重复起音音量](steady-entry.md#zh)

在[休止前渐弱](rest-release.md#zh)基础上，振荡器和声道重置后的元音叠加经元音共振滤波的气声。声部标识和绝对帧决定噪声。作用时间最长16毫秒且不超过音素的三分之一，包含歌曲开头。请比较 dry 和 wet。

48个元音起音条件下前4毫秒 RMS 降低6.57至8.85 dB。48个带 /s/ 的对照条件 PCM 一致。表中使用线性单位。extended 前两个窗口差从9.57增至10.00 dB。两位歌手从第41760帧恢复及局部编辑后均与完整合成 PCM 一致。尚未评估听感、清晰度、实际 DAW 和实时运行。
