# --score-vibrato-level · +score-vib/4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/hold-edge.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/hold-edge.md) [![Español](../../../../../images/nav/lang-es.svg)](hold-edge.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/hold-edge.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/hold-edge.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_hold_edge.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [50 → 75 ms](vibrato-hold.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_hold_edge.py build/hold-edge-demo
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le · 48000 Hz  
`edges.json` · /i/ MIDI 79 · /ɯ/ MIDI 79 · /e/ MIDI 84  
10 ms RMS · 5 ms hop · windows starting 250–750 ms from vowel onset

```text
Hold · frames       720          960         1200
             ms      15           20           25
Weight              100% ─────── 50% ──────── 0%

sí · 960 PPQ · 60 BPM · 1 tick = 50 frames
Song frame       129600                    130750 130800
23 ticks           ├────── +30 cents ────────┤
24 ticks           ├────── +30 cents ──────────────┤
```

| max abs Δ dB · ±1 frame | 15 ms | 25 ms |
|---|---:|---:|
| /i/ | 0.00163 | 0.00130 |
| /ɯ/ | 0.00189 | 0.00135 |
| /e/ | 0.00302 | 0.00269 |

[10–30 cents/s](hold-slope.md)

## en

Use a fresh directory. Keep the /4 PCM cache separate. Within a vowel, each group of three half-cycles receives a smooth weight based on its weighted near-flat duration in 25 ms. Overlapping groups use the strongest applicable gain weight once. We checked 481 hold lengths for equivalent subdivisions and 21 renders for exact vowel-only resume. The table compares the two single-frame edits against each threshold, rounded up. The 23 → 24 tick edit gave at most 0.039 dB change and matched full synthesis on both stems and mix. Compare tick/23-matched.wav and tick/24-matched.wav at RMS 2200. The measurements use unscaled stems. No listening, DAW or realtime test.

## ja

新しい出力先を使い、/4 のPCMキャッシュは以前の版と分けます。母音内で連続する3半周期ごとに、25 ms内の重み付きの保持時間から補正の強さを決めます。重なる部分では最も大きい重みを1回だけ使います。481通りの保持時間で制御点の追加による影響がないこと、21例で母音からの再合成が一致することを確認しました。表は各境界から前後1フレームずらしたときの最大音量差を切り上げた値です。保持を23から24ティックに延ばした場合の音量差は最大約0.039 dBで、差分合成と全体合成は両声部とミックスで一致しました。比較用の tick/23-matched.wav と tick/24-matched.wav は RMS 2200 に揃え、測定には調整前の声部を使いました。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y separe la caché PCM de /4. En cada grupo de tres semiciclos se reduce el ajuste según la duración ponderada en 25 ms. En solapamientos solo se aplica el mayor peso una vez. Se comprobaron 481 duraciones con puntos intermedios y 21 reanudaciones exactas. La tabla redondea hacia arriba las diferencias máximas al editar ±1 cuadro. De 23 a 24 ticks la diferencia máxima fue de 0,039 dB. Ambas pistas y la mezcla coincidieron con la síntesis completa. Compare tick/23-matched.wav y tick/24-matched.wav a RMS 2200. Se midieron pistas sin ajustar. Sin escucha, DAW ni tiempo real.

## zh

使用新目录并单独保存 /4 的 PCM 缓存。每连续三个半周期按25毫秒内的加权平稳时长平滑调整权重。重叠部分仅使用一次最大权重。481种保持时长下插入控制点不改变结果，21例从元音恢复均一致。表中为两个阈值前后各移动一帧的最大音量差，向上取整。保持时长从23改为24 tick 时最大变化约0.039 dB，两声部和混音与全量合成一致。比较用 tick/23-matched.wav 和 tick/24-matched.wav 均为 RMS 2200，测量使用调整前的声部。未验证听感、DAW 或实时处理。
