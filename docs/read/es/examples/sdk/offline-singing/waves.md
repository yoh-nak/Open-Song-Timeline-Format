# OSTF 6.0.0 · offline-singing/0.2 · なみのまに

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/waves.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/waves.md) [![Español](../../../../../images/nav/lang-es.svg)](waves.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/waves.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/waves.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_waves.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Nasal support](nasal-support.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_waves.py waves-demo
~~~

~~~text
waves.ostf    な       み       の       ま       に
lead MIDI     64       69       69       64       62
lower MIDI    52       57       57       52       50
IPA onset     22600    34800    39900    45300    51600
vowel frame   24000    36000    42000    48000    54000
48 kHz        22600 + 67400 + 480 tail
lead.wav      A → 500 ms → B   (equal RMS)
waves.wav     A → 500 ms → B   (equal RMS, duet)

lead /o/ → /m/ → /a/    20 ms RMS, dBFS before matching
ms from /m/     −35       0      20      60
A             −11.13  −19.12  −19.30  −12.30
B             −11.08  −16.50  −17.90  −12.41

fixed MIDI       64     67     69     71     74
B−A (dB, first 20 ms of second /m/)
extended       0.00   2.09   2.53   2.28   0.00
compact-wide   0.00   2.07   2.45   2.30   0.00
~~~

<a id="ja"></a>
## 日本語

「なみのまに」の「の」から「ま」へ下がる箇所を聴き比べる。B は高い /m/ の低域の共鳴を基本周波数に近づける。主旋律で /m/ に入って20 msの音量が2.62 dB上がり、下声の波形は変わらなかった。下の表は全音を同じ高さにした別の試験。聞き取りやすさと自然さは未評価。

<a id="en"></a>
## English

Listen for the descent from no to ma. B moves the lowest /m/ resonance closer to the fundamental. The lead gained 2.62 dB in the first 20 ms of this consonant. Lower PCM was identical. The second table uses separate constant-pitch probes. No listener ratings.

B adds --nasal-register to --nasal-support. The extra shift is zero outside 330–570 Hz and rises smoothly to 30 Hz at 415–480 Hz. Both the preceding transition and /m/ use the instantaneous pitch. The engine ID changes. Checkpoint layout, lookahead and score stay unchanged. Omit the flag for A.

<a id="es"></a>
## Español

Al bajar de no a ma, B acerca la resonancia más grave de /m/ a la frecuencia fundamental. La melodía ganó 2,62 dB en los primeros 20 ms de esa consonante. La voz grave no cambió. La segunda tabla usa pruebas independientes de altura constante. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请对比从「の」降到「ま」的部分。B 让 /m/ 的最低共振峰更接近基频。主旋律中这个辅音的前 20 ms 提高了 2.62 dB，低声部波形完全相同。第二张表为单独的固定音高测试。尚未进行听感评估。
