# Skipping weak peaks / 弱い候補の見送り / Omitir picos débiles / 跳过弱峰

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-gate.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-gate.md) [![Español](../../../../../images/nav/lang-es.svg)](string-gate.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-gate.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-gate.md)


[Audio analysis](README.md) · [Spacing / 発音間隔 / Intervalos / 起音间隔](string-spacing.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
24 excerpts · 20 ms · changes relative to no additions
                  added     more matches   more false positives
fixed              120          25                 95
height              77          16                 61
rebound             84          16                 68
both                58          10                 48
```

### 日本語

既存の発音候補から50 ms以上離れた弱いピークをスペクトル変化量の順に最大5件選び、条件を満たさない候補は補充せずに見送る。検出閾値の90%以上を条件にすると、各区間5件の固定方式に比べて20 ms以内の一致は9件減り、余分な検出は34件減った。両方式で新たに拾えた同音再発音はチェロ録音2298の1件だけだった。追加なしに比べると誤検出は61件増えたため、既定の処理は維持した。

### English

Take up to five weak spectral flux peaks at least 50 ms from retained events. Do not refill skipped slots. Requiring at least 90% of the local threshold lost nine matches and removed 34 false positives at 20 ms versus five fixed additions per excerpt. Both methods gained only one repeat, on cello take 2298. The height rule added 61 false positives over no additions. Defaults remain unchanged.

### Español

Se eligen hasta cinco picos débiles de flujo espectral a 50 ms o más de los eventos conservados. No se rellenan los huecos. Exigir el 90 % del umbral local perdió nueve aciertos y eliminó 34 falsos positivos a 20 ms frente a cinco adiciones fijas por fragmento. Ambos métodos ganaron una sola repetición en la toma 2298 de violonchelo. El criterio de altura añadió 61 falsos positivos frente a no añadir candidatos. Se mantiene el detector predeterminado.

### 简体中文

按频谱通量在距已有起音至少 50 ms 的弱峰中选出前五个，不补入被跳过的候选。要求达到局部阈值的 90% 后，与每段固定新增五个相比，20 ms 内减少九次匹配和 34 次误检。两种方法都只多匹配一次同音再发音，来自大提琴录音 2298。与不新增相比，峰高筛选多出 61 次误检。默认检测不变。

### Measurements / 測定値 / Mediciones / 测量结果

Cells are **matched starts / false positives / matched repeats**. All 18 repeats are included in the full comparison. Matches are recomputed one-to-one. The gain in both fixed and height at both tolerances is source frame 4345822 on take 2298. No repeat was lost relative to none.

| Method | Added | Empty excerpts | 20 ms | 50 ms |
|---|---:|---:|---|---|
| none | 0 | 24 | 489 / 984 / 3 | 1012 / 461 / 9 |
| fixed | 120 | 0 | 514 / 1079 / 4 | 1040 / 553 / 10 |
| height | 77 | 1 | 505 / 1045 / 4 | 1032 / 518 / 10 |
| rebound | 84 | 0 | 505 / 1052 / 3 | 1031 / 526 / 9 |
| both | 58 | 2 | 499 / 1032 / 3 | 1028 / 503 / 9 |

All passages exclude the earlier spacing study at [12,72) seconds. These are the same four recordings. The balanced group uses [0,12), [72,84), [84,96) on each take, including earlier timing studies. The tail group uses complete 12-second blocks from 96 s onward, one from 2659, four from 2298 and seven from 2217. Eleven of twelve tail excerpts are cello. There were 12 repeat labels in balanced and six in tail. Only tail gained a repeat.

### Replay / 再現 / Reproducción / 复现

Use the [four local WAV/CSV pairs](strings-advance.md). PowerShell, new output path:

```powershell
python onset_string_gate.py MUSICNET_DIR gate.json
$env:OSTF_GATE_REPORT = "gate.json"
python -m unittest -v test_onset_string_gate
```

[onset_string_gate.py](../../../../../../examples/sdk/audio-analysis/onset_string_gate.py) · onset-string-gate/1 · offline Python example only. No SDK export, DAW verification or automatic edits.

`proposals(peaks, start) -> (base, top, added)` uses the existing 10 ms advance with boundary holds. Each method preserves base. fixed takes the top five available after the 50 ms distance filter. height requires flux divided by the detector threshold ≥0.90. rebound requires post-dip to minimum RMS ratio ≥1.5 with a 1e−6 denominator floor. both requires both tests. These are experimental cutoffs. Per-candidate pass flags explain exclusions. Confidence remains null. Labels enter scoring only.

`study(folder: Path) -> dict` reads pinned mono 44100 Hz PCM. processed and scored are half-open source frame ranges with 100 ms excluded per side for scoring. overall, groups and byTake report changes relative to none. Missing files raise OSError. Invalid identities, bytes or scored peak positions raise ValueError.
