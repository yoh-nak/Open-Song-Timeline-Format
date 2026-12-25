# 4 → 6 Hz · --score-vibrato-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/vowel-motion.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/vowel-motion.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-motion.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/vowel-motion.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/vowel-motion.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_vowel_motion.py) · [25 ms](vibrato-hold.md) · [Host](formant-bank.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_vowel_motion.py build/vowel-motion-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH → absolute `sdk/python/src`

```python
from check_short_s_air import capabilities
caps = capabilities("--score-vibrato-level")
assert caps["scoreVibratoLevel"] and caps["engineId"].endswith("+score-vib/4")
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le 48000 Hz  
`levels.json` · (i,60), (i,74), (i,79), (a,69), (ɯ,79), (e,84) × {flat, 4 Hz ±15, 5 Hz ±20, 6 Hz ±40 cents}  
Δ dB = max − min · 30 ms RMS · t = 170, 180, …, 840 ms

```text
duet.ostf · sí · MIDI 79 · 60 BPM
ms              0             500              1000
rate            ├── 4 Hz × 2 ──┼── 6 Hz × 3 ─────┤
depth (cents)  ±15           ±27.5             ±40
gain (dB)       0 ──┤       ±1.5 max        ├──── 0
                   100                     900
```

| /i/ · MIDI 79 | off · Δ dB | on · Δ dB |
|---|---:|---:|
| flat | 0.150 | 0.150 |
| 4 Hz | 1.475 | 1.279 |
| 5 Hz | 2.063 | 1.308 |
| 6 Hz | 3.925 | 1.755 |
| duet · 4 → 6 Hz | 3.306 | 1.750 |

## en

Use a new directory. On the file-backed glottal route the flag changes the engine ID. Keep its PCM cache separate. The receiver looks for at least three consecutive half-cycles of 55–175 ms and 12–110 cents between successive extrema in a linear pitch curve. It compares local 30 ms energy with 200 ms energy every 10 ms, allowing 0.35 dB before correction. The first and last 100 ms stay intact. This heuristic can also detect repeated ornaments. Of 24 probes, 13 changed and resumed exactly. Eight reduced Δ by more than 0.05 dB. Compare off-matched.wav and on-matched.wav at RMS 2200 before the 25 ms edit. Both edited stems and the mix matched full synthesis. Node verified the pitch plan. The largest shift across 29 local pitch estimates was 0.64 cents. No listening, DAW or realtime test.

## ja

出力先は新しいフォルダーを指定します。外部母音表を使う声門音源にこのオプションを追加するとエンジンIDが変わるので、PCMキャッシュは別に扱います。直線補間のピッチ曲線で隣り合う山と谷が55～175ミリ秒、12～110セントの範囲で3半周期以上続くときに働きます。10ミリ秒ごとに30ミリ秒と200ミリ秒の音量を比較し、差が0.35 dBを超えた部分を調整します。母音の最初と最後の100ミリ秒は維持します。反復する装飾音も対象になる場合があります。24例中13例で波形が変わり、13例すべてで母音からの再合成が一致しました。8例で振れ幅が0.05 dBを超えて縮まりました。比較用の off-matched.wav と on-matched.wav は25ミリ秒の編集前で RMS 2200 です。編集後は両声部とミックスが全体合成と一致しました。Nodeで音程指示を照合し、29区間の局所推定で補正前後の音高差は最大約0.64セントでした。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y separe la caché por motor. La opción para la tabla externa detecta tres o más semiciclos consecutivos de 55–175 ms y 12–110 cents entre extremos de una curva lineal. Cada 10 ms compara energía de 30 y 200 ms con margen de 0,35 dB. Conserva los primeros y últimos 100 ms. Puede detectar adornos repetidos. Cambiaron 13 de 24 casos y los 13 se reanudaron exactamente. En ocho, Δ bajó más de 0,05 dB. Compare off-matched.wav y on-matched.wav a RMS 2200 antes de retrasar 25 ms. Ambas pistas y la mezcla editadas coincidieron con la síntesis completa. Node verificó los objetivos. Variación máxima de 0,64 cents en 29 estimaciones locales. Sin escucha, DAW ni tiempo real.

## zh

使用新目录并按引擎标识分开缓存。外部元音表音源选项在线性音高曲线上检测至少连续三个半周期，相邻极值间隔55–175毫秒、相差12–110音分。每10毫秒比较30和200毫秒能量，保留0.35 dB余量。首尾各100毫秒不变。重复装饰音也可能被识别。24例中13例波形改变，全部13例恢复一致，8例振幅范围缩小超过0.05 dB。off-matched.wav 和 on-matched.wav 为延迟25毫秒前的音频，RMS 为2200。编辑后两声部及混音与全量合成一致。Node 核对音高目标，29次局部估计最大变化约0.64音分。未验证听感、DAW 或实时处理。
