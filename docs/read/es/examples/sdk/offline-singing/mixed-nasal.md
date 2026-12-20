# OSTF 6.0.0 · offline-singing/0.2 · --nasal-balance

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/mixed-nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/mixed-nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](mixed-nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/mixed-nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/mixed-nasal.md)

[Español](#es)


[短い高音の母音 / Short high vowels / Vocales agudas breves / 短高音元音](short-close.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_mixed_nasal.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [IPA policy](../../../../../../examples/sdk/offline-singing/compact.json) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_mixed_nasal.py mixed-nasal-demo
```

```text
mixed-nasal.ostf     す       mi       女       mais     ね
Language             ja       es       zh       fr       ja
IPA · extended       sɯ       mi       ny       mɛ       ne
IPA · compact        su       mi       ni       me       ne
BPM                  120   →  100
A                    --nasal-m --nasal-n --nasal-blend
B                    A + --nasal-balance
extended-ab.wav      A → 500 ms → B
compact-ab.wav       A → 500 ms → B
after/mix.wav        extended B + harmony
small/mix.wav        compact B + harmony
```

measurements.json · mais · m · 5 ms RMS · dBFS · 48 kHz

Singer | 0–5 ms | 5–10 ms | 10–15 ms | 15–20 ms | 20–25 ms
---|---:|---:|---:|---:|---:
extended A | -15.68 | -15.91 | -18.54 | -14.29 | -11.19
extended B | -15.62 | -15.85 | -16.95 | -12.96 | -11.26
compact A | -15.28 | -15.52 | -18.01 | -14.30 | -11.92
compact B | -15.24 | -15.49 | -16.48 | -12.74 | -11.95

<a id="ja"></a>
## 日本語

4言語の音節を並べた発音練習です。主旋律の実効値をそろえた音源で「女」から「mais」への移行を比較できます。B は --nasal-blend と --nasal-m または --nasal-n が必要です。鼻音と母音を重ねる間、両方の波形の相関を約2 msの時定数で追跡し、混合時の振幅補正を最大2.25倍に制限します。表は比較用の音量調整前の値です。

compact では元の3音を unsupported.json に報告します。明示した近似規則で主旋律だけを変換し、元のIPAを保持します。声種を戻すとミックスも一致しました。音素時刻とIPAは指定済みです。自動読み推定、声調、聞き取りやすさ、リアルタイム動作は未検証です。

<a id="en"></a>
## English

This exercise uses timed IPA in four languages. Compare 女 to mais in the RMS-matched leads. B needs --nasal-blend and --nasal-m or --nasal-n. It tracks shared energy over about 2 ms during the release and caps amplitude correction at 2.25×. The table precedes RMS matching. Compact reports three unsupported phones in unsupported.json. Explicit approximations affect only the lead and preserve source IPA. Switching back restored the exact mix. Automatic pronunciation, tones, intelligibility and real time remain untested.

<a id="es"></a>
## Español

El ejercicio usa AFI temporizado en cuatro idiomas. Compare 女 y mais al mismo nivel RMS. B requiere --nasal-blend y --nasal-m o --nasal-n. Estima la energía compartida durante unos 2 ms y limita la corrección a 2,25×. La tabla precede al ajuste RMS. Compact informa de tres sonidos no admitidos en unsupported.json. Las aproximaciones explícitas afectan solo a la voz principal y conservan el AFI original. Al volver se recuperó la mezcla exacta. No se evaluaron la lectura automática, los tonos, la inteligibilidad ni el tiempo real.

<a id="zh"></a>
## 简体中文

本练习为四种语言的音节指定了 IPA 和时间。主唱已对齐均方根电平，可比较从“女”到“mais”的过渡。B 需要 --nasal-blend 以及 --nasal-m 或 --nasal-n。过渡时以约 2 ms 的时间常数估算共同能量，振幅修正上限为 2.25 倍。表中数值取自电平对齐前。compact 在 unsupported.json 中报告三个不支持的音素。显式近似规则只作用于主唱，保留原始 IPA。切换回原歌声后混音完全一致。自动读音、声调、可懂度和实时性能尚未验证。

### mi · 女 · mais · [check_brief_closure.py](../../../../../../examples/sdk/offline-singing/check_brief_closure.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_brief_closure.py closure-demo
~~~

~~~text
brief.ostf · 120 → 100 BPM · 48 kHz
lead       22600 + 45800 frames + 480 tail
frame      36000  36900       39600  40500       43200  44100       46800
extended   | i    | n         | y    | m         | ɛ    | n         | e
compact    | i    | n         | i    | m         | e    | n         | e
           18.75 ms + 56.25 ms lead-in per pair
extended.wav / compact.wav · RMS matched · control → 500 ms → briefclosure
8 ms RMS range · ±12 ms · 2 ms hop · dB
             mi → n        女 → m        mais → n      sweep mean
extended     1.954→1.240   2.638→2.207   1.230→1.029   1.944→1.491
compact      1.840→0.706   1.977→0.730   0.881→0.912   1.513→0.856
sweep · 15, 18.75, 25, 37.5 ms × 3 pairs × 2 profiles
~~~

日本語 · 「mi」と「女」の終わりを聴き比べます。--nasal-closure と --nasal-balance を併用すると、次の音符に先行する /m/、/n/ と短い母音の波形の相関を使って音量を調整します。補正は30〜50 msで徐々に弱まり、50 msでは従来と同じ波形です。旧キャッシュは無効です。24組中19組で変動幅が縮小し、最大の増加は0.179 dBでした。Compact は上表の近似音を使用します。聞き取りは未評価です。

English · Listen to the ends of “mi” and “女”. Combining --nasal-closure and --nasal-balance uses waveform correlation to balance short vowels before an early /m/ or /n/. The correction fades from 30 to 50 ms, with identical PCM at 50 ms. Old caches expire. Ranges fell in 19 of 24 cases, with a maximum increase of 0.179 dB. Compact uses the approximations above. Intelligibility is untested.

Español · Escucha los finales de «mi» y «女». Con --nasal-closure y --nasal-balance se usa la correlación de las ondas para ajustar el nivel antes de una /m/ o /n/ anticipada. La corrección se atenúa de 30 a 50 ms y el PCM coincide a los 50 ms. Caduca la caché anterior. El rango bajó en 19 de 24 casos y el mayor aumento fue de 0,179 dB. Compact usa las aproximaciones indicadas. Falta evaluar la inteligibilidad.

简体中文 · 请比较“mi”和“女”的结尾。同时启用 --nasal-closure 和 --nasal-balance 后，合成器根据波形相关性调节短元音与提前进入的 /m/ 或 /n/ 之间的音量。校正从 30 到 50 毫秒逐渐减弱，50 毫秒时 PCM 与原来一致。旧缓存失效。24 组中有 19 组波动减小，最大增幅为 0.179 dB。Compact 使用上表中的近似音。尚未听评可懂度。

### mais → ね · MIDI 78 · [check_upper_n.py](../../../../../../examples/sdk/offline-singing/check_upper_n.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_upper_n.py upper-demo
~~~

~~~text
upper.ostf · 48 kHz · 120 → 100 BPM
frame           43200   44100                   46800
extended.wav    | ɛ     | n                     | e
compact.wav     | e     | n                     | e
                         ← 56.25 ms before note →
RMS matched · /n/ at 0.448 s (control) and 1.912 s (uppern)
8 ms RMS range · 2 ms hop · dB
              onset ±12 ms   release ±12 ms    onset−12 to release+12 ms
extended      7.274→1.893    2.004→1.546       7.274→3.182
compact       7.691→2.291    2.110→1.992       9.077→3.670

MIDI 74, 76, 78, 79, 80 · mean of 10 isolated transitions per profile
ɛ or a → n → e     extended     10.208→7.964 dB
e or a → n → e     compact       9.810→7.232 dB
~~~

日本語 · 「ね」の子音が沈み込む箇所を聴き比べます。--nasal-register と --nasal-n-support を併用すると、高い /n/ の低域の共鳴を基音に近づけ、母音に移る最後の最大32 msで元に戻します。旧キャッシュは無効です。上の表は歌詞を通した比較、下は音高と直前の母音を変えた測定です。20組中19組で鼻音全体の変動幅が縮小し、Compact の MIDI 80 の /e/ では0.34 dB増加しました。聞き取りは未評価です。

English · Listen for the dip on the consonant of “ね”. Combining --nasal-register and --nasal-n-support brings the lowest resonance closer to the fundamental of high /n/ and eases it back over the last 32 ms or less before the vowel. Old caches expire. The first table measures the full phrase. The second varies pitch and the preceding vowel. The whole interval improved in 19 of 20 cases. Compact /e/ at MIDI 80 increased by 0.34 dB. Intelligibility is untested.

Español · Escucha la caída en la consonante de «ね». Al combinar --nasal-register y --nasal-n-support, la resonancia más baja de /n/ aguda se acerca a la fundamental y vuelve a su posición en los últimos 32 ms o menos antes de la vocal. Caduca la caché anterior. La primera tabla mide la frase completa. La segunda varía la altura y la vocal anterior. El rango total bajó en 19 de 20 casos y subió 0,34 dB con /e/ de Compact en MIDI 80. Falta evaluar la inteligibilidad.

简体中文 · 请比较“ね”开头辅音的音量下降。同时启用 --nasal-register 和 --nasal-n-support 后，高音 /n/ 的最低共振峰靠近基频，并在转入元音前的最后最多 32 毫秒内逐渐复原。旧缓存失效。第一张表测量完整短句，第二张表改变音高和前一个元音。20 组中有 19 组的整个鼻音区间波动减小，Compact 的 MIDI 80 /e/ 增加了 0.34 dB。尚未听评可懂度。

### mais ↗ ね · [check_bent_closure.py](../../../../../../examples/sdk/offline-singing/check_bent_closure.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_bent_closure.py bend-demo
~~~

~~~text
bend.ostf · 120 → 100 BPM · 48 kHz
frame              44100      45450      46800      48300
                     | n                   | e
oscillator MIDI     78.000     78.826     79.650     79.825
note 80                                    −35 cents → 0 at frame 49800
extended.wav / compact.wav · RMS matched · /n/ at 0.448 s and 1.912 s
8 ms RMS · ±12 ms around onset · largest absolute change per 2 ms (dB)
             WAV            mean of 16 cases    whole /n/ mean range (dB)
extended     1.342→0.611    2.276→1.527         8.074→7.888
compact      1.105→0.613    1.557→1.060         6.982→6.847
MIDI 74, 76, 78, 80 × (−4, −2, +2, +4 semitones)
arrival +35 cents on descent, −35 cents on ascent
~~~

日本語 · 「ね」の音符より56.25 ms早く始まる /n/ に注目してください。--nasal-curve、--nasal-balance、--nasal-closure を併用すると、ピッチカーブがあっても短母音と鼻音の音量を調整します。旧キャッシュは無効です。前半が補正前、後半が補正後です。入りの急な音量変化は32組すべてで減りました。鼻音全体では変動幅が最大0.037 dB増えた例もあります。音高は声帯音源の位相から測定しました。聴感は未評価です。

English · Listen to /n/ starting 56.25 ms before the note. Combining --nasal-curve, --nasal-balance and --nasal-closure balances short vowels into nasals even with pitch curves. Old caches expire. The control plays first. The largest onset change fell in all 32 cases. The range across the entire nasal increased by up to 0.037 dB in some cases. Pitch comes from oscillator phase. Listening evaluation is pending.

Español · Escucha la /n/ que empieza 56,25 ms antes de la nota. Al combinar --nasal-curve, --nasal-balance y --nasal-closure se ajusta el nivel entre vocales breves y nasales incluso con curvas de afinación. Caduca la caché anterior. Primero suena el control. El cambio máximo al inicio bajó en los 32 casos. El rango de toda la nasal aumentó hasta 0,037 dB en algunos casos. La altura se midió a partir de la fase del oscilador. Falta evaluar el resultado al oído.

简体中文 · 请听比音符提前 56.25 毫秒开始的 /n/。同时使用 --nasal-curve、--nasal-balance 和 --nasal-closure 后，带音高曲线的短元音与鼻音之间也会调节音量。旧缓存失效。先播放对照音。32 组的起始最大音量变化都减小了。部分样本的整个鼻音区间波动范围最多增加 0.037 dB。音高由振荡器相位测得。尚未听评。

### 女 ↘ mais ↘ ね · [check_falling_nasals.py](../../../../../../examples/sdk/offline-singing/check_falling_nasals.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_falling_nasals.py fall-demo
~~~

~~~text
fall.ostf · 120 → 100 BPM · 48 kHz · 2700 frames before each note
frame      39600   40500             43200   44100             46800
extended   | y     | m               | ɛ     | n               | e
compact    | i     | m               | e     | n               | e
MIDI       80 → 79.65 ↘              78 → 77.75 ↘              76
extended.wav / compact.wav · RMS matched · /m/ at 0.373 s and 1.837 s
8 ms RMS range · 2 ms hop · 12 ms before onset through 12 ms after release
             WAV /m/ (dB)    WAV /n/ (dB)    /m/ sweep mean (dB)
extended     11.114→5.981    5.399→5.431     13.045→10.130
compact      10.830→5.602    4.470→4.519     11.452→8.692
sweep · MIDI 76, 78, 79, 80, 82 × −2, −4 semitones · −35 cents at departure
~~~

日本語 · 「mais」の /m/ が弱くなりすぎないかを聴き比べます。前半が補正前です。--nasal-register と --nasal-curve を併用すると、直前の母音のピッチカーブを含む下降幅に応じて高い /m/ の最低共鳴を調整します。95セント以下の下降は対象外です。旧キャッシュは無効です。20組すべてで /m/ 全体の変動幅が縮まりました。入りだけでは最大0.55 dB増えた例があります。聞き取りは未評価です。

English · Listen for a dip on /m/ in “mais”. The control plays first. Combining --nasal-register and --nasal-curve adjusts the lowest resonance of high /m/ according to the descent, including the departing vowel’s pitch curve. Descents of 95 cents or less are unchanged. Old caches expire. The range over /m/ fell in all 20 cases, though the onset alone increased by up to 0.55 dB. Intelligibility is untested.

Español · Escucha si baja demasiado el nivel de /m/ en «mais». Primero suena el control. Con --nasal-register y --nasal-curve, la resonancia inferior de /m/ aguda se ajusta al descenso, incluida la curva de la vocal anterior. Los descensos de hasta 95 cents quedan intactos. Caduca la caché anterior. El rango de toda la /m/ bajó en los 20 casos, aunque al inicio aumentó hasta 0,55 dB. Falta evaluar la inteligibilidad.

简体中文 · 请比较“mais”中的 /m/ 是否过弱。先播放对照音。同时使用 --nasal-register 和 --nasal-curve 后，合成器根据包含前一元音音高曲线的下行幅度调节高音 /m/ 的最低共振峰。下行不超过 95 音分时保持原样。旧缓存失效。20 组的整个 /m/ 区间波动均减小，但单看起始处最多增加 0.55 dB。尚未听评可懂度。
