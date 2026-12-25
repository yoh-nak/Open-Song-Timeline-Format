# --air-valley · airvalley2 · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/valley-cycles.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/valley-cycles.md) [![Español](../../../../../images/nav/lang-es.svg)](valley-cycles.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/valley-cycles.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/valley-cycles.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_valley_cycles.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Onset](air-valley.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · 48 kHz mono s16le · /ɸɯ/ · 144

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_air_valley.py build/valley-source
python -B -X utf8 examples/sdk/phoneme-window/check_valley_cycles.py build/valley-source build/valley-cycles
```

MIDI 36, 45, 52, 57, 60, 69 × 24, 60, 120 ms × 0, ¼, ½, ¾ cycle × 2

| MIDI 36 · ½ cycle | ms | Δ RMS 0–12 ms · airvalley (dB) | airvalley2 (dB) |
|---|---:|---:|---:|
| extended | 60 | +0.188 | 0 |
| extended | 120 | +0.011 | 0 |
| compact-wide | 60 | +0.193 | 0 |
| compact-wide | 120 | +0.017 | 0 |

## en

Use new directories. The table lists changes over 0.001 dB relative to disabled processing in synthetic vowel probes. The old gain is reproduced by bypassing cycle weighting. The new engine ID invalidates earlier renders. Within 3–9 ms of the vowel, count oscillator cycles including pitch curves. Apply no boost through one cycle, fade in up to two, then retain the original correction. The 24 ms vowels were unchanged. Compare the four phases in each RMS-matched WAV at MIDI 36, 60 ms. No listening, real DAW or realtime evaluation.

## ja

出力先には新しいディレクトリを使います。表は試験用の母音で、補正なしとの差が0.001 dBを超えた条件です。旧処理は周期による重み付けを外して再現しました。エンジンIDを更新し、旧音声の再利用を防ぎます。母音開始後3～9ミリ秒の発振周期をピッチカーブ込みで数え、1周期以下では補正せず、2周期まで滑らかに強めます。2周期以上では従来の補正量を保ちます。24ミリ秒の母音は変化しませんでした。比較用WAVにはMIDI 36、60ミリ秒の4位相を順に収録し、ファイル全体のRMSを揃えています。聴感、実DAW、実時間動作は未評価です。

## es

Use directorios nuevos. La tabla recoge diferencias superiores a 0,001 dB respecto a las pruebas sintéticas sin corrección. Se reprodujo el ajuste anterior omitiendo la ponderación por ciclos. El nuevo ID evita reutilizar audio anterior. Se cuentan los ciclos con la curva de tono entre 3 y 9 ms. Hasta un ciclo no hay refuerzo. Aumenta gradualmente hasta dos ciclos y después conserva el ajuste original. Las vocales de 24 ms no cambiaron. Cada WAV con RMS igualado contiene las cuatro fases a MIDI 36 y 60 ms. Sin pruebas de escucha, DAW real ni tiempo real.

## zh

请使用新目录。表中列出合成测试中与关闭校正相比超过 0.001 dB 的差异。跳过周期加权以复现原处理。新引擎 ID 防止复用旧音频。按实际音高曲线计算元音开始后 3–9 毫秒内的振荡周期。一个周期以内不增强，随后逐渐增加，到两个周期后保持原校正量。24 毫秒的元音未变化。每个 RMS 匹配的 WAV 依次包含 MIDI 36、60 毫秒的四种相位。未评估听感、实际 DAW 或实时运行。
