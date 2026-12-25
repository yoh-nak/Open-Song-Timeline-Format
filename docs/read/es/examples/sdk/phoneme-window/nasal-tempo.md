# /ma na/ · 100 → 150 BPM · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/nasal-tempo.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/nasal-tempo.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-tempo.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/nasal-tempo.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/nasal-tempo.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_nasal_tempo.py) · [120 BPM](nasal-range.md) · [150 → 100 BPM](nasal-legato.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_nasal_tempo.py build/nasal-tempo-demo
```

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · extended, compact-wide · MIDI 60, 72, 74  
--glottal --nasal-m --nasal-n --delayed-vowel-balance ± --delayed-nasal-release

```text
50 ms /n/       100 BPM           150 BPM
tick      0         24         48           96                         528
frame     0        720       1440         2400                       11040
          ├─────────── /n/ ─────────────────┤────────── /a/ ─────────────┤
note                ├───────────────────────────────────────────────────┤
```

Δ dB = 20 log₁₀(RMS[−10, 0 ms) / RMS[60, 100 ms))

| /m n/ frames | ms | max Δ off | max Δ delayednasal4 |
|---:|---:|---:|---:|
| 1800 | 37.50 | 2.51 | 1.25 |
| 2400 | 50.00 | 3.06 | 1.46 |
| 2800 | 58.33 | 3.25 | 1.18 |
| 3200 | 66.67 | 3.41 | 1.35 |
| 4000 | 83.33 | 3.62 | 1.61 |

## en

The host changes tempo halfway through each nasal in ticks. The delayednasal3 engine skips the first 8 ms when measuring the nasal body. Attenuation ramps in over durations of 35–50 ms and stays within the final 24 ms. A synthetic guard checks that earlier PCM cannot affect the result. In 60 trials 40 changed. MIDI 60 and all vowels were identical. Direct IPA and X-SAMPA matched for 400,560 frames per voice including a 480-frame tail. Four restarts around the 50 ms /n/ reproduced audio and state. Compare before-matched.wav and after-matched.wav at RMS 2200 for MIDI 74. No listening, DAW or realtime test.

## ja

鼻音のティック長の中点でテンポを変えます。delayednasal3 は鼻音の冒頭8ミリ秒を除いて基準音量を測り、長さ35～50ミリ秒で補正を徐々に強めます。変化は末尾24ミリ秒以内です。直前の音声に左右されないことを人工波形でも確認しました。60例中40例が変化し、MIDI 60と全母音は一致しました。IPA直接入力とX-SAMPA経由は、余韻480フレームを含め各声400,560フレームが一致しました。50ミリ秒の /n/ と直後の /a/ から再開した4件で音声と保存状態が一致しました。各声の before-matched.wav と after-matched.wav はMIDI 74、RMS 2200です。試聴、実DAW、実時間は未検証です。

## es

El tempo cambia a mitad de la nasal en ticks. delayednasal3 excluye los primeros 8 ms de la referencia. La atenuación aumenta para duraciones de 35 a 50 ms y solo afecta a los últimos 24 ms. Una señal sintética confirmó la independencia del audio previo. Cambiaron 40 de 60 casos. MIDI 60 y todas las vocales coincidieron. IPA y X-SAMPA dieron 400 560 cuadros idénticos por voz, incluida la cola de 480. Cuatro reinicios en /n/ de 50 ms y en /a/ reprodujeron audio y estados. Compare before-matched.wav y after-matched.wav a RMS 2200 en MIDI 74. Sin escucha, DAW ni tiempo real.

## zh

按 tick 在鼻音中点改变速度。delayednasal3 测量基准音量时跳过开头 8 毫秒，随时长从 35 至 50 毫秒逐渐增强衰减，仅影响末尾 24 毫秒。人工波形验证结果不受前段音频影响。60 例中 40 例变化，MIDI 60 和全部元音保持一致。IPA 与 X-SAMPA 每种声线均有 400,560 帧一致，含 480 帧尾音。从 50 毫秒的 /n/ 和之后的 /a/ 恢复共 4 次，音频与状态一致。对比 MIDI 74 的 before-matched.wav 和 after-matched.wav，RMS 均为 2200。未测听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
