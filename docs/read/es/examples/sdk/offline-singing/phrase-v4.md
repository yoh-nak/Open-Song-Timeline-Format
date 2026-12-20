# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v4

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v4.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v4.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v4.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v4.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v4.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_phrase_v4.py) · [v3](phrase-v3.md) · [Curves](connected-lines.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v4.py nasal-lines
```

| A | B |
|---|---|
| `--phrase-v3 --vowel-arrival --curved-oi-level --falling-n` | `--phrase-v4` |

| lead · 8 ms RMS range (dB) | extended A → B | compact A → B |
|---|---:|---:|
| なみのね · /o n e/ | 7.518 → 6.230 | 7.025 → 5.794 |
| あの青 · /a n o/ | 5.994 → 5.446 | 6.100 → 5.550 |

## mi mano · --nasal-body

[検証例 · Example · Ejemplo · 示例](../../../../../../examples/sdk/offline-singing/check_mano.py)

```powershell
py -3 examples/sdk/offline-singing/check_mano.py mano
```

| /a n o/ · 8 ms RMS range (dB) | extended | compact |
|---|---:|---:|
| lead · 67 → 72 | 11.396 → 8.110 | 11.307 → 8.114 |
| lower · 67 → 60 | 10.093 → 6.838 | 9.959 → 6.792 |

**日本語**　上記と同じ環境で新しいフォルダーを指定します。ここでは `--phrase-v4` 単独と `--phrase-v4 --nasal-body` を比較します。出発音が MIDI 65 を超え69未満で、1半音を超える移行のとき、直前の母音の第1フォルマントに応じて /n/ の低い共鳴を調整します。補正量は再開状態 `+nbody/1` に保存します。`extended-mano.wav` は主声の「mi mano」、`extended-mix.wav` は3行の二重唱です。音量を合わせ、補正前、0.5秒の無音、補正後の順で収録しています。両声の声門位相と /a/ 開始前のPCMが一致しました。聞き取りやすさは未評価です。

**English**　Use the same environment and a fresh folder. Here the comparison is `--phrase-v4` alone versus adding `--nasal-body`. For departures strictly between MIDI 65 and 69 and moves over a semitone, the preceding vowel's first formant controls low resonance support in /n/. The weight travels in checkpoint extension `+nbody/1`. Play `extended-mano.wav` for the lead excerpt or `extended-mix.wav` for all three lines. The matched versions play without then with support, separated by 0.5 s. Both glottal phase traces and PCM before /a/ were unchanged. Intelligibility remains untested.

**Español**　Use el mismo entorno y una carpeta nueva. Aquí se compara `--phrase-v4` solo y con `--nasal-body`. Para notas de partida entre MIDI 65 y 69, sin incluir los extremos, y saltos mayores de un semitono, el primer formante de la vocal anterior regula el refuerzo de la resonancia baja de /n/. El estado `+nbody/1` conserva el ajuste. Escuche la voz principal en `extended-mano.wav` o el dúo completo en `extended-mix.wav`, primero sin ajuste y después con él, separados por 0,5 s. Ambas fases glotales y el PCM anterior a /a/ se conservaron. Falta evaluar la inteligibilidad.

**简体中文**　沿用上述环境并指定新目录。此处比较单独使用 `--phrase-v4` 和加上 `--nasal-body` 的效果。起始音高在 MIDI 65 与 69 之间（不含端点）且变化超过一个半音时，根据前一个元音的第一共振峰调整 /n/ 的低频共鸣。状态扩展 `+nbody/1` 保存该权重。`extended-mano.wav` 为主声部片段，`extended-mix.wav` 为三行二重唱。先播放未调整版，静音 0.5 秒后播放调整版。两声部声门相位及 /a/ 前的 PCM 均保持一致。尚未评估歌词清晰度。

## mi ma · --ma-release

[検証例 · Example · Ejemplo · 示例](../../../../../../examples/sdk/offline-singing/check_ma_release.py)

```powershell
py -3 examples/sdk/offline-singing/check_ma_release.py ma-release
```

| /m/ → /a/ · max change per 5 ms (dB) | extended | compact |
|---|---:|---:|
| lead | 1.9481 → 1.5142 | 1.7693 → 1.4350 |
| lower | 1.9562 → 1.5258 | 1.7393 → 1.4310 |

**日本語**　ここでは `--phrase-v4 --nasal-body` と、それに `--ma-release` を加えた場合を比較します。後者は `--ma-contrast` が必要で、v4 はこれを含みます。/m/ 末尾44 msで音量の上昇が急なときだけ、/a/ 開始の38〜6 ms前を調整します。表は15 msのHann窓を1 msずつ動かし、5 ms離れた音量の差の絶対値の最大を示します。内部の移調試験32例では17例で縮小し、15例はPCMが同一でした。出力先の `extended-mano.wav` は主声の抜粋、`extended-mix.wav` は二重唱です。RMSを合わせた補正前と補正後を0.5秒の無音で区切っています。聴感は未評価です。

**English**　Compare `--phrase-v4 --nasal-body` with the same settings plus `--ma-release`. It requires `--ma-contrast`, included in v4. A steep rise in the last 44 ms of /m/ enables adjustment only 38–6 ms before /a/. The table reports maximum absolute level changes 5 ms apart (15 ms Hann window, 1 ms hop). Of 32 internal pitch probes, 17 showed smaller changes and 15 retained identical PCM. Play `extended-mano.wav` for the lead excerpt or `extended-mix.wav` for the duet. RMS-matched bypass and correction are separated by 0.5 s. Listening pending.

**Español**　Compare `--phrase-v4 --nasal-body` sin y con `--ma-release`. Requiere `--ma-contrast`, incluido en v4. Si el nivel sube bruscamente en los últimos 44 ms de /m/, solo se ajusta el tramo entre 38 y 6 ms antes de /a/. La tabla muestra el cambio absoluto máximo en 5 ms (ventana Hann de 15 ms cada 1 ms). De 32 pruebas internas de tono, 17 mejoraron y 15 conservaron el PCM. Escuche `extended-mano.wav` o `extended-mix.wav` con RMS igualado, primero sin ajuste y luego con él tras 0,5 s. Escucha pendiente.

**简体中文**　比较 `--phrase-v4 --nasal-body` 添加 `--ma-release` 前后的效果。此选项需要 v4 已包含的 `--ma-contrast`。当 /m/ 末尾 44 ms 音量急升时，仅调整 /a/ 开始前 38 至 6 ms 的片段。表中为相距 5 ms 的最大电平绝对变化（15 ms Hann 窗，步长 1 ms）。32 个内部移调样例中 17 个变化减小，15 个 PCM 完全一致。`extended-mano.wav` 为主声部片段，`extended-mix.wav` 为二重唱。先播放未调整版，静音 0.5 秒后播放调整版，RMS 已匹配。尚未进行听感评估。

## そら · --s-attack-balance

[検証例 · Example · Ejemplo · 示例](../../../../../../examples/sdk/offline-singing/check_s_attack_balance.py)

```powershell
py -3 examples/sdk/offline-singing/check_s_attack_balance.py sora
```

| /s/ → /o/ · max change per 5 ms (dB) | extended lead | compact lead |
|---|---:|---:|
| lead | 9.649 → 7.141 | 9.189 → 7.026 |
| lower | 8.055 → 6.176 | 8.323 → 6.282 |
| mix | 6.715 → 4.499 | 5.054 → 2.943 |
| [unison preview](unison-recovery.md) | 6.736 → 4.511 | 5.024 → 2.941 |

**日本語**　`--phrase-v4 --nasal-body --ma-release` に `--s-attack-balance` を追加して比較します。必要な `--s-onset-level` は v4 に含まれます。/s/ 後の母音の最初の10 msと30〜40 msの音量を比べ、最初の1 msと30 ms以降を残して最大5 dB抑えます。40 ms以下の母音やピッチカーブ付きの音は対象外です。表は15 msのHann窓を1 ms刻みで測った値です。`extended-lead.wav` と `extended-mix.wav` は「いそら」の抜粋、`extended-preview.wav` は二重唱全体です。RMSを合わせ、従来版、0.5秒の無音、補正版の順です。聴感と歌詞の明瞭度は未評価です。

**English**　Add `--s-attack-balance` to `--phrase-v4 --nasal-body --ma-release`. The required `--s-onset-level` is included in v4. Compare the first 10 ms after /s/ to 30–40 ms into the vowel. Attenuation up to 5 dB preserves the first millisecond and everything from 30 ms onward. Gates up to 40 ms and bent notes are excluded. Measurements use a 15 ms Hann window every millisecond. Play the excerpts `extended-lead.wav` and `extended-mix.wav` or the full `extended-preview.wav`, RMS matched, original then adjusted with a 0.5 s gap. Listening and intelligibility pending.

**Español**　Añada `--s-attack-balance` a `--phrase-v4 --nasal-body --ma-release`. El requisito `--s-onset-level` está incluido en v4. Se comparan los primeros 10 ms de la vocal tras /s/ con el tramo de 30 a 40 ms. La atenuación máxima de 5 dB conserva el primer milisegundo y la señal desde los 30 ms. Se excluyen vocales de hasta 40 ms y notas con curva. Medición con ventana Hann de 15 ms cada milisegundo. Escuche los fragmentos `extended-lead.wav` y `extended-mix.wav` o la mezcla completa `extended-preview.wav`. Primero suena el original y tras 0,5 s la versión ajustada con RMS igualado. Escucha e inteligibilidad pendientes.

**简体中文**　在 `--phrase-v4 --nasal-body --ma-release` 后添加 `--s-attack-balance`。v4 已包含所需的 `--s-onset-level`。比较 /s/ 后元音的前 10 ms 与 30–40 ms，最多衰减 5 dB，保留首毫秒和 30 ms 起的波形。跳过不超过 40 ms 的元音和有音高曲线的音符。采用 15 ms Hann 窗，步长 1 ms。`extended-lead.wav` 和 `extended-mix.wav` 为片段，`extended-preview.wav` 为完整二重唱。先原版后调整版，间隔 0.5 秒，RMS 已匹配。听感及歌词清晰度尚未验证。

## そら · ±30 cents · --bent-s-attack

[A/B](../../../../../../examples/sdk/offline-singing/check_bent_s_attack.py) · A `--s-attack-balance` · B adds `--bent-s-attack`

```powershell
py -3 examples/sdk/offline-singing/check_bent_s_attack.py bent-sora
py -3 examples/sdk/offline-singing/check_bent_s_attack.py scoop-sora --scoop
```

| Maximum 5 ms level change (dB) | extended lead A → B | compact lead A → B |
|---|---:|---:|
| /s/ → /o/ · +30 cents | 10.257 → 8.159 | 9.919 → 7.975 |
| duet · +30 / −30 cents | 6.809 → 5.245 | 4.883 → 3.533 |
| --scoop · −30 → 0 cents | 10.320 → 8.701 | 10.023 → 8.601 |
| --scoop · duet · ∓30 → 0 cents | 8.389 → 7.245 | 7.098 → 6.407 |

- 日本語　母音の先頭で 0 セントから始まる緩やかな線形カーブに、最初の 40 ms を参照して 1～30 ms の減衰を適用します。`extended-mix.wav` は音量をそろえた二声の抜粋で、前半が A、後半が B です。自然さは未評価です。
- English · For gentle linear bends starting at zero cents on the vowel, use the first 40 ms to attenuate only 1–30 ms. Hear the level-matched duet excerpt in `extended-mix.wav`, A then B. Naturalness remains unrated.
- Español · Para curvas lineales suaves desde cero cents al inicio de la vocal, se analizan 40 ms y se atenúa solo entre 1 y 30 ms. El dúo en `extended-mix.wav` presenta A y luego B al mismo nivel. Falta evaluar la naturalidad.
- 简体中文 · 对从元音起点的零音分开始的平缓线性滑音，分析前 40 毫秒，仅衰减第 1 至 30 毫秒。`extended-mix.wav` 是音量匹配的二声部片段，先 A 后 B。自然度尚未评估。

- 日本語　`--scoop` では主旋律を 30 セント低く、下声を 30 セント高く歌い始め、約 83 ms で指定音に戻します。開始偏差の絶対値が 30～60 セントの間で音量補正を弱め、60 以上では適用しません。補正後の各声部で 20・40・65 ms 時点の PCM から指定音付近の周期を推定したところ、カーブとの差は最大 0.902 セントでした。
- English · `--scoop` starts the lead 30 cents low and the lower part 30 high. Both reach the note in about 83 ms. Gain correction fades for absolute starting offsets of 30–60 cents and stops at 60. Local PCM period estimates near the written pitch at 20, 40 and 65 ms differed from the curve by at most 0.902 cents after processing.
- Español · Con `--scoop`, la voz principal empieza 30 cents por debajo y la inferior 30 por encima. Ambas llegan a la nota en unos 83 ms. La corrección de nivel disminuye entre 30 y 60 cents de desviación inicial absoluta y se anula a partir de 60. Tras el ajuste, el error máximo estimado por periodicidad local del PCM cerca de la nota a los 20, 40 y 65 ms fue de 0,902 cents.
- 简体中文 · `--scoop` 让主声部低 30 音分、低声部高 30 音分起唱，约 83 毫秒后回到目标音。起始偏差的绝对值从 30 增至 60 音分时逐渐减弱音量修正，达到 60 时停止修正。处理后在第 20、40、65 毫秒从 PCM 估算目标音附近的周期，与曲线的最大偏差为 0.902 音分。

## なみのね · --clarify-e

[A/B](../../../../../../examples/sdk/offline-singing/check_vowel_contrast.py) · A `--bent-s-attack` · B adds `--clarify-e`

```powershell
py -3 examples/sdk/offline-singing/check_vowel_contrast.py contrast
```

| /e/ · nearest /a i o/ · A → B | extended | compact |
|---|---:|---:|
| melody | 8.616 → 9.607 | 8.472 → 15.518 |
| lower voice | 10.510 → 10.973 | 7.710 → 12.883 |

60 ms Hann · 150 / 650 / 1150 / 1650 / 2500 / 3500 Hz · 48 kHz PCM

- 日本語　「ね」の /e/ の中ほどで、シンガーの第2フォルマントとその 44.5% の周波数付近を補います。各母音の中央で5帯域の相対電力を dB で表し、同じ声部の /a i o/ までの最小ユークリッド距離を示しました。聞き取りやすさは未評価です。`extended-lead.wav` は音量をそろえた主旋律の A、B の順です。
- English · Support the middle of /e/ near the singer's F2 and 0.445 × F2. The table gives the nearest Euclidean distance to /a i o/ in the same stem using five relative band powers in dB at vowel midpoints. Intelligibility remains untested. Hear the level-matched lead in `extended-lead.wav`, A then B.
- Español · Se refuerza la zona central de /e/ cerca de F2 y de 0,445 × F2 de cada voz. La tabla muestra la distancia euclídea mínima a /a i o/ en la misma pista según la potencia relativa en dB de cinco bandas en el centro de cada vocal. Falta evaluar la inteligibilidad. En `extended-lead.wav` se oye A y luego B al mismo nivel.
- 简体中文 · 在 /e/ 中段增强歌手第二共振峰及其频率的 44.5% 附近的成分。表中按每个元音中心的五个频带相对功率（dB），计算同一声部中与 /a i o/ 的最小欧氏距离。尚未评估可懂度。`extended-lead.wav` 是音量匹配的主旋律，先 A 后 B。

## 波へ、青い空 · /i e/ · --clarify-e

[A/B](../../../../../../examples/sdk/offline-singing/check_front_vowels.py) · `extended-lead.wav` A = fixed, B = tuned · `extended-full.wav` A = off, B = tuned

```powershell
py -3 examples/sdk/offline-singing/check_front_vowels.py front-vowels
```

| /i e/ · 5-band distance | off | fixed | tuned |
|---|---:|---:|---:|
| extended · melody | 8.171 | 7.319 | 13.966 |
| compact · melody | 8.179 | 13.129 | 16.012 |
| extended · lower | 18.304 | 17.188 | 19.952 |
| compact · lower | 15.881 | 16.549 | 21.759 |

- 日本語　「波へ」の助詞「へ」は発音「え」、IPA /e/ として交換します。音程カーブのない短い /e/ では第2・第3倍音に合わせて補正帯域を動かします。直後が /i/ の場合は従来の補正を保ち、長さが 280～320 ms の間でも従来の補正に戻します。先読みは最低 320 ms です。表は隣接する /i/ と /e/ の5帯域の距離で、聞き取りやすさは未評価です。
- English · The particle へ retains its spelling with pronunciation え and IPA /e/. On short /e/ without a pitch curve, tune the lower band toward H2 or H3. Keep the fixed setting before /i/ and fade back to it over durations of 280–320 ms. Minimum lookahead is 320 ms. The table measures adjacent /i e/ spectral distance across five bands. Intelligibility remains untested.
- Español · La partícula へ conserva su escritura, la pronunciación え y el AFI /e/. Para una /e/ breve sin curva de tono, la banda inferior se acerca al segundo o tercer armónico. Se mantiene el ajuste fijo antes de /i/ y se vuelve a él gradualmente entre 280 y 320 ms de duración. Se requieren al menos 320 ms de anticipación. La distancia entre /i e/ en cinco bandas no mide la inteligibilidad.
- 简体中文 · 助词「へ」保留原文，读音为「え」，IPA 为 /e/。对于没有音高曲线的短 /e/，较低频带向第二或第三谐波靠拢。后接 /i/ 时沿用固定设置，时长从 280 增至 320 毫秒时逐渐恢复固定设置。最少前瞻 320 毫秒。表中是相邻 /i e/ 的五频带距离，可懂度尚未评估。

## no me iré、あのそら · /e i/ · --ei-level

[A/B](../../../../../../examples/sdk/offline-singing/check_me_ire.py) · A `--phrase-v4 --nasal-body --ma-release --s-attack-balance --bent-s-attack --clarify-e` · B adds `--ei-level`

```powershell
py -3 examples/sdk/offline-singing/check_me_ire.py me-ire
```

| /e/ → /i/ · dip (dB) | extended lead A → B | compact lead A → B |
|---|---:|---:|
| melody | 7.802 → 4.654 | 7.274 → 4.968 |
| duet | 3.598 → 3.210 | 3.607 → 3.308 |

15 ms Hann · reference −75 ms · minimum −20…+40 ms · step 1 ms · `extended-lead.wav` / `extended-full.wav` · RMS-matched A → B

- 日本語　「me」から「iré」へ上がるとき、/e/ の末尾で音量が落ちた場合に最大 5 dB 補います。/i/ の第3倍音が第2フォルマントに近いときは補正を弱めます。`--phrase-v4` に含まれる `--curved-oi-level` の再開情報を使います。下声の PCM は同一です。自然さは未評価です。
- English · For rising “me iré”, support a measured drop at the end of /e/ by up to 5 dB. Reduce support near the third harmonic’s alignment with F2 of /i/. Requires the `--curved-oi-level` checkpoint included in `--phrase-v4`. Lower stem PCM stayed identical. Naturalness remains unrated.
- Español · En el ascenso de «me iré», se compensa hasta 5 dB la caída medida al final de /e/. La compensación disminuye cuando el tercer armónico se acerca al segundo formante de /i/. Requiere el estado de `--curved-oi-level` incluido en `--phrase-v4`. El PCM de la voz inferior quedó idéntico. Falta evaluar la naturalidad.
- 简体中文 · “me iré” 上行时，若 /e/ 末尾音量下降，最多补偿 5 dB。第三谐波靠近 /i/ 的第二共振峰时减弱补偿。需要 `--phrase-v4` 中的 `--curved-oi-level` 续算状态。低声部 PCM 完全相同。自然度尚未评估。

## iré · そら · --tap-arrival

[A/B](../../../../../../examples/sdk/offline-singing/check_tap_arrival.py) · A `--phrase-v4 --nasal-body --ma-release --s-attack-balance --bent-s-attack --clarify-e --ei-level` · B adds `--tap-arrival`

```powershell
py -3 examples/sdk/offline-singing/check_tap_arrival.py tap-ire
```

| /ɾ e/ · peak above body (dB) | extended lead A → B | compact lead A → B |
|---|---:|---:|
| melody | 1.744 → 1.035 | 2.540 → 1.332 |
| lower voice | 0.910 → 0.602 | 0.178 → 0.178 |
| duet | 2.107 → 1.615 | 1.480 → 0.714 |

15 ms Hann · peak −5…+15 ms · step 1 ms · reference +55 ms · `extended-lead.wav` / `extended-full.wav` · RMS-matched A → B

- 日本語　/ɾ/ の直後に母音が強く出る場合、母音開始の 10 ms 前から 36 ms 後まで最大 2.5 dB 抑えます。「そら」の /ɾ a/ は同じ波形を維持しました。`--tap-smooth` が必要です。先読みが 74 ms 増え、再開形式に `+tap-arrival/1` が付きます。自然さは未評価です。
- English · For a strong vowel entry after /ɾ/, attenuate by up to 2.5 dB from 10 ms before to 36 ms after vowel onset. The /ɾ a/ in そら stayed identical. Requires `--tap-smooth`, adds 74 ms of lookahead and appends `+tap-arrival/1` to the checkpoint format. Naturalness remains unrated.
- Español · Si la vocal entra con fuerza tras /ɾ/, se atenúa hasta 2,5 dB desde 10 ms antes hasta 36 ms después del inicio de la vocal. El audio de /ɾ a/ en そら quedó idéntico. Requiere `--tap-smooth`, añade 74 ms de anticipación y agrega `+tap-arrival/1` al formato de reanudación. Falta evaluar la naturalidad.
- 简体中文 · /ɾ/ 后的元音起音过强时，从元音开始前 10 毫秒到开始后 36 毫秒最多衰减 2.5 dB。「そら」中的 /ɾ a/ 波形保持不变。需要 `--tap-smooth`，额外前瞻 74 毫秒，续算格式增加 `+tap-arrival/1`。自然度尚未评估。

## iré · /i ɾ/ · --tap-approach + --tap-arrival

[A/B](../../../../../../examples/sdk/offline-singing/check_tap_span.py) · A `--phrase-v4 --nasal-body --ma-release --s-attack-balance --bent-s-attack --clarify-e --ei-level --tap-arrival` · B adds `--tap-approach`

```powershell
py -3 examples/sdk/offline-singing/check_tap_span.py tap-span
```

| /i ɾ/ · rise (dB) | extended lead A → B | compact lead A → B |
|---|---:|---:|
| melody | 5.695 → 3.303 | 6.405 → 4.008 |
| duet | 3.115 → 1.781 | 2.972 → 1.540 |

15 ms Hann · reference 24 ms before /ɾ/ · peak from 12 ms before /ɾ/ to 19 ms before /e/ · step 1 ms · `extended-lead.wav` / `extended-full.wav` · RMS-matched A → B

- 日本語　短い /ɾ/ の手前で声が急に強くなるとき、舌が触れる直前まで音量を抑えます。母音側の補正は /ɾ/ の長さが 28～34 ms の間で徐々に強まります。音素時刻を編集すると主旋律を全合成し、音高だけなら差分合成します。どちらも下声を再利用します。自然さは未評価です。
- English · When level rises into a brief tap, keep attenuation through the open cycles before contact. Vowel arrival correction fades in over tap lengths of 28–34 ms. Moving the phone boundary renders the whole lead. A pitch-only edit renders a suffix. Both reuse the lower stem. Naturalness remains unrated.
- Español · Si la intensidad sube antes de la vibrante simple, se mantiene la atenuación hasta cerca del contacto. La corrección de la vocal aumenta gradualmente para duraciones de /ɾ/ de 28 a 34 ms. Mover el límite del fonema regenera la voz principal completa. Cambiar solo el tono regenera el tramo final. Ambas operaciones reutilizan la voz inferior. Falta evaluar la naturalidad.
- 简体中文 · 短闪音前音量骤升时，将衰减保持到舌尖接触前。/ɾ/ 时长从 28 增至 34 毫秒时，逐渐增强后续元音起音的修正。移动音素边界会重新合成整个主声部，只改音高则从中途续算。两者都复用低声部。自然度尚未评估。

## ja

新しい出力先を指定します。B は A の設定に、下降する /n/ の低い共鳴を基本周波数に近づける処理を加えます。出発音が MIDI 67 を超え74未満のときに作用し、両端では徐々に弱まります。スコアの発音や音程指定は維持します。従来の指定は引き続き使用できます。

`extended-ne.wav` は「ね」の前後、`extended-mix.wav` は日西混在の3行です。RMSを合わせた A、0.5秒の無音、B の順です。表は /n/ の前後12 msを含む区間で、2 ms刻みの8 ms RMSの最大値と最小値の差です。両設定で主声の声門パルス位相と下声のPCMが一致しました。聴感、歌詞の聞き取りやすさ、実時間処理は未評価です。

## en

Use a fresh directory. B adds a shift of the lowest descending /n/ resonance toward the fundamental to A, fading at the edges of the open MIDI range 67–74 for the departure pitch. Existing controls, pronunciation and authored pitch remain available.

Play `extended-ne.wav` for the excerpt or `extended-mix.wav` for the three Japanese/Spanish lines. RMS-matched A and B have a 0.5 s gap. The table measures the range of 8 ms RMS levels every 2 ms across /n/ and 12 ms on each side. Lead glottal phase and lower PCM stayed identical in both assignments. Listening, intelligibility and real-time operation remain untested.

## es

Use una carpeta nueva. B añade a A un ajuste de la resonancia más baja de /n/ descendente hacia la frecuencia fundamental. Se atenúa en los extremos del intervalo abierto MIDI 67–74 de la nota de partida. Se conservan los controles anteriores, la pronunciación y el tono escrito.

Escuche `extended-ne.wav` para el fragmento o `extended-mix.wav` para las tres frases en japonés y español. A y B tienen RMS igualado y 0,5 s de silencio entre ambas. La tabla mide el rango de RMS de 8 ms cada 2 ms en /n/ y 12 ms a cada lado. La fase glotal principal y el PCM inferior permanecieron idénticos en ambas asignaciones. Faltan escucha, inteligibilidad y tiempo real.

## zh

使用新目录。B 在 A 的基础上使下行 /n/ 的最低共振峰靠近基频。起始音高在 MIDI 67 与 74 之间时生效，在两端逐渐减弱。保留原有选项、发音和音高标记。

`extended-ne.wav` 为片段，`extended-mix.wav` 为日语和西班牙语混合的三行歌词。A 和 B 已匹配 RMS，中间静音 0.5 秒。表中为 /n/ 及前后各 12 ms 的电平极差，采用 8 ms RMS 窗，步长 2 ms。两种配置下主声部声门脉冲相位和低声部 PCM 均保持一致。听感、歌词清晰度和实时处理尚未验证。
