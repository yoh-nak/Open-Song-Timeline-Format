# Sirena · offline-singing/0.2 · --wide-tap-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wide-tap-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wide-tap-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](wide-tap-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wide-tap-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wide-tap-slide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short tap](full-tap-slide.md) · [Test](../../../../../../examples/sdk/offline-singing/check_wide_tap_slide.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
python -B -X utf8 examples/sdk/offline-singing/check_wide_tap_slide.py short-si fall
~~~

~~~text
48 kHz    /i/          279870    /ɾ/   282353   /e/
lead      F5 +1 cent    | −1201 cents   |        F4
lower     A4 +25 cents  | −1245 cents   |        A3 −20 cents
maximum oscillator step (cents/frame)    before    after
lead                                     1201.00   0.726
lower                                    1224.99   0.752
~~~

## ja
「sirena」の「si」から「re」へ1オクターブ下降する二声の例です。カーブで音程差が1,200セントを超えても、弾き音の間に次の音へ移ります。図は合成器内の発振周波数の測定です。fall/compare.html と fall/focus/compare.html で音量をそろえた全体と抜粋を比較できます。「ɾ」の明瞭さと下降の自然さは未評価です。

## en
Both parts descend an octave between “si” and “re”. The glide continues across the tap when bends push the interval beyond 1,200 cents. The diagram measures the excitation oscillator. Compare matched pairs in fall/compare.html and fall/focus/compare.html. Tap clarity and naturalness await listening.

## es
Ambas voces bajan una octava entre «si» y «re». La transición continúa durante la vibrante aunque la curva supere los 1200 cents. El gráfico mide el oscilador. Compare las parejas al mismo nivel en fall/compare.html y fall/focus/compare.html. Falta evaluar la claridad y la naturalidad.

## zh
两个声部从「si」到「re」下降一个八度。即使曲线使音程超过 1200 音分，仍通过闪音过渡。图中测量的是激励振荡器。在 fall/compare.html 和 fall/focus/compare.html 比较等音量的完整片段与摘录。闪音清晰度和下降的自然度尚待听评。

### CLI

- Optional --wide-tap-slide requires --full-tap-slide, --tap-curve and --tap-smooth. Engine suffix -widetapslide/1, wideTapSlide=true. Renegotiate after switching. Default, checkpoint layout, SDK and format unchanged.
- Only previously eligible contiguous pre-note IPA taps, now up to 1800 cents including bends for 1–10560 frames. Wider intervals and longer taps above an octave retain the previous no-slide behavior. A one-frame tap cannot produce a gradual glide.
- Windows x64 CPython 3.12.14. 126 interval/duration cases at the offset function, ten exact PCM excerpts. Autocorrelation 10–34 ms into /e/ measured +0.086 and −20.088 cents from MIDI (targets 0 and −20). Editing the lower target to +30 cents reduced the fall to 1195 cents. Partial lower render and reused lead matched fresh stems and mix. No DAW or realtime test.
