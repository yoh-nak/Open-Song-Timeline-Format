# Mira esa sirena · offline-singing/0.2 · --s-i-entry

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Fixture](check_upper_rest_e.py) · [Score and checks](check_fast_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
~~~

~~~text
48 kHz       267456     269939         274284      276146
esa sirena   | s        | a            | s         | i
             | 51.7 ms  | 90.5 ms      | 38.8 ms   | dry 4 ms → support → dry at 44 ms
/i/ RMS 8–20 ms (dBFS)     off       on        body (48–80 ms)
compact-unrounded lead     −18.28    −16.69    −13.95
extended lead              −17.32    −15.96    −13.32
extended lower             −13.41    −13.41    −13.01
~~~

## ja
「朝の海」のスペイン語部分を「Mira esa sirena」に替え、短い「sa」から「si」へ続けて歌います。図は音素の開始フレームと母音の音量です。弱い /i/ の立ち上がりだけを補い、直前の /s/ と母音の最初の4 msを保ちます。sirena/compare.html で全体、sirena/focus/compare.html で抜粋を同じ音量で比較できます。2回の /s/ を聞き分けられるか、母音が急に強くならないかは未評価です。

## en
The Spanish passage now sings “Mira esa sirena” with a short /sa/ before /si/. The figure gives absolute starts and vowel levels. Support only a weak /i/ attack, preserving /s/ and the first 4 ms. Compare matched pairs in sirena/compare.html and sirena/focus/compare.html. Separation of the two consonants and perceived vowel balance await listening.

## es
En «Mira esa sirena», una /sa/ corta precede a /si/. La figura muestra inicios y niveles de la vocal. El ajuste conserva la /s/ y los primeros 4 ms de /i/. Compare las parejas al mismo nivel en sirena/compare.html y sirena/focus/compare.html. Falta evaluar si se distinguen ambas consonantes y si la vocal suena equilibrada.

## zh
在「Mira esa sirena」中，短促的 /sa/ 紧接 /si/。图中列出起始帧及元音电平。仅补偿偏弱的 /i/ 起音，保留 /s/ 和最初 4 毫秒。通过 sirena/compare.html 和 sirena/focus/compare.html 比较等音量的完整片段与摘录。两个辅音的清晰度和元音平衡尚待听评。

### CLI

- Optional --s-i-entry requires --s-onset-level. Engine suffix -sientry/1, sIEntry=true, +3840 frames lookahead. Renegotiate when switching. No SDK or format changes.
- Unnamespaced IPA /i/ at note start after /s/ with a breath transition. Support fades in over 100–140 ms of vowel duration. Reduce 70% of the deficit beyond 2 dB, capped at 2.5 dB and available peak headroom. Preserve samples outside [4,44) ms.
- Windows x64 CPython 3.12.14. Ten checkpoint excerpts matched. Maximum local pitch difference 0.054 cent at 10/35/60 ms on the compact-unrounded lead. Moving the second /s/ 12 ticks earlier rendered the full lead. A 25-cent pitch edit used partial rendering. Both reused the lower voice and matched fresh WAVs. No DAW or real-time tests.
