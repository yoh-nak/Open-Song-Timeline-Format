# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v7

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v7.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v7.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v7.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v7.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v7.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score and IPA choices](../../../../../../examples/sdk/offline-singing/wind_song.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Test](../../../../../../examples/sdk/offline-singing/check_phrase_v7.py) · [v6](phrase-v6.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v7.py wind-test
py -3 examples/sdk/offline-singing/check_phrase_v7.py wind-test --verify
```

| A | B | B expanded |
|---|---|---|
| `connected_singer(profile)` + `--phrase-v6` | `connected_singer(profile)` + `--phrase-v7` | A + `--timed-vibrato --final-breath --breath-fade --balanced-breath --m-closure --n-fundamental --close-support --close-join --ni-bridge --ni-balance --ni-range --wide-m --descending-no` |

| WAV · A → 0.5 s → B | Lead | Lower | Bend error at frame 60000 (cent) · lead / lower |
|---|---|---|---|
| `wind-ab.wav` | compact | extended | −0.061 / +0.014 |
| `wind-swap-ab.wav` | extended | compact | −0.092 / +0.031 |

| 48 kHz · frame | 21600 | 24000 | 60000 | 166200 | 169800 | 196800 | 229200 | 232800 | 233280 |
|---|---|---|---|---|---|---|---|---|---|
| BPM | 120 | 120 | 100 | 100 | 100 | 80 | 80 | 80 | 80 |
| IPA / PCM | /ç/ | /ɯ/ or /u/ | +20 cent | /m/ | /a/ | /i/ | /k/ | note end | PCM end |

## --z-opening

[Test](../../../../../../examples/sdk/offline-singing/check_z_opening.py) · A = `connected_singer(profile)` + `--phrase-v7` · B = A + `--z-opening` · requires `--z-blend --z-slide`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_z_opening.py opening-test
py -3 examples/sdk/offline-singing/check_z_opening.py opening-test --verify
```

| musique · WAV | IPA | max Δ dB / 10 ms · A → B |
|---|---|---|
| [compact] `musique0-ab.wav` | /uzi/ | 3.143 → 2.051 |
| [extended] `musique1-ab.wav` | /yzi/ | 4.425 → 3.747 |
| [extended] `musique0-swap-ab.wav` | /yzi/ | 3.467 → 2.361 |
| [compact] `musique1-swap-ab.wav` | /uzi/ | 4.293 → 3.533 |

日本語 · 7半音下がる /zi/ で母音へ戻る時間を32 msから42 msに延長しました。表は10 ms窓のRMSを1 msごとに測った最大変化です。/z/ 内の2つの20 ms窓で4〜12 kHzの電力差は0.19 dB未満でした。/i/ は同一です。聴感は未評価です。

English · During a seven-semitone descent into /i/, the opening extends from 32 to 42 ms. The table compares peak changes in 10 ms RMS windows sampled every millisecond. Power at 4–12 kHz differed by less than 0.19 dB in two 20 ms windows within /z/. The /i/ PCM is identical. Listening is pending.

Español · Al bajar siete semitonos hacia /i/, la apertura pasa de 32 a 42 ms. La tabla compara los cambios máximos de RMS en ventanas de 10 ms cada milisegundo. En dos ventanas de 20 ms dentro de /z/, la potencia de 4 a 12 kHz varió menos de 0,19 dB. El PCM de /i/ es idéntico. Falta la escucha.

简体中文 · 下行七个半音至 /i/ 时，过渡从 32 ms 延长到 42 ms。表中每毫秒用 10 ms 窗测量均方根电平，列出最大变化。/z/ 内两个 20 ms 窗的 4–12 kHz 功率差小于 0.19 dB。/i/ 的 PCM 完全相同。尚未试听。

## --z-entry

[Test](../../../../../../examples/sdk/offline-singing/check_z_entry.py) · A = `connected_singer(profile)` + `--phrase-v7 --z-opening` · B = A + `--z-entry` · requires `--z-blend --z-slide`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_z_entry.py entry-test
py -3 examples/sdk/offline-singing/check_z_entry.py entry-test --verify
```

| entry-test · WAV | IPA | max Δ dB / 10 ms · A → B |
|---|---|---|
| `musique0-ab.wav` | /uzi/ | 2.721 → 2.646 |
| `musique1-ab.wav` | /yzi/ | 3.472 → 3.093 |
| `musique0-swap-ab.wav` | /yzi/ | 3.001 → 2.400 |
| `musique1-swap-ab.wav` | /uzi/ | 3.608 → 3.048 |

日本語 · 下降する /z/ の前後で声の強さを徐々に下げます。表は境界の前後30 msで測った10 ms窓のRMS変化です。差は母音末尾26 msと /z/ 冒頭28 msの範囲内です。自然さは未試聴です。

English · Taper voicing across the onset of a descending /z/. The table measures changes in 10 ms RMS windows within 30 ms of the join. Differences are confined to the last 26 ms of the vowel and first 28 ms of /z/. Listening is pending.

Español · La intensidad de la voz disminuye gradualmente al entrar en la /z/ descendente. Se midieron cambios de RMS en ventanas de 10 ms a ±30 ms de la unión. Solo cambian los últimos 26 ms de la vocal y los primeros 28 ms de /z/. Falta la escucha.

简体中文 · 进入下行的 /z/ 时逐渐减弱发声。表中用 10 ms 窗测量交界前后 30 ms 内的均方根电平变化。差异仅限于元音末尾 26 ms 和 /z/ 开头 28 ms。尚未试听。

## --vibrato-phase DEGREES

[Test](../../../../../../examples/sdk/offline-singing/check_vibrato_phase.py) · `--vibrato` · −180° … +180° · default 0° · A = `connected_singer(profile)` + `--phrase-v7 --z-entry --z-opening` · B = A + `--vibrato-phase -60` (lower only)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_vibrato_phase.py phase-test
py -3 examples/sdk/offline-singing/check_vibrato_phase.py phase-test --verify
```

| WAV · A → B | Lower | /i/ pitch correlation | Lower mean (cent) |
|---|---|---|---|
| `ending-ab.wav` | extended | 0.934 → 0.162 | −0.69 → −1.13 |
| `ending-swap-ab.wav` | compact | 0.927 → 0.141 | −0.68 → −1.10 |

日本語 · 二重唱で揺れが重なるとき、声部ごとに自動ビブラートの位相をずらせます。ノート時刻、指定ピッチカーブ、上声は維持します。表は最後の /i/ の開始270～610 ms後から10 ms間隔で測った35点です。−60度はこの曲の比較用です。相関と自然さの関係は未試聴です。

English · Offset automatic pitch vibrato per voice when a duet pulses together. Note times, authored bends and the lead remain unchanged. The table uses 35 estimates starting every 10 ms from 270 to 610 ms into the last /i/. The −60° choice belongs to this example. Listening preference remains unknown.

Español · Si las dos voces vibran juntas, ajuste la fase del vibrato automático por voz. Se conservan los tiempos, las curvas escritas y la melodía. Se tomaron 35 estimaciones cada 10 ms entre 270 y 610 ms desde el inicio de la última /i/. Los −60° corresponden a este ejemplo. Falta la escucha.

简体中文 · 二重唱的颤音同步时，可按声部调整自动颤音相位。音符时间、指定音高曲线和高声部保持不变。末尾 /i/ 开始后 270 至 610 ms，每隔 10 ms 估计一次，共 35 次。−60° 仅用于本例。听感尚未评估。

## Blind phase comparison

[Pack and score](../../../../../../examples/sdk/offline-singing/blind_phase.py) · [Check](../../../../../../examples/sdk/offline-singing/check_blind_phase.py) · [Input](../../../../../../examples/sdk/offline-singing/check_vibrato_phase.py)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_vibrato_phase.py phase-test --verify
py -3 examples/sdk/offline-singing/blind_phase.py phase-test phase-listen
py -3 examples/sdk/offline-singing/check_blind_phase.py phase-listen
py -3 examples/sdk/offline-singing/blind_phase.py --score phase-listen responses.json
```

| Lower phase | Interval SD · extended / compact (cent) | Peak absolute deviation · extended / compact (cent) |
|---|---|---|
| 0° | 2.77 / 2.90 | 4.98 / 5.43 |
| +60° | 5.15 / 5.01 | 9.62 / 9.20 |
| −60° | 9.69 / 9.78 | 17.96 / 18.23 |

日本語 · 上の手順で作った `phase-test` を再利用します。新しい `phase-listen/compare.html` で二重唱の語尾を聴き、閉じる前に回答を保存します。最後のコマンドには保存したJSONのパスを渡します。音量を合わせた6組と同一音源の確認用2組は別集計です。表は最後の /i/ の35点で測った900セントの音程差からのずれです。自然さの順位は未確定です。

English · Reuse `phase-test` from above. Play the endings in the new `phase-listen/compare.html`, save before closing and pass the saved JSON path to the last command. Six RMS-matched comparisons and two identical controls are reported separately. The table measures departures from the written 900-cent interval at the 35 points on final /i/. Listening preference is unknown.

Español · Reutilice `phase-test`. Escuche los finales en `phase-listen/compare.html`, guarde antes de cerrar y pase la ruta del JSON al último comando. Se separan seis pares nivelados y dos controles idénticos. La tabla mide la desviación del intervalo escrito de 900 cents en los 35 puntos de la /i/ final. Falta la evaluación auditiva.

简体中文 · 复用上一步的 `phase-test`。在新生成的 `phase-listen/compare.html` 中试听结尾，关闭前保存，并将保存的 JSON 路径传给最后一条命令。六组电平匹配的比较与两组相同音频的对照分别统计。表中为末尾 /i/ 的 35 个测量点相对谱面 900 音分音程的偏差。听感偏好尚不确定。

## --vibrato-depth PERCENT

[Test](../../../../../../examples/sdk/offline-singing/check_vibrato_depth.py) · requires `--vibrato` · 0–100% · default 100% · lower `--vibrato-phase -60` · A = 100% → B = 60%

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_vibrato_depth.py depth-test
py -3 examples/sdk/offline-singing/check_vibrato_depth.py depth-test --verify
```

| WAV | Lower | Lower pitch SD (cent) | Interval SD (cent) | Peak interval deviation (cent) |
|---|---|---|---|---|
| `ending-ab.wav` | extended | 7.80 → 4.64 | 9.69 → 7.88 | 17.96 → 14.41 |
| `ending-swap-ab.wav` | compact | 7.77 → 4.63 | 9.78 → 7.94 | 18.23 → 14.65 |

日本語 · 音程の揺れ幅だけを声部ごとに抑えます。0%でも語尾の音程下降は残り、指定ピッチカーブは維持されます。位相比較と同じ35点で測定しました。60%は今回の比較用です。自然さは未試聴です。

English · Reduce automatic pitch vibrato per voice. At 0% the separate phrase-end descent remains. Authored bends are preserved. Measurements use the same 35 points as the phase comparison. The 60% setting is an example. Listening is pending.

Español · Reduzca la amplitud del vibrato automático por voz. Al 0% se conserva el descenso final independiente. Se respetan las curvas escritas. Se midieron los mismos 35 puntos que en la comparación de fase. El 60% es un ejemplo. Falta la escucha.

简体中文 · 可按声部减小自动颤音幅度。设为 0% 时仍保留独立的句尾音高下降，并保留指定音高曲线。测量使用与相位比较相同的 35 个点。60% 仅用于本例。尚未试听。

## --vibrato-onset-ms MS

[Test](../../../../../../examples/sdk/offline-singing/check_vibrato_onset.py) · requires `--vibrato` · integer 100–360 ms · A = automatic (260 ms here) → B = 160 ms · lower `--vibrato-phase -60 --vibrato-depth 60`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_vibrato_onset.py onset-test
py -3 examples/sdk/offline-singing/check_vibrato_onset.py onset-test --verify
```

| WAV | Lead / lower | Early pitch SD · lead (cent) | Early pitch SD · lower (cent) |
|---|---|---|---|
| `ending-ab.wav` | compact / extended | 0.071 → 1.192 | 0.079 → 0.750 |
| `ending-swap-ab.wav` | extended / compact | 0.077 → 1.191 | 0.060 → 0.724 |

日本語 · 自動ビブラートが有効な母音で、揺れ始めを指定できます。指定時は自動タイミングに優先し、ピッチカーブのない持続母音の開始から数えます。十分に長い音では480 msで深さの立ち上がりが終わります。表は最後の /i/ の140～240 msから10 msごとに開始する11窓で測った音程の標準偏差です。聴感は未評価です。

English · Override automatic timing on eligible vowels. Count from the first uncurved vowel in a sustain. On sufficiently long notes the depth ramp still ends at 480 ms. Early pitch SD uses 11 windows starting every 10 ms from 140 to 240 ms into the last /i/. Listening is pending.

Español · El inicio indicado sustituye al automático y se cuenta desde la primera vocal sostenida sin curva de tono. En notas suficientemente largas la profundidad termina de crecer a los 480 ms. La desviación típica se mide en 11 ventanas que empiezan cada 10 ms entre 140 y 240 ms desde el inicio de la /i/ final. Falta la escucha.

简体中文 · 指定值优先于自动时机，从持续音中首个没有音高曲线的元音开始计时。音符足够长时，颤音深度仍在 480 ms 时结束增长。表中音高标准差取自末尾 /i/ 开始后 140 至 240 ms 内每隔 10 ms 起始的 11 个窗口。尚未试听。

## Vibrato between bends

[Test and flags](../../../../../../examples/sdk/offline-singing/check_bend_onset.py) · `--curve-vibrato-entry --curve-vibrato-exit --vibrato-onset-ms 100` · A = 0% → B = 100%

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_bend_onset.py bend-test
py -3 examples/sdk/offline-singing/check_bend_onset.py bend-test --verify
```

| WAV | Peak absolute deviation from MIDI 79 · 0–240 ms (cent) |
|---|---|
| `compact-ab.wav` | 0.64 → 3.52 |
| `extended-ab.wav` | 0.61 → 3.56 |

日本語 · 日本語の /i/ を伸ばし、指定した2本のピッチカーブの間に350 msの区間を置きます。以前は開始を100 msに指定しても260 msとして残り時間を判定していました。修正後は指定時刻から次のカーブまでの250 msで揺れを加減します。残り140 ms以下では揺れません。50、100、200 msで分割した再開試験は同一波形でした。聴感は未評価です。

English · A sustained Japanese /i/ has 350 ms between written bends. The previous depth calculation assumed 260 ms even with a 100 ms onset. It now uses the remaining 250 ms. At most 140 ms of room leaves vibrato off. Resuming at splits 50, 100 and 200 ms into the gap reproduced the unsplit PCM. Listening is pending.

Español · La /i/ japonesa sostenida tiene 350 ms entre curvas de tono. Antes se calculaba la profundidad con 260 ms aunque se indicaran 100 ms. Ahora se usan los 250 ms restantes. Si quedan 140 ms o menos no hay vibrato. Al reanudar en divisiones a 50, 100 y 200 ms se obtuvo el mismo PCM. Falta la escucha.

简体中文 · 日语长元音 /i/ 的两条音高曲线之间有 350 ms。此前即使指定 100 ms，也按 260 ms 计算余量。修复后使用剩余的 250 ms 调节颤音深度。剩余时间不超过 140 ms 时不加颤音。在间隔内 50、100、200 ms 处分割并恢复合成，PCM 与未分割时相同。尚未试听。

## --z-curve

[Test and flags](../../../../../../examples/sdk/offline-singing/check_z_curve.py) · A = `--z-slide` · B = A + `--z-curve` · IPA /z/ · 1–10560 frames (48 kHz) · ≤ 1200 cent

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_z_curve.py z-test
py -3 examples/sdk/offline-singing/check_z_curve.py z-test --verify
```

| WAV | Lead | /z/ onset step (cent) | /i/ onset step (cent) |
|---|---|---|---|
| `lead-ab.wav` | compact · /uzi/ | 700 → 0 | 35 → <0.001 |
| `lead-swap-ab.wav` | extended · /yzi/ | 700 → 0 | 35 → <0.001 |

日本語 · ノートに先行する /z/ で直前の母音から指定カーブの始点まで音程をつなぎます。表は声帯音源の隣接サンプルから求めた段差です。始点を＋35から−20セントへ編集すると、上声は124800フレームから再開し、10800フレームを照合後に135600から233280の直前まで差し替えました。下声を再利用した結果は全曲再合成と一致しました。聴感は未評価です。

English · Bridge the preceding vowel to the first bend value during pre-note /z/. Steps are measured on adjacent glottal source samples. Editing +35 to −20 cents resumed the lead at frame 124800, verified 10800 frames and replaced [135600, 233280). Reusing the lower voice gave the same mix as a full render. Listening is pending.

Español · La /z/ anticipada enlaza la vocal anterior con el inicio de la curva. Los saltos se midieron entre muestras contiguas de la fuente glótica. Al cambiar +35 a −20 cents, la voz principal se retomó en 124800, se comprobaron 10800 muestras y se sustituyó [135600, 233280). Con la voz grave reutilizada la mezcla coincidió con la síntesis completa. Falta la escucha.

简体中文 · 提前发音的 /z/ 将前一元音连接到音高曲线起点。表中为声门音源相邻采样点的音高跳变。起点从 +35 改为 −20 音分后，高声部从第 124800 帧恢复，核对 10800 帧后替换 [135600, 233280)。复用低声部的混音与完整合成一致。尚未试听。

## Short /z/

[25 ms test](../../../../../../examples/sdk/offline-singing/check_short_z.py) · `--z-curve` · `-zcurve2/1` · A = off → B = on

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_short_z.py short-z
py -3 examples/sdk/offline-singing/check_short_z.py short-z --verify
```

| WAV | Lead | /z/ onset step (cent) | /i/ onset step (cent) |
|---|---|---|---|
| `lead-ab.wav` | compact · /uzi/ | 700 → 0 | 35 → 0.0014 |
| `lead-swap-ab.wav` | extended · /yzi/ | 700 → 0 | 35 → 0.0014 |

日本語 · 36 ms未満でも指定カーブへ音程をつなぎます。表は声帯音源の音程です。従来の境界付近の1727～1729フレームでは、隣接サンプル間の最大変化が約0.58セントでした。極端に短いと移行は急になります。1 msは数値試験のみで、聴感は未評価です。

English · Pitch now connects to the curve below 36 ms. The table uses source pitch. Across 1727–1729 frames the largest adjacent step was about 0.58 cent. Very short gates still force a rapid transition. The 1 ms case was a numerical probe only. Listening is pending.

Español · El tono enlaza con la curva incluso por debajo de 36 ms. La tabla mide la fuente glótica. Entre 1727 y 1729 muestras el salto máximo fue de unos 0,58 cents. Con muy poco tiempo la transición sigue siendo rápida. La prueba de 1 ms fue solo numérica. Falta la escucha.

简体中文 · 不足 36 ms 时也连接到指定曲线。表中为声门音源音高。长度为 1727 至 1729 帧时，相邻采样点最大变化约 0.58 音分。时长极短时过渡仍然很快。1 ms 仅做数值测试，尚未试听。

## --z-anticipation

[Test](../../../../../../examples/sdk/offline-singing/check_early_z.py) · A `--z-slide --z-curve` · B adds `--z-anticipation` · 48 kHz

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_early_z.py early-z
py -3 examples/sdk/offline-singing/check_early_z.py early-z --verify
```

| /z/ frames | A max cent/frame | B max cent/frame |
|---|---|---|
| 1 | 665 | 0.866 |
| 600 | 1.662 | 0.866 |

JA · 到着音にカーブがある短い /z/ で、発音時刻を固定し、直前のカーブのない母音の後半から最長24 msかけて音程を移す。表は声帯音源の測定値。日仏二声の音量を合わせた比較は `wind-ab.wav`、上声は `lead-ab.wav`。配役交換版には `-swap` が付く。試聴評価は未実施。

EN · For short /z/ with an incoming bend, B uses up to half the preceding uncurved vowel for a transition of up to 24 ms, keeping gates fixed. The table measures source pitch. Level-matched A then B in the Japanese/French duet and lead files above. No listening assessment.

ES · Para /z/ breve con curva de llegada, B usa hasta la mitad de la vocal anterior sin curva para una transición de hasta 24 ms sin mover los fonemas. La tabla mide el tono de la fuente. Dúo japonés/francés y voz principal con nivel igualado, A y luego B. Sin evaluación auditiva.

ZH · 短 /z/ 的目标音有音高曲线时，B 最多借用前一个无曲线元音的后半段，让过渡持续至多 24 毫秒，保持音素时刻。表中测量的是声源音高。日法双声部和主声部的对比音频已匹配音量，先 A 后 B。尚未听评。

### /z/ · 0 pitch curves

[Test](../../../../../../examples/sdk/offline-singing/check_plain_z.py) · A `--z-curve` · B adds `--z-anticipation` (`+z-curve/3`) · 48 kHz

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_plain_z.py plain-z
py -3 examples/sdk/offline-singing/check_plain_z.py plain-z --verify
```

JA · 前後の音にカーブがない場合も、1オクターブ以内の移行で52 ms未満の /z/ に対応。12.5 msの例では声帯音源の最大隣接差が700から0.911 centに減少。母音の自動ビブラートは6地点で変更前との差が1 cent未満。上記と同名の比較音源を別フォルダーに出力。聴感は未評価。

EN · Without either curve, B also joins /z/ shorter than 52 ms within an octave. At 12.5 ms the maximum source step fell from 700 to 0.911 cents. Automatic vowel vibrato differed by less than one cent at six probes. Same A/B filenames in a separate directory. Listening pending.

ES · Sin curvas, B enlaza /z/ de menos de 52 ms hasta una octava. Con 12,5 ms el salto máximo de la fuente bajó de 700 a 0,911 cents. El vibrato automático varió menos de un cent en seis puntos. Mismos nombres de audio en otra carpeta. Sin evaluación auditiva.

ZH · 两音均无曲线时，B 也可衔接一个八度以内、短于 52 毫秒的 /z/。在 12.5 毫秒的示例中，声源最大相邻音高差从 700 降至 0.911 音分。自动颤音的六个测量点前后差异均小于一音分。对比音频同名，保存在另一目录中。尚未听评。

## --vowel-rise

[Test](../../../../../../examples/sdk/offline-singing/check_vowel_rise.py) · A `connected_singer(profile) + --phrase-v7` · B adds `--vowel-rise` (requires `--vowel-level`) · 48 kHz

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_vowel_rise.py vowel-rise
py -3 examples/sdk/offline-singing/check_vowel_rise.py vowel-rise --verify
```

| Frame | Voice | Singer | IPA | A peak rise (dB / 10 ms) | B |
|---|---|---|---|---:|---:|
| 117600 | lead | compact | a → u | 1.665 | 0.796 |
| 103200 | lower | extended | a → ɯ | 1.577 | 0.938 |
| 117600 | lower | compact | a → u | 1.664 | 0.710 |

JA · カーブのない異なる母音の接続で、前の母音の末尾60 msを測り、急な音量上昇に先立つ部分を最大1.2 dB補う。日仏二声の配役を交換して20か所を比較し、8か所で上昇幅が縮小。ほかの区間はPCMが一致した。二声全体は `wind-ab.wav`、上声の抜粋は `voice0-ab.wav`。音量を揃えたAとBの間に0.5秒の無音を挟む。聴感は未評価。

EN · Between distinct uncurved vowels, B measures the last 60 ms of the first vowel and adds up to 1.2 dB before a late rise. Across 20 joins in two Japanese/French duet assignments, eight rises decreased. PCM elsewhere was identical. Full duet and lead excerpt above use matched levels with 0.5 s of silence between A and B. Listening pending.

ES · Entre vocales distintas sin curva, B mide los últimos 60 ms de la primera y añade hasta 1,2 dB antes de una subida tardía. De 20 enlaces del dúo japonés/francés con ambas asignaciones, ocho subidas disminuyeron. El resto del PCM se mantuvo idéntico. Dúo y extracto de voz principal con niveles igualados y 0,5 s de silencio entre A y B. Sin evaluación auditiva.

ZH · 不同元音相连且均无曲线时，B 测量前一个元音的最后 60 毫秒，在音量突升前最多补偿 1.2 dB。日法双声部互换歌手后，共测量 20 处连接，其中 8 处上升幅度减小，其余区域的 PCM 一致。双声部及主声部片段已匹配音量，A 和 B 之间静音 0.5 秒。尚未听评。

## --brief-nucleus

[Test](../../../../../../examples/sdk/offline-singing/check_brief_nucleus.py) · A `connected_singer(profile) + --phrase-v7` · B adds `--brief-nucleus` (requires `--vowel-core`)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_brief_nucleus.py brief-e
py -3 examples/sdk/offline-singing/check_brief_nucleus.py brief-e --verify
```

| /me/ → /o/ · 12 ms /e/ | A spectral distance | B spectral distance |
|---|---:|---:|
| compact · lead | 0.18965 | 0.00172 |
| compact · lower | 0.22275 | 0.00213 |
| extended · lead | 0.32010 | 0.00270 |
| extended · lower | 0.29545 | 0.00313 |

JA · 12 ms の /e/ で移行開始が母音より前になり合成が停止したため、A・Bともに移行を母音内に収めた。B は次の母音への移行を遅らせ、短い母音の前半を保つ。日西二声で同音程の160 msの /e/ を基準に、短い母音の最初の3分の2で4 kHzまでの正規化振幅スペクトルの距離を測定。小さいほど基準に近い。音量を合わせた `compact-ab.wav` と `extended-ab.wav` はA、Bの順。聞き取りやすさは未評価。

EN · Both versions bound the blend to the vowel to fix a crash on a 12 ms /e/. B delays the transition to retain the first half of the vowel. In the Japanese/Spanish duet, compare the first two thirds with the same window of a 160 ms /e/ at matching pitch. Smaller distances between normalized magnitude spectra up to 4 kHz indicate closer agreement. Level-matched A then B. Intelligibility untested.

ES · Ambas versiones limitan la transición a la vocal para evitar un fallo con /e/ de 12 ms. B retrasa la transición para conservar la primera mitad. En el dúo japonés/español se comparan los dos primeros tercios con la misma ventana de una /e/ de 160 ms a igual altura. Una distancia menor entre espectros de amplitud normalizados hasta 4 kHz indica mayor similitud. A y luego B con niveles igualados. Comprensión sin evaluar.

ZH · 两版均将过渡限制在元音内，修复 12 毫秒 /e/ 导致的合成中断。B 延迟过渡以保留元音前半段。在日西双声部中，将短元音前面三分之二与同音高 160 毫秒 /e/ 的相同片段比较。4 kHz 以内的归一化幅度谱距离越小，表示越接近参考音。音量已匹配，先 A 后 B。尚未评估可懂度。

### /e/ → /o/ → /i/

[Test](../../../../../../examples/sdk/offline-singing/check_linked_nuclei.py) · `--brief-nucleus` · A `briefnucleus/1` · B `briefnucleus2/1`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_linked_nuclei.py linked-eo
py -3 examples/sdk/offline-singing/check_linked_nuclei.py linked-eo --verify
```

| compact · lead · 12 ms + 12 ms | A spectral distance | B spectral distance |
|---|---:|---:|
| /e/ | 0.17883 | 0.00172 |
| /o/ | 0.03073 | 0.00485 |

JA · 次の母音が短いときの補正量を4～10 msで徐々に増やす。日西二声で /e/ と /o/ を10＋10、12＋12、20＋12 msに設定し、それぞれを160 msに延ばした基準と比較。両配役で音色の距離が縮小。12＋12 msの音量を揃えた比較は `duet-ab.wav` と配役交換版 `duet-swap-ab.wav`。試聴評価は未実施。

EN · B increases protection as the next vowel grows from 4 to 10 ms. The Japanese/Spanish duet uses 10+10, 12+12 and 20+12 ms for /e/ and /o/. Each vowel moved closer to its own 160 ms reference with both assignments. The matched A/B files above use 12+12 ms. Listening pending.

ES · B aumenta la protección cuando la vocal siguiente pasa de 4 a 10 ms. En el dúo japonés/español se probaron 10+10, 12+12 y 20+12 ms para /e/ y /o/. Cada vocal se acercó a su referencia de 160 ms en ambos repartos. Los audios A/B de nivel igualado usan 12+12 ms. Sin evaluación auditiva.

ZH · 后一个元音从 4 延长到 10 毫秒时，B 逐渐加强保护。日西双声部中 /e/ 和 /o/ 分别采用 10+10、12+12 和 20+12 毫秒。两种歌手分配下，各元音都更接近自身 160 毫秒的参考音。音量匹配的 A/B 音频采用 12+12 毫秒。尚未听评。

## --vowel-portamento

[Test](../../../../../../examples/sdk/offline-singing/check_vowel_portamento.py) · A `connected_singer(profile) + --phrase-v7 --brief-nucleus` · B adds `--vowel-portamento` (requires `--syllable-slide`)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_vowel_portamento.py vowel-slide
py -3 examples/sdk/offline-singing/check_vowel_portamento.py vowel-slide --verify
```

| /e/ → /o/ · −700 cents · 48 kHz | A max cents/frame | B max cents/frame |
|---|---:|---:|
| 40 ms → 100 ms | 700 | 1.641 |
| 60 ms → 100 ms | 2.625 | 1.094 |
| 65 ms → 100 ms | 1.733 | 1.094 |
| 75 ms → 100 ms | 1.001 | 1.001 |

JA · 異なる母音が続くとき、短い方の3分の1と20 msのうち短い時間を音程移行に確保する。既に長い移行と指定カーブは維持。日西二声の40・60・65 msで、10 msごとの最大音量差は全体で4.23から2.06 dBに縮小したが、12条件中6条件では増加した。60 msの比較音源は `duet-ab.wav`、配役交換版は `duet-swap-ab.wav`。音量を揃えたA、Bの順。聴感は未評価。

EN · For distinct connected vowels, reserve one third of the shorter gate up to 20 ms, retaining longer slides and written curves. Across the 40, 60 and 65 ms Japanese/Spanish duet probes the largest 10 ms level step fell from 4.23 to 2.06 dB, but six of twelve individual steps increased. The two matched A/B files use 60 ms with swapped assignments. Listening pending.

ES · Entre vocales distintas enlazadas se reserva un tercio de la más corta hasta 20 ms, conservando transiciones más largas y curvas escritas. En el dúo japonés/español de 40, 60 y 65 ms el salto máximo de nivel por 10 ms bajó de 4,23 a 2,06 dB, aunque aumentó en seis de doce casos. Audios A/B de 60 ms con niveles igualados y ambos repartos. Sin evaluación auditiva.

ZH · 不同元音相连时，预留较短元音的三分之一用于音高过渡，预留量上限为 20 毫秒。保留原本更长的过渡及手写曲线。日西双声部 40、60、65 毫秒样例中，10 毫秒音量变化的最大值从 4.23 降到 2.06 dB，但 12 个条件中有 6 个增大。两种歌手分配的 A/B 音频采用 60 毫秒，音量已匹配。尚未听评。

## --portamento-balance

[Test](../../../../../../examples/sdk/offline-singing/check_portamento_balance.py) · A `--vowel-portamento` · B adds `--portamento-balance` · `+portamento-level/1`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_portamento_balance.py balanced-eo
py -3 examples/sdk/offline-singing/check_portamento_balance.py balanced-eo --verify
```

| /e/ → /o/ · 40, 60, 65 ms → 100 ms | A max dB | B max dB | Reduced |
|---|---:|---:|---:|
| −10…0 vs 0…10 ms | 2.062 | 0.616 | 12/12 |
| Peak adjacent 10 ms change within −40…+20 ms | 2.062 | 1.921 | 9/12 |

JA · 前の母音の末尾10 msの平均二乗値と補正の強さを5バイトで保存し、次の母音の冒頭20 msだけを調整する。表は日西二声の両配役で、境界を挟む音量差と周辺の最大音量差を分けて示す。60 msの比較音源は `duet-ab.wav` と配役交換版 `duet-swap-ab.wav`。音量を揃えたA、Bの順。聴感は未評価。

EN · Five checkpoint bytes store the final 10 ms mean square and correction strength. Only the first 20 ms of the next vowel can change. The table separates the boundary step from the largest nearby step for both Japanese/Spanish duet assignments. Matched 60 ms A/B files above. Listening pending.

ES · Cinco bytes guardan la media de los cuadrados de las muestras de los últimos 10 ms y la intensidad del ajuste. Solo se modifican los primeros 20 ms de la vocal siguiente. La tabla distingue el salto en el límite del mayor salto cercano en ambos repartos del dúo japonés/español. Audios A/B de 60 ms con niveles igualados. Sin evaluación auditiva.

ZH · 用五字节保存前一元音末尾 10 毫秒的均方值和补偿强度。仅调整后一元音开头的 20 毫秒。表中分别统计日西双声部两种歌手分配下的边界音量差和附近最大音量差。60 毫秒样例的 A/B 音量已匹配。尚未听评。

## ja

「ひゅうひゅうと かぜがうたうよ Oh, tu es ma musique」を新しい出力先に合成します。例のエンジンでフレーズ設定を一つ選びます。曲に必要な子音は両版とも `connected_singer` で有効にします。compact の未対応9音素を `diagnostics*.json` に記録し、スコアにある日本語 /ɯ/ → /u/、フランス語 /y/ → /u/、/ɛ/ → /e/ をその声部だけで使います。発音の区別は一部失われます。

音量を合わせた上声は `voice0*-ab.wav`、下声は `voice1*-ab.wav` です。下声の変化はわずかです。個別指定とのPCM一致、下声の最終音を2半音上げた差分と全曲合成の一致を確認しました。音程は表の1地点で測定しました。自然さの試聴、他社エンジン、リアルタイムは未検証です。

## en

Render into a new directory. Choose one phrase option in the example engine. Both versions use `connected_singer` for the song's consonants. `diagnostics*.json` identifies nine unsupported events on compact. Only that part uses the score's lossy Japanese /ɯ/ → /u/ and French /y/ → /u/, /ɛ/ → /e/ alternatives.

Compare RMS-matched lead `voice0*-ab.wav` and lower `voice1*-ab.wav`. Lower changes are slight. Expanded flags gave identical PCM. Raising the last lower note two semitones gave identical partial and full renders. Pitch was sampled at one point. Listening, external engines and realtime remain untested.

## es

Use una carpeta nueva y una sola opción de frase. Ambas versiones activan las consonantes con `connected_singer`. Los nueve eventos incompatibles de compact aparecen en `diagnostics*.json`. Solo esa voz usa las alternativas con pérdida del archivo, /ɯ/ → /u/ en japonés y /y/ → /u/, /ɛ/ → /e/ en francés.

Compare la melodía `voice0*-ab.wav` y la voz grave `voice1*-ab.wav` con niveles RMS igualados. La voz grave cambia poco. Las opciones explícitas produjeron el mismo PCM. Al subir dos semitonos la última nota grave coincidieron la síntesis parcial y la completa. Se midió la afinación en un punto. Quedan pendientes la escucha, otros motores y el tiempo real.

## zh

请使用新目录并选择一个乐句选项。两版均用 `connected_singer` 启用所需辅音。`diagnostics*.json` 记录 compact 不支持的九个音素事件。仅此声部使用原文件提供的有损替代读音，日语 /ɯ/ → /u/，法语 /y/ → /u/、/ɛ/ → /e/。

可比较均方根电平匹配的高声部 `voice0*-ab.wav` 和低声部 `voice1*-ab.wav`。低声部变化很小。逐项设置生成了相同的 PCM。低声部末音升高两个半音后，局部合成与完整合成一致。只在表中一个位置测量了音高。尚未试听或验证外部引擎及实时合成。
