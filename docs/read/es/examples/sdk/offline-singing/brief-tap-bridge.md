# Mira · offline-singing/0.2 · --brief-tap-bridge

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-tap-bridge.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-tap-bridge.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-tap-bridge.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-tap-bridge.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-tap-bridge.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Fixture](fast-si.md) · [Test](../../../../../../examples/sdk/offline-singing/check_brief_tap_bridge.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
python -B -X utf8 examples/sdk/offline-singing/check_brief_tap_bridge.py short-si taps
~~~

~~~text
48 kHz     /i/          /ɾ/ approach    contact            /a/
                        243301          243767   244055   245111
                         | gain change ..........| unchanged →
last 8 ms before contact relative to /i/ at −32 to −16 ms before /ɾ/
lower track                --tap-bridge      + --brief-tap-bridge
extended                       +4.72 dB              +2.23 dB
compact-unrounded route        +5.46 dB              +2.99 dB
~~~

## ja
「Mira」の下声で、舌が触れる直前に声が急に強くなるのを抑えます。図は直前の母音を基準とした音量差です。主旋律と「sirena」の長い弾き音は同じ波形です。taps/compare.html と taps/focus/compare.html で音量をそろえた全体と抜粋を比較できます。「ɾ」が聞き取れるか、母音のつながりが自然かは未評価です。

## en
Ease a sudden rise before tongue contact in the lower part of “Mira”. The figure shows level relative to the preceding vowel. The lead and the longer tap in “sirena” are unchanged. Compare level-matched pairs in taps/compare.html and taps/focus/compare.html. Tap clarity and naturalness await listening.

## es
Se atenúa el aumento de nivel antes del contacto de la lengua en la voz grave de «Mira». La figura usa la vocal anterior como referencia. Se mantienen la voz principal y la vibrante más larga de «sirena». Compare los pares al mismo nivel en taps/compare.html y taps/focus/compare.html. Falta evaluar la claridad y la naturalidad.

## zh
减弱「Mira」低声部在舌尖接触前的突增。图中音量差以前一个元音为参考。主声部和「sirena」中较长的闪音保持不变。使用 taps/compare.html 和 taps/focus/compare.html 比较等音量的完整片段及摘录。清晰度和自然度尚待听评。

### CLI

- Optional --brief-tap-bridge requires --tap-bridge and its prerequisites. Engine suffix -brieftapbridge/1, briefTapBridge=true. Renegotiate before rendering. Same checkpoint layout and lookahead. No SDK or format changes.
- Measure up to 8 ms within the open approach. Fade in between 4 and 10 ms of available approach, restore the original ramp by 16 ms. At most 3 dB reduction. Return to unity within the first 6 ms of contact.
- Windows x64 CPython 3.12.14. 961 synthetic approach lengths, ten exact checkpoint excerpts, unchanged lead WAV, lower note lowered one semitone. Partial lower render and reused lead matched fresh stems and mix. The alternate route also changes synthesis options. No DAW or real-time test.
