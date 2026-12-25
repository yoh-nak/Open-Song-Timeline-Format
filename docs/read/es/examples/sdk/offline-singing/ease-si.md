# offline-singing/0.2 · parallel_vowels.py --ease-si

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/ease-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/ease-si.md) [![Español](../../../../../images/nav/lang-es.svg)](ease-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/ease-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/ease-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Host test](../../../../../../examples/sdk/offline-singing/check_ease_si.py) · [Level test](../../../../../../examples/sdk/offline-singing/check_si_levels.py) · [Input](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_ease_si.py" ease-si
python -B -X utf8 "$d/check_si_levels.py" ease-si
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
python parallel_vowels.py --singer compact|extended --ease-si
UTF-8 JSON stdin → capabilities / render → stdout JSON
formants-{compact,extended}-parallel-ease-si/1   easeSI=true
48 kHz mono s16le   latency 0   lookahead 7392   tail 480 frames
              MIDI   /s/ ms   resume    /i/ seek
compact        60      75      60000      108000
extended       53     125      72000      120000
ease-si/{compact,extended}/{joined,eased}.wav   RMS 2048 ± 0.1
0 ms ────── /s/ ─── 300 ms /i/ ──── 420 ms ───────── 800 ms
                       └── gain ─────┘
Maximum adjacent RMS rise (dB)   4 ms           5 ms           8 ms
164 isolated probes              17.63 → 10.74  14.59 → 9.72   7.09 → 5.23
compact WAV                       9.99 →  4.30   8.82 → 4.48   4.61 → 3.36
extended WAV                     16.86 →  8.70  10.37 → 6.64   1.57 → 1.52
~~~

## ja

[低音の発音と周期](cycle-si.md#ja)

[従来モード](join-si.md#ja)に比べ、/s/ の直後に /i/ が急に強くなるとき、冒頭を少し持ち上げて最初の山を最大6 dB抑えます。56 ms以下の母音は変更しません。既定動作は維持します。外部プロセスでの音程編集と母音先頭からの再開は両例で全合成と一致。WAVの音程誤差は28地点で最大0.04セントでした。

別途、MIDI 45〜85の41音×2シンガー×子音長と位置の2組をエンジン単体で確認。母音先頭128 ms内の隣り合う同じ長さの窓で実効値の最大上昇を測りました。MIDI 45・46・48の一部では最大約0.38 dB増えました。言語別の聴感、実機DAW、リアルタイム動作は未検証です。

## en

[Low vowel periods](cycle-si.md#en)

Compared with the [prior mode](join-si.md#en), support the beginning of an abruptly rising /i/ after /s/ and attenuate the first crest by up to 6 dB. Vowels up to 56 ms and defaults are unchanged. Both external pitch edits and vowel seeks matched full renders. Peak pitch error was 0.04 cents at 28 WAV probes.

Separate engine tests covered MIDI 45–85 × two singers × two duration/offset pairs. Measure the largest RMS increase between adjacent equal windows within the first 128 ms of the vowel. Some MIDI 45, 46 and 48 cases rose by up to about 0.38 dB more. Listening by language, actual DAWs and real time remain untested.

## es

[Períodos graves](cycle-si.md#es)

Respecto al [modo anterior](join-si.md#es), se refuerza el inicio de /i/ tras /s/ si sube bruscamente y se atenúa el primer máximo hasta 6 dB. Sin cambios en vocales de hasta 56 ms ni en los valores predeterminados. En ambos ejemplos externos, las ediciones de tono y el inicio desde la vocal coincidieron con la síntesis completa. Error máximo de 0,04 cents en 28 puntos WAV.

Pruebas aisladas con MIDI 45–85 × dos voces × dos pares de duración y posición. Se midió el mayor aumento RMS entre ventanas iguales consecutivas en los primeros 128 ms de la vocal. Algunos casos MIDI 45, 46 y 48 empeoraron hasta unos 0,38 dB. Sin evaluar escucha por idioma, DAW real ni tiempo real.

## zh

[低音周期](cycle-si.md#zh)

与[原模式](join-si.md#zh)相比，若 /s/ 后的 /i/ 音量骤升，则略微加强开头并将第一个峰值最多衰减6 dB。不改变时长不超过56毫秒的元音和默认行为。两个外部进程示例的音高编辑及从元音开头恢复均与完整合成一致。WAV共28处音高误差最大0.04音分。

另用引擎单独测试MIDI 45至85 × 两种歌手 × 两组时长与位置。测量元音前128毫秒内等长相邻窗口的最大RMS增幅。MIDI 45、46、48部分条件的增幅最多增加约0.38 dB。尚未验证各语言听感、真实DAW和实时运行。
