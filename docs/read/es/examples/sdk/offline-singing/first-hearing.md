# OSTF 6.0.0 · offline-singing/0.2 · 初聴 / First hearing / Primera escucha / 首次听写

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/first-hearing.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/first-hearing.md) [![Español](../../../../../images/nav/lang-es.svg)](first-hearing.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/first-hearing.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/first-hearing.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Generator](../../../../../../examples/sdk/offline-singing/first_hearing.py) · [Player template](../../../../../../examples/sdk/offline-singing/first-hearing.html) · [Audio checks](../../../../../../examples/sdk/offline-singing/check_first_hearing.py) · [Simulated controls](../../../../../../examples/sdk/offline-singing/check_first_hearing.mjs) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/first_hearing.py hearing
python examples/sdk/offline-singing/check_first_hearing.py hearing
node examples/sdk/offline-singing/check_first_hearing.mjs
# 保存後 · After listening · Tras escuchar · 保存后
python examples/sdk/offline-singing/first_hearing.py hearing hearing.json
~~~

~~~text
8 .ostf × 2 profiles → 16 RMS-matched lead clips · 48 kHz, mono PCM16
21600                 48000                     86400     86880
| 120 BPM              | 100 BPM                  | 10 ms tail |
|                  1.35 s                         |
hearing/A.html     JA → ES × 4     ES → JA × 4     randomized order
hearing/B.html     same order, opposite singer on every phrase
hearing/key.json   evaluator only
~~~

<a id="ja"></a>
## 日本語

新しいフォルダーに生成し、試聴者ごとに A.html か B.html の片方だけを渡します。各版では8つの異なる歌詞を聴きます。初回の回答を確定すると編集できなくなり、聴き直し用の別欄が使えます。空欄は未回答です。ページを閉じる前に hearing.json を保存します。再読み込みは新しいセッションになります。

集計には元のフォルダー全体と回答を使います。firstMatch は確定済みの初回、repeatMatch は再生を2回以上終えた回答です。空白・句読点・大文字小文字・全半角・基本のかな表記の違いを吸収して全文一致を数えます。漢字の読みや別の正しい表記は自動判定せず、原文と回答で確認します。再生回数はこのページ内で完了した回数です。過去の試聴経験は判定できません。自然さは[別の比較](blind-expression.md)で記録します。

<a id="en"></a>
## English

Generate into a new folder and give each listener only A.html or B.html. Each contains eight distinct lyrics. Locking the first answer makes it read-only and allows a separate replay answer. Blanks are unanswered. Save hearing.json before closing. Reloading starts a new session.

Keep the original folder for scoring. firstMatch counts locked first responses and repeatMatch uses responses after two or more completed plays. Exact matching normalizes spacing, punctuation, case, width and basic kana variants. Review kanji readings and alternative spellings manually. Play counts cover completed plays on this page only. Prior exposure is unknown. Record naturalness [separately](blind-expression.md).

<a id="es"></a>
## Español

Genera una carpeta nueva y entrega solo A.html o B.html a cada oyente. Hay ocho letras distintas. Al confirmar la primera respuesta queda bloqueada y se puede repetir el audio para escribir otra respuesta. Los campos vacíos no cuentan. Guarda hearing.json antes de cerrar. Recargar inicia otra sesión.

Conserva la carpeta original para evaluar. firstMatch usa las primeras respuestas confirmadas y repeatMatch las registradas tras dos reproducciones completas o más. Se compara el texto completo normalizando espacios, puntuación, mayúsculas, ancho y variantes básicas de kana. Revisa manualmente los kanji y otras grafías. Solo se cuentan las reproducciones completas de esta página. No se conoce la exposición previa. Evalúa la naturalidad [por separado](blind-expression.md).

<a id="zh"></a>
## 简体中文

生成到新目录，每位听评者只拿到 A.html 或 B.html 其中一份。每份含八段不同歌词。确认首次回答后该栏只读，重听后可在另一栏输入。空白算作未回答。关闭前保存 hearing.json。刷新会开始新会话。

汇总时保留原目录。firstMatch 统计已确认的首次回答，repeatMatch 统计完整播放至少两次后的回答。全文匹配会统一空格、标点、大小写、全半角和基本假名写法。汉字读音和其他可能正确的写法需人工复核。只记录本页完整播放的次数，无法确定此前是否听过。自然度请[单独评估](blind-expression.md)。

## 母音の入り / Vowel onset / Entrada de vocal / 元音起始

