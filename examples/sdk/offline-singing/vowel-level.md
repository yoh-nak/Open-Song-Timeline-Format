# Offline singing 0.2 · --glottal --vowel-blend --short-vowels --vowel-level

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](continuous.py) · [Test](check_vowel_level.py) · [Score](mixed.ostf) · [Measurement](compact-wide.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「雨」から「est」に移るときの声量を、同じ歌手の主旋律で聴き比べます。比較用の WAV は全体の実効値をそろえました。--vowel-level には --vowel-blend が必要です。母音が重なる区間を四分割し、中央の実効値が両端を結ぶ直線より0.3 dB以上高いとき、最大3 dB抑えます。休符や指定ピッチカーブを挟むときは補正しません。

下図は音量の行き戻りです。最初の行は元のスコアで、下の2行は y の長さを変え、ɛ に向かって全音下げる試験の五音高平均です。20条件で12件減少、8件変化なし。50 msでは変動が残ります。自然さと聞き取りやすさは未評価です。

<a id="en"></a>
## English

Compare the RMS-matched leads for 雨 into est. The optional --vowel-level requires --vowel-blend. Divide the overlap into quarters and attenuate interior levels exceeding linear interpolation in dB by more than 0.3 dB. Attenuation is capped at 3 dB. Gaps and authored pitch curves bypass the correction.

The first row shows level reversal in the score. Other rows average five pitches for a whole-tone descent into ɛ with different y durations. Reversal decreased in 12 of 20 probes and was unchanged in eight. The 50 ms probes still show variation. Naturalness and intelligibility remain unrated.

<a id="es"></a>
## Español

Compare las voces principales con el mismo nivel eficaz global en el paso de 雨 a est. --vowel-level requiere --vowel-blend. Se divide el solapamiento en cuatro partes y se atenúan hasta 3 dB los niveles centrales que superan en más de 0,3 dB la interpolación entre extremos. Las pausas y las curvas de tono explícitas desactivan la corrección.

La primera fila muestra la oscilación de nivel en la partitura. Las otras filas promedian cinco alturas con distintas duraciones de y y un descenso de un tono hacia ɛ. La oscilación disminuyó en 12 de 20 pruebas y no cambió en ocho. A 50 ms aún hay variación. Falta evaluar naturalidad e inteligibilidad.

<a id="zh"></a>
## 简体中文

请对比从「雨」到「est」的主旋律，整体有效值已匹配。--vowel-level 需要 --vowel-blend。将重叠部分四等分，如果中间两段的电平比两端的线性插值高出 0.3 dB 以上，最多衰减 3 dB。遇到间隔或指定的音高曲线时不作校正。

首行为原文件的音量往返波动。其余两行是在五个音高上改变 y 的时长、下降一个全音到 ɛ 的平均结果。20 项测试中有 12 项波动减小，8 项不变。50 ms 的短音仍有波动。自然度和清晰度尚未听评。

```text
48 kHz · y → ɛ · dB                 extended         compact-wide
mixed.ostf · frame 204000          1.15 → 0.19       1.96 → 1.31
y  50 ms → ɛ 100 ms                2.86 → 2.51       3.34 → 3.11
y 120 ms → ɛ 100 ms                1.31 → 0.74       1.31 → 0.89
ɛ MIDI 57 / 62 / 65 / 69 / 72

extended-blend.wav     → extended.wav        extended/mix.wav
compact-wide-blend.wav → compact-wide.wav    compact-wide/mix.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_vowel_level.py level-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_level.py level-output
```
