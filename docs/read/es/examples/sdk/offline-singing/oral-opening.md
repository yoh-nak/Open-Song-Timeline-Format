# OSTF 6.0.0 · offline-singing/0.2 · /m n/ → /a o/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/oral-opening.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/oral-opening.md) [![Español](../../../../../images/nav/lang-es.svg)](oral-opening.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/oral-opening.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/oral-opening.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_oral_opening.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](harmony-phase.md) · [Mix](duet-nasals.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_oral_opening.py opening-demo
~~~

~~~text
JA + ES · 120 → 100 → 80 BPM · 48 kHz · start 21600 · length 211680
の /no/            −50 ms          −34 ms        −24 ms             note
default           | nasal ----------------------| opening ---------| /o/
--oral-opening    | nasal --------| opening -----------------------| /o/

largest rise per 5 ms hop (dB)       5 ms RMS          20 ms RMS
extended lead                        4.15 → 2.33       2.14 → 1.61
compact lead                         3.09 → 2.12       1.95 → 1.49
extended duet                        4.38 → 5.59       2.43 → 2.13
compact duet                         5.04 → 6.64       2.42 → 2.12

*-lead.wav / *-duet.wav    default 4.41 s | 0.50 s | option 4.41 s
~~~

<a id="ja"></a>
## 日本語

「なみのまに」の「の」で、舌を離して母音へ移る響きを早めに混ぜる。鼻音を16ミリ秒以上保ち、母音の時刻と声帯の周期は維持した。表は窓を5ミリ秒ずつ移動して測った音量の最大上昇幅。主声は両方の窓で上昇が緩やかになった。二声では20ミリ秒の窓で改善し、5ミリ秒の窓では上昇が大きくなった。スペイン語の「ma」では主声の5ミリ秒窓の上昇が extended で2.23→1.27 dB、compact で1.96→1.07 dBになった。比較用WAVは全体のRMSをそろえた。自然さは未試聴。既定の音は変更していない。

<a id="en"></a>
## English

Use a new directory. The optional renderer flag --oral-opening requires --nasal-balance and its prerequisites. It changes the engine identity and requests at least 34 ms lookahead. For contiguous unnamespaced IPA m/n ending at note onset before a/o on the same note, a nasal longer than 40 ms can open over up to 34 ms while keeping 16 ms closed. The two resonator banks share excitation. When oral power is higher, the target interpolates in dB while the gain calculation retains measured covariance. Timing and checkpoint format stay unchanged.

rises.json records the largest increase between successive RMS windows starting from −35 through +5 ms relative to the vowel, in 5 ms steps. Keys 240 and 960 are window lengths in frames. Each pair lists default and revised results in order な, の, ま, ma, no. The table shows の. Both duet mixes show greater short-window rises despite smaller 20 ms rises. Six resumes, a Spanish ma pitch edit and oscillator positions were checked. Listening, other languages, external engines and real-time use remain untested.

<a id="es"></a>
## Español

La opción abre la resonancia oral hasta 34 ms antes de la vocal y conserva al menos 16 ms de cierre nasal en las notas afectadas. En «の» se midió el mayor aumento de nivel cada 5 ms. Con la voz principal disminuyó en ambas ventanas. En el dúo disminuyó con ventanas de 20 ms y aumentó con las de 5 ms. Los WAV presentan primero el original y luego la opción al mismo nivel RMS. No se ha evaluado la naturalidad mediante escucha ni el funcionamiento en tiempo real.

<a id="zh"></a>
## 简体中文

此选项让口腔共鸣最多提前 34 毫秒逐渐进入，同时保留至少 16 毫秒的鼻音闭合。表中列出「の」每隔 5 毫秒测得的最大音量升幅。主唱在两种窗口下的升幅都减小了。二重唱在 20 毫秒窗口下的升幅减小，在 5 毫秒窗口下反而增大。对比音频先播放默认版本，再播放调整版，两段均方根电平一致。尚未进行自然度听评和实时测试。
