# --held-offset-slide · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/held-offset-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/held-offset-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](held-offset-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/held-offset-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/held-offset-slide.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_held_offset_slide.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Node](../../../../../../examples/sdk/phoneme-window/read_held_language.mjs) · [ipa-choice/3](held-language.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_held_offset_slide.py build/held-offset-demo
```

`continuous.py --glottal --legato --held-offset-slide --held-slide-level`
`heldOffsetSlide: true` · [heldoffsetfade/1](short-offset.md) · 3456 frames lookahead · 480 frames tail

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le · 48000 Hz · /a/ · 120 → 60 BPM

| frame | MIDI + cents | Δ cents | max oscillator step (cents/frame) | RMS dip · slide → selected |
|---|---|---:|---:|---:|
| 60000 | 62 → 75 +50 | +1350 | 0.586 | 3.68 → 1.40 dB |
| 108000 | 75 +50 → 62 −25 | −1375 | 0.597 | 3.11 → 1.07 dB |

| PCM · estimated Hz | −72 ms | −54 ms | −36 ms | −18 ms | 0 ms |
|---|---:|---:|---:|---:|---:|
| ↑ | 293.95 | 328.16 | 416.40 | 560.19 | 637.88 |
| ↓ | 639.81 | 574.05 | 429.02 | 332.19 | 290.38 |

RMS 2200 · `base-matched.wav` → `slide-matched.wav` → `selected-matched.wav`

## en

For a continuous vowel in one lyric unit, enable --held-offset-slide with --glottal --legato. At least one note needs a single tuning point at its onset. The other may have one there or no curve. The total interval including fine tuning must be at most 1800 cents. The slide uses up to 72 ms and half the outgoing vowel gate. Rests, delayed points and multi-point curves retain prior behavior. Use a separate engine cache. The optional --held-slide-level reduced the largest drop below the trend connecting the first and last 10 ms RMS windows (1 ms hop). The PCM table shows every second estimate from 10 ms autocorrelation windows at 9 ms intervals. Oscillator steps are internal measurements. Two resumes and both stems and mix matched fresh synthesis. One synthetic phrase only. No listening, DAW or realtime test.

## ja

同じ歌詞単位の母音を続ける場合に --glottal --legato と --held-offset-slide を指定します。少なくとも片方の音符に先頭の補正点が1つ必要です。もう片方は先頭の1点、またはカーブなしで使えます。補正込みで1800セント以内、移行時間は最大72 msかつ直前の母音区間の半分までです。休符、遅れて始まる補正、複数点のカーブは従来通りです。キャッシュは別にします。--held-slide-level を加えると、移行区間の両端を結ぶ音量の傾向線からの最大の落ち込みが減りました。RMSは10 ms窓を1 ms刻みで測定しました。周波数表はPCMの10 ms窓で9 msごとに自己相関から推定した値を1つおきに示します。発振器の変化量は内部計測です。途中再開2件と両声部・ミックスが新規合成と一致しました。合成例1フレーズのみで、試聴・実DAW・リアルタイム動作は未検証です。

## es

Para una vocal continua en la misma unidad use --glottal --legato y --held-offset-slide. Al menos una nota requiere un único punto de afinación al inicio. La otra admite uno al inicio o ninguna curva. El límite es de 1800 cents incluidos los ajustes, hasta 72 ms y la mitad de la vocal saliente. Pausas, puntos tardíos y curvas multipunto conservan el comportamiento anterior. Use otra caché. --held-slide-level redujo la caída máxima respecto a la recta entre los niveles extremos de la transición (RMS de 10 ms cada 1 ms). La tabla muestra estimaciones alternas por autocorrelación del PCM de 10 ms cada 9 ms. El paso del oscilador es interno. Dos reinicios, ambas voces y la mezcla coincidieron con la síntesis completa. Una frase sintética, sin escucha, DAW ni tiempo real.

## zh

同一歌词单元内延长元音时，使用 --glottal --legato 和 --held-offset-slide。至少一个音符仅在起点有一个调音点，另一个可无曲线或仅在起点有一点。含微调的音程不超过1800音分，过渡最长72毫秒且不超过前一元音时长的一半。休止、延迟点和多点曲线沿用原行为。请分开缓存。--held-slide-level 减小了相对过渡两端音量连线的最大下陷，RMS窗口10毫秒，步长1毫秒。表中每隔一次显示PCM自相关估计，窗口10毫秒，步长9毫秒。振荡器步长为内部测量。两次恢复、两声部和混音均与完整合成一致。仅测一个合成乐句，未验证听感、实际DAW或实时处理。
