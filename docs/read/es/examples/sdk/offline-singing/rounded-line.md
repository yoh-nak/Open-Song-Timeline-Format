# OSTF 6.0.0 · offline-singing/0.2 · --line compact-wide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rounded-line.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rounded-line.md) [![Español](../../../../../images/nav/lang-es.svg)](rounded-line.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rounded-line.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rounded-line.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Host](../../../../../../examples/sdk/offline-singing/mixed_entries.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_rounded_line.py) · [IPA](compact-wide.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_rounded_line.py demo
python examples/sdk/offline-singing/mixed_entries.py demo/line.ostf demo/wide --line compact-wide
~~~

~~~text
line.ostf · 48 kHz · 120 → 60 BPM · 375 ms/note
frame               108000       126000       144000       162000
                    sí           雨           y            ah
compact             i            i            i            a
compact-wide        i            y            i            ɑ
line.wav · RMS matched
0.50 s · 雨 compact           2.50 s · 雨 compact-wide

brief.ostf · MIDI 76 · 75 / 25 / 87.5 ms · compact-wide
brief.wav · RMS matched
0.30 s · 雨 control           1.40 s · 雨 briefcore

25 ms · distance to sustained vowel · H1…H8 · smaller = closer
MIDI      /i/             /y/             /u/
74        0.397 → 0.212   0.364 → 0.193   0.322 → 0.147
76        0.482 → 0.029   0.459 → 0.029   0.206 → 0.016
79        0.423 → 0.031   0.438 → 0.035   0.048 → 0.034
~~~

<a id="ja"></a>
## 日本語

line.wav で「雨」の響きと歌い直しの違いを聴き比べます。compact-wide は compact の5母音と同じ共鳴設定を使い、/y/ などを近似せずに歌います。コーラスは extended のままです。brief.wav は同じ音源で短い高音の補正だけを比較します。

--short-close-support と --vowel-core を併用すると、12〜50 msの狭母音で基音の補強が早く立ち上がります。540〜640 Hzで徐々に効果を強めます。エンジンIDに briefcore が加わり、以前のキャッシュは無効です。表では合成器で中央母音を入れ替え、同じ音高で伸ばした母音との距離を測りました。中央の約16.7 msで第1〜8倍音の振幅を正規化して比較しています。声調、聞き取りやすさ、自然さは未評価です。

<a id="en"></a>
## English

Compare the colour and re-entry of 雨 in line.wav. Compact-wide retains the five compact resonance settings and sings /y/ directly. The chorus stays extended. In brief.wav only the short high-note correction changes.

Together --short-close-support and --vowel-core bring in fundamental support earlier for close vowels lasting 12–50 ms, gradually increasing the effect from 540 to 640 Hz. The briefcore engine ID suffix invalidates older renders. The table uses renderer probes with different middle vowels. It measures Euclidean distance from a sustained reference at the same pitch using normalized amplitudes of harmonics 1–8 over the central 16.7 ms. Tone, intelligibility and naturalness are untested.

<a id="es"></a>
## Español

Compara el timbre y el nuevo ataque de 雨 en line.wav. Compact-wide mantiene las resonancias de las cinco vocales de compact y canta /y/ directamente. El coro sigue con extended. En brief.wav solo cambia la corrección del agudo breve.

Al combinar --short-close-support y --vowel-core, el refuerzo de la fundamental se adelanta en vocales cerradas de 12–50 ms. El efecto aumenta entre 540 y 640 Hz. El sufijo briefcore invalida la caché anterior. La tabla sustituye la vocal central en el sintetizador y mide la distancia euclídea a una vocal sostenida del mismo tono con amplitudes normalizadas de los armónicos 1–8 en los 16,7 ms centrales. No se han evaluado el tono léxico, la inteligibilidad ni la naturalidad.

<a id="zh"></a>
## 简体中文

在 line.wav 中比较“雨”的音色和重新起音。compact-wide 沿用 compact 五个元音的共鸣设置，直接合成 /y/。和声仍用 extended。brief.wav 只比较短高音修正前后的差异。

