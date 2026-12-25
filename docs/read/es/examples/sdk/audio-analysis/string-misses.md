# Repeated string starts / 弦楽器の同音再発音 / Repeticiones de cuerda / 弦乐同音再发音

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-misses.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-misses.md) [![Español](../../../../../images/nav/lang-es.svg)](string-misses.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-misses.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-misses.md)


[Audio analysis](README.md) · [Original comparison / 元の比較 / Comparación original / 原始比较](strings-advance.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
24 annotated repeats · 20 ms tolerance · 10 ms advance
├─ 5 matched
└─ 19 missed
   ├─ 11 rejected within 20 ms
   │  ├─ 9 below threshold
   │  └─ 2 minimum spacing
   ├─ 6 unassigned detections 20–100 ms away
   └─ 2 only rejected peaks 20–100 ms away
```

### 日本語

ヴァイオリンとチェロ4録音の20区間で、10 ms早めた後の同音再発音を調べた。20 ms以内で一致しなかった19件のうち、11件には範囲内に除外された候補があった。6件は範囲外に未割り当ての検出があり、2件は範囲外に除外されたピークだけがあった。近くのピークが同じ音符に由来するかは不明。閾値未満の候補をすべて戻すと9件を拾えたが、全発音で余分な検出が1,697件増えたため、既定の判定は変更しない。

### English

After advancing by 10 ms, 19 of 24 repeated starts missed the 20 ms tolerance across 20 violin and cello excerpts. Eleven had rejected candidates inside tolerance, six had unassigned detections just outside and two had only more distant rejected peaks. Proximity does not identify the note. Restoring all below-threshold candidates gained nine repeats but added 1,697 false positives across all starts. Defaults remain unchanged.

### Español

Tras adelantar 10 ms, 19 de 24 repeticiones quedaron sin coincidencia a 20 ms en 20 fragmentos de violín y violonchelo. Once tenían candidatos rechazados dentro del margen, seis tenían detecciones sin asignar fuera y dos solo picos rechazados más lejanos. La proximidad no identifica la nota. Recuperar todos los candidatos bajo el umbral añadió nueve repeticiones y 1697 falsos positivos en el conjunto de ataques. No cambia la detección predeterminada.

### 简体中文

在小提琴和大提琴的 20 个片段中，提前 10 ms 后，24 次同音再发音有 19 次未在 20 ms 内匹配。11 次在容差内有被排除的候选，6 次在容差外有未分配的检测，2 次只有较远的被排除峰。距离近不能证明属于同一音符。恢复所有低于阈值的候选可多匹配 9 次同音再发音，但全部起音的误检增加了 1697 次。默认检测不变。

### Replay / 再現 / Reproducción / 复现

Use the [same four pinned WAV/CSV pairs](strings-advance.md). From this directory in PowerShell use a new output path.

```powershell
python onset_string_misses.py MUSICNET_DIR misses.json
$env:OSTF_MISS_REPORT = "misses.json"
python -m unittest -v test_onset_string_misses
```

[onset_string_misses.py](../../../../../../examples/sdk/audio-analysis/onset_string_misses.py) · onset-string-misses/1 · offline example only. No SDK export, DAW verification or automatic edits.

`study(folder: Path) -> dict` processes mono 44100 Hz PCM in five 12-second excerpts per recording from 12 to 72 seconds, scoring the inner 11.8 seconds. Ranges are half-open absolute source frames. Missing files raise OSError. Invalid identities, bytes, peak stages or duplicate positions raise ValueError.

`trace(frame, peaks, score) -> dict` examines scored local maxima within ±4410 frames of an annotated repeat. frame in each peak is the original candidate, peak is the flux maximum and position is the candidate after the 441-frame advance with the left boundary hold. errorFrames is position minus reference. Reasons in priority order are matched, competing-start, rejected, timing-candidate, occupied-neighbor, distant-rejection and no-local-peak. The last applies only within the scored search radius. All nearby stages and assignments remain visible. No calibrated confidence is inferred.

Each diagnostic row below independently adds a single class to advance, or all excluded peaks together. Every variant rematches all starts one-to-one. No downstream filter is rerun. Counts across variants can overlap. FP covers all starts. The second column in each pair uses 50 ms instead of 20 ms.

| Variant | Repeats matched (20 / 50 ms) | FP (20 / 50 ms) |
|---|---:|---:|
| advance | 5 / 13 | 810 / 271 |
| below-threshold | 14 / 23 | 2507 / 1981 |
| spacing | 7 / 13 | 1285 / 780 |
| persistence | 5 / 15 | 853 / 303 |
| harmonics | 5 / 13 | 812 / 273 |
| allPeaks | 16 / 24 | 3032 / 2584 |

At 50 ms all 11 misses had rejected peaks within tolerance. Nine had only below-threshold peaks, one only a persistence rejection and one both. repeatsGainedVsAdvance, repeatsLostVsAdvance and extraFpVsAdvance compare with advance. The inherited gained and lost fields compare with guarded. The annotations are used only to evaluate results.
