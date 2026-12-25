# False positives / 誤検出の内訳 / Falsos positivos / 误检分类

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-audit.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-audit.md) [![Español](../../../../../images/nav/lang-es.svg)](string-audit.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-audit.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-audit.md)


[Audio analysis](README.md) · [Detection / 検出条件 / Detección / 检测条件](string-gate.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
height ≥ 90% · 24 × 12 s · 77 additions
20 ms    16 matched  +  17 (20,50] ms  +  44 inside notes beyond 50 ms
50 ms    25 matched  +   8 competing   +  44 inside notes beyond 50 ms
         52 unmatched additions + 5 displaced originals = 57 extra false positives
```

### 日本語

弦楽器4録音の発音注釈と追加候補を一対一で照合した。20 ms判定では誤検出61件のうち44件が最寄りの発音から50 msを超えて離れた持続音内にあった。50 ms判定では追加候補のうち52件が一致せず、元の候補5件も一致を失った。20 ms判定で音量が安定していたのは誤検出61件中42件、一致16件中12件。安定した候補を一律に除外すると正しい一致も失う。注釈との位置関係だけで原因は確定できない。既定の検出処理は維持した。

### English

One-to-one scoring on four string recordings placed 44 of 61 extra false positives at 20 ms within sounding notes over 50 ms from the nearest scored start. At 50 ms, 52 additions missed and five originals lost their matches. At 20 ms, level was steady for 42 of 61 misses and 12 of 16 matches. Rejecting steady peaks would lose valid matches. Annotation proximity cannot establish cause. Defaults are unchanged.

### Español

Al emparejar uno a uno los ataques de cuatro grabaciones de cuerda con tolerancia de 20 ms, 44 de los 61 falsos positivos adicionales cayeron en notas sostenidas a más de 50 ms del inicio evaluado más próximo. A 50 ms fallaron 52 candidatos nuevos y cinco originales perdieron su pareja. A 20 ms el nivel fue estable en 42 de 61 fallos y 12 de 16 aciertos. Descartar esos picos eliminaría aciertos. La distancia no demuestra la causa. Se mantiene la detección predeterminada.

### 简体中文

对四段弦乐录音进行一对一匹配。20 ms 容差下新增的 61 次误检中，44 次位于持续音内，距最近的计分起音超过 50 ms。50 ms 容差下，52 个新增候选未匹配，另有 5 个原候选失去匹配。20 ms 下，61 次误检中有 42 次电平平稳，16 次匹配中也有 12 次平稳。排除所有平稳候选会损失正确匹配。注释距离无法证明原因。默认检测保持不变。

### Reproduction · Windows x64 · Python 3.12.14

Use the [four local WAV/CSV pairs](strings-advance.md) and a new output path in PowerShell.

```powershell
python onset_string_audit.py MUSICNET_DIR audit.json
$env:OSTF_AUDIT_REPORT = "audit.json"
python -m unittest -v test_onset_string_audit
```

[onset_string_audit.py](../../../../../../examples/sdk/audio-analysis/onset_string_audit.py) · onset-string-audit/1 · offline example only. No SDK export, automatic edits, DAW test or calibrated confidence.

`study(folder: Path) -> dict` runs onset-string-gate/1 before labeling. Mono 44100 Hz, half-open source frames, 100 ms scoring margin per side. The same 24 excerpts serve both studies. The tail group includes 11 cello excerpts out of 12. No independent accuracy claim.

`context(frame, labels, notes, level) -> dict` reports candidate minus nearest scored start in frames (earlier wins ties, null if none), active [start,end,pitch] notes including boundary overlaps, and eight 10 ms RMS windows centered as a group on the candidate. Compare final three versus first three median RMS levels. Rising ≥3 dB, decaying ≤−3 dB, otherwise steady unless quiet.

`audit(row, name, index, contexts) -> dict` compares fixed, height, rebound or both with none at index 0 (882 frames) or 1 (2205). Join entries to contexts by frame within each excerpt. Before and after hold matched reference frames or null. Unmatched peaks are classified in order by competing start within tolerance, remaining distance ≤50 ms, active note, or outside any note. Reason totals cover unmatched additions only. Net extra false positives add displaced originals and subtract recovered originals. Reassignment between starts leaves the count unchanged. Invalid additive sets or inconsistent totals raise ValueError. File errors raise OSError.
