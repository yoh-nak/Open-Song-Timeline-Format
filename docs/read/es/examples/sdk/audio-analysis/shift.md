# Onset shift audit / 発音時刻の補正検証 / Ajuste de ataques / 起音偏移核对

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/shift.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/shift.md) [![Español](../../../../../images/nav/lang-es.svg)](shift.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/shift.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/shift.md)


[Audio analysis](README.md) · [Attack timing / 発音時刻 / Tiempo de ataque / 起音时刻](attack.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Repeated starts / 同音再発音 / Repeticiones / 同音再发音
                 kept       lost       gained       after
20 ms     12  →   12         −0          +5      →    17
50 ms     31  →   29         −2          +2      →    31
```

### 日本語

前回とは重ならないピアノ13録音の各12秒で、候補874件を10 ms遅らせた。20 ms以内の一致は11録音で増え、1録音で同数、1録音で減った。50 ms以内の同音再発音は計31件のままだが、2件が入れ替わった。録音2405と2442では、もともと注釈より遅かった候補が許容範囲を超えた。補正前に一致した736組のうち276組で誤差が増えたため、自動適用はしない。

### English

Shift 874 candidates by +10 ms in separate 12-second passages from the same 13 piano recordings. Matches within 20 ms rose on 11 takes, tied on one and fell on one. The 31 repeated starts matched within 50 ms hid two gains and two losses. Already late detections on 2405 and 2442 crossed the tolerance. Of 736 original pairs, 276 worsened. No automatic application.

### Español

Se retrasaron 874 candidatos 10 ms en otros pasajes de 12 segundos de las mismas 13 grabaciones de piano. Los aciertos a 20 ms aumentaron en 11 tomas, se mantuvieron en una y bajaron en otra. Las 31 repeticiones a 50 ms ocultan dos ganancias y dos pérdidas. En 2405 y 2442 dos detecciones ya tardías superaron la tolerancia. Empeoraron 276 de los 736 pares originales. No se aplica automáticamente.

### 简体中文

在同一批 13 段钢琴录音中各取另一个不重叠的 12 秒片段，将 874 个候选延后 10 ms。20 ms 内的匹配在 11 段增加、1 段持平、1 段减少。50 ms 内匹配的同音再发音仍为 31 个，但新增和丢失各两个。录音 2405 和 2442 中原本就偏晚的候选超出容差。原先 736 对中有 276 对误差增大。不自动应用。

### Replay / 再現 / Reproducción / 复现

Use the [same 13 local piano pairs](growth.md). Set OSTF_GROWTH_MUSICNET to their directory for recording tests. Use a new output file.

```sh
python onset_shift.py MUSICNET_DIR shift.json
python -m unittest -v test_onset_shift test_onset_attack
```

[onset_shift.py](../../../../../../examples/sdk/audio-analysis/onset_shift.py) · onset-shift/1 · offline Python example only. No SDK exports or project edits.

`study(folder: Path) -> dict` checks pinned WAV/CSV pairs. Missing files raise OSError. Invalid bytes, duplicate takes and overlapping passages raise ValueError. Choose the first disjoint 12-second block starting at 12 or 24 seconds, excluding the previous attack study and the balanced calibration intervals. Only 2307 and 2358 start at 24 seconds. These passages do not establish performer independence. Score the inner 11.8 seconds at 44100 Hz, mono. Absolute source ranges are half-open. As in attack timing, hold candidates whose flux peak would cross the scoring end (none here).

`audit(row, index) -> dict` compares guarded and midpoint at index 0 (20 ms) or 1 (50 ms). Candidate identity follows ordered position. Merged or reordered frames violate the input contract. For each reference start, original and matchedAfter identify its two matches. shiftedOriginal tracks the original candidate after the shift, newReference shows which annotation it now matches, and originalOfMatch traces the new match back. Missing matches are null. outside tests the original candidate against its original label. kept and reassigned distinguish identical and changed candidate identities. gained, lost and missed count label transitions. A lost label can still have an eligible candidate assigned elsewhere. Repeated starts follow the [same-pitch annotation rule](../../../../../../examples/sdk/audio-analysis/onset_harmonics.py).

| tolerance | original | shifted | gained | lost | lost within tolerance | reassigned |
|---|---:|---:|---:|---:|---:|---:|
| 20 ms | 403 | 466 | 115 | 52 | 1 | 0 |
| 50 ms | 736 | 760 | 47 | 23 | 9 | 3 |

934 distinct reference starts include 50 repeats. For the original 736 pairs, median absolute error fell from 790.5 to 658 frames. 460 improved, 276 worsened and 16 went beyond 50 ms. Both lost repeats exceeded 2205 frames.

| take | reference frame | original error (frames) | shifted error (frames) |
|---|---:|---:|---:|
| 2405 | 593374 | +2047 | +2488 |
| 2442 | 595934 | +2133 | +2574 |
