# Octave context / 前後の窓とオクターブ判定 / Contexto de octava / 八度判断与相邻窗口

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/octave-context.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/octave-context.md) [![Español](../../../../../images/nav/lang-es.svg)](octave-context.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/octave-context.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/octave-context.md)


[Audio analysis](README.md) · [Review flags / 確認フラグ / Alertas / 复核标记](noise-phase.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
19 flagged centers × 2 neighbor levels × 4 contours = 152 trials
                         neighbors alone      with center check
F0 relative to center    pass wrong defer     pass wrong defer
steady     1 → 1 → 1      27     0    11       27     0    11
down       2 → 1 → 1       0     3    35        0     0    38
up         1 → 1 → 2       0     6    32        0     0    38
briefLow   2 → 1 → 2       0    36     2        0     0    38
```

### 日本語

前回の確認対象19窓を中央に置き、前後の基音振幅を中央と同じ0.02または0.18に設定した。音高一定では、それぞれ8窓と19窓で25セント以内の候補を得た。音高が変わる114条件では、前後だけを参照すると45件で誤って高い候補を選んだ。中央の周波数成分も確認すると114件すべてを保留した。保留は正解に含めない。中央の正解がすべて低い側の選定済み合成例であり、一般的な精度は未評価。元の推定値を保持し、自動編集は行わない。

### English

Each of 19 flagged centers was reused with neighboring fundamental amplitudes 0.02 (same) and 0.18 (strong). At constant pitch, eight and 19 candidates respectively were within 25 cents. Neighbors alone selected the wrong upper candidate in 45 of 114 transitions. The center check deferred all 114. Deferrals are unscored as passes. All selected synthetic centers have the lower candidate as truth. No general accuracy claim or automatic edits.

### Español

Se repitieron 19 centros con amplitud fundamental vecina de 0,02 o 0,18. Con tono constante hubo ocho y 19 aciertos dentro de 25 cents. Los vecinos solos eligieron la octava superior errónea en 45 de 114 transiciones. La comprobación central dejó las 114 sin decidir. No se cuentan como aciertos. En todos los centros sintéticos elegidos la respuesta correcta era la inferior. Sin garantía general ni edición automática.

### 简体中文

复用19个标记窗口，前后基音振幅分别设为0.02或0.18。音高不变时，分别有8个和19个候选误差在25音分以内。仅靠相邻窗口时，114个音高变化条件中有45个错选高八度。加入中央频谱检查后，114个均暂缓判断，不计为正确。所有选中的合成中心窗口都以较低候选为真值，尚未验证一般准确度。无自动编辑。

### Reproduction · Windows x64 · Python 3.12.14

Run with fresh paths in PowerShell. No downloads.

```powershell
python onset_noise_phase.py phase.json
python onset_octave_context.py phase.json context.json
$env:OSTF_OCTAVE_CONTEXT = "context.json"
python -m unittest -v test_onset_octave_context
```

[onset_octave_context.py](../../../../../../examples/sdk/audio-analysis/onset_octave_context.py) · onset-octave-context/1 · offline reference. No SDK export, DAW, device or LLM execution.

`study(report: dict) -> dict` replays flagged onset-noise-phase/1 rows by seed and zero-based row index. The local report supplies selection and synthesis parameters. Each synthetic source has three adjacent mono 44100 Hz windows [0,2048), [2048,4096), [4096,6144). Phase aligns at the center boundaries. Upper interference remains fixed. Neighbor noise uses seed −1 and +1 relative to the center. An incompatible grid or center replay mismatch raises ValueError.

`vote(center,left,right) -> str | None` requires a flagged center and two estimates within 50 cents of each other and exactly one shared center candidate within 50 cents. The result names the sequential (previous) or joint (estimate) candidate. Both estimates remain available.

`evidence(samples,center) -> dict | None` compares Hann-weighted magnitudes at the two estimated frequencies. Invalid length or nonfinite input raises ValueError. A missing flag or negligible magnitude yields null. A separate control omits the lower sinusoid while holding the probe frequencies fixed. It tests spectral contrast only.

`guard(choice,local) -> str | None` defers with no evidence or when the upper candidate conflicts with a lower component at least −40 dB relative to it. This threshold was chosen after inspecting the same fixtures. Null means abstention and is reported as missing. Confidence remains null. The method needs a future window and is untested on recordings.
