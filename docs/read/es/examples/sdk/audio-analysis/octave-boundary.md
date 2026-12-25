# Peak search / ピーク探索 / Picos / 峰值搜索

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/octave-boundary.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/octave-boundary.md) [![Español](../../../../../images/nav/lang-es.svg)](octave-boundary.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/octave-boundary.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/octave-boundary.md)


[Audio analysis](README.md) · [Octave probe](octave-probe.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
294 Hz · ±25 cents        default 5 kHz        extended 4.5 kHz
carrier Hz     trials     native    steady     native    steady
none                9          9         9          9         9
4704               72          0         0         72        72
4950               72          0         0         72        72
5000               72          0         0         72        72
5020               72          0         0         72        72
5050               72         72        72         72        72
5292               72         72        72         72        72
```

### 日本語

一定の294 Hzが保留された原因を調べるため、同じ3窓で高域ピーク探索の下限を比較した。表は中央窓の推定（native）と、前後の推定も使う候補判定（steady）が正解の±25セント以内に入った件数。0の欄は中央では範囲外、候補判定では全件保留。既定の先頭ビン233（5017.24 Hz）は補間対象外で、最初に使えるのは234（5038.77 Hz）。これはビンの中心で、入力に対する厳密なしきい値ではない。雑音推定の帯域は固定し、除外するビンは再計算した。合成音限定。実録音や音高変化での安全性は未検証で、既定値は変更していない。

### English

For a steady 294 Hz tone, each search uses the same three windows. Counts show center estimates (native) and explicit candidate decisions using neighbors (steady) within ±25 cents. Each zero means all estimates outside tolerance or all decisions deferred, respectively. Interpolation skips the first default bin 233 (5017.24 Hz). Bin 234 (5038.77 Hz) is the first eligible center, not a sharp input cutoff. The regression band stays fixed while masks are recomputed. Synthetic only. Defaults unchanged pending recordings and transitions.

### Español

Con 294 Hz estables se comparan las mismas tres ventanas. La tabla cuenta estimaciones centrales (native) y decisiones con ventanas vecinas (steady) dentro de ±25 cents. Los ceros indican errores fuera del margen y decisiones aplazadas, respectivamente. Se omite el primer bin 233 (5017,24 Hz) al interpolar. El centro 234 (5038,77 Hz) no define un corte exacto. La banda de regresión se mantiene y la máscara se recalcula. Solo señales sintéticas. Se conserva el ajuste inicial hasta probar grabaciones y transiciones.

### 简体中文

对恒定294 Hz的同一组三个窗口比较两种搜索范围。表中为中央估计（native）和结合相邻窗口的候选判断（steady）落在±25音分内的次数。零分别表示全部超差和全部暂缓。默认首个频点233（5017.24 Hz）不参与插值。可用的首个中心234（5038.77 Hz）并非精确的输入分界。回归频带固定，重新计算掩码。仅测试合成信号，尚未验证录音和音高变化，保留默认设置。

### PowerShell · Windows x64 · Python 3.12.14

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_BOUNDARY = Join-Path $env:TEMP "boundary-$([guid]::NewGuid()).json"
$env:OSTF_OCTAVE_PROBE = Join-Path $env:TEMP "probe-$([guid]::NewGuid()).json"
python onset_octave_boundary.py $env:OSTF_BOUNDARY
python onset_octave_probe.py $env:OSTF_OCTAVE_PROBE
python -m unittest test_onset_octave_boundary
```

[study() → dict](../../../../../../examples/sdk/audio-analysis/onset_octave_boundary.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_octave_boundary.py) · `onset-octave-boundary/1` · exclusive JSON creation. Mono 44100 Hz, half-open frames [0,2048), [2048,4096), [4096,6144). Each group pairs both searches by seed (37/59/113), noise shape (3, −20 dB), spacing (1/2 FFT bins) and phase (0/90/180/270 degrees at center start). Pair amplitudes 0.12 and 0.03 before common gain 0.5. No pair in the nine controls. `search_bin` must be an integer from 1 through 233 or analysis raises ValueError. No calibrated confidence, audio export, DAW test or SDK export.
