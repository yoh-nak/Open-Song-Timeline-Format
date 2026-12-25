# /s/ · 120 → 60 BPM · glottal-formants-file-sair-bend/3

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-tempo.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-tempo.md) [![Español](../../../../../images/nav/lang-es.svg)](s-tempo.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-tempo.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-tempo.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_tempo.py) · [5 Hz](s-turn.md) · [--s-bend-level](s-bend.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_s_tempo.py build/s-tempo-demo
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · PPQ 960 · mono s16le 48000 Hz · [12000,215880)

```text
sí /i/          before         at           after
tick              2903         2904          2905
song frame       72575 ────── 72600 ─────── 72650
PCM offset       60575        60600         60650
cents          +76.042       +75.000       +73.958
BPM                  120 ──────┤60
```

Δ dB = 20 log₁₀(RMS[4,24) / RMS[50,80)) · ms · MIDI 79 · /i/  
`levels.json` · a i u e o ɯ ɑ y ɛ × 8 · split frame − onset ∈ {−50,−1,0,1,25,240,300,480}

| Split − onset (frames) | −1 | 0 | +1 |
|---|---:|---:|---:|
| /3 · Δ dB | −3.6030 | −3.6033 | −3.6040 |

## en

Run in a fresh directory. The same CLI flags now announce /3. Keep /1 and /2 PCM separate. A short steep pitch segment used to disable the entire gain adjustment even if it overlapped only one frame. Taper the speed estimate over the outer 10 ms at each end of the first 80 ms. Preserve pitch points and the total travel limit. Across 72 synthetic cases, inserting collinear points left PCM and checkpoints identical. All vowel resumes matched. Maximum Δ dB change from zero to ±1 frame was 0.00246 dB. In the duet, the delayed incremental mix and both stems matched a fresh render with the split explicitly authored. Compare off-matched.wav and on-matched.wav at tick 2903, RMS 2200, with bend leveling off and on. No listening, DAW or realtime test.

## ja

新しい出力先で実行します。従来と同じオプションでエンジンIDは /3 になります。/1 と /2 のPCMは分けて保存します。従来は急な傾斜が判定区間に1フレーム重なるだけで補正が切れました。母音冒頭80ミリ秒の両端各10ミリ秒で傾斜の影響を徐々に弱め、音程点と総変化量の制限は維持します。合成72例では、同一直線上に制御点を追加してもPCMと再開状態が一致し、母音からの再開も全件一致しました。分割位置を母音開始から前後1フレームずらした際のΔ dBの変動は最大約0.00246 dBです。二声の例では、母音を遅らせた差分合成と分割点を明記した全体合成で両声部とミックスが一致しました。比較用の off-matched.wav と on-matched.wav は開始を2903ティック、RMSを2200に揃えた補正なし・ありの音声です。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva. Las mismas opciones anuncian /3. Separe las cachés PCM de /1 y /2. Antes bastaba un cuadro de pendiente rápida para anular el ajuste. Su influencia disminuye en los 10 ms de cada extremo de los primeros 80 ms, conservando puntos y límite de recorrido. En 72 casos, añadir puntos colineales mantuvo idénticos el PCM y los estados. Todas las reanudaciones coincidieron. Variación máxima de Δ dB al desplazar el corte ±1 cuadro desde cero, 0,00246 dB. En el dúo coincidieron ambas pistas y la mezcla incremental con la síntesis completa con corte explícito. Compare off-matched.wav y on-matched.wav en el tick 2903 a RMS 2200, sin y con ajuste. Sin escucha, DAW ni tiempo real.

## zh

请使用新目录。相同选项现在报告 /3，单独保存 /1 和 /2 的 PCM 缓存。原来陡峭音高变化只要重叠一帧就会关闭整个调整。现在在开头80毫秒的两端各10毫秒逐渐降低斜率影响，保留音高点和总变化限制。72例中添加共线控制点后 PCM 和恢复状态均相同，所有元音恢复结果一致。分割点相对起音前后移动一帧，Δ dB 最大变化约0.00246 dB。双声部延迟编辑的增量合成与显式写入分割点的完整合成在两轨及混音上均一致。off-matched.wav 和 on-matched.wav 分别关闭和启用调整，均从第2903 tick 开始发元音，RMS 为2200。未验证听感、DAW 或实时处理。
