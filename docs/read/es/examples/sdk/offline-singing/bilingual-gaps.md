# OSTF 6.0.0 · offline-singing/0.2 · --brief-gap-release

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/bilingual-gaps.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/bilingual-gaps.md) [![Español](../../../../../images/nav/lang-es.svg)](bilingual-gaps.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/bilingual-gaps.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/bilingual-gaps.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[二行の歌い終わり / Two line endings / Finales de dos frases / 两个乐句的收尾](wave-lines.md)

[Direct vowels / 連続母音 / Vocales consecutivas / 连续元音](../../../../../../examples/sdk/offline-singing/check_direct_vowels.py) · [Example](../../../../../../examples/sdk/offline-singing/check_bilingual_gaps.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Lyrics](wave-release.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_bilingual_gaps.py gap-demo
~~~

~~~text
gaps.ostf · なみのね、me mece · 48 kHz · origin 21600 · 64800 + 480 frames
120 → 100 BPM at frame 48000
                     /e/       silence (10 ms)     next consonant
ね → me             48000      [54240, 54720)      /m/ 54720
me → ce             67200      [73440, 73920)      /s/ 73920

last 10 ms of /e/ · RMS change before matching (dB)
                       before /m/        before /s/
compact lead             +4.95             +5.12
compact lower            +5.20             +3.00
extended lead            +4.23             +4.93
extended lower           +4.50             +2.75

compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
original 1.36 s | silence 0.50 s | --brief-gap-release 1.36 s
gaps 0.68 s, 1.08 s                gaps 2.54 s, 2.94 s
~~~

<a id="ja"></a>
## 日本語

「ね」と2番目の「me」の末尾を聴き比べる。新規フォルダにスコアと全体のRMSを合わせた比較WAVを出力する。表は音量合わせ前の各声部で休符直前の10ミリ秒を測った値。音量の増加は声が長く残ったことを示す。聞き取りやすさと自然さは未評価。

接続例の任意指定で --short-rest、--breath-release、--rest-dynamics が必要。同じ歌詞フレーズ内で、カーブのない母音から次のノートの先行 /m n s/ までの隙間が40ミリ秒未満のときに使う。通常18ミリ秒の減衰を音高の2周期と10ミリ秒の長い方に近づけ、隙間が長くなるほど元の減衰に戻す。末尾5ミリ秒のフェードは保つ。

2.5、10、20ミリ秒の隙間では、休符は無音で後続子音も不変。0、40、80ミリ秒、別フレーズ、ピッチカーブの対照はPCMが一致した。10ミリ秒で声帯振動の位相と16か所の再開を確認。この日西混在例のオフライン測定のみ。外部エンジンとリアルタイムは未検証。

<a id="en"></a>
## English

Compare the ends of ne and the second me. Use a new directory for the score and RMS-matched WAV pairs. The table measures each stem over the last 10 ms before each rest, prior to matching. Higher RMS means more voice remained. Intelligibility and naturalness have not been judged.

The example flag requires --short-rest, --breath-release and --rest-dynamics. It applies within one lyric phrase when an unbent vowel precedes the next note’s anticipatory /m n s/ by a positive gap under 40 ms. The usual 18 ms decay moves toward the longer of two pitch periods and 10 ms, returning to the original decay as the gap grows. The final 5 ms taper remains.

Gaps of 2.5, 10 and 20 ms stayed silent and following consonants matched. PCM stayed identical for 0, 40 and 80 ms, separate phrases and a pitch curve. The 10 ms check covered glottal phase and 16 resumes. Only this Japanese–Spanish offline fixture was measured. External engines and real time remain untested.

<a id="es"></a>
## Español

Compara los finales de ne y del segundo me. Usa una carpeta nueva para el archivo y los WAV con RMS igualado. La tabla mide por voz los 10 ms anteriores al silencio antes del ajuste global. Un RMS mayor indica que la voz se mantuvo más tiempo. No se evaluaron la inteligibilidad ni la naturalidad.

La opción requiere --short-rest, --breath-release y --rest-dynamics. Dentro de una frase, se aplica a una vocal sin curva seguida de una pausa positiva inferior a 40 ms antes de /m n s/ anticipadas. El decaimiento habitual de 18 ms se acerca al mayor de dos períodos y 10 ms. Al crecer la pausa vuelve al original. Se conserva el fundido final de 5 ms.

Las pausas de 2,5, 10 y 20 ms conservaron el silencio y las consonantes siguientes. El PCM coincidió para 0, 40 y 80 ms, frases distintas y una curva de altura. Con 10 ms se verificaron la fase glótica y 16 reanudaciones. Solo se midió este ejemplo bilingüe sin conexión. Faltan motores externos y tiempo real.

<a id="zh"></a>
## 简体中文

比较「ね」和第二个 me 的末尾。使用新目录输出文件和整体 RMS 匹配的 WAV。表中数据为整体音量匹配前各声部休止前 10 毫秒的测量值。RMS 增加表示声音保持得更久。尚未评估清晰度和自然度。

示例选项需要 --short-rest、--breath-release 和 --rest-dynamics。同一歌词短句中，无音高曲线的元音与下一音符的前置 /m n s/ 之间存在短于 40 毫秒的休止时生效。原有 18 毫秒衰减向两个音高周期和 10 毫秒中较长者靠近，休止越长越接近原值。保留最后 5 毫秒的淡出。

2.5、10、20 毫秒的休止保持静音，后续辅音不变。0、40、80 毫秒、跨短句和音高曲线对照的 PCM 一致。10 毫秒条件下验证声门相位和 16 处恢复。仅离线测量本日西混合示例，尚未验证外部引擎和实时性能。

## なみのね、oía · briefgap2

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_direct_vowels.py direct-demo
~~~

~~~text
vowels.ostf · 120 → 100 BPM · 48 kHz · timeline frames
/e/ | 57120 ... 57600 | /o/ | 66720 ... 67200 | /i/ | 76320 ... 76800 | /a/
          10 ms                   10 ms                   10 ms
~~~

| Δ RMS · last 10 ms | /e/ → /o/ | /o/ → /i/ | /i/ → /a/ |
| --- | ---: | ---: | ---: |
| compact lead | +6.19 dB | +6.52 dB | +4.22 dB |
| compact lower | +5.48 dB | +4.79 dB | +2.56 dB |
| extended lead | +5.20 dB | +6.28 dB | +4.53 dB |
| extended lower | +4.80 dB | +4.89 dB | +2.70 dB |

**日本語**　同じフレーズ内の別々の歌詞単位で、前の母音がノート末尾まで続き、次の母音が次のノート頭から始まる場合にも対応。両音にピッチカーブがなく、休符が0より長く40ミリ秒未満なら、減衰を2周期と7ミリ秒の長い方に近づける。休符なし、40、60ミリ秒では変更なし。2.5、10、20ミリ秒で休符の無音を維持。10ミリ秒で位相と16か所の途中再開を確認。各WAVは音量を合わせた変更前→後。表は音量合わせ前の測定で、自然さは未評価。

**English**　The same flag covers distinct units in one phrase when the first vowel ends at note-off and the second starts at note-on. Neither note may have a pitch curve. For positive gaps below 40 ms the decay moves toward the longer of two periods and 7 ms. PCM matched at 0, 40 and 60 ms. Gaps of 2.5, 10 and 20 ms stayed silent. Phase and 16 resumes were checked at 10 ms. WAVs play the RMS-matched original first. The table precedes matching. Listening pending.

**Español**　La opción también cubre unidades distintas de una frase si la primera vocal termina con su nota y la segunda empieza con la siguiente, sin curvas de tono. Para pausas mayores que cero e inferiores a 40 ms, el decaimiento se aproxima al mayor de dos períodos y 7 ms. El PCM coincidió a 0, 40 y 60 ms. Se conservó el silencio a 2,5, 10 y 20 ms. A 10 ms se verificaron la fase y 16 reanudaciones. Los WAV presentan primero el original con niveles igualados. La tabla es previa a la igualación. Falta la escucha.

**简体中文**　同一乐句内不同歌词单元的元音也适用。前一元音与音符同时结束，后一元音与下一音符同时开始，两者均无音高曲线。间隔大于零且小于 40 ms 时，衰减时间向两个周期和 7 ms 中较长者靠近。0、40、60 ms 的 PCM 一致。2.5、10、20 ms 的间隔保持静音。10 ms 时验证了相位和 16 处断点续合成。WAV 已匹配音量，先旧后新。表格为匹配前的测量，尚待试听。
