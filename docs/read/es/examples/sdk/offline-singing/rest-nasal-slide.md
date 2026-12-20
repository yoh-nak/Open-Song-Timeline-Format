# OSTF 6.0.0 · offline-singing/0.2 · --rest-nasal-slide

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/rest-nasal-slide.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/rest-nasal-slide.md) [![Español](../../../../../images/nav/lang-es.svg)](rest-nasal-slide.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/rest-nasal-slide.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/rest-nasal-slide.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[「me」の強弱 / Dynamics of me / Intensidad de me / me 的力度](me-recovery.md)

[Example](../../../../../../examples/sdk/offline-singing/check_rest_nasal_slide.py) · [休符後の音程 / Pitch after rests / Altura tras pausas / 休止后的音高](nasal-core.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Level](na-attack.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_rest_nasal_slide.py rest-na-demo
~~~

~~~text
--rest-nasal-slide requires --nasal-slide --rest-dynamics
rest-na.ostf · 125 BPM · 48 kHz · /na/ × 7
rest (ms)             —       20       40      60       80     100    120
relative semitones    0        4        0      −3        0       5      0
glottal cents relative to target
/n/    1 frame        0   −72.35   +64.83  +39.10   −21.24   −8.38      0
/n/   30 ms           0   −36.18   +32.41  +19.55   −10.62   −4.19      0
/a/    0 ms           0        0        0       0        0       0      0
PCM /a/ 40…90 ms      |error| < 0.1 cent (28 notes)
compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
RMS matched · off 1.97 s | silence 0.50 s | on 1.97 s
~~~

<a id="ja"></a>
## 日本語

新規フォルダに出力する比較WAVで、2音目の上行と3音目の下行を聴き比べる。休符は無音のまま、次の /n/ または /m/ の出だしを前の音に最大95セント近づけ、90ミリ秒以内に母音の目標音高に着く。同一フレーズで直前の母音がノート末尾にそろい、休符が0より長く120ミリ秒未満、音程差が1オクターブ以内、両音にピッチカーブがない場合に限る。表の上段は声帯音源の位相から算出した。PCMは母音の周期から別に推定した。今回の音声は /na/ のみで、聴感は未評価。

<a id="en"></a>
## English

Compare the rise and fall on notes two and three. Silence stays intact. A pre-note /n/ or /m/ starts up to 95 cents toward the previous pitch and settles within 90 ms. This requires the previous vowel to end at note-off, a same-phrase rest above 0 and below 120 ms, at most an octave and no pitch curves on either note. The table separates glottal phase measurements from PCM vowel period estimates. Only /na/ was rendered here. Listening is pending.

<a id="es"></a>
## Español

Compare el ascenso y descenso en las notas dos y tres. Se conserva el silencio. La /n/ o /m/ anticipada comienza hasta 95 cents hacia la altura anterior y se estabiliza en 90 ms como máximo. La vocal previa debe terminar con la nota, dentro de la misma frase, con pausa mayor que 0 y menor que 120 ms, salto máximo de una octava y sin curvas de altura en ambas notas. La tabla distingue la fase glótica del período de la vocal en PCM. Solo se probó /na/. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

比较第二、三个音的上行与下行。休止保持静音。先行的 /n/ 或 /m/ 起音向前一音偏移最多 95 音分，在 90 毫秒内到达目标音高。仅适用于同一乐句、前一元音与音符同时结束、休止大于 0 且小于 120 毫秒、音程不超过八度、两音均无音高曲线的情况。表中分别列出声门相位测量和 PCM 元音周期估计。本次只合成了 /na/，尚未进行听感评价。
