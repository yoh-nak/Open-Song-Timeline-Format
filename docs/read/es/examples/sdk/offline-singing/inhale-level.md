# OSTF 6.0.0 · offline-singing/0.2 · ensemble(voices, anchors, follow_level=True)

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/inhale-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/inhale-level.md) [![Español](../../../../../images/nav/lang-es.svg)](inhale-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/inhale-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/inhale-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[弱声の響き / Soft voicing / Voz suave / 弱声的音色](soft-voice.md)

[Host](../../../../../../examples/sdk/offline-singing/inhale_preview.py) · [Example](../../../../../../examples/sdk/offline-singing/check_inhale_level.py) · [Trio](chorus-inhale.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_inhale_level.py quiet-demo
~~~

~~~text
chorus.ostf → quiet.wav · 48 kHz · PCM16 mono · [21600,197160)
host gain (score time)     1.90 s → 2.65 s → 3.55 s → 4.05 s
                             0 dB   −18 dB   −18 dB     0 dB
levels.json     vowel mean    fixed inhale   adaptive inhale   dBFS
lead              −34.90         −40.00          −56.90
middle            −35.05         −40.38          −57.43
lower             −35.59         −49.99          −67.58
compare.wav     fixed 3.6575 s | silence 0.50 s | adaptive 3.6575 s
focus.wav       fixed 0.9500 s | silence 0.50 s | adaptive 0.9500 s
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。focus.wav では「き」の直前を同じ倍率で4倍に拡大し、compare.wav では全体のRMSを合わせました。強弱はホストで加えた音量変化です。歌い方そのものの変化は測っていません。

各声部の休符の両側で、連続した音素をたどり最寄りの母音を最大120 msずつ測ります。前後のdB平均より吸気を少なくとも22 dB低く設定し、元の吸気より大きくしません。片側が無音なら吸気も無音です。片側で母音が見つからなければ ValueError になります。既定では無効です。日本語とスペイン語のこの例で、通常音量の吸気と子音区間のPCMを維持しました。聴感、外部エンジン、変換、リアルタイムは未評価です。

<a id="en"></a>
## English

Use a new directory. Listen just before “ki” in focus.wav at a shared 4× gain or compare the RMS-matched phrases in compare.wav. Host gain simulates a quiet passage without changing vocal effort.

The option defaults off. It follows connected events on each side to the nearest vowel and measures up to 120 ms per side. Intake RMS targets at least 22 dB below the mean vowel level in dB and never exceeds the original. A silent side mutes the intake. A missing vowel raises ValueError. Normal-level breaths and consonant PCM stayed intact in this Japanese/Spanish example. Listening quality, external engines, conversion and real-time use remain untested.

<a id="es"></a>
## Español

Usa una carpeta nueva. Escucha antes de «ki» en focus.wav con ganancia común de 4× o compara las frases con RMS igualado en compare.wav. La ganancia del anfitrión simula un pasaje suave sin cambiar el esfuerzo vocal.

La opción está desactivada por defecto. Sigue los eventos contiguos hasta la vocal más cercana a cada lado y mide hasta 120 ms por lado. La inhalación queda al menos 22 dB por debajo de la media en dB y nunca se amplifica. Si un lado está en silencio, se silencia la inhalación. Si falta una vocal, se lanza ValueError. Se conservaron las respiraciones a volumen normal y las consonantes del ejemplo japonés y español. Quedan sin evaluar la naturalidad auditiva, los motores externos, la conversión y el tiempo real.

<a id="zh"></a>
## 简体中文

请指定新目录。用 focus.wav 对比「き」之前的声音，两段均放大四倍。compare.wav 的完整乐句已匹配 RMS。宿主通过音量变化模拟弱声，没有改变发声力度。

此选项默认关闭。沿休止前后的连续音素找到两侧最近的元音，各测量最多 120 毫秒。吸气声比两侧元音的分贝平均值至少低 22 dB，且不会超过原始音量。一侧静音则吸气静音，找不到元音时抛出 ValueError。此日语和西班牙语示例保留了常规音量下的吸气及辅音 PCM。尚未评估自然听感、外部引擎、格式转换和实时运行。
