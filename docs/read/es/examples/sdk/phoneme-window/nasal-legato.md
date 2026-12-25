# まな · なま · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/nasal-legato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/nasal-legato.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-legato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/nasal-legato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/nasal-legato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_nasal_legato.py) · [--cross-note-nasal](cross-note-nasal.md) · [100 → 150 BPM](nasal-tempo.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_nasal_legato.py build/nasal-legato-demo
```

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 150 → 125 → 120 → 100 BPM  
--glottal --nasal-m --nasal-n --delayed-vowel-balance ± --delayed-nasal-release

```text
MIDI       60 64 67 | 69 71 72 | 74 72 71 | 67 64 60
IPA        ma na ma | na ma na | ma na ma | na ma na
           na ma na | ma na ma | na ma na | ma na ma

frame      63192       63768      64200       65250            75150     75750
IPA          ├────────────── /m/ ───────────────┤───── /a/ ──────┤── /n/ ───
note      72 ────────────┤74 ──────────────────────────────────────────────┤72
BPM                125 ─────────────┤120
```

Δ dB = 20 log₁₀(RMS[−10, 0 ms) / RMS[60, 100 ms))

| singer | max Δ off | delayednasal3 | delayednasal4 |
|---|---:|---:|---:|
| extended | 3.08 | 2.01 | 1.72 |
| compact-wide | 3.21 | 2.07 | 1.54 |

| ms | n / 24 | max abs Δ cents (off ↔ delayednasal4) |
|---:|---:|---:|
| −10 | 8 | 0.060 |
| −5 | 2 | 7.585 |
| 0 | 24 | 2.953 |
| 5 | 24 | 0.006 |
| 60 | 24 | 0.000 |

## en

Bind each nasal to its incoming note even though it starts 24 ticks before the previous gate closes. Within 35–50 ms phones, a rise of 4.5–6 dB between the two 5 ms windows preceding the final 5 ms accelerates attenuation. Of 48 syllables 24 changed. All vowels remained identical. Pitch estimates straddle the boundary and were sparse on the nasal. IPA and X-SAMPA yielded identical audio and checkpoints for 290,520 frames per voice, with four exact restarts. Compare before-matched.wav and after-matched.wav at RMS 2200. Explicit Japanese readings only. No listening, DAW or realtime test.

## ja

鼻音は前のノートが終わる24ティック前から始まり、次のノートに明示的に割り当てます。35～50ミリ秒の鼻音で、母音の15～10ミリ秒前と10～5ミリ秒前を比べ、4.5～6 dBの上昇に応じて補正を早めます。48音節中24音節が変化し、全母音は一致しました。音程の推定窓は境界をまたぎ、鼻音側の有効な測定は少数です。IPAとX-SAMPAで各声290,520フレームと保存状態が一致し、途中再開4件も一致しました。各声の before-matched.wav と after-matched.wav はRMS 2200です。日本語の読みと音素は明示指定です。試聴、実DAW、実時間は未検証です。

## es

La nasal comienza 24 ticks antes de terminar la nota anterior y se asigna a la siguiente. En nasales de 35–50 ms, una subida de 4,5–6 dB entre las ventanas de −15 a −10 y de −10 a −5 ms acelera la atenuación. Cambiaron 24 de 48 sílabas. Las vocales se conservaron. La estimación de tono cruza la frontera y hubo pocas mediciones válidas en las nasales. IPA y X-SAMPA coincidieron en 290 520 cuadros y estados por voz, con cuatro reinicios exactos. Compare before-matched.wav y after-matched.wav a RMS 2200. Lecturas japonesas explícitas. Sin escucha, DAW ni tiempo real.

## zh

鼻音在前一音符结束前 24 tick 开始，明确绑定到下一音符。对于 35–50 毫秒的鼻音，若 −15 至 −10 和 −10 至 −5 毫秒两个窗口间上升 4.5–6 dB，则加快衰减。48 个音节中 24 个变化，全部元音一致。音高估计窗口跨越边界，鼻音侧有效数据较少。IPA 和 X-SAMPA 每种声线 290,520 帧和检查点均一致，4 次恢复也一致。对比 before-matched.wav 和 after-matched.wav，RMS 均为 2200。仅测试明确指定的日语读音。未测听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
