# Window boundaries / 解析窓の境界 / Límites de ventana / 窗口边界

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-boundary.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-boundary.md) [![Español](../../../../../images/nav/lang-es.svg)](string-boundary.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-boundary.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-boundary.md)


[Audio analysis](README.md) · [Windows / 解析窓 / Ventanas / 分析窗](string-windows.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
Inner windows · source frames relative to candidate 0
cross   [−1906, 142)   [−142, 1906)
masked  [−1906,   0)   [   0, 1906)   opposite side zeroed
split   [−2048,   0)   [   0, 2048)   centers moved out
```

|Mode|Complete / 77|Common order / 77|Paired inner windows|Median absolute shift (cents)|Above 50 cents|
|---|---:|---:|---:|---:|---:|
|cross|58|39|131|0|0|
|masked|58|39|131|0.144|0|
|split|58|35|130|5.428|7|

### 日本語

弦楽器4録音24区間で、各候補の前後4窓に主ピークが揃ったのは全方式で同じ58件。内側の窓が境界を越えた142フレームをゼロにすると、比較可能な131窓で主ピークの変化は最大2.33セントだった。窓を外側に移すと130窓中7窓で50セントを超えた。共通の倍音次数を失った4件のうち2件は発音注釈に一致し、2件は持続音内だった。主ピークの交代でも値は変わる。実際の音高や発音時刻の正確さは未評価。

### English

The same 58 candidates had peaks in all four windows across 24 excerpts from four string recordings. Zeroing the 142 frames across the boundary changed the dominant frequency by at most 2.33 cents in 131 paired windows. Moving the windows produced shifts above 50 cents in seven of 130 pairs. Four candidates lost shared orders, two matched starts and two within sustained notes. The dominant partial can switch. Pitch and onset accuracy remain untested.

### Español

En 24 fragmentos de cuatro grabaciones de cuerda, los mismos 58 candidatos tuvieron picos en las cuatro ventanas. Al silenciar las 142 muestras del lado opuesto, la frecuencia dominante cambió como máximo 2,33 cents en 131 pares. Al desplazar las ventanas, siete de 130 pares superaron 50 cents. Perdieron el orden común dos ataques acertados y dos candidatos en notas sostenidas. El parcial dominante puede cambiar. No se evaluó la precisión de tono ni de ataque.

### 简体中文

四段弦乐录音的24个片段中，三种方法均为相同的58个候选取得四窗主峰。将越界的142帧置零后，131对窗口的主峰频率变化最大为2.33音分。窗口外移后，130对中有7对超过50音分。失去共同谐波次数的四个候选中，两个匹配起音，两个位于持续音内。主导分音可能切换。未评估音高与起音准确度。

### Reproduction · Windows x64 · Python 3.12.14

Use the [four WAV/CSV pairs](strings-advance.md) and [audit.json](string-audit.md). Choose a new output path in PowerShell.

```powershell
python onset_string_boundary.py MUSICNET_DIR audit.json boundary.json
$env:OSTF_BOUNDARY_REPORT = "boundary.json"
python -m unittest -v test_onset_string_boundary
```

[onset_string_boundary.py](../../../../../../examples/sdk/audio-analysis/onset_string_boundary.py) · onset-string-boundary/1 · offline example, no SDK export, automatic editing or DAW verification.

`study(folder: Path, audit: dict) -> dict` uses the same height additions and 20 ms labels from onset-string-audit/1. Mono 44100 Hz, 2048-frame Hann, dominant peak 60–1500 Hz, outer centers ±1764 frames. Gained and lost compare each candidate with cross. Common requires at least one shared order from 2 to 5. Confidence is null. File errors raise OSError.

`measure(samples, frame, start) -> dict` takes the absolute candidate and excerpt start. Each half-open window records its full and used source ranges. Masking retains the original weights without renormalization. Incomplete context raises ValueError. Absolute shifts use 1200 × |log₂(test Hz / cross Hz)| per inner window where both peaks exist. Empty pairs yield null median and maximum. The boundary is an estimated candidate position. Moving a window changes time weighting as well as coverage.
