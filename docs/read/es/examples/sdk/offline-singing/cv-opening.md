# --delayed-vowel-balance · 48 kHz mono

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cv-opening.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cv-opening.md) [![Español](../../../../../images/nav/lang-es.svg)](cv-opening.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cv-opening.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cv-opening.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [--delayed-nasal-release](delayed-nasal.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_cv_opening.py) · [IPA](../phoneme-window/xsampa-host.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/check_cv_opening.py build/cv-opening-demo
```

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · /m n s/ × /a i/ × MIDI 60, 67, 72 × extended, compact-wide

```text
             note 0           vowel 0
                 │               │   5    10    20    40    60     100 ms
/m n s/ ─────────┼───────────────┤   ├─────┬─────┬─────┤     ├──────┤
             −62.5 ms            │         └ RMS ┘           └ RMS ─┘
```

Δ = 20 log₁₀(RMS[10, 20 ms) / RMS[60, 100 ms))

| MIDI | IPA | singer | Δ dB | + --delayed-vowel-balance |
|---|---|---|---:|---:|
| 60 | si | extended | 3.14 | 1.67 |
| 67 | ma | extended | 1.79 | 1.53 |
| 67 | na | extended | 1.82 | 1.51 |
| 67 | sa | compact-wide | 2.65 | 1.51 |
| 72 | si | compact-wide | −0.27 | −0.27 |

## en

Use with --glottal. For uncurved IPA vowels starting inside a note, attenuate excess above 1.5 dB by up to 1.5 dB within 5–40 ms. The effect ramps in for durations of 120–160 ms and delays of 0–20 ms. Nine of 36 changed. Consonants, the first 5 ms and audio from 40 ms were identical. The largest change in estimated pitch at 15, 25 and 35 ms was 0.065 cents. Resuming at a corrected vowel reproduced PCM and checkpoints for both singers. Nasal peaks before the vowel remain. No listening, DAW or realtime test.

## ja

--glottal と併用します。ノート途中から始まるカーブなしのIPA母音で、安定部より1.5 dBを超えて大きい立ち上がりを、母音開始5～40ミリ秒の間で最大1.5 dB抑えます。母音長120～160ミリ秒、開始の遅れ0～20ミリ秒で徐々に効きます。36例中9例が変化し、子音、冒頭5ミリ秒、40ミリ秒以降は一致しました。15・25・35ミリ秒時点の推定音程の変化は最大0.065セントでした。両シンガーで補正対象の母音から再開したPCMと保存状態が一致しました。直前の鼻音のピークは残ります。試聴、実DAW、実時間は未検証です。

## es

Use con --glottal para vocales IPA sin curva que comienzan dentro de la nota. Entre 5 y 40 ms se reduce hasta 1,5 dB el exceso sobre 1,5 dB. La intensidad aumenta con duraciones de 120–160 ms y retrasos de 0–20 ms. Cambiaron 9 de 36 casos. Las consonantes, los primeros 5 ms y el audio desde 40 ms coincidieron. La variación máxima del tono estimado a 15, 25 y 35 ms fue de 0,065 cents. Reanudar en una vocal corregida reprodujo el PCM y los estados de ambas voces. Persisten los picos nasales previos. Sin escucha, DAW ni tiempo real.

## zh

与 --glottal 同用。针对在音符内延迟开始且无音高曲线的 IPA 元音，若起音高出稳定段 1.5 dB，则在 5–40 毫秒内最多衰减 1.5 dB。随元音长度从 120 到 160 毫秒、延迟从 0 到 20 毫秒逐渐增强。36 例中 9 例变化，辅音、最初 5 毫秒及 40 毫秒后的波形一致。15、25、35 毫秒处估计音高变化最大 0.065 音分。两种声线从修正后的元音起点恢复均重现 PCM 和检查点。元音前的鼻音峰值仍在。未验证听感、真实 DAW 或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
