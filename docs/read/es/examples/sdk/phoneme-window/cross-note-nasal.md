# --cross-note-nasal · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/cross-note-nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/cross-note-nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](cross-note-nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/cross-note-nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/cross-note-nasal.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_cross_note_nasal.py) · [--cross-note-bend](cross-note-bend.md) · [Score](nasal-legato.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_cross_note_nasal.py build/cross-note-demo
```

Windows x64 · CPython 3.12.14 · extended, compact-wide · 48 kHz s16le · 150 → 100 BPM  
--glottal --nasal-m --nasal-n --nasal-slide --delayed-vowel-balance --delayed-nasal-release ± --cross-note-nasal

```text
extended · MIDI 60 → 64 · glottal phase increments · cents above MIDI 60
frame     9599   9600   9840   10080   10230   10560   10860   11280
note       60 ───────────────────┤64 ───────────────────────────────
IPA        /a/ ───┤/n/ ─────────────────────────────────────────┤/a/
off          0    400    400     400     400     400     400     400
on           0      0     38     130     200     343     400     400
```

| ms from /a/ | PCM n / 44 | max abs (PCM − oscillator) cents |
|---:|---:|---:|
| −10 | 8 | 132.271 |
| −5 | 7 | 76.625 |
| 0 | 41 | 34.278 |
| 5 | 44 | 7.816 |
| 10 | 44 | 0.906 |
| 60 | 44 | 0.626 |

## en

Enable --nasal-slide and the matching --nasal-m or --nasal-n. For adjacent uncurved notes up to seven semitones apart, an IPA vowel can lead into a 24–90 ms nasal of another unit spanning the gate. Pitch moves from the previous note at nasal onset and settles before the last quarter or 10 ms, whichever is shorter. The engine ID changes. All 44 measured transitions were monotonic with maximum single-frame change 400 → 0.476 cents. PCM periodicity was often indeterminate before the vowel. Missing estimates remain null in pitch.json. Both notations matched for 290,520 frames per singer and six restarts reproduced PCM and checkpoints. Compare before-matched.wav and after-matched.wav at RMS 2200. Explicit Japanese /ma na/ only, no listening, DAW or realtime test.

## ja

--nasal-slide と該当する --nasal-m または --nasal-n を指定します。音程カーブがなく7半音以内で隣接するノートで、IPA母音の直後に別の歌詞単位の鼻音が24～90ミリ秒続き、ノート境界をまたぐ場合が対象です。鼻音の先頭で前の音程を引き継ぎ、末尾の4分の1または10ミリ秒の短い方を残して次の音程に到達します。エンジンIDは変わります。全44か所で発振音程が一方向に移動し、1フレームの最大変化は400から0.476セントに下がりました。母音直前のPCMでは周期を推定できない例が多く、pitch.json では null にしています。表記間で各声290,520フレームが一致し、途中再開6件もPCMと保存状態が一致しました。before-matched.wav と after-matched.wav はRMS 2200です。日本語の /ma na/ を明示指定した試験で、試聴、実DAW、実時間は未検証です。

## es

Active --nasal-slide y --nasal-m o --nasal-n según corresponda. Entre notas contiguas sin curva separadas por hasta siete semitonos, una vocal IPA enlaza con una nasal de otra unidad de 24–90 ms que cruza el límite. Se conserva el tono anterior al inicio y se llega al destino dejando el último cuarto o 10 ms, lo que sea menor. Cambia el ID del motor. Los 44 movimientos fueron monótonos y el cambio máximo por cuadro pasó de 400 a 0,476 cents. Muchas estimaciones PCM antes de la vocal son nulas en pitch.json. Ambas notaciones coincidieron en 290 520 cuadros por voz y seis reinicios reprodujeron audio y estados. Compare before-matched.wav y after-matched.wav a RMS 2200. Solo /ma na/ japoneses explícitos. Sin escucha, DAW ni tiempo real.

## zh

启用 --nasal-slide 和相应的 --nasal-m 或 --nasal-n。相邻音符无音高曲线且相距不超过七个半音，IPA 元音紧接另一歌词单元中跨音符边界的 24–90 毫秒鼻音时适用。鼻音起点延续前音的音高，在末尾四分之一或 10 毫秒中较短的一段前到达目标。引擎 ID 改变。44 处振荡音高均单向变化，每帧最大变化从 400 降至 0.476 音分。元音前多处 PCM 无法估计周期，在 pitch.json 中记为 null。两种记法每种声线的 290,520 帧一致，6 次恢复的音频和检查点也一致。对比 before-matched.wav 和 after-matched.wav，RMS 均为 2200。只测试了明确指定的日语 /ma na/。未测听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
