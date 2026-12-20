# Offline singing 0.2 · 風の歌 / Chanson du vent · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/wind-song.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/wind-song.md) [![Español](../../../../../images/nav/lang-es.svg)](wind-song.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/wind-song.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/wind-song.md)

[Español](#es)


[日西混在のブラインド試聴 / Blind phrase comparison / Comparación a ciegas / 混合语言盲听](blind-phrase.md)

[「と」の破裂音 / Burst in と / Explosión de と /「と」的爆破音](t-burst.md)

[「う」から「ひゅ」へ / Connected friction / Fricción enlazada / 连读摩擦音](linked-palatal.md)

[「ひゅう」の長母音 / Sustained vowels / Vocales sostenidas / 长元音](wind-sustain.md)

[母音の出だし / Vowel onset / Ataque vocálico / 元音起音](settle-entry.md)

[休符と息継ぎ / Breath recovery / Recuperación del aliento / 休止与换气](wind-breath.md)

[語末の気流 / Final airflow / Aire final / 词尾气流](stop-air.md)

[「musique」の語尾 / Final stop / Oclusiva final / 词尾塞音](stop-ending.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host and score](../../../../../../examples/sdk/offline-singing/wind_song.py) · [Test](../../../../../../examples/sdk/offline-singing/check_wind_song.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wind_song.py wind-demo
```

```text
wind.ostf · 48 kHz · 120 → 100 → 80 BPM
ja    ひゅ う ひゅ う と    か ぜ が う た う よ
      çɯ  ɯ  çɯ  ɯ to    ka ze ɡa ɯ ta ɯ jo
fr    Oh, tu es ma mu sique
      o   ty ɛ  ma my zik
      146400                 229200  232800  233280
      | Oh …              i  |   k   | tail  |
```

| Lead | ɯ → u | y → u | ɛ → e | tu · dB | mu · dB |
|---|---:|---:|---:|---:|---:|
| before · extended | 0 | 0 | 0 | +6.55 | +14.88 |
| after · compact | 6 | 2 | 1 | −18.83 | −17.62 |
| wide · compact-wide | 0 | 0 | 0 | +8.14 | +15.37 |

| /m/ · Δ dB · A → B | es → ma · 166200 | ma → mu · 184200 |
|---|---:|---:|
| extended | −11.22 → +0.88 | −7.18 → +1.14 |
| compact | −9.75 → +0.38 | −7.95 → +1.14 |
| compact-wide | −11.66 → +0.98 | −7.95 → +1.14 |

| max · semitones / 10 ms · A → B | es → ma · A4 → C5 | ma → mu · C5 → A4 |
|---|---:|---:|
| extended | 1.67 → 0.73 | 1.77 → 0.59 |
| compact | 1.71 → 0.73 | 1.80 → 0.59 |
| compact-wide | 1.66 → 0.73 | 1.80 → 0.59 |

| /z/ · A → B | かぜ · semitones / 10 ms | musique · semitones / 10 ms | かぜ · 4–12 kHz (%) | musique · 4–12 kHz (%) |
|---|---:|---:|---:|---:|
| extended-z-ab.wav | 2.67 → 0.98 | 3.51 → 1.51 | 26.4 → 23.3 | 11.9 → 9.5 |
| compact-z-ab.wav | 2.60 → 1.19 | 3.60 → 1.42 | 24.3 → 22.0 | 12.7 → 10.4 |
| compact-wide-z-ab.wav | 2.60 → 1.19 | 3.62 → 1.42 | 24.3 → 22.0 | 12.0 → 9.6 |
| lower-z-ab.wav | 1.88 → 1.00 | 6.10 → 1.44 | 17.8 → 18.5 | 12.2 → 16.4 |

| ぜ · Δ dB · A → B | 4 ms | 5 ms | 8 ms | 10 ms | 12 ms |
|---|---:|---:|---:|---:|---:|
| extended-release-ab.wav | 3.36 → 2.56 | 3.96 → 3.01 | 5.32 → 4.11 | 6.21 → 4.98 | 6.93 → 5.77 |
| compact-release-ab.wav | 3.67 → 2.75 | 4.32 → 3.28 | 5.52 → 4.28 | 6.43 → 5.03 | 6.91 → 5.63 |
| compact-wide-release-ab.wav | 3.67 → 2.75 | 4.32 → 3.28 | 5.52 → 4.28 | 6.43 → 5.03 | 6.91 → 5.63 |
| lower-release-ab.wav | 2.31 → 2.21 | 3.90 → 3.79 | 3.34 → 3.28 | 4.21 → 4.10 | 4.35 → 4.28 |

| が · A → B | ɡ · 93120 + 15–40 ms · dBFS | Δ at 95184 · dB |
|---|---:|---:|
| extended-velar-ab.wav | −32.86 → −28.26 | 12.49 → 8.38 |
| compact-velar-ab.wav | −32.09 → −27.49 | 11.98 → 7.95 |
| compact-wide-velar-ab.wav | −32.09 → −27.49 | 11.98 → 7.95 |
| lower | −24.90 → −24.90 | 4.39 → 4.39 |

<a id="ja"></a>
## 日本語

「が」の比較音源は velar-ab.wav で終わる3ファイルです。主旋律全体の RMS を揃え、旧版、0.5 秒の無音、新版の順です。--velar-g の新版 velar-g2 は 350 Hz を超える音で、閉鎖が 10 ms より長いときに有声成分を最大 1.75 倍にします。旧キャッシュは再生成してください。表は閉鎖開始後 15～40 ms の RMS と、破裂前後各 4 ms の RMS の差です。下声と後続の母音は旧版と一致しました。

「ぜ」の強弱は release-ab.wav で終わる4ファイルで比較できます。全長の RMS を揃え、旧版、0.5 秒の無音、新版の順です。--z-blend の新版 zblend2 は母音直前の最大 32 ms を検査し、最初と最後の 8 ms で 6.5 dB を超えて強まり、中間の音量が直線的な上昇より低いときだけ最大 ±2 dB 補正します。旧キャッシュは再生成してください。表は隣り合う区間の RMS 上昇の最大値です。測定位置を 1 ms ずつ動かしました。この曲で変わったのは「ぜ」の子音の最後の 30 ms の範囲だけです。

「かぜ」の /z/ は 60 ms、「musique」の /z/ は 75 ms です。両声部で --z-slide を有効にしました。表の比較音源では各声部の全長の RMS を揃え、旧版、0.5 秒の無音、新版の順に収録しています。音程が滑らかにつながるか、摩擦音が母音に埋もれないかを聴き比べます。/z/ の表は開始前 20 ms から開始後 90 ms までの 10 ms ごとの最大音程差と、開始後 20～40 ms の 4～12 kHz の電力比です。周期推定にだけ 31 サンプルの移動平均を2回使いました。高域の比率は子音の明瞭さを保証しません。

音程だけを比べるには extended-slide-ab.wav、compact-slide-ab.wav、compact-wide-slide-ab.wav を使います。両方とも鼻音の音量を補い、後半だけ --nasal-slide で 75 ms の /m/ の間に音程を移します。全体の RMS を揃え、間に 0.5 秒の無音を入れました。/m/ の音程の表は /m/ 開始の 20 ms 前から 90 ms 後まで、波形の周期から 10 ms ごとに推定した音程の隣り合う値の最大差です。共鳴が変わる区間では推定に偏りが生じます。

extended-nasal-ab.wav、compact-nasal-ab.wav、compact-wide-nasal-ab.wav はそれぞれ同じ歌手の主旋律です。全長の RMS を揃え、従来版、0.5 秒の無音、改善版の順に収録しました。この曲の高い主旋律だけに --nasal-closure、--nasal-support、--nasal-balance、--nasal-slide を適用しました。表は /m/ の開始直後 10 ms の RMS から直前 10 ms の RMS を dB で引いた値です。2回目は少し強くなります。

「ひゅうひゅうと かぜがうたうよ。ああ、きみはぼくの音楽」。duet-ab.wav は主旋律を extended から compact に替えた二声の比較です。inventory-ab.wav は同じ声質の compact、compact-wide の順で主旋律だけを聴けます。各組は全長の実効値をそろえました。元の発音で二声を聴くには wide/mix.wav を使います。

wind.ostf の歌詞と発音は共通です。lead.json で主旋律に限り第2候補を許可し、変更した音素、言語、ノート、開始・終了フレームを substitutions.json に残します。許可がない compact は9件を診断して停止します。表の dB は母音開始30–80 msで約1860 Hzと930 Hzの各±350 Hzに入る第1～8倍音のパワー比です。フランス語の y と代替の u は響きが異なります。

両声部各31音素の時刻、切り替え時の下声の再利用、語末 k からの再開、主旋律の編集後の差分ミックスを確認しました。各設定9点の推定音程誤差は0.17 Hz未満です。手入力の IPA による実験で、聴感、自動読み、多言語一般、リアルタイム動作は未検証です。

<a id="en"></a>
## English

The three files ending in velar-ab.wav play RMS-matched whole leads, old then new with a 0.5 s gap. Rebuild old caches. With --velar-g, velar-g2 lifts the voiced component by up to 1.75× above 350 Hz for closures longer than 10 ms. The table measures RMS 15–40 ms into closure and the RMS jump across the burst using adjacent 4 ms windows. The lower part and following vowel matched the previous render.

The four files ending in release-ab.wav compare whole-part RMS matched takes with 0.5 s of silence between old and new. Rebuild old caches. With --z-blend, zblend2 checks up to 32 ms before the vowel. It applies at most ±2 dB when the first and last 8 ms differ by a rise over 6.5 dB and the midpoint trails a linear dB ramp. The table shows peak adjacent RMS increases at 1 ms hops. Only samples within the last 30 ms of Japanese /z/ changed in this score.

The /z/ lasts 60 ms in かぜ and 75 ms in musique. Both parts use --z-slide. Each comparison matches whole-part RMS and plays A, a 0.5 s gap, then B. Listen for pitch continuity and audible friction. The /z/ table gives peak adjacent pitch change every 10 ms from −20 to +90 ms around onset, and the 4–12 kHz power share at +20 to +40 ms. Two 31-sample moving averages apply only to period estimation. Band share cannot establish intelligibility.

In extended-slide-ab.wav, compact-slide-ab.wav and compact-wide-slide-ab.wav both takes use nasal support. Only B adds --nasal-slide across the 75 ms /m/. Whole-lead RMS is matched with a 0.5 s gap. The /m/ pitch table gives the largest adjacent change in period-based pitch estimates every 10 ms from −20 to +90 ms around /m/ onset. Changing resonances can bias the estimate.

In each of extended-nasal-ab.wav, compact-nasal-ab.wav and compact-wide-nasal-ab.wav, listen to the same singer before and after a 0.5 s gap, matched for whole-lead RMS. B enables --nasal-closure, --nasal-support, --nasal-balance and --nasal-slide on this high melody alone. The table subtracts RMS in dB just before each /m/ onset from that just after it (10 ms windows). The second onset now rises slightly.

“The wind whistles and sings. Oh, you are my music.” duet-ab.wav switches the lead from extended to compact. inventory-ab.wav isolates the lead using compact then compact-wide with shared timbre. Each pair is RMS matched over the full performance. wide/mix.wav keeps the original phones in both voices.

wind.ostf preserves the common lyrics and pronunciation. lead.json permits second choices only on the lead. substitutions.json records changed phones, language, note and frame bounds. Without approval compact reports nine unsupported events and stops. The dB columns compare harmonic power near 1860 versus 930 Hz (±350 Hz, harmonics 1–8, 30–80 ms into the vowel). The substitute u changes the sound of French y.

Checks covered 31 phone intervals per voice, unchanged backing reuse, resuming at final k and an incremental mix after a lead edit. Estimated pitch error stayed below 0.17 Hz at nine probes per configuration. IPA was authored by hand. Listening, automatic pronunciation, general language coverage and real time remain untested.

<a id="es"></a>
## Español

Los tres archivos terminados en velar-ab.wav comparan la melodía anterior y la nueva con RMS global igualado y 0,5 s de silencio. Regenere la caché. Con --velar-g, velar-g2 amplifica hasta 1,75 veces la parte sonora por encima de 350 Hz en cierres de más de 10 ms. La tabla indica el RMS entre 15 y 40 ms desde el inicio del cierre y el salto entre ventanas de 4 ms a ambos lados de la explosión. La voz grave y la vocal siguiente se conservaron.

Los cuatro archivos terminados en release-ab.wav comparan la versión anterior y la nueva con RMS global igualado y 0,5 s de silencio. Regenere la caché. Con --z-blend, zblend2 analiza hasta 32 ms antes de la vocal. Corrige como máximo ±2 dB si el nivel sube más de 6,5 dB entre los primeros y últimos 8 ms y el centro queda por debajo de una rampa lineal en dB. La tabla indica la subida máxima entre ventanas RMS contiguas desplazadas cada 1 ms. Solo cambiaron muestras dentro de los últimos 30 ms de la /z/ japonesa.

La /z/ dura 60 ms en かぜ y 75 ms en musique. Ambas voces usan --z-slide. Cada comparación iguala el RMS de toda la voz y reproduce A, una pausa de 0,5 s y B. Escuche la continuidad tonal y la fricción. La tabla de /z/ muestra el máximo salto entre estimaciones cada 10 ms de −20 a +90 ms respecto al inicio y la proporción de potencia entre 4 y 12 kHz de +20 a +40 ms. Dos medias móviles de 31 muestras se aplican solo al estimar el período. La proporción no garantiza la inteligibilidad.

En extended-slide-ab.wav, compact-slide-ab.wav y compact-wide-slide-ab.wav ambas tomas refuerzan la nasal. Solo B añade --nasal-slide durante los 75 ms de /m/. Se igualó el RMS total con una pausa de 0,5 s. La tabla de tono de /m/ muestra el mayor salto entre estimaciones de tono por período cada 10 ms, de −20 a +90 ms respecto al inicio de /m/. Los cambios de resonancia pueden sesgar la medida.

Cada archivo extended-nasal-ab.wav, compact-nasal-ab.wav y compact-wide-nasal-ab.wav compara la misma voz con RMS igualado en toda la melodía y una pausa de 0,5 s. B activa --nasal-closure, --nasal-support, --nasal-balance y --nasal-slide solo en la melodía aguda. La tabla resta el RMS en dB de los 10 ms previos al inicio de /m/ del de los 10 ms posteriores. La segunda entrada ahora sube ligeramente.

«El viento silba y canta. Tú eres mi música». duet-ab.wav cambia la voz principal de extended a compact. inventory-ab.wav aísla esa voz con compact y compact-wide, de igual timbre. Se igualó el RMS de cada par sobre la interpretación completa. wide/mix.wav conserva la pronunciación original.

wind.ostf contiene la letra y la pronunciación comunes. lead.json permite alternativas solo en la melodía. substitutions.json registra los cambios con idioma, nota y límites en muestras. Sin permiso, compact informa de nueve eventos incompatibles y se detiene. Las columnas en dB comparan la potencia cerca de 1860 y 930 Hz (±350 Hz, armónicos 1–8, de 30 a 80 ms desde el inicio de la vocal). Sustituir y por u cambia el sonido.

Se verificaron 31 intervalos por voz, la reutilización de la segunda voz, la reanudación en la k final y la mezcla parcial tras editar la melodía. El error de tono estimado fue inferior a 0,17 Hz en nueve puntos por configuración. La transcripción IPA es manual. Faltan pruebas de escucha, pronunciación automática, cobertura lingüística general y tiempo real.

<a id="zh"></a>
## 简体中文

三个以 velar-ab.wav 结尾的文件按整段主旋律 RMS 匹配，先播放旧版，静音 0.5 秒后播放新版。请重新生成旧缓存。启用 --velar-g 时，若音高超过 350 Hz 且闭塞超过 10 毫秒，velar-g2 将有声分量最多增强至 1.75 倍。表中为闭塞开始后 15 至 40 毫秒的 RMS，以及爆破前后各 4 毫秒的 RMS 差值。低声部和后续元音与旧版一致。

四个以 release-ab.wav 结尾的文件按全段 RMS 匹配，先播放旧版，静音 0.5 秒后播放新版。请重新生成旧缓存。启用 --z-blend 时，zblend2 检查元音前最多 32 毫秒。仅在首尾各 8 毫秒之间上升超过 6.5 dB，且中点低于线性分贝斜坡时，才进行最多 ±2 dB 的调整。表中为每次移动 1 毫秒测得的相邻窗口最大 RMS 增幅。此曲只有日语 /z/ 最后 30 毫秒内的采样发生了变化。

「かぜ」和「musique」中的 /z/ 分别长 60 和 75 毫秒。两个声部均启用 --z-slide。各组按整个声部的 RMS 匹配，依次播放旧版、0.5 秒静音和新版。请听辨音高是否连贯、摩擦声是否清晰。/z/ 表列出起点前 20 毫秒到起点后 90 毫秒之间每隔 10 毫秒的最大相邻音高差，以及起点后 20 至 40 毫秒内 4～12 kHz 功率占比。仅估算周期时使用两次 31 个采样点的移动平均。高频占比无法证明发音清晰。

extended-slide-ab.wav、compact-slide-ab.wav 和 compact-wide-slide-ab.wav 两段均增强鼻音，仅后段启用 --nasal-slide，在 75 毫秒的 /m/ 内过渡音高。整段 RMS 已匹配，中间静音 0.5 秒。/m/ 音高表为 /m/ 开始前 20 毫秒至开始后 90 毫秒之间，每 10 毫秒根据波形周期估算音高所得的最大相邻差值。共鸣变化可能影响估算。

extended-nasal-ab.wav、compact-nasal-ab.wav 和 compact-wide-nasal-ab.wav 各自对比同一歌手的主旋律，按整段 RMS 匹配，中间静音 0.5 秒。B 仅在这首歌的高声部启用 --nasal-closure、--nasal-support、--nasal-balance 和 --nasal-slide。表中用 /m/ 起点后 10 毫秒的 RMS 分贝值减去前 10 毫秒的值。第二处现在略有上升。

「风呼呼地唱着。啊，你是我的音乐。」duet-ab.wav 将主旋律从 extended 切换为 compact。inventory-ab.wav 仅播放主旋律，依次为音色相同的 compact 和 compact-wide。每组按全长匹配均方根电平。wide/mix.wav 保留两个声部的原始发音。

wind.ostf 保留共用歌词及发音。lead.json 仅允许主旋律使用第二选择。substitutions.json 记录变更的音素、语言、音符和起止帧。未经允许，compact 报告九个不支持的事件并停止。表中 dB 比较元音开始后 30–80 毫秒内 1860 和 930 Hz 附近的功率（各 ±350 Hz，第 1–8 次谐波）。用 u 替代法语 y 会改变声音。

已核对每个声部的 31 个音素区间、低声部复用、从末尾 k 恢复合成及编辑主旋律后的局部混音。每种配置测量九处，估计音高误差低于 0.17 Hz。IPA 为手工输入。尚未试听或验证自动注音、通用多语言能力及实时运行。

### ma ↘ mu · [check_wind_fall.py](../../../../../../examples/sdk/offline-singing/check_wind_fall.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wind_fall.py wind-fall-demo
~~~

~~~text
wind-fall.ostf + lead.json · 18 notes · 120 → 100 → 80 BPM
frame          169800               184200         187800
extended       | a · MIDI 78         | m            | y · MIDI 76
compact        | a · MIDI 78         | m            | u · MIDI 76
               ← 300 ms             →← 75 ms       →
extended.wav / compact.wav · 48 kHz · 211680 frames per lead · RMS matched
/m/ at 3.388 s (control) and 8.298 s (longclosure)
8 ms RMS · 2 ms hop · dB
             WAV max step     WAV range     mean max step    mean range
extended     2.447→1.570      9.422→6.183   2.476→1.552      10.077→7.102
compact      2.343→1.264      6.532→4.702   2.376→1.290       7.095→5.629
max step     −35…+12 ms around /m/ onset
range        onset−12 ms to release+12 ms
mean         /m/ lead-in 15, 30, 50, 75, 110, 160 ms
~~~

日本語 · 「ma」から「mu」へ下がる箇所を聴き比べます。--nasal-closure、--nasal-balance、--nasal-curve、--nasal-register を併用すると、A4より高い /a/ から先行する /m/ に下がるとき、長い母音の終わりも音量をデシベルで滑らかに移します。旧キャッシュは無効です。平均は直前の状態から再開した区間の測定です。Compact の /u/ は /y/ の近似音です。聴感は未評価です。

English · Listen to the descent from “ma” to “mu”. Combining --nasal-closure, --nasal-balance, --nasal-curve and --nasal-register eases the level in dB from a longer /a/ above A4 into an anticipated descending /m/. Old caches expire. Means use excerpts resumed from the preceding checkpoint. Compact substitutes /u/ for /y/. Listening evaluation is pending.

Español · Escucha el descenso de «ma» a «mu». Al combinar --nasal-closure, --nasal-balance, --nasal-curve y --nasal-register se suaviza el nivel en dB desde una /a/ larga por encima de La4 hasta una /m/ anticipada descendente. Caduca la caché anterior. Las medias usan fragmentos reanudados desde el punto de control anterior. Compact sustituye /y/ por /u/. Falta la evaluación auditiva.

简体中文 · 请比较从“ma”降到“mu”的效果。同时使用 --nasal-closure、--nasal-balance、--nasal-curve 和 --nasal-register 时，高于 A4 的长元音 /a/ 降到提前进入的 /m/ 时，音量按分贝平滑过渡。旧缓存失效。均值来自上一检查点恢复的片段。Compact 用 /u/ 近似 /y/。尚未听评。

### ma → mu · [check_rounded_level.py](../../../../../../examples/sdk/offline-singing/check_rounded_level.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_rounded_level.py rounded-demo
~~~

~~~text
rounded.ostf + lead.json · 48 kHz · MIDI 78 → 76
frame             169800        184200        187800       193200
                   | a           | m           | y or u     | z
30 ms RMS probes       175200                      189240
4.410 s control → 0.500 s silence → 4.410 s --rounded-level
mu vowel onset · 3.463 s / 8.373 s · matched full-lead RMS
                    ma minus mu (dB)    min /y/–/u/ distance   max drift
extended.wav        8.770 → 5.140       0.909                   0.0073
compact-wide.wav    4.588 → 2.156       0.825                   0.0110
compact.wav         5.765 → 2.502       /u/ only                —
MIDI 69, 72, 74, 76, 78, 80 · normalized harmonics 1–8 · Euclidean distance
~~~

日本語 · 「musique」の最初の母音を聴き比べます。任意の --rounded-level は --glottal が必要です。高音の /y/ と /u/ が弱いとき、フレーズの強弱を付ける前に最大4 dB補います。50 ms以下の母音と両端16 msは補正しません。設定を切り替えるとキャッシュは無効です。表は補正後の母音間の最小距離と、同じ母音の補正前後の最大変化（切り上げ）です。Compact は /u/ で代用します。音響的な違いを測定し、聞き取りは未評価です。

English · Listen to the first vowel in “musique”. Optional --rounded-level requires --glottal. It lifts weak high /y/ and /u/ by up to 4 dB before phrase dynamics, leaving gates up to 50 ms and both 16 ms edges untouched. Switching the option invalidates cached renders. The table shows minimum separation after processing and maximum within-vowel change rounded up. Compact substitutes /u/. The acoustic comparison does not establish intelligibility.

Español · Escucha la primera vocal de «musique». La opción --rounded-level requiere --glottal. Refuerza hasta 4 dB las vocales agudas débiles /y/ y /u/ antes de aplicar la dinámica de frase. Conserva las vocales de hasta 50 ms y los 16 ms de cada extremo. Cambiar la opción invalida la caché. La tabla muestra la separación mínima posterior y el cambio máximo por vocal redondeado hacia arriba. Compact sustituye /y/ por /u/. Falta evaluar la inteligibilidad.

简体中文 · 请比较“musique”的第一个元音。可选参数 --rounded-level 需要 --glottal。它在应用乐句强弱之前为偏弱的高音 /y/ 和 /u/ 最多增加 4 dB，时长不超过 50 毫秒的元音及两端各 16 毫秒保持不变。切换参数会使旧缓存失效。表中列出处理后两元音的最小距离和同一元音处理前后的最大变化（向上取整）。Compact 用 /u/ 代替 /y/。尚未听评可懂度。

### mu ↘ sique · [check_wide_z.py](../../../../../../examples/sdk/offline-singing/check_wide_z.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_wide_z.py wide-z-demo
~~~

~~~text
wide-z.ostf + lead.json · 48 kHz · 120 → 100 → 80 BPM
frame              187800        193200        195000        196800
                    | y or u      | z                          | i
oscillator MIDI      76             76     ↘     69      ↘       62
/z/ at 3.575 s (control) and 8.485 s (--wide-z-slide) · RMS matched
8 ms RMS range · 2 ms hop · dB                   4–12 kHz power share
                    onset ±12 ms   whole ±12 ms  20–40 ms into /z/
extended.wav        8.315→2.026    8.741→8.891   10.72%→ 9.96%
compact-wide.wav    8.218→3.129    8.511→8.815   10.74%→10.01%
compact.wav         7.809→1.910    8.517→8.573   10.78%→ 9.80%
~~~

日本語 · 「musique」の /z/ で音程が下がる箇所を聴き比べます。任意の --wide-z-slide には --glottal、--z-slide、--z-blend が必要です。カーブのない隣接音で13〜18半音下がるとき、対象の /z/ が36 ms以上なら直前の音高から最大90 msかけて下がります。75 msの例では音符の頭で目標音に着きます。旧キャッシュは無効です。3設定の18組すべてで入りの急な変化が減りました。聴感は未評価です。

English · Listen to the descent on /z/ in “musique”. Optional --wide-z-slide requires --glottal, --z-slide and --z-blend. For adjacent uncurved notes descending 13–18 semitones, eligible /z/ segments lasting at least 36 ms start at the preceding pitch and descend over at most 90 ms. The 75 ms example lands at note onset. Old caches expire. The largest onset step fell in all 18 trials across three profiles. Listening evaluation is pending.

Español · Escucha el descenso en la /z/ de «musique». La opción --wide-z-slide requiere --glottal, --z-slide y --z-blend. Entre notas contiguas sin curvas que bajan de 13 a 18 semitonos, si la /z/ admite el enlace y dura al menos 36 ms, el descenso parte de la altura anterior y dura hasta 90 ms. El ejemplo de 75 ms llega a la altura prevista al inicio de la nota. Caduca la caché anterior. El salto máximo de nivel al inicio bajó en los 18 casos. Falta la evaluación auditiva.

简体中文 · 请比较“musique”中 /z/ 的下行。可选参数 --wide-z-slide 需要 --glottal、--z-slide 和 --z-blend。相邻音符无音高曲线且下行 13 至 18 个半音时，符合条件且时长至少为 36 毫秒的 /z/ 从前一个音高开始下滑，滑音最长为 90 毫秒。75 毫秒示例在音符起点到达目标音高。旧缓存失效。三种设置的 18 组测试中，起始处的最大音量跳变都减小了。尚未听评。

~~~text
descent.ostf + descent-lead.json → descent.wav · Extended · 80 ↘ 62
/z/     3.575 s                  8.485 s
        glide only               glide + level support
        11.91 dB                 9.38 dB
mean range (dB) · 13–18 semitones · /z/ ±12 ms · local excerpts
                    no glide     glide only    glide + level support
Extended            9.19         10.21          8.61
Compact-wide        8.74          9.75          8.38
Compact             8.94          9.87          8.18
~~~

日本語 · 同じコマンドで出力する descent.wav は音量をそろえた比較です。後半では /z/ の最初の6 msを保ち、音程に応じて声帯音と摩擦音を一緒に最大1.38倍にします。直前の14半音の例では、この補正を加えても区間全体の振れ幅は変わりません。聴感は未評価です。

English · The same command writes the RMS-matched descent.wav. In the second take, after the first 6 ms of /z/, pitch-dependent gain raises voicing and friction together by up to 1.38×. This leaves the full range unchanged in the 14-semitone example above. Listening evaluation is pending.

Español · El mismo comando genera descent.wav con niveles RMS igualados. En la segunda toma, tras los primeros 6 ms de /z/, la ganancia según la altura aumenta la voz y la fricción juntas hasta 1,38 veces. En el ejemplo anterior de 14 semitonos el rango total no cambia con este ajuste. Falta la evaluación auditiva.

简体中文 · 同一命令生成均方根电平匹配的 descent.wav。后半段保留 /z/ 的前 6 毫秒，随后按音高将声带音和摩擦声一起放大，最高为 1.38 倍。上方 14 个半音的示例中，此补偿未改变整个区间的波动范围。尚未听评。

~~~text
short-z.ostf + lead.json → short-z.wav · Extended · MIDI 76 ↘ 62
48 kHz · 60 ticks at 80 BPM · /z/ [194550, 196800) · RMS matched
                         previous ramp       full descent
/z/ in WAV               3.603125 s          8.513125 s
onset ±12 ms             6.65 dB             3.40 dB
whole ±12 ms             7.98 dB             7.22 dB

14 semitones · 3 profiles × MIDI 55 / 62 / 67 × 36 / 40 / 48 / 55 / 60 / 75 / 100 ms
maximum oscillator step < 0.013 semitone/sample
~~~

日本語 · 同じコマンドで、短い /z/ の入りで音程が飛んでいた旧処理と修正後を聴き比べられます。入りと区間全体の音量幅が縮まりました。63条件の音程は声帯音源の位相から計測しました。聴感は未評価です。

English · The same command compares the previous abrupt pitch change at short /z/ onset with the continuous descent. The onset and full level ranges both narrowed. Pitch in all 63 tests comes from oscillator phase. Listening is pending.

Español · El mismo comando compara el salto anterior al inicio de la /z/ breve con el descenso continuo. Disminuyeron tanto el rango de nivel inicial como el total. En los 63 casos se midió la altura a partir de la fase del oscilador. Falta la evaluación auditiva.

简体中文 · 同一命令可对比短 /z/ 起始时原有的音高跳变和修正后的连续下滑。起始处和整个区间的电平波动均减小。63 组测试均由振荡器相位测量音高。尚未听评。

~~~text
short-z.ostf + lead.json → short-level.wav · Extended · 46.875 ms /z/
                               full descent       + onset gain
/z/ in WAV                     3.603125 s          8.513125 s
onset ±12 ms                   4.40 dB             3.40 dB
whole ±12 ms                   9.02 dB             7.22 dB
4–12 kHz share · first 20 ms   5.27%               5.43%
~~~

日本語 · short-level.wav では両方とも同じ音程で下がります。後半では --wide-z-slide が直前の母音の末尾と /z/ の最初の20 msを最大2 dB補います。直前の基本周波数が540〜875 Hzの範囲で働き、子音が50〜70 msになるにつれて補正を弱めます。比較用の音量合わせ前は、境界の32 ms前から20 ms後までを除きPCMが一致します。自然さは未評価です。

English · Both takes in short-level.wav use the same glide. In the second take --wide-z-slide adds up to 2 dB across the vowel tail and first 20 ms of /z/ for departing fundamentals between 540 and 875 Hz. Support tapers as duration increases from 50 to 70 ms. Before RMS matching, PCM is identical outside −32 to +20 ms around onset. Naturalness remains unassessed.

Español · Ambas tomas de short-level.wav tienen el mismo descenso. En la segunda, --wide-z-slide añade hasta 2 dB al final de la vocal y durante los primeros 20 ms de /z/ para frecuencias fundamentales de partida entre 540 y 875 Hz. La ganancia disminuye al aumentar la duración de 50 a 70 ms. Antes de igualar los niveles RMS, el PCM coincide fuera del intervalo de −32 a +20 ms respecto al inicio. Falta valorar la naturalidad.

简体中文 · short-level.wav 的两段使用相同的滑音。后半段中，当前一音的基频在 540 至 875 Hz 之间时，--wide-z-slide 将元音末尾和 /z/ 的前 20 毫秒最多提升 2 dB。辅音时长从 50 增至 70 毫秒时，增益逐渐减弱。匹配均方根电平前，起点前 32 毫秒至后 20 毫秒以外的 PCM 完全一致。自然度尚未听评。

### /z/ · [check_z_balance.py](../../../../../../examples/sdk/offline-singing/check_z_balance.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_z_balance.py z-register-demo
~~~

~~~text
register.ostf + lead.json → RMS-matched WAV · 48 kHz
                       control               --z-balance
かぜ                    1.340 s               6.250 s
musique                3.603125 s            8.513125 s
4–12 kHz share (%) · 20 ms Hann window at the center of /z/
WAV                かぜ             musique          48 ms excerpts · target MIDI 54…69
extended.wav       23.32 → 14.87    16.74 → 10.57    5.56–19.60 → 6.23–14.03
compact-wide.wav   21.96 → 13.90    15.42 →  9.77    5.39–22.22 → 6.15–14.61
compact.wav        21.96 → 13.90    19.93 → 12.71    5.40–28.09 → 6.22–19.31
~~~

日本語 · 音域によって /z/ の摩擦音が強くなりすぎるときは、接続例の --fricative-z に --z-balance を加えます。声帯音に対する摩擦音の増減を±2.5 dBに制限し、30 ms以下では補正しません。表の「かぜ」は比較用WAV、「musique」は音量合わせ前のPCMです。14半音下降する48条件で、前後12 msを含む音量幅の変化は最大0.11 dB、隣接母音の高域比率は最大0.73%でした。聴感と発音の明瞭さは未評価です。

English · To moderate changes in /z/ friction across registers, add --z-balance to --fricative-z in the example engine. The friction adjustment relative to voicing is limited to ±2.5 dB and bypassed at 30 ms or less. The table uses matched WAVs for かぜ and original PCM for musique. Across 48 descents of 14 semitones, the level range including 12 ms on either side changed by at most 0.11 dB. Adjacent vowel high-band share reached 0.73% at most. Listening and intelligibility are unassessed.

Español · Para moderar los cambios de fricción de /z/ entre registros, añade --z-balance a --fricative-z en el motor de ejemplo. El ajuste relativo a la voz se limita a ±2,5 dB y se omite si la duración es de 30 ms o menos. La tabla usa los WAV igualados para かぜ y el PCM original para musique. En 48 descensos de 14 semitonos, el rango de nivel con 12 ms a cada lado cambió como máximo 0,11 dB. La proporción de agudos en las vocales contiguas no superó el 0,73 %. Faltan la escucha y la evaluación de la inteligibilidad.

简体中文 · 为减小不同音区的 /z/ 摩擦声差异，可在示例引擎的 --fricative-z 后加上 --z-balance。摩擦声相对声带音的调整限制为 ±2.5 dB，时长不超过 30 毫秒时不调整。表中的「かぜ」取自电平匹配后的 WAV，musique 取自原始 PCM。48 组下行 14 个半音的测试中，含前后各 12 毫秒的电平波动范围变化不超过 0.11 dB，相邻元音的高频占比不超过 0.73%。尚未听评自然度和清晰度。
