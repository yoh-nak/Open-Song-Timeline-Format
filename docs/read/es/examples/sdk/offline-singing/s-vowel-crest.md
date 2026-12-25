# Morning Sea · offline-singing/0.2 · --s-vowel-crest

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/s-vowel-crest.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/s-vowel-crest.md) [![Español](../../../../../images/nav/lang-es.svg)](s-vowel-crest.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/s-vowel-crest.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/s-vowel-crest.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/morning_sea.py) · [Fixture](../../../../../../examples/sdk/offline-singing/check_upper_rest_e.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_s_vowel_crest.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_s_vowel_crest.py original comparison
~~~

~~~text
/s/ → vowel       0    3   6         18               40             80 ms
                  | dry |  [ attack ]                  [ reference   ]
gain                    ╲_________╱────────────────────
attack RMS − reference RMS (dB)        Japanese /so/     Spanish /sa/
compact-unrounded                       2.57 → 1.86       2.01 → 1.71
extended                                2.54 → 1.85       2.44 → 1.82
lower (extended)                        1.34 → 1.34       0.61 → 0.61
~~~

## ja
「あおいそら」の「そ」と「esa」の「さ」で、母音の出だしが強すぎるときだけ抑えます。子音と母音の最初の3 msはそのままです。図は母音の安定部分を基準にした音量差です。comparison/compare.html で全体、comparison/focus/compare.html で「esa」周辺の音量をそろえた比較ができます。サ行が聞き取れるか、母音が引っ込まないかを別々に評価してください。聴感は未評価です。

## en
Ease a strong vowel after /s/ in Japanese “sora” and Spanish “esa”. Preserve the consonant and the first 3 ms of voicing. The figure compares attack level to the vowel body. Use comparison/compare.html for full level-matched pairs and comparison/focus/compare.html for “esa”. Judge consonant clarity and vowel strength separately. Listening pending.

## es
Se atenúa el inicio fuerte de la vocal en «sora» y «esa». Se conservan la consonante y los primeros 3 ms de la vocal. El gráfico compara el ataque con el cuerpo de la vocal. En comparison/compare.html se escucha la frase y en comparison/focus/compare.html el fragmento de «esa» al mismo nivel. Falta evaluar la claridad de la consonante y la intensidad de la vocal.

## zh
在日语「そら」及西班牙语「esa」中减弱过强的元音起音，保留辅音和元音最初的 3 毫秒。图中为起音与稳定段的电平差。通过 comparison/compare.html 和 comparison/focus/compare.html 比较等音量的完整片段与「esa」局部。辅音清晰度和元音力度尚待听评。

### CLI

- Optional --s-vowel-crest requires --s-onset-level. Engine suffix -svowelcrest/1, sVowelCrest=true, +3840 frames lookahead. Renegotiate after switching. Defaults, SDK and score format unchanged.
- Unnamespaced IPA /a/ or /o/ at note start after /s/ with an active breath transition. Duration weight rises from 100 to 140 ms. Reference weight rises from −24 to −16 dBFS. Soft knee 1.4–1.8 dB, ratio 4:1, maximum cut 2 dB, unity by 40 ms.
- Windows x64 CPython 3.12.14 · 121 ordered accent levels, three short gates, eight exact excerpts, maximum observed local pitch change 0.022 cent on the two compact-unrounded vowels. Lower stem unchanged. One-semitone edit matched fresh stems and mix. No DAW or real-time validation.
