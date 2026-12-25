# offline-singing/0.2 · parallel_vowels.py --balanced

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/relative-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/relative-s.md) [![Español](../../../../../images/nav/lang-es.svg)](relative-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/relative-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/relative-s.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Process](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Test](../../../../../../examples/sdk/offline-singing/check_relative_s.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_adaptive_vowels.py" gates
python -B -X utf8 "$d/check_relative_s.py" gates/mixed-lengths.ostf comparison
python -B -X utf8 "$d/negotiate.py" --strict --ipa-map comparison/map.json --mix gates/mixed-lengths.ostf result python "$d/parallel_vowels.py" --singer compact --balanced
~~~

~~~text
Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · tail 480
formants-{compact,extended}-parallel-balanced/1
lookahead 7104 frames = 60 ms /s/ + 40 ms vowel + 48 ms filter
/s/ 7.5, 15, 31.25, 60 ms → /a i u/ 60, 250 ms × 2 singers
MIDI     raised     unchanged   max RMS gain (dB)
48       48          0           2.951
59       48          0           2.951
69       42          6           2.951
76       18         30           2.948
comparison/{A,B}-{sibilant,balanced}.wav · RMS 2048 ± 0.1
A = extended lead + compact lower    B = compact lead + extended lower
lead /s/ start    A dBFS              B dBFS
10500             −24.91 → −24.00     −24.91 → −24.00
26520             −26.48 → −26.48     −26.97 → −26.97
~~~

## ja

[短い子音の補正境界](graded-s.md#ja)

[摩擦音の整形](parallel-sibilant.md#ja)後、6〜60ミリ秒の /s/ に40ミリ秒以上の母音が続くとき、母音開始12〜32ミリ秒の実効値より9 dB低い値と−24 dBFSの小さい方を目標にします。実効値128未満のPCM16は除外し、弱い部分だけ最大3 dB持ち上げ、子音両端のゲインを1に戻します。数値は試聴用の設定です。

母音のPCMと再開状態は192条件で一致しました。先読みが48から148ミリ秒に延び、2声の試験では補正時に12000フレーム目から再開しました。両方式の編集計8回が全体合成と一致しました。音源IDに合う置換表を使います。聴感、明瞭度、実機DAW、リアルタイムは未評価です。

## en

[Gain at duration limits](graded-s.md#en)

After [friction shaping](parallel-sibilant.md#en), a 6–60 ms /s/ immediately before a vowel of at least 40 ms targets the lower of −24 dBFS and 9 dB below vowel RMS at 12–32 ms. Skip PCM16 RMS below 128. Boost only low levels by up to 3 dB with unity gain at both edges. These are audition settings.

Vowel PCM and checkpoints matched in 192 cases. Lookahead grows from 48 to 148 ms. Balanced edits resumed at frame 12000 in the duet. All eight edits across both modes matched full PCM. Use the matching engine map. Listening, intelligibility, DAWs and real-time use remain untested.

## es

[Límites de duración](graded-s.md#es)

Tras [filtrar la fricción](parallel-sibilant.md#es), una /s/ de 6–60 ms seguida de una vocal de al menos 40 ms tiene como objetivo el menor valor entre −24 dBFS y 9 dB por debajo del RMS vocálico a 12–32 ms. Se omite RMS PCM16 inferior a 128. Solo se elevan niveles bajos hasta 3 dB con ganancia unitaria en ambos extremos. Son ajustes de prueba.

PCM vocálico y estados coincidieron en 192 casos. La anticipación pasa de 48 a 148 ms. El dúo con ajuste se retomó en el fotograma 12000. Las ocho ediciones de ambos modos coincidieron con el PCM completo. Use el mapa del motor correspondiente. Sin evaluar escucha, inteligibilidad, DAW ni tiempo real.

## zh

[时长边界](graded-s.md#zh)

[摩擦音整形](parallel-sibilant.md#zh)后，若6至60毫秒的 /s/ 紧接至少40毫秒的元音，目标为−24 dBFS 与元音开始后12至32毫秒 RMS 减9 dB 中的较低值。跳过 PCM16 有效值低于128的情况。仅对较弱辅音最多提升3 dB，两端增益为1。这些参数用于试听。

192种条件下元音 PCM 与恢复状态一致。前瞻从48增至148毫秒。双声部补偿模式从第12000帧恢复。两种模式共8次编辑均与完整合成 PCM 一致。请使用匹配引擎的映射表。尚未评估听感、清晰度、实际 DAW 和实时运行。
