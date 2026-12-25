# Peak search on recordings / 実録音のピーク探索 / Picos en grabaciones / 录音峰值搜索

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/search-transfer.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/search-transfer.md) [![Español](../../../../../images/nav/lang-es.svg)](search-transfer.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/search-transfer.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/search-transfer.md)


[Audio analysis](README.md) · [5 kHz](octave-boundary.md) · [Octaves](octave-probe.md) · [MusicNet](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Recordings · both limits      native                  candidate
                    n    ±25   outside  missing    ±25   outside  missing
Flute              88     75       12       1       39       4       45
Violin            149     38       52      59        1       5      143
Cello             221     31       20     170        1       2      218
Total             458    144       84     230       41      11      406

Synthetic · within ±25 cents      5 kHz -> 4.5 kHz
center only (144 unique)              0 -> 124
steady candidate                     32 -> 144
enter / leave / brief candidate       0 ->   0    432 deferred
```

### 日本語

探索下限を5 kHzから4.5 kHzに変えたとき、同じ音でどの判定が変わるかを確認する。録音ごとに72秒と84秒から各12秒を読み、中央に連続する3窓を置けて他の音符が重ならない注釈を選んだ。ピアノ2録音には該当なし。実録音の基準は平均律の音符で、実際の演奏周波数とはずれる場合がある。中央窓の推定と、前後の推定を使う候補判定を別々に集計した。新しい帯域で音符の倍音から半ビン以内の成分が除去対象に入った件数も示す。実際の倍音かどうかは未確定で、原音は変更しない。

中央窓の除去周波数リストが135件で変わり、うち追加帯域で倍音に近いピークを検出したのは7件。判定分類の変化はなかった。推定なし230件は原音でも周期検出に至らなかった。合成音では中央窓だけで147 Hzを1オクターブ高く推定した例が拡張後に20件あった。音高変化時は候補を全件保留した。

### English

Compare the same notes as peak search moves from 5 to 4.5 kHz. Use two 12 s excerpts per recording starting at 72 and 84 s. Center three contiguous windows on each annotation and reject overlaps. Neither piano take qualified. Equal-tempered labels can differ from performed pitch. Count the center estimate separately from the candidate requiring neighboring estimates. A removed peak within half a bin of a labeled harmonic in the added band indicates possible overlap only. Source audio stays intact.

Center projection lists changed on 135 notes. Seven centers had possible harmonic overlap. Outcome categories stayed fixed. All 230 missing estimates also lacked a detected period on raw centers. Extended center estimates were an octave high on 20 synthetic 147 Hz trials. Every transition candidate was deferred.

### Español

Se comparan las mismas notas al bajar el límite de 5 a 4,5 kHz. En dos fragmentos de 12 s por grabación desde los segundos 72 y 84, se centran tres ventanas consecutivas en cada nota sin solapamientos. Ninguna nota de piano cumplió el criterio. La referencia temperada puede diferir de la interpretación. Se cuentan por separado la estimación central y la decisión con ventanas vecinas. Un pico eliminado a medio bin o menos de un armónico anotado en la banda añadida indica una posible coincidencia. Se conserva el audio.

Cambiaron 135 listas de frecuencias retiradas y hubo siete posibles coincidencias armónicas. Las categorías no cambiaron. En las 230 ausencias tampoco se detectó período en el centro original. Tras ampliar la búsqueda hubo 20 errores de octava alta a 147 Hz sintéticos. Se aplazaron todas las transiciones.

### 简体中文

对比搜索下限从5降至4.5 kHz时同一音符的判断。每段录音从第72秒和84秒各取12秒。在音符中点放置连续三个窗口，排除重叠标注。两段钢琴录音均无符合条件的音符。平均律标注可能与演奏音高不同。中央估计与结合相邻窗口的候选判断分别计数。新增频段内去除的峰值与标注谐波相距半个频点以内仅表示可能重合。原音不变。

135例中央窗口的去除频率列表有变化，7例可能与谐波重合。判定类别未变。230例无估计结果的原始窗口也未检测到周期。扩大搜索后，147 Hz合成音有20例中央估计高八度。音高变化时全部暂缓判断。

### PowerShell · Windows x64 · Python 3.12.14

[Eight local WAV/CSV pairs and hashes](instruments.md) · [study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_search_transfer.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_search_transfer.py)

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_TRANSFER = Join-Path $env:TEMP "transfer-$([guid]::NewGuid()).json"
$env:OSTF_OCTAVE_PROBE = Join-Path $env:TEMP "probe-$([guid]::NewGuid()).json"
python onset_search_transfer.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_TRANSFER
python onset_octave_probe.py $env:OSTF_OCTAVE_PROBE
python -m unittest test_onset_search_transfer
python -c "import os; from onset_search_transfer import Path,json,check_missing; print(check_missing(Path(os.environ['OSTF_GROWTH_MUSICNET']),json.loads(Path(os.environ['OSTF_TRANSFER']).read_bytes())))"
```

`onset-search-transfer/1` · 44100 Hz mono · A4 440 Hz · 80–700 Hz · ±25 cents. Each `processed` interval spans 3 × 2048 frames. The middle window starts 2048 frames after the first. `requested`, `processed` and `unprocessed` are half-open source ranges. `nearHarmonics` uses center projections in [4500,5000) Hz and ±10.77 Hz (half an FFT bin). Positive `absoluteErrorChangeCents` means worse agreement. Counts run from default to extended. Missing includes abstentions. No calibrated confidence.

The synthetic subset uses [the probe settings](octave-probe.md) for 147 and 294 Hz with interference at 4704 Hz and a second peak one or two bins higher. Each center appears in four contexts. Transitions change octave at window boundaries. No audio export, edits, host integration or SDK export. Missing inputs or existing output raise OSError. Hash, format and range errors raise ValueError.
