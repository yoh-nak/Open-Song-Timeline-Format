# --score-vibrato-level · +score-vib/4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/hold-slope.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/hold-slope.md) [![Español](../../../../../images/nav/lang-es.svg)](hold-slope.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/hold-slope.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/hold-slope.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_hold_slope.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [15–25 ms](hold-edge.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_hold_slope.py build/slope-demo
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le · 48000 Hz

| 50 ms · ±10 → ±9.99 or ±10.01 cents/s | max Δ RMS (dB) | changed samples before drift |
|---|---:|---:|
| /i/ MIDI 79 | 0.000141 | 0 |
| /ɯ/ MIDI 79 | 0.000167 | 0 |
| /e/ MIDI 84 | 0.000313 | 0 |

`slopes.json` · 10 ms RMS · 5 ms hop · 250–750 ms · 12 comparisons
`slope/10-matched.wav` · `slope/10.01-matched.wav` · lead · RMS 2200

## en

Use a fresh directory and a separate /4 cache. The optional gain detector counts each frame fully up to 10 cents/s, tapering to zero at 30 in a sliding 25 ms window. Pitch points stay intact. All 30 vowel resumes matched. Adding collinear points preserved weights within 1e-9 in 2,002 cases. The two-part edit at frame 129600 matched full synthesis for both stems and mix. The table uses raw PCM before level matching. No listening, DAW or realtime test.

## ja

新規フォルダーを使い、/4 のキャッシュを以前の版と分けます。音量補正では25 msの窓を動かし、音程の変化が毎秒10セント以下ならその時間をすべて保持時間に加えます。そこから毎秒30セントまで徐々に重みをゼロにします。ピッチ点は保持します。母音からの再開30件で波形が一致し、直線上に点を追加した2,002件で重みの差は1e-9未満でした。曲頭から129600フレーム目の編集後、両声部とミックスが全体合成と一致しました。表は音量を揃える前の値です。試聴、DAW、リアルタイム動作は未検証です。

## es

Use un directorio nuevo y una caché separada para /4. En una ventana móvil de 25 ms, cada cuadro cuenta por completo hasta 10 cents/s y su peso baja suavemente a cero a 30. Se conservan los puntos de tono. Coincidieron los 30 reinicios. Al insertar puntos colineales, la diferencia de peso fue inferior a 1e-9 en 2002 casos. Tras editar el cuadro 129600, ambas voces y la mezcla coincidieron con la síntesis completa. La tabla usa PCM sin nivelar. Sin pruebas de escucha, DAW ni tiempo real.

## zh

请使用新目录并单独保存 /4 缓存。在25毫秒滑动窗口内，音高变化速度不超过每秒10音分时计入全部时长，之后权重逐渐下降，至每秒30音分时为零。保留音高点。30次元音恢复结果一致。2002次插入共线点后权重差小于1e-9。在第129600帧编辑后，两声部和混音均与完整合成一致。表中为音量匹配前的原始PCM。未验证听感、DAW或实时处理。
