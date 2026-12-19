# /e/ · offline-singing/0.2

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](continuous.py) · [Experiment](check_rest_e.py) · [Accent host](accent-host.md) · [Index](README.md)

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_rest_e.py rest-e-demo
```

| 48 kHz · MIDI 62 | 400–450 ms | 733–783 ms OFF → ON | Δ RMS |
| --- | ---: | ---: | ---: |
| extended | −11.16 dB | −25.98 → −20.65 dB | +0.12 dB |
| compact | −12.72 dB | −27.78 → −22.03 dB | +0.18 dB |

```text
/e/  0 ms          400  450       573        733  783    833 ms
     |--------------[ A ]----------|----------[ B ]------|   rest
                                   <---- 260 ms -------->
```

## ja

「me mece」の最後の /e/ が息に移る区間で、声門が閉じる時間の延長を最大32%抑える。例示エンジンの任意指定 `--clear-rest-e` には `--breath-tail` と `--vibrato` が必要。単独の母音で600〜800 msにかけて効きを増す。指定ピッチカーブと曲末は対象外。既定値とSDKは変更しない。

表は発振位相に沿って50 msのハン窓で測った第5〜13倍音と第1〜4倍音のエネルギー比。Aは同一、Bで高次倍音が残る。日西混在の2声で再開波形、位相、休符、500 msの対照を確認。`ending-0.wav` と `ending-1.wav` は語尾、`compare-mix.wav` は全体を音量合わせして旧→新の順に収録。自然さと明瞭度は未試聴。

## en

Listen to the last /e/ of “me mece” in `ending-0.wav` and `ending-1.wav`, or both parts in `compare-mix.wav`. Each plays the RMS-matched original first. The optional example switch `--clear-rest-e` requires `--breath-tail` and `--vibrato`. It reduces closure lengthening by up to 32% for standalone vowels, scaling in over 600–800 ms of duration. Explicit pitch curves and song endings are excluded. Defaults and SDK unchanged.

The table compares energy in harmonics 5–13 versus 1–4 using 50 ms Hann windows and oscillator phase. A is unchanged, B retains more upper harmonics. Resumed PCM, phase, rests and a 500 ms control were checked on two Japanese/Spanish parts. Listening and intelligibility assessment pending.

## es

La última /e/ de «me mece» se escucha en `ending-0.wav` y `ending-1.wav`. La mezcla está en `compare-mix.wav`. Primero suena el original, con niveles RMS igualados. La opción del ejemplo `--clear-rest-e` requiere `--breath-tail` y `--vibrato`. Reduce hasta un 32% el alargamiento del cierre glótico en vocales independientes de más de 600 ms, con efecto pleno a partir de 800 ms. Excluye curvas explícitas y el final de la canción. Sin cambios en el SDK ni en los valores predeterminados.

La tabla compara la energía de los armónicos 5–13 con la de 1–4 mediante la fase del oscilador y ventanas Hann de 50 ms. A coincide y B conserva más armónicos altos. Se verificaron la reanudación del PCM, la fase, los silencios y el control de 500 ms en dos voces en japonés y español. Falta evaluar la naturalidad y la inteligibilidad de oído.

## zh

用 `ending-0.wav` 和 `ending-1.wav` 对比「me mece」末尾的 /e/，或用 `compare-mix.wav` 听混音。均先播放原版，已匹配 RMS 电平。示例选项 `--clear-rest-e` 需要 `--breath-tail` 和 `--vibrato`。独立元音时长从 600 增至 800 ms 时，逐步减少声门闭合时间的延长量，最多减少 32%。不处理显式音高曲线和全曲结尾。默认行为和 SDK 不变。

表中用振荡器相位和 50 ms Hann 窗测量第 5–13 次与第 1–4 次谐波的能量比。A 保持不变，B 保留了更多高次谐波。在日西混合的两个声部上验证了断点续合成的 PCM、相位、休止和 500 ms 对照。自然度和清晰度尚待试听。
