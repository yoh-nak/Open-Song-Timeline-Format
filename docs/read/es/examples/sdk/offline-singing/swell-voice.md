# OSTF 6.0.0 · offline-singing/0.2 · --swell-voice

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/swell-voice.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/swell-voice.md) [![Español](../../../../../images/nav/lang-es.svg)](swell-voice.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/swell-voice.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/swell-voice.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[音程と強弱 / Pitch and effort / Tono e intensidad / 音高与力度](curve-swell.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_swell_voice.py) · [Soft voice](soft-voice.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_swell_voice.py swell-demo
~~~

~~~text
split.ostf / single.ostf · み · MIDI 79 · 120 → 60 BPM
48 kHz PCM16 · start 21000 · 135000 frames + 480 tail
compact.wav / extended.wav · RMS matched
0 s                  2.8225 s     3.3225 s                6.145 s
| fixed softness     | silence    | changing softness     |

                     /m/   /i/          /i/          /i/
split.ostf           21000 24000        60000        108000      156000
single.ostf          21000 24000                                 156000
Δ 10 log10(Σ power H5…12 / Σ power H1…4) · 80 ms windows · dB
frame                          28000    60000  84000 108000 150000
compact                        +0.13    +3.19  +3.69  +3.51  +0.21
extended                       +0.13    +3.47  +2.60  +2.91  +0.22
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。前半と後半で「み」の伸びる部分を聴き比べてください。どちらも同じ強弱で、後半は声量が増すにつれて声門が速く閉じ、語尾で再び柔らかくなります。既定では無効です。--phrase-join と正の --soft-voice が必要です。--curve-swell を使わない場合、明示的なピッチカーブがある音と、長さが1/3秒以下の保持音には追加の変化を付けません。

日本語の一音と三音で主声のPCMが一致しました。各境界での再開と、最後の音を下げたときの差分合成を確認しました。自然さの聴取評価、他言語、外部エンジン、形式変換、リアルタイムは未検証です。

<a id="en"></a>
## English

Choose a new directory. Compare the sustained “i” in each half. Both use the same level envelope. In the second half closure speeds up as the vowel swells and softens again at the end. This option defaults off and needs --phrase-join and positive --soft-voice. Without --curve-swell it skips explicit pitch curves and holds of at most one third of a second.

One and three notes yielded identical Japanese lead PCM. Checks covered both resumes and partial synthesis after lowering the last note. Listening quality, other languages, external engines, conversion and real-time operation remain untested.

<a id="es"></a>
## Español

Elige una carpeta nueva. Compara la «i» sostenida en ambas mitades con la misma envolvente de volumen. En la segunda, el cierre glótico se acelera al crecer la voz y vuelve a suavizarse al final. La opción está desactivada por defecto y requiere --phrase-join y --soft-voice positivo. Sin --curve-swell se excluyen curvas de tono explícitas y sonidos sostenidos de hasta un tercio de segundo.

El PCM de la voz principal japonesa coincidió con una y tres notas. Se comprobaron ambas reanudaciones y la síntesis parcial al bajar la última nota. Quedan sin evaluar la naturalidad auditiva, otros idiomas, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。比较两段持续的「い」，两段使用相同的音量包络。后半段随音量增大加快声门闭合，结尾再次变柔。此选项默认关闭，要求启用 --phrase-join 且 --soft-voice 为正值。未使用 --curve-swell 时，带显式音高曲线或持续时间不超过三分之一秒的长音不增加此变化。

日语主声部使用一个和三个音符合成的 PCM 一致。已验证从两个边界恢复合成及降低末音后的增量合成。尚未评估自然听感、其他语言、外部引擎、格式转换和实时运行。