同时启用 --short-close-support 和 --vowel-core 时，12 至 50 毫秒的闭元音会更早获得基频增强，效果在 540 至 640 Hz 之间逐渐增强。引擎标识符增加 briefcore 后缀，旧缓存失效。表中在合成器内替换中间元音，取中央约 16.7 毫秒的第 1 至 8 次谐波归一化振幅，计算与同音高长元音的欧氏距离。尚未评估声调、可懂度或自然度。

### /i/ ↔ /y/ · [check_front_join.py](../../../../../../examples/sdk/offline-singing/check_front_join.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_front_join.py front-demo
~~~

~~~text
high.ostf · MIDI 76 · compact-wide · 48 kHz
frame      108000        111600       112800          117000
           | sí · /i/    | 雨 · /y/   | y · /i/        |
              75 ms         25 ms         87.5 ms
high.wav · RMS matched
0.30 s · 雨 briefcore             1.40 s · 雨 briefcore + briefjoin
8 ms RMS · −12…+12 ms · 2 ms step · max − min (dB)
i → y     4.797 → 0.353
y → i     5.129 → 0.805
20 ms Hann · 5 cent grid · MIDI 76
ms from 雨 center     −24      0     +24
offset (cents)          0      0       0
~~~

日本語 · 同じ高さで「sí・雨・y」と歌うとき、短い「雨」の前後で声が途切れそうになるか聴き比べます。--close-join を上記の2設定と併用すると、MIDI 73以上で隣接する同音高の /i/ と /y/ が基音の補強を引き継ぎます。短い方が12〜28 msの範囲で徐々に強めます。音程カーブ、明示した歌い直し、休符、/u/ はこの追加処理の対象外です。brief.wav はこの処理を外した比較です。聴感は未評価です。

English · Listen for dips on either side of 雨. Adding --close-join to the two controls above lets contiguous /i/ and /y/ share fundamental support at the same MIDI pitch from 73 up. The shorter gate sets the ramp from 12 to 28 ms. Pitch curves, marked reattacks, rests and /u/ are excluded from this addition. The earlier brief.wav comparison isolates support depth with this handoff disabled. Audibility is untested.

Español · Escucha si baja el nivel a ambos lados de 雨. Al añadir --close-join a las dos opciones anteriores, /i/ e /y/ contiguas con la misma altura MIDI a partir de 73 comparten el refuerzo de la fundamental. La vocal más corta determina la transición entre 12 y 28 ms. Se excluyen curvas de tono, reataques marcados, pausas y /u/. En brief.wav se desactiva esta transferencia. Falta la evaluación auditiva.

简体中文 · 请比较“雨”前后的音量是否下陷。在上述两项设置上启用 --close-join 后，MIDI 73 及以上同音高且相邻的 /i/ 与 /y/ 共享基频增强。较短元音的时长从 12 增至 28 毫秒时逐渐加强衔接。音高曲线、标记的重新起音、休止和 /u/ 不参与此项处理。brief.wav 的比较关闭了此项衔接。尚未试听评估。

### /i/ ↔ /y/ · 1–3 semitones · [check_front_step.py](../../../../../../examples/sdk/offline-singing/check_front_step.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_front_step.py step-demo
~~~

~~~text
step.ostf · compact-wide · 48 kHz
frame       108000          111600        112800          117000
            | sí · 78       | 雨 · 76      | y · 78         |
                75 ms          25 ms          87.5 ms
step.wav · RMS matched
0.30 s · 雨 control                  1.40 s · 雨 frontslide
8 ms RMS · −12…+12 ms · 2 ms step · max − min (dB)
i → y       6.931 → 0.560
y → i       5.924 → 0.963
20 ms Hann · 5 cent grid
ms from 雨 center          −36       0       +36
offset (cents)              0       0         0

24 triplets/profile · middle MIDI 76, 79 · 25, 50 ms · ±1, ±2, ±3
mean edge range (dB) · 48 edges/profile
extended       5.10 → 1.73
compact-wide   4.90 → 1.39
~~~

