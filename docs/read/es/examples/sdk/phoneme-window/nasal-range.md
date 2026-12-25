# IPA ⇄ X-SAMPA · /ma na/ · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/nasal-range.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/nasal-range.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-range.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/nasal-range.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/nasal-range.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/check_nasal_range.py) · [100 → 150 BPM](nasal-tempo.md) · [Host](xsampa-host.md) · [Engine](../offline-singing/delayed-nasal.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_nasal_range.py build/nasal-range-demo
```

Windows x64 · CPython 3.12.14 · 48 kHz s16le · 120 BPM · MIDI 60, 67, 69–74  
--glottal --nasal-m --nasal-n --delayed-vowel-balance ± --delayed-nasal-release

```text
frame          0       1800       4200     5400  6000              15000 16800
               ├───────────── /m/ or /n/ ─────────┼────── /a/ ───────┤     │
note es                ├────────────────────────────────────────────┤
note en                           ├─────────────────────────────────┤
note ja                                    ├────────────────────────┤
```

MIDI 74 · /na/ · Δ dB = 20 log₁₀(RMS[−10, 0 ms) / RMS[60, 100 ms))

| singer | off | 12.5 ms | 37.5 ms | 87.5 ms |
|---|---:|---:|---:|---:|
| extended | 3.47 | 2.04 | 1.41 | 1.41 |
| compact-wide | 3.20 | 1.79 | 1.15 | 1.15 |

## en

Set the singer in the host command. Keep phone times fixed and move note onset. The new engine ID includes delayednasal2. It also checks the last 10 ms for sustained peaks, scaling attenuation as the tail rises 7.5–8.75 dB above the nasal body and stays within 1.25–0.25 dB of the earlier peak. Changes stay inside the last 24 ms. Of 96 cases, 66 changed and the maximum excess fell from 3.82 to 2.40 dB. Each singer reproduced 805,080 PCM frames and checkpoints via X-SAMPA and resumed exactly at the last /n/ and /a/. Compare before-matched.wav and after-matched.wav at RMS 2200. The three language tags accompany explicit phones. No language inference, listening, DAW or realtime test.

## ja

ホスト側で声を指定し、音素時刻を固定してノートの開始を変えます。エンジンIDに delayednasal2 を含めました。鼻音の末尾10ミリ秒が前半より7.5～8.75 dB大きく、直前のピークとの差が1.25～0.25 dBに縮まるほど補正を強めます。変化は末尾24ミリ秒以内です。96例中66例が変化し、最大の突出は3.82 dBから2.40 dBに下がりました。両声ともX-SAMPA経由で各805,080フレームと保存状態が一致し、最後の /n/ と /a/ からの再開も一致しました。各声の before-matched.wav と after-matched.wav はRMS 2200です。日英西は明示した音素に付けた言語タグです。読みの自動推定、試聴、実DAW、実時間処理は未検証です。

## es

El anfitrión elige la voz y desplaza el inicio de nota sin mover los fonemas. El ID incluye delayednasal2. La corrección aumenta cuando los últimos 10 ms superan el cuerpo nasal en 7,5–8,75 dB y la distancia al pico previo baja de 1,25 a 0,25 dB. Solo cambian los últimos 24 ms. Cambiaron 66 de 96 casos y el exceso máximo bajó de 3,82 a 2,40 dB. Por voz coincidieron los 805 080 cuadros PCM y los estados al usar X-SAMPA y se reprodujo el final desde /n/ y /a/. Compare before-matched.wav y after-matched.wav a RMS 2200. Los tres idiomas son etiquetas de fonemas explícitos. Sin inferencia de lectura, escucha, DAW ni tiempo real.

## zh

宿主指定声线，固定音素时间并移动音符起点。引擎 ID 包含 delayednasal2。当鼻音末尾 10 毫秒比前段高出 7.5–8.75 dB，且与先前峰值的差距从 1.25 缩至 0.25 dB 时，增强末尾 24 毫秒内的衰减。96 例中 66 例变化，最大突出量从 3.82 降至 2.40 dB。两种声线经 X-SAMPA 转换后各 805,080 帧 PCM 和检查点保持一致，从最后的 /n/ 和 /a/ 恢复也一致。对比 before-matched.wav 和 after-matched.wav，RMS 均为 2200。三种语言仅为显式音素标签。未测试自动推断读音、听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
