# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v3

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v3.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v3.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v3.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v3.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v3.md)

[Español](#es)


[下降する /n/ · Descending /n/ · /n/ descendente · 下行 /n/](phrase-v4.md)

[母音と音程カーブ · Vowel pitch curves · Curvas de tono en vocales · 元音音高曲线](connected-lines.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_phrase_v3.py) · [v2](phrase-v2.md) · [Gaps](bilingual-gaps.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_v3.py legato-demo
~~~

~~~text
--phrase-v3 = --phrase-v2 --syllable-slide --vowel-blend --vowel-level

なみのね、oía     /e/      /o/      /i/      /a/
fall.ostf       69  ↘    67  ↘    64  ↘    62     lead MIDI
rise.ostf       62  ↗    64  ↗    67  ↗    69     lead MIDI
lower           −12      −12      −12      −12    semitones
rest.ostf        10 ms gaps · v2 PCM = v3 PCM
~~~

| Maximum Δ dB per 5 ms · 30 ms Hann · v2 → v3 | fall | rise |
| --- | ---: | ---: |
| compact lead | 1.06 → 0.61 | 1.22 → 0.34 |
| compact lower | 0.88 → 0.64 | 0.41 → 0.29 |
| extended lead | 1.07 → 0.51 | 1.82 → 0.39 |
| extended lower | 0.63 → 0.41 | 0.42 → 0.32 |

## ja

例示エンジンで母音の響きと音程を一緒に移すには、v1・v2と併用せずに `--phrase-v3` を指定する。既定値は変わらない。別の歌詞単位で異なる母音が隣り合い、両側に12 msを超える長さがあり、指定ピッチカーブがない場合に、1〜12半音の音程差を滑らかにつなぐ。試聴には `fall-extended-duet.wav` と `rise-compact-lead.wav` などを使う。音量を合わせてv2、0.5秒の無音、v3の順に収録。

表は各境界の60 ms前から20 ms後までの音量変化を測り、3境界の最大値を示す。この24か所すべてで減少した。10 msの矩形窓では低声で増加する例もある。発振位相から求めた1サンプルあたりの最大音程変化は200〜300セントから0.18セント未満になり、境界で目標音に到達。24か所で途中再開を確認。自然さと明瞭度は未試聴。

## en

Select only one phrase version. The optional v3 example combines pitch slides, vowel blending and level control without changing defaults. For distinct adjacent vowels in separate lyric units, the slide covers 1–12 semitones with more than 12 ms available on both sides and no authored pitch curve. Try `fall-extended-duet.wav` or `rise-compact-lead.wav`. Each plays RMS-matched v2, 0.5 s silence, then v3.

The table takes the largest of three level steps measured from 60 ms before to 20 ms after each boundary. Steps decreased at all 24 tested joins. Some lower-part steps also increased with 10 ms rectangular windows. The largest oscillator pitch step per sample fell from 200–300 cents to below 0.18 cent and reached the target at the boundary. All 24 resumes matched. Listening and intelligibility pending.

## es

Elige una sola versión. La opción v3 del ejemplo combina deslizamiento tonal, mezcla de vocales y control del nivel sin cambiar los valores predeterminados. Une vocales distintas de unidades consecutivas con 1–12 semitonos de diferencia, más de 12 ms por lado y sin curvas explícitas. En `fall-extended-duet.wav` y `rise-compact-lead.wav` se escucha v2, 0,5 s de silencio y v3 con niveles RMS igualados.

La tabla muestra el mayor cambio de nivel de las tres uniones entre 60 ms antes y 20 ms después de cada límite. Disminuyó en las 24 uniones evaluadas. Con ventanas rectangulares de 10 ms también hubo aumentos en la voz grave. El salto máximo del oscilador por muestra pasó de 200–300 a menos de 0,18 centésimas de semitono y alcanzó la nota objetivo en el límite. Coincidieron las 24 reanudaciones. Falta evaluar naturalidad e inteligibilidad de oído.

## zh

一次只选一个版本。示例选项 v3 同时启用滑音、元音混合与电平控制，默认设置不变。不同歌词单元的相邻元音不同时，若两侧均超过 12 ms 且无指定音高曲线，可平滑连接相差 1–12 个半音的音符。`fall-extended-duet.wav` 和 `rise-compact-lead.wav` 先播放 v2，静音 0.5 秒后播放 v3，已匹配 RMS 电平。

表格取三处边界前 60 ms 至后 20 ms 内的最大电平变化。本次测试的 24 处均减小。使用 10 ms 矩形窗时部分低声部也有增大。振荡器每个采样点的最大音高变化从 200–300 音分降至 0.18 音分以下，并在边界达到目标音高。24 处断点续合成结果一致。自然度和清晰度尚待试听。

## /e/ → /o/ · vowellevel4

[check_e_to_o.py](../../../../../../examples/sdk/offline-singing/check_e_to_o.py) · `python examples/sdk/offline-singing/check_e_to_o.py eo-demo`

| Δ dB per 5 ms · 30 ms Hann | fall | rise |
| --- | ---: | ---: |
| compact lead | 0.191 → 0.105 | 0.171 → 0.071 |
| compact lower | 0.205 → 0.105 | 0.251 → 0.111 |
| extended lead | 0.200 → 0.153 | 0.287 → 0.116 |
| extended lower | 0.099 → 0.049 | 0.215 → 0.095 |

**日本語**　この表は同じ v3 内で「え→お」の補正だけを切り替えた比較。前の母音の末尾60 ms以内で、16 msのハン窓を使って音量の山と谷を抑える。原調と上下3半音の計24例で最大変化が減少。原調8例は発振位相と途中再開も一致。`rise-compact-1.wav` は上行の低声、`fall-extended-0.wav` は下行の上声。前半が補正前。自然さは未評価。

**English**　This table isolates the /e/ → /o/ correction within v3. A 16 ms Hann window guides gain over at most the final 60 ms of /e/. The largest level step decreased in all 24 cases including transpositions by ±3 semitones. Phase and resumes matched on the eight original-key examples. Hear the rising lower part in `rise-compact-1.wav` or the falling lead in `fall-extended-0.wav`, uncorrected first. Listening pending.

**Español**　Esta tabla aísla la corrección de /e/ → /o/ en v3. Una ventana Hann de 16 ms guía el ajuste en los últimos 60 ms de /e/. El cambio máximo disminuyó en los 24 casos, incluidas las transposiciones de ±3 semitonos. Fase y reanudación coincidieron en los ocho ejemplos originales. `rise-compact-1.wav` contiene la voz grave ascendente y `fall-extended-0.wav` la principal descendente, primero sin corrección. Falta la escucha.

**简体中文**　该表仅对比 v3 内 /e/ → /o/ 的补偿效果。在 /e/ 末尾最多 60 ms 内用 16 ms Hann 窗调整增益。包括上下移调 3 个半音在内的 24 例中，最大电平变化均减小。原调 8 例的相位和断点续合成一致。`rise-compact-1.wav` 为低声部上行，`fall-extended-0.wav` 为主声部下行，先播放补偿前的版本。尚待试听。

## MIDI 50 → 52–62

[check_rising_o.py](../../../../../../examples/sdk/offline-singing/check_rising_o.py) · `python examples/sdk/offline-singing/check_rising_o.py rising-demo`

| Semitones | compact · Δ dB | extended · Δ dB |
| ---: | ---: | ---: |
| +2 | 0.208 → 0.111 | 0.184 → 0.095 |
| +4 | 0.137 → 0.137 | 0.049 → 0.049 |
| +5 | 0.086 → 0.086 | 0.090 → 0.090 |
| +7 | 0.100 → 0.093 | 0.172 → 0.139 |
| +9 | 0.239 → 0.191 | 0.193 → 0.156 |
| +12 | 0.195 → 0.195 | 0.119 → 0.119 |

**日本語**　低声で「え」から「お」へ上がるとき、移行先の音程から1周期の長さを見積もる。最後の周期が直前の周期とそれ以前の平均より強い場合に、末尾40 ms以内で最大0.5 dBまで音量を補う。表はこの補正だけを切り替えた最大音量変化の比較。全12例で目標音程への到達と波形の途中再開を確認。波形が変わった6例だけ比較WAVを出力する。例は `compact-2.wav` と `extended-9.wav`。補正前、補正後の順で、聴感は未評価。

**English**　For rising /e/ → /o/, estimate the final period from the destination pitch. If it is stronger than the preceding cycle and earlier average, ease the rise over the last 40 ms with up to 0.5 dB of gain. The table isolates this change in the maximum level step. All 12 low-part trials reached the target pitch and resumed exactly. Only the six changed cases produce matched WAVs, e.g. `compact-2.wav` and `extended-9.wav`, uncorrected first. Listening pending.

**Español**　En el ascenso /e/ → /o/ se estima el período final a partir de la nota de destino. Si supera al ciclo anterior y a la media previa, se suaviza la subida en los últimos 40 ms con hasta 0,5 dB de ganancia. La tabla aísla el efecto sobre el cambio máximo de nivel. Los 12 casos graves llegaron al tono previsto y se reanudaron exactamente. Solo los seis casos modificados generan WAV igualados, como `compact-2.wav` y `extended-9.wav`, primero sin corrección. Falta la escucha.

**简体中文**　/e/ → /o/ 上行时，根据目标音高估算末周期。若末周期强于前一周期和更早的平均值，在最后 40 ms 内用最多 0.5 dB 的增益平滑上升。表格仅对比该处理对最大电平变化的影响。低声部 12 例均到达目标音高，断点续合成完全一致。只为波形改变的 6 例生成匹配音量的 WAV，如 `compact-2.wav` 和 `extended-9.wav`，先播放补偿前的版本。尚待试听。

## 120 → 200–320 BPM · shortslide

[check_direct_short_fall.py](../../../../../../examples/sdk/offline-singing/check_direct_short_fall.py) · `python examples/sdk/offline-singing/check_direct_short_fall.py short-demo`

| BPM | ms | −7 · cents/sample | −12 · cents/sample |
| ---: | ---: | ---: | ---: |
| 200 | 100 | PCM = | PCM = |
| 201 | 99.5 | 700 → 0.660 | 1200 → 1.131 |
| 250 | 80 | 700 → 0.850 | 1200 → 1.456 |
| 320 | 62.5 | 700 → 2.100 | 1200 → 3.600 |

**日本語**　v3 の滑音と音量制御を併用すると、短い母音にも既存の短音向け処理が効く。前後の短い方の最大3分の1を使い、12〜28 msで最長10 msの短い滑音を加え、40〜85 msで通常の滑音へ移る。サンプル単位に丸めてゼロなら滑音なし。表は「え→お」の発振位相から求めた最大音程変化。100 msでは旧版とPCM一致。80 msで16か所の再開を検証。音量補正は滑音より先に始まる場合がある。`compact-12.wav` は1オクターブ、`extended-7.wav` は完全5度の下行。いずれも音量を合わせた旧版→新版。自然さは未試聴。

**English**　Combining slide and level control as in v3 extends the existing brief-vowel ramp to plain vowels. Use at most one third of the shorter gate, introducing up to 10 ms of glide over 12–28 ms and transitioning to the regular slide over 40–85 ms. Zero rounded frames means no slide. The table reports peak oscillator pitch steps across /e/ → /o/. The 100 ms PCM matched the prior version. Sixteen resumes matched at 80 ms. Gain adjustment can precede the slide. Hear an octave in `compact-12.wav` and a fifth in `extended-7.wav`, RMS-matched old then new. Listening pending.

**Español**　Al combinar deslizamiento y control de nivel como en v3, se aplica la rampa breve a las vocales simples. Se usa como máximo un tercio de la vocal más corta y se introducen hasta 10 ms de deslizamiento entre 12 y 28 ms, pasando a la rampa normal entre 40 y 85 ms. Si se redondea a cero muestras, no hay deslizamiento. La tabla muestra el salto tonal máximo del oscilador en /e/ → /o/. A 100 ms el PCM coincidió con la versión anterior. A 80 ms coincidieron 16 reanudaciones. La ganancia puede cambiar antes del deslizamiento. `compact-12.wav` contiene una octava y `extended-7.wav` una quinta descendente, primero la versión anterior con niveles igualados. Falta la escucha.

**简体中文**　像 v3 一样同时启用滑音与电平控制时，普通元音也可使用短元音滑音。滑音最多占较短元音的三分之一，在 12–28 ms 之间逐步引入最长 10 ms 的滑音，40–85 ms 之间过渡至常规滑音。取整为零个采样时无滑音。表中为 /e/ → /o/ 的振荡器最大音高步幅。100 ms 时 PCM 与旧版相同。80 ms 时验证了 16 处断点续合成。增益调整可能早于滑音。`compact-12.wav` 为下行八度，`extended-7.wav` 为下行纯五度，均匹配了电平，先旧后新。尚待试听。

## 120 → 125 BPM · shortslide2

[check_direct_fast_glide.py](../../../../../../examples/sdk/offline-singing/check_direct_fast_glide.py) · `python examples/sdk/offline-singing/check_direct_fast_glide.py quick-demo`

| /e/ → /o/ · ms | Semitones | Peak cents/sample · shortslide → shortslide2 |
| ---: | ---: | ---: |
| 25 | −7 | 700 → 2.893 |
| 40 | −12 | 1200 → 3.750 |
| 42 | +7 | 240.625 → 2.187 |
| 50 | +12 | 17.821 → 3.750 |
| 60 | −12 | 4.500 → 3.750 |
| 62.5 | −12 | PCM = |

**日本語**　40 msの前後で音程が急に飛ばないように、短い滑音を使う。表は2声、2設定で測った発振位相からの音程変化。25〜60 msの20例で「え」の前半のPCMと最初の3分の2の音程を維持。40、42 msで計16か所の途中再開が一致。`compact-80.wav` は40 msの下行、`extended-84.wav` は42 msの上行。ファイル名の数値はティック。音量を合わせた旧版→新版で、明瞭度と自然さは未試聴。

**English**　The short glide avoids a pitch jump near 40 ms. The table uses oscillator phase for two voices and two profiles. All 20 trials at 25–60 ms preserved the first half of /e/ in PCM and held pitch through the first two thirds. Sixteen resumes matched at 40 and 42 ms. Compare the 40 ms descent in `compact-80.wav` and 42 ms rise in `extended-84.wav`. Numbers are ticks. Each plays RMS-matched old then new. Intelligibility and naturalness remain unjudged.

**Español**　El deslizamiento breve evita el salto de tono cerca de 40 ms. La tabla usa la fase del oscilador en dos voces y dos perfiles. En las 20 pruebas de 25–60 ms se conservó el PCM de la primera mitad de /e/ y el tono de los primeros dos tercios. Coincidieron 16 reanudaciones a 40 y 42 ms. `compact-80.wav` contiene el descenso de 40 ms y `extended-84.wav` el ascenso de 42 ms. Los números indican ticks. Primero suena la versión anterior con niveles igualados. Falta evaluar claridad y naturalidad.

**简体中文**　短滑音可避免在 40 ms 附近突然跳音。表中数据来自两个声部和两种配置的振荡器相位。25–60 ms 的 20 例均保持 /e/ 前半段的 PCM 和前三分之二的音高。40 和 42 ms 下的 16 处断点续合成一致。`compact-80.wav` 为 40 ms 下行，`extended-84.wav` 为 42 ms 上行。文件名数字表示 tick。已匹配电平，先旧后新。清晰度和自然度尚待试听。

## なみのね、oía · quickcore

[check_quick_ne_core.py](../../../../../../examples/sdk/offline-singing/check_quick_ne_core.py) · `python examples/sdk/offline-singing/check_quick_ne_core.py ne-demo`

~~~text
120 → 125 BPM · 48 kHz
/n/             /e/ 40 ms                              /o/
                |---------------------------------------|
                | exact first half  |                   |
                             | middle third |
                                      | tract overlap   |
~~~

| /e/ · ms | compact lead · dB | compact lower · dB | extended lead · dB | extended lower · dB |
| ---: | ---: | ---: | ---: | ---: |
| 25 | −6.22 → −25.73 | −4.92 → −29.14 | −2.58 → −25.88 | −4.86 → −29.74 |
| 40 | −8.40 → −28.22 | −7.40 → −28.92 | −4.45 → −26.88 | −6.92 → −29.58 |
| 50 | −13.03 → −25.55 | −10.07 → −25.97 | −6.57 → −24.21 | −10.10 → −24.88 |
| 59 | −20.07 → −25.25 | −14.33 → −25.74 | −12.12 → −24.97 | −13.77 → −26.25 |

**日本語**　v3で短い「ね」を歌うとき、次の「お」の響きを混ぜる時期を遅らせる。先行する /n/ はそのまま。明示的なピッチカーブ、保持、再発音、専用の短母音設定は対象外。表は同じ音高・開始位置で160 ms歌った /e/ に対する、短い母音の中央3分の1の波形誤差。差分のエネルギーを基準区間のエネルギーで割り、dBで表した。数値が低いほど基準に近い。60 msの対照は変更なし。`compact-50.wav` は25 ms、`extended-80.wav` は40 msの音量を合わせたデュエットで、旧版が先。聞き取りやすさと自然さは未評価。

**English**　In v3, delay the incoming /o/ resonance during a brief /ne/. The preceding /n/ stays intact. Explicit curves, holds, reattacks and dedicated short-vowel options are excluded. The table compares the middle third of /e/ with an aligned 160 ms /e/ at the same pitch. Values are residual energy relative to reference energy in dB. More negative means closer. The 60 ms controls were identical. Compare RMS-matched duets in `compact-50.wav` (25 ms) and `extended-80.wav` (40 ms), prior version first. Intelligibility and naturalness are unassessed.

**Español**　En v3 se retrasa la resonancia de /o/ durante una /ne/ breve, conservando la /n/ anterior. Se excluyen curvas explícitas, prolongaciones, reataques y opciones específicas para vocales breves. La tabla compara el tercio central de /e/ con una /e/ de 160 ms alineada y del mismo tono. Mide la energía del error respecto a la referencia en dB. Un valor más negativo indica mayor similitud. Los controles de 60 ms coincidieron. Los dúos `compact-50.wav` (25 ms) y `extended-80.wav` (40 ms) tienen niveles igualados, primero la versión anterior. Falta evaluar claridad y naturalidad.

**简体中文**　v3 在短 /ne/ 中推迟混入下一元音 /o/ 的共振，保留前面的 /n/。不处理显式音高曲线、延音、重新起音或专用短元音设置。表中把 /e/ 中间三分之一的波形与起点和音高相同的 160 ms /e/ 对比，用 dB 表示误差能量与参考能量之比。数值越低越接近参考。60 ms 对照波形一致。二重唱 `compact-50.wav`（25 ms）和 `extended-80.wav`（40 ms）已匹配电平，先播放旧版。清晰度与自然度尚待试听。

## me oía · se oía · quickcore2

[check_unequal_vowel_core.py](../../../../../../examples/sdk/offline-singing/check_unequal_vowel_core.py) · `python examples/sdk/offline-singing/check_unequal_vowel_core.py unequal-demo`

~~~text
120 → 125 BPM · 48 kHz
               /m/ or /s/ | /e/ 20 ms | /o/ 80 ms                   | /i/
                    ← 6 ms |← 960 fr → |←          3840 fr         → |
~~~

| 20 ms /e/ → 80 ms /o/ · dB | compact lead | compact lower | extended lead | extended lower |
| --- | ---: | ---: | ---: | ---: |
| /me/ | −6.25 → −25.59 | −5.10 → −19.90 | −2.49 → −17.80 | −4.94 → −17.26 |
| /se/ | −6.42 → −21.72 | −4.97 → −17.71 | −3.40 → −17.52 | −5.55 → −14.80 |

**日本語**　12〜16 msで次の母音に移る区間を徐々に後半へ寄せ、20 ms付近での急な切り替えを防ぐ。上表は前節と同じ中央3分の1の相対波形誤差。「え／お」が15／40、19.5／25、20／80、40／10 msの32例で減少。12／80、20.5／80 msの対照はPCM一致。/m/ は全区間一致。/s/ は母音の冒頭に合わせて末尾6 msの音量が最大約0.008 dB変化した。`compact-me.wav`、`extended-se.wav` は旧→新の音量を合わせた比較。聴感は未評価。

**English**　As duration increases from 12 to 16 ms, move the transition into the second half to avoid a switch at 20 ms. The table uses the middle-third relative waveform error above. It fell in 32 trials with /e/ and /o/ lasting 15/40, 19.5/25, 20/80 or 40/10 ms. PCM matched at 12/80 and 20.5/80 ms. All /m/ samples matched. Vowel onset balancing changed the final 6 ms of /s/ by at most about 0.008 dB RMS. Hear matched old then new in `compact-me.wav` and `extended-se.wav`. Listening pending.

**Español**　Entre 12 y 16 ms se desplaza gradualmente la transición a la segunda mitad para evitar un cambio brusco a los 20 ms. El error relativo del tercio central de la tabla anterior disminuyó en 32 pruebas con /e/ y /o/ de 15/40, 19,5/25, 20/80 o 40/10 ms. El PCM coincidió a 12/80 y 20,5/80 ms. La /m/ se conservó íntegra. Los últimos 6 ms de /s/ variaron como máximo unos 0,008 dB RMS por el ajuste al inicio de la vocal. `compact-me.wav` y `extended-se.wav` presentan primero la versión anterior con niveles igualados. Falta la escucha.

**简体中文**　时长从 12 增至 16 ms 时逐步将过渡移至后半段，避免在 20 ms 附近突变。表中沿用上一节中间三分之一的相对波形误差。/e/ 与 /o/ 分别为 15/40、19.5/25、20/80、40/10 ms 的 32 例误差均减小。12/80 和 20.5/80 ms 对照的 PCM 一致。/m/ 全段不变。受元音起始电平调整影响，/s/ 末尾 6 ms 的 RMS 变化最大约 0.008 dB。`compact-me.wav` 和 `extended-se.wav` 已匹配音量，先旧后新。尚待试听。

## /e/ → /o/ → /i/ · shortoi

[check_inner_o.py](../../../../../../examples/sdk/offline-singing/check_inner_o.py) · `python examples/sdk/offline-singing/check_inner_o.py inner-demo`

~~~text
me oía · 120 → 125 BPM · 48 kHz
/e/ 40 ms       | /o/ 10 ms         | /i/ ...
1920 frames     | 480 frames        |
unchanged       | retain → fade out | unchanged
~~~

| /o/ · ms | compact lead · dB | compact lower · dB | extended lead · dB | extended lower · dB |
| ---: | ---: | ---: | ---: | ---: |
| 8 | −3.11 → −26.45 | −0.39 → −26.97 | −3.52 → −27.97 | +0.68 → −24.59 |
| 10 | −3.30 → −28.55 | −2.01 → −17.28 | −3.18 → −28.56 | −3.15 → −20.84 |
| 12 | −1.79 → −20.38 | −1.55 → −25.44 | −1.89 → −20.05 | −1.99 → −27.33 |
| 14 | −4.19 → −8.74 | −3.51 → −7.85 | −5.83 → −10.05 | −4.39 → −9.07 |

**日本語**　v3 で /i/ へ移る直前の短い /o/ に、同じ声帯振動から作った /o/ の響きを重ね、後半で消す。表は /o/ の開始時点の状態から160 msに延ばした基準音に対する中央3分の1の相対波形誤差。数値が低いほど基準に近い。5・16 msの対照、前後のPCMと再開状態は一致。補正区間のRMS差は−0.83〜+0.43 dB。`compact-m-10.wav` と `extended-s-12.wav` は全体の音量を合わせた旧→新。明瞭度と自然さは未試聴。

**English**　Before /i/, v3 adds a parallel /o/ resonance driven by the same pulses and fades it out over the second half of the short /o/. The table gives middle-third error energy relative to a 160 ms /o/ extended from the same onset state. Lower is closer. The 5 and 16 ms controls, surrounding PCM and checkpoints matched. Local RMS changed by −0.83 to +0.43 dB. Hear matched old then new in `compact-m-10.wav` and `extended-s-12.wav`. Intelligibility and naturalness unassessed.

**Español**　Antes de /i/, v3 añade una resonancia paralela de /o/ con los mismos pulsos y la desvanece en la segunda mitad de /o/. La tabla mide el error relativo del tercio central frente a una /o/ de 160 ms desde el mismo estado inicial. Un valor menor indica mayor similitud. Coincidieron los controles de 5 y 16 ms, el PCM circundante y los estados de reanudación. El RMS local varió entre −0,83 y +0,43 dB. `compact-m-10.wav` y `extended-s-12.wav` presentan primero la versión anterior con niveles globales igualados. Falta evaluar claridad y naturalidad.

**简体中文**　v3 在 /i/ 前用同一组声门脉冲并行生成 /o/ 的共振，在短 /o/ 的后半段淡出。表中为中间三分之一的相对波形误差，参考音从相同起始状态延长到 160 ms。数值越低越接近参考。5 和 16 ms 的对照、前后 PCM 及续合成状态均一致。局部 RMS 变化为 −0.83 至 +0.43 dB。`compact-m-10.wav` 和 `extended-s-12.wav` 已匹配整体音量，先旧后新。清晰度和自然度尚待试听。

## /o/ · shortoi2

[check_inner_o_balance.py](../../../../../../examples/sdk/offline-singing/check_inner_o_balance.py) · `python examples/sdk/offline-singing/check_inner_o_balance.py balance-demo`

~~~text
/e/           /o/ 12 ms · 576 frames            /i/
              |    first half   |   last half   |
              |  unchanged 384 frames |  gain   | unchanged
~~~

| 12 ms /o/ · RMS second half − first half | shortoi | shortoi2 |
| --- | ---: | ---: |
| compact lead | −1.500 dB | −1.128 dB |
| compact lower | −0.934 dB | −0.524 dB |
| extended lead | −1.990 dB | −1.441 dB |
| extended lower | −1.515 dB | −1.094 dB |

**日本語**　2つの共振音が打ち消し合い、かつ /o/ 後半が前半より弱い場合だけ、最後の3分の1を最大1.5 dB補う。8〜14 msの16例中13例で落ち込みが減り、3例はPCM一致。5・16 msの対照8例も一致。表は母音内の音量差。`extended-s-12.wav` などは全体の音量を合わせ、今回の補正だけを切り替えた旧→新の比較。自然さは未試聴。

**English**　When the resonances partially cancel and the second half of /o/ is quieter, lift only the final third by at most 1.5 dB. The drop decreased in 13 of 16 cases at 8–14 ms. Three others and eight controls at 5 and 16 ms matched exactly. The table measures level differences within /o/. RMS-matched pairs such as `extended-s-12.wav` isolate this correction, original first. Listening pending.

**Español**　Si las resonancias se cancelan parcialmente y la segunda mitad de /o/ es más débil, se eleva solo el último tercio hasta 1,5 dB. La caída disminuyó en 13 de 16 casos de 8–14 ms. Los otros tres y ocho controles de 5 y 16 ms coincidieron exactamente. La tabla mide el cambio dentro de /o/. Los pares como `extended-s-12.wav` aíslan la corrección con niveles globales igualados, primero la versión anterior. Falta la escucha.

**简体中文**　仅当两路共振部分抵消且 /o/ 后半段较弱时，将最后三分之一的电平最多提升 1.5 dB。8–14 ms 的 16 例中有 13 例降幅减小，另 3 例和 5、16 ms 的 8 个对照波形完全一致。表中为 /o/ 内部的电平差。`extended-s-12.wav` 等文件仅对比这项补偿，已匹配整体电平，先旧后新。尚待试听。
