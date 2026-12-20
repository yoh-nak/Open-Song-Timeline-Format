# OSTF 6.0.0 · offline-singing/0.2 · --short-air-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/little-star.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/little-star.md) [![Español](../../../../../images/nav/lang-es.svg)](little-star.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/little-star.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/little-star.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[きみと、pasito a paso / Pitch bends / Curvas de tono / 音高曲线](pasito.md)

[Example](../../../../../../examples/sdk/offline-singing/check_little_star.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Ki, chi, shi](ki-chi-shi.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_little_star.py stars-demo
~~~

~~~text
--short-air-level requires --settle-entry or --s-onset-level
stars.ostf · 48 kHz · start 21600 · 124800 frames + 480 tail
                            120 BPM        100 BPM
                             き  み  と   |  ち  い  さ  な  ほ  し
compact lead   MIDI          64  67  69   |  72  69  67  64  62  64
extended lower MIDI          55  59  60   |  64  60  59  55  53  55
linked /i/ · glottal pitch     −48 ms     −24 ms      70800 frames
compact lead                      0        −150       −300 cents
extended lower                    0        −200       −400 cents

RMS 15–40 ms minus RMS 70–105 ms, dB
                         と              さ              ほ
compact lead        0.855 → 0.713   1.820 → 0.788   1.684 → 0.773
extended lower      1.106 → 0.725   1.289 → 0.747   1.709 → 0.767
lead.wav / duet.wav · RMS matched · off 2.61 s | silence 0.50 s | on 2.61 s
vowel start (s)     0.425 → 3.535   1.250 → 4.360   1.850 → 4.960
~~~

<a id="ja"></a>
## 日本語

新規フォルダにスコアと比較WAVを出力する。「と・さ・ほ」の母音がどう立ち上がるかを聴き比べる。「ちい」の /i/ は両声部で音素IDを明示してつないだ。表の音量は全体のRMSを合わせる前の値。接続例では息や摩擦音の後の /a/ と /o/ が対象で、母音開始12〜70ミリ秒の突出を最大2 dB抑える。先読みは105ミリ秒増える。ピッチカーブがある音、減衰や音程移行まで105ミリ秒以下の音、320ミリ秒以上の母音は変更しない。聴感は未評価。

<a id="en"></a>
## English

The new folder contains the score and WAV pairs. Compare the vowel entries in to, sa and ho. Both parts explicitly link the /i/ events in ちい by ID. The table precedes RMS matching. The renderer trims up to 2 dB within 12–70 ms of /a/ and /o/ after air or friction, adding 105 ms of lookahead. It skips pitch curves, vowels with at most 105 ms before release or glide, and vowels at least 320 ms long. Listening is pending.

<a id="es"></a>
## Español

La nueva carpeta contiene el archivo OSTF y los WAV. Compare las vocales de to, sa y ho. Ambas voces enlazan por ID los eventos /i/ de ちい. La tabla precede al ajuste de RMS. Tras aire o fricción se atenúan hasta 2 dB entre 12 y 70 ms de /a/ y /o/, con 105 ms adicionales de anticipación. Se omiten notas con curvas de altura, vocales con hasta 105 ms antes del descenso o deslizamiento y vocales de 320 ms o más. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹包含 OSTF 和对比 WAV。比较「と・さ・ほ」的元音起音。两个声部均通过音素 ID 明确连接「ちい」的两个 /i/。表中数据在 RMS 匹配前测量。气流或摩擦音之后的 /a/ 和 /o/ 在起音后 12 至 70 毫秒内最多衰减 2 dB，额外前瞻 105 毫秒。带音高曲线、衰减或滑音前时长不超过 105 毫秒、元音总长达到 320 毫秒的情况均跳过。尚未进行听感评价。
