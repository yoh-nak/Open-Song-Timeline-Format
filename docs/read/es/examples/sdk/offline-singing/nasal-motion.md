# OSTF 6.0.0 · offline-singing/0.2 · /m n/ · --smooth-nasals

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-motion.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-motion.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-motion.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-motion.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-motion.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_motion.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Opening](oral-opening.md) · [Nasals](duet-nasals.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_motion.py motion-demo
python examples/sdk/offline-singing/duet_preview.py motion-demo/compact-new --smooth-nasals
~~~

~~~text
JA + ES · 120 → 100 → 80 BPM · 48 kHz · start 21600 · length 211680
の /no/ · 9 semitones    −35 ms                 note-on           +25 ms
                        | tapered correction   | original vowel  |
largest rise in dB       5 ms RMS                20 ms RMS
extended duet            5.59 → 3.25             2.13 → 1.47
compact duet             6.64 → 4.11             2.12 → 1.44

*-new-motion.wav     oral opening 4.41 s | 0.50 s | + smoothing 4.41 s
~~~

<a id="ja"></a>
## 日本語

「なみのまに」の「の」では、二声が打ち消し合った直後に強め合う。表は鼻音から母音へ移るときの音量を5ミリ秒ずつ窓を移して測った最大上昇幅。両方の比較音源で --oral-opening を使い、後半だけミックスを補正した。全体のRMSをそろえている。鼻音9か所のうち extended で5か所、compact で6か所を補正した。オクターブの「の」と音程編集後の「ma」は元のミックスを維持した。母音のサンプルは変えない。歌詞の聞き取りやすさと自然さは未試聴。

<a id="en"></a>
## English

Use a new demo directory. The optional command reads two verified offline-mix/1 receipts and writes motion.wav. With --nasal-entries and/or --stop-bursts the filename adds -entries and/or -stops in that order. Vowel modes are incompatible. Invalid receipts or clocks raise ValueError. Original stems, score and render state stay unchanged.

For aligned supported IPA m/n anticipations, reserve the last 35 ms and require 25 ms of shared vowel afterward. Compare interference in 4 and 20 ms windows clipped to the nasal, every millisecond. Apply 70% of their dB difference, limited to ±1.6 dB with 5 and 3 ms edge fades. Reject low energy, clipping or a reduction below 0.2 dB in the worst absolute 5 ms step of 5 ms RMS. Check all 1 ms offsets inside the release and reject any larger worst step of 20 ms RMS. Also reject a larger upward step across the vowel boundary for either width, using 5 ms hops and window starts from −35 through +5 ms. motion.json records absolute steps and rises in that order of widths. The table reports rises. Mixed English vocals, other engines, real-time use and listening were not tested.

<a id="es"></a>
## Español

En «の» con nueve semitonos de separación, la tabla muestra el mayor aumento cada 5 ms para dos tamaños de ventana. Se ajustaron cinco de nueve nasales con extended y seis con compact. Se conservó la mezcla de «の» a la octava y de «ma» tras editar el tono. La vocal permanece intacta. Cada WAV presenta primero la mezcla original y después la ajustada, con el mismo nivel RMS. Faltan pruebas de escucha y de tiempo real.

<a id="zh"></a>
## 简体中文

两声部相差九个半音时，表中列出「の」在两种窗口下每隔 5 毫秒测得的最大音量升幅。九处鼻音中，extended 调整了五处，compact 调整了六处。相差八度的「の」和编辑音高后的「ma」保留原混音。元音采样不变。对比音频先播放原混音，再播放调整版，两段均方根电平一致。听感和实时性能尚未验证。
