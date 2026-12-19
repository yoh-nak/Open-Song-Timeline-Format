# OSTF 6.0.0 · offline-singing/0.2 · --s-onset-level

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[繰り返す「させ」 / Repeated sa–se / Repetición de sa–se / 反复演唱「させ」](repeated-s.md)

[Example](check_s_onset_level.py) · [Engine](continuous.py) · [Score and timing](wave-release.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_onset_level.py onset-demo
~~~

~~~text
wave.ostf · なみのね、me mece · 48 kHz · 120 → 100 BPM
frame       73920         76800  77040  77088  77280
IPA           /s/           |         /e/
measure                     |  5 ms  |    5 ms    |
adjust                      |    6 ms    |
RMS rise (dB)               lead             lower
compact                     7.12 → 4.85      12.69 → 7.99
extended                    6.93 → 4.73      12.04 → 7.46

compact / extended × -lead.wav / -lower.wav / -duet.wav
original 1.36 s | silence 0.50 s | --s-onset-level 1.36 s
/e/      1.15 s                    /e/            3.01 s
~~~

<a id="ja"></a>
## 日本語

新しい出力先で実行し、全体のRMSをそろえた比較WAVで最後の「ce」を聴く。表は音量合わせ前の各声部で、母音の最初の5ミリ秒と次の5ミリ秒のRMS差。/s/ の全サンプル、母音の先頭サンプル、6ミリ秒以降、冒頭10ミリ秒のピーク値が一致した。

接続例の任意指定で --s-release と --soft-onset が必要。先読みを10ミリ秒増やす。/s/ 直後にノートと同時に始まるカーブなしの母音で、立ち上がりが3 dBを超えた場合に限り、最大6 dB持ち上げる。20ミリ秒以下の母音は対象外。補正でピークを超えたり上昇が逆転したりしないようにする。

日西混在例で途中再開と編集後の差分合成が全体合成に一致。別途、合成要求の /s/ の後を /a e i o u/ とMIDI 50、62、69、76に変え、2プロファイルで40条件中39条件の段差が縮小し、1条件は不変だった。聴感、他言語、外部エンジン、リアルタイムは未検証。

<a id="en"></a>
## English

Run in a new directory. Listen to the final ce in the RMS-matched WAV pairs. The table compares the first two 5 ms vowel windows on each stem before matching. The entire /s/, first vowel sample, audio from 6 ms onward and first 10 ms peak stayed identical.

This optional example flag requires --s-release and --soft-onset and adds 10 ms of lookahead. It lifts an unbent vowel starting on a note immediately after /s/ by up to 6 dB when the rise exceeds 3 dB. Vowels of 20 ms or less are skipped. The ramp cannot exceed the initial peak or reverse the rise.

Resumes and partial edits matched full synthesis on the Japanese–Spanish score. Separate engine probes varied the vowel /a e i o u/ and MIDI 50, 62, 69, 76 across two profiles. The rise decreased in 39 of 40 cases and one stayed unchanged. Listening, other languages, external engines and real time are untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Escucha la última sílaba ce en los WAV con RMS igualado. La tabla compara las dos primeras ventanas de 5 ms de la vocal por voz antes del ajuste global. Toda la /s/, la primera muestra de la vocal, el audio a partir de 6 ms y el pico de los primeros 10 ms se conservaron.

Esta opción requiere --s-release y --soft-onset y añade 10 ms de anticipación. Si la subida supera 3 dB, refuerza hasta 6 dB la vocal sin curva que empieza con la nota justo tras /s/. Omite vocales de 20 ms o menos, sin superar el pico inicial ni invertir la subida.

En el ejemplo japonés y español, las reanudaciones y ediciones parciales coincidieron con la síntesis completa. En pruebas del motor con /a e i o u/, MIDI 50, 62, 69 y 76 y dos perfiles, la subida disminuyó en 39 de 40 casos y uno quedó igual. Faltan escucha, otros idiomas, motores externos y tiempo real.

<a id="zh"></a>
## 简体中文

使用新目录，在整体 RMS 匹配的 WAV 中对比最后一个 ce。表格比较整体音量匹配前各声部元音最初两个 5 毫秒窗口的 RMS 差值。整个 /s/、元音首个采样、6 毫秒以后的波形及前 10 毫秒的峰值均不变。

此选项需要 --s-release 和 --soft-onset，增加 10 毫秒前瞻。当紧随 /s/ 的无音高曲线元音与音符同时开始且增幅超过 3 dB 时，最多提升 6 dB。跳过不超过 20 毫秒的元音。调整不会超过原峰值或使上升变为下降。

日西混合示例中，恢复和增量编辑均与完整合成一致。另以 /a e i o u/、MIDI 50、62、69、76 和两种配置测试引擎，40 项中 39 项增幅减小，1 项不变。听感、其他语言、外部引擎和实时性能尚未验证。
