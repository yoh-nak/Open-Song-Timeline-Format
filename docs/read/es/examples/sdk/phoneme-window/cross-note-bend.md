# --cross-note-bend · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/cross-note-bend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/cross-note-bend.md) [![Español](../../../../../images/nav/lang-es.svg)](cross-note-bend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/cross-note-bend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/cross-note-bend.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_cross_note_bend.py) · [pitch_edit](pitch-edit.md) · [--cross-note-nasal](cross-note-nasal.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_cross_note_bend.py build/cross-bend-demo
```

Windows x64 · CPython 3.12.14 · 48 kHz s16le · extended, compact-wide · 150 → 100 BPM  
--glottal --nasal-m --nasal-n --nasal-slide --nasal-curve --cross-note-nasal ± --cross-note-bend

```text
extended · MIDI 60 → 64 · cents above MIDI 60
frame       9599   9600   9840   10080   10800   11280   12000
note         60 ───────────────────┤64 ────────────────────────
IPA          /a/ ───┤/n/ ──────────────────────────┤/a/ ───────
linear off     0    400    400     432     414   401.2     382
linear on      0      0    216     432     414   401.2     382
```

| 2 × 22 | off | on |
|---|---:|---:|
| max pickup step (cents/frame) | 400 | 1.350 |
| max abs (PCM − oscillator) +10 ms (cents) | 2.675 | 3.018 |
| max abs (PCM − oscillator) +60 ms (cents) | 0.614 | 0.749 |
| max abs (PCM − oscillator) +100 ms (cents) | 0.867 | 0.794 |

## en

Use with --cross-note-nasal and --nasal-curve. For an IPA /m n/ spanning the gate, glide only in the pickup of at least 8 ms. The incoming cents curve must start at the gate. Any preceding curve must start on its note and finish before the nasal. Keep the existing rendering outside these limits or above 700 cents. The engine ID changes. No score or pitch plan edits. Each voice retained 88 authored points and three derived tempo splits. Oscillator pitch matched linear and step controls over 252,264 frames per voice. IPA and X-SAMPA matched over 290,520 frames per voice and eight restarts reproduced PCM and checkpoints. Compare before-matched.wav and after-matched.wav at RMS 2200. No listening, DAW or realtime test.

## ja

--cross-note-nasal と --nasal-curve を併用します。ノート境界をまたぐIPAの /m n/ で、8ミリ秒以上の先行部分だけを使い、次のノートの開始点で指定音程に到達します。次のカーブはノート先頭から始まる必要があります。前のカーブがある場合はそのノート先頭から始まり、鼻音開始前に最後の点がある場合が対象です。条件外や700セント超では従来の処理を維持します。エンジンIDを分け、スコアとピッチ計画は変更しません。各声で手動指定88点とテンポ変更による補間3点を保持し、直線・段階補間の指定と発振音程が各252,264フレームで一致しました。IPAとX-SAMPAは各声290,520フレームが一致し、途中再開8件もPCMと保存状態が一致しました。before-matched.wav と after-matched.wav はRMS 2200です。試聴、実DAW、実時間は未検証です。

## es

Use con --cross-note-nasal y --nasal-curve. En /m n/ IPA que cruza el límite, el deslizamiento ocupa solo la anticipación de al menos 8 ms. La curva entrante empieza al inicio de nota. La anterior, si existe, empieza en su nota y termina antes de la nasal. Fuera de esos límites o por encima de 700 cents se conserva el tratamiento previo. Cambia el ID del motor. Se conservan la partitura y el plan de tono. Por voz se mantuvieron 88 puntos manuales y tres derivados del tempo. El oscilador siguió las curvas lineales y escalonadas en 252 264 cuadros. IPA y X-SAMPA coincidieron en 290 520 cuadros por voz. Ocho reinicios reprodujeron PCM y estados. Compare before-matched.wav y after-matched.wav a RMS 2200. Sin escucha, DAW ni tiempo real.

## zh

与 --cross-note-nasal 和 --nasal-curve 同用。跨音符边界的 IPA /m n/ 只在至少 8 毫秒的先行段滑音。目标曲线须从音符起点开始。前一曲线如存在，须从其音符起点开始且最后一点早于鼻音。条件不符或超过 700 音分时沿用原处理。引擎 ID 改变，保留原谱和音高计划。每种声线保留 88 个手动点和 3 个速度变化插值点，252,264 帧振荡音高与线性及阶梯曲线一致。两种记法每种声线 290,520 帧一致，8 次恢复的 PCM 和检查点一致。对比 before-matched.wav 和 after-matched.wav，RMS 2200。未测听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
