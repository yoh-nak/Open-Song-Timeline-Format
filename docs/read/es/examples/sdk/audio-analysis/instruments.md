# Instrument timing / 楽器別の発音時刻 / Tiempo por instrumento / 分乐器起音时间

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/instruments.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/instruments.md) [![Español](../../../../../images/nav/lang-es.svg)](instruments.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/instruments.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/instruments.md)


[Audio analysis](README.md) · [Attack timing / 発音時刻 / Tiempo de ataque / 起音时刻](attack.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
+10 ms delay · change in matches within 20 ms
10 ms 遅延時の一致数の増減 / Cambio de aciertos / 匹配数变化
                   −10        0   +4
Piano                         |████  +4
Flute                       ██|      −2
Violin              ██████████|     −10
Cello                 ████████|      −8
```

### 日本語

独奏4楽器を各2録音、1録音につき12秒ずつ2区間で比較した。表の数は注釈と一致した発音数。10 ms遅らせるとピアノの20 ms以内の一致は計4件増えたが、録音2302では4件減り、2358では8件増えた。弦楽器の結果を見て追加した10 ms早める試験では、チェロで13件増えた。同じ素材での探索結果なので、楽器名による自動補正には使わない。

### English

Compare two recordings per solo instrument and two 12-second excerpts per recording. Tables count matches to annotations. Delaying piano by 10 ms gained four matches within 20 ms overall but lost four on 2302 and gained eight on 2358. Advancing by 10 ms gained 13 on cello. This exploratory alternative was added after inspecting the string results. No instrument-based correction is applied.

### Español

Se compararon dos grabaciones por instrumento solista y dos fragmentos de 12 segundos por grabación. La tabla cuenta coincidencias con las anotaciones. Retrasar el piano 10 ms añadió cuatro aciertos a 20 ms en total, con cuatro menos en 2302 y ocho más en 2358. Adelantar 10 ms añadió 13 en violonchelo. Esta alternativa se exploró tras observar los resultados de las cuerdas. No se aplica corrección automática por instrumento.

### 简体中文

每种独奏乐器选两段录音，每段取两个 12 秒片段。表中为匹配标注的起音数。钢琴延后 10 ms 后，20 ms 内的匹配共增加 4 次，但录音 2302 减少 4 次，2358 增加 8 次。看到弦乐结果后追加了提前 10 ms 的探索性比较，大提琴增加 13 次。未按乐器名称自动校正。

### Measurements / 測定値 / Mediciones / 测量结果

Entries show matches within **20 ms / 50 ms** after independent one-to-one matching. Positive shifts are later. Same detections across each row.

| Instrument | References | Detections | Original | +10 ms | −10 ms¹ | +20 ms | Attack estimate |
|---|---:|---:|---|---|---|---|---|
| Piano | 413 | 253 | 112 / 209 | 116 / 209 | 93 / 203 | 113 / 209 | 118 / 208 |
| Flute | 157 | 187 | 67 / 124 | 65 / 123 | 70 / 120 | 49 / 119 | 59 / 116 |
| Violin | 261 | 271 | 88 / 191 | 78 / 174 | 91 / 200 | 70 / 156 | 80 / 176 |
| Cello | 301 | 256 | 64 / 173 | 56 / 161 | 77 / 191 | 43 / 139 | 46 / 159 |

¹ Exploratory. Original is the guarded candidate, 882 frames before the flux peak. One piano and one violin candidate stayed at the left scoring boundary for the advance. No right-boundary holds. For the original 50 ms pairs, median absolute errors in frames for original / +10 ms / −10 ms were piano 840 / 779 / 1013, flute 811 / 828 / 794, violin 992 / 1113 / 905 and cello 1130 / 1437 / 977. Fixed pairs retain errors outside the original tolerance. The two passages of a take are not independent recordings. Both flute takes share a source credit. Recording, repertoire and annotation differences can affect the comparison.

### Replay / 再現 / Reproducción / 复现

Use local pinned WAV and CSV pairs from [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json), [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json), [transients.json](../../../../../../examples/sdk/audio-analysis/transients.json) and [balanced.json](../../../../../../examples/sdk/audio-analysis/balanced.json). Piano 2302 and 2358, flute 2203 and 2204, violin 2191 and 2659, cello 2298 and 2217. Set OSTF_GROWTH_MUSICNET to their directory for recording tests. The attack regression also uses the [13 piano pairs](growth.md). Use a new output file.

```sh
python onset_instruments.py MUSICNET_DIR instrument-timing.json
python -m unittest -v test_onset_instruments test_onset_attack
```

[onset_instruments.py](../../../../../../examples/sdk/audio-analysis/onset_instruments.py) · onset-instruments/1 · offline Python reference only. No SDK export, DAW verification or automatic edits.

`study(folder: Path) -> dict` reads mono 44100 Hz PCM. Each recording uses [72,84) and [84,96) seconds, scoring the inner 11.8 seconds. processed and scored are half-open absolute source frame ranges. Missing files raise OSError. Incorrect hashes, identity, program, layout or event ordering raise ValueError. recordings preserves source manifests, pairs and candidates. instruments groups combined, byTake and byStart. guarded, midpoint, advance, fluxPeak and attack correspond to the five result columns. gainedStarts and lostStarts compare reference positions within a passage. gained and lost refer to repeated starts. fixed50 reports original pair errors. Undefined medians are null. No calibrated confidence is inferred.
