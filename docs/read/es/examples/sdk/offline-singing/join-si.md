# offline-singing/0.2 · parallel_vowels.py --join-si

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/join-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/join-si.md) [![Español](../../../../../images/nav/lang-es.svg)](join-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/join-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/join-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/parallel_vowels.py) · [Host test](../../../../../../examples/sdk/offline-singing/check_join_si.py) · [Input](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/check_join_si.py" join-si
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27
python parallel_vowels.py --singer compact|extended --join-si
UTF-8 JSON stdin → capabilities / render → stdout JSON
formants-{compact,extended}-parallel-join-si/1   joinSI=true
48 kHz mono s16le   latency 0   lookahead 7392   tail 480 frames
              MIDI   /s/ ms   resume    /i/ seek    1 ms RMS (s16)
compact        60      75      60000      108000      254 → 844
extended       76     125      72000      120000      221 → 854
join-si/{compact,extended}/{soft,joined}.wav   RMS 2048 ± 0.1
0 ms ────── /s/ ─── 297 ms ── 300 ms /i/ ── 304 ms ─────── 800 ms
                     └─────── friction ───────┘
~~~

## ja

[母音の立ち上がり](ease-si.md#ja)

[従来の処理](engine-si.md#ja)に、連続する /s/ と /i/ の境界前3 msから後4 msまで摩擦音を重ねます。既定は変更せず、全モードで標準入力をUTF-8として読みます。表の値は正規化前の主旋律で境界を中心とする1 msの実効値です。音程編集と母音先頭からの別プロセス再開で全合成と一致。10 msの休符、/a/、12 msの /s/ は従来と一致しました。試聴用WAVの28地点で音程誤差は最大0.04セント。言語別の聴感、実機DAW、リアルタイム動作は未検証です。

## en

[Vowel attack](ease-si.md#en)

Add friction from 3 ms before to 4 ms after contiguous /s/ → /i/ over the [previous mode](engine-si.md#en). Defaults remain unchanged. All modes read UTF-8 stdin. RMS covers 1 ms centered on the boundary in the unnormalized lead. Pitch edits and separate processes seeking directly to /i/ matched full renders. A 10 ms rest, /a/ and a 12 ms /s/ matched the previous mode. Maximum pitch error was 0.04 cents across 28 WAV probes. Listening by language, actual DAWs and real time remain untested.

## es

[Ataque vocal](ease-si.md#es)

Se añade fricción desde 3 ms antes hasta 4 ms después del enlace directo /s/ → /i/ sobre el [modo anterior](engine-si.md#es). Se mantienen los valores predeterminados. Todos los modos leen UTF-8 por la entrada estándar. El RMS mide 1 ms centrado en el límite de la voz principal sin normalizar. Los cambios de tono y el inicio en /i/ en procesos separados coincidieron con la síntesis completa. Con pausa de 10 ms, /a/ o /s/ de 12 ms se mantuvo el resultado anterior. Error máximo de 0,04 cents en 28 puntos WAV. Sin evaluar escucha por idioma, DAW real ni tiempo real.

## zh

[元音起音](ease-si.md#zh)

在[原模式](engine-si.md#zh)基础上，对相邻的 /s/ 和 /i/ 从边界前3毫秒到边界后4毫秒叠加摩擦声。保持默认设置，所有模式均以UTF-8读取标准输入。表中RMS取归一化前主旋律边界两侧共1毫秒。音高编辑和独立进程从 /i/ 开头恢复均与完整合成一致。10毫秒休止、/a/ 或12毫秒的 /s/ 与原模式一致。WAV共28处音高误差最大0.04音分。尚未验证各语言听感、真实DAW和实时运行。
