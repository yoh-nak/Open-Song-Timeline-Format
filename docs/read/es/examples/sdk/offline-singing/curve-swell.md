# OSTF 6.0.0 · offline-singing/0.2 · --curve-swell

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/curve-swell.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/curve-swell.md) [![Español](../../../../../images/nav/lang-es.svg)](curve-swell.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/curve-swell.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/curve-swell.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[曲線後のビブラート / Vibrato after a bend / Vibrato tras la curva / 音高曲线后的颤音](curve-vibrato-entry.md)

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_curve_swell.py) · [Measurements](../../../../../../examples/sdk/offline-singing/check_swell_voice.py) · [Swell](swell-voice.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_curve_swell.py curve-demo
~~~

~~~text
split.ostf / single.ostf · み · 120 → 60 BPM at frame 36000
48 kHz mono PCM16 · start 21000 · 135000 frames + 480 tail
compact.wav / extended.wav · RMS matched
0 s                  2.8225 s     3.3225 s                6.145 s
| fixed softness     | silence    | changing softness     |

frame        30000  36000  48000  60000  84000 108000 132000 144000
MIDI × 100    7750   7800   7850   7900   7850   7800   7900   7950
+100 cent edit · frame     105600 110400 132000
MIDI × 100                   7805   7905   7950

Δ 10 log10(Σ power H5…12 / Σ power H1…4) · 80 ms windows · dB
frame        28000                60000  84000 108000        150000
compact      +0.14                +3.28  +3.95  +4.16         +0.17
extended     +0.13                +2.63  +2.51  +2.68         +0.25
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。「み」の音程が上昇から下降、再び上昇に転じるところを聴き比べてください。前後半とも --phrase-join と --curve-join を有効にし、--curve-swell で音量の山を共有します。後半は --swell-voice で声門の閉じ方も変えます。曲線の継ぎ目で絶対音高が一致しない場合や再発音の指定がある場合、そこで強弱を区切ります。--curve-swell は既定で無効です。

両シンガーとも一本と三本の曲線で主声PCMが一致しました。20 ms窓、5セント刻みで測った8点は指定どおりです。二つの境界からの再開と編集後の差分合成も全合成と一致しました。日本語の一例です。聴感、他言語、外部エンジン、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Listen to “mi” as the pitch rises, falls and rises again. Both halves use --curve-swell with its required --phrase-join and --curve-join to share a level envelope. The second adds --swell-voice for changing closure. Unequal absolute pitches at a join or a reattack break the swell. The option defaults off.

For both singers, one and three curves produced identical lead PCM. Eight 20 ms pitch probes matched the score on a 5-cent grid. Both resumes and the incremental edit matched full renders. This Japanese example leaves listening quality, other languages, external engines, conversion and real-time use untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Escucha cómo sube, baja y vuelve a subir el tono de «mi». Ambas mitades comparten la envolvente de volumen con --curve-swell, que requiere --phrase-join y --curve-join. La segunda añade --swell-voice para variar el cierre glótico. Un salto de altura absoluta o un nuevo ataque separa las envolventes. La opción está desactivada por defecto.

En ambas voces, una y tres curvas produjeron el mismo PCM principal. Las ocho mediciones de 20 ms coincidieron con el tono escrito en una cuadrícula de 5 cents. Ambas reanudaciones y la edición incremental coincidieron con la síntesis completa. En este ejemplo japonés quedan sin evaluar la naturalidad auditiva, otros idiomas, motores externos, conversión y tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。对比「み」的音高上升、下降再上升时的声音。两段都使用 --curve-swell 共享音量包络，此选项默认关闭，依赖 --phrase-join 和 --curve-join。后半段增加 --swell-voice 调节声门闭合。连接处绝对音高不同或指定重新起音时，力度包络分开处理。

两位歌手使用一条和三条曲线合成的主声部 PCM 一致。采用 20 毫秒窗口和 5 音分步长测得的八个音高均与设定一致。两个边界恢复合成和编辑后的增量合成都与完整合成一致。此日语示例尚未评估自然听感、其他语言、外部引擎、格式转换和实时运行。
