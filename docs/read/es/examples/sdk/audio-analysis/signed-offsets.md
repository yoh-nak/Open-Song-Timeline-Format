# Signed pitch offsets / 音高差の方向と大きさ / Desviación de altura / 音高偏差

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/audio-analysis/signed-offsets.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/audio-analysis/signed-offsets.md) [![Español](../../../../../images/nav/lang-es.svg)](signed-offsets.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/audio-analysis/signed-offsets.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/audio-analysis/signed-offsets.md)


[Audio analysis](README.md) · [Half period / 半周期 / Medio período / 半周期](half-period.md) · [Earlier validation](boundary-validation.md) · [Recordings](instruments.md) · Machine-assisted translations / 機械翻訳支援 / Traducción asistida / 机器辅助翻译

```text
                                   median cents             three windows
take          centers estimates    signed  absolute         complete  median span
Flute 2203       53      49         −4.2     15.9              46         61.2
Flute 2204       40      39         −4.8      9.8              39         14.5
Cello 2298      129      37         −8.1     16.1              29         70.1
Cello 2217      123      28        −12.5     14.8              18          6.7
All             345     153         −8.1     14.8             132         27.7

Review on 151 estimates     outside ±25 (42)    within ±25 (109)
                            flagged  missed     flagged  clear
Either adjacent label           1      41          2      107
Pitch change only               1      41          0      109
```

### 日本語

フルートは前回の境界検証とは別の録音、チェロは同じ録音の別区間。注釈の平均律音高より低い推定を負、高い推定を正とする。中央値は推定できた中央窓だけで計算し、絶対値の中央値と分けた。3窓の幅は推定値の最大差で、演奏の揺れと推定誤りのどちらも含み得る。調律やビブラートは判定していない。

今回は既定の推定にも隣接音の照合を広げた。153件中2件は境界外の窓を確保できなかった。隣接する注釈が単一の異なる音高の場合に限ると、フルートで同音反復の両側に付いた誤った印が消えた。チェロで約595セント外れた1件は残ったが、ほかの41件は見逃した。再試行による追加は1件のみで、約−30セントの差を検出できなかった。前回の追加8件でも誤検出1件が消え、見逃し2件は残った。自動編集なし。

### English

Flute takes differ from the earlier boundary validation. Cello uses later intervals of the same recordings. Negative estimates are below the equal-tempered label. Signed and absolute medians exclude missing centers. The three-window span is the maximum pitch separation among complete estimates. It can reflect estimation errors or performance variation. No inference of tuning or vibrato.

This audit includes default estimates. Two of 153 lacked outer context. Requiring one distinct adjacent pitch different from the target removed both false flags around a repeated flute note. One cello deviation near +595 cents stayed flagged, with 41 other misses. The only added retry was about −30 cents and unflagged. Replaying the earlier eight additions removed one false flag and left both misses. No automatic edits.

### Español

Las flautas usan otras grabaciones y los violonchelos otros intervalos de las mismas tomas. Un signo negativo indica una estimación inferior a la anotación temperada. Las medianas con signo y absolutas excluyen centros sin estimación. El intervalo entre extremos de tres ventanas completas puede reflejar errores o variación interpretativa. No se deducen afinación ni vibrato.

Se incluyen estimaciones iniciales. Dos de 153 carecían de contexto exterior. Exigir una única altura vecina distinta eliminó dos falsas alarmas en una repetición de flauta. Se marcó una desviación de unos +595 cents en violonchelo y se omitieron otras 41. La única estimación añadida, de unos −30 cents, quedó sin marcar. En las ocho adiciones anteriores se eliminó una falsa alarma y se mantuvieron dos omisiones. Sin edición automática.

### 简体中文

长笛使用与上次边界验证不同的录音，大提琴使用原录音的其他区间。负值表示估计低于平均律标注。带符号和绝对偏差的中位数均排除无估计的中央窗口。三个窗口均有估计时计算最大音高差，可能包含演奏变化与估计错误。不推断调律或颤音。

本次包含默认估计。153例中2例缺少外侧窗口。仅在相邻标注为单一且不同的音高时标记，消除了长笛同音反复两侧的误报。约+595音分的大提琴偏差仍被标记，另41例漏报。唯一新增估计约−30音分，未被标记。上次8个新增估计复测消除1例误报，仍漏报2例。不自动编辑。

### PowerShell · Windows x64 · Python 3.12.14

Set `OSTF_GROWTH_MUSICNET` to the pinned local MusicNet WAV/CSV directory. For the earlier eight cases set `OSTF_BOUNDARY_VALIDATION` to the [validation report](boundary-validation.md).

```powershell
Set-Location examples/sdk/audio-analysis
$env:OSTF_SIGNED_OFFSETS = Join-Path $env:TEMP "offsets-$([guid]::NewGuid()).json"
python onset_signed_offsets.py $env:OSTF_GROWTH_MUSICNET $env:OSTF_SIGNED_OFFSETS
python -m unittest test_onset_signed_offsets
```

[study(folder) → dict](../../../../../../examples/sdk/audio-analysis/onset_signed_offsets.py) · [Tests](../../../../../../examples/sdk/audio-analysis/test_onset_signed_offsets.py) · [Boundary rule](period-harmonics.md) · [Center decision](period-context.md)

`onset-signed-offsets/1` · mono 44100 Hz, A4 440 Hz. Flute [36,60) s and cello [96,120) s. Eligibility is checked within each 12 s block. Each processed interval spans three consecutive 2048-frame windows. Outer windows can cross the internal cut. All ranges use absolute half-open source frames. Unprocessed gaps exclude both kinds of windows. Left and right estimates use the 0.3 fallback. The center preserves the default or requires both checks on retries. Missing estimates and unavailable flags are null. Empty flag arrays mean checked and clear. Same-pitch ties count once, mixed ties are ambiguous and gaps are detached. The change-only check uses annotations. It cannot run from PCM alone. No calibrated confidence, SDK export or DAW test. Hash or layout errors raise ValueError. Missing inputs and existing output raise OSError.
