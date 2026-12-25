# Mira · offline-singing/0.2 · --full-tap-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/full-tap-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/full-tap-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](full-tap-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/full-tap-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/full-tap-slide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Fixture](fast-si.md) · [Test](../../../../../../examples/sdk/offline-singing/check_full_tap_slide.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
python -B -X utf8 examples/sdk/offline-singing/check_full_tap_slide.py short-si slide
~~~

~~~text
48 kHz         /i/        244723     /ɾ/ 388 frames     245111   /a/
lead           F5         |         +200 cents          |        G5
lower          A4 +25     |         +255 cents          |        C5 −20
maximum oscillator step (cents/frame)     before     after
lead                                      144.41      0.77
lower                                     198.56      0.99
~~~

## ja
「Mira」の短い弾き音で、前の音から次の音までを約8.1 msでつなぎます。図の値は合成器内部の発振周波数から求めました。出力WAVの母音は別に測定しています。slide/compare.html と slide/focus/compare.html で音量を合わせた全体と抜粋を比較できます。「ɾ」の明瞭さと音程移行の自然さは未評価です。

## en
The short tap in “Mira” spans the full transition in 8.1 ms. The diagram measures the excitation oscillator. The following vowel was measured separately in output PCM. Compare matched pairs in slide/compare.html and slide/focus/compare.html. Tap clarity and perceived pitch continuity await listening.

## es
La vibrante de «Mira» enlaza ambas notas en 8,1 ms. El gráfico mide el oscilador. La vocal siguiente se midió aparte en el WAV. Compare las parejas al mismo nivel en slide/compare.html y slide/focus/compare.html. Falta evaluar la claridad de la vibrante y la naturalidad de la transición.

## zh
「Mira」中的短闪音用约 8.1 毫秒连接两个音高。图中测量的是激励振荡器，后续元音则从 WAV 单独测量。在 slide/compare.html 和 slide/focus/compare.html 比较等音量的完整片段和摘录。闪音清晰度和音高过渡的自然度尚待听评。

### CLI

- Optional --full-tap-slide requires --tap-curve and --tap-smooth. Engine suffix -fulltapslide/1, fullTapSlide=true. Renegotiate before synthesis. Same checkpoint layout and lookahead. Default unchanged.
- Contiguous IPA /ɾ/ before a new unit, ending at the shared note boundary. For durations below 12 ms, keep the full departing interval and incoming pitch offset. The earlier ramp attenuated both below 12 ms. Existing one-octave limit and curve eligibility apply. A single frame cannot represent a gradual transition.
- Windows x64 CPython 3.12.14. 2,880 gate/interval pairs checked at the offset function, ten exact PCM excerpts. Autocorrelation 10–34 ms after the tap measured −0.185 and −19.956 cents relative to the respective MIDI notes (targets 0 and −20). Editing the lower arrival to +15 cents reused the lead and partially rendered the lower voice. Stems and mix matched full WAVs. No DAW or real-time verification.
