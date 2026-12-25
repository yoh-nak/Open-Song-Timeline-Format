# Spectral peak ranks / スペクトルピークの順位 / Orden de picos / 频谱峰排名

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/string-ranks.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/string-ranks.md) [![Español](../../../../../images/nav/lang-es.svg)](string-ranks.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/string-ranks.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/string-ranks.md)


[Audio analysis](README.md) · [Boundaries / 境界 / Límites / 边界](string-boundary.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
2217 · candidate 5570783 · after
                 cross                 split
bin  8        1   0.00 dB    →      2  −0.74 dB
bin 15        2  −0.74 dB    →      1   0.00 dB
```

|Take|Source frame|Side|Cross Hz|Split Hz|Shift (cents)|Class|
|---|---:|---|---:|---:|---:|---|
|2298|189260|after|153.89|159.95|+66.81|nearby|
|2217|3666545|after|191.97|261.44|+534.74|reversal|
|2217|5570783|after|167.75|329.61|+1169.34|reversal|
|2217|6355763|after|492.68|293.28|−898.04|reversal|
|2217|7312292|before|160.16|173.06|+134.09|nearby|
|2217|7704782|after|291.69|301.81|+59.06|nearby|
|2217|7708310|before|291.26|280.92|−62.55|nearby|

### 日本語

弦楽器4録音24区間、77候補の前後154組のうち、両窓の主ピークを比較できたのは130組。窓を142フレーム移すと50セントを超えて変化した7組中、4組は同じか隣の周波数区画に留まった。残る3組は録音2217で発音注釈に一致した候補の直後。移動前の2位、2位、3位のピークがそれぞれ首位になり、元の首位はいずれも2位になった。50セント以内の123組はすべて同じか隣の区画だった。順位の変化だけでは演奏音高の変化や音源の同一性は判断できない。

### English

Across 24 excerpts from four recordings, 130 of 154 inner window pairs had both peaks. Moving 142 frames shifted seven by more than 50 cents. Four stayed within one bin. Three reversals followed annotated matches on take 2217. Peaks ranked second, second and third became leaders, and each previous leader dropped to second. All 123 remaining pairs stayed within one bin. Rank changes alone cannot establish pitch changes or source identity.

### Español

En 24 fragmentos de cuatro grabaciones, 130 de 154 pares tenían ambos picos. Al mover 142 muestras, siete cambios superaron 50 cents. Cuatro quedaron en la misma celda o la contigua. Las tres inversiones siguieron a ataques acertados de la toma 2217. Los picos en puestos 2, 2 y 3 pasaron al primero y los anteriores líderes al segundo. Los otros 123 pares no superaron una celda. El orden no demuestra cambios de tono ni identifica la fuente.

### 简体中文

四段录音的24个片段中，154对内窗有130对可比较主峰。窗口移动142帧后，7对变化超过50音分，其中4对仍在相同或相邻频格。另3对均在录音2217中匹配起音的候选之后，原第2、2、3名分别升至首位，原首位均降至第2名。其余123对均未超过一个频格。排名变化不能证明音高变化或音源身份。

### Reproduction · Windows x64 · Python 3.12.14

Use the [four WAV/CSV pairs](strings-advance.md) and [audit.json](string-audit.md). Choose a new output path in PowerShell.

```powershell
python onset_string_ranks.py MUSICNET_DIR audit.json ranks.json
$env:OSTF_RANK_REPORT = "ranks.json"
python -m unittest -v test_onset_string_ranks
```

[onset_string_ranks.py](../../../../../../examples/sdk/audio-analysis/onset_string_ranks.py) · onset-string-ranks/1 · offline example. No SDK export, automatic edits, calibrated confidence or DAW test.

`study(folder: Path, audit: dict) -> dict` recomputes onset-string-boundary/1 from the same height additions. Mono 44100 Hz, 2048-frame Hann, absolute half-open source ranges. Shift is 1200 log₂(split Hz / cross Hz). A missing dominant peak on either side leaves the pair unpaired. File errors raise OSError. Invalid ranges or inconsistent dominant peaks raise ValueError.

`ranked(bins) -> list` ranks strict local maxima across the positive magnitude spectrum excluding DC, Nyquist and endpoints. FFT bin 1 is 44100/2048 Hz. Relative dB uses the strongest peak in each window. Equal levels sort by ascending bin.

`compare(a,b) -> dict` takes two nonempty ranked lists. Leaders within one bin are nearby. Reversal requires at least three bins of separation and a strictly weaker peak within one bin of the other leader in each spectrum. Other cases remain unresolved. Empty lists raise ValueError. These are diagnostic thresholds on the same recordings.
