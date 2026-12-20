# Offline singing 0.2 · --glottal --fricative-z

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/fricative-z.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/fricative-z.md) [![Español](../../../../../images/nav/lang-es.svg)](fricative-z.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/fricative-z.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/fricative-z.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_fricative_z.py) · [IPA ɕ](fricative-sh.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「かぜのこえ」の同じスコア wind.ostf で主旋律の実効値をそろえました。silence.wav では未対応の z だけを無音にし、wind.wav では声帯の振動に摩擦音を重ねます。wind/mix.wav は下声部を加えた音源です。

kasa.wav と kaza.wav の2音目では、子音の高域比と349.23 Hzの成分を比較できます。下図は音量調整前の測定値です。時刻付き IPA が必要です。歌詞からの発音推定と自然さの試聴評価は未実施です。

<a id="en"></a>
## English

Compare RMS-matched leads from wind.ostf (かぜのこえ). In silence.wav only the unsupported z is silent. In wind.wav the glottal pulse continues under friction. Hear both parts in wind/mix.wav.

Compare the second consonants in kasa.wav and kaza.wav. The chart shows high-band share and the 349.23 Hz component before matching. Requires timed IPA. Text pronunciation and perceived naturalness remain untested.

<a id="es"></a>
## Español

Compare las voces principales de wind.ostf (かぜのこえ) al mismo nivel RMS. En silence.wav solo se silencia la z no admitida. En wind.wav el pulso glótico continúa durante la fricción. Escuche ambas voces en wind/mix.wav.

Compare la segunda consonante de kasa.wav y kaza.wav. El gráfico muestra la proporción de energía de alta frecuencia y la componente de 349,23 Hz antes del ajuste. Se requiere IPA con tiempos. No se evaluaron la pronunciación automática ni la naturalidad percibida.

<a id="zh"></a>
## 简体中文

对比同一份 wind.ostf（かぜのこえ）生成的主唱，两段音频的 RMS 已对齐。silence.wav 仅将不支持的 z 静音，wind.wav 在摩擦期间保持声门振动。wind/mix.wav 包含两个声部。

对比 kasa.wav 与 kaza.wav 的第二个辅音。下图显示调整音量前的高频能量占比和 349.23 Hz 分量。需要带时间的 IPA。尚未验证自动注音或听感自然度。

### 48 kHz · 4–12 kHz / non-DC power (Hann 20 ms) · 349.23 Hz (75 ms)

```text
                            349.23 Hz RMS (PCM16)
s   █████████████████ 86.69%       4.02
z   ███               16.26%    3337.42
```

### PowerShell · wind.ostf / kasa.ostf / kaza.ostf → WAV

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_fricative_z.py $r
```

### かさ / かざ · [check_brief_s.py](../../../../../../examples/sdk/offline-singing/check_brief_s.py)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/offline-singing/check_brief_s.py brief-s-demo
~~~

~~~text
48 kHz · 12.5 ms · [77400, 78000) · RMS-matched takes
                             1.175 s                3.4975 s
*-level.wav                  kasa.ostf              kasa.ostf + --brief-s
*-contrast.wav               kasa.ostf + --brief-s  kaza.ostf + --z-balance

                         /s/ RMS dBFS          F0 projection / RMS
                         before → after        /s/ max   /z/ min
extended                 −26.41 → −24.71        0.021     0.197
compact-wide             −26.26 → −24.62        0.012     0.186
compact                  −26.26 → −24.62        0.012     0.186
~~~

日本語 · 例のエンジンで --sibilant に --brief-s を加えると、短い /s/ の立ち上がりと減衰を縮め、摩擦音が続く時間を確保します。6 ms以下は変更せず、12 ms以上では各区間を子音長の18%以内に収めます。表の左は音量合わせ前の「かさ」、右は同じ音高で歌う試験用の抜粋（MIDI 57、65、74、12.5〜125 ms）です。右は指定した基本周波数成分の実効値を子音の実効値で割った値です。聞き分けや自然さは未評価です。

English · Add --brief-s to --sibilant in the example engine to shorten the ramps and leave more time for steady friction. Gates up to 6 ms stay unchanged. From 12 ms each ramp occupies at most 18% of the gate. The left columns measure kasa before matching. The right columns divide the RMS projection at the written fundamental by consonant RMS in constant-pitch excerpts (MIDI 57, 65, 74, 12.5–125 ms). Perceptual distinction and naturalness remain untested.

Español · Añade --brief-s a --sibilant en el motor de ejemplo para acortar el ataque y la caída y mantener la fricción. Hasta 6 ms no se modifica nada. A partir de 12 ms cada rampa ocupa como máximo el 18 % de la consonante. A la izquierda se mide kasa antes de igualar niveles. A la derecha se divide el valor RMS de la proyección en la fundamental escrita por el RMS de la consonante a altura constante (MIDI 57, 65, 74, de 12,5 a 125 ms). Falta evaluar la distinción auditiva y la naturalidad.

简体中文 · 在示例引擎中给 --sibilant 加上 --brief-s，可缩短短音 /s/ 的起音和衰减，留出更多稳定摩擦时间。时长不超过 6 毫秒时保持不变，从 12 毫秒起每段渐变最多占辅音时长的 18%。左侧为匹配电平前的「かさ」，右侧为固定音高片段中指定基频分量的均方根值与辅音均方根值之比（MIDI 57、65、74，12.5 至 125 毫秒）。听辨效果和自然度尚未评估。
