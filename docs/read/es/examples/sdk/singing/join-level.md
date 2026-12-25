# ɑ → y · 120 ms · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/join-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/join-level.md) [![Español](../../../../../images/nav/lang-es.svg)](join-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/join-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/join-level.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [PCM](../../../../../../examples/sdk/singing/check_join_level.py) · [RMS](vowel-level.md) · [IPA](curve-links.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_join_level.py build/vowel-join24
```

Windows x64 · CPython 3.12.14 · 7 × 2 · dB · RMS · 8 cycles

| IPA | MIDI | warm Δ dB | bright Δ dB |
|---|---|---:|---:|
| ɑ → y | 66 → 66 | −1.561 → +0.009 | −1.748 → +0.009 |
| a → i | 62 → 67 | −1.602 → −0.002 | −1.422 → −0.002 |
| ɑ → y | 60 → 72 | −1.468 → +0.049 | −1.625 → +0.071 |

## en

With explicit vowel links and positive `--vowel-level`, the preview estimates the energy of the blended cycles and restores up to 2 dB before dynamics, in addition to the ±4.5 dB table adjustment. Zero or omission preserves PCM. The table compares midpoint RMS with the mean of the two steady sections, before and after join adjustment. All 14 cases ended within 0.08 dB. The command writes a score and four RMS-matched WAVs. Listening, DAWs and real-time use remain untested.

## ja

母音を明示的につなぎ、`--vowel-level` に正の値を指定すると、プレビューは混合中の波形から実効値を推定します。各母音の±4.5 dBの調整に加えて、強弱を付ける前に連結部を最大2 dB補います。省略または0では従来のPCMを保ちます。表は両側の安定区間の実効値の平均に対する連結中央の差を補正前後で示します。補正後は全14例で±0.08 dB以内でした。コマンドでスコアと実効値を揃えたWAVファイル4点を出力します。試聴、実DAW、リアルタイム動作は未検証です。

## es

Con enlaces explícitos y `--vowel-level` positivo, la vista previa calcula la energía de la mezcla y añade hasta 2 dB antes de la dinámica, además del ajuste de ±4,5 dB de cada tabla. Cero u omisión conserva el PCM. Se compara el RMS central con la media de ambos tramos estables antes y después del ajuste. Los 14 casos quedaron dentro de ±0,08 dB. El comando genera una partitura y cuatro WAV con RMS igualado. Sin pruebas de escucha, DAW ni tiempo real.

## zh

明确连接元音并将 `--vowel-level` 设为正值时，预览会估算混合波形的能量。除每个波表的 ±4.5 dB 调整外，在应用力度前对连接处最多补偿 2 dB。省略或设为零时保留原 PCM。表中列出补偿前后连接中点的 RMS 相对两侧稳定区间 RMS 平均值的偏差。补偿后 14 例均在 ±0.08 dB 内。命令生成一个乐曲文件和四个 RMS 匹配的 WAV。尚未试听或验证实际 DAW 与实时运行。
