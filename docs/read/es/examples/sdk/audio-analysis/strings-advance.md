# String onset timing / 弦楽器の発音時刻 / Ataques de cuerda / 弦乐起音时间

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/strings-advance.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/strings-advance.md) [![Español](../../../../../images/nav/lang-es.svg)](strings-advance.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/strings-advance.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/strings-advance.md)


[Audio analysis](README.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
20 ms matches / 一致数 / Aciertos / 匹配数
                 original     −10 ms       change (█ = 2)
Violin  2191                                +22 ███████████
        2659                                 +4 ██
        total       229        255          +26
Cello   2298                                +44 ██████████████████████
        2217                                +11 █████▌
        total       203        258          +55
```

### 日本語

ヴァイオリンとチェロ各2録音で、前回とは別の20区間を測定した。発音候補を10 ms早めると、20 ms以内の一致は全録音で増えた。同音再発音24件では2件を拾い、1件を失った。失った録音2659の注釈位置は2,549,214フレーム。誤差は−604から−1,045フレームになり、±882フレームの範囲を外れた。元の対応を固定した984組のうち351組で誤差が増えたため、自動適用はしない。

### English

On 20 separate excerpts from two violin and two cello recordings, a 10 ms advance increased 20 ms matches on all four takes. Among 24 repeated starts it gained two and lost one. On take 2659 at reference frame 2,549,214 the error changed from −604 to −1,045 frames, outside ±882. Errors increased on 351 of 984 original pairs. No automatic correction is applied.

### Español

En otros 20 fragmentos de dos grabaciones de violín y dos de violonchelo, adelantar 10 ms aumentó los aciertos a 20 ms en las cuatro tomas. Entre 24 repeticiones se ganaron dos y se perdió una. En la toma 2659, posición 2 549 214, el error pasó de −604 a −1045 fotogramas, fuera de ±882. El error aumentó en 351 de los 984 pares originales. No se aplica corrección automática.

### 简体中文

对两段小提琴和两段大提琴录音另选 20 个片段，提前 10 ms 后，四段录音在 20 ms 内的匹配均增加。24 次同音再发音新增两次匹配，丢失一次。录音 2659 的标注帧 2,549,214 处，误差从 −604 帧变为 −1,045 帧，超出 ±882 帧。原有 984 对中有 351 对误差增大。不自动应用。

| Tolerance | Violin | Cello | Total | Repeats |
|---|---|---|---|---|
| 20 ms | 229 → 255 | 203 → 258 | 432 → 513 | 4 → 5 of 24 |
| 50 ms | 484 → 522 | 500 → 530 | 984 → 1052 | 13 → 13 of 24 |

Of 1,323 candidates, two stayed at the left scoring boundary. For the original 984 pairs within 50 ms, absolute error improved on 632, worsened on 351 and stayed unchanged on one. The median fell from 987 to 830.5 frames. Twenty-six pairs moved outside 50 ms. Both repeat gains and the loss came from take 2659. Only five repeat labels were cello. These are additional excerpts of the same four takes, not new performers.

### Replay / 再現 / Reproducción / 复现

Use the local WAV/CSV pairs for 2191 and 2298 in [musicnet.json](../../../../../../examples/sdk/audio-analysis/musicnet.json) and 2659 and 2217 in [strings.json](../../../../../../examples/sdk/audio-analysis/strings.json). Keep audio outside the repository. From this directory in PowerShell, use a fresh output path.

```powershell
python onset_strings.py MUSICNET_DIR strings-report.json
$env:OSTF_STRING_REPORT = "strings-report.json"
python -m unittest -v test_onset_strings
```

[onset_strings.py](../../../../../../examples/sdk/audio-analysis/onset_strings.py) · onset-strings/1 · offline Python reference only. No SDK exports or automatic edits.

`study(folder: Path) -> dict` reads pinned 44100 Hz mono PCM. Five contiguous 12-second passages per take cover [12,72) seconds. The [previous comparison](instruments.md) used [72,96). Each excerpt is processed separately, scoring the inner 11.8 seconds. processed and scored are half-open source frame ranges. Keep the original candidate if subtracting 441 frames would move it before the scoring interval. Missing files raise OSError. Invalid identity, bytes, layout or event order raise ValueError.

`changes(row, index) -> dict` compares the guarded and advance assignments at 20 ms (0) or 50 ms (1). The [assignment audit](shift.md) tracks reference starts and candidate identity separately. Each signed error is detection minus reference in frames. originalErrorFrames uses the original match, shiftedOriginalErrorFrames follows that candidate after the advance, and matchedAfterErrorFrames uses the new match. Unavailable errors are null. lossReason distinguishes a shifted candidate outside tolerance from an eligible candidate assigned elsewhere. The [repeat rule](../../../../../../examples/sdk/audio-analysis/onset_harmonics.py) requires the immediately preceding onset group to share a pitch with a gap from −50 through +100 ms. These are annotated starts, not isolated notes inferred from the waveform.

overall and instruments report independent rematching and fixed50 errors for original pairs, including those now outside tolerance. scores[].advance.gained and lost count repeat starts only. changes.allStarts covers every reference. Negative signed errors are early. No calibrated confidence, listening test or DAW validation.
