# Adjacent-note validation / 隣接音の検証 / Validación de notas contiguas / 相邻音符验证

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/boundary-validation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/boundary-validation.md) [![Español](../../../../../images/nav/lang-es.svg)](boundary-validation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/boundary-validation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/boundary-validation.md)


[Audio analysis](README.md) · [Pitch offsets / 音高差 / Desviaciones / 音高偏差](signed-offsets.md) · [Original cases](period-harmonics.md) · [Period comparison](period-context.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Take     centers missing added detected missed false clear unavailable
2191       115      61     0       0       0     0     0      0
2659       110      23     0       0       0     0     0      0
2298       171     120     3       0       0     1     2      0
2217       175     139     5       0       2     0     2      1
12 s       571     343     8       0       2     1     4      1
36 s       571     343     8       0       2     1     5      0
```

### 日本語

前回と同じ4録音の別区間で、確認対象を選ぶ条件を固定して検証した。表は中央窓の数、既定で推定なし、再試行で追加された件数、注釈から外れた候補の検出、見逃し、注釈と一致した候補の誤検出、正しく印を付けなかった件数、判定不能の順。バイオリンには照合対象となる追加候補がなく、検出性能は評価できない。

12秒の区切りをまたぐ1件は、同じ36秒の選択範囲で再確認した。見逃し2件の差は−31.4、−32.3セントで、前回の100セント超の事例とは離れ方が異なる。誤検出1件は直前も同じMIDI 62で、対象との差は−8.4セント。今回の条件を自動適用しない。注釈は平均律の基準で、演奏の実測音高とはずれる可能性がある。

### English

The same four takes supply separate intervals for a fixed review rule. Columns count centers, missing defaults, additions, flagged errors, missed errors, false flags on matches, unflagged matches and unavailable cases. Neither violin take supplied an addition, so violin detection rates are undefined.

Rechecked one case crossing a 12 s cut within the same 36 s selection. Misses were −31.4 and −32.3 cents, much smaller than the original deviations over 100 cents. The false flag was −8.4 cents with MIDI 62 repeated. No automatic application. Labels are nominal pitches and may differ from the performance.

### Español

Se evaluó la regla fija en otros intervalos de las mismas cuatro grabaciones. Las columnas cuentan centros, ausencias iniciales, estimaciones añadidas, errores detectados, errores omitidos, falsas alarmas sobre aciertos, aciertos sin marcar y casos no evaluables. Sin estimaciones añadidas en violín, no se pueden calcular sus tasas de detección.

Se revisó un caso que cruzaba el corte de 12 s dentro de los mismos 36 s. Las omisiones fueron de −31,4 y −32,3 cents, menores que los desvíos iniciales de más de 100 cents. La falsa alarma correspondió a −8,4 cents al repetirse MIDI 62. Sin aplicación automática. La anotación nominal puede diferir de la interpretación.

### 简体中文

在同一组4段录音的不同区间验证固定的复核条件。各列依次统计中央窗口、默认无估计、新增估计、标记的偏差、漏报、命中却误标、命中未标及无法判定。两段小提琴录音均无新增候选，无法评价小提琴检出率。

一个跨越12秒分界的候选在同一36秒选区内复核。两例漏报偏差为−31.4和−32.3音分，小于先前超过100音分的偏差。误报例为连续MIDI 62，偏差−8.4音分。不自动应用。平均律标注可能与演奏实际音高不同。

### PowerShell · Windows x64 · Python 3.12.14

Use the four pinned local MusicNet WAV and CSV pairs for violin 2191 and 2659 and cello 2298 and 2217. Set `OSTF_GROWTH_MUSICNET` to their directory and `OSTF_PERIOD_CONTEXT` to the [earlier report](period-context.md) for the disjointness test.

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_BOUNDARY_VALIDATION = Join-Path $env:TEMP "validation-$([guid]::NewGuid()).json"
python onset_boundary_validation.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_BOUNDARY_VALIDATION
python -m unittest test_onset_boundary_validation
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_boundary_validation.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_boundary_validation.py) · [Original flag](../../../../../../examples/sdk/audio-analysis/onset_period_harmonics.py)

`onset-boundary-validation/1` · 44100 Hz mono · 2048 frames per window. Three 12 s excerpts per take cover [36,72) s between the earlier [12,36) and [72,96) s. Each excerpt binds source hashes and absolute half-open frame ranges. Unprocessed ranges exclude the union of all read windows. Criteria fixed at commit `6c0a06730551e696f1fa98ed282f0e4308a1402c` for the adjacent-note rule. Apply it only to new estimates passing both checks. A contiguous neighbor must cover the full outer window and match the candidate within 25 cents, with its measured dominant within 50 cents. Count both sides as one flag. A missing outer window yields unavailable. Target labels are used for evaluation at ±25 cents. No calibrated confidence. Input mismatch, overlap or changed replay raises ValueError. Missing files and existing output raise OSError. Offline example only. No DAW, SDK export or automatic edit.

`totals` counts 12 s excerpts. `continuousTotals` retries unavailable contexts inside the selected 36 s only. The center estimate must remain identical. `selections` contains the union-based gap map after this second pass. Clip results retain the first pass, with `continuousAudit` and `continuousClass` only where additional context was used.
