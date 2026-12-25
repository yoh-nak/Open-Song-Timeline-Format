# Offline singing 0.2 · --glottal --vowel-blend --short-vowels --vowel-level

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vowel-level.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vowel-level.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-level.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vowel-level.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vowel-level.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vowel_level.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Measurement](compact-wide.md) · [Index](README.md) · [--tuned-vowel-level](../phoneme-window/tuned-vowels.md)

<a id="ja"></a>
## 日本語

「雨」から「est」に移るときの声量を、同じ歌手の主旋律で聴き比べます。比較用の WAV は全体の実効値をそろえました。--vowel-level には --vowel-blend が必要です。母音が重なる区間を四分割し、中央の実効値が両端を結ぶ直線より0.3 dB以上高いとき、最大3 dB抑えます。休符や指定ピッチカーブを挟むときは補正しません。

下図は音量の行き戻りです。最初の行は元のスコアで、下の2行は y の長さを変え、ɛ に向かって全音下げる試験の五音高平均です。50 msでは短い音程移行を両条件で揃え、音量補正だけを切り替えました。20条件で13件減少、7件変化なし。50 msでは変動が残ります。自然さと聞き取りやすさは未評価です。

<a id="en"></a>
## English

Compare the RMS-matched leads for 雨 into est. The optional --vowel-level requires --vowel-blend. Divide the overlap into quarters and attenuate interior levels exceeding linear interpolation in dB by more than 0.3 dB. Attenuation is capped at 3 dB. Gaps and authored pitch curves bypass the correction.

The first row shows level reversal in the score. Other rows average five pitches for a whole-tone descent into ɛ with different y durations. The 50 ms control keeps the same short slide and disables only vowelLevel. Reversal decreased in 13 of 20 probes and was unchanged in seven. The 50 ms probes still show variation. Naturalness and intelligibility remain unrated.

<a id="es"></a>
## Español

Compare las voces principales con el mismo nivel eficaz global en el paso de 雨 a est. --vowel-level requiere --vowel-blend. Se divide el solapamiento en cuatro partes y se atenúan hasta 3 dB los niveles centrales que superan en más de 0,3 dB la interpolación entre extremos. Las pausas y las curvas de tono explícitas desactivan la corrección.

La primera fila muestra la oscilación de nivel en la partitura. Las otras filas promedian cinco alturas con distintas duraciones de y y un descenso de un tono hacia ɛ. A 50 ms se conserva el mismo deslizamiento y solo se desactiva vowelLevel en el control. La oscilación disminuyó en 13 de 20 pruebas y no cambió en siete. A 50 ms aún hay variación. Falta evaluar naturalidad e inteligibilidad.

<a id="zh"></a>
## 简体中文

请对比从「雨」到「est」的主旋律，整体有效值已匹配。--vowel-level 需要 --vowel-blend。将重叠部分四等分，如果中间两段的电平比两端的线性插值高出 0.3 dB 以上，最多衰减 3 dB。遇到间隔或指定的音高曲线时不作校正。

首行为原文件的音量往返波动。其余两行是在五个音高上改变 y 的时长、下降一个全音到 ɛ 的平均结果。50 毫秒对照保持相同滑音，仅关闭 vowelLevel。20 项测试中有 13 项波动减小，7 项不变。50 ms 的短音仍有波动。自然度和清晰度尚未听评。

```text
48 kHz · y → ɛ · dB                 extended         compact-wide
mixed.ostf · frame 204000          1.15 → 0.19       1.96 → 0.55
y  50 ms → ɛ 100 ms                2.70 → 2.27       2.95 → 2.33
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

### --vowel-level + --syllable-slide · [check_vowel_line.py](../../../../../../examples/sdk/offline-singing/check_vowel_line.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_vowel_line.py line-demo
~~~

~~~text
line.ostf · 48 kHz · 120 → 60 BPM · 375 ms/note
frame    108000 126000 144000 162000 180000 198000 216000 234000
lyric    sí     雨     y      ah     o      e      u      a
MIDI     68     71     67     64     69     72     67     64
extended /i/    /y/    /i/    /ɑ/    /o/    /e/    /u/    /a/
compact  /i/    /i/    /i/    /a/    /o/    /e/    /u/    /a/

extended.wav / compact.wav · RMS matched
0.000–3.125 s · overlap only      3.625–6.750 s · overlap + slide
15 ms RMS · −75…0 ms · step 5 ms · Σ|ΔdB| − |net ΔdB|
           sí→雨  雨→y   y→ah   ah→o   o→e    e→u    u→a    Σ
extended   3.17   2.59   2.16   4.70   2.20   3.57   2.94   21.34
         → 1.96   1.33   1.74   2.09   1.56   0.93   1.11   10.71
compact    0.81   3.23   2.81   1.09   0.86   4.10   2.61   15.50
         → 0.81   3.23   0.81   0.68   0.76   2.40   0.33    9.02
~~~

日本語 · 「e」から「u」への音量の行き戻りを聴き比べます。異なる母音をつなぐ音程移行では、先行母音が120 msを超えると移行中の音量も整えます。180 msで補正が最大になり、調整幅は−1.8〜＋1.2 dBです。移行の両端は保ちます。表の合計は各境界での音量の行き戻りを足した値です。聴感は未評価です。組み合わせた場合のエンジンIDは vowellevel2 に変わり、旧キャッシュは無効です。

English · Listen for a swell or dip from “e” to “u”. When the preceding vowel exceeds 120 ms, the combined options also smooth the pitch slide between different vowels. Strength reaches its maximum at 180 ms. The correction ranges from −1.8 to +1.2 dB and preserves both endpoints. Totals sum level reversals across joins. Listening tests are pending. The combined engine ID now uses vowellevel2 and invalidates previous renders.

Español · Escucha las subidas y bajadas del nivel de «e» a «u». Si la vocal anterior supera los 120 ms, las opciones combinadas también suavizan el nivel al deslizar el tono entre vocales distintas. La corrección alcanza su intensidad máxima a los 180 ms, varía entre −1,8 y +1,2 dB y conserva ambos extremos. El total suma las oscilaciones en las uniones. Falta la evaluación auditiva. El identificador combinado usa vowellevel2 e invalida la caché anterior.

简体中文 · 请听从“e”到“u”时的音量起伏。前一个元音超过 120 毫秒时，两项选项合用也会平滑不同元音间滑音的电平。到 180 毫秒时修正强度达到最大，范围为 −1.8 至 +1.2 dB，两端保持不变。合计值是各连接处电平往返变化之和。尚未试听评估。组合引擎标识符改用 vowellevel2，旧缓存失效。
