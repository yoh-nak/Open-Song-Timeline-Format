# measure_region_vibrato · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/region-vibrato.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/region-vibrato.md) [![Español](../../../../../images/nav/lang-es.svg)](region-vibrato.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/region-vibrato.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/region-vibrato.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/region_pitch.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_region_vibrato.py) · [measure_held_vibrato](held-region.md) · [Pitch](region-pitch.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · alto.demo

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_region_vibrato.py build/vibrato-demo
```

`measure_region_vibrato(region, voice: str, first_frame: int, count: int = 64) -> dict`

`measure_region_vibrato(region, "voice.lead", 228960)` · [204000, 300000) /ɛ/ · vibrato.json

| WAV | Depth | Onset setting | First PCM difference from dry (frame) | rateHz | observedPeakCents |
|---|---:|---:|---:|---:|---:|
| dry.wav | 0% | 160 ms | — | — | below-threshold |
| soft.wav | 50% | 160 ms | 67847 | 5.00 | 11.29 |
| full.wav | 100% | 160 ms | 67800 | 5.00 | 22.54 |
| late.wav | 100% | 320 ms | 75425 | 6.00 | 22.33 |

## en

Use a new directory. On an event_plan=True stem, select 41–64 samples of one sustained vowel at 20 ms intervals from an absolute frame. A sinusoid fits deviations from the score on a 3–8 Hz grid. The peak is one-sided. Incomplete, multiple-event, weak or uncertain fits omit the rate and depth. Invalid requests raise ValueError. A 6 Hz, 20-cent test tone measured 19.52 cents versus 17.48 with the wider refinement. The first raw PCM change is relative to a separate vowel starting at frame 60000. The earlier authored bend and lower stem stayed identical. Matched WAVs contain only the lead. No listening, DAW or realtime tests.

## ja

新しい出力先を指定します。event_plan=True の声部で持続母音を1つ選び、絶対フレームから20ミリ秒間隔で41～64点を測ります。スコアとの音程差に3～8 Hzの正弦波を当てはめます。深さは中心から片側への振幅です。欠測、複数音素、振幅不足、推定困難の場合は速さと深さを返しません。不正な指定は ValueError です。6 Hz、20セントの試験音では測定窓の調整で17.48から19.52セントになりました。最初のPCM差は正規化前に別の母音（開始60000フレーム）で測定しました。先行する手書きカーブの区間と下声部は変化しませんでした。音量を揃えたWAVは主声部のみです。試聴、実DAW、実時間動作は未評価です。

## es

Use un directorio nuevo. En una pista con event_plan=True elija una vocal sostenida y 41–64 muestras cada 20 ms desde un fotograma absoluto. Se ajusta una sinusoide de 3–8 Hz a las diferencias con la partitura. La profundidad es la amplitud desde el centro. Sin frecuencia ni profundidad si faltan datos, hay varios eventos o el ajuste es débil o incierto. Una solicitud inválida produce ValueError. El tono de prueba de 6 Hz y 20 cents pasó de 17,48 a 19,52 cents al ajustar la ventana. La primera diferencia PCM se midió sin normalizar en otra vocal que empieza en 60000. La curva previa y la voz inferior se conservaron. Los WAV nivelados contienen solo la voz principal. Sin pruebas de escucha, DAW ni tiempo real.

## zh

使用新目录。对 event_plan=True 的声部，从绝对帧起每 20 毫秒采样一次，在同一延长元音内取 41–64 点。用 3–8 Hz 正弦波拟合相对目标音高的偏差，深度为单边振幅。数据缺失、多个事件、振幅过小或拟合不可靠时不返回频率和深度。无效请求引发 ValueError。调整测量窗后，6 Hz、20 音分的测试音从 17.48 改为 19.52 音分。原始 PCM 首次变化在另一个从第 60000 帧开始的元音中测得。之前的手绘曲线区间和低声部保持一致。音量匹配的 WAV 仅含主声部。未评估听感、实际 DAW 或实时运行。