日本語 · 短い「雨」に向かって下がり、すぐ上がる例です。上記の設定に --syllable-slide を加えると、両音がMIDI 73以上で1〜3半音動く場合、短い方の3分の1以内で最大10 msの移行を補います。50〜62.5 msで基音の引き継ぎを通常の処理に戻します。表の下段は合成器で3音を切り出した測定です。試聴による自然さは未評価です。

English · Listen to the fall into 雨 and the immediate rise. With --syllable-slide added to the controls above, steps of 1–3 semitones at MIDI 73 or higher on both sides get a short approach of up to 10 ms, bounded by one third of the shorter gate. Support returns to the regular handoff over 50–62.5 ms. The lower table measures isolated triplet probes. Perceptual naturalness is untested.

Español · Escucha el descenso hacia 雨 y la subida inmediata. Al añadir --syllable-slide a las opciones anteriores, los pasos de 1 a 3 semitonos con ambas notas en MIDI 73 o superior reciben una transición de hasta 10 ms, limitada a un tercio de la nota más corta. El refuerzo vuelve al tratamiento habitual entre 50 y 62,5 ms. La última tabla mide grupos aislados de tres notas. Falta evaluar la naturalidad de oído.

简体中文 · 请听滑向“雨”时的下行和紧接着的上行。上述设置加上 --syllable-slide 后，若两音均为 MIDI 73 及以上且相差 1 至 3 个半音，则补充最长 10 毫秒的过渡，不超过较短元音时长的三分之一。较短元音时长从 50 增至 62.5 毫秒时，基频衔接恢复常规处理。下表来自单独的三音测量。尚未试听评估自然度。

### /i/ ↔ /u/ · [check_back_join.py](../../../../../../examples/sdk/offline-singing/check_back_join.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_back_join.py back-demo
~~~

~~~text
back.ostf · compact-wide · MIDI 81 · 48 kHz
frame       108000          111600         112800          117000
            | sí · /i/      | ou · /u/     | y · /i/        |
                 75 ms           25 ms         87.5 ms
back.wav · RMS matched
0.30 s · ou control                  1.40 s · ou backjoin
8 ms RMS · −12…+12 ms · 2 ms step · max − min (dB)
i → u       2.942 → 2.942
u → i       9.843 → 3.681

MIDI 73…83 · mean of 22 edge ranges per row (dB)
profile         ou       control     backjoin     ↓    =    ↑
extended        25 ms      5.156       3.000     14    8    0
extended        50 ms      4.174       2.252     14    8    0
compact-wide    25 ms      5.307       2.539     15    7    0
compact-wide    50 ms      4.370       1.817     15    7    0
~~~

日本語 · 「ou」の直後の「y」に戻るときの音量を聴き比べます。--short-close-support、--vowel-core、--close-join の併用時に backjoin が有効になります。MIDI 73以上で同じ高さの /i/ と /u/ が続くとき、基音と /u/ の第2フォルマントの位置関係に応じて、移行の向きごとに補強の強さを変えます。旧キャッシュは無効です。表は3音を切り出した測定です。音量の変動は残っており、聞き取りやすさは未評価です。

English · Listen to the return from “ou” to “y”. Combining --short-close-support, --vowel-core and --close-join enables backjoin. For adjacent /i/ and /u/ at the same MIDI pitch from 73 up, the renderer adjusts support separately in each direction according to the fundamental and the second formant of /u/. Earlier renders are invalidated. The table measures isolated triplets. Some level variation remains. Intelligibility is untested.

Español · Escucha la vuelta de «ou» a «y». La combinación de --short-close-support, --vowel-core y --close-join activa backjoin. Entre /i/ y /u/ contiguas a la misma altura MIDI desde 73, el refuerzo depende del sentido, la frecuencia fundamental y el segundo formante de /u/. Se invalida la caché anterior. La tabla mide grupos aislados de tres notas. Quedan variaciones de nivel. Falta evaluar la inteligibilidad.