[PCM comparison](../../../../../../examples/sdk/offline-singing/check_air_onset.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_air_onset.py hearing comparison
~~~

| IPA | n | dB before | dB after | lower |
|---|---:|---:|---:|---:|
| s | 8 | 10.12 | 6.55 | 8 |
| t | 12 | 8.15 | 5.91 | 12 |
| k | 16 | 5.40 | 4.53 | 15 |
| h | 4 | 5.12 | 5.03 | 2 |
| p | 4 | 4.56 | 4.14 | 3 |

`--s-release --s-onset-level --air-onset-level --s-tract-bridge --s-rise-control` · `--air-onset-level` → requires `--settle-entry` · 48 kHz

**日本語**　初聴の後に比較してください。新しい出力先に、同じ主旋律を旧設定、0.5秒の無音、新設定の順でRMSをそろえて保存します。上記5項目を併用し、空気音後の補正は息の後の弱い母音の最初の6 msだけを最大4.5 dB持ち上げます。表は母音開始の10 ms前から30 ms後まで、隣り合う5 ms区間のRMS差の絶対値を測り、接続ごとの最大値を平均したものです。112か所中40か所で低下し、残りは同じでした。自然さと聞き取りやすさは未評価です。

**English** · Listen after transcription. A new folder receives RMS-matched leads in the order previous, 0.5 s silence, current. The five options above are combined. The airflow correction lifts only the first 6 ms of weak vowels after airflow by up to 4.5 dB. From −10 to +30 ms around each vowel, average the largest absolute difference between adjacent 5 ms RMS levels per join. Of 112 joins, 40 decreased and the rest stayed equal. Naturalness and intelligibility remain untested.

**Español** · Escuche después del dictado. La carpeta nueva contiene voces con igual RMS en orden anterior, silencio de 0,5 s y actual. Se combinan las cinco opciones indicadas. La corrección del flujo de aire eleva hasta 4,5 dB los primeros 6 ms de vocales débiles tras el flujo de aire. Entre −10 y +30 ms respecto al inicio de la vocal se promedia el máximo por unión de las diferencias absolutas entre niveles RMS consecutivos de 5 ms. De 112 uniones, 40 bajaron y las demás quedaron iguales. Falta evaluar naturalidad e inteligibilidad.

**简体中文**　请先听写再试听。新目录中的主唱音频按旧设置、静音 0.5 秒、新设置排列，RMS 已匹配。同时开启以上五项。气流补偿仅将气流后较弱的元音前 6 ms 提升最多 4.5 dB。在元音开始前 10 ms 至开始后 30 ms 内，取相邻 5 ms 窗口的 RMS 电平差绝对值的最大值，再按衔接点求平均。112 处中 40 处降低，其余不变。自然度和清晰度尚未听评。

## /s/ → 母音 / Vowel / Vocal / 元音

[Isolated comparison](../../../../../../examples/sdk/offline-singing/check_s_tract.py) · `--s-tract-bridge` + `--s-release`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_tract.py hearing tract
~~~

~~~text
           −6 ms         −1 ms        0
/s/ ─────────┤ + resonances ├─────────┤ vowel ─────
5 ms step       7.26 → 6.55 dB   (n = 8)
~~~

**日本語**　初聴後に、追加処理のみを切り替えた同音量の比較を聴けます。/s/ の末尾で次の母音の共鳴を強めます。最後の1 msと母音は8例すべてで同一。6例で段差が縮まり、/se/ の2例は不変です。8サンプル移動平均と一次差分のRMS変化は平均でそれぞれ +6.70、+0.055 dB。周波数成分の目安で、聞き取りやすさは未評価です。

**English** · After transcription, compare matched clips toggling only this option. It strengthens the next vowel’s resonances under fading /s/. The last millisecond and vowel stayed identical in all eight cases. Six steps decreased and two /se/ steps stayed equal. Mean RMS changes of an eight-sample moving average and first difference were +6.70 and +0.055 dB. These are spectral proxies. Intelligibility remains untested.

**Español** · Tras el dictado, compare las muestras niveladas cambiando solo esta opción. Se refuerzan las resonancias de la vocal siguiente al final de /s/. El último milisegundo y la vocal se conservaron en los ocho casos. Se redujeron seis saltos y dos de /se/ quedaron iguales. El RMS de la media móvil de ocho muestras y de la primera diferencia cambió en promedio +6,70 y +0,055 dB. Son indicadores espectrales. Falta evaluar la inteligibilidad.

**简体中文**　听写后可试听仅切换此选项的RMS 匹配参考片段。该选项在 /s/ 末尾加强后续元音的共鸣。八处的最后 1 ms 和元音均不变。六处电平差减小，两处 /se/ 不变。八点移动平均与一阶差分的 RMS 平均变化为 +6.70 和 +0.055 dB。两者仅反映频谱趋势，可懂度尚未听评。

## 母音の音量上昇 / Vowel rise / Subida de la vocal / 元音起音

[Isolated comparison](../../../../../../examples/sdk/offline-singing/check_s_rise.py) · `--s-rise-control` + `--s-onset-level`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_s_rise.py hearing rise
~~~

| /se/ · dB | 1 ms | 2 ms | 3 ms | 4 ms | 5 ms |
|---|---:|---:|---:|---:|---:|
| compact | 5.49 → 5.17 | 7.05 → 6.45 | 11.38 → 9.18 | 10.09 → 7.49 | 8.75 → 6.41 |
| extended | 6.28 → 6.28 | 7.12 → 6.44 | 11.35 → 8.91 | 10.15 → 7.22 | 9.23 → 6.59 |

**日本語**　初聴後に `rise/compact.wav` と `rise/extended.wav` を聴き比べます。各ファイルは補正前、0.5秒の無音、補正後の順です。/s/ 後の母音で最初の5 msから次の5 msへの上昇が6 dBを超える場合、2.5〜20 msの間で最大4 dB下げます。表は母音開始にそろえた各幅の隣接RMS差の最大絶対値です。5母音×5音程×2声種の試験で30例が変化し、5 msの段差は全例で増加なし。聴感は未評価です。

**English** · After transcription, play `rise/compact.wav` and `rise/extended.wav`. Each contains matched before and after clips separated by 0.5 s. If the second 5 ms after /s/ exceeds the first by over 6 dB, ease the rise by up to 4 dB between 2.5 and 20 ms. The table shows maximum absolute adjacent RMS differences aligned to vowel onset at each width. Of five vowels × five pitches × two profiles, 30 probes changed and none increased the 5 ms step. Listening is pending.

**Español** · Tras el dictado, escuche los dos WAV de `rise`, cada uno con el antes y el después separados por 0,5 s. Si los segundos 5 ms tras /s/ superan a los primeros en más de 6 dB, se atenúa hasta 4 dB entre 2,5 y 20 ms. La tabla indica la máxima diferencia absoluta entre niveles RMS contiguos alineados al inicio de la vocal. De cinco vocales × cinco alturas × dos perfiles, cambiaron 30 casos y en ninguno aumentó el salto de 5 ms. Falta la evaluación auditiva.

**简体中文**　听写后再试听 `rise` 中的两个 WAV。每个文件先播放处理前的音频，静音 0.5 秒，再播放处理后的音频。若 /s/ 后元音的第二个 5 ms 比第一个高出 6 dB 以上，则在 2.5 至 20 ms 内最多衰减 4 dB。表中为对齐元音起点后各窗口宽度的相邻 RMS 电平差绝对值的最大值。五个元音、五个音高、两种声线共 50 例，其中 30 例有变化，均未增大 5 ms 电平差。尚未听评。

## 息と音程 / Breath and pitch / Aire y afinación / 气息与音高

[PCM measurements](../../../../../../examples/sdk/offline-singing/check_phrase_contour.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · `--phrase-contour` requires `--rest-dynamics --settle-entry`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/first_hearing.py --phrase-contour hearing-contour
python examples/sdk/offline-singing/check_first_hearing.py hearing-contour
python examples/sdk/offline-singing/check_phrase_contour.py hearing-contour contour-ab
~~~

~~~text
mean cents vs MIDI       after /k/         center*       phrase end
off                          +0.21          0.00           +0.58
on                           +9.69         +0.05          −19.82
n                               16           112              16
* all vowels
~~~

| IPA | n | off (cent) | on (cent) |
|---|---:|---:|---:|
| t | 12 | +0.76 | +12.01 |
| h | 4 | +2.19 | +11.60 |
| p | 4 | +0.97 | +9.43 |

**日本語**　初聴には別の出力先を使います。初聴後に `contour-ab/extended-0.wav` などで、同じスコアをオフ、0.5秒無音、オンの順にRMSをそろえて比較できます。無指定の母音で空気音後の音程を最大16セント高くし、80 ms以内に戻します。フレーズ末は最後の最大120 msで最大24セント下げます。指定カーブのあるノートは対象外です。母音開始5 ms後、中央の15 ms前、最終母音終了36 ms前から各30 msのPCMを使い、指定音程の周期付近で推定しました。`cents.json` は各測定のオフとオンの値です。中央の絶対誤差は最大0.48セント。2声種の合成例で、自然さの聴取評価は未実施です。

**English** · Use a separate first-hearing folder. After transcription, compare matched WAVs such as `contour-ab/extended-0.wav` in off, 0.5 s silence, on order. Unscored vowels after airflow start up to 16 cents high and settle within 80 ms. Phrase endings fall by up to 24 cents over at most 120 ms. Notes with pitch curves are excluded. Search near the written period in 30 ms PCM windows starting 5 ms after onset, 15 ms before midpoint and 36 ms before final vowel end. `cents.json` contains off/on pairs. Maximum absolute center error was 0.48 cent on two profiles. Listening remains pending.

**Español** · Use otra carpeta para la primera escucha. Tras el dictado, compare los WAV nivelados en orden desactivado, silencio de 0,5 s y activado. Sin curva escrita, la vocal tras el aire empieza hasta 16 cents por encima y se estabiliza en 80 ms como máximo. El final de frase baja hasta 24 cents en un máximo de 120 ms. Se busca cerca del período previsto en ventanas PCM de 30 ms desde 5 ms tras el inicio, 15 ms antes del centro y 36 ms antes del fin de la última vocal. `cents.json` guarda pares sin y con efecto. Error central máximo de 0,48 cents en dos perfiles. Falta la evaluación auditiva.

**简体中文**　请为首次听写另建目录。听写后比较 RMS 匹配的 WAV，顺序为关闭、静音 0.5 秒、开启。无指定音高曲线时，气流后的元音起音最多升高 16 音分，80 ms 内回到目标音高。句尾在最长 120 ms 内最多下降 24 音分。有音高曲线的音符不参与。分别从元音起点后 5 ms、中点前 15 ms、末元音结束前 36 ms 开始，用 30 ms PCM 在谱面周期附近估算。`cents.json` 记录关闭与开启时的测量值。两种声线的中点最大绝对误差为 0.48 音分。尚未听评。

## オクターブの重なり / Octave doubling / Doblaje a la octava / 八度叠唱

[Preview host](../../../../../../examples/sdk/offline-singing/octave_preview.py) · [Render and check](../../../../../../examples/sdk/offline-singing/check_octave_contour.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_octave_contour.py hearing-contour octave
python examples/sdk/offline-singing/octave_preview.py hearing-contour/5-extended octave/5-extended preview
~~~

~~~text
48 kHz · mono PCM16 · start 21600 · 64800 + 480 frames
lead     ──────────────────────────────────────┐
lower    0 → 1/8 → 1/10 → 3/32 cycle          ├→ (lead + lower) // 2
         one take for the entire phrase ──────┘
~~~

| 16 × 7 | Original | Selected |
|---|---:|---:|
| Mean phrase RMS deviation (dB) | 3.17 | 0.39 |
| Worst phrase window (dB) | −7.99 | −1.25 |
| Worst final vowel window (dB) | −7.00 | −0.24 |

`10 log10(Σ(x+y)² / Σ(x²+y²))` · 40 ms / 20 ms hop · final vowel ≤ 200 ms · `selection.json` → `selected` 0 original / 1 candidate

**日本語**　上の抑揚付き素材から、主旋律を固定して下声の声帯パルスの位相だけを順に変えます。二声の母音が重なる区間で、各声のパワーの和に対する合成パワーの偏りを測ります。全体の偏りの二乗平均平方根が減り、語尾の同じ指標と両区間の最大の打ち消しが悪化せず、増強が各区間で元の最大値と +1 dB の大きい方以下なら採用します。16組すべてで候補を採用。下声の母音中央112区間の最大絶対誤差は 0.63 セント。単独ホストには同一スコア、同時刻のオクターブ、同じ音素、カーブなしの2フォルダーを渡します。`compare.wav` は音量をそろえた元の音と候補、`selected.wav` は採用音です。自然さは未評価です。

**English** · Reuse the lead and vary only the lower pulse phase in the contour set. Measure summed power relative to independent stem power over joint vowels. Accept lower phrase RMS deviation only if release RMS and both worst losses do not worsen and each peak reinforcement stays below or equal to the larger of its original maximum and +1 dB. All 16 pairs changed. Maximum absolute lower center error was 0.63 cent over 112 windows. The standalone host compares two folders with the same score, simultaneous octaves, matching phones and no curves. `compare.wav` matches the levels of original and candidate. `selected.wav` contains the choice. No listening verdict.

**Español** · Se reutiliza la voz principal y se cambia solo la fase del pulso inferior. En las vocales comunes se compara la potencia de la suma con la suma de potencias. Se exige menor desviación RMS global sin empeorar la del final ni las pérdidas máximas de ambas regiones. El refuerzo máximo no puede superar el mayor entre el máximo original y +1 dB en cada región. Cambiaron los 16 pares. Error central máximo de la voz inferior de 0.63 cents en 112 ventanas. Use dos carpetas con la misma canción, octavas simultáneas, fonemas iguales y sin curvas. `compare.wav` nivela original y candidato. `selected.wav` contiene la selección. Falta la escucha.

**简体中文**　沿用主唱，仅更改下声部声带脉冲的相位。在两个声部元音重合处比较混合功率与各声部功率之和。要求全句偏差的均方根下降，尾音偏差的均方根和两段的最大抵消均不得变差。每段最大增强不得超过原最大值与 +1 dB 中的较大者。16 组均采用了候选。下声部 112 个元音中点的最大绝对误差为 0.63 音分。独立宿主输入两个文件夹，要求同一曲目、同步八度、音素相同且无音高曲线。`compare.wav` 为匹配电平的原音与候选，`selected.wav` 为选定版本。尚未听评。

### 母音の帯域 / Vowel bands / Bandas vocálicas / 元音频带

[Band probes](../../../../../../examples/sdk/offline-singing/unison_balance.py) · 500 / 1500 / 3000 Hz · Q = 1 · `selection.json` → `takes[].bands` · `*-trials.json`

| 112 × 3 | Original | Selected |
|---|---:|---:|
| Mean absolute shift (dB) | 1.61 | 0.28 |
| Maximum absolute shift (dB) | 4.86 | 1.13 |

**日本語**　80 ms以上の母音の両端20 msを除き、全帯域のパワーをそろえて、二声を混ぜたときの帯域ごとのパワーを各声のパワーの和と比較します。偏りの絶対値の平均と最大値の両方が悪化しないことも採用条件です。測定不能なら元の音を保持します。検証例は最初の3候補で増強と語尾の条件が相反するとき、間の位相を最大6回試します。単独ホストは渡された1候補だけを評価します。3-compact は8候補目で最大の偏りが3.07から0.70 dBに下がりました。聴感は未評価です。

**English** · Trim 20 ms from each side of vowels at least 80 ms long. At matched broadband power compare mixed band power with the sum of separate band powers. Neither mean nor maximum absolute shift may increase. Missing evidence retains the original. If the three initial candidates show opposing reinforcement and release failures, the example tries up to six intermediate phases. The standalone host evaluates just the supplied alternative. For 3-compact the eighth trial lowered maximum shift from 3.07 to 0.70 dB. Listening is pending.

**Español** · En vocales de al menos 80 ms se excluyen 20 ms de cada extremo. A igual potencia total se compara la potencia de la mezcla por banda con la suma de las potencias individuales. Ni la media ni el máximo de los desvíos absolutos pueden aumentar. Sin medición se conserva el original. Si las tres primeras opciones fallan por exceso de refuerzo o por el final en extremos opuestos, el ejemplo prueba hasta seis fases intermedias. El host independiente evalúa una sola alternativa. En 3-compact el octavo intento redujo el máximo de 3,07 a 0,70 dB. Falta la escucha.

**简体中文**　对至少 80 ms 的元音，去掉两端各 20 ms，在总功率一致的条件下比较混音的频带功率与各声部频带功率之和。绝对偏差的平均值和最大值均不得增加。无法测量时保留原音。如果前三个候选在不同相位分别出现增强过度和尾音偏差过大的情况，示例最多再试六个中间相位。独立宿主只评估传入的一个候选。3-compact 在第八次尝试时将最大偏差从 3.07 降到 0.70 dB。尚未听评。

### 長短3度と完全5度 / Thirds and fifths / Terceras y quintas / 三度与五度

[Render and check](../../../../../../examples/sdk/offline-singing/check_thirds_fifths.py) · [Preview host](../../../../../../examples/sdk/offline-singing/octave_preview.py) · `selection.json` → `takes[].intervals[]`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_thirds_fifths.py harmony
python examples/sdk/offline-singing/octave_preview.py --thirds-fifths harmony/6-compact harmony/6-compact-shift preview-harmony
~~~

~~~text
lead (MIDI)        64   67   72   69   67   64   62
lower (even)       60   64   65   65   64   60   55
lower (odd)        57   64   69   62   64   60   59
BPM               120 ─────────┤100 ───────────────
~~~

| Semitones | n | Original (dB) | +1/12 cycle (dB) | Selected (dB) | Max interval error (cent) |
|---|---:|---:|---:|---:|---:|
| 3 | 48 | 0.247 | 0.228 | 0.243 | 0.36 |
| 4 | 32 | 0.273 | 0.262 | 0.272 | 0.25 |
| 7 | 32 | 0.517 | 0.568 | 0.458 | 0.27 |

**日本語**　同期した3・4・7半音の二声に限定した任意モードです。上の判定に加え、母音ごとに打ち消しが1 dB、干渉偏差のRMSが0.5 dBを超える場合は、その指標が元より悪化する候補を除きます。各母音に測定可能な40 ms窓が必要です。表は母音ごとの干渉偏差のRMSを音程別に平均し、中央30 msで推定した音程差の最大絶対誤差を併記しています。16組中3組で候補を採用。残る13組は元の音です。試聴は `6-compact-preview/compare.wav` が採用例、`3-compact-preview/compare.wav` が見送り例です。聴感は未評価です。

**English** · Optional mode for aligned pairs separated by 3, 4 or 7 semitones. In addition to the checks above, reject any worsening beyond 1 dB cancellation or 0.5 dB RMS deviation per vowel. Each vowel needs a usable 40 ms window. The table averages per-vowel interference RMS by interval and reports maximum absolute interval error estimated over the central 30 ms. Three of 16 pairs used the alternative. Thirteen kept the original. Compare accepted 6-compact and rejected 3-compact in their preview folders. Listening is pending.

**Español** · Modo opcional para voces sincronizadas a 3, 4 o 7 semitonos. Además de los controles anteriores, se rechaza cualquier empeoramiento por vocal que supere 1 dB de cancelación o 0,5 dB de desviación RMS. Cada vocal requiere una ventana útil de 40 ms. La tabla promedia la desviación RMS por vocal según el intervalo e indica el error absoluto máximo estimado en los 30 ms centrales. Tres de 16 pares usaron la alternativa y 13 conservaron el original. Compare 6-compact, aceptado, y 3-compact, descartado. Falta la escucha.

**简体中文**　可选模式仅适用于相差 3、4 或 7 个半音的同步声部。除上述检查外，若某个元音的抵消量超过 1 dB 或干扰偏差的均方根超过 0.5 dB，且该指标比原版更差，则拒绝候选。每个元音需有可测的 40 ms 窗口。表中按音程汇总各元音干扰偏差均方根的平均值，并列出中央 30 ms 估算的最大音程绝对误差。16 组中 3 组采用候选，13 组保留原音。可对比采用的 6-compact 与未采用的 3-compact。尚未听评。

### 主旋律を前に出す試聴 / Lead focus / Realce de la melodía / 突出主唱

[Preview host](../../../../../../examples/sdk/offline-singing/octave_preview.py) · [PCM checks](../../../../../../examples/sdk/offline-singing/check_lead_focus.py) · `selection.json` → `leadFocus[]`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/octave_preview.py --thirds-fifths --lead-focus harmony/6-extended harmony/6-extended-shift lead-preview
python examples/sdk/offline-singing/check_lead_focus.py harmony focus
~~~

~~~text
lower       vowel onset                 release         end
            | 2 ms | fade in → trim → fade out | 20 ms |
phrase end                                     | 45 ms |
lead        ────────────────────────────────────────────
~~~

| Lower − lead, dB · n = 21 | Mean before | Mean after | Max before | Max after |
|---|---:|---:|---:|---:|
| First 20 ms | 2.84 | 1.76 | 5.80 | 4.16 |
| Body | 1.59 | 0.40 | 2.94 | 0.77 |

**日本語**　上の3度・5度の素材を使います。位相選択後に `--lead-focus` を付けた試聴では、母音の最初の20 msと末尾20 ms（休符前・句末は45 ms）を除いた区間で下声が0.75 dBを超えて強いとき、下声のみ最大3 dB抑えます。100 ms未満の母音、測定区間40 ms未満、子音と末尾は保護します。`selected.wav` は従来のミックス、`focused.wav` は補正後、`focus-compare.wav` は両者のRMSをそろえた比較です。16組112母音のうち21か所で変化し91か所は同一でした。冒頭の差は残り、短い区間の音量変化が増える例もあります。聞き取りやすさは未評価です。

**English** · Use the thirds/fifths folders above. After phase selection, optional `--lead-focus` trims only the lower voice by up to 3 dB when it exceeds the lead by over 0.75 dB in the body. Exclude the first 20 ms and last 20 ms (45 ms before rests or at phrase end) from measurement. Preserve consonants, releases, vowels under 100 ms and bodies under 40 ms. `selected.wav` retains the original mix, `focused.wav` adds the trim and `focus-compare.wav` matches their RMS. Of 112 vowels across 16 pairs, 21 changed and 91 stayed identical. Onset differences remain and some short level steps increase. Intelligibility is untested.

**Español** · Use las carpetas de terceras y quintas. Tras elegir la fase, `--lead-focus` atenúa hasta 3 dB la voz inferior si supera la principal en más de 0,75 dB en el cuerpo de la vocal. La medición excluye los primeros y últimos 20 ms (45 ms al final o antes de una pausa). Se conservan consonantes, finales, vocales menores de 100 ms y cuerpos menores de 40 ms. `selected.wav` conserva la mezcla, `focused.wav` aplica la atenuación y `focus-compare.wav` iguala el RMS de ambas. De 112 vocales en 16 pares, cambiaron 21 y 91 quedaron iguales. Persisten diferencias al inicio y algunos saltos breves aumentan. Falta evaluar la inteligibilidad.

**简体中文**　使用上面的三度与五度素材。选定相位后，若元音主体的下声部比主唱高出 0.75 dB 以上，可选的 `--lead-focus` 将下声部最多衰减 3 dB。测量时排除开头 20 ms 及末尾 20 ms（休止前或句末为 45 ms）。保留辅音、尾音、短于 100 ms 的元音和主体不足 40 ms 的元音。`selected.wav` 为原混音，`focused.wav` 为调整版，`focus-compare.wav` 为匹配 RMS 的对比。16 组 112 个元音中 21 处改变，91 处相同。起音仍有差异，部分短时电平差增大。可懂度尚未听评。

### 鼻音から母音へ / Nasal release / Salida nasal / 鼻音过渡

[Preview](../../../../../../examples/sdk/offline-singing/octave_preview.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_nasal_focus.py) · `selection.json` → `nasalFocus[]`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/octave_preview.py --thirds-fifths --nasal-focus harmony/1-extended harmony/1-extended-shift nasal-preview
python examples/sdk/offline-singing/check_nasal_focus.py harmony nasal-check
~~~

~~~text
                     −35 ms       0    +5 ms      +12 ms
lower /m/ ─────────────┤ fade ────┼────┤ vowel ─────┤
lead    ──────────────────────────┼──────────────────
~~~

| Mean peak step (dB), n = 11 | Vowel only | Nasal + vowel |
|---|---:|---:|
| Lower · 1 ms | 3.97 | 3.93 |
| Lower · 5 ms | 1.32 | 0.72 |
| Mix · 1 ms | 7.30 | 7.23 |
| Mix · 5 ms | 6.79 | 6.70 |

**日本語**　`--nasal-focus` は従来の `focused.wav` も保存します。同じ /m/ または /n/ が二声でノートに先行し、下声の鼻音が十分強い場合に、最長35 ms前から下声を抑えます。母音の開始12 ms後から従来版と同じです。`nasal.wav` は新しい試聴用ミックス、`nasal-compare.wav` は従来版と新版をRMSでそろえた比較です。表は母音開始の5 ms前から40 ms後までの隣接区間の最大音量差を平均したものです。この表の対象は /mi/ 10例と /me/ 1例です。冒頭20 msの下声の超過量は平均1.58→0.96 dB。聴感は未評価です。

**English** · `--nasal-focus` also keeps `focused.wav`. When both voices share the same pre-note /m/ or /n/ and the lower nasal is strong enough, fade the lower voice up to 35 ms earlier. From 12 ms into the vowel the mixes match. `nasal.wav` is the new mix. `nasal-compare.wav` matches the RMS of the previous and new mixes. Average the largest adjacent level step from −5 to +40 ms relative to vowel onset. Ten /mi/ and one /me/ renders were measured. Mean lower excess in the first 20 ms fell from 1.58 to 0.96 dB. Listening is pending.

**Español** · `--nasal-focus` conserva `focused.wav`. Si ambas voces anticipan la nota con la misma /m/ o /n/ y la nasal inferior tiene suficiente nivel, se atenúa la voz inferior desde hasta 35 ms antes de la vocal. Las mezclas coinciden desde los 12 ms de la vocal. `nasal.wav` es la nueva mezcla y `nasal-compare.wav` iguala el RMS de ambas. La tabla promedia el salto máximo entre ventanas contiguas de −5 a +40 ms. Se midieron diez /mi/ y una /me/. El exceso medio inicial de 20 ms bajó de 1,58 a 0,96 dB. Falta la escucha.

**简体中文**　`--nasal-focus` 保留 `focused.wav`。两声部在音符前有相同的 /m/ 或 /n/ 且下声部鼻音足够强时，最早从元音前 35 ms 开始衰减下声部。元音开始 12 ms 后两个版本一致。`nasal.wav` 是新混音，`nasal-compare.wav` 是 RMS 匹配的前后对比。表中为元音起点前 5 ms 至后 40 ms 内相邻窗口的最大电平差的平均值。实测 10 个 /mi/ 和 1 个 /me/。前 20 ms 下声部平均超出量从 1.58 降至 0.96 dB。尚未听评。

### 歌唱した /n/ / Sung /n/ / Canto con /n/ / 实际合成的 /n/

[Render and verify](../../../../../../examples/sdk/offline-singing/check_sung_n.py) · [Preview](../../../../../../examples/sdk/offline-singing/octave_preview.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_sung_n.py sung-n
~~~

| /ni/ · n = 11 (dB) | Vowel only | Nasal + vowel |
|---|---:|---:|
| Lower · 1 ms | 3.79 | 3.74 |
| Lower · 5 ms | 1.24 | 0.70 |
| Mix · 1 ms | 6.85 | 6.84 |
| Mix · 5 ms | 7.82 | 7.82 |
| Lower − lead · first 20 ms | 1.46 | 0.93 |

**日本語**　同じ音程とテンポで日西4フレーズを2声種で合成しました。鼻音から始める補正では、母音開始の5 ms前から40 ms後まで下声とミックスの両方を測ります。フェードの長さを40、47、35 msの順に試し、最大段差の増加を5 ms窓で認めず、1 ms窓では0.1 dB以内としました。全候補が外れたら母音のみを補正します。28か所の /n/ のうち11か所の /ni/ に適用。比較は `0-extended-preview/nasal-compare.wav`。二声の5 ms段差は変わらず、聴感は未評価です。

**English** · Four Japanese/Spanish phrases use the same notes and tempo with two profiles. Test 40, 47 and 35 ms fades in order on both lower and summed PCM from −5 to +40 ms. Allow no larger peak step at 5 ms and at most 0.1 dB increase at 1 ms. If none pass, retain vowel-only focus. Eleven /ni/ entries out of 28 /n/ gates changed. Compare `0-extended-preview/nasal-compare.wav`. The 5 ms mix step stayed unchanged. Listening is pending.

**Español** · Cuatro frases en japonés y español conservan las notas y el tempo con dos perfiles. Se prueban transiciones de 40, 47 y 35 ms en la voz inferior y en la mezcla de −5 a +40 ms. El salto máximo no debe aumentar en ventanas de 5 ms y puede aumentar hasta 0,1 dB en las de 1 ms. Si ninguna pasa, se conserva el ajuste de la vocal. Cambiaron 11 /ni/ entre 28 entradas /n/. Compare `0-extended-preview/nasal-compare.wav`. El salto de la mezcla a 5 ms no cambió. Falta la escucha.

**简体中文**　四个日西混合短句使用相同的音符和速度，以两种声线合成。在元音起点前 5 ms 至后 40 ms 的下声部和混音中依次测试 40、47、35 ms 渐变。5 ms 窗口的最大电平差不得增加，1 ms 窗口允许最多增加 0.1 dB。若均不通过，保留仅调整元音的版本。28 处 /n/ 中有 11 处 /ni/ 改变。对比文件为 `0-extended-preview/nasal-compare.wav`。混音的 5 ms 电平差未变，尚未听评。

### モノ互換のステレオ試聴 / Stereo preview / Escucha estéreo / 立体声试听

[Host](../../../../../../examples/sdk/offline-singing/octave_preview.py) · [Stereo PCM](../../../../../../examples/sdk/offline-singing/stereo_preview.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_stereo_preview.py) · `selection.json` → `stereo`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/octave_preview.py --thirds-fifths --nasal-focus --stereo-width 0.5 sung-n/0-extended sung-n/0-extended-shift stereo-preview
python examples/sdk/offline-singing/check_stereo_preview.py sung-n stereo-check
~~~

~~~text
48 kHz PCM16 · 21600 → 86880 · 65280 frames
M = floor((lead + lower) / 2)      L = M + S
S = trunc(width × (lead − lower) / 2)  R = M − S
(L + R) / 2 = M
~~~

| Mean peak 5 ms step (dB) | n | Mono | Stereo (0.5) |
|---|---:|---:|---:|
| /n/ | 28 | 6.13 | 3.11 |
| Adjusted /ni/ | 11 | 7.82 | 3.74 |

**日本語**　上で作った `sung-n` を使います。幅は0（中央）から1（主旋律が左、下声が右）。省略時は従来のモノのみです。`stereo.wav` は時刻を動かさず、左右の平均で選択中のモノに戻ります。`stereo-compare.wav` は左右同じモノ、0.5秒無音、RMSをそろえたステレオの順です。表は母音開始の5 ms前から40 ms後まで、左右の平均パワーを使った測定です。8音源の全522,240フレームでモノ復元が一致しました。モノの揺れは残ります。聴感は未評価です。

**English** · Use the preceding `sung-n` renders. Width ranges from 0 (center) to 1 (lead left, lower right). Omit it for mono only. `stereo.wav` keeps timing and averages exactly to the active mono mix. `stereo-compare.wav` plays dual mono, 0.5 s silence and RMS-matched stereo. The table uses mean channel power from −5 to +40 ms around vowel onset. All 522,240 frames across eight files folded back exactly. Mono fluctuations remain. Listening is pending.

**Español** · Use los archivos de `sung-n`. La anchura va de 0 (centro) a 1 (principal izquierda, inferior derecha). Si se omite, solo se genera mono. `stereo.wav` mantiene los tiempos y el promedio de los canales recupera la mezcla mono. `stereo-compare.wav` contiene mono duplicado, 0,5 s de silencio y estéreo con RMS igualado. La tabla usa la potencia media de los canales entre −5 y +40 ms del inicio de la vocal. Los 522 240 fotogramas de ocho archivos se recuperaron exactamente. La fluctuación mono persiste. Falta la escucha.

**简体中文**　使用上面的 `sung-n` 音频。宽度从 0（居中）到 1（主唱左、下声部右），省略时仅输出单声道。`stereo.wav` 保持原时刻，左右平均可精确还原当前单声道混音。`stereo-compare.wav` 依次播放双路相同的单声道、0.5 秒静音、RMS 匹配的立体声。表中以元音开始前 5 ms 到开始后 40 ms 的双声道平均功率测量。8 个文件共 522,240 帧全部准确还原。单声道的起伏仍然存在，尚未听评。

### 長い母音の語尾 / Held releases / Finales sostenidos / 长元音收尾

[Render and check](../../../../../../examples/sdk/offline-singing/check_held_release.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · `--held-release` + `--vibrato --phrase-contour`

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_held_release.py held
~~~

~~~text
48 kHz · 120 → 100 BPM · 21600 + 112800 + 480 tail
final vowel      76800 ├──── 1200 ms ────┤ 134400
pitch windows                        −116  −76  −36 ms
mean rebound (cent)                   21.31 → 0.00
max change in 50 ms RMS (dB)                 0.32
~~~

**日本語**　語尾を下げて歌う任意の設定です。最後の単独ノートでビブラートを緩めながら最大−24セントの下降に移します。600 ms以下は無効、850 msで全量です。指定カーブのあるノートは除きます。/a/・/i/・/e/ を2声種、上下2声で測定しました。終了116 ms前からの30 ms窓に対し、76、36 ms前からの各窓で推定した上昇量の最大値を取り、負なら0としました。全12例で最後の300 msは50 msごとのRMSが連続して下がりました。`5-extended-0.wav` は主旋律、`5-extended-duet.wav` は二声で、補正前、0.5秒無音、補正後の順です。聴感は未評価です。

**English** · Optional falling ending. Taper vibrato on a single final note while descending toward −24 cents, bypassing written curves. The effect starts above 600 ms and reaches full depth at 850 ms. For /a/, /i/ and /e/ across two profiles and two voices, estimate pitch in 30 ms windows starting 116, 76 and 36 ms before the end. Rebound is the largest positive increase from the first window, or zero. All 12 releases declined in consecutive 50 ms RMS windows over the last 300 ms. Compare lead `5-extended-0.wav` and duet `5-extended-duet.wav` in off, 0.5 s silence, on order. Listening is pending.

**Español** · Final descendente opcional. El vibrato se atenúa mientras la nota final aislada se acerca a −24 cents si no hay curva escrita. El efecto empieza por encima de 600 ms y alcanza su máximo en 850 ms. Para /a/, /i/ y /e/ con dos perfiles y dos voces se estima la altura en ventanas de 30 ms que comienzan 116, 76 y 36 ms antes del fin. El rebote es el mayor aumento positivo respecto a la primera ventana, o cero. En 12 casos el RMS bajó cada 50 ms durante los últimos 300 ms. Compare la melodía y el dúo antes y después, con 0,5 s de silencio. Falta la escucha.

**简体中文**　可选的下行收尾。独立尾音逐渐减弱颤音并下降 24 音分，指定音高曲线时不处理。时长超过 600 ms 后逐渐生效，850 ms 达到全量。用两种声线和两个声部合成 /a/、/i/、/e/，从结束前 116、76、36 ms 开始各取 30 ms 估算音高。回升量取后两窗相对首窗的最大正增量，无回升记零。12 例最后 300 ms 的 RMS 每 50 ms 均下降。主唱和二声部对比文件依次播放处理前、静音 0.5 秒和处理后。尚未听评。

### ビブラート速度と語尾 / Release rates / Velocidad de vibrato / 颤音速度

[Rate checks](../../../../../../examples/sdk/offline-singing/check_release_rates.py) · `--held-release` · `-heldrelease2/1` · `results.json`

~~~powershell
python examples/sdk/offline-singing/check_release_rates.py held rates
~~~

| Control · Hz | 4 | 5 | 5.5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|
| Prior max rise (cent) | 3.88 | 6.90 | 8.72 | 11.68 | 15.69 |
| Current max rise (cent) | 0 | 0 | 0 | 0 | 0 |

**日本語**　全量時は終了220〜250 ms前からビブラートを緩め、90 ms前に振れ幅をゼロにします。下降は終了180 ms前からです。表は8種類の長さ×12位相×5速度の制御値で、最後の110 msを2 msごとに調べた最大上昇量です。別に /i/ のPCMを10条件で合成しました。終了116〜36 ms前から10 ms間隔で始まる30 ms窓で、先行する最小値からの最大上昇を測ると、850 ms以上の8例は旧版再現と新版で平均2.72→2.29セント。6例で縮小し、950 ms・7 Hzと1050 ms・5 Hzでは増加しました。比較WAVは旧版再現、新版の順です。聴感は未評価です。

**English** · At full depth, taper vibrato from 220–250 ms before the end to zero at 90 ms remaining. Begin the fall with 180 ms left. The table measures control values every 2 ms over the final 110 ms for eight lengths, twelve phases and five rates. Separately render ten /i/ PCM probes. In 30 ms windows starting 116 to 36 ms before the end at 10 ms intervals, measure maximum rise from a preceding minimum. For eight probes at least 850 ms long, the mean fell from 2.72 to 2.29 cents. Six decreased, but 950 ms at 7 Hz and 1050 ms at 5 Hz increased. WAV order is recreated prior then current. Listening is pending.

**Español** · A plena intensidad el vibrato se desvanece desde 220–250 ms hasta 90 ms antes del fin. La caída empieza 180 ms antes. La tabla mide valores de control cada 2 ms en los últimos 110 ms para ocho duraciones, doce fases y cinco velocidades. En diez pruebas PCM de /i/ se midió la mayor subida desde un mínimo previo con ventanas de 30 ms iniciadas cada 10 ms de 116 a 36 ms antes del fin. En ocho casos de al menos 850 ms la media bajó de 2,72 a 2,29 cents. Seis bajaron y dos subieron (950 ms a 7 Hz y 1050 ms a 5 Hz). Los WAV presentan primero la versión anterior recreada y luego la actual. Falta la escucha.

**简体中文**　全量时，颤音从结束前 220–250 ms 开始减弱，在结束前 90 ms 归零，音高从结束前 180 ms 开始下降。表格测量八种时长、十二种相位、五种速度的控制值，最后 110 ms 每 2 ms 取样。另合成十组 /i/ PCM，结束前 116 至 36 ms 每隔 10 ms 取 30 ms 窗口，计算从此前最低点起的最大回升量。时长至少 850 ms 的八例平均从 2.72 降至 2.29 音分。六例降低，950 ms、7 Hz 和 1050 ms、5 Hz 两例增加。WAV 先播放复现的旧版，再播放新版。尚未听评。

### 語尾の音程測定 / Pitch audit / Medición de tono / 尾音测量

[check_release_pitch.py](../../../../../../examples/sdk/offline-singing/check_release_pitch.py) · `python examples/sdk/offline-singing/check_release_pitch.py rates audit` → `audit/listen.html`, `audit/audit.json`

| ms · Hz | 周期 / Lag / Retardo / 周期 (ct) | 位相 / Phase / Fase / 相位 (ct) |
|---|---:|---:|
| 950 · 7 | 1.66 → 2.84 | 2.96 → 1.50 |
| 1050 · 5 | 3.38 → 3.46 | 3.35 → 2.20 |
| 1900 · 7 | 2.16 → 0.67 | 1.09 → 1.59 |

**日本語**　音量を合わせた10組の /i/ で、推定音程の最大上昇幅の変化が逆方向になった3組。左が旧版の再現、右が新版。周期法と、同じ中心時刻の前後4 msに置いた32 msの Blackman 窓での基本波の位相差を比較した。固定音程24条件での最大絶対誤差は一定音量で0.20セント以内、減衰時は6.01セント以内。周期性は有声らしさの目安に限る。試聴評価は未実施。

**English** · Three of ten RMS-matched /i/ pairs gave opposite trends in maximum upward excursion (prior reconstruction → current). Compare lag with fundamental phase change across 32 ms Blackman windows centered 4 ms either side of each nominal center. Across 24 fixed-pitch controls maximum absolute errors stayed within 0.20 cents at steady level and 6.01 during decay. Periodicity is a voicing proxy only. Listening pending.

**Español** · En tres de diez pares de /i/ con RMS igualado, las tendencias de la subida máxima se contradicen (versión anterior recreada → actual). Se compara el retardo con la fase de la fundamental en ventanas Blackman de 32 ms centradas a ±4 ms. En 24 controles de tono fijo el error absoluto máximo no superó 0,20 cents a nivel constante y 6,01 al decaer. La periodicidad solo orienta sobre la sonoridad vocal. Falta la escucha.

**简体中文**　十组 RMS 匹配的 /i/ 中，三组的最大回升量变化方向相反（旧版复现 → 新版）。将周期法与基频相位差比较，两个 32 ms Blackman 窗中心偏移 ±4 ms。24 种固定音高条件下，稳定音量的最大绝对误差不超过 0.20 音分，衰减时不超过 6.01 音分。周期性仅供判断是否有声。尚未听评。

### 息と声帯振動 / Air and voicing / Aire y vibración / 气息与声带振动

[check_release_air.py](../../../../../../examples/sdk/offline-singing/check_release_air.py) · `python examples/sdk/offline-singing/check_release_air.py held rates air` → `air/air.json`, `air/air-*.wav`

| ms | 声帯 / Oscillator / Oscilador / 声源 (ct) | 新版・周期 / Current lag / Retardo actual / 新版周期 (ct) | 新版・位相 / Current phase / Fase actual / 新版相位 (ct) |
|---|---:|---:|---:|
| 950 | 0 → 0 | 2.84 / 1.19 / 0.12 | 1.50 / 1.91 / 3.42 |
| 1050 | 0.33 → 0 | 3.46 / 3.33 / 2.12 | 2.20 / 1.80 / 1.11 |
| 1900 | 4.28 → 0 | 0.67 / 0.05 / 0 | 1.59 / 0.18 / 0 |

**日本語**　左は最後の110 msで声帯モデルの位相から求めた最大上昇幅（旧版再現 → 新版）。右2列は音量合わせ前の波形で通常時／末尾60 msの連続した息を除去／さらに声帯が開く間の息も母音全体で除去。新版の `air-*.wav` は連続した息なし → ありの順で音量を合わせた。息を除いても推定上の上昇は残り得る。聴感は未評価。

**English** · Maximum rise from oscillator phase over the final 110 ms (prior reconstruction → current). The two PCM columns use unscaled samples with normal air / continuous final 60 ms air removed / additionally suppressing open-phase air throughout the vowel. RMS-matched `air-*.wav` plays current without then with continuous release air. Estimated rises can persist without noise. Listening pending.

**Español** · Subida máxima según la fase del oscilador durante los últimos 110 ms (anterior recreada → actual). Las columnas PCM usan muestras sin ajustar con aire normal / sin aire continuo en los últimos 60 ms / sin ese aire ni el de apertura glótica en toda la vocal. Los archivos `air-*.wav` comparan la versión actual sin y con aire continuo a igual RMS. Puede quedar una subida estimada sin ruido. Falta la escucha.

**简体中文**　左列为末尾 110 ms 按声源相位计算的最大回升量（旧版复现 → 新版）。右两列使用未调音量的波形，依次为正常、去除末尾 60 ms 的连续气声、再去除整个元音声门开放时的气声。新版 `air-*.wav` 已匹配 RMS，先无连续气声，再有。去除噪声后仍可能测出回升。尚未听评。

### 伸ばした /e/ の語尾 / Held final /e/ / Final sostenido /e/ / 长元音 /e/ 收尾

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · `--clear-final-e` + `--held-release --soft-ending` · `-cleare4` · [check_final_e.py](../../../../../../examples/sdk/offline-singing/check_final_e.py)

```sh
python examples/sdk/offline-singing/check_final_e.py held clear-e
```

| Singer | MIDI | Δ dB ≥1.8 kHz | RMS max Δ dB |
|---|---:|---:|---:|
| compact | 62 | +7.00 → −1.52 | 0.25 |
| compact | 50 | +6.15 → −0.17 | 0.74 |
| extended | 62 | +5.47 → −0.50 | 0.12 |
| extended | 50 | +5.23 → −0.22 | 0.64 |

**日本語**　前節の held を入力にする。任意設定で最後の単独の /e/ の声帯閉鎖が緩む量を音域に応じて抑え、音量を補正する。明示ピッチカーブは対象外。600 msまでは無効、850 msから最大。表は1.2秒の母音で、最後の50 msとその直前50 msの高域対低域の電力比の差（Hann 窓、設定なし → あり）と末尾300 msの50 msごとの最大音量差。主声部編集後の差分と全体の合成は一致。音量を合わせた `*-duet.wav` は設定なし → あり。聴感は未評価。

**English** · Use the held directory above. This option limits glottal closure lengthening by register and compensates level for an isolated final /e/ without a pitch curve. Off through 600 ms, full at 850 ms. For 1.2 s vowels the table shows the change in high/low power ratio between the last two 50 ms Hann windows (off → on), and maximum 50 ms RMS difference over the last 300 ms. Partial and fresh renders matched after a lead edit. RMS-matched `*-duet.wav` plays off then on. Listening pending.

**Español** · Usa el directorio held anterior. La opción limita el alargamiento del cierre glótico según el registro y compensa el nivel de la /e/ final aislada sin curva de tono. Inactiva hasta 600 ms y plena desde 850 ms. Para vocales de 1,2 s se indica el cambio en la relación de potencia agudos/graves entre las dos últimas ventanas Hann de 50 ms (sin → con) y la diferencia máxima de RMS por 50 ms en los últimos 300 ms. Tras editar la voz principal coincidieron la síntesis parcial y la completa. En `*-duet.wav` se oye primero sin ajuste y luego con él, a igual RMS. Falta la escucha.

**简体中文**　使用上文的 held 目录。可选设置按音区限制声门闭合时间的延长并补偿音量，仅用于无显式音高曲线的独立末尾 /e/。600 ms 以内无效，850 ms 起全量。表中为 1.2 秒元音最后两个 50 ms Hann 窗之间高低频功率比的变化（关 → 开）及末尾 300 ms 内每 50 ms 的最大 RMS 差值。修改主声部后局部合成与完整合成一致。`*-duet.wav` 已匹配 RMS，先关后开。尚未听评。

### 中間音域 / Middle register / Registro medio / 中音区

[check_final_e_range.py](../../../../../../examples/sdk/offline-singing/check_final_e_range.py) · `python examples/sdk/offline-singing/check_final_e_range.py clear-e sweep` · `sweep/sweep.json` · `--clear-final-e` · `-cleare4`

| MIDI | ms | compact Δ dB | extended Δ dB |
|---|---:|---:|---:|
| 52 | 850 | +2.75 → +0.75 | +4.55 → +0.83 |
| 54 | 850 | +4.71 → +1.67 | +5.06 → +2.17 |
| 56 | 850 | +1.97 → +0.78 | +1.32 → −0.21 |
| 58 | 850 | +2.25 → −1.40 | +2.96 → −0.94 |
| 60 | 850 | +2.77 → −1.70 | +5.29 → −1.01 |

**日本語**　上の clear-e を新版で生成する。連続した息だけを一次ローパスフィルターで丸め、MIDI 57から62で処理を徐々に弱める。表は前節と同じ指標（なし → あり）。母音の開始位置から再合成した対象18組で変化幅の絶対値の平均は3.04 → 0.88 dB。17組で縮小し、compact のMIDI 56・675 msで拡大。600 msと明示曲線ありの850 msは別の4組で設定による波形差なし。試聴未実施。

**English** · Regenerate clear-e above. A one-pole low-pass filter affects only continuous release air and fades out from MIDI 57 to 62. Same metric (off → on). Across 18 active vowel-boundary replays the mean absolute step fell from 3.04 to 0.88 dB. Seventeen decreased and one increased (compact, MIDI 56, 675 ms). Four additional pairs at 600 ms or 850 ms with a pitch curve were byte-identical across settings. Listening pending.

**Español** · Regenera clear-e. Un filtro paso bajo de un polo suaviza solo el aire continuo y su efecto disminuye de MIDI 57 a 62. Misma medida (sin → con). En 18 pares activos desde el inicio de la vocal, la media absoluta bajó de 3,04 a 0,88 dB. Disminuyó en 17 y aumentó en uno (compact, MIDI 56, 675 ms). Cuatro pares adicionales de 600 ms o 850 ms con curva de tono dieron PCM idéntico entre ajustes. Falta la escucha.

**简体中文**　重新生成 clear-e。仅对末尾连续气声使用一阶低通滤波，作用从 MIDI 57 到 62 逐渐减弱。指标同上（关 → 开）。从元音起点重新合成的 18 组有效样本中，变化幅度绝对值平均从 3.04 降至 0.88 dB。17 组减小，1 组增大（compact，MIDI 56，675 ms）。另 4 组为 600 ms 或带音高曲线的 850 ms，开关前后 PCM 完全一致。尚未听评。

### 声帯の位相 / Pulse phase / Fase glótica / 声门相位

[check_final_e_phase.py](../../../../../../examples/sdk/offline-singing/check_final_e_phase.py) · `python examples/sdk/offline-singing/check_final_e_phase.py clear-e phase` → `phase/phase.json`, `phase/extended-850-56-q0.wav` … `q3.wav`

| MIDI | mean abs Δ dB | phase span dB | ↓ / 20 | ↕ / 5 |
|---|---:|---:|---:|---:|
| 55 | 3.23 → 1.17 | 3.31 → 2.84 | 17 | 1 |
| 56 | 2.09 → 1.17 | 2.66 → 1.64 | 15 | 2 |
| 57 | 2.08 → 1.54 | 4.78 → 2.72 | 13 | 5 |

**日本語**　旧版で変化幅が増えた5条件を各音高で再合成。母音の境界から声帯波形の読み出しだけを0、¼、½、¾周期ずらす。表は最後の高低域比の変化幅の平均と、符号付き変化量の位相間の範囲の平均（設定なし → あり）。↓ は変化幅が縮小した数、↕ は位相により縮小と拡大が入れ替わる条件数。WAVは音量を合わせて設定なし → あり。位相は合成器内部の試験条件。聴感未評価。

**English** · Replay the five larger-step cases from the previous revision at each pitch. From the vowel boundary, offset only glottal pulse readout by 0, ¼, ½ or ¾ cycle. Columns show mean absolute high/low ratio step, mean within-case range of signed steps across offsets (off → on), smaller steps ↓ and cases with opposite trends across offsets ↕. WAVs play off then on at matched RMS. These are internal engine probes. Listening pending.

**Español** · Repite los cinco casos de mayor cambio de la revisión anterior en cada tono. Desde el inicio de la vocal desplaza solo la lectura del pulso glótico 0, ¼, ½ o ¾ de ciclo. Se muestran la media del cambio absoluto de la relación agudos/graves y el rango medio entre fases del cambio con signo (sin → con), reducciones ↓ y casos con tendencias opuestas según la fase ↕. WAV a igual RMS, primero sin ajuste y luego con él. Pruebas internas del motor. Falta la escucha.

**简体中文**　分别在三个音高重放旧版变化幅度增大的五个条件。从元音起点仅将声门脉冲读出相位偏移 0、¼、½、¾ 周期。表中为高低频功率比变化的平均绝对值、各条件下带符号变化量的相位极差均值（关 → 开）、幅度减小次数 ↓ 及不同相位下增减方向相反的条件数 ↕。WAV 已匹配 RMS，先关后开。仅为引擎内部测试，尚未听评。

### 語尾の息と倍音 / Air and harmonics / Aire y armónicos / 气息与谐波

[check_final_e_sources.py](../../../../../../examples/sdk/offline-singing/check_final_e_sources.py) · `python examples/sdk/offline-singing/check_final_e_sources.py clear-e sources` → `sources/sources.json`, `sources/extended-775-q2.wav`

| MIDI 57 · n = 20 | off | -cleare2 | -cleare4 |
|---|---:|---:|---:|
| ① | 2.47 | 1.57 | 1.35 |
| ② | 1.43 | 1.62 | 1.30 |
| ③ | 2.08 | 2.46 | 1.54 |

**日本語**　WAVは新版の①声帯振動、②声門が開く間の息を追加、③末尾の連続した息も追加の順。音量合わせ前の高低域比の変化幅の平均（dB）を示す。旧版は過去の測定。新版では声帯の閉じ方を減衰区間全体で緩やかに変える。MIDI 54〜58では725 msで補正が最大になる。聴感未評価。

**English** · RMS-matched WAV order for the new version is ① periodic source, ② add open-phase air, ③ add continuous terminal air too. Mean absolute high/low ratio step in dB before matching. The previous revision is historical. Closure now changes over the full release. At MIDI 54–58 the adjustment reaches full depth at 725 ms. Listening pending.

**Español** · Orden del WAV nuevo con RMS igualado: ① fuente periódica, ② se añade aire durante la apertura, ③ también aire continuo final. Media del cambio absoluto de la relación agudos/graves en dB antes del ajuste. La revisión anterior es histórica. El cierre cambia durante todo el tramo final. En MIDI 54–58 el ajuste es pleno desde 725 ms. Falta la escucha.

**简体中文**　新版 WAV 已匹配 RMS，依次为①周期声源、②加声门开放时的气声、③再加末尾连续气声。表中为匹配前高低频功率比变化的平均绝对值（dB），旧版列为历史测量。新版在整个收尾阶段逐渐改变闭合动作。MIDI 54–58 的调整在 725 ms 起达到全量。尚未听评。

MIDI 56 · extended · off → on · `sources/lead.wav`, `sources/duet.wav` · partial = fresh

### 語尾全体 / Release trajectory / Tramo final / 收尾曲线

[check_final_e_trajectory.py](../../../../../../examples/sdk/offline-singing/check_final_e_trajectory.py) · `python examples/sdk/offline-singing/check_final_e_trajectory.py phase sources trajectory` → `trajectory/trajectory.json`, `trajectory/trajectory.svg`

![主声部とミックスの高低域比 / High-to-low power ratio for lead and mix / Relación agudos-graves de voz y mezcla / 主声部与混音的高低频功率比](../../../../../../examples/sdk/offline-singing/final-e-trajectory.svg)

| max | off | -cleare3 | -cleare4 |
|---|---:|---:|---:|
| 60 × mean (dB) | 6.66 | 6.41 | 3.13 |
| lead.wav (dB) | 7.42 | 5.95 | 2.44 |
| duet.wav (dB) | 5.14 | 4.21 | 3.56 |

**日本語**　上の phase と sources の音量を合わせたWAVから、余韻10 msを除いた末尾300 msを測る。横軸は母音の終点から見た50 ms窓の中心（10 ms刻み）。50 ms離れた窓の高低域比の差の絶対値を21か所で求め、各音源の最大値を比較した。新版で最大値は60組すべてで縮小し、最後の1か所では45組で縮小した。旧版は過去の測定。自然さの聴き比べは未実施。

**English** · Read the matched phase and sources WAVs, excluding the 10 ms tail. The x-axis shows 50 ms window centers relative to vowel end, spaced 10 ms apart. Take the largest absolute high/low ratio change across the 21 pairs of windows 50 ms apart in the last 300 ms. The maximum fell in all 60 pairs and the final step in 45. Revision 3 is historical. Listening pending.

**Español** · Usa los WAV nivelados de phase y sources sin la cola de 10 ms. El eje horizontal indica centros de ventanas de 50 ms cada 10 ms respecto al final de la vocal. Se toma el mayor cambio absoluto de la relación agudos/graves en 21 pares separados 50 ms durante los últimos 300 ms. El máximo bajó en los 60 casos y el último paso en 45. La revisión 3 es histórica. Falta la escucha.

**简体中文**　读取 phase 和 sources 中匹配音量的 WAV，排除 10 ms 尾音。横轴为相对元音终点的 50 ms 窗中心，每 10 ms 取样。末尾 300 ms 内比较相隔 50 ms 的 21 对窗口，取高低频功率比变化的最大绝对值。60 组的最大值均降低，最后一对窗口有 45 组降低。第 3 版为历史测量。尚未听评。

### 息から母音へ / Aspirated entries / Entradas aspiradas / 送气与元音衔接

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · `--long-air-blend` + `--air-onset-level` · `-longair3/1` · [check_long_air.py](../../../../../../examples/sdk/offline-singing/check_long_air.py)

```sh
python examples/sdk/offline-singing/check_long_air.py long-air
```

| IPA | Singer | Lead Δ dB | Lower Δ dB |
|---|---|---:|---:|
| ha | compact | 6.71 → 3.86 | 5.33 → 3.32 |
| ha | extended | 7.26 → 4.05 | 3.60 → 3.56 |
| ho | compact | 7.17 → 4.57 | 8.65 → 4.29 |
| ho | extended | 8.39 → 4.83 | 8.98 → 5.40 |

**日本語**　任意設定で、ノート先頭の母音に前の子音の息が12 msを超えて続くとき、有声成分を少し早く混ぜて音量の落ち込みを補う。18 msで最大、母音長60〜90 msで徐々に有効になる。明示ピッチカーブ、独自名前空間、口蓋化の開きが指定された区間は対象外。表は子音の最後10 msと母音の最初30 msを10 msずつ区切った隣接区間の最大RMS差（なし → あり）。8例とも縮小。母音の30〜50 msを基準に最初の30 msの音量を整える。安定区間が50 ms以下なら音量補正を省く。音量合わせ済みの `2-extended-1.wav` と `4-extended-duet.wav` は同じ順。試聴未実施。

**English** · At note onset the option brings voicing in earlier and compensates for lost power when incoming air exceeds 12 ms. Full at 18 ms, with a vowel-length ramp from 60 to 90 ms. Explicit pitch curves, private vowel namespaces and marked palatal openings bypass it. Largest adjacent RMS change in four 10 ms bins from −10 to +30 ms (off → on). All eight decreased. Shape the first 30 ms relative to 30–50 ms within the vowel. Skip this gain stage if the steady span is at most 50 ms. Matched `2-extended-1.wav` and `4-extended-duet.wav` play in that order. Listening pending.

**Español** · Al inicio de la nota se adelanta la sonorización y se compensa la pérdida de potencia si el aire entrante supera 12 ms. Efecto pleno a 18 ms, gradual para vocales de 60 a 90 ms. Se excluyen curvas de tono explícitas, espacios de nombres privados de la vocal y aperturas palatales marcadas. Máxima diferencia RMS entre intervalos consecutivos de 10 ms entre −10 y +30 ms (sin → con). Bajó en los ocho casos. Se ajustan los primeros 30 ms según el tramo de 30 a 50 ms de la vocal si la parte estable supera los 50 ms. Los WAV nivelados `2-extended-1.wav` y `4-extended-duet.wav` siguen ese orden. Falta la escucha.

**简体中文**　音符起点若前一辅音的气流延续超过 12 ms，则稍早混入有声成分并补偿能量损失。18 ms 达到最大，元音长度在 60 至 90 ms 间逐渐生效。跳过显式音高曲线、元音私有命名空间和标记的腭化开口。表中为 −10 到 +30 ms 内相邻 10 ms 区间的最大 RMS 差（关 → 开）。八例均减小。按元音 30–50 ms 的音量调整前 30 ms，稳定段不超过 50 ms 则跳过此增益调整。匹配音量的 `2-extended-1.wav` 和 `4-extended-duet.wav` 同样先关后开。尚未听评。

### 位相別の発音 / Onsets by phase / Ataques por fase / 不同相位的起音

[check_long_air_phase.py](../../../../../../examples/sdk/offline-singing/check_long_air_phase.py) · `python examples/sdk/offline-singing/check_long_air_phase.py long-air air-phase`

| IPA | n | off → on (mean dB) | File |
|---|---:|---:|---|
| ha, ho · lead | 16 | 7.93 → 4.33 | phase.json |
| ha, ho · lower | 16 | 7.08 → 4.32 | phase.json |
| he, hu | 16 | 7.99 → 5.37 | probes.json |

**日本語**　子音の開始から声帯波形の読み出し位置を¼周期ずつずらし、前表の最大差を比較した。32例すべてで縮小。追加の16例では後続母音を直接 /e/・/u/ に替え、主声部を2半音下げ、下声部を2半音上げた。位相は⅛・⅝周期。歌詞からの変換と聴感は未評価。

**English** · Replay from consonant onset at quarter-cycle offsets. The preceding peak-step metric decreased in all 32 comparisons. In 16 extra engine probes, substitute IPA /e/ or /u/ directly, shift the lead down and lower part up two semitones and use ⅛ and ⅝ cycles. No text conversion or listening evaluation.

**Español** · Desde el inicio de la consonante se varía la fase en cuartos de ciclo. El máximo anterior bajó en las 32 comparaciones. En 16 pruebas adicionales se sustituyó directamente la vocal por /e/ o /u/, bajando la voz principal y subiendo la grave dos semitonos con fases de ⅛ y ⅝ de ciclo. No se evaluaron la conversión de texto ni la escucha.

**简体中文**　从辅音起点起以四分之一周期为步长改变声门波形的读出相位，32 组的最大差值均减小。另 16 组直接替换为 IPA /e/ 或 /u/，主声部降低两个半音，低声部升高两个半音，相位为 ⅛ 和 ⅝ 周期。尚未评估歌词转换和听感。

### 速い歌詞と強弱 / Fast phrases / Frases rápidas / 快速乐句

[check_fast_air.py](../../../../../../examples/sdk/offline-singing/check_fast_air.py) · `python examples/sdk/offline-singing/check_fast_air.py fast-air` → `fast-air/metrics.json`, `fast-air/4-160-extended/duet.wav`

| BPM at vowel | ms | off → -longair2 → -longair3 (dB) | ↓ / 8 |
|---|---:|---:|---:|
| 240 | 58.33 | 5.85 → 5.85 → 5.52 | 7 |
| 200 | 70 | 7.86 → 7.61 → 5.19 | 8 |
| 160 | 87.5 | 7.79 → 6.43 → 6.32 | 8 |

**日本語**　息を短くする前の長さで音量補正を決める。息が12〜15 ms、母音が50〜70 msで補正を徐々に強める。160→200、200→240、240→160 BPMで /ha/ とテンポ変更をまたぐ /ho/ を合成。表は前節の最大RMS差の平均。旧版は過去の測定。↓ は設定なしと比べて縮小した数。extended の主声部 /ha/ で6.18→6.20 dB。フレーズ全体のRMS差は最大0.07 dB以内、7母音の最大・最小RMSの差の変動は0.41 dB以内。全例で母音からの再開結果が一致。WAVは音量を合わせて設定なし→新版。聴感未評価。

**English** · Set gain from the incoming air span before shortening. Ramp gain control over 12–15 ms of air and 50–70 ms of vowel. Render /ha/ and a tempo-straddling /ho/ with 160→200, 200→240 and 240→160 BPM. Mean of the preceding maximum RMS steps, including historical revision 2. ↓ counts reductions from off. Extended lead /ha/ rose from 6.18 to 6.20 dB. Whole-phrase RMS changed by at most 0.07 dB and the range of seven vowel levels by at most 0.41 dB. All vowel resumes matched. Matched WAV order is off then current. Listening pending.

**Español** · El ajuste usa la duración del aire antes de acortarlo y crece entre 12 y 15 ms de aire y entre 50 y 70 ms de vocal. Se sintetizaron /ha/ y /ho/ sobre el cambio de tempo a 160→200, 200→240 y 240→160 BPM. Media de los máximos anteriores, incluida la revisión histórica 2. ↓ cuenta reducciones frente al ajuste desactivado. En /ha/ principal de extended subió de 6,18 a 6,20 dB. El RMS de la frase varió como máximo 0,07 dB y el rango de las siete vocales 0,41 dB. Todas las reanudaciones coincidieron. WAV nivelado sin ajuste y luego con él. Falta la escucha.

**简体中文**　按缩短前的气流时长决定增益补偿，在气流 12–15 ms、元音 50–70 ms 范围内渐强。以 160→200、200→240 和 240→160 BPM 合成 /ha/ 及跨越变速点的 /ho/。表中为上节最大 RMS 差的平均值，含旧版历史数据。↓ 为相对关闭时减小的数量。extended 主声部 /ha/ 从 6.18 增至 6.20 dB。整句 RMS 变化不超过 0.07 dB，七个元音的音量极差变化不超过 0.41 dB。从元音起点续合成的结果均一致。WAV 已匹配音量，先关后开。尚未听评。

### 短い /h/ の息 / Brief /h/ / Aire de /h/ breve / 短 /h/ 的气流

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · `--brief-h` + `--aspirate` · `-briefh/1` · [check_brief_h.py](../../../../../../examples/sdk/offline-singing/check_brief_h.py)

```sh
python examples/sdk/offline-singing/check_brief_h.py fast-air brief-h
```

| /h/ ms | n | Δ dB 5–10 ms | Δ dB /h/ |
|---|---:|---:|---:|
| 25 | 8 | +4.35 | +0.81 |
| 30 | 8 | +5.37 | +0.54 |
| 37.5 | 8 | +1.54 | +0.12 |

**日本語**　前節の fast-air を入力にする。独自名前空間のない IPA /h/ で、10 msを超え45 ms未満のときだけ息の立ち上がりを短縮する。20〜25 msで効果が最大になり、子音長の¼で立ち上がる。表は設定を加えたときの平均RMS変化（子音開始から5〜10 msと子音全体）。後続母音冒頭10 msの差は最大0.011 dB以内。母音からの再開と末尾編集後の差分合成が全体合成と一致。音量を合わせた `brief-h/4-200-extended/compare-duet.wav` は設定なし→あり。聞き取りやすさは未評価。

**English** · Use fast-air above. Shorten the pressure rise only for unnamespaced IPA /h/ longer than 10 and shorter than 45 ms. At full strength (20–25 ms), the rise lasts one quarter of the consonant. Mean RMS changes after enabling the option are shown for 5–10 ms after onset and the entire consonant. The next vowel’s first 10 ms changed by at most 0.011 dB. Vowel resumes and the final note edit matched full renders. Matched `brief-h/4-200-extended/compare-duet.wav` plays off then on. Intelligibility untested.

**Español** · Usa fast-air. Solo se acorta el ataque de /h/ en IPA sin espacio de nombres cuando dura más de 10 y menos de 45 ms. A plena intensidad (20–25 ms), el ataque ocupa un cuarto de la consonante. La tabla indica el cambio medio de RMS de 5 a 10 ms desde el inicio y en toda la consonante. Los primeros 10 ms de la vocal cambiaron como máximo 0,011 dB. Las reanudaciones y la edición final coincidieron con la síntesis completa. En `brief-h/4-200-extended/compare-duet.wav` se oye primero sin ajuste y luego con él a igual RMS. Inteligibilidad sin evaluar.

**简体中文**　使用上节的 fast-air。仅对无命名空间且时长大于 10 ms、小于 45 ms 的 IPA /h/ 缩短气流上升时间。20–25 ms 时效果最大，上升时间为辅音时长的四分之一。表中为开启后辅音起点后 5–10 ms 和整个辅音的平均 RMS 变化。后续元音前 10 ms 变化不超过 0.011 dB。从元音续合成及修改末音后的局部合成均与完整合成一致。`brief-h/4-200-extended/compare-duet.wav` 已匹配音量，先关后开。尚未评估可懂度。
