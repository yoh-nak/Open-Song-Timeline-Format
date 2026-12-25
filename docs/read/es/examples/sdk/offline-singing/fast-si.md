# Mira esa sirena · offline-singing/0.2 · --s-i-entry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/fast-si.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/fast-si.md) [![Español](../../../../../images/nav/lang-es.svg)](fast-si.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/fast-si.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/fast-si.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Fixture](../../../../../../examples/sdk/offline-singing/check_upper_rest_e.py) · [Score and checks](../../../../../../examples/sdk/offline-singing/check_fast_si.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py original
python -B -X utf8 examples/sdk/offline-singing/check_fast_si.py original sirena
python -B -X utf8 examples/sdk/offline-singing/check_short_si.py sirena short-si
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

[Short /i/ test](../../../../../../examples/sdk/offline-singing/check_short_si.py)

~~~text
48 kHz         276146  +192     +1536       +2304          279870
short /si/     | dry   | gain   | reference | release      | /ɾ/
               0       4        32          48             77.58 ms
~~~

## ja
短い例では「si」の母音を約78 msに縮め、次の「ɾ」を早めました。32〜48 msを基準に、補正を32 msで終えます。short-si/focus/compare.html で「si」と次の「re」の境目を比較できます。

「朝の海」のスペイン語部分を「Mira esa sirena」に替え、短い「sa」から「si」へ続けて歌います。図は音素の開始フレームと母音の音量です。弱い /i/ の立ち上がりだけを補い、直前の /s/ と母音の最初の4 msを保ちます。sirena/compare.html で全体、sirena/focus/compare.html で抜粋を同じ音量で比較できます。2回の /s/ を聞き分けられるか、母音が急に強くならないかは未評価です。

## en
The short example advances the tap and leaves 77.58 ms for /i/. Support ends at 32 ms, before the 32–48 ms reference. Use short-si/focus/compare.html to compare the transition into “re”.

The Spanish passage now sings “Mira esa sirena” with a short /sa/ before /si/. The figure gives absolute starts and vowel levels. Support only a weak /i/ attack, preserving /s/ and the first 4 ms. Compare matched pairs in sirena/compare.html and sirena/focus/compare.html. Separation of the two consonants and perceived vowel balance await listening.

## es
En el ejemplo corto se adelanta la vibrante y quedan 77,58 ms para /i/. El ajuste termina a los 32 ms, antes de la referencia de 32–48 ms. Compare el paso de «si» a «re» en short-si/focus/compare.html.

En «Mira esa sirena», una /sa/ corta precede a /si/. La figura muestra inicios y niveles de la vocal. El ajuste conserva la /s/ y los primeros 4 ms de /i/. Compare las parejas al mismo nivel en sirena/compare.html y sirena/focus/compare.html. Falta evaluar si se distinguen ambas consonantes y si la vocal suena equilibrada.

## zh
短音示例将闪音提前，/i/ 缩至约 78 毫秒。在 32 毫秒结束补偿，以 32–48 毫秒为参考。在 short-si/focus/compare.html 对比「si」到「re」的衔接。

在「Mira esa sirena」中，短促的 /sa/ 紧接 /si/。图中列出起始帧及元音电平。仅补偿偏弱的 /i/ 起音，保留 /s/ 和最初 4 毫秒。通过 sirena/compare.html 和 sirena/focus/compare.html 比较等音量的完整片段与摘录。两个辅音的清晰度和元音平衡尚待听评。

### CLI

- Optional --s-i-entry requires --s-onset-level. Engine suffix -sientry/2, sIEntry=true, +3840 frames lookahead. Renegotiate when switching. No SDK or format changes.
- Unnamespaced IPA /i/ at note start after /s/ with a breath transition. Support fades in over 56–76 ms of vowel duration. /1 used 100–140 ms. Rebuild stored requests for /2. Reduce 70% of the deficit beyond 2 dB, capped at 2.5 dB and available peak headroom. Preserve samples outside [4,44) ms.
- Windows x64 CPython 3.12.14. Ten checkpoint excerpts matched. Maximum local pitch difference 0.054 cent at 10/35/60 ms on the compact-unrounded lead. Moving the second /s/ 12 ticks earlier rendered the full lead. A 25-cent pitch edit used partial rendering. Both reused the lower voice and matched fresh WAVs. No DAW or real-time tests.

- /2 blends the bounded gains from 32–48 and 48–80 ms over vowel durations of 80–100 ms. The envelope end moves from 32 to 44 ms over durations of 100–140 ms. Longer vowels use the original reference and envelope.
- Short gate · 3,724 frames. Lead RMS at 8–20 ms: compact-unrounded −17.13 → −16.43 dBFS, extended −16.56 → −15.78 dBFS. Lower unchanged. Ten exact checkpoint excerpts, partial one-semitone edit with lower reuse and full WAV parity. Across 101 synthetic gates (50–150 ms), adjacent gain differences stayed below 0.2 dB. Listening pending.