简体中文 · 请听从“ou”回到“y”时的音量。同时使用 --short-close-support、--vowel-core 和 --close-join 可启用 backjoin。MIDI 73 及以上同音高的 /i/ 和 /u/ 相邻时，合成器根据基频与 /u/ 第二共振峰的位置关系，分别调整两个方向的增强强度。旧缓存失效。表中是单独测量的三音片段。音量仍有起伏，尚未评估歌词可懂度。

### /i/ ↘ /u/ ↗ /i/ · [check_back_step.py](../../../../../../examples/sdk/offline-singing/check_back_step.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_back_step.py back-step-demo
~~~

~~~text
step.ostf · compact-wide · 48 kHz
frame        108000         111600       112800         117000
              | sí 78        | ou 76      | y 78          |
pitch probe       −5 cents       0 cents       0 cents
step.wav · RMS matched · ou at 0.30 s (control), 1.40 s (backslide)
8 ms RMS range · ±12 ms around each boundary · 2 ms hop
i → u         5.550 → 1.105 dB
u → i         7.822 → 2.634 dB

/u/ MIDI 76, 79, 81 × 25, 50 ms × ±1, ±2, ±3 semitones
mean of 72 boundary ranges per profile (dB)
extended       5.510 → 2.660
compact-wide   5.004 → 2.072
~~~

日本語 · 「ou」に下がって「y」に戻る短い動きを聴き比べます。上の設定に --syllable-slide を加えると、両音が MIDI 73 以上で1〜3半音離れた /i/ と /u/ に最長10 msの移行を補います。入りは /u/ の音高に合わせ、戻りは /i/ の共鳴に移します。旧キャッシュは無効になります。切り出した各3音で両境界の変動幅の合計が減りました。個々の境界には増加例もあります。自然さは未評価です。

English · Listen for the dip to “ou” and the return to “y”. Adding --syllable-slide to the settings above extends the approach by up to 10 ms for /i/ and /u/ one to three semitones apart, both at MIDI 73 or higher. Entry uses the pitch of /u/, exit follows the resonance of /i/. Old caches expire. The sum of both ranges fell for every isolated triplet, though individual ranges can rise. Naturalness awaits listening tests.

Español · Escucha la bajada a «ou» y la vuelta a «y». Al añadir --syllable-slide a los ajustes anteriores, se refuerza la transición hasta 10 ms entre /i/ y /u/ separadas por uno a tres semitonos desde MIDI 73 en ambas notas. La entrada toma la altura de /u/ y la salida sigue la resonancia de /i/. Caduca la caché anterior. La suma de ambos rangos bajó en cada grupo aislado, aunque un rango individual puede aumentar. Falta evaluar la naturalidad al oído.

简体中文 · 请比较降到“ou”再回到“y”的效果。在上述设置中加入 --syllable-slide 后，当 /i/ 和 /u/ 均在 MIDI 73 及以上且相差一至三个半音时，补充最长 10 毫秒的过渡。进入时按 /u/ 的音高调整，返回时跟随 /i/ 的共振。旧缓存失效。单独测量的每组三音中，两处音量波动范围之和都减小了，单处仍可能增大。自然度尚待听评。

### sí ↘ ou · [check_back_arrival.py](../../../../../../examples/sdk/offline-singing/check_back_arrival.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_back_arrival.py arrival-demo
~~~

~~~text
compact-wide.ostf → compact-wide.wav    80 ↘ 78 ↗ 80
extended.ostf     → extended.wav        78 ↘ 76 ↗ 78
48 kHz · RMS matched · lead
0.0000    1.8875   2.0875        2.5875    4.4750   4.6750 s
| control   | ou     |  silence   | arrival   | ou     |
8 ms RMS range · ±12 ms · 2 ms hop · dB
                 WAV i→u        mean i→u       mean u→i     n
compact-wide    3.908→1.282    2.867→1.380    2.032→1.393   8
extended        2.011→1.033    3.311→1.222    1.984→1.945   4
~~~

日本語 · 前の歌詞から聴いて「ou」に下がる瞬間を比べます。両設定で短母音の補正を明示しました。通常の extended では無効です。1〜2半音下がり、基音が /u/ の補強帯域の上限に近づくときに補強を残します。旧キャッシュは無効です。48組のうち音声が変わった12組で平均を取りました。「y」に戻る側では最大0.034 dB増えた例もあります。聴感は未評価です。

