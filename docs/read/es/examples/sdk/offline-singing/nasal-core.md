# OSTF 6.0.0 · offline-singing/0.2 · --nasal-core

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/nasal-core.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/nasal-core.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal-core.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/nasal-core.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/nasal-core.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_nasal_core.py) · [A4–A5](../../../../../../examples/sdk/offline-singing/check_nasal_register.py) · [20–200 ms](../../../../../../examples/sdk/offline-singing/check_nasal_bend.py) · [休符 / Rest / Pausa / 休止](../../../../../../examples/sdk/offline-singing/check_nasal_rest_pitch.py) · [跳躍 / Leaps / Saltos / 跳进](../../../../../../examples/sdk/offline-singing/check_nasal_leap.py) · [5–30 ms](../../../../../../examples/sdk/offline-singing/check_brief_nasal_leap.py) · [発声周期 / Cycles / Ciclos / 周期](../../../../../../examples/sdk/offline-singing/check_nasal_cycles.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Release](close-tail.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_nasal_core.py nasal-demo
python examples/sdk/offline-singing/check_nasal_register.py register-demo
python examples/sdk/offline-singing/check_nasal_bend.py bend-demo
python examples/sdk/offline-singing/check_nasal_rest_pitch.py rest-pitch-demo
python examples/sdk/offline-singing/check_nasal_leap.py leap-demo
python examples/sdk/offline-singing/check_brief_nasal_leap.py brief-demo
python examples/sdk/offline-singing/check_nasal_cycles.py brief-demo
~~~

~~~text
mi mano、なみやむ · D5 · 48 kHz mono · RMS matched
A = --phrase-v2 --breath-tail --smooth-cadence --close-support --final-breath --close-tail
B = A + --nasal-core
nasal-demo/{extended,compact-unrounded,compact}.wav   A → 0.5 s → B

register-demo/register.csv   MIDI 69–81 × 3 · 20 ms RMS · Hann H1–H4
register-demo/{75,77}/native-mapped.wav   B /ɯ/ → 0.5 s → B /u/

frame     48960       50400     50880     51360     51840
          |    m      |  ɯ or u                         …
time                 0 ms      10 ms     20 ms     30 ms
F0 ramp A             |-----------------------------|
F0 ramp B             |---------------| 15.6 ms
~~~

| D5 | IPA | F0 0–10 ms (dBFS) | F0 10–20 ms (dBFS) | Δ RMS 0–10 ms (dB) |
|---|---|---:|---:|---:|
| extended | ɯ | −23.77 → −20.02 | −15.62 → −12.16 | +0.10 |
| compact-unrounded | ɯ | −20.60 → −18.64 | −15.60 → −12.67 | +0.38 |
| compact | ɯ → u | −18.54 → −16.31 | −12.03 → −10.70 | +0.78 |

`--nasal-core` · requires `--nasal-m --nasal-blend --close-support` · `stateFormat` + `+nasal-core/1` · `engineId` suffix `-nasalcore3/1`

~~~text
bend-demo/60/extended.wav           −100 cents ↗ D5    A → 0.5 s → B
bend-demo/60/compact-unrounded.wav  +100 cents ↘ D5    A → 0.5 s → B
A, B + --short-close-support · 110 → 200 → 75 BPM
~~~

| ms | Δ F0 ↗ dB | Δ F0 ↘ dB | Δ RMS ↗ dB | Δ RMS ↘ dB |
|---|---:|---:|---:|---:|
| 20 | 0 | 0 | 0 | 0 |
| 40 | 0.955 | 1.221 | 0.153 | 0.198 |
| 60 | 2.758 | 3.977 | 0.499 | 0.605 |
| 100 | 1.831 | 3.613 | 0.318 | 0.367 |
| 200 | 1.740 | 3.638 | 0.320 | 0.355 |

### --nasal-curve · nasalRestPitch · wideNasalSlide · -nasalcurve5-restpitch/1

~~~text
rest-pitch-demo/{rest,swap,long}-{extended,compact}.wav
A → 0.5 s → B · RMS matched · 48 kHz mono
110 → 50 → 200 → 75 BPM · 960 PPQ
rest / swap  2400 frames      m 1440 frames    ɯ / u 4800 frames
long         9600 frames      m 1440 frames    ɯ / u 4800 frames
                              −30 ms           0 ms         +50 ms
A   cents relative to D5       0               ±100   →       0
B                             ±100             ±100   →       0
~~~

~~~text
leap-demo/{1201,1460}-{extended,compact}.wav · RMS matched
A (-nasalcurve2-restpitch/1) → 0.5 s → B (-nasalcurve5-restpitch/1)
1460 cents      −30 ms       −15 ms       0 ms         +50 ms
extended ↗        5840         6570         7300          7400
compact  ↘        7460         6730         6000          5900
                  |---------- m ------------|---- ɯ / u ------  (MIDI × 100)
~~~

| cents | Δ vowel → m (cents) | Δ m → vowel (cents) |
|---:|---:|---:|
| 1201 | 1301.000 → 0.0001 | 100 → 0.0017 |
| 1460 | 1560.003 → 0.0030 | 100 → 0.0021 |

### fullShortNasalSlide · briefNasalLevel

~~~text
brief-demo/{5,10,15}-{extended,compact}.wav · RMS matched
A (-nasalcurve3-restpitch/1) → 0.5 s → B (-nasalcurve5-restpitch/1)
110 → 50 → 250 → 75 BPM · 960 PPQ · 48 kHz · 1460 cents
                                 m            ɯ / u
 5 ms                      103964 |-----| 104204
10 ms                103724 |-----------| 104204
15 ms          103484 |-----------------| 104204
~~~

| /m/ ms | Δ vowel → m (cents) | compact ↘ Δ RMS (dB) |
|---:|---:|---:|
| 5 | 1460.0111 → 0.0111 | 8.741 → 7.370 |
| 10 | 1081.4934 → 0.0119 | 8.722 → 7.464 |
| 15 | 228.1378 → 0.0128 | 8.119 → 7.125 |

### nasalCycleLevel

~~~text
brief-demo/cycle-level.wav · 5 ms /m/ → /u/ · RMS matched
A (-nasalcurve4-restpitch/1) → 0.5 s → B (-nasalcurve5-restpitch/1)
          −10 ms          0        5 ms          15 ms
            |-------------|--- m ---|--------------|
max Δ RMS   A 9.096 dB → B 7.992 dB
~~~

<a id="ja"></a>
## 日本語

休符後と歌い出しの /m/・/n/ には、ノート先頭のピッチカーブの値を使います。休符後の図では A が以前の処理、B が修正後です。50・200ミリ秒の休符と歌手交替を含む「む」6例で、声帯パルスの位相から測った境目の段差が100セントから0.001セント未満になりました。/n/ は合成器単体の歌い出しだけを検証しました。

休符なしの跳躍では、前後のカーブを含む音程差が1オクターブを超えても、先行する鼻音の中で音程をつなぎます。表は30ミリ秒の /m/ の両端で、隣接する声帯パルス位相の増分から求めた音程差です。上行と下行を検証し、1,200セントでは波形が一致しました。/n/ は合成器単体で確認しました。

18ミリ秒未満でも鼻音の中で音程を移し、前の母音からのカーブをつなぎます。5〜15ミリ秒の表で残る音程差は、指定カーブの1サンプル分です。音量欄は下行時の鼻音後半と前半の RMS 差で、音程補正だけの場合と強弱も調整した場合を比べています。5ミリ秒でも、下行時に鼻音内の発声周期数に応じて音量の急増を抑えます。18、24、30ミリ秒は両声部とも前版と波形が一致しました。

周期比較では、鼻音の前後10ミリ秒を含む範囲で、隣接する完全な発声周期の RMS 上昇量の最大値を測ります。直前の母音の開始音高を0〜16セントずらした合成器単体の17例で縮小し、別の移調12例では8例で縮小、4例で波形が一致しました。聴感は未評価です。

「む」の先行する /m/ に続き、同じノートの頭で /ɯ/ または /u/ の基音を早く立ち上げます。母音の開始音高と長さに応じて、A4からD5、60から100ミリ秒にかけて補正を強めます。表は指定音高の成分を10ミリ秒ずつ測った値です。A4と子音の波形、声帯パルスの位相は一致しました。母音から再開しても全体合成と一致します。

短音用の `--short-close-support` 併用時は24〜60ミリ秒で補正を強めます。2番目の表は冒頭10ミリ秒を声帯パルスの位相に沿って測った基音成分と RMS の変化です。ノートの前半で上下からD5に到達します。100ミリ秒の主声部の開始を−100から−50セントへ編集し、下声部を再利用したミックスが全体合成と一致しました。

compact の代替には日本語用の明示マップを使います。最初の20ミリ秒で測った第3倍音と第2倍音の比は、原音と代替音の間で10.55 dBから10.66 dBの差になりました。聴き分けや自然さは未評価です。

基音を早める前後のパワーを時定数約4ミリ秒で追い、増加分を抑えます。13音×3条件で、母音冒頭20ミリ秒の RMS 変化は最大0.66 dBでした。別途ハン窓で測ると、D♯5での原音と代替音の差は H3/H2 で0.44 dB、H4/H2 で−7.89 dBです。

<a id="en"></a>
## English

At a fresh start or after silence, /m/ and /n/ take the first pitch offset of the receiving note. In the rest diagram A is the previous behavior and B the fix. Across six /m/ cases with 50 or 200 ms rests, including a singer swap, the boundary step measured from glottal phase fell from 100 cents to under 0.001 cent. Only isolated renderer starts were tested for /n/.

For connected notes, the nasal follows both curve endpoints even when the interval exceeds an octave. The leap table measures adjacent pitch steps from glottal phase increments at each end of a 30 ms /m/. Both directions were tested. At exactly 1,200 cents the waveform was unchanged. The /n/ leap was tested in the renderer only.

Below 18 ms, the nasal still spans the full pitch interval. The remaining onset step in the 5–15 ms table is one sample of the written curve. The RMS column compares second half minus first half of the descending nasal with pitch correction alone and with level shaping added. Even at 5 ms, the number of glottal cycles controls the strength of the adjustment on descents. Both voices at 18, 24 and 30 ms matched the previous waveform exactly.

The cycle comparison measures the largest RMS rise between adjacent complete glottal periods, including 10 ms on either side. In renderer probes, it fell for all 17 preceding vowel offsets (0–16 cents). Of 12 separate transpositions, eight improved on this metric and four were sample-identical. Listening is pending.

After an anticipated /m/, bring in the fundamental of /ɯ/ or /u/ earlier at the same note’s onset. The effect grows with the starting pitch and duration from A4 to D5 and from 60 to 100 ms. The table projects the scored frequency over 10 ms windows. A4 audio, consonant samples and pulse phase matched. Resuming at the vowel reproduced the full render’s suffix.

With `--short-close-support`, the duration ramp spans 24–60 ms. Table 2 measures the first 10 ms using projection onto glottal phase and RMS. Both bends reach D5 halfway through the note. Editing the 100 ms lead from −100 to −50 cents at onset reused the lower voice and matched a fresh mix byte for byte.

Compact uses an explicit Japanese map. The difference in H3/H2 between native and mapped vowels over the first 20 ms changed from 10.55 to 10.66 dB. Perceived distinction and naturalness remain untested.

Two power followers with a roughly 4 ms time constant limit the added energy. Across 13 notes and three routes, the first 20 ms changed by at most 0.66 dB RMS. A separate Hann-window measurement at D♯5 gave native minus mapped differences of 0.44 dB for H3/H2 and −7.89 dB for H4/H2.

<a id="es"></a>
## Español

Al empezar o después de una pausa, /m/ y /n/ toman la desviación inicial de la nota. En el diagrama de pausas A indica el comportamiento anterior y B la corrección. En seis casos de /m/ con pausas de 50 o 200 ms y cambio de cantante, el salto medido en la fase glótica pasó de 100 a menos de 0,001 cents. Para /n/ solo se verificó el inicio aislado del motor.

En notas enlazadas, la nasal une los extremos de ambas curvas aunque el salto supere una octava. La tabla mide los cambios entre muestras contiguas a partir de la fase glótica en ambos extremos de una /m/ de 30 ms. Se probaron ambas direcciones. A 1200 cents la onda quedó idéntica. Para /n/ se probó el salto solo en el motor.

Por debajo de 18 ms la nasal recorre todo el intervalo. En la tabla de 5–15 ms queda un paso de una muestra de la curva escrita. La columna RMS mide la segunda mitad menos la primera en el descenso, primero con el ajuste de altura y luego también con el de nivel. Incluso a 5 ms, el número de ciclos glóticos controla la intensidad del ajuste al descender. Ambas voces a 18, 24 y 30 ms conservaron la onda anterior.

Se mide la subida RMS máxima entre ciclos glóticos completos consecutivos, incluyendo 10 ms a cada lado. En el motor disminuyó en los 17 casos con un cambio de 0 a 16 cents al inicio de la vocal anterior. De 12 transposiciones, ocho redujeron la subida y cuatro conservaron todas las muestras. Falta la escucha.

Tras la /m/ anticipada, la fundamental de /ɯ/ o /u/ entra antes al comienzo de la misma nota. Según la altura inicial y la duración, la intensidad del ajuste aumenta de la4 a re5 y de 60 a 100 ms. La tabla mide la componente de la frecuencia escrita en ventanas de 10 ms. Coincidieron las muestras de la4, la consonante y la fase de los pulsos. Reanudar desde la vocal reprodujo el tramo final completo.

Con `--short-close-support`, el ajuste crece entre 24 y 60 ms. La segunda tabla mide la componente proyectada sobre la fase glótica y el RMS en los primeros 10 ms. Ambas curvas llegan a re5 a mitad de la nota. Al cambiar el inicio de la voz principal de −100 a −50 cents en la nota de 100 ms, se reutilizó la segunda voz y la mezcla coincidió con la síntesis completa.

Compact usa un mapa explícito para japonés. La diferencia de H3/H2 entre las vocales original y aproximada en los primeros 20 ms pasó de 10,55 a 10,66 dB. Falta evaluar la distinción auditiva y la naturalidad.

Se compara la potencia con y sin adelanto con una constante de unos 4 ms para limitar la energía añadida. En 13 notas y tres rutas, el cambio RMS máximo de los primeros 20 ms fue de 0,66 dB. Con una ventana de Hann en re♯5, la diferencia entre la vocal original y la aproximada fue de 0,44 dB para H3/H2 y −7,89 dB para H4/H2.

<a id="zh"></a>
## 简体中文

在起唱或休止后，/m/ 和 /n/ 使用目标音符的起始音高偏移。休止示意图中 A 为原处理，B 为修正后。六个 /m/ 样例涵盖 50 或 200 毫秒的休止和歌手互换。根据声门脉冲相位测得的音高跳变从 100 音分降至不足 0.001 音分。/n/ 仅在渲染器单独起唱时验证。

连唱时，即使音程超过八度，鼻音也会衔接两条音高曲线的端点。跳进表根据声门相位增量测量 30 毫秒 /m/ 两端相邻采样点的音高差。上行和下行均已验证，恰好 1200 音分时波形未变。/n/ 的跳进仅在渲染器内验证。

不足 18 毫秒时，鼻音仍完成全部音程移动。5–15 毫秒表中剩余的音高差对应指定曲线的一个采样间隔。RMS 列为下行鼻音后半段与前半段的电平差，对比仅调整音高与同时调整音量的结果。即使只有 5 毫秒，下行时也会根据声门振动周期数调整音量。18、24、30 毫秒的两个声部均与前版波形完全一致。

周期比较测量相邻完整声门周期的最大 RMS 增幅，范围包括鼻音前后各 10 毫秒。在渲染器内将前一元音起始音高偏移 0–16 音分后，17 例均有所降低。另测 12 种移调，8 例降低，4 例波形不变。听感尚未评估。

在提前发出的 /m/ 之后，让同一音符起点的 /ɯ/ 或 /u/ 基频成分更早增强。根据元音的起始音高和时长，调整力度从 A4 到 D5、从 60 到 100 毫秒逐渐增强。表中按 10 毫秒窗口测量指定频率的分量。A4 波形、辅音采样和声门脉冲相位保持一致。从元音恢复合成所得的尾段与完整合成一致。

同时使用 `--short-close-support` 时，调整力度在 24–60 毫秒之间逐渐增加。第二张表列出前 10 毫秒按声门脉冲相位投影的基频分量和 RMS 的变化。两条曲线都在音符中点到达 D5。将 100 毫秒主声部的起点从 −100 改为 −50 音分后，复用下声部的混音与完整合成逐字节一致。

compact 使用明确的日语映射。前 20 毫秒内，原元音与替代元音的第三与第二谐波之比的差距从 10.55 dB 变为 10.66 dB。听觉辨识度和自然度尚未评估。

采用约 4 毫秒的时间常数跟踪调整前后的功率，限制新增能量。在 13 个音高和三种声部配置下，元音前 20 毫秒的 RMS 变化最大为 0.66 dB。另用 Hann 窗测量 D♯5，原音减替代音的 H3/H2 差为 0.44 dB，H4/H2 差为 −7.89 dB。
