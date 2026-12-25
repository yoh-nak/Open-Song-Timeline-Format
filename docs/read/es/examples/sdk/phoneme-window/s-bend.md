# /s/ · ±100 cents → 0 · --s-bend-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/s-bend.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/s-bend.md) [![Español](../../../../../images/nav/lang-es.svg)](s-bend.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/s-bend.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/s-bend.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_s_bend.py) · [5 Hz](s-turn.md) · [120 → 60 BPM](s-tempo.md) · [--s-vowel-level](s-register.md) · [Node](pitch-reader.md)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/phoneme-window/check_s_bend.py build/bend-level-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH → absolute `sdk/python/src`

```python
from check_short_s_air import capabilities
caps = capabilities("--s-air-overlap", "--short-s-air", "--s-vowel-level", "--s-bend-level")
assert caps["engineId"] == "glottal-formants-file-sair-bend/3"
assert caps["sBendLevel"] and caps["range"]["stateFormat"] == "glottal-state-le+sair/2"
```

Windows x64 · CPython 3.12.14 · Node 24.19.0 · mono s16le · 48 kHz  
`levels.json` · /s/ 600 frames · vowel 144 ms · a i u e o ɯ ɑ y ɛ · ±100 → 0 cents / 100 ms  
Δ dB = 20 log₁₀(RMS[4,24) / RMS[50,80)) · ms

```text
sí   song frame    108000       109200                 112800
     note            +100 ─────── +75 ────────────────── 0 cents
     original /i/      ├──────────────────────────────────────
     delayed  /i/                    ├────────────────────────
MIDI                   55    65    74    79
Δ PCM                   5     2     7    10   /18
```

| Δ dB | off | on |
|---|---:|---:|
| min · 72 | −4.520 | −3.310 |
| max · 72 | +2.227 | +1.856 |
| duet · す · 74 | −1.081 | −1.081 |
| duet · sí · 79 | −3.318 | −2.109 |

## en

Use a new directory and keep PCM caches separate by engine ID. For linear bends after /s/, adjust only when the onset differs in the same direction from both 28–48 and 50–80 ms. Gain is limited to ±1.25 dB within 3–44 ms. During the first 80 ms, skip steps, reversals with ≥24 cents in each direction, excursions ≥120 cents and edge-weighted slopes ≥1600 cents/s. In 72 synthetic cases, 24 changed and resumed exactly. Local autocorrelation near the expected period at 24 ms shifted by at most 0.631 cents. This does not exclude octave errors. The Node reader confirmed unchanged targets and +75 cents at the delayed /i/. Both stems and the mix matched full synthesis. Compare before-matched.wav and after-matched.wav at RMS 2200 without the timing edit. No listening, DAW or realtime test.

## ja

新しい出力先を指定し、PCMキャッシュはエンジンID別に扱います。/s/ の後で音程が直線的に変わる母音に対し、出だしが28～48ミリ秒と50～80ミリ秒の両方より強い場合、または両方より弱い場合に限って調整します。補正は3～44ミリ秒の範囲で最大±1.25 dBです。階段状の曲線、冒頭80ミリ秒に上昇・下降が各24セント以上ある場合、変化幅が120セント以上または区間端の重みを反映した速度が毎秒1600セント以上の場合は対象外です。合成した72例中24例で波形が変わり、24例すべてで母音からの再開結果が一致しました。開始後24ミリ秒を中心に想定周期付近で自己相関を測ると、補正前後の推定音高差は最大約0.63セントでした。オクターブ誤りは判定できません。Node受信例で音程指示の一致と、25ミリ秒遅らせた /i/ の開始音程＋75セントを確認しました。差分合成は両声部とミックスで全体合成に一致しました。比較用の before-matched.wav と after-matched.wav は時刻編集前で RMS 2200 です。聴感、DAW、実時間処理は未検証です。

## es

Use una carpeta nueva y separe la caché PCM por motor. Para curvas lineales tras /s/, ajuste solo si el inicio difiere en el mismo sentido de los intervalos 28–48 y 50–80 ms. Límite de ±1,25 dB entre 3 y 44 ms. Se omiten escalones, giros con ≥24 cents en ambas direcciones, cambios ≥120 cents o pendientes ponderadas en los extremos ≥1600 cents/s en los primeros 80 ms. De 72 casos sintéticos cambiaron 24 y los 24 se reanudaron exactamente. La autocorrelación local a 24 ms cerca del periodo esperado varió como máximo 0,631 cents. No descarta errores de octava. Node confirmó los objetivos y +75 cents al retrasar /i/. Ambas pistas y la mezcla coincidieron con la síntesis completa. Compare before-matched.wav y after-matched.wav a RMS 2200 sin el retraso. Sin escucha, DAW ni tiempo real.

## zh

使用新目录并按引擎标识区分 PCM 缓存。对 /s/ 后的线性音高曲线，仅当起音相对28–48和50–80毫秒两段都偏强或都偏弱时调整。3–44毫秒内最多调整±1.25 dB。跳过阶梯曲线、前80毫秒内上下行各达24音分、变化幅度≥120音分或边缘加权速度≥1600音分/秒的情形。72例中24例发生变化，均从元音处精确恢复。在起音后24毫秒附近按预期周期做自相关，估计音高最大变化约0.63音分，不能排除八度错误。Node 核对了音高目标及延迟后 /i/ 起点的+75音分。两声部及混音均与全量合成一致。before-matched.wav 和 after-matched.wav 均未延时，RMS 为2200。未验证听感、DAW 或实时处理。
