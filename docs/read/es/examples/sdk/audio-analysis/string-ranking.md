# Weak string peaks / 弦楽器の弱いピーク / Picos débiles de cuerda / 弦乐弱峰

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-ranking.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-ranking.md) [![Español](../../../../../images/nav/lang-es.svg)](string-ranking.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-ranking.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-ranking.md)


[Audio analysis](README.md) · [Misses / 取りこぼし / Omisiones / 漏检](string-misses.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
1,994 below-threshold peaks · 20 excerpts
   ├─ 1 per excerpt →  20 additions
   ├─ 3 per excerpt →  60 additions
   └─ 5 per excerpt → 100 additions
                       17 more matches + 83 more false positives (flux, 20 ms)
```

### 日本語

ヴァイオリンとチェロの各12秒区間で追加件数をそろえ、閾値に対する強さ、スペクトル変化量、音量の戻り、3指標の順位合計を比較した。各5件を変化量で選ぶと、20 ms以内の同音再発音は24件中5件から7件になった。追加で拾えた2件はどちらもヴァイオリンで、全発音の余分な検出は83件増えた。自動適用はしない。

### English

Compare relative height, spectral flux, level rebound and rank sum with equal additions per 12-second violin or cello excerpt. Five flux picks per excerpt raised repeated starts matched within 20 ms from 5 to 7 of 24. Both gains were violin. False positives across all starts rose by 83. No automatic edits.

### Español

Se comparan altura relativa, flujo espectral, recuperación del nivel y suma de rangos con igual número de candidatos por fragmento de 12 segundos. Al añadir cinco por flujo, las repeticiones a 20 ms pasaron de 5 a 7 de 24. Ambas ganancias fueron de violín. Hubo 83 falsos positivos adicionales entre todos los ataques. Sin edición automática.

### 简体中文

每个 12 秒的小提琴或大提琴片段增加相同数量的候选，比较相对峰高、频谱通量、电平回升和排名之和。按频谱通量每段增加 5 个候选后，24 次同音再发音在 20 ms 内的匹配从 5 次增至 7 次，新增两次均为小提琴。全部起音的误检增加了 83 次。不自动编辑。

### Results / 結果 / Resultados / 结果

Cells show changes in **matched repeats / all matched starts / all false positives** after one-to-one rematching. No previously matched repeat was lost in these trials. The baseline retains the [10 ms advance](strings-advance.md). At 20 ms it matched 5 repeats and 513 total starts with 810 false positives. At 50 ms it matched 13 and 1052 with 271 false positives.

| ms | added per excerpt | height | flux | rebound | rankSum |
|---:|---:|---|---|---|---|
| 20 | 1 | 0 / 7 / 13 | 0 / 3 / 17 | 0 / 2 / 18 | 0 / 4 / 16 |
| 20 | 3 | 0 / 10 / 50 | 0 / 9 / 51 | 0 / 10 / 50 | 1 / 10 / 50 |
| 20 | 5 | 0 / 17 / 83 | 2 / 17 / 83 | 0 / 12 / 88 | 1 / 17 / 83 |
| 50 | 1 | 0 / 3 / 17 | 0 / 3 / 17 | 0 / 3 / 17 | 0 / 4 / 16 |
| 50 | 3 | 1 / 16 / 44 | 0 / 11 / 49 | 0 / 11 / 49 | 1 / 13 / 47 |
| 50 | 5 | 1 / 23 / 77 | 1 / 16 / 84 | 0 / 18 / 82 | 1 / 21 / 79 |

### Replay / 再現 / Reproducción / 复现

Use the [same four local WAV/CSV pairs](strings-advance.md). Use a new output path in PowerShell.

```powershell
python onset_string_ranking.py MUSICNET_DIR ranking.json
$env:OSTF_RANKING_REPORT = "ranking.json"
python -m unittest -v test_onset_string_ranking
```

[onset_string_ranking.py](../../../../../../examples/sdk/audio-analysis/onset_string_ranking.py) · onset-string-ranking/1 · offline Python example only. No SDK export or DAW verification.

`study(folder: Path) -> dict` reads 44100 Hz mono PCM. Five 12-second excerpts per take span [12,72) seconds, with 100 ms margins excluded per side. processed and scored are half-open source frame ranges. Missing inputs raise OSError. Invalid identities or bytes raise ValueError. overall and byTake compare results on reused excerpts, without independent validation on new recordings.

`rank(peaks, start) -> (base, count, ordered)` accepts [detector peaks](../../../../../../examples/sdk/audio-analysis/onset_repeat.py) and an absolute passage start. Only below-threshold peaks enter the pool. All methods preserve kept events. position advances frame by 441 samples unless that would cross the scoring boundary. The first three orders prefer high flux divided by the local threshold, high log-magnitude spectral flux, or high post-dip RMS divided by minimum RMS (floor 1e−6). rankSum prefers low sums of zero-based positions across those three lists. Ties prefer earlier source frames. Each list returns at most five entries. All trials use the same available count when the pool is short. Duplicate positions, invalid scored frames or nonfinite ranking evidence raise ValueError. No annotation enters ranking. Scores are descriptive and are not calibrated confidence.