English · Listen from the preceding lyrics through the descent to “ou”. Both runs explicitly enable short-vowel support, off by default for extended. A one- or two-semitone descent retains support near the /u/ ceiling. Old caches expire. Means cover the 12 changed cases out of 48. The return to “y” can worsen by up to 0.034 dB in this sample. Listening evaluation is pending.

Español · Escucha desde las sílabas anteriores hasta la bajada a «ou». Ambas pruebas activan el refuerzo de vocales breves, desactivado por defecto en extended. Al bajar uno o dos semitonos se mantiene el refuerzo cerca del límite de /u/. Caduca la caché anterior. Las medias incluyen los 12 casos que cambiaron de 48. Al volver a «y» el rango aumentó hasta 0,034 dB. Falta evaluar el resultado al oído.

简体中文 · 从前面的歌词开始听，比较降到“ou”的瞬间。两次测试均显式启用短元音增强，extended 默认关闭。下行一至两个半音且基频接近 /u/ 的增强上限时保留部分增强。旧缓存失效。均值取自 48 组中音频有变化的 12 组。回到“y”时，波动范围最多增加了 0.034 dB。尚待听评。

### sí ↘ ou ↘ y · [check_back_exit.py](../../../../../../examples/sdk/offline-singing/check_back_exit.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_back_exit.py exit-demo
~~~

~~~text
48 kHz · RMS matched · lead · /u/ → /i/ at 1.9375 s and 4.5250 s
compact-wide.ostf → compact-wide.wav     79 ↘ 78 ↘ 76
extended.ostf     → extended.wav         78 ↘ 77 ↘ 75
                 WAV (dB)       mean (dB)      distance to /u/  to /i/ after
compact-wide    3.327→2.086    2.450→1.606    0.0224→0.0155      0.4222
extended        3.681→1.518    2.804→1.729    0.0243→0.0207      0.4748
/u/ MIDI ±1 around each example × 25, 50 ms × exit ±2 semitones
8 ms RMS range · ±12 ms · 2 ms hop · 19 ↓  3 =  2 ↑ (max +0.035 dB)
~~~

日本語 · 1半音下がった「ou」から、さらに2半音下がる「y」を比べます。上と同じ短母音設定で、基音の補強を次の母音や音程の移行に合わせます。古いキャッシュは無効です。母音中央の第1〜8倍音の振幅を正規化し、次の母音に移らず同じ高さで伸ばす対照音とのユークリッド距離を測りました。24組とも /u/ に近く、個々の音で距離が増えた例もあります。歌詞の聞き取りは未評価です。

English · Compare the semitone descent to “ou” followed by a whole tone down to “y”. With the same short-vowel options, support follows the next tract or pitch change. Old caches expire. Distances compare normalized amplitudes of harmonics 1–8 at the vowel midpoint with same-pitch controls held without the outgoing transition. All 24 cases were closer to /u/ in Euclidean distance, though some moved farther from the /u/ control. Intelligibility is untested.

Español · Compara la bajada de un semitono a «ou» y otro tono a «y». Con las mismas opciones, el refuerzo sigue el cambio de vocal o de altura. Caduca la caché anterior. Se midió la distancia euclídea entre las amplitudes normalizadas de los armónicos 1–8 en el centro y las vocales sostenidas a igual altura sin transición de salida. Los 24 casos quedaron más cerca de /u/, aunque algunos se alejaron de esa referencia. Falta evaluar la inteligibilidad.

简体中文 · 比较降半音到“ou”后再降全音到“y”的效果。沿用上面的短元音设置，让增强随元音或音高的过渡而变化。旧缓存失效。取元音中点第 1 至 8 次谐波的归一化振幅，计算与同音高、没有后续过渡的持续元音之间的欧氏距离。24 组都更接近 /u/，部分样本与 /u/ 的距离有所增加。尚未听评歌词可懂度。
