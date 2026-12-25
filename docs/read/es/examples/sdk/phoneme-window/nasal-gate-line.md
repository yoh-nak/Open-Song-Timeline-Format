# --nasal-gate-line · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/nasal-gate-line.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/nasal-gate-line.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-gate-line.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/nasal-gate-line.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/nasal-gate-line.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/check_nasal_gate_line.py) · [--nasal-blend](nasal-release-pitch.md) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_nasal_gate_line.mjs) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Nasal level](bent-nasal-body.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · mono s16le · 48000 Hz  
`--glottal --nasal-m --nasal-n --nasal-slide --nasal-curve --cross-note-nasal --cross-note-bend --bent-nasal-body` + `--nasal-gate-line`  
`dry.wav` → `wet.wav` · RMS 2200 · 121 × 240 ms + 10 ms · 1394400 frames · MIDI 69 ↔ 74 · ±50 cents  
/m n/ · 48 ms · lead 16/24/32 ms · /a i e o ɯ/ · `pcm-pitch.json` · 120 transitions

| WAV · 12 ms Hann · lag 72–135 · correlation ≥ 0.90 | dry n | wet n | paired n | paired median absolute error (cent) · dry → wet | wet max (cent) |
|---|---:|---:|---:|---:|---:|
| nasal +4 ms | 19 | 98 | 9 | 438.98 → 12.54 | 17.35 |
| nasal end −8 ms | 96 | 96 | 96 | 18.93 → 18.82 | 82.49 |
| note +120 ms | 120 | 120 | 120 | 0.36 → 0.26 | 0.80 |

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_nasal_gate_line.py build/gate-line-demo
node examples/sdk/phoneme-window/receive_nasal_gate_line.mjs build/gate-line-demo
```

## en

Use a new directory. This opt-in extends the crossing glide to an outgoing two-point linear curve spanning exactly one note. Sample its value at the vowel cut and ease in cents to the incoming curve at note onset. Interior edits keep the previous behavior. The glide requires 24–90 ms of nasal, at least 8 ms before onset and at most 700 cents of travel. Restarts at frames 689664 and 1291776 matched full PCM and states. Node estimates pitch from WAV independently of Python phase checks. Missing estimates are excluded. Only nine early pairs were measurable in both files. The end of the nasal remains uncertain. No listening, DAW or realtime test.

## ja

新しい出力先を指定します。前のノートの両端だけに点がある直線カーブでも、母音が終わる時点の音程から、次のノート開始時の指定音程までセント単位で滑らかにつなぎます。途中に編集点がある場合は従来の動作を維持します。対象は鼻音24〜90 ms、先行8 ms以上、音程差700セント以内です。689664・1291776フレームからの再開は通し合成とPCM・状態が一致しました。表はPythonの位相検査とは別に、Node.jsでWAVから推定した結果です。推定不能は除外し、中央値は両方で測れた箇所に限定しました。鼻音冒頭の比較は9件に限られ、終端の推定誤差も残ります。聴感・実DAW・リアルタイム処理は未検証です。

## es

Use una carpeta nueva. La opción admite una curva lineal con dos puntos en los extremos de la nota anterior. Desde el corte de la vocal se enlaza en cents con el inicio de la nota siguiente. Se conserva el comportamiento previo si hay puntos interiores. Nasal de 24–90 ms, anticipación mínima de 8 ms e intervalo máximo de 700 cents. Las reanudaciones en 689664 y 1291776 coincidieron en PCM y estado. Node estimó el tono del WAV independientemente de la fase de Python. La mediana excluye pares incompletos. Solo nueve inicios pudieron compararse y persiste el error final. Sin escucha, DAW ni tiempo real.

## zh

请指定新目录。启用后，若前一音符的线性曲线仅在两端有点，则从元音结束时的音高平滑过渡到下一音符起点的音高。存在内部编辑点时保持原行为。鼻音需持续24至90毫秒，提前至少8毫秒，音程不超过700音分。从689664和1291776帧续算的 PCM 和状态均与完整合成一致。Node 独立从 WAV 估算音高，与 Python 相位检查分开。中位数仅统计两侧均可测的样本。鼻音开头仅9对可比较，末尾仍有估计误差。未验证听感、实际 DAW 或实时处理。
