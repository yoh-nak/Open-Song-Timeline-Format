# Morning Sea · offline-singing/0.2 · --upper-rest-e

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Score](morning_sea.py) · [Comparison](check_upper_rest_e.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py new-folder
~~~

~~~text
Mira | rest | esa arena · /e/ · 48 kHz mono   [257525, 267456)
       0     12      48  50          90           166.9      206.9 ms
gain   ──────╱───────────[ RMS window ]────────────────╲─────────
lead                     −23.01 → −19.51 dBFS
lower                    −15.06 → −15.06 dBFS
~~~

## ja
日本語とスペイン語の二声で、休符後の「esa」の /e/ が高音で弱くなる例です。冒頭12 msは息を残し、母音の強さに応じて最大3.5 dB補い、末尾40 msで元に戻します。下声は全サンプル一致しました。compare.html と focus/compare.html で音量を合わせた全体と抜粋を比較し、歌詞の聞き取りやすさ、息の強さ、高音の突出を別々に評価します。聴感評価は未実施です。

## en
In this Japanese/Spanish duet the high /e/ in “esa” is weak after a rest. The first 12 ms retain the breath. Support varies with vowel level up to 3.5 dB and recedes over the last 40 ms. The lower stem is identical. Use compare.html and focus/compare.html for level-matched full and excerpt pairs. Judge intelligibility, breath and excessive emphasis separately. Listening pending.

## es
En este dúo japonés y español, la /e/ aguda de «esa» pierde fuerza tras la pausa. Se conservan los primeros 12 ms de aire. El refuerzo de hasta 3,5 dB desaparece en los últimos 40 ms. La voz grave queda idéntica. Compare la frase y el fragmento al mismo nivel en compare.html y focus/compare.html. Falta evaluar la dicción, el aire y el énfasis.

## zh
在日西双语二重唱中，休止后「esa」的高音 /e/ 较弱。保留开头 12 ms 的气息，按元音强度最多提升 3.5 dB，在最后 40 ms 内恢复。低声部逐样本相同。使用 compare.html 和 focus/compare.html 对比等音量的全曲与片段。歌词清晰度、气息及重音尚待听评。

### CLI

- Optional --upper-rest-e requires --rest-entry. Engine ID suffix -upperreste/1, upperRestE=true, +4320 frames lookahead. Default unchanged. Regenerate cached requests after switching. No SDK or format change.
- Unnamespaced /e/ at note start with a breath onset and no pitch curve. MIDI >74, duration >100 ms, smoothly weighted up to MIDI 79 and 150 ms. Voiced RMS measured at 50–90 ms. No boost at or above −16 dBFS. Near silence excluded.
- Windows x64 · CPython 3.12.14 · compact-unrounded / extended · 8 checkpoint excerpts matched PCM. Maximum measured pitch change 0.098 cent at 10/35/60 ms. No DAW, realtime or listening claims.
- MIDI 81 to 80: lead resumed at 186031, replaced [213509,337680). Lower reused. Both edited stems and mix matched full WAV files.
