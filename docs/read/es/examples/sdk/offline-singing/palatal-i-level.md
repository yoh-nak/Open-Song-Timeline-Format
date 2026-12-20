# OSTF 6.0.0 · offline-singing/0.2 · --palatal-i-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/palatal-i-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/palatal-i-level.md) [![Español](../../../../../images/nav/lang-es.svg)](palatal-i-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/palatal-i-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/palatal-i-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[き・ち・し / Ki, chi, shi / Ki, chi, shi / き、ち、し](ki-chi-shi.md)

[Example](../../../../../../examples/sdk/offline-singing/check_palatal_i_level.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Blue sky](blue-sky.md) · [Phrase](phrase-v1.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_palatal_i_level.py sky-demo
~~~

~~~text
--palatal-i-level requires --palatal-opening --settle-entry
sky-chi.ostf · ぱたぱたとはねをひろげてあおいそらへ · 120 → 100 → 80 BPM
48 kHz · start 21600 · 211200 frames + 480 tail
/ç/ 100320 → /i/ 103200 → /ɾ/ 107520
lower.wav / duet.wav   RMS matched   off 4.41 s | 0.50 s | on 4.41 s
/i/                                   1.70 s               6.61 s
focus.wav · lower · fixed gain         off     on     off     on
/i/                                   0.15    0.90   1.65    2.40 s
RMS 12–30 ms minus RMS 45–75 ms, dB
compact lead     −0.911 → −0.911
extended lower   +1.882 → +0.639

extended · /çiɾ/ · MIDI
           55     57     60     62     64     67     69     72
off      1.21   1.27   1.88   1.61   1.49  −0.08  −0.36  −0.65
on       0.62   0.62   0.64   0.62   0.62  −0.08  −0.36  −0.65
~~~

<a id="ja"></a>
## 日本語

新規フォルダに出力する focus.wav では、下声の「ひ」を補正なし、ありの順で2回聴ける。試験用スコアで「ひ」を /çi/ と明示した。元の例の /hi/ は変更しない。口蓋音の後の /i/ が75ミリ秒を超え、出だしが持続部より0.6 dB以上強い場合に、開始9〜45ミリ秒だけを最大2.5 dB抑える。8音高の表は下声の一部分を再合成した結果。聴感は未評価。

<a id="en"></a>
## English

In the new folder, focus.wav repeats the lower part twice, off then on. The test score specifies /çi/ for ひ and leaves the original /hi/ example intact. For /i/ longer than 75 ms after a palatal release, an early excess above 0.6 dB triggers up to 2.5 dB of attenuation within 9–45 ms. The eight pitches are short lower-part renders. Listening is pending.

<a id="es"></a>
## Español

En la carpeta nueva, focus.wav repite dos veces la voz grave, primero sin ajuste y luego con él. Se especificó /çi/ para ひ en la prueba y se conservó el ejemplo original con /hi/. En una /i/ de más de 75 ms tras una consonante palatal, si el inicio supera al cuerpo en más de 0,6 dB, se atenúa hasta 2,5 dB entre 9 y 45 ms. Las ocho alturas corresponden a fragmentos de la voz grave. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹中的 focus.wav 将低声部片段按先关后开的顺序重复两次。测试文件明确指定「ひ」为 /çi/，原示例的 /hi/ 保持不变。腭音后时长超过 75 毫秒的 /i/ 若起音比持续段高出 0.6 dB 以上，仅在第 9 至 45 毫秒内衰减，最多 2.5 dB。八个音高的数据来自低声部片段。尚未进行听感评价。
