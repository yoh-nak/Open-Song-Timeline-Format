# OSTF 6.0.0 · offline-singing/0.2 · --bent-sustain

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_bent_sustain.py) · [Engine](continuous.py) · [Short bends](pasito.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_bent_sustain.py ending-demo
~~~

~~~text
--bent-sustain requires --s-sustain
ending.ostf · きみと、pasito a paso · 48 kHz · 120 → 100 BPM
PCM start 21600 · 124200 frames + 480 tail
final /o/          120600           137400        145800 frames
                        0              350           525 ms
compact lead            0             +100          +100 cents
extended lower          0             −100          −100 cents
RMS 10–40 ms minus RMS 80–160 ms (dB)      PCM pitch error 360–410 ms
compact lead          1.504 → 0.745              −0.048 cent
extended lower        1.663 → 0.766              −0.062 cent

lead.wav / duet.wav · RMS matched · off 2.5975 s | silence 0.5 s | on 2.5975 s
/o/                                  2.0625 s                       5.1600 s
ending.wav · fixed gain · lead       off      on      off      on
/o/                                  0.10     1.00    1.90     2.80 s
~~~

<a id="ja"></a>
## 日本語

新規フォルダにスコアと比較WAVを出力する。ending.wav は主声の語尾を同じゲインで2回聴き比べる。二声版では主声が半音上がり、下声が半音下がる。表の音量は全体のRMSを合わせる前の値。

接続例では /s/ 後の持続母音について、先頭の0セントから最初の160ミリ秒間に折り返さない線形カーブを対象とする。毎秒400セントまで通常の補正量を使い、800セント以上で無効。補正は母音開始10〜80ミリ秒だけに適用する。歌声の自然さは聴感未評価。

<a id="en"></a>
## English

The new folder includes a fixed-gain lead excerpt repeated twice in ending.wav. In the duet the lead rises a semitone while the lower voice falls a semitone. The table precedes RMS matching. For a sustained vowel after /s/, a linear bend must start at zero and keep its direction for the first 160 ms. The correction fades from full at 400 cents/s to zero at 800 cents/s. Only 10–80 ms of the vowel can change. Listening is pending.

<a id="es"></a>
## Español

En ending.wav se repite dos veces la comparación de la voz principal con ganancia fija. En el dúo una voz sube un semitono y la otra baja un semitono. La tabla precede al ajuste de RMS. Para la vocal sostenida tras /s/, la curva lineal debe partir de cero y mantener su dirección durante 160 ms. La corrección disminuye desde 400 cents/s hasta anularse a 800 cents/s. Solo afecta al intervalo de 10 a 80 ms. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

ending.wav 以相同增益重复两次主唱尾音对比。二声部中主唱升高半音，低声部降低半音。表中数据在 RMS 匹配前测量。/s/ 后的持续元音需使用从零开始、前 160 毫秒内不反向的线性音高曲线。速度从每秒 400 音分增加到 800 音分时，补偿逐渐减至零。仅调整元音开始后 10 至 80 毫秒。尚未进行听感评价。
