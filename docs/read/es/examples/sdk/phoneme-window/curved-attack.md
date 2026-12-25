# --keep-vowel-attack · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/curved-attack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/curved-attack.md) [![Español](../../../../../images/nav/lang-es.svg)](curved-attack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/curved-attack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/curved-attack.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_curved_attack.py) · [IPA / X-SAMPA](delayed-attack.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--curved-vowel-core](curved-core.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_curved_attack.py build/attack-demo
```

Windows x64 · CPython 3.12.14 · mono s16le · 48 kHz  
`dry.wav` → `core.wav` → `protected.wav` · RMS 1800 · MIDI 69 · 32 ms · 3.15 s  
`attack.json` · /s m n/ × /ai ie eo oɯ ɯa/ × MIDI 60/69/76 × (20 ms −50→+50 cents, 32 ms +50→−50, 48 ms −50→+50)

| IPA | frames | max Δ dB · core | max Δ dB · protected | median distance · dry → protected |
|---|---|---:|---:|---:|
| s | [−1920, 0) | 0.85259 | 0.00018 | 0.1291 → 0.0383 |
| m | [−1920, 0) | 0.54319 | 0.00011 | 0.1398 → 0.0438 |
| n | [−1920, 0) | 0.53611 | 0.00011 | 0.1400 → 0.0438 |

## en

Add this flag to the linked core command to delay the extra tract blend for 6 ms on every eligible vowel, then fade in over at most 4 ms. Without the core flag the command fails. The test enables both nasal flags. Δ measures the absolute change from dry in the magnitude of the RMS contrast across adjacent 6 ms windows. Before file normalization all 135 consonants and following vowels (second notes) matched dry exactly. Six first-vowel attacks differed by one PCM unit after leveling. All 270 resumes matched protected playback. Central harmonics moved closer to the sustained control than dry, though less than with core alone. No listening, DAW or realtime test.

## ja

リンク先の補正コマンドにこのオプションを加えると、対象母音の冒頭6 msは追加の声道音を混ぜず、その後最大4 msかけて混ぜます。前提の `--curved-vowel-core` がなければエラーになります。試験では鼻音2種も有効にしました。表のΔは境界前後各6 msのRMS音量差の大きさが未補正からどれだけ変わったかを示します。音量を揃える前の135件すべてで子音と2音目が未補正と完全一致し、1音目の冒頭は6件で後段の音量調整後にPCMの最小単位ぶん差が出ました。途中再開270件は補正時の通し合成と一致しました。中央の倍音は未補正より持続母音に近づきましたが、従来の補正単独より改善幅は小さくなりました。試聴・実DAW・リアルタイム処理は未検証です。

## es

Añada esta opción al comando enlazado. Requiere `--curved-vowel-core`. La mezcla adicional empieza tras 6 ms y crece durante un máximo de 4 ms en cada vocal apta. Se activaron ambas nasales. Δ indica el cambio absoluto del contraste RMS entre ventanas contiguas de 6 ms respecto al original. Antes de normalizar, las 135 consonantes y segundas vocales coincidieron con el original. Tras ajustar el nivel, seis ataques variaron una unidad PCM. Las 270 reanudaciones coincidieron con la síntesis protegida. Los armónicos centrales se acercaron al control sostenido, aunque menos que con la corrección anterior. Sin prueba auditiva, DAW ni tiempo real.

## zh

在链接中的命令上添加此选项，必须启用 `--curved-vowel-core`。每个符合条件的元音先保留6毫秒，再用最多4毫秒淡入附加声道。测试启用了两种鼻音。Δ 表示边界前后各6毫秒的 RMS 音量差幅度相对原始值的变化量。归一化前，135个辅音和第二个元音均与原始数据完全一致。调平后，6个首元音起音相差一个 PCM 单位。270次续算均与完整的保护模式合成一致。中央谐波比原始值更接近持续元音，但改善幅度小于原有校正。未验证听感、实际 DAW 或实时处理。
