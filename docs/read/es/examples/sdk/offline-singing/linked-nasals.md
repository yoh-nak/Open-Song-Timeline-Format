# OSTF 6.0.0 · offline-singing/0.2 · --ni-opening

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/linked-nasals.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/linked-nasals.md) [![Español](../../../../../images/nav/lang-es.svg)](linked-nasals.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/linked-nasals.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/linked-nasals.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[低声部の「に」 / Low ni / Ni grave / 低声部「に」](low-ni.md)

[Example](../../../../../../examples/sdk/offline-singing/check_linked_nasals.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--mi-opening](mi-opening.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_linked_nasals.py linked-demo
~~~

~~~text
linked.ostf · 48 kHz · start 21600 · 55200 + 480 frames
                 120 BPM                  100 BPM
                  み     み     に          み     み     に
lead              E4     G4     C5          A4     G4     E4
lower             E3     G3     C4          A3     G3     E3
vowel frame       24000  32000  40000       48000  57600  67200
/n/ frame                       37600                     64320

max adjacent 5 ms RMS step (dB)    rising ni       falling ni
compact lead                       1.56 → 1.56     2.62 → 2.20
compact lower                      2.20 → 1.82     2.51 → 2.50
extended lead                      1.24 → 1.24     2.00 → 1.72
extended lower                     2.54 → 2.05     2.46 → 2.45
compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
--mi-opening 1.16 s | silence 0.50 s | --mi-opening --ni-opening 1.16 s
~~~

<a id="ja"></a>
## 日本語

「みみに、みみに」を上行と下行で歌う。新規フォルダにスコアと全体のRMSをそろえた比較WAVを出力する。前後とも「み」の設定は同じ。「に」の母音開始35ミリ秒前から15ミリ秒後までを5ミリ秒ずつ区切り、隣り合う区間の最大音量差を測った。下行の低声部では差の縮小は0.02 dB未満だった。

接続例の --ni-opening には --nasal-balance と --nasal-n-support が必要。同じノートの開始位置で /i/ に接続する40ミリ秒超の先行 /n/ を対象に、閉じた区間を16ミリ秒以上残して移行を24ミリ秒から最大28ミリ秒に延ばす。音高が母音の第1フォルマントを超えると延長を減らし、1.5倍以上またはピッチカーブ付きなら元の長さを保つ。37.5ミリ秒の /n/ と25セントのカーブを別々に試し、PCMが不変と確認した。両声部で声帯振動の位相が一致し、計8回の母音からの再開も全体合成と一致した。日本語のこの例のみで、聴感、他言語、リアルタイム動作は未検証。

<a id="en"></a>
## English

Sing mi mi ni twice, ascending then descending. Use a new directory for the score and RMS-matched WAV pairs. Both halves keep --mi-opening. The table measures the largest step between adjacent 5 ms RMS windows from 35 ms before to 15 ms after each ni vowel onset. The falling lower voice improved by less than 0.02 dB.

This example flag requires --nasal-balance and --nasal-n-support. A pre-note /n/ longer than 40 ms meeting /i/ at the same note onset retains at least 16 ms closed. The transition grows from 24 to at most 28 ms. Extension decreases above the first vowel formant and vanishes at 1.5 times that frequency or on bent notes. Separate 37.5 ms nasal and 25-cent curve controls preserved PCM. Glottal phases matched in both voices and all eight vowel resumes matched full synthesis. Only this Japanese fixture was measured. Listening, other languages and real time remain untested.

<a id="es"></a>
## Español

Se canta mi mi ni en ascenso y luego en descenso. Usa una carpeta nueva para el archivo y los WAV con RMS igualado. Ambas mitades mantienen --mi-opening. La tabla muestra el máximo salto de RMS entre ventanas contiguas de 5 ms desde 35 ms antes hasta 15 ms después del inicio de la vocal de ni. En la voz grave descendente la reducción fue inferior a 0,02 dB.

La opción requiere --nasal-balance y --nasal-n-support. Si /n/ dura más de 40 ms y enlaza con /i/ al inicio de la misma nota, mantiene al menos 16 ms de cierre. La transición de 24 ms puede llegar a 28 ms. La extensión disminuye por encima del primer formante y se anula al llegar a 1,5 veces su frecuencia o con curva de altura. Los controles de 37,5 ms y 25 cents conservaron el PCM. Coincidieron las fases glóticas y las ocho reanudaciones. Solo se midió este ejemplo japonés. Faltan escucha, otros idiomas y tiempo real.

<a id="zh"></a>
## 简体中文

先上行再下行唱两次「みみに」。使用新目录输出文件和整体 RMS 匹配的 WAV。两段均开启 --mi-opening。表中测量「に」的元音开始前 35 毫秒至开始后 15 毫秒相邻 5 毫秒窗口的最大 RMS 变化。下行低声部的降幅小于 0.02 dB。

此选项需要 --nasal-balance 和 --nasal-n-support。超过 40 毫秒的前置 /n/ 在同一音符起点接入 /i/ 时，至少保留 16 毫秒闭合，过渡从 24 毫秒最多延至 28 毫秒。音高超过第一共振峰后逐渐缩短延长量，达到其频率的 1.5 倍或存在音高曲线时不延长。37.5 毫秒鼻音和 25 音分曲线的对照 PCM 均不变。两个声部声门相位一致，八处恢复与完整合成一致。仅测量本日语示例，听感、其他语言和实时性能尚未验证。
