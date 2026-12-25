# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v5

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v5.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v5.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v5.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v5.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v5.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [A/B](../../../../../../examples/sdk/offline-singing/check_phrase_v5.py) · [v4](phrase-v4.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v5.py phrase-lines
```

| RMS-matched WAV · A → B | Options |
|---|---|
| A | `--phrase-v4 --nasal-body --ma-release --s-attack-balance --bent-s-attack --clarify-e --ei-level --tap-arrival --tap-approach` |
| B | `--phrase-v5` |

| extended · lead | vowel (ms) | B − A at 42% (dB) | B · PCM −40 ms (cents) |
|---|---:|---:|---:|
| oía · /a/ | 714 | +0.658 | −12.48 |
| そら · /a/ | 833 | +0.664 | −14.48 |
| 青 · /o/ | 909 | +0.642 | −19.63 |

## /a/ → /n/, /m/ · --close-phrases

[A/B](../../../../../../examples/sdk/offline-singing/check_close_phrases.py) · A `--phrase-v5` · B adds `--close-phrases` · `extended-rests.wav` (lead excerpts) · `extended-full.wav` (duet)

```powershell
py -3 examples/sdk/offline-singing/check_close_phrases.py close-lines
```

| 48 kHz · level drop (15 ms Hann, −60 to −9 ms) | extended lead A → B | compact lead A → B |
|---|---:|---:|
| oía → no · 285 frames | 6.641 → 0.474 dB | 5.974 → 0.176 dB |
| そら → mi · 1000 frames | 6.822 → 1.461 dB | 6.239 → 1.233 dB |

- 日本語　60 ms 未満の休符の前で、長い母音の語尾の音量低下と音程下降を弱めます。休符の長さと無音は維持します。休符なし、60 ms、250 ms の内部試験では PCM が A と一致しました。抜粋は各設定で「oía → no」「そら → mi」の順です。聴感は未評価です。
- English · Reduce the pitch and level fall of sustained vowels before rests shorter than 60 ms. Keep the written silence. Internal probes at zero, 60 and 250 ms matched A byte for byte. Each excerpt pair plays “oía → no” then “そら → mi”. Listening remains open.
- Español · Se suaviza la caída de tono e intensidad de las vocales sostenidas antes de pausas inferiores a 60 ms. Se conserva el silencio escrito. En pruebas internas con 0, 60 y 250 ms, el PCM coincidió con A. Se oye primero «oía → no» y después «そら → mi» en cada versión. Falta evaluar la naturalidad.
- 简体中文 · 在不足 60 毫秒的休止前，减小长元音结尾的音量与音高降幅，保留原定静音。内部测试中，休止为 0、60 和 250 毫秒时的 PCM 与 A 逐字节相同。每个版本先播放「oía → no」，再播放「そら → mi」。听感尚未评估。

## no · mi · --pickup-slide

[A/B](../../../../../../examples/sdk/offline-singing/check_pickup_slide.py) · A `--phrase-v5 --close-phrases` · B adds `--pickup-slide` · `extended-pickups.wav` (lead excerpts) · `extended-full.wav` (duet)

```powershell
py -3 examples/sdk/offline-singing/check_pickup_slide.py pickup-lines
```

| B · extended lead · PCM (cents) | nasal +20 ms | vowel +25 ms |
|---|---:|---:|
| no · /n o/ | −37.55 | −0.07 |
| mi · /m i/ | −42.04 | −0.16 |

- 日本語　別のフレーズへ移る 60 ms 未満の休符で、前の音高から先行する /n/、/m/ を通って次の音へ近づきます。休符内は無音です。両方のフレーズ ID が必要で、指定カーブや1オクターブを超える跳躍は対象外です。表は指定音付近の周期から推定した偏差です。抜粋は A、B それぞれ「no」「mi」の順です。聴感は未評価です。
- English · Across a rest under 60 ms between distinct phrases, carry part of the previous pitch into pre-note /n/ or /m/ and settle on the next note. The rest stays silent. Both phrase IDs are required. Written curves and jumps over one octave bypass this control. Estimates use local periodicity near the note. Each version plays “no” then “mi”. Listening remains open.
- Español · Tras una pausa inferior a 60 ms entre frases distintas, /n/ o /m/ anticipan la nota desde una altura cercana a la de destino, con influencia de la nota anterior. Se conserva el silencio. Se requieren ambos identificadores de frase. Se excluyen curvas escritas y saltos superiores a una octava. Los valores se estiman por periodicidad local cerca de la nota. Cada versión presenta «no» y «mi». Falta evaluar la naturalidad.
- 简体中文 · 不同乐句间休止不足 60 毫秒时，在先行的 /n/ 或 /m/ 上保留部分前音音高，再过渡到目标音。休止内保持静音。必须提供两个乐句 ID，已有音高曲线或跳进超过八度时不应用。表中偏差由目标音附近的局部周期估算。两个版本均先播放“no”，再播放“mi”。听感尚未评估。

## mi mano · --mi-arrival

[A/B](../../../../../../examples/sdk/offline-singing/check_mi_arrival.py) · A `--phrase-v5 --close-phrases --pickup-slide` · B adds `--mi-arrival` · `extended-mi.wav` (lead excerpt) · `extended-full.wav` (duet)

```powershell
py -3 examples/sdk/offline-singing/check_mi_arrival.py mi-lines
```

| /m i/ · peak above body (dB) | extended lead A → B | compact lead A → B |
|---|---:|---:|
| melody | 1.427 → 0.837 | 1.841 → 0.888 |
| lower voice | 1.879 → 0.915 | 1.474 → 0.868 |
| duet | 1.659 → 0.874 | 1.669 → 0.883 |

15 ms Hann · peak −18…+22 ms · step 1 ms · reference +55 ms · RMS-matched A → B

- 日本語　「mi」で唇が開くときに声が強く出る場合、/i/ の開始 24 ms 前から 30 ms 後まで最大 2 dB 抑えます。このスコアの「なみ」の波形は同一でした。`--phrase-v5` が必要で、先読みは 88 ms 増え、再開形式には `+mi-arrival/1` が付きます。自然さは未評価です。
- English · For a strong lip opening in “mi”, attenuate by up to 2 dB from 24 ms before to 30 ms after /i/ onset. The waveform for なみ stayed identical in this score. Requires `--phrase-v5`, adds 88 ms of lookahead and appends `+mi-arrival/1` to the checkpoint format. Listening remains open.
- Español · Si la voz sobresale al abrir los labios en «mi», se atenúa hasta 2 dB desde 24 ms antes hasta 30 ms después del inicio de /i/. El audio de なみ quedó idéntico en esta canción. Requiere `--phrase-v5`, añade 88 ms de anticipación y agrega `+mi-arrival/1` al formato de reanudación. Falta evaluar la naturalidad.
- 简体中文 · “mi” 开唇时声音过强，则从 /i/ 起音前 24 毫秒到起音后 30 毫秒最多衰减 2 dB。本例中「なみ」的波形保持不变。需要 `--phrase-v5`，额外前瞻 88 毫秒，续算格式增加 `+mi-arrival/1`。听感尚未评估。

## mi mano · --ma-arrival

[A/B](../../../../../../examples/sdk/offline-singing/check_ma_arrival.py) · A `--phrase-v5 --close-phrases --pickup-slide --mi-arrival` → B adds `--ma-arrival`

```powershell
py -3 examples/sdk/offline-singing/check_ma_arrival.py ma-lines
```

`voice-0-mano.wav` · `voice-1-mano.wav` (extended) · `extended-full.wav` · `compact-full.wav` (duets)

| /m/ → /a/ · 15 ms RMS peak (−18…+22 ms) vs +55 ms | A (dB) | B (dB) | B at +25 ms (cents) |
|---|---:|---:|---:|
| extended · 0 | +0.984 | +0.617 | −0.015 |
| compact · 1 | +0.298 | +0.298 | −0.028 |
| compact · 0 | +0.257 | +0.257 | +0.041 |
| extended · 1 | +1.038 | +0.644 | +0.006 |

- 日本語　同じ音符と歌詞単位の /ma/ で、/a/ の冒頭が強いときに開始24 ms前から30 ms後まで最大1.25 dB抑えます。compact の波形はこの例では同一でした。音程カーブのある音符は対象外です。聴感は未評価です。
- English　For /ma/ on one note and lyric unit, trim a strong /a/ onset by up to 1.25 dB from −24 to +30 ms. Here compact stayed byte-identical. Notes with pitch curves are excluded. Listening pending.
- Español　Para /ma/ en una misma nota y unidad de letra, se reduce un ataque fuerte de /a/ hasta 1,25 dB entre −24 y +30 ms. Aquí compact quedó idéntico. Se excluyen notas con curvas de afinación. Audición pendiente.
- 简体中文　同一音符和歌词单元的 /ma/ 中，若 /a/ 起音偏强，在起音前 24 ms 至起音后 30 ms 内最多衰减 1.25 dB。本例中 compact 波形相同。跳过带音高曲线的音符。尚未听评。

`--phrase-v5` required · stateFormat suffix `+ma-arrival/1` · lookahead +88 ms (shared with `--mi-arrival`)

## mano · あの · --no-arrival

[A/B](../../../../../../examples/sdk/offline-singing/check_no_arrival.py) · A `--phrase-v5 --close-phrases --pickup-slide --mi-arrival --ma-arrival` → B adds `--no-arrival`

```powershell
py -3 examples/sdk/offline-singing/check_no_arrival.py no-lines
```

`extended-ano.wav` · `compact-ano.wav` (lead) · `extended-full.wav` · `compact-full.wav` (duets)

| /n/ → /o/ · lead · 15 ms RMS peak (−18…+22 ms) vs +55 ms | A (dB) | B (dB) |
|---|---:|---:|
| extended · mano | +1.565 | +1.179 |
| extended · あの (line 3) | +1.471 | +0.950 |
| compact · mano | +2.161 | +1.159 |
| compact · あの (line 3) | +0.621 | +0.621 |

- 日本語　同じ音符と歌詞単位の /n/ と /o/ が連続し、母音の冒頭が強い場合に限り、開始24 ms前から30 ms後まで最大1.25 dB抑えます。歌詞の言語で処理を変えません。ピッチカーブ付きの音符は除外します。聴感は未評価です。
- English　For adjacent /n/ and /o/ in one note and lyric unit, trim strong vowel entries by up to 1.25 dB from −24 to +30 ms regardless of lyric language. Excludes notes with pitch curves. Listening pending.
- Español　Para /n/ y /o/ contiguas en una misma nota y unidad de letra, se atenúa el ataque fuerte hasta 1,25 dB entre −24 y +30 ms sin distinguir el idioma. Se excluyen notas con curvas de afinación. Audición pendiente.
- 简体中文　同一音符和歌词单元中 /n/ 与 /o/ 相连且元音起音偏强时，从起音前 24 ms 至起音后 30 ms 最多衰减 1.25 dB。处理不区分歌词语言，跳过带音高曲线的音符。尚未听评。

`--phrase-v5` or [`--long-falling-no`](short-lyrics.md) required · stateFormat suffix `+no-arrival/1` · lookahead +88 ms (shared with `--mi-arrival` and `--ma-arrival`)

## mano · --nasal-slope

- 日本語　以下の鼻音4試験は、各PCMフレームで出力された位相と直前の位相の差で再測定しました。以前は1フレーム先を参照していました。音声は同一です。
- English　The four nasal tests below now use the phase increment ending at the measured PCM frame. Previous measurements used the next frame. Audio is unchanged.
- Español　Las cuatro pruebas nasales siguientes usan el incremento de fase que termina en la muestra medida. Antes se usaba la muestra siguiente. El audio no cambió.
- 简体中文　以下四项鼻音测试已改为使用截至当前 PCM 帧的相位增量重新测量。此前引用了下一帧。音频保持不变。

[A/B](../../../../../../examples/sdk/offline-singing/check_nasal_slope.py) · A `--phrase-v5 --close-phrases --pickup-slide --mi-arrival --ma-arrival --no-arrival` → B adds `--nasal-slope`

```powershell
py -3 examples/sdk/offline-singing/check_nasal_slope.py slope-lines
```

`extended-0-slide.wav` · `compact-1-slide.wav` · `compact-0-slide.wav` · `extended-1-slide.wav` · `*-full.wav` (duets)

| /n/ · 62.5 ms · maximum absolute slope (cents/ms) | pulse A → B | PCM A → B (5 ms) |
|---|---:|---:|
| extended · 67 → 72 | 12.00 → 10.69 | 16.30 → 15.16 |
| compact · 67 → 60 | 16.80 → 14.97 | 16.80 → 16.63 |
| compact · 67 → 72 | 12.00 → 10.69 | 16.11 → 14.83 |
| extended · 67 → 60 | 16.80 → 14.97 | 16.45 → 16.39 |

- 日本語　大きな音程差を先行する /m/・/n/ の中で分散します。表は /n/ の実測です。母音に入る時点の声帯パルス位相差は10億分の1周期未満。PCMの局所推定値は補正後もパルスから最大40.22セント離れました。聞こえ方は未評価です。
- English　Spread wide pitch changes over pre-note /m/ and /n/. The table measures /n/. Pulse phase differed by less than a billionth of a cycle at vowel onset. Local PCM estimates still differed from the pulse track by up to 40.22 cents after processing. Listening pending.
- Español　Se reparte el salto de tono en /m/ y /n/ antes de la nota. La tabla mide /n/. Al iniciar la vocal, la fase difirió menos de una milmillonésima de ciclo. La estimación local del PCM aún difirió hasta 40,22 cents respecto al pulso. Audición pendiente.
- 简体中文　将较大的音高变化分散到音符前的 /m/ 和 /n/ 中。表中实测的是 /n/。元音起点的声带脉冲相位差小于十亿分之一周期。处理后 PCM 局部估计值与脉冲音高仍相差最多 40.22 音分。尚未听评。

`--phrase-v5` required · blend 0 → 100% over 35–55 ms and 300–500 cents · PCM 12 ms Hann, 10–55 ms, correlation ≥ 0.90 · no extra lookahead

## なみのね · mano · --nasal-crossing

[A/B](../../../../../../examples/sdk/offline-singing/check_nasal_crossing.py) · A `--phrase-v5 --close-phrases --pickup-slide --mi-arrival --ma-arrival --no-arrival --nasal-slope` → B adds `--nasal-crossing`

```powershell
py -3 examples/sdk/offline-singing/check_nasal_crossing.py crossing-lines
```

`compact-4.wav` · `extended-4.wav` (なみのね) · `compact-29.wav` · `extended-29.wav` (mano) · `*-duet.wav`

| 67 → 60 · cents vs pulse phase | sine max | excitation max | PCM max A → B | PCM RMS A → B |
|---|---:|---:|---:|---:|
| compact · なみのね | 3.505 | 2.715 | 41.608 → 31.430 | 27.641 → 24.374 |
| extended · なみのね | 3.505 | 2.715 | 44.223 → 33.095 | 29.139 → 24.911 |
| compact · mano | 3.196 | 2.900 | 39.001 → 29.006 | 25.479 → 22.004 |
| extended · mano | 3.196 | 2.900 | 40.218 → 31.792 | 25.811 → 21.624 |

- 日本語　先行する /n/ で音程が300 Hzをまたいで下がる間、低い共鳴の帯域幅を115 Hzから最大215 Hzに広げます。同じ位相の純音、声帯パルス、合成音を5 ms間隔で比較。鼻音の前半では差が増えた時点もあります。聴感は未評価です。
- English　As a pre-note /n/ descends through 300 Hz, widen the lowest resonance from 115 to at most 215 Hz. Compare a sine, excitation and rendered PCM on the same phase track every 5 ms. Some early estimates diverged more. Listening pending.
- Español　Al bajar por 300 Hz en la /n/ anticipada, el ancho de banda de la resonancia grave pasa de 115 a un máximo de 215 Hz. Se comparan cada 5 ms una senoide, la excitación y el PCM con la misma fase. Algunas diferencias iniciales aumentaron. Audición pendiente.
- 简体中文　先行的 /n/ 音高下降经过 300 Hz 时，将最低共鸣的带宽从 115 Hz 扩展到最多 215 Hz。以相同相位轨迹每 5 ms 比较正弦波、声带激励和合成音。部分起始时刻的偏差增大。尚未听评。

`--nasal-slope` required · 12 ms Hann · 10–50 ms (なみのね), 10–55 ms (mano) · no extra lookahead

## /a n o/ · --nasal-crossing-v2

[A/B](../../../../../../examples/sdk/offline-singing/check_crossing_range.py) · A `--nasal-crossing` → B `--nasal-crossing-v2` · both require `--nasal-slope`

```powershell
py -3 examples/sdk/offline-singing/check_crossing_range.py crossing-range
```

| PCM vs pulse phase · RMS cents | A | B |
|---|---:|---:|
| 24 probes · 5–20 ms | 12.667 | 11.707 |
| 24 probes · 5–55 ms | 23.877 | 23.337 |
| OSTF · compact · なみのね | 24.374 | 23.799 |
| OSTF · extended · なみのね | 24.911 | 24.313 |
| OSTF · compact · mano | 22.004 | 21.618 |
| OSTF · extended · mano | 21.624 | 21.240 |

`compact-4.wav` · `extended-4.wav` (なみのね) · `compact-29.wav` · `extended-29.wav` (mano) · `*-duet.wav` · A → 500 ms → B

- 日本語　鼻音の共鳴補正を16 msかけて強め、A4より高い音から下がるときは一部を20～40 msに回します。2人のシンガーで12通りの下行を試した内部試験と、元のスコアの結果を分けて示します。試験の音程は比較音声には含みません。聴感は未評価です。
- English　Ramp damping over 16 ms. Above A4, defer part of the ramp to 20–40 ms. The 12 internal descending intervals per singer are separate from the original score and its audio clips. Listening pending.
- Español　La amortiguación aumenta durante 16 ms. Por encima de la4, una parte se aplaza al intervalo de 20 a 40 ms. Los 12 descensos de prueba por cantante se miden por separado y no se incluyen en los audios de la canción. Audición pendiente.
- 简体中文　用 16 ms 逐步增加阻尼。起音高于 A4 时，将部分调整推迟到 20–40 ms。每位歌手的 12 组内部下行测试与原始歌曲分别统计，音频仅包含原始歌曲。尚未听评。

Probes · 62.5 ms /n/ · 12 ms Hann · 2.5 ms step · 8 unchanged controls outside the active range. OSTF · same sampling as `--nasal-crossing` above.

- 日本語　調整後に追加した14条件では、5～55 msの誤差はすべて縮小。MIDI 70 → 60 の5～20 msは compact で0.786、extended で0.832セント増加しました。
- English　All 14 additional probes improved over 5–55 ms. At MIDI 70 → 60 the 5–20 ms error increased by 0.786 cents for compact and 0.832 for extended.
- Español　Los 14 casos adicionales mejoraron entre 5 y 55 ms. En MIDI 70 → 60, entre 5 y 20 ms el error aumentó 0,786 cents en compact y 0,832 en extended.
- 简体中文　追加的 14 组测试在 5–55 ms 内均有改善。MIDI 70 → 60 时，5–20 ms 内的误差在 compact 和 extended 中分别增加了 0.786 和 0.832 音分。

## /n/ · --nasal-crossing-v3

[A/B](../../../../../../examples/sdk/offline-singing/check_nasal_duration.py) · A `--nasal-crossing-v2` → B `--nasal-crossing-v3` · both require `--nasal-slope`

```powershell
py -3 examples/sdk/offline-singing/check_nasal_duration.py duration-lines
```

| OSTF · MIDI 70 → 60 · PCM vs pulse phase · RMS cents | /n/ frames at 48 kHz | A | B |
|---|---:|---:|---:|
| compact · なみのね | 3462 | 23.163 | 21.924 |
| extended · なみのね | 3462 | 23.973 | 22.358 |
| compact · mano | 3000 | 25.760 | 25.512 |
| extended · mano | 3000 | 26.690 | 26.022 |

`compact-4.wav` · `extended-4.wav` (なみのね) · `compact-29.wav` · `extended-29.wav` (mano) · `*-duet.wav` · A → 500 ms → B

- 日本語　比較用スコアで下声の出発音を70に上げ、「なみのね」の /n/ を24ティック長くしました。高い音から下がる長い鼻音で補正の一部を遅らせ、300 Hz付近で共鳴を抑えます。内部試験では20条件で冒頭と区間全体の音程差が縮小し、短い鼻音など26条件は波形が一致。聴感は未評価です。
- English　The fixture raises the lower voice’s departure to 70 and extends the /n/ in の by 24 ticks. On long high descents, delay part of the damping and increase it near 300 Hz. In internal probes, early and overall differences decreased in 20 cases. The other 26 controls stayed identical. Listening pending.
- Español　La prueba eleva a 70 la nota de partida de la voz inferior y alarga 24 ticks la /n/ de la sílaba の. En descensos largos desde agudos se retrasa parte de la amortiguación y se refuerza cerca de 300 Hz. Bajaron las diferencias iniciales y globales en 20 pruebas internas. Los 26 controles quedaron idénticos. Audición pendiente.
- 简体中文　测试用歌曲将低声部的起音提高到 70，并将「の」的 /n/ 延长 24 tick。较长的高音下行中，部分阻尼延后并在 300 Hz 附近增强。20 组内部测试的起始和整体音高偏差均减小，另 26 组对照波形不变。尚未听评。

OSTF · 12 ms Hann · 5 ms step from +10 ms · excitation compared sample by sample. Internal probes · 40–90 ms · 2.5 ms step · early 5–20 ms.

## mano → あの · --open-release

[A/B](../../../../../../examples/sdk/offline-singing/check_open_release.py) · A `--nasal-crossing-v3` setup above · B adds `--open-release` · requires `--phrase-v5`

```powershell
py -3 examples/sdk/offline-singing/check_open_release.py open-lines
```

| /o/ → /a/ · dB | crest A → B | excitation air/tone A → B |
|---|---:|---:|
| extended · 0 | +0.986 → +0.223 | −28.453 → −25.738 |
| compact · 1 | +0.015 → −0.055 | −28.380 → −25.645 |
| compact · 0 | −0.004 → −0.038 | −28.453 → −25.738 |
| extended · 1 | +0.570 → +0.225 | −28.380 → −25.645 |

`extended-0-oa.wav` · `compact-1-oa.wav` · `compact-0-oa.wav` · `extended-1-oa.wav` · `*-duet.wav` · A → 500 ms → B

- 日本語　別々の歌詞単位で /o/ から /a/ へ音程が下がるとき、/o/ の最後の60 msで声帯の閉じ方を柔らかくし、余分な音量の山を最大1 dB抑えます。息の比率は声帯音源で測定しました。言語は判定に使いません。聴感は未評価です。
- English　Across distinct lyric units on a descending /o/ to /a/, soften closure in the final 60 ms of /o/ and trim excess crests by up to 1 dB. Air/tone is measured at the glottal source. Language does not trigger processing. Listening pending.
- Español　Al bajar de /o/ a /a/ entre unidades de letra distintas, se suaviza el cierre glótico durante los últimos 60 ms de /o/ y se atenúan los picos excesivos hasta 1 dB. La proporción de aire se mide en la fuente glótica. El idioma no activa el proceso. Audición pendiente.
- 简体中文　不同歌词单元之间从 /o/ 下行到 /a/ 时，在 /o/ 的最后 60 ms 放缓声门闭合，过高的峰值最多降低 1 dB。气声比例在声门音源处测量。处理不依赖语言。尚未听评。

PCM · 15 ms Hann RMS · maximum −45…−20 ms relative to −64 ms. Excitation · −40…−20 ms · same oscillator phase and noise sequence.

## mano → あの · --open-bridge

[A/B](../../../../../../examples/sdk/offline-singing/check_open_bridge.py) · A `--open-release` setup above · B adds `--open-bridge` · requires `--open-release`

```powershell
py -3 examples/sdk/offline-singing/check_open_bridge.py bridge-lines
```

| /o/ → /a/ · dB | dip A → B | B · filtered residual at onset |
|---|---:|---:|
| extended · 0 | 4.948 → 3.810 | −37.014 |
| compact · 1 | 2.955 → 2.704 | −39.359 |
| compact · 0 | 3.867 → 3.329 | −40.227 |
| extended · 1 | 2.629 → 2.362 | −40.086 |

`extended-0-bridge.wav` · `compact-1-bridge.wav` · `compact-0-bridge.wav` · `extended-1-bridge.wav` · `*-duet.wav` · A → 500 ms → B

- 日本語　/o/ 末尾の音量低下が2 dBを超えるとき、境界の24 ms前から /a/ の最長105 msまで最大1.35 dB補います。表の右列は補正量を固定して声帯の気流ノイズだけを除いた再合成と、通常の出力との差です。独立した息の音声ではありません。聴感は未評価です。
- English　For an /o/ tail loss above 2 dB, add up to 1.35 dB from −24 ms through at most 105 ms of /a/. The last column compares normal PCM with a rerender omitting glottal turbulence at fixed bridge gain. This residual includes downstream processing. Listening pending.
- Español　Si el final de /o/ baja más de 2 dB, se añaden hasta 1,35 dB desde −24 ms hasta un máximo de 105 ms de /a/. La última columna compara el PCM con otra síntesis sin turbulencia glótica y con la misma ganancia de enlace. El residuo incluye el procesamiento posterior. Audición pendiente.
- 简体中文　/o/ 尾部电平下降超过 2 dB 时，从过渡前 24 ms 至 /a/ 开始后最多 105 ms 补偿至多 1.35 dB。末列比较原始输出与固定衔接增益并去除声门气流噪声后的重合成结果，差值包含后续处理的影响。尚未听评。

Dip · 15 ms Hann RMS at −64 ms minus minimum within ±20 ms. Residual · 20 ms RMS relative to B. State suffix `+open-bridge/1` · one byte · no additional lookahead.

## と · か · た · tu · --voiced-rise

`python examples/sdk/offline-singing/check_stop_rise.py OUT` · `continuous.py --phrase-v5 --stop-closure --voiced-rise`

| 48 kHz · /to ka ta ty/ × 2 × 2 · max | --phrase-v5 --stop-closure | + voicedrise/1 | + voicedrise/2 |
| --- | ---: | ---: | ---: |
| RMS [8, 16) ms − [0, 8) ms | 8.673 dB | 6.653 dB | 6.652 dB |
| 8–40 ms · max abs Δ RMS / 8 ms | 0.762 dB | 1.537 dB | 0.949 dB |
| 10–64 ms · max Δ RMS / 4 ms · hop 1 ms | 2.020 dB | 2.200 dB | 2.036 dB |

- ja · 日仏の2声で短い息に続く母音の冒頭6 msと末尾24 msを残し、最長64 msで元の音量へ戻します。50 ms以下は対象外です。音量を合わせた recovery は旧版→0.5秒→新版、ほかは補正なし→新版です。自然さは未試聴です。
- en · After brief aspiration, keep the first 6 ms and final 24 ms of the vowel. Restore unity by 64 ms and skip vowels ≤50 ms. RMS-matched Japanese/French duet, recovery plays /1 → 0.5 s → /2, other pairs omit this processing first. Listening pending.
- es · Tras una aspiración breve se conservan los primeros 6 ms y los últimos 24 ms de la vocal. Se recupera la ganancia original en 64 ms como máximo. Se omiten vocales de hasta 50 ms. Dúo japonés/francés con RMS igualado. En recovery se oye /1 → 0,5 s → /2 y en los demás pares se empieza sin este ajuste. Escucha pendiente.
- zh · 短暂送气后保留元音的前6毫秒和最后24毫秒，最迟在64毫秒时恢复原增益。跳过不超过50毫秒的元音。日法双声部均方根匹配，recovery 为旧版 → 0.5秒 → 新版，其他对比先播放未加此处理的版本。尚未试听。

`wind-ab.wav` · `wind-swap-ab.wav` · `rise-ab.wav` · `rise-swap-ab.wav` · `rise.json`

`recovery-ab.wav` · `recovery-swap-ab.wav` · `short.ostf` · `short-ab.wav` (60 / 75 / 50 ms)

## ひゅうひゅうと · Oh tu · --stop-closure

`python examples/sdk/offline-singing/check_stop_closure.py OUT` · `continuous.py --phrase-v5 --stop-closure`

| /t/ · 48 kHz · 2 × 2 × 3 | --phrase-v5 | + --stop-closure |
| --- | ---: | ---: |
| RMS [−24, −16) ms − [−12, −4) ms | 1.768–4.341 dB | 3.764–4.509 dB |

- ja · 別の歌詞単位の先行 /p t k/ に接する50 ms以上の母音で、末尾24 msの減衰を早めます。すでに5 dB以上下がっていれば補正しません。日仏の2声で /t/ を測定し、/p k/ は音素差し替えで確認。比較は旧→0.5秒→新。自然さは未試聴です。
- en · Ease the last 24 ms of vowels ≥50 ms before another unit’s pre-note /p t k/. Skip drops ≥5 dB. Japanese/French duet with /t/, substituted probes for /p k/. RMS-matched old → 0.5 s → new. Listening pending.
- es · Atenúa los últimos 24 ms de vocales de al menos 50 ms antes de /p t k/ anticipadas de otra unidad. Omite caídas ≥5 dB. Dúo japonés/francés con /t/ y pruebas por sustitución para /p k/. RMS igualado, anterior → 0,5 s → nuevo. Escucha pendiente.
- zh · 另一歌词单元的 /p t k/ 提前起音时，调整前一元音（至少50毫秒）的最后24毫秒。已衰减至少5 dB时跳过。日法双声部实测 /t/，替换音素测试 /p k/。均方根匹配，旧版 → 0.5秒 → 新版。尚未试听。

`wind-ab.wav` · `wind-swap-ab.wav` · `stops-ab.wav` · `stops-swap-ab.wav` · `closure.json`

## そら · 青 · --sustain-level

[A/B](../../../../../../examples/sdk/offline-singing/check_sustain_level.py) · [Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Measurement](../../../../../../examples/sdk/offline-singing/unison_balance.py) · A `mix.wav` → B `sustain-level.wav` + `sustain-level.json`

```powershell
py -3 examples/sdk/offline-singing/check_sustain_level.py duet-lines
py -3 examples/sdk/offline-singing/duet_preview.py duet-lines/new --sustain-level
```

| Minimum relative mix power (dB) · 40 ms windows, 10 ms step | extended lead A → B | compact lead A → B |
|---|---:|---:|
| そら · /a/ | −1.165 → −0.716 | −1.575 → −1.020 |
| 青 · /o/ | −1.548 → −0.687 | −1.889 → −0.892 |

`10 log10(4 × sum(mix²) / sum(lead² + lower²))` · 48 kHz · RMS-matched A/B `extended-duet.wav` / `extended-ending.wav`

- 日本語　同じ音高・時刻・母音が重なる二声の試聴用です。両端 100 ms を除いて測り、80 パーセンタイルが −0.2 dB 未満なら、区間ごとに最大 2 dB 補います。最初と最後の 20 ms は元のままです。強い打ち消しや指定カーブは対象外です。位相や元の声部は変更しません。聴感は未評価です。
- English · This preview matches two voices by pitch, timing and vowel. Exclude 100 ms at each end for measurement. If the 80th percentile is below −0.2 dB, apply up to 2 dB per region, leaving the outer 20 ms dry. Deep cancellation and written bends are excluded. Phase and source stems stay unchanged. Listening remains open.
- Español · La escucha previa compara dos voces con la misma altura, tiempos y vocal. Se excluyen 100 ms en cada extremo al medir. Si el percentil 80 es inferior a −0,2 dB, se añaden hasta 2 dB por región y se conservan los 20 ms de cada extremo. Se excluyen cancelaciones profundas y curvas escritas. Se mantienen la fase y las pistas originales. Falta evaluar la naturalidad.
- 简体中文 · 试听时匹配音高、时刻和元音相同的两个声部。测量时去掉两端各 100 毫秒。若第 80 百分位低于 −0.2 dB，每段最多提升 2 dB，保留首尾各 20 毫秒。严重抵消和已有音高曲线的片段不处理。相位与原始分轨保持不变。听感尚未评估。

### [--linked-unison](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [A/B](../../../../../../examples/sdk/offline-singing/check_phrase_balance.py)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_balance.py phrase-balance
py -3 examples/sdk/offline-singing/duet_preview.py phrase-balance/new --linked-unison
```

| 48 kHz · 15 ms RMS · dB | --sustain-level | --linked-unison |
|---|---:|---:|
| /a/ → /no/ | +2.104 | +0.604 |
| /a/ → /mi/ | +5.402 | +3.902 |

- 日本語　前の母音終了の30 ms前と次の母音開始の20 ms後を比較。短い休符の後、二声の /m/ または /n/ と母音がそろって強め合うときに限り、長音補正に加えて一音節を最大1.5 dB抑えます。試聴評価は未実施です。
- English　Levels compare 30 ms before vowel end with 20 ms into the next vowel. After a short rest, trim up to 1.5 dB across a matching reinforced /m/ or /n/ and vowel, in addition to sustain correction. Listening pending.
- Español　Se comparan los niveles 30 ms antes del final de la vocal y 20 ms después del inicio de la siguiente. Tras una pausa breve, además de ajustar las notas largas, se atenúa hasta 1,5 dB la sílaba si ambas voces se refuerzan en /m/ o /n/ y en la vocal. Audición pendiente.
- 简体中文　比较前一个元音结束前 30 ms 与下一个元音开始后 20 ms 的电平。除长音校正外，短休止后仅在两声部的 /m/ 或 /n/ 和元音对齐且持续相互增强时，将该音节最多降低 1.5 dB。尚未听评。

`extended-m.wav` · `compact-m.wav` · `*-linked.wav`

A (`--sustain-level`) → 500 ms → B (`--linked-unison`) · RMS matched

`linked-unison.wav` + `linked-unison.json` · [linked_balance](../../../../../../examples/sdk/offline-singing/unison_balance.py)

#### [releaseFrames](../../../../../../examples/sdk/offline-singing/unison_balance.py) · 48 kHz

| 15 ms RMS · dB | 60 ms | adaptive | frames |
|---|---:|---:|---:|
| no → me | +1.341 | +0.367 | 1147 |
| mi → mano | +1.891 | +0.811 | 909 |

`extended-i-release.wav` · `compact-i-release.wav` · `*-release.wav`

A (fixed) → 500 ms → B (adaptive) · RMS matched

- 日本語　母音終了の65 ms前を基準に、終了60～8 ms前の最大上昇量を測定。末尾で音量が下がるときは補正を戻す時間を短くします。次の子音の波形は変わりません。
- English　Peak rise 60–8 ms before vowel end relative to 65 ms before the end. A falling tail shortens the gain release. The next consonant stays unchanged.
- Español　Subida máxima entre 60 y 8 ms antes del final de la vocal respecto al nivel 65 ms antes del final. Si el nivel final baja, la ganancia se recupera antes de la siguiente consonante, que queda intacta.
- 简体中文　以元音结束前 65 ms 的电平为基准，测量结束前 60 至 8 ms 的最大升幅。尾音减弱时缩短增益恢复时间，保留下一个辅音的原始波形。

## ja

「なみのね、oía」「no me iré、あのそら」「mi mano、あの青」の順に、`extended-lead.wav` で主旋律、`extended-full.wav` で二声を比較できます。前半が A、後半が B です。

B は A に、時間とともに変化するビブラートと長音の強弱を加えます。ノート全体を占める独立した母音では、400～600 ms の間で徐々に効果を強めます。語尾の音程は音の長さ、休符、曲末に応じて下げます。指定されたピッチカーブは維持します。`--vibrato-join` とは併用できません。表の音程は母音終了の 40 ms 前に PCM から指定音付近の周期を推定した値です。自然さは未評価です。

## en

Hear the melody in `extended-lead.wav` and both voices in `extended-full.wav`, A then B. B adds evolving vibrato and a swell to A. For separate vowels filling a note, their strength increases over durations of 400–600 ms. Release pitch depends on duration, rest and song ending. Written pitch curves remain intact. Incompatible with `--vibrato-join`. The table estimates pitch from local PCM periodicity near the score pitch 40 ms before vowel end. Naturalness remains unrated.

## es

Escuche la melodía en `extended-lead.wav` y las dos voces en `extended-full.wav`, primero A y luego B. B añade vibrato variable y un aumento gradual de intensidad. En vocales independientes que ocupan toda la nota, el efecto crece entre 400 y 600 ms de duración. El descenso tonal depende de la duración, la pausa y el final de la canción. Se conservan las curvas escritas. Es incompatible con `--vibrato-join`. La tabla estima el tono por la periodicidad local del PCM cerca de la nota, 40 ms antes del final de la vocal. Falta evaluar la naturalidad.

## zh

`extended-lead.wav` 为主旋律，`extended-full.wav` 为二声部，均先 A 后 B。B 增加随时间变化的颤音和长音强弱。对占满整个音符的独立元音，时长从 400 增至 600 毫秒时逐渐增强效果。收尾降调随时长、休止和全曲结尾变化。保留已写入的音高曲线。不能与 `--vibrato-join` 同用。表中音高是元音结束前 40 毫秒从 PCM 估算的目标音附近的周期所对应的音高偏差。自然度尚未评估。
