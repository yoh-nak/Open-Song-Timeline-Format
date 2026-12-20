# OSTF 6.0.0 · offline-singing/0.2 · --me-recovery

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/me-recovery.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/me-recovery.md) [![Español](../../../../../images/nav/lang-es.svg)](me-recovery.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/me-recovery.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/me-recovery.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[「み」と主声の切替 / Mi and lead changes / Mi y cambio de voz / mi 与主唱切换](mi-recovery.md)

[Example](../../../../../../examples/sdk/offline-singing/check_me_recovery.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Pitch](rest-nasal-slide.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_me_recovery.py me-demo
~~~

~~~text
--me-recovery requires --nasal-m --nasal-reentry --mid-front-opening
me.ostf · なみのね、me mece · 48 kHz · PCM start 21600
                /m/      tempo 120 → 80 BPM      /e/      glottal cents
me 1          53600          54800              56600     +38.61 → 0
me 2          65000                             68600     +36.91 → 0
RMS rise (dB) from 10–20 ms to 40–50 ms after /m/ onset
                    me 1             me 2
compact lead       4.91 → 4.08      4.32 → 2.78
compact lower      2.72 → 1.89      3.32 → 1.83
extended lead      5.81 → 4.99      4.34 → 2.80
extended lower     2.91 → 2.08      3.33 → 1.84
compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
RMS matched · off 1.489 s | silence 0.500 s | on 1.489 s
/m/           0.667, 0.904 s                 2.656, 2.893 s
~~~

<a id="ja"></a>
## 日本語

新規フォルダにスコアと比較WAVを出力する。日本語の「ね」からスペイン語の「me」に移るところと、次の「me」を比べる。短い休符後の /m/ が /e/ に開くとき、鼻音の出だしにかける減衰量を従来の45%にする。表は音量合わせ前の各声部で測定した。母音の波形は同一。聴感は未評価。

<a id="en"></a>
## English

The new folder contains the score and comparison WAVs. Compare the first Spanish me after Japanese ne with the next me. When /m/ opens into /e/ after a short rest, the attack attenuation in dB is scaled to 45%. Measurements precede RMS matching. Vowel samples stayed identical. Listening is pending.

<a id="es"></a>
## Español

La carpeta nueva contiene el archivo OSTF y los WAV. Compare el primer «me» tras el «ne» japonés con el siguiente «me». Al pasar de /m/ a /e/ tras una pausa breve, la atenuación inicial en dB se reduce al 45 %. Se midió antes de igualar el RMS. Las muestras de las vocales no cambiaron. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹包含 OSTF 和对比 WAV 文件。比较日语「ね」之后的第一个西班牙语 me 与第二个 me。短休止后从 /m/ 过渡到 /e/ 时，将起音衰减的分贝数调整为原来的 45%。表中数据在 RMS 匹配前测量。元音采样保持一致，尚未进行听感评价。
