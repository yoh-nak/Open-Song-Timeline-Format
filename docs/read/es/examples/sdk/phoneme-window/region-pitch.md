# measure_region_pitch · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/region-pitch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/region-pitch.md) [![Español](../../../../../images/nav/lang-es.svg)](region-pitch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/region-pitch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/region-pitch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/region_pitch.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_pitch.py) · [measure_region_vibrato](region-vibrato.md) · [Region](region-events.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · 60 ms · 80–1000 Hz

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_region_pitch.py build/region-pitch-demo
```

`measure_region_pitch(region, voice: str, frames: list[int]) -> list[dict]`

```python
from check_region_events import fixture, render_score_region
from region_pitch import measure_region_pitch

source, saved, opts = fixture()
region, audit = render_score_region(source, start=21000, end=252480,
    event_plan=True, saved_pronunciation=saved, **opts)
rows = measure_region_pitch(region, "voice.lead", [84000, 107999])
assert rows[0]["status"] == "estimated" and rows[1]["status"] == "non-vowel"
```

| WAV | voice.lead | voice.lower | Mean absolute cents | Max absolute cents |
|---|---|---|---:|---:|
| original.wav | alto.demo | extended | 0.055 | 0.236 |
| edited.wav | alto.demo | extended | 0.051 | 0.236 |
| switched.wav | compact-wide | extended | 0.055 | 0.168 |

`pitch.json` · 30000, 48000, 84000, 132000, 180000, 228000 × 2 voices × 3 renders

## en

Use a new directory. Pass one event_plan=True stem by voice ID and 1–64 absolute frames. Each row compares the noteMidi and curve target (targetHz) with a period estimated from PCM independently of the target (measuredHz, signed errorCents). The first normalized difference minimum below 0.15 is refined at full rate. This heuristic can miss harmonics or rapid changes. A 440 Hz target with an 880 Hz test tone returned +1199.996 cents. Non-vowels, absent events, windows crossing a boundary, flat signals and uncertain periods omit measuredHz. Invalid input format or frames raise ValueError. Metrics use raw stems. The three previews contain only the lead at whole-file RMS 2000. No listening, DAW or realtime tests.

## ja

新しい出力先を指定します。event_plan=True の合成結果、声部ID、絶対フレームを1～64件渡します。noteMidi とカーブから得た目標音程 targetHz と、目標を使わずPCMから推定した measuredHz、符号付きの差 errorCents を分けて返します。正規化した差が0.15を下回る最初の極小点を元の標本化周波数で再評価します。倍音や急な変化で誤る場合があります。440 Hzの目標に880 Hzの試験音を入れると +1199.996 セントでした。母音以外、音素なし、境界をまたぐ窓、一定波形、周期不明では measuredHz を返しません。形式や位置が不正なら ValueError です。表は正規化前の両声部の値です。比較用WAVは主声部のみで全区間のRMSを2000に揃えました。試聴、実DAW、実時間動作は未評価です。

## es

Use un directorio nuevo. Pase el resultado de event_plan=True, el ID de voz y de 1 a 64 fotogramas absolutos. Cada fila separa el objetivo de noteMidi y la curva (targetHz), la estimación independiente del PCM (measuredHz) y la diferencia con signo (errorCents). Se refina el primer mínimo de diferencia normalizada inferior a 0,15 a la frecuencia original. Los armónicos o cambios rápidos pueden inducir errores. Una señal de 880 Hz frente a 440 Hz dio +1199,996 cents. Se omite measuredHz sin vocal, al cruzar límites, con señal constante o período incierto. Un formato o posición inválidos producen ValueError. La tabla usa ambas pistas originales. Los WAV contienen solo la voz principal con RMS global 2000. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。传入 event_plan=True 的结果、声部 ID 和 1 至 64 个绝对帧。分别返回由 noteMidi 与曲线计算的目标 targetHz、独立从 PCM 估算的 measuredHz 及带符号的音分差 errorCents。对归一化差值低于 0.15 的首个极小值按原采样率细化。谐波或快速变化可能导致误判。目标为 440 Hz、测试信号为 880 Hz 时测得 +1199.996 音分。非元音、无事件、跨边界、恒定波形或周期不确定时省略 measuredHz。格式或位置无效时引发 ValueError。表中使用两条原始分轨。试听 WAV 仅含主声部，全段 RMS 为 2000。未评估听感、实际 DAW 或实时运行。
