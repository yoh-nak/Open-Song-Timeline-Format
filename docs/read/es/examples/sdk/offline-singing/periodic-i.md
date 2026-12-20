# OSTF 6.0.0 · offline-singing/0.2 · --periodic-i

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/periodic-i.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/periodic-i.md) [![Español](../../../../../images/nav/lang-es.svg)](periodic-i.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/periodic-i.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/periodic-i.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[ひびき聴く / Register balance / Equilibrio entre registros / 音区平衡](hibiki.md)

[Example](../../../../../../examples/sdk/offline-singing/check_periodic_i.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Short bi](vida.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_periodic_i.py periodic-demo
~~~

~~~text
48 kHz · 120 → 60 BPM · PCM 22600 + 67400 + 480 tail
hibiku.ostf    ひ       び       く       vi       da
kimi.ostf      き       み       と       vi       da
lead MIDI      64       72       69       64       62
                        36000…37700 /i/ (35.42 ms)
hibiku-*.wav / kimi-*.wav   A → 500 ms → B · equal RMS
* = extended / compact / duet (compact + compact-wide)

RMS dBFS · 35.42 ms before matching
                extended A → B       compact A → B
び /bi/         −17.35 → −15.94      −19.43 → −16.08
み /mi/         −21.77 → −15.91      −23.80 → −16.03
~~~

<a id="ja"></a>
## 日本語

「ひびく vida」と「きみと vida」の2音目を聴き比べる。B は高い /i/ に周期性と基音があり、声量が不足したときだけ補う。下声と対象外の波形は同じ。hibiku.json は compact の「く」に /u/ を選べるようにする。きみとには代替発音を指定しない。表は音量合わせ前の主旋律。歌詞の聞き取りやすさと自然さは未評価。

<a id="en"></a>
## English

Compare the second syllable in each pair. B lifts weak high /i/ only with sufficient periodicity and fundamental energy. The table uses unmatched leads. The lower line and PCM outside the gate matched A. Only hibiku uses an explicit /u/ alternative. No listener ratings.

--periodic-i requires --glottal. For uncurved IPA /i/ above A4 before a contiguous supported air consonant, the gain fades in over 440–520 Hz. Gates strictly between 16 and 80 ms qualify. From 8 ms to the earlier of 60% of the gate and 30 ms, check correlation one period apart and energy at the written fundamental. Gain is limited to 8.5 dB with a peak guard. The earlier --brief-b-support path remains independent when confidence is low. Gains do not stack. The new engine ID reserves 3840 additional lookahead frames alone, 960 with --b-opening and zero with --brief-b-support. No checkpoint layout or score changes. Direct renderer probes substituted /b d ɡ m n k s ç/ before /i/ at C5.

<a id="es"></a>
## Español

Compara la segunda sílaba de cada par. B refuerza la /i/ aguda débil cuando se detecta periodicidad y energía en la frecuencia fundamental. La tabla mide la melodía antes de igualar el volumen. La voz grave y la señal fuera de la vocal coinciden con A. Solo hibiku incluye la alternativa /u/. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请对比每组的第二个音节。B 仅在检测到足够的周期性和基频能量时补强偏弱的高音 /i/。表中为匹配音量前的主旋律测量值。低声部和目标元音以外的波形与 A 一致。只有 hibiku 指定了备选发音 /u/。尚未进行听感评估。
