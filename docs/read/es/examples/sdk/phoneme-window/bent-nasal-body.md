# --bent-nasal-body · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/bent-nasal-body.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/bent-nasal-body.md) [![Español](../../../../../images/nav/lang-es.svg)](bent-nasal-body.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/bent-nasal-body.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/bent-nasal-body.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_bent_nasal_body.py) · [--nasal-gate-line](nasal-gate-line.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host](delayed-attack.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono s16le · 48 kHz  
`--glottal` + (`--nasal-m` / `--nasal-n`) + `--bent-nasal-body` · `bentNasalBody=true` · `lookaheadFrames` +1728  
`levels.json` · /a/ → /m n/ → /a i ɯ/ · MIDI 60/69/76 · ±7 semitones · 20/24/32 ms · ±50 cents  
`dry.wav` → `wet.wav` · MIDI 76 · 24 ms · RMS 2200 · 2.808 s  
`host.ostf` · 125 → 60 BPM · /n/ [27112,28312) · `host-dry/0.wav` → `host-wet/0.wav`

| 44 / 108 | dry · dB | wet · dB |
|---|---:|---:|
| 4 ms · median max rise | 9.80 | 8.56 |
| Q3 → Q4 · median rise | 9.12 | 8.08 |
| Q3 → Q4 · max rise | 16.20 | 13.58 |

## en

Opt in for a plain IPA nasal crossing note onset into a contiguous vowel of the same note and unit with a linear pitch curve. Only durations strictly between 16 and 36 ms qualify. A lift of up to 5 dB inside the nasal is retained only if the steepest rise between adjacent 4 ms RMS windows decreases at 1 ms hops. Table values cover changed cases only. Both neighboring vowels and 216 resumes matched exactly. The lead announced 1440 → 3168 frames of lookahead. Reusing the lower voice matched fresh stems and mix. Use a new directory. No listening, external DAW or realtime test.

## ja

ノート開始をまたぐIPAの鼻音が、同じノート・歌詞単位の母音に続き、ピッチが線形補間される場合に選べます。対象は16 ms超36 ms未満です。鼻音の内部を最大5 dB持ち上げ、隣接する4 msのRMS音量を1 ms刻みで比較し、最大上昇幅が減る場合だけ採用します。表は変化した44件の値です。前後の母音は変わらず、途中再開216件が通し合成と一致しました。主声部の先読みは1440から3168フレームに増え、下声を再利用しても両声部とミックスが全体合成と一致しました。新しい出力先を指定してください。試聴・実DAW・リアルタイム処理は未検証です。

## es

Opción para nasales IPA de más de 16 y menos de 36 ms que cruzan el inicio de una nota con curva lineal y enlazan con una vocal de la misma nota y unidad. El refuerzo interno de hasta 5 dB se conserva solo si disminuye la subida máxima entre ventanas RMS contiguas de 4 ms cada 1 ms. La tabla cubre los 44 cambios. Las vocales se conservaron y las 216 reanudaciones coincidieron. La anticipación pasó de 1440 a 3168 muestras en la voz principal. Reutilizar la inferior dio las mismas pistas y mezcla. Use una carpeta nueva. Sin escucha, DAW externo ni tiempo real.

## zh

可选处理时长大于16且小于36毫秒、跨越音符起点的 IPA 鼻音，要求线性音高曲线且后接同一音符和歌词单元的元音。鼻音内部最多提升5 dB。以1毫秒为步长比较相邻4毫秒的 RMS，仅在最大增幅下降时采用。表中为发生变化的44例。前后元音不变，216次续算均与完整合成一致。主声部预读从1440增至3168帧。复用低声部后分轨与混音均与完整合成一致。请使用新目录。未验证听感、外部 DAW 或实时处理。

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_bent_nasal_body.py build/bent-nasal-demo
```
