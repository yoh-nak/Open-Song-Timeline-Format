# OSTF 6.0.0 · offline-singing/0.2 · --bent-sustain

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/bend-turn.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/bend-turn.md) [![Español](../../../../../images/nav/lang-es.svg)](bend-turn.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/bend-turn.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/bend-turn.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[吸気音の別トラック / Inhale stem / Pista de inhalación / 独立吸气音轨](inhale-preview.md)

[Example](../../../../../../examples/sdk/offline-singing/check_bend_turn.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Final bends](bent-sustain.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_bend_turn.py reprise-demo
~~~

~~~text
reprise.ostf · きみと、pasito a paso、きみと · 48 kHz · 120 → 100 BPM
PCM start 21600 · 175080 frames + 480 tail
                     /o/      turn      return    release end    /kʲ/
frame              120600    127320     134040       145800      157800
lead cents              0       +30          0            0
lower cents             0       −30          0            0
                                              60 ms → | 250 ms rest |
RMS 10–40 ms minus RMS 80–160 ms (dB)
compact lead     1.485 → 0.888
extended lower   1.655 → 0.940
lead.wav / duet.wav · RMS matched · off 3.6575 s | silence 0.5 s | on 3.6575 s
/o/                                  2.0625 s                       6.2200 s
/kʲ/                                 2.8375 s                       6.9950 s
~~~

<a id="ja"></a>
## 日本語

「so」の音程が折り返し、休符後に「きみと」へ戻る。両方の試聴で語尾60ミリ秒に吐息を混ぜ、休符は無音にした。吸気音は生成しない。表の値は音量合わせ前。聴感は未評価。

bentsustain2 は最初の160ミリ秒の上行量と下行量の小さい方が15セントに達するまで補正を徐々に弱める。以前は折り返しで即座に無効になった。速度による補正は毎秒400〜800セントで弱まり、最後の10ミリ秒で始まる区間は速度の影響を小さくする。

<a id="en"></a>
## English

Both takes taper the last 60 ms of so with breath noise before 250 ms of silence. No inhalation is synthesized. Measurements precede RMS matching. Listening is pending. The previous version switched off at the first reversal. The new bentsustain2 mode fades to zero as the smaller of cumulative upward and downward travel reaches 15 cents in the first 160 ms. Speed weighting fades over 400–800 cents/s, with reduced influence for segments starting in the last 10 ms.

<a id="es"></a>
## Español

Ambas tomas añaden aire en los últimos 60 ms de «so» antes de 250 ms de silencio. No se sintetiza una inhalación. La tabla precede al ajuste de RMS. Falta la evaluación auditiva. bentsustain2 reduce gradualmente la corrección hasta cero cuando el menor de los recorridos acumulados ascendente y descendente alcanza 15 cents en 160 ms. Antes se desactivaba al primer giro. La velocidad reduce la corrección entre 400 y 800 cents/s, con menor influencia si el tramo empieza en los últimos 10 ms.

<a id="zh"></a>
## 简体中文

两段音频均在 so 最后 60 毫秒混入呼气声，然后保持 250 毫秒静音。未合成吸气声。数据在匹配音量前测量，听感尚未评价。旧版遇到折返就停止补偿，bentsustain2 根据前 160 毫秒内累计上行和下行幅度中的较小值逐渐减弱补偿，达到 15 音分时归零。速度在每秒 400 至 800 音分之间时逐渐减弱补偿，最后 10 毫秒内开始的区段对速度判断的影响较小。
