# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v6

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v6.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v6.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v6.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v6.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v6.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [A/B](../../../../../../examples/sdk/offline-singing/check_phrase_v6.py) · [v5](phrase-v5.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_phrase_v6.py bird
py -3 examples/sdk/offline-singing/check_phrase_v6.py bird --verify
```

| RMS-matched WAV · A → 0.5 s → B | Engine options |
| --- | --- |
| A | `--phrase-v5 --alveolar-t --bilabial-p --velar-k` |
| B | `--phrase-v6` |
| B expanded | A + `--close-phrases --pickup-slide --mi-arrival --ma-arrival --no-arrival --nasal-slope --nasal-crossing-v3 --open-release --open-bridge --stop-closure --voiced-rise` |

| lines.ostf · 48 kHz · 104 → 84 → 72 → 96 → 66 BPM | A | B |
| --- | ---: | ---: |
| /to/ · max RMS [8,16) − [0,8) ms · 2 voices × 2 assignments | 5.516 dB | 4.226 dB |
| /n/ · MIDI 70 → 60 · compact · RMS(PCM − phase) | 28.41 cent | 25.51 cent |
| /n/ · MIDI 70 → 60 · extended · RMS(PCM − phase) | 30.31 cent | 26.02 cent |

```text
48 kHz · absolute frame
 24923              203766   207766           298099 301099  311099             385215
   | … あの …          |  t   | o … り … mi ma  |  n  |   o  | a ↝ …             |
                       ← 4000 →                              pitch curve
   |←                         359812 + 480 frames                                  →|
```

## mi · no me iré · --front-i

[A/B](../../../../../../examples/sdk/offline-singing/check_front_i.py) · `py -3 examples/sdk/offline-singing/check_front_i.py bird-i`

| RMS · [25%, 75%) − [0, 10 ms) | --phrase-v6 --close-support | + --front-i |
| --- | ---: | ---: |
| iré · 72 · extended | 5.019 dB | 2.189 dB |
| iré · 72 · compact | 4.805 dB | 2.116 dB |
| み · 70 · extended | 3.108 dB | 2.572 dB |
| み · 70 · compact | 1.811 dB | 1.503 dB |

`bird-ab.wav` · `bird-swap-ab.wav` · `ire-ab.wav` · `ire-swap-ab.wav` · `front-i.json`

- ja · 短く高い /i/ で最初の共鳴を早め、中央の補強を抑えます。表は母音中央と冒頭10 msの音量差です。ire は主旋律の抜粋です。後続子音の音量変化は0.06 dB未満でした。単音試験は直前の状態を固定しており、曲全体の移調は未検証です。
- en · On short high /i/, bring in resonance earlier with less reinforcement in the middle. The table compares the middle half with the initial 10 ms. The ire clips isolate the lead. Following consonant levels changed by less than 0.06 dB. Single-phone probes hold the incoming state fixed. Whole-song transposition remains untested.
- es · En /i/ breves y agudas, la resonancia entra antes y se refuerza menos en el centro. La tabla compara la mitad central con los primeros 10 ms. Los fragmentos ire aíslan la melodía. El nivel de la consonante siguiente varió menos de 0,06 dB. Se fijó el estado inicial en las pruebas aisladas. No se probó la transposición completa.
- zh · 短促高音 /i/ 的共鸣提前，中段增强减弱。表中比较元音中间一半与最初10毫秒的电平。ire 为主旋律片段。后续辅音的电平变化小于0.06 dB。单音测试固定了起始状态，尚未测试整曲移调。

## iré · +3 / +4 / +5 · --upper-i

[A/B](../../../../../../examples/sdk/offline-singing/check_high_i.py) · `py -3 examples/sdk/offline-singing/check_high_i.py high-i`

| iré · lead · MIDI 75–77 × 2 · max | --phrase-v6 --close-support --front-i | + --upper-i |
| --- | ---: | ---: |
| RMS [25%, 75%) − [0, 10 ms) | 8.182 dB | 5.034 dB |
| Δ RMS / 10 ms · −10…+50 ms · hop 1 ms | 4.225 dB | 3.779 dB |
| RMS [0, 10 ms) − [−10, 0 ms) | 1.174 dB | 2.123 dB |

`bird-3.ostf` → `3/duet-ab.wav` · `bird-4.ostf` → `4/duet-ab.wav` · `bird-5.ostf` → `5/duet-ab.wav` · `5-swap/duet-ab.wav` · `upper-i.json`

- ja · 両声部の全ノートを移調。高音の /i/ で共鳴を早めつつ、立ち上がりを複数の周期に分散します。主旋律の6例で移動窓の最大上昇は縮小しましたが、境界に固定した窓の最大上昇は増えました。下声部の MIDI 74 では冒頭と中央の差が約0.1 dB拡大。各比較は音量を合わせた旧版→0.5秒→新版です。未試聴です。
- en · Both voices are transposed throughout. Resonance builds earlier over several cycles. The maximum sliding rise fell in all six lead entries, but the maximum step measured exactly at the boundary grew. The lower voice at MIDI 74 gained about 0.1 dB of onset-to-body contrast. RMS-matched old → 0.5 s → new. Listening pending.
- es · Se transportan todas las notas de ambas voces. La resonancia entra antes a lo largo de varios ciclos. Bajó la subida máxima móvil en las seis entradas principales, pero aumentó el máximo justo en el límite. En la voz inferior a MIDI 74 la diferencia entre inicio y centro aumentó unos 0,1 dB. RMS igualado, anterior → 0,5 s → nuevo. Escucha pendiente.
- zh · 两个声部的全部音符一起移调。共鸣提前并分几个周期增强。主旋律六例的滑动窗口最大升幅均减小，但固定在边界处的最大升幅增大。低声部 MIDI 74 的起音与中段差值增加约0.1 dB。均方根匹配，旧版 → 0.5秒 → 新版。尚未试听。

## me iré · /e/ → /i/ · --ei-bridge

[A/B](../../../../../../examples/sdk/offline-singing/check_ei_bridge.py) · `py -3 examples/sdk/offline-singing/check_ei_bridge.py join`

| MIDI 75–77 × 2 · lead · max | --phrase-v6 --close-support --front-i --upper-i | + --ei-bridge |
| --- | ---: | ---: |
| abs Δ RMS [−10,0) → [0,10) ms | 2.123 dB | 1.384 dB |
| Δ RMS / 10 ms · −10…+50 ms · hop 1 ms | 3.779 dB | 2.113 dB |
| /i/ RMS [25%,75%) − [0,10) ms | 5.034 dB | 3.423 dB |

`bird-5.ostf` → `5/join-ab.wav` · `5/duet-ab.wav` · `5-swap/duet-ab.wav` · `ei-bridge.json`

- ja · 上行する /e/ → /i/ で /e/ の末尾が弱い場合、最後の30 msから /i/ の冒頭16 msまで最大2.4 dB補います。6例中5例で作動し、浅い落ち込みの1例と下声部は変更なし。比較は音量を合わせた旧版→0.5秒→新版です。再開時は `+ei-bridge/1` を含む状態形式を使います。未試聴です。
- en · On a rising /e/ → /i/, support a weak ending by up to 2.4 dB over the final 30 ms of /e/ and first 16 ms of /i/. Five of six entries changed. One shallow dip and the lower voices stayed identical. RMS-matched old → 0.5 s → new. Resume with the state format containing `+ei-bridge/1`. Listening pending.
- es · En /e/ → /i/ ascendente se refuerza un final débil hasta 2,4 dB durante los últimos 30 ms de /e/ y los primeros 16 ms de /i/. Cambiaron cinco de seis casos. Una caída leve y las voces inferiores quedaron intactas. RMS igualado, anterior → 0,5 s → nuevo. Para reanudar se usa el formato con `+ei-bridge/1`. Escucha pendiente.
- zh · /e/ → /i/ 上行时，若前一个元音末尾偏弱，在 /e/ 最后30毫秒和 /i/ 最初16毫秒内最多提升2.4 dB。六例中五例生效，一例轻微下降及所有低声部保持不变。均方根匹配，旧版 → 0.5秒 → 新版。续接时使用包含 `+ei-bridge/1` 的状态格式。尚未试听。

## /a i o/ · --timed-vibrato

[A/B](../../../../../../examples/sdk/offline-singing/check_timed_vibrato.py) · `py -3 examples/sdk/offline-singing/check_timed_vibrato.py motion`

| lead · 48 kHz · first abs(PCM cents) > 2 · hop 5 ms | --phrase-v6 | + --timed-vibrato |
| --- | ---: | ---: |
| oía · /a/ · 994 ms | 320 ms | 300 ms |
| とり · /i/ · 1146 ms | 315 ms | 380 ms |
| 青 · /o/ · 909 ms | 315 ms | 295 ms |

`motion/extended-0-ab.wav` · `motion/compact-1-ab.wav` · `motion/duet-ab.wav` · `motion/vibrato.json`

- ja · 800 msを超える独立した母音で、長さに応じてビブラートの入りを早めたり遅らせたりします。表は母音開始から局所音程の推定値が基準音から初めて2セントを超えて離れるまでの時間です。発振位相は660 msで従来の値に戻ります。ピッチカーブと速度指定を優先します。音量を合わせた旧版→0.5秒→新版です。自然さは未試聴です。
- en · On independent vowels over 800 ms, vary the vibrato entrance with duration. The table measures time from vowel onset to the first local PCM pitch estimate more than two cents from the note. Pulse phase rejoins the original at 660 ms. Written curves and explicit rates take precedence. RMS-matched old → 0.5 s → new. Listening pending.
- es · En vocales independientes de más de 800 ms, la entrada del vibrato depende de la duración. La tabla mide el tiempo hasta que el tono local estimado del PCM se aleja más de dos cents de la nota. La fase original se recupera a los 660 ms. Se respetan las curvas y velocidades explícitas. RMS igualado, anterior → 0,5 s → nuevo. Escucha pendiente.
- zh · 超过800毫秒的独立元音按时长调整颤音起点。表中是从元音开始到局部 PCM 音高估计首次偏离目标音高超过2音分的时间。脉冲相位在660毫秒时回到原值。显式音高曲线和颤音速度优先。均方根匹配，旧版 → 0.5秒 → 新版。尚未试听。

## --breath-fade

[A/B script](../../../../../../examples/sdk/offline-singing/check_breath_fade.py) · A = `--phrase-v6 --timed-vibrato --final-breath` · B = A + `--breath-fade`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_breath_fade.py OUT
py -3 examples/sdk/offline-singing/check_breath_fade.py OUT --verify
```

`OUT/{0,0-swap,5,5-swap}/{duet,extended,compact}-ab.wav` · RMS matched A → 0.5 s → B · `OUT/levels.json`

| Final /o/ · last 10 ms before gate · 8 stems | A (dBFS) | B (dBFS) |
| --- | --- | --- |
| PCM RMS | −34.77 … −33.24 | −40.94 … −38.00 |
| RMS of PCM minus render with release air muted | −52.50 … −49.72 | −48.63 … −46.00 |

日本語 · 「青」の /o/ で最後の60 msに声の振動を弱め、息を残す。音符全体を占める曲末母音で400 msから700 msまで効果を徐々に増やす。指定ピッチカーブは保持。日西二声の原調と5半音上で歌手を交換して測定。差分には声道処理も含む。自然さは未試聴。

English · Voicing recedes over the last 60 ms of /o/ in 青. Strength ramps from 400 to 700 ms on eligible whole-note terminal vowels. Written curves bypass it. Japanese/Spanish duet at original pitch and +5 semitones with both assignments. The muting difference includes tract processing. Listening pending.

Español · La voz pierde fuerza en los últimos 60 ms de /o/ en 青 y queda el aire. El efecto aumenta de 400 a 700 ms en vocales finales que ocupan toda la nota. Se respetan las curvas escritas. Dúo japonés y español en tono original y +5 semitonos con ambas asignaciones. La diferencia incluye el tracto vocal. Audición pendiente.

简体中文 · 青 的末尾 /o/ 在最后 60 ms 逐渐减弱声带振动并保留气息。符合条件且占满音符的末尾元音在 400 至 700 ms 之间逐渐增加效果。保留手写音高曲线。日西双声部在原调和升高五个半音后交换歌手测试。差值包含声道处理。尚未试听。

## --voice-ends × --breath-fade

[Duet A/B](../../../../../../examples/sdk/offline-singing/check_aligned_breath.py) · [Host timing](voice-ends.md) · A = offline-mix/1 · B = offline-mix/2

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_aligned_breath.py OUT
py -3 examples/sdk/offline-singing/check_aligned_breath.py OUT --verify
```

`normal-ab.wav`, `swap-ab.wav` · duet · `compact-ab.wav`, `extended-ab.wav` · lower voice · RMS matched A → 0.5 s → B

| 48 kHz · startFrame 24923 | A · frames | B · frames |
| --- | ---: | ---: |
| Lead WAV | 360292 | 360292 |
| Lower WAV | 360292 | 355929 |
| Mix WAV | 360292 | 360292 |

日本語 · 下声が4363フレーム先に終わる日西二声。ホストに `--mix --voice-ends` を指定すると、下声の /o/ の直後に480フレームの余韻が残る。上声とミックスの長さは同じ。下声は終了前5 msまで両方式で一致。`endings.json` の /a i u e/ は同じ途中状態からの母音差し替え。聴感未評価。

English · The lower part ends 4363 frames early in this Japanese/Spanish duet. Host options `--mix --voice-ends` retain 480 frames of decay immediately after its /o/. Lead and mix lengths stay fixed. Both lower renders agree until 5 ms before the gate. In `endings.json`, /a i u e/ are substitutions at the same checkpoint. Listening pending.

Español · La voz inferior termina 4363 muestras antes en este dúo japonés y español. Con `--mix --voice-ends` se conservan 480 muestras de resonancia tras /o/. La voz principal y la mezcla mantienen su duración. La voz inferior coincide hasta 5 ms antes del final de la vocal. En `endings.json` se sustituyó /o/ por /a i u e/ desde el mismo estado. Audición pendiente.

简体中文 · 日西双声部中，低声部提前 4363 帧结束。主机选项 `--mix --voice-ends` 在 /o/ 后保留 480 帧余韵。主声部和混音长度不变。低声部在元音结束前 5 ms 以前完全一致。`endings.json` 中的 /a i u e/ 从相同状态替换元音测得。尚未试听。

## --balanced-breath

[Duet and pitch probes](../../../../../../examples/sdk/offline-singing/check_balanced_breath.py) · host `--voice-ends --mix` · A = `--phrase-v6 --timed-vibrato --final-breath --breath-fade` · B = A + `--balanced-breath`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_balanced_breath.py OUT
py -3 examples/sdk/offline-singing/check_balanced_breath.py OUT --verify
```

`love.ostf` · `duet-ab.wav`, `voice0-ab.wav`, `voice1-ab.wav` · `-swap-ab.wav` variants · RMS matched A → 0.5 s → B · `balance.json`

| mi mano、あの愛 · /i/ · last 10 ms relative to body | A (dB) | B (dB) |
| --- | ---: | ---: |
| Lead · extended | −23.16 | −25.49 |
| Lower · compact | −24.86 | −25.80 |
| Lead · compact | −23.74 | −25.59 |
| Lower · extended | −23.91 | −25.64 |

日本語 · 発音終了の300〜200 ms前を基準に、最後の10 msが−26 dBを超えると、最後の35 msから余韻まで最大3 dB弱める。数値はこの合成例の調整値。下声の途中状態から /a i/ を MIDI 57・62・67・72 で測定し、歌手2人の16条件中13条件は波形が不変。指定カーブは対象外。聴感未評価。

English · Compare the final 10 ms with the window 300–200 ms before note-off. Above −26 dB, ease in up to 3 dB of attenuation over the final 35 ms and retain it through the tail. These are example settings. Lower-voice checkpoint probes on /a i/ at MIDI 57, 62, 67 and 72 across two singers left 13 of 16 waveforms unchanged. Written curves bypass this step. Listening pending.

Español · Se comparan los últimos 10 ms con el intervalo de 300 a 200 ms antes del final. Por encima de −26 dB se atenúan hasta 3 dB desde los últimos 35 ms hasta el fin de la resonancia. Son ajustes del ejemplo. Desde el estado de la voz inferior, /a i/ en MIDI 57, 62, 67 y 72 con dos cantantes conservaron 13 de 16 formas de onda. Se excluyen curvas escritas. Audición pendiente.

简体中文 · 以结束前 300 至 200 ms 为基准，若最后 10 ms 超过 −26 dB，则从结束前 35 ms 起逐渐衰减最多 3 dB，保持到余韵结束。参数仅用于本示例。从低声部的同一检查点测试两位歌手的 /a i/ 和 MIDI 57、62、67、72，16 种情况中有 13 种波形不变。手写音高曲线不参与调整。尚未试听。

## --m-closure

[Nasal A/B](../../../../../../examples/sdk/offline-singing/check_m_closure.py) · A = `--phrase-v6 --timed-vibrato --final-breath --breath-fade --balanced-breath` · B = A + `--m-closure` · host `--voice-ends --mix`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_m_closure.py OUT
py -3 examples/sdk/offline-singing/check_m_closure.py OUT --verify
```

`mi-mano-ab.wav` · `duet-ab.wav` · `voice0-ab.wav` · `voice1-ab.wav` · `-swap-ab.wav` variants · RMS matched A → 0.5 s → B · `harmonics.json`

| /m/ · 20 ms Hann · H3/H1 | A (dB) | B (dB) |
| --- | ---: | ---: |
| mi · 325 Hz | −19.71 … −19.68 | −15.80 … −15.76 |
| mano · 341–356 Hz | −15.73 … −15.03 | −15.25 … −14.14 |

日本語 · ノートに先行する /m/ の閉鎖中、1040 Hz付近の弱い響きを補う。48 ms以下と160 ms以上、指定カーブは対象外。音素の最初の3 msと最後の24 msを保持。歌手を交換した二声で各 /m/ のRMS差は0.01 dB未満。抜粋のみ末尾の /o/ を10 msでフェード。聞き取りやすさは未評価。

English · Support a weak resonance near 1040 Hz during pre-note /m/ closures longer than 48 ms and shorter than 160 ms. Preserve written curves, the first 3 ms and final 24 ms. Each /m/ changed by less than 0.01 dB RMS across both assignments. Only the excerpts fade the last 10 ms of /o/. Intelligibility untested.

Español · Se refuerza la resonancia débil cerca de 1040 Hz durante el cierre de /m/ anterior a la nota, con duración mayor de 48 ms y menor de 160 ms. Se respetan las curvas escritas, los primeros 3 ms y los últimos 24 ms. El cambio RMS de cada /m/ fue inferior a 0,01 dB con ambas asignaciones. Solo los extractos atenúan los últimos 10 ms de /o/. Inteligibilidad sin evaluar.

简体中文 · 对音符前时长大于 48 ms 且小于 160 ms 的 /m/ 闭唇段补强 1040 Hz 附近较弱的共鸣。保留手写曲线、开头 3 ms 和末尾 24 ms。两种歌手分配中每个 /m/ 的 RMS 变化均小于 0.01 dB。仅片段在 /o/ 最后 10 ms 淡出。尚未评估可懂度。

## --n-fundamental

[High ni and matched mi](../../../../../../examples/sdk/offline-singing/check_n_fundamental.py) · A = `--phrase-v6 --timed-vibrato --final-breath --breath-fade --balanced-breath --m-closure` · B = A + `--n-fundamental` · host `--voice-ends --mix`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_n_fundamental.py OUT
py -3 examples/sdk/offline-singing/check_n_fundamental.py OUT --verify
```

`duet-ab.wav`, `duet-swap-ab.wav`, `ni-{compact,extended}-ab.wav` · RMS matched A → 0.5 s → B

`mi-ni-{compact,extended}-{64,81}.wav` · RMS matched B only · mi → 0.5 s → ni

| ni mano · 30 ms Hann · H2/H1 · both assignments | A (dB) | B (dB) |
| --- | ---: | ---: |
| MIDI 80 · 831 Hz | +3.62 | −4.30 |
| MIDI 81 · 880 Hz | +10.97 | −2.14 |

日本語 · 高い /n/ で第2倍音が1740 Hz付近の共鳴と重なるとき、閉鎖中に弱まった基本音を補う。指定カーブは除外。二声の /n/ の音量差は0.06 dB未満。単音節は同じ途中状態で音高と子音を差し替えた試験。MIDI 64・76・79〜84で /m/ は不変。/n/ の音高感と聞き分けは未評価。

English · Reinforce a weak fundamental during high /n/ closures where H2 approaches the 1740 Hz resonance. Written curves bypass processing. Duet /n/ RMS changed by less than 0.06 dB. Isolated probes substitute pitch and consonant at the same checkpoint. /m/ stayed identical at MIDI 64, 76 and 79–84. Perceived pitch and intelligibility remain untested.

Español · Se refuerza la fundamental débil durante el cierre de /n/ aguda cuando el segundo armónico se acerca a 1740 Hz. Se excluyen las curvas escritas. El cambio RMS de /n/ en el dúo fue inferior a 0,06 dB. Las sílabas aisladas varían la altura y la consonante desde el mismo estado. /m/ no cambió en MIDI 64, 76 y 79–84. Altura percibida e inteligibilidad sin evaluar.

简体中文 · 高音 /n/ 的第二谐波接近 1740 Hz 共鸣时，在闭塞段补强较弱的基音。跳过手写音高曲线。双声部中 /n/ 的 RMS 变化小于 0.06 dB。单音节测试在同一检查点更换音高和辅音。MIDI 64、76、79 至 84 的 /m/ 波形不变。尚未评估听感音高和可懂度。

## --ni-bridge

[Transition test](../../../../../../examples/sdk/offline-singing/check_ni_bridge.py) · A = `--phrase-v6 --timed-vibrato --final-breath --breath-fade --balanced-breath --m-closure --n-fundamental --close-support --close-join` · B = A + `--ni-bridge`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_ni_bridge.py OUT
py -3 examples/sdk/offline-singing/check_ni_bridge.py OUT --verify
```

`ni0-ab.wav`, `ni1-ab.wav`, `voice0-ab.wav`, `voice1-ab.wav`, `duet-ab.wav` · `-swap-ab.wav` variants · RMS matched A → 0.5 s → B

| ni · peak H2/H1 · 8 ms Hann · −48…+24 ms · 2 ms step | A (dB) | B (dB) |
| --- | ---: | ---: |
| MIDI 80 · two assignments | +14.58 … +15.80 | −3.52 |
| MIDI 81 · two assignments | +13.56 … +15.22 | −0.32 |

日本語 · 高い /n/ の最後の48 msから /i/ の共鳴処理を始め、音素時刻を保ったまま状態を引き継ぐ。表は境界前後で指定音高の2倍の成分と基本音を比べた最大値。単音節の試験では MIDI 79〜83で負、78・84では正のまま、77・85は波形不変。抜粋のみ末尾10 msをフェード。自然さは未試聴。

English · Start the /i/ resonator in the last 48 ms of high /n/ and carry its state across the original boundary. The table shows peak second-to-first harmonic ratios at the target pitch. Isolated peaks were negative at MIDI 79–83 and still positive at 78 and 84. Audio at 77 and 85 was unchanged. Only excerpts fade the final 10 ms. Listening pending.

Español · El resonador de /i/ empieza en los últimos 48 ms de /n/ aguda y conserva su estado al cambiar de fonema. La tabla muestra el máximo de la relación entre el segundo armónico y la fundamental a la altura indicada. En sílabas aisladas fue negativo en MIDI 79–83 y positivo en 78 y 84. El audio en 77 y 85 no cambió. Solo los extractos atenúan los últimos 10 ms. Audición pendiente.

简体中文 · 在高音 /n/ 最后 48 ms 启动 /i/ 的共鸣处理，保留原音素边界并传递状态。表中为目标音高处第二谐波与基音之比的峰值。单音节测试中 MIDI 79 至 83 为负，78 和 84 仍为正，77 和 85 的波形不变。仅片段在最后 10 ms 淡出。尚未试听。

## --ni-balance

[Third harmonic and level test](../../../../../../examples/sdk/offline-singing/check_ni_balance.py) · A = `--ni-bridge` enabled with its prerequisites · B = A + `--ni-balance`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_ni_balance.py OUT
py -3 examples/sdk/offline-singing/check_ni_balance.py OUT --verify
```

`lower-ab.wav`, `duet-ab.wav`, `ni-{compact,extended}-{77,78,79,80}-ab.wav` · RMS matched A → 0.5 s → B · `third.json`

| Isolated ni · peak H3/H1 · 8 ms Hann · −24…+120 ms · 2 ms step | A (dB) | B (dB) |
| --- | ---: | ---: |
| extended · MIDI 77 | +20.34 | −1.19 |
| compact · MIDI 77 | +11.72 | −4.89 |
| compact · MIDI 80 | +2.61 | −2.42 |

日本語 · 高い「に」の母音の共鳴を早めに準備し、第3倍音が歌手の第2フォルマントに近いときにその響きを抑える。2人の単音節試験で MIDI 77〜84 の第3倍音は測定範囲で基本音を下回った。76・85では突出が残る。二声の歌手交換版は変化なし。途中再開には新しい内部状態 `+close-join/3` を使う。聴感未評価。

English · Prepare the high /i/ resonance earlier and reduce the second formant contribution near H3. Both singers' isolated ni probes kept H3 below H1 over the measured window at MIDI 77–84. Peaks remain at 76 and 85. The swapped duet is an unchanged control. Resume with the new internal `+close-join/3` state. Listening pending.

Español · Se prepara antes la resonancia de /i/ aguda y se reduce la aportación del segundo formante cerca del tercer armónico. En ambas voces aisladas H3 quedó por debajo de H1 en la ventana medida para MIDI 77–84. Persisten picos en 76 y 85. El dúo con voces intercambiadas no cambió. La reanudación utiliza el nuevo estado interno `+close-join/3`. Audición pendiente.

简体中文 · 提前准备高音 /i/ 的共鸣，在第三谐波接近第二共振峰时降低该共振峰的贡献。两位歌手的单音节测试中，MIDI 77 至 84 在测量窗口内的第三谐波均低于基音。76 和 85 仍有突出峰值。交换歌手后的双声部波形不变。续算使用新的内部状态 `+close-join/3`。尚未试听。

## --ni-range

[フレーズ全体のブラインド試聴 · Blind full phrases · Frases a ciegas · 完整乐句盲听](blind-ni.md)

[Upper register test](../../../../../../examples/sdk/offline-singing/check_ni_range.py) · A = `--ni-balance` with its prerequisites · B = A + `--ni-range`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_ni_range.py OUT
py -3 examples/sdk/offline-singing/check_ni_range.py OUT --verify
```

`duet-ab.wav`, `duet-swap-ab.wav`, `ni-extended-85-ab.wav`, `ni-compact-85-ab.wav` · RMS matched A → 0.5 s → B · `range.json`

| ni · maximum adjacent RMS change · 8 ms windows · 2 ms step · −78…+120 ms | A (dB) | B (dB) |
| --- | ---: | ---: |
| MIDI 85 · compact | 3.62 | 1.44 |
| MIDI 85 · extended | 4.36 | 1.45 |
| MIDI 86 · compact | 5.16 | 1.39 |
| MIDI 86 · extended | 5.06 | 1.38 |

日本語 · 高い「に」で基本音を補う共鳴の上限を歌手の第2フォルマントの65%に設定し、鼻音の長さに合わせて緩やかに立ち上げる。時刻の基準は /i/ の開始。単音節の MIDI 84〜89 では −24〜+120 ms の第2・第3倍音は基本音を下回った。88の音量変化は最大0.022 dB増えた。聴感未評価。

English · Cap the support resonance for high ni at 65% of the singer's second formant and ease it in over the available nasal closure. Times are relative to /i/ onset. In isolated MIDI 84–89 probes H2 and H3 stayed below H1 from −24 to +120 ms. At 88 the RMS step rose by up to 0.022 dB. Listening pending.

Español · El límite de la resonancia de apoyo en ni aguda se fija al 65% del segundo formante del cantante. La entrada se adapta a la duración nasal. El tiempo se mide desde el inicio de /i/. En sílabas aisladas MIDI 84–89, H2 y H3 quedaron por debajo de H1 entre −24 y +120 ms. En 88 el cambio RMS aumentó hasta 0,022 dB. Audición pendiente.

简体中文 · 高音 ni 的辅助共鸣上限设为歌手第二共振峰的 65%，并根据鼻音长度逐渐增强。时间以 /i/ 起点为零。MIDI 84 至 89 的单音节测试中，−24 到 +120 ms 内第二和第三谐波均低于基音。MIDI 88 的 RMS 变化最多增加 0.022 dB。尚未试听。

## --wide-m

[Descending m](../../../../../../examples/sdk/offline-singing/check_wide_m.py) · A = `--ni-range` with its prerequisites · B = A + `--wide-m` · requires `--phrase-v6`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_wide_m.py OUT
py -3 examples/sdk/offline-singing/check_wide_m.py OUT --verify
```

`ni-mano-ab.wav`, `duet-ab.wav`, `voice0-ab.wav`, `voice1-ab.wav` · `-swap-ab.wav` variants · RMS matched A → 0.5 s → B · `descent.json`

| ni mano · /m/ · 62.5 ms · two assignments | A | B |
| --- | ---: | ---: |
| MIDI 86 → 67 · peak RMS change over 2 ms (dB) | 1.95–1.96 | 1.22–1.23 |
| MIDI 85 → 70 · peak RMS change over 2 ms (dB) | 2.29–2.32 | 1.37–1.39 |
| RMS frequency offset from source phase (cents) | 31.37–36.88 | 22.53–26.11 |

日本語 · 1オクターブを超えて高音から /ma/ に下がるとき、鼻音と母音の共鳴が残る時間を短くする。8 ms窓で基本音の位相を追い、2 ms間の位相差の変化をセントに換算した。音源の音程は両条件で同じ。聴感上の音程誤差ではない。/mi/・/mu/ と低音域の対照は不変。抜粋のみ末尾10 msをフェード。聴感未評価。

English · Shorten nasal and oral resonance decay on high descents greater than an octave into /ma/. Track the fundamental in 8 ms windows and convert phase lag changes over 2 ms to cents. The source pitch is identical. This does not measure perceived tuning. The /mi/, /mu/ and lower-register controls were unchanged. Only excerpts fade the last 10 ms. Listening pending.

Español · Se acorta la resonancia nasal y oral en descensos agudos de más de una octava hacia /ma/. Se sigue la fundamental en ventanas de 8 ms y se convierte la variación del desfase en 2 ms a cents. La altura de la fuente es idéntica. No se mide la afinación percibida. Los controles /mi/, /mu/ y de registro inferior no cambiaron. Solo los extractos atenúan los últimos 10 ms. Audición pendiente.

简体中文 · 从高音下降超过八度进入 /ma/ 时，缩短鼻腔和口腔共鸣的衰减时间。用 8 ms 窗跟踪基音，将 2 ms 内的相位滞后变化换算为音分。声源音高相同，该指标不代表听感音准。/mi/、/mu/ 和低音区对照波形不变。仅片段在最后 10 ms 淡出。尚未试听。

## --descending-no

[Descending n before o](../../../../../../examples/sdk/offline-singing/check_descending_no.py) · A = previous wide-m comparison B · B = A + `--descending-no` · requires `--phrase-v6`

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/check_descending_no.py no-test
py -3 examples/sdk/offline-singing/check_descending_no.py no-test --verify
```

`duet-ab.wav` · `lower-ab.wav` · `duet-swap-ab.wav` · `lower-swap-ab.wav` · `no.json`

| Lower voice | /n/ at 42692 (dBFS) | /n/ at 298099 (dBFS) | Second /n/ RMS phase drift (cent) |
|---|---:|---:|---:|
| compact | −12.07 → −13.35 | −12.37 → −13.76 | 40.70 → 31.38 |
| extended | −12.07 → −13.19 | −12.02 → −13.16 | 39.20 → 30.37 |

`no.json` · `damping` → `pressure` · `-descno/1` → `-descno2/1`

| Lower voice | /i n o/ max Δ dB | /a n o/ max Δ dB |
|---|---:|---:|
| compact | 1.315 → 1.199 | 1.151 → 1.116 |
| extended | 1.303 → 1.188 | 1.125 → 1.010 |

前版と比べ、鼻音の前半に声の強さを寄せると、8 ms窓で測る2 ms間の最大音量差が減少しました。位相ずれのRMSは0.08〜0.12 cent増えました。

Compared with damping alone, earlier pressure reduced the largest level change over 2 ms in 8 ms windows. RMS phase drift increased by 0.08–0.12 cent.

Frente a la amortiguación sola, adelantar la presión redujo el cambio máximo de nivel en 2 ms con ventanas de 8 ms. La deriva RMS de fase aumentó entre 0,08 y 0,12 cents.

与仅使用阻尼相比，提前施加声压减小了用 8 ms 窗测得的 2 ms 内最大电平变化。相位偏移的均方根增加了 0.08 至 0.12 音分。

日本語 · 下降する「の」で、ノートに先行する /n/ の低い共鳴を抑えます。下声の2か所を音量合わせした全曲と独唱で比較できます。上声は同一です。後半の数値は声帯音源に対する基本音の位相変化で、自然さは未試聴です。

English · For descending /no/, damp the low resonances of pre-note /n/. Compare both sites in level-matched mixes and lower solos. The upper voice is identical. Drift measures the second nasal against the source phase. Listening is pending.

Español · En /no/ descendente se atenúan las resonancias graves de la /n/ anticipada. Compare ambos pasajes en la mezcla y la voz grave a nivel igualado. La voz superior es idéntica. La deriva de la segunda nasal se mide respecto a la fase de la fuente. Falta la escucha.

简体中文 · 在下行的 /no/ 中减弱提前发音的 /n/ 的低频共鸣。可用匹配电平的合唱和低声部独唱比较两处变化。高声部完全相同。第二处鼻音的相位偏移以声源为基准，尚未试听。

## ja

「no me iré、あのとり」と「mi mano、あの青」で、先行する /t/、下降する /n/、/o/ からピッチカーブ付き /a/ への移行をつなぎます。図は両声部に共通する絶対フレームです。`bird-ab.wav` と歌手を交換した `bird-swap-ab.wav` を比較できます。鼻音の値は波形からの局所推定と発振位相から求めた音程との差です。自然さは未試聴です。

`--phrase-v5` 単独ではこの例の /t/ に対応せず、並列処理でも `unsupported.json` に両声部のイベントIDを記録します。Bでは `edit.ostf` の主旋律の1音を半音上げ、差分合成と全体合成が一致しました。この設定は例示用で、外部製品とリアルタイム再生は未検証です。

## en

The two voices share the absolute frames shown above. Listen for anticipated /t/, descending /n/ and the /o/ to pitch-curved /a/ join in `bird-ab.wav` and the swapped `bird-swap-ab.wav`. The nasal metric compares a local PCM pitch estimate with oscillator phase. Listening evaluation is pending.

With only `--phrase-v5`, the worker reports both unsupported /t/ event IDs in `unsupported.json`. In B the incremental render of the lead note edit (MIDI 67 → 68) in `edit.ostf` matched a fresh render. This example does not test external products or real-time playback.

## es

Las dos voces comparten las posiciones absolutas de la figura. En `bird-ab.wav` y `bird-swap-ab.wav` se intercambian los cantantes. Se comparan /t/ anticipada, /n/ descendente y la transición de /o/ a /a/ con curva de tono. La medida nasal compara el tono local estimado del PCM con la fase del oscilador. Escucha pendiente.

Con solo `--phrase-v5`, el proceso devuelve los dos identificadores de /t/ sin soporte en `unsupported.json`. En B, la síntesis parcial tras subir una nota de la melodía un semitono en `edit.ostf` coincidió con la completa. No se probaron productos externos ni reproducción en tiempo real.

## zh

图中是两个声部共用的绝对帧位置。比较 `bird-ab.wav` 和交换歌手后的 `bird-swap-ab.wav`，关注提前起音的 /t/、下行的 /n/ 和 /o/ 到带音高曲线的 /a/。鼻音指标比较局部 PCM 音高估计与振荡器相位推算的音高。尚未试听。

仅用 `--phrase-v5` 时，工作进程返回两个不支持的 /t/ 事件 ID，保存在 `unsupported.json`。B 中将 `edit.ostf` 的一个主旋律音符升高半音后，增量合成与完整合成一致。未验证外部产品和实时播放。
