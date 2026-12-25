# Pitch search ceiling / 音高探索の上限 / Límite de frecuencia / 音高搜索上限

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/pitch-ceiling.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/pitch-ceiling.md) [![Español](../../../../../images/nav/lang-es.svg)](pitch-ceiling.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/pitch-ceiling.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/pitch-ceiling.md)


[Audio analysis](README.md) · [Octave checks / 高音域の照合 / Revisión de octavas / 高音核对](ceiling-context.md) · [Half period](half-period.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
                     matches within 25 cents          versus 700 Hz
ceiling Hz        ≤700 / 374   >700 / 145   total    gain   loss   no estimate
 700                 200            0        200        0      0       114
 710                 204            0        204        4      0       114
 900                 203           40        243       44      1       109
1400                 203           62        265       66      1       106
1400 + guard         203           61        264       65      1       106

MIDI 77 · 698.46 Hz · 31 centers
 700    ███████████████       15
 710    ███████████████████   19
```

### 日本語

フルートとチェロの同じ519区間で中央窓の周期を比較した。音符の選定上限を全方式で1,400 Hzに固定したため、既定の探索範囲外の音符も含む。上の2群は平均律の注釈音高で区分。下のMIDI 77は低い側の内数。従来のフルート2件を含む36〜60秒は除外した。

710 Hzで新たに一致した4件はすべてMIDI 77。1,400 Hzでは高域で62件が一致したが、フルート2203の元フレーム1341918で434.43 Hzが868.02 Hzに変わり、注釈440 Hzから1オクターブ外れた。半周期と倍音を照合してもこの誤りは残り、高域の一致も1件失った。既定は700 Hzのまま。歌声は未検証。

### English

All methods use the same 519 flute and cello centers selected up to 1400 Hz, including labels beyond the default range. Groups use nominal pitch. MIDI 77 is a subset of the lower group. Flute passages at 36–60 s containing the two previous cases are excluded.

All four gains at 710 Hz came from MIDI 77. At 1400 Hz, 62 high labels matched, but flute 2203 at source frame 1341918 changed from 434.43 to 868.02 Hz against a 440 Hz label. The half-period and harmonic check retained this octave error and lost one high match. Default remains 700 Hz. No singing tests.

### Español

Se comparan los mismos 519 centros de flauta y violonchelo seleccionados hasta 1400 Hz, incluso fuera del rango inicial. Los grupos usan la altura nominal. MIDI 77 forma parte del grupo inferior. Se excluyeron los dos casos anteriores de flauta entre 36 y 60 s.

Las cuatro mejoras a 710 Hz fueron de MIDI 77. Con 1400 Hz hubo 62 aciertos agudos, pero la flauta 2203 en la trama 1341918 pasó de 434,43 a 868,02 Hz frente a 440 Hz anotados. La comprobación de medio período y armónicos mantuvo ese error de octava y perdió un acierto agudo. Se mantienen 700 Hz. Sin pruebas de canto.

### 简体中文

各方法使用相同的519个长笛及大提琴中央窗口，选取上限固定为1400 Hz，包含默认范围外的音符。按标注音高分组，MIDI 77属于较低组。排除了上次两个长笛样例所在的36至60秒区间。

710 Hz时新增的4个命中均为MIDI 77。1400 Hz时高音组命中62个，但长笛2203源帧1341918的估计从434.43变为868.02 Hz，比440 Hz标注高约八度。半周期与谐波校验仍保留该错误，并丢失一个高音命中。默认上限仍为700 Hz。未验证歌声。

### PowerShell · Windows x64 · Python 3.12.14

Set `OSTF_GROWTH_MUSICNET` to the pinned local WAV and CSV pairs for flute 2203/2204 and cello 2298/2217.

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_CEILING = Join-Path $env:TEMP "ceiling-$([guid]::NewGuid()).json"
python onset_pitch_ceiling.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_CEILING
python -m unittest test_onset_pitch_ceiling
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_pitch_ceiling.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_pitch_ceiling.py) · [period_minima(samples, *, upper_hz=None)](../../../../../../examples/sdk/audio-analysis/onset_tone_controls.py) · [isolated(notes, start, *, upper_hz=MAX_HZ)](../../../../../../examples/sdk/audio-analysis/onset_search_transfer.py)

`onset-pitch-ceiling/1` uses raw 2048-frame centers from mono 44100 Hz PCM. Flutes [0,36), [60,72), [96,120) s and cellos [0,12) s in 12 s excerpts. Source hashes and absolute half-open frame ranges identify processed windows and gaps. Require one annotation across three windows, analyze the center only. A4 = 440 Hz. First local minimum with normalized difference below 0.1 and interpolated frequency between 80 Hz and the chosen inclusive ceiling. The shared scan retains each limit's first eligible point. The optional guard compares 700 and 1400 Hz decisions within 25 cents of an octave. Retain the lower estimate unless the half-period residual is below 0.2 and odd/even power is at most 0.01. No reference pitch enters the decision.

Both helpers keep their previous 700 Hz defaults. Numeric limits outside 80–1400 Hz, invalid PCM windows or mismatched source hashes raise ValueError. Missing files and existing output raise OSError. No calibrated confidence, audio editing, DAW or SDK export.
