# Offline singing 0.2 · --glottal

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/glottal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/glottal.md) [![Español](../../../../../images/nav/lang-es.svg)](glottal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/glottal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/glottal.md)

[Español](#es)


[歌唱の強弱 / Phrase dynamics / Dinámica vocal / 演唱力度](dynamics.md)

[IPA h · 息から母音へ / Airflow / Aire / 气声](aspirate.md)

[ビブラート / Vibrato / Vibrato / 颤音](vibrato.md)

[鼻音 m / Voiced m / Nasal m / 鼻音 m](nasal.md)

[子音 s と母音の接続 / Sibilant onset / Fricción de la s / 擦音衔接](sibilant.md)

[母音の音程移行 / Legato / Transiciones de tono / 音高衔接](legato.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_glottal.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

「さいせいを」の同じスコアで、従来ののこぎり波と声帯の開閉を模した音源を比較できます。--glottal は声帯がゆっくり開き、速く閉じるときの気流の変化を使い、開いている間に弱い息の成分を加えます。母音ごとの音量差を抑え、休符前や語尾で声を弱めます。隣り合う母音の間では発声を続けます。

before/0.wav と after/0.wav は主旋律、各フォルダーの mix.wav は二声です。主旋律の母音間の実効音量差は12.72 dBから4.58 dBに縮まりました。音量をそろえた聴感比較は未実施です。

<a id="en"></a>
## English

Compare the same five morae with sawtooth and glottal excitation. The optional source models slow opening and faster closure, with weak flow-dependent aspiration. Smoothed gain reduces vowel level differences. Phrase endings taper before rests or the final release. Adjacent vowels continue without restarting the oscillator.

Compare before/0.wav and after/0.wav for the lead, or mix.wav for two voices. Lead vowel RMS spread fell from 12.72 to 4.58 dB. A loudness-matched listening assessment is still needed.

<a id="es"></a>
## Español

Compare las mismas cinco moras con una onda de sierra y con --glottal. La fuente opcional simula una apertura lenta y un cierre más rápido, con un soplo suave ligado al flujo de aire. La ganancia suavizada reduce diferencias de nivel. La voz se atenúa antes de las pausas y al final, sin reiniciar el oscilador entre vocales contiguas.

Compare before/0.wav y after/0.wav para la voz principal, o mix.wav para dos voces. La diferencia de nivel RMS entre vocales bajó de 12,72 a 4,58 dB. Falta una prueba de escucha con sonoridad igualada.

<a id="zh"></a>
## 简体中文

用同一段五拍日语发音比较锯齿波和 --glottal。新声源模拟声带缓慢打开、快速闭合时的气流变化，并随气流加入轻微气声。平滑增益缩小母音间的音量差，在休止前和句末逐渐减弱，相邻母音之间保持振荡器相位连续。

使用 before/0.wav 和 after/0.wav 比较主旋律，使用各目录的 mix.wav 比较双声部。主旋律的母音均方根电平差从 12.72 dB 降至 4.58 dB。尚未进行响度匹配的听感评估。

### PowerShell · Python 3.11+

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
$r = "glottal-demo"
python "$d/check_glottal.py" $r
python "$d/negotiate.py" --strict --mix "$r/song.ostf" "$r/preview" python "$d/continuous.py" --singer extended --soft-s --soft-onset --glottal
```

Use a new directory. The test writes song.ostf and metrics.json. Both comparison renders use the same singer and s transitions. Values below are whole-vowel RMS in signed 16-bit sample units, rounded to integers. The last column measures the final 5 ms before the body ends.

```text
                 sa     i     se     i      o    last 5 ms
before         6935  3143  12515  3455  13598        13340
after          6871  4877   8264  5059   8091         1468
```

### Engine scope

- This optional example engine flag leaves the score, phoneme inventory and offline transport unchanged. Its glottal- engine ID prefix separates cached renders and engine-specific IPA maps. A mapping for the old ID must be reviewed and explicitly bound to the new one.
- A raised-cosine flow derivative drives the three existing resonances. Opening and closure occupy 53% and 13.5% of a cycle. A voice-seeded generator supplies aspiration. A power follower uses 18 ms attack and 65 ms recovery. Terminal vowel excitation tapers over at most 864 frames (18 ms), capped at half the event. The engine declares at least this much lookahead.
- glottal-state-le/1 is opaque to the host. The engine stores phase, gain, noise memory, six filter delays, random state, preceding s duration and smoothed power. Edited lead PCM and checkpoints matched a fresh render. The lower voice was reused.
- A separate three-note held vowel measured 293.67, 359.46 and 433.68 Hz. This source is synthetic. These measurements do not certify naturalness, arbitrary language pronunciation, real-time operation or commercial interoperability.
