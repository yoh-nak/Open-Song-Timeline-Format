# offline-singing/0.2 · parallel_vowels.py --rest-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rest-release.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rest-release.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-release.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rest-release.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rest-release.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_rest_release.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_graded_s.py" gates/mixed-lengths.ostf pickup
python -B -X utf8 "$d/check_pitch_dependency.py" pickup/pickup.ostf pitch
python -B -X utf8 "$d/check_rest_release.py" pitch/before.ostf rests
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48000 Hz mono s16le · lookahead 7392 · tail 480
formants-{compact,extended}-parallel-rest-release/1
lead frame     39984             40560           41760
               | fade 12 ms      | rest 25 ms    | next vowel
/s/ policy     --graded-s → --rest-release
rest frames    |last voiced sample| compact / extended
   0           unchanged PCM
  50           145 → 0       746 → 0
 300          3262 → 0      4267 → 0
1200          6671 → 0      2381 → 0
6000          1441 → 0      1777 → 0
25 ms rest · max |x[i] − x[i−1]| for i = 40464…40560
compact 6671 → 79    extended 2381 → 35
rests/{compact,extended}/{dry,base}.wav · RMS 2048 ± 0.1
~~~

## ja

[休符後の歌い出し](phrase-entry.md#ja)

[音程編集の試験](pitch-dependency.md#ja)に休符を加えました。dry と base は同じスコアの減衰前と減衰後です。--rest-release は次の音素まで空白がある母音の末尾を、空白に応じて3〜12ミリ秒、母音長の4分の1以内で減衰させます。連続音や最後の音素には適用しません。

25ミリ秒の休符前で主旋律の音程を編集しても、両歌手で休符後のPCMと再開状態は不変でした。下声を再利用し、差分合成と全体合成のミックスも一致しました。休符後も再計算は行います。聴感、明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Phrase entry](phrase-entry.md#en)

The [pitch edit fixture](pitch-dependency.md#en) now has a rest. Compare dry and base on the same score. --rest-release tapers the end of a vowel before a positive gap by 3–12 ms depending on the gap, capped at one quarter of the vowel. Adjacent events and the final phone are excluded.

Editing the lead before a 25 ms rest left post-rest PCM and checkpoint state unchanged for both singers. The lower voice was reused and partial mixes matched full renders. The engine still recomputes after the rest. Listening, intelligibility, DAWs and real-time use remain untested.

## es

[Inicio de frase](phrase-entry.md#es)

Se añade un silencio a la [prueba de edición](pitch-dependency.md#es). Compare dry y base con la misma fuente. --rest-release atenúa el final de la vocal antes de un hueco durante 3–12 ms según el silencio, con un máximo de un cuarto de la vocal. Se excluyen eventos contiguos y el último fonema.

Al editar la voz principal antes de 25 ms de silencio, el PCM posterior y el estado se conservaron en ambos cantantes. Se reutilizó la voz inferior y las mezclas parciales coincidieron con las completas. Se sigue recalculando tras el silencio. Sin evaluar escucha, inteligibilidad, DAW ni tiempo real.

## zh

[休止后起音](phrase-entry.md#zh)

在[音高编辑测试](pitch-dependency.md#zh)中加入休止。dry 和 base 使用同一输入。--rest-release 根据间隔长度将休止前的元音末尾渐弱3至12毫秒，最长不超过元音时长的四分之一。相连事件和最后一个音素不处理。

编辑25毫秒休止前的主声部后，两位歌手的休止后 PCM 和恢复状态不变。下声部复用，局部合成混音与完整合成一致。休止后仍会重新计算。尚未评估听感、清晰度、实际 DAW 和实时运行。
