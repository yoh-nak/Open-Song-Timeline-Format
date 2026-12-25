# Harmonic changes / 倍音の変化 / Cambios armónicos / 谐波变化

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-harmonics.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-harmonics.md) [![Español](../../../../../images/nav/lang-es.svg)](string-harmonics.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-harmonics.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-harmonics.md)


[Audio analysis](README.md) · [Audit / 誤検出 / Auditoría / 误检](string-audit.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
                    −40 ms   −20 ms   candidate   +20 ms   +40 ms
dominant frequency     f1       f2        |          f3       f4
                    geometric mean    →           geometric mean
```

|20 ms · height|n|Missing dominant|No common multiple|Continuous|Pitch change|Median absolute shift (cents)|
|---|---:|---:|---:|---:|---:|---:|
|matched|16|10|1|2|3|62.4 (6)|
|inside-note|44|25|8|1|10|111.1 (19)|
|within-50ms|17|10|3|0|4|550.9 (7)|

### 日本語

弦楽器4録音の24区間で、追加した77候補の前後を比較した。45件は4窓のいずれかで主ピークを取得できず、12件は全窓に共通する倍音次数がなかった。倍音が連続した3件のうち2件は発音注釈に一致したため、連続性による除外は行わない。表の中央値は主ピークが4窓すべてで得られた件数（括弧内）に限る。主ピークの交代でも値が動くため、演奏音高の変化とは断定できない。

### English

Among 77 additions in 24 excerpts from four string recordings, 45 lacked a usable dominant peak in at least one window and 12 lacked a shared harmonic order. Two of three continuous candidates matched starts. No veto was applied. Medians use only complete sets of four dominant peaks (counts in parentheses). A switch between partials can shift the dominant peak without a note change.

### Español

De 77 candidatos en 24 fragmentos de cuatro grabaciones de cuerda, 45 carecían de pico dominante válido en alguna ventana y 12 de un orden armónico común. Dos de los tres casos continuos coincidieron con ataques. No se descartaron candidatos. Las medianas solo incluyen conjuntos completos de cuatro picos (cantidad entre paréntesis). Puede cambiar el parcial dominante sin cambiar la nota.

### 简体中文

四段弦乐录音的24个片段共新增77个候选。45个至少有一个窗口缺少有效主峰，12个没有共同的谐波次数。三个连续候选中有两个匹配起音，因此未按连续性排除候选。中位数仅使用四窗主峰齐全的样本（括号内为数量）。主峰可能在分音间切换，不能据此断定音高发生变化。

### Reproduction · Windows x64 · Python 3.12.14

Use the [four WAV/CSV pairs](strings-advance.md) and a fresh [audit.json](string-audit.md). Run in PowerShell with an unused output name.

```powershell
python onset_string_harmonics.py MUSICNET_DIR audit.json harmonic.json
$env:OSTF_HARMONIC_REPORT = "harmonic.json"
python -m unittest -v test_onset_string_harmonics
```

[onset_string_harmonics.py](../../../../../../examples/sdk/audio-analysis/onset_string_harmonics.py) · onset-string-harmonics/1 · Offline example. No SDK export, DAW test, automatic edits or independent validation set.

`study(folder: Path, report: dict) -> dict` uses the local onset-string-audit/1 height additions at 882 frames tolerance. It checks recording identity, half-open source ranges and matched labels. It trusts the audit classifications. Results retain source frames, groups and per-window evidence. Invalid ranges or mismatched recordings raise ValueError. File errors raise OSError.

`measure(samples, frame, start) -> dict` uses a 12 s mono 44100 Hz excerpt with 100 ms scoring margins. [continuity](../../../../../../examples/sdk/audio-analysis/onset_harmonics.py) uses four 1024-sample Hann windows, dominant peaks at 180–1500 Hz and multiples 2–5. With a common multiple, spread above 55 cents gives pitch-change, otherwise an RMS dip ratio below 0.5 gives level-dip, else continuous. No level dips were classified here. Signed shift is 1200 log₂ of the after/before geometric mean ratio, null if a peak is missing. Confidence is null.
