# Morning Sea · offline-singing/0.2 · --upper-rest-e

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/upper-rest-e.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/upper-rest-e.md) [![Español](../../../../../images/nav/lang-es.svg)](upper-rest-e.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/upper-rest-e.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/upper-rest-e.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](../../../../../../examples/sdk/offline-singing/morning_sea.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_upper_rest_e.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python -B -X utf8 examples/sdk/offline-singing/check_upper_rest_e.py new-folder
python -B -X utf8 examples/sdk/offline-singing/check_rest_e_gaps.py new-folder
python -B -X utf8 examples/sdk/offline-singing/check_rest_e_curve.py new-folder bent-folder
python -B -X utf8 examples/sdk/offline-singing/check_rest_e_end.py new-folder late-folder
~~~

~~~text
Mira | rest | esa arena · /e/ · 48 kHz mono   [257525, 267456)
       0     12      48  50          90           166.9      206.9 ms
gain   ──────╱───────────[ RMS window ]────────────────╲─────────
lead                     −23.01 → −19.51 dBFS
lower                    −15.06 → −15.06 dBFS
~~~

[Pitch lane comparison](../../../../../../examples/sdk/offline-singing/check_rest_e_curve.py) · [Rest lengths](../../../../../../examples/sdk/offline-singing/check_rest_e_gaps.py)

~~~text
/e/ · lead RMS 50–90 ms · dBFS        support off    -upperreste/3
no curve / flat 0 cent                 −23.01         −19.51
linear +25 cents then return           −22.74         −19.25
~~~

[Vowel-end test](../../../../../../examples/sdk/offline-singing/check_rest_e_end.py)

~~~text
48 kHz       257525                          267456       269939
/e/          |===============================)
pitch cents  0-------------------------------0------------+100
extended     −19.28 → −17.70 dBFS (50–90 ms)
~~~

## ja
母音の終了後に始まる音程変化は補正量に影響しません。主旋律を extended に切り替えた例を late-folder/focus/compare.html で比較できます。音量をそろえた抜粋で「esa」の聞き取りやすさと息を確認してください。

旧版ではピッチカーブを置くだけで補正が消えました。新版では0セントのカーブで元の主旋律と同じWAVになります。25セント上げて戻す例は bent-folder/compare.html で比較できます。聴感は未評価です。

日本語とスペイン語の二声で、休符後の「esa」の /e/ が高音で弱くなる例です。冒頭12 msは息を残し、母音の強さに応じて最大3.5 dB補い、末尾40 msで元に戻します。下声は全サンプル一致しました。compare.html と focus/compare.html で音量を合わせた全体と抜粋を比較し、歌詞の聞き取りやすさ、息の強さ、高音の突出を別々に評価します。聴感評価は未実施です。

## en
Pitch changes starting after the vowel no longer affect its gain. Compare the extended lead in late-folder/focus/compare.html. Listen for breath and intelligibility of “esa” in the matched excerpts.

Previously any pitch lane disabled support. A flat lane now preserves the original lead WAV. Compare a 25-cent rise and return in bent-folder/compare.html. Listening pending.

In this Japanese/Spanish duet the high /e/ in “esa” is weak after a rest. The first 12 ms retain the breath. Support varies with vowel level up to 3.5 dB and recedes over the last 40 ms. The lower stem is identical. Use compare.html and focus/compare.html for level-matched full and excerpt pairs. Judge intelligibility, breath and excessive emphasis separately. Listening pending.

## es
Los cambios de tono posteriores a la vocal ya no afectan a su ganancia. Compare la voz principal extended en late-folder/focus/compare.html y evalúe el aire y la claridad de «esa» al mismo nivel.

Antes cualquier curva anulaba el refuerzo. La curva plana conserva el WAV original de la voz principal. Compare la subida de 25 cents y el retorno en bent-folder/compare.html. Escucha pendiente.

En este dúo japonés y español, la /e/ aguda de «esa» pierde fuerza tras la pausa. Se conservan los primeros 12 ms de aire. El refuerzo de hasta 3,5 dB desaparece en los últimos 40 ms. La voz grave queda idéntica. Compare la frase y el fragmento al mismo nivel en compare.html y focus/compare.html. Falta evaluar la dicción, el aire y el énfasis.

## zh
元音结束后才开始的音高变化不再影响元音增益。在 late-folder/focus/compare.html 中对比切换到 extended 后的等音量片段，听辨「esa」的清晰度和气息。

旧版遇到音高曲线就停止补偿。新版零音分曲线与无曲线的主声部 WAV 完全一致。可在 bent-folder/compare.html 对比升高 25 音分后回落的效果。尚待听评。

在日西双语二重唱中，休止后「esa」的高音 /e/ 较弱。保留开头 12 ms 的气息，按元音强度最多提升 3.5 dB，在最后 40 ms 内恢复。低声部逐样本相同。使用 compare.html 和 focus/compare.html 对比等音量的全曲与片段。歌词清晰度、气息及重音尚待听评。

### CLI

- Optional --upper-rest-e requires --rest-entry. Engine ID suffix -upperreste/3, upperRestE=true, +4320 frames lookahead. Default unchanged. Regenerate cached requests after switching. No SDK or format change.
- Unnamespaced /e/ at note start with a breath onset. MIDI >74, duration >100 ms, smoothly weighted up to MIDI 79 and 150 ms. Voiced RMS measured at 50–90 ms. No boost at or above −16 dBFS. Near silence excluded.
- Windows x64 · CPython 3.12.14 · compact-unrounded / extended · 8 checkpoint excerpts matched PCM. Maximum measured pitch change 0.098 cent at 10/35/60 ms. No DAW, realtime or listening claims.
- MIDI 81 to 80: lead resumed at 186031, replaced [213509,337680). Lower reused. Both edited stems and mix matched full WAV files.

- /3 uses the maximum absolute cents value on audible vowel frames [start, stop). /2 included the whole note, even points after the vowel. A linear ramp crossing the boundary still contributes through stop−1. The gain in dB fades smoothly from full to zero across 35–65 cents (linear) or 5–35 cents (step). No change to authored pitch. /1 ignored all notes with curves. Renegotiate and discard prior synthesis caches.
- Flat linear and step lanes matched the vowel PCM at ten simulated gaps (19–180 ms) per singer. Frame probes are separate from score edits. The raised duet used a linear 25-cent bend, eight exact excerpts and a maximum observed pitch difference of 0.259 cent at the three measurement points. Flattening the lead bend partially regenerated the lead, reused the lower stem and matched fresh WAVs for both stems and mix.

- /3 · 4,488 linear and step windows compared to direct frame evaluation. For the extended lead, five checkpoint excerpts matched. Editing only the final control point produced a partial lead render and reused the lower part. Both WAVs and the mix matched a full render. Maximum measured pitch difference at 10/35/60 ms was 0.023 cent. Listening pending.
