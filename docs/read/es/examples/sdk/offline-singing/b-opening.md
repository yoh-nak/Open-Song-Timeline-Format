# OSTF 6.0.0 · offline-singing/0.2 · --b-opening

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/b-opening.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/b-opening.md) [![Español](../../../../../images/nav/lang-es.svg)](b-opening.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/b-opening.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/b-opening.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_b_opening.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](moon.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_b_opening.py opening-demo
~~~

~~~text
moon.ostf + lead.json · JA/ES · 120 → 100 → 80 BPM · 48 kHz
みかづきうか | b       | ɯ or u             | rest    | Mi
            121920   124800               139080    142080
                      0…22 ms    24…60 ms
extended.wav / compact.wav    −300…+500 ms · A → 500 ms → B
duet.wav                      compact + compact-wide · A → 500 ms → B

RMS [0,10) − RMS [24,60) ms · dB · A → B
/b/ ms         extended /ɯ/    compact /u/   compact-wide /ɯ/
12             0.80 → 0.75     1.24 → 0.75   −0.29 → −0.29
24             0.97 → 0.74     1.30 → 0.79    0.69 → 0.69
40             0.91 → 0.75     1.42 → 0.80    0.69 → 0.68
60             1.43 → 0.81     1.56 → 0.85    0.87 → 0.75
~~~

<a id="ja"></a>
## 日本語

「うかぶ」の「ぶ」で、母音の出だしが強い場合だけBで抑える。/b/ と母音開始22 ms以降の波形は同じ。表は音量合わせ前の各声部を示す。60 msはスコアの発音時刻、ほかは合成器で子音を短くした試験。compact の /u/ は明記した代替発音。聞き取りやすさと自然さは未評価。

<a id="en"></a>
## English

B reduces excess early vowel energy in bu. The table measures stems before RMS matching. Only 60 ms is from the score. Shorter consonants are renderer probes. The compact lead uses an explicit /u/ alternative. No listener ratings.

--b-opening requires --bilabial-b. Only adjacent, uncurved IPA b and vowel events on the same note and lyric unit qualify. Above 0.6 dB excess, attenuation ramps in over 2 ms and ends by 22 ms, capped at 2.25 dB. Vowels up to 80 ms are excluded and the effect reaches full weight at 110 ms. The burst remains intact. The optional +b-opening/1 format adds one checkpoint byte and 2880 lookahead frames. Previous commands and scores require no migration.

<a id="es"></a>
## Español

B suaviza el ataque de la vocal de bu si sobresale. Se conservan la consonante y la señal desde los 22 ms de la vocal. La tabla mide cada voz antes de igualar el volumen. La consonante original dura 60 ms. Las demás duraciones son pruebas del motor. La alternativa /u/ es explícita. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

B 仅在「ぶ」的元音起音过强时减弱起音。辅音和元音开始 22 ms 后的波形不变。表中为匹配音量前各声部的测量值。原始辅音长 60 ms，其他时长为合成器测试。/u/ 是明确指定的备选发音。尚未进行听感评估。
