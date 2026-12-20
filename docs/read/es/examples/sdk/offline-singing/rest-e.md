# /e/ · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rest-e.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rest-e.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-e.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rest-e.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rest-e.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Experiment](../../../../../../examples/sdk/offline-singing/check_rest_e.py) · [Accent host](accent-host.md) · [Index](README.md)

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

「me mece」の最後の /e/ が息に移る区間で、MIDI 62では声門が閉じる時間の延長を最大32%抑える。例示エンジンの任意指定 `--clear-rest-e` には `--breath-tail` と `--vibrato` が必要。単独の母音で600〜800 msにかけて効きを増す。指定ピッチカーブと曲末は対象外。既定値とSDKは変更しない。

表は発振位相に沿って50 msのハン窓で測った第5〜13倍音と第1〜4倍音のエネルギー比。Aは同一、Bで高次倍音が残る。日西混在の2声で再開波形、位相、休符、500 msの対照を確認。`ending-0.wav` と `ending-1.wav` は語尾、`compare-mix.wav` は全体を音量合わせして旧→新の順に収録。自然さと明瞭度は未試聴。

## en

Listen to the last /e/ of “me mece” in `ending-0.wav` and `ending-1.wav`, or both parts in `compare-mix.wav`. Each plays the RMS-matched original first. The optional example switch `--clear-rest-e` requires `--breath-tail` and `--vibrato`. At MIDI 62 it reduces closure lengthening by up to 32% for standalone vowels, scaling in over 600–800 ms of duration. Explicit pitch curves and song endings are excluded. Defaults and SDK unchanged.

The table compares energy in harmonics 5–13 versus 1–4 using 50 ms Hann windows and oscillator phase. A is unchanged, B retains more upper harmonics. Resumed PCM, phase, rests and a 500 ms control were checked on two Japanese/Spanish parts. Listening and intelligibility assessment pending.

## es

La última /e/ de «me mece» se escucha en `ending-0.wav` y `ending-1.wav`. La mezcla está en `compare-mix.wav`. Primero suena el original, con niveles RMS igualados. La opción del ejemplo `--clear-rest-e` requiere `--breath-tail` y `--vibrato`. En MIDI 62 reduce hasta un 32% el alargamiento del cierre glótico en vocales independientes de más de 600 ms, con efecto pleno a partir de 800 ms. Excluye curvas explícitas y el final de la canción. Sin cambios en el SDK ni en los valores predeterminados.

La tabla compara la energía de los armónicos 5–13 con la de 1–4 mediante la fase del oscilador y ventanas Hann de 50 ms. A coincide y B conserva más armónicos altos. Se verificaron la reanudación del PCM, la fase, los silencios y el control de 500 ms en dos voces en japonés y español. Falta evaluar la naturalidad y la inteligibilidad de oído.

## zh

用 `ending-0.wav` 和 `ending-1.wav` 对比「me mece」末尾的 /e/，或用 `compare-mix.wav` 听混音。均先播放原版，已匹配 RMS 电平。示例选项 `--clear-rest-e` 需要 `--breath-tail` 和 `--vibrato`。在 MIDI 62 上，独立元音时长从 600 增至 800 ms 时，逐步减少声门闭合时间的延长量，最多减少 32%。不处理显式音高曲线和全曲结尾。默认行为和 SDK 不变。

表中用振荡器相位和 50 ms Hann 窗测量第 5–13 次与第 1–4 次谐波的能量比。A 保持不变，B 保留了更多高次谐波。在日西混合的两个声部上验证了断点续合成的 PCM、相位、休止和 500 ms 对照。自然度和清晰度尚待试听。

## MIDI 52 · clearreste2 (d8d7025b0)

[check_low_rest_e.py](../../../../../../examples/sdk/offline-singing/check_low_rest_e.py) · `PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_low_rest_e.py low-demo`

| BPM | ms | extended Δ dB | compact Δ dB |
| --- | ---: | ---: | ---: |
| 92 | 652 | 5.93 → 0.00 | 3.44 → 0.00 |
| 84 | 714 | 1.44 → 0.57 | 0.38 → 1.35 |
| 75 | 800 | 1.44 → 0.00 | 2.95 → 1.52 |

