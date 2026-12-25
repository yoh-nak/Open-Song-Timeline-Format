# Nasal release pitch · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/nasal-release-pitch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/nasal-release-pitch.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-release-pitch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/nasal-release-pitch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/nasal-release-pitch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/check_nasal_release_pitch.py) · [registered_bank_route](singer-nasal-release.md) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_nasal_gate_line.mjs) · [121 notes](nasal-gate-line.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48000 Hz · mono s16le · 29.05 s  
`sweep.wav` → `blend.wav` · RMS 2200 · /m n/ → /a i e o ɯ/ · MIDI 69 ↔ 74 · lead 16/24/32 ms  
`release.json` · Python · raw PCM · `release-pcm.json` · Node · dry = sweep, wet = blend  
`continuous.py --glottal --singer extended --nasal-m --nasal-n --nasal-slide --nasal-curve --cross-note-nasal --cross-note-bend --bent-nasal-body --nasal-gate-line` + `--nasal-blend`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_nasal_release_pitch.py build/release-pitch-demo
node examples/sdk/phoneme-window/receive_nasal_gate_line.mjs build/release-pitch-demo --release
```

| end −8 ms · absolute error | n | median (cent) | max (cent) |
|---|---:|---:|---:|
| Python · glottal pulse | 120 | 0.11 | 0.50 |
| Node · sweep | 96 | 18.82 | 82.49 |
| Node · blend · paired | 96 | 1.88 | 9.10 |
| Node · blend · all | 120 | 1.20 | 9.10 |

## en

Add the existing `--nasal-blend` to the gate-line command for parallel nasal and vowel resonators. No default change. Use a new output directory. Python observed identical phase and glottal pulse arrays. Node measured the matched WAVs with a 12 ms Hann window and correlation ≥0.90. The swept tract left 24 uncertain estimates. Of 96 pairs, 90 improved and six /mo/ errors grew by less than one cent each. The largest original error (/na/, transition 55) fell to 0.38 cent. Median absolute RMS contrast across adjacent 6 ms windows fell from 0.94 to 0.29 dB. Raw PCM and checkpoints matched full rendering from frames 632832 and 635136. These estimates include changing resonance. No listening, DAW or realtime test.

## ja

前回のコマンドに既存の `--nasal-blend` を追加し、鼻音と母音の共鳴を並行して計算します。既定値は変えていません。出力先には新しいディレクトリを指定します。Pythonで記録した位相と声帯パルスは全サンプルで一致しました。Node.jsでは音量を揃えたWAVを12 msのハン窓で分析し、相関0.90以上を採用しました。従来方式で推定できなかった24件を除く96件のうち90件で誤差が減り、残る「も」6件は各1セント未満の増加でした。従来の最大誤差があった55番目の「な」は0.38セントになりました。境界前後各6 msのRMS音量差の絶対値の中央値は0.94から0.29 dBに低下しました。632832・635136フレームからの再開はPCM・状態とも通し合成と一致しました。推定値は共鳴の変化にも影響されます。試聴・実DAW・リアルタイム処理は未検証です。

## es

Añada la opción existente `--nasal-blend` para usar resonadores paralelos. No cambia el valor predeterminado. Use una carpeta nueva. La fase y los pulsos fueron idénticos. Node analizó los WAV con ventana Hann de 12 ms y correlación ≥0,90. Se excluyeron 24 estimaciones inciertas del barrido. Mejoraron 90 de 96 pares y en seis /mo/ el error aumentó menos de un cent. El /na/ número 55 pasó a 0,38 cents. La mediana del contraste RMS absoluto de 6 ms bajó de 0,94 a 0,29 dB. Las reanudaciones en 632832 y 635136 coincidieron en PCM y estado. La resonancia afecta a la estimación. Sin escucha, DAW ni tiempo real.

## zh

添加现有选项 `--nasal-blend`，并行计算鼻音和元音的共鸣，不改变默认设置。请使用新目录。相位和声门脉冲逐样本一致。Node 使用12毫秒汉宁窗和不低于0.90的相关系数分析相同 RMS 电平的 WAV。原方式有24次无法估计。96对样本中90对改善，6个 /mo/ 的误差各增加不到1音分。第55个 /na/ 的误差降至0.38音分。边界两侧各6毫秒的 RMS 绝对差中位数从0.94降至0.29 dB。从632832和635136帧续算的 PCM 和状态与完整合成一致。共鸣变化也会影响估计。未验证听感、实际 DAW 或实时处理。
