# Window comparison / 解析窓の比較 / Comparación de ventanas / 分析窗比较

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-windows.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-windows.md) [![Español](../../../../../images/nav/lang-es.svg)](string-windows.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-windows.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-windows.md)


[Audio analysis](README.md) · [Harmonics / 倍音 / Armónicos / 谐波](string-harmonics.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

|77 candidates|Hann frames|Minimum Hz|Complete|Gained|Lost|Common order|
|---|---:|---:|---:|---:|---:|---:|
|base|1024|180|32|0|0|20|
|low|1024|60|56|24|0|28|
|long|2048|180|33|5|4|19|
|both|2048|60|58|27|1|39|
|fallback|1024 → 2048|60|59|27|0|31|

```text
77 × low ── 56 complete ───────────┐
         └─ 21 incomplete → both ──┼─ 3 more → 59 complete
                                  └─ 18 incomplete
```

### 日本語

弦楽器4録音24区間の同じ77候補で、発音前後の4窓すべてに主ピークがあるかを比較した。下限60 Hzの短い窓で揃わない場合だけ長い窓の結果を使うと、従来の32件を保ち、45件中27件を補えた。発音注釈に一致した16件では6件から12件になった。全窓に共通する倍音次数があるのはこの併用法で31件、長い窓を常用すると39件。取得件数から音高や発音検出の正確さは判断できない。

### English

For 77 candidates across 24 excerpts from four string recordings, completeness requires dominant peaks in all four windows. Selecting the longer result only when the short 60 Hz analysis was incomplete retained 32 and recovered 27 of 45. Among 16 annotated matches, coverage rose from six to twelve. A shared harmonic order was present for 31 with fallback versus 39 with long windows at 60 Hz. Coverage does not measure pitch or onset accuracy.

### Español

En 77 candidatos de 24 fragmentos de cuatro grabaciones de cuerda se exigió un pico dominante en cada una de las cuatro ventanas. A 60 Hz, usar el resultado largo solo cuando faltaban picos en el corto conservó 32 casos y recuperó 27 de 45. Entre 16 ataques acertados se pasó de seis a doce. Hubo un orden armónico común en 31 casos con este método y en 39 usando siempre ventanas largas a 60 Hz. La cobertura no mide la precisión de tono ni de ataque.

### 简体中文

对四段弦乐录音的24个片段共77个候选，比较四窗主峰是否齐全。下限为60 Hz时，仅在短窗结果不完整时选用长窗，保留了原有32个，并补齐45个中的27个。16个匹配起音中，完整数从6增至12。此方法有31个候选具备共同谐波次数，始终用60 Hz长窗则有39个。覆盖率不能衡量音高或起音准确度。

### Reproduction · Windows x64 · Python 3.12.14

Use the [four WAV/CSV pairs](strings-advance.md), a local [audit.json](string-audit.md) and a new output file in PowerShell.

```powershell
python onset_string_windows.py MUSICNET_DIR audit.json windows.json
$env:OSTF_WINDOW_REPORT = "windows.json"
python -m unittest -v test_onset_string_windows
```

[onset_string_windows.py](../../../../../../examples/sdk/audio-analysis/onset_string_windows.py) · onset-string-windows/1 · offline example, no SDK export, DAW test or automatic edit.

`study(folder: Path, audit: dict) -> dict` reuses onset-string-audit/1 height additions at 20 ms and their classifications. Mono 44100 Hz, half-open source ranges. Gained and lost compare the same candidate to base. Confidence is null. No independent holdout. File errors raise OSError and inconsistent baseline windows raise ValueError.

`compare(samples, center) -> dict` takes a local sample index. The report stores absolute centers at ±20 and ±40 ms. Both sizes are computed for comparison. Fallback selects a whole set of four windows. Magnitudes are scaled by 1024/size. The cutoff tests the global peak up to 1500 Hz. DC, Nyquist and edge peaks are excluded. The 60 Hz floor does not guarantee resolution at 60 Hz. Common order means a shared multiple from 2 through 5. Bin widths differ, and the inner long windows extend 142 frames across the candidate. Incomplete context raises ValueError.