**日本語**　MIDI 49〜57で補正量を滑らかに変え、52〜53では500〜675 msで最大52.8%まで増やす。表は末尾100 msを50 ms窓で25 msずつずらし、最後の倍音比が3窓の最低値から何 dB戻ったかを示す。旧処理は同じチェックポイントから再現。84 BPMのcompactでは戻りが増えた。末尾100 msのRMS差は全6例で0.04 dB未満。各テンポのフォルダーの `ending-0.wav`、`ending-1.wav` で旧→新を比較できる。聴感は未評価。

**English**　MIDI 49–57 blends in earlier support, reaching up to 52.8% over 500–675 ms at 52–53. Across the last 100 ms, the table gives the final harmonic ratio minus the minimum of three 50 ms windows spaced 25 ms apart. The prior response was reconstructed from the same checkpoint. Rebound increased for compact at 84 BPM. RMS differences over those 100 ms stayed below 0.04 dB in all six cases. Each tempo folder contains old then new in `ending-0.wav` and `ending-1.wav`. Listening pending.

**Español**　En MIDI 49–57 la corrección se adelanta gradualmente. En 52–53 llega al 52,8% entre 500 y 675 ms. La tabla resta del valor final el mínimo de tres ventanas de 50 ms separadas por 25 ms en los últimos 100 ms. Se reprodujo la versión anterior desde el mismo punto de control. El repunte aumentó en compact a 84 BPM. Las seis diferencias RMS fueron inferiores a 0,04 dB. Cada carpeta contiene `ending-0.wav` y `ending-1.wav` en orden anterior y nuevo. Falta la escucha.

**简体中文**　MIDI 49–57 逐步提前补偿，52–53 在 500–675 ms 内最高达到 52.8%。末尾 100 ms 内每隔 25 ms 取一个 50 ms 窗，表中为末窗的谐波比减去三窗的最小值。旧版从同一检查点重建。84 BPM 下 compact 的回升幅度增加。六组 RMS 差异均小于 0.04 dB。各速度目录下的 `ending-0.wav` 和 `ending-1.wav` 先旧后新，尚待试听。

## MIDI 51–53 · clearreste3

| BPM | MIDI | extended Δ dB | compact Δ dB |
| --- | ---: | ---: | ---: |
| 92 | 52 | 0 → 0 | 0 → 0 |
| 84 | 51 | 0 → 0 | 0 → 0 |
| 84 | 52 | 0.57 → 0.52 | 1.35 → 0 |
| 84 | 53 | 0 → 0 | 3.04 → 0 |
| 75 | 52 | 0 → 0 | 1.52 → 0 |

**日本語**　上の clearreste2 表は旧版の記録。現行の同じコマンドでは、各フォルダーの `air-0.wav` と `air-1.wav` が息の補正前→後、MIDI 52の `ending-*.wav` が初版→現行。最後の60 ms以内で息のノイズだけに一次ローパスをかける。表は前節と同じ倍音比の戻りで、0 は最終窓が最低だったことを表す。無音や自然さの判定ではない。全10例で末尾100 msのRMS差は0.02 dB未満。位相と途中再開を確認。聴感は未評価。

**English**　The clearreste2 table is historical. Run the command above for `air-0.wav` and `air-1.wav` in each folder (before then after filtering). MIDI 52 `ending-*.wav` compares the original with the current response. A one-pole low-pass acts on breath noise only within the last 60 ms. Zero rebound means the last window had the lowest harmonic ratio. All ten final 100 ms RMS changes were below 0.02 dB in magnitude. Phase and resume checked, listening pending.

**Español**　La tabla clearreste2 es histórica. El mismo comando genera `air-0.wav` y `air-1.wav` antes y después del filtro en cada carpeta. En MIDI 52, `ending-*.wav` compara la primera versión con la actual. Un filtro de paso bajo de un polo actúa solo sobre el ruido del aire en los últimos 60 ms. Cero indica que la última ventana tuvo la relación armónica mínima. En los diez casos la diferencia RMS absoluta de los últimos 100 ms fue inferior a 0,02 dB. Fase y reanudación verificadas. Escucha pendiente.

**简体中文**　clearreste2 表为历史记录。同一命令在每个目录生成 `air-0.wav` 和 `air-1.wav`，先播放滤波前再播放滤波后。MIDI 52 的 `ending-*.wav` 对比初版和当前版本。仅在最后 60 ms 内对气声噪声做一阶低通滤波。零表示末窗的谐波比最低。十组末尾 100 ms 的 RMS 绝对差均小于 0.02 dB。已验证相位和断点续合成，尚待试听。
