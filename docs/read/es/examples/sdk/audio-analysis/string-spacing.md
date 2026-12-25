# String onset spacing / 弦楽器の発音間隔 / Intervalos de cuerda / 弦乐起音间隔

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-spacing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-spacing.md) [![Español](../../../../../images/nav/lang-es.svg)](string-spacing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-spacing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-spacing.md)


[Audio analysis](README.md) · [Peak ranking / ピーク選別 / Clasificación / 弱峰筛选](string-ranking.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
minimum distance from a retained detection (●)
         −90      −50         0         +50      +90 ms
 50 ms    ✓        ✓  × × ×   ●   × × ×  ✓        ✓
 90 ms    ✓        ×  × × ×   ●   × × ×  ×        ✓
```

### 日本語

既存の発音候補（●）から指定した間隔より近い弱いピーク（×）を除き、残った候補（✓）をスペクトル変化量の大きい順に追加した。各区間5件、計100件を追加すると、90 msの間隔で余分な検出は間隔制限なしに比べて50 ms以内の照合では19件減り、20 ms以内では2件増えた。50 ms以内でも、追加しない場合より65件多い。既定の検出は変更しない。

### English

Exclude weak peaks (×) closer than the specified distance to a retained event (●). Rank eligible peaks (✓) by spectral flux. With five additions per excerpt, 90 ms spacing produced 19 fewer false positives than unrestricted ranking at 50 ms tolerance but two more at 20 ms. At 50 ms it still produced 65 more than adding nothing. Defaults remain unchanged.

### Español

Se excluyen los picos débiles (×) más cercanos de lo permitido a una detección conservada (●). Se ordenan los restantes (✓) por flujo espectral. Con cinco adiciones por fragmento, la distancia de 90 ms redujo los falsos positivos en 19 a 50 ms de tolerancia, pero añadió dos a 20 ms frente a la selección sin límite. A 50 ms aún hubo 65 más que sin adiciones. No cambia el detector predeterminado.

### 简体中文

排除与已有起音（●）距离小于规定间隔的弱峰（×），再按频谱通量排列其余候选（✓）。每段增加五个候选时，与不限间隔相比，90 ms 间隔在 50 ms 容差下减少 19 次误检，在 20 ms 容差下增加两次。即使在 50 ms 容差下，仍比不添加候选多 65 次误检。默认检测保持不变。

### Results / 結果 / Resultados / 结果

Cells show **all matched starts / all false positives / matched repeats out of 24**. Match each variant independently. The no-addition baseline keeps the [10 ms advance](strings-advance.md).

| Tolerance | Added per excerpt | 0 ms | 50 ms | 90 ms |
|---|---:|---|---|---|
| 20 ms | none | 513 / 810 / 5 | — | — |
| 20 ms | 1 | 516 / 827 / 5 | 515 / 828 / 5 | 516 / 827 / 6 |
| 20 ms | 3 | 522 / 861 / 5 | 521 / 862 / 6 | 522 / 861 / 7 |
| 20 ms | 5 | 530 / 893 / 7 | 530 / 893 / 8 | 528 / 895 / 7 |
| 50 ms | none | 1052 / 271 / 13 | — | — |
| 50 ms | 1 | 1055 / 288 / 13 | 1055 / 288 / 13 | 1061 / 282 / 14 |
| 50 ms | 3 | 1063 / 320 / 13 | 1067 / 316 / 14 | 1073 / 310 / 15 |
| 50 ms | 5 | 1068 / 355 / 14 | 1073 / 350 / 15 | 1087 / 336 / 15 |

With five additions and 90 ms spacing, 79 of 100 selected positions changed. At 20 ms one repeat was gained and another lost compared with unrestricted ranking. At 50 ms the change in all matches was +4, +9, +7 and −1 for takes 2191, 2217, 2298 and 2659. The same four recordings informed the ranking choice.

### Replay / 再現 / Reproducción / 复现

Use the [same local WAV/CSV pairs](strings-advance.md). PowerShell, new output path:

```powershell
python onset_string_spacing.py MUSICNET_DIR spacing.json
$env:OSTF_SPACING_REPORT = "spacing.json"
python -m unittest -v test_onset_string_spacing
```

[onset_string_spacing.py](../../../../../../examples/sdk/audio-analysis/onset_string_spacing.py) · onset-string-spacing/1 · offline example, no SDK export, automatic edits or DAW verification.

`study(folder: Path) -> dict` reads pinned 44100 Hz mono audio. Each take contributes five 12-second excerpts in [12,72) seconds. processed and scored are absolute half-open source ranges. Each side excludes 100 ms from scoring. Missing files raise OSError. Invalid identities, bytes, positions or nonfinite ranking evidence raise ValueError.

`select(peaks, start) -> (base, pools)` accepts detector peaks and an absolute passage start. Compare shifted source positions. Keep equality at 2205 and 3969 frames. Without a retained event distanceFrames is null and every weak peak qualifies. Additions do not exclude each other. Ties prefer earlier positions. Cap each trial at the smallest available pool across all three distances. No shortfall occurred here. overall and byTake count substitutions and repeat gains and losses relative to zero spacing. Gap selection uses no labels. No calibrated confidence.
