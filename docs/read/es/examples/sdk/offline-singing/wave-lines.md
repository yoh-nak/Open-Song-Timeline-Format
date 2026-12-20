# OSTF 6.0.0 · offline-singing/0.2 · --s-sustain

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wave-lines.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wave-lines.md) [![Español](../../../../../images/nav/lang-es.svg)](wave-lines.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wave-lines.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wave-lines.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[「な」の歌い出し / Initial na / Entrada de na / 起音 na](na-attack.md)

[Example](../../../../../../examples/sdk/offline-singing/check_wave_lines.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Vowel entry](s-onset-level.md) · [Gaps](bilingual-gaps.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wave_lines.py lines-demo
~~~

~~~text
lines.ostf · なみのね、me mece。なみのね、me mece
48 kHz · start 21600 · 213900 + 480 frames · 120 → 100 → 80 BPM
                         /s/      /e/      end       short gaps
1                        80520    83400    108600    10 ms × 2
rest                                       [108600, 120120)
2                       200400   204000    235500    12.5 ms × 2

/e/ RMS (10–40 ms) minus RMS (80–160 ms), dB
                          line 1          line 2
compact lead              1.44 → 0.75     2.06 → 0.86
compact lower             1.52 → 0.76     1.79 → 0.77
extended lead             1.15 → 0.69     1.80 → 0.80
extended lower            1.70 → 0.79     1.70 → 0.76

compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
original 4.466 s | silence 0.50 s | --s-sustain 4.466 s
/e/ 1.29, 3.80 s                    /e/ 6.25, 8.77 s
~~~

<a id="ja"></a>
## 日本語

各行の「ce」の伸ばし始めを聴き比べる。新規フォルダにスコアと全体のRMSを合わせた比較WAVを出力する。表は音量合わせ前の各声部で母音開始10〜40ミリ秒と80〜160ミリ秒のRMSを比較した。2行の間には240ミリ秒の無音がある。

接続例の --s-sustain は --s-onset-level が必要で、先読みを160ミリ秒追加する。/s/ に続きノートの先頭から伸ばすカーブなしの母音が対象。320ミリ秒以下は変更せず、400ミリ秒までに補正を徐々に有効にする。冒頭が安定部より0.6 dBを超えて強い場合、10〜80ミリ秒の範囲で最大2 dB抑える。

子音、母音の最初の10ミリ秒と80ミリ秒以降、全休符のPCMが一致。8か所の途中再開と、edit.ostf で主声の最終音をC4からD4に変えた差分合成も全体合成と一致した。日西混在のこの例のみ。自然さの聴取評価、外部エンジン、リアルタイム動作は未検証。

<a id="en"></a>
## English

Compare the start of the sustained ce in each line. Use a fresh directory for the scores and RMS-matched WAV pairs. The table compares 10–40 and 80–160 ms after vowel onset on each stem before matching. The lines are separated by 240 ms of silence.

The example option requires --s-onset-level and adds 160 ms of lookahead. It covers unbent vowels starting on the note after /s/. Strength rises from zero at 320 ms to full at 400 ms of duration. If the early level exceeds the body by more than 0.6 dB, attenuation is limited to 2 dB between 10 and 80 ms.

Consonants, the first 10 ms, audio from 80 ms onward and all rests matched exactly. Eight resumes and the edit.ostf final lead change from C4 to D4 matched full renders. Only this Japanese–Spanish fixture was tested. Listening quality, external engines and real time are untested.

<a id="es"></a>
## Español

Compara el inicio de la sílaba final ce de cada frase. Usa una carpeta nueva para los archivos y los WAV con RMS igualado. La tabla compara los intervalos de 10–40 y 80–160 ms por voz antes del ajuste global. Entre frases hay 240 ms de silencio.

Esta opción requiere --s-onset-level y añade 160 ms de anticipación. Se aplica a vocales sin curva al inicio de la nota tras /s/. La intensidad pasa de cero a plena entre 320 y 400 ms de duración. Si el inicio supera al cuerpo en más de 0,6 dB, se atenúa hasta 2 dB entre 10 y 80 ms.

Coincidieron las consonantes, los primeros 10 ms, el audio a partir de 80 ms y los silencios. Las ocho reanudaciones y el cambio final de do4 a re4 en edit.ostf coincidieron con la síntesis completa. Solo se midió este ejemplo japonés y español. Faltan escucha, motores externos y tiempo real.

<a id="zh"></a>
## 简体中文

比较两句末尾 ce 的长音起始部分。使用新目录输出文件和整体 RMS 匹配的 WAV。表中比较整体音量匹配前各声部元音开始后 10–40 毫秒和 80–160 毫秒的 RMS。两句间静音 240 毫秒。

此选项需要 --s-onset-level，增加 160 毫秒前瞻。适用于 /s/ 后从音符起点开始且无音高曲线的元音。时长从 320 到 400 毫秒时，校正强度从零逐渐增至最大。起始部分比稳定部分高出 0.6 dB 以上时，仅在 10 至 80 毫秒内最多衰减 2 dB。

辅音、开头 10 毫秒、80 毫秒以后及所有休止的 PCM 均一致。八处恢复和 edit.ostf 中主声部末音从 C4 改为 D4 的增量合成都与完整合成一致。仅测试此日西混合示例，尚未验证听感、外部引擎和实时性能。
