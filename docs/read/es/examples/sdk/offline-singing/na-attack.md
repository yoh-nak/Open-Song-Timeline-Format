# OSTF 6.0.0 · offline-singing/0.2 · --na-attack

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/na-attack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/na-attack.md) [![Español](../../../../../images/nav/lang-es.svg)](na-attack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/na-attack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/na-attack.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[休符後の音程 / Pitch after rests / Altura tras pausas / 休止后的音高](rest-nasal-slide.md)

[Short rests](../../../../../../examples/sdk/offline-singing/check_short_na.py) · [Example](../../../../../../examples/sdk/offline-singing/check_na_attack.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Score](wave-lines.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_na_attack.py na-demo
~~~

~~~text
48 kHz      /n/       /a/          relative to PCM start
line 1      21600     24000        0.000 → 0.050 s
line 2     120120    123000        2.053 → 2.113 s
compact-lead.wav / compact-duet.wav / extended-lead.wav / extended-duet.wav
original 4.466 s | silence 0.50 s | --na-attack 4.466 s
~~~

<a id="ja"></a>
## 日本語

新規フォルダにスコアと全体のRMSを合わせた比較WAVを出力する。曲頭と240ミリ秒の休符後で「な」の子音から母音への強弱を聴き比べる。/n/ の中ほどを最大2.5 dB抑え、/a/ の直前に元の音量に戻す。聴感は未評価。

<a id="en"></a>
## English

The new folder contains the score and RMS-matched WAV pairs. Compare /na/ at the start and after a 240 ms rest. The middle of /n/ is reduced by up to 2.5 dB, returning to unity before /a/. Listening evaluation is pending.

<a id="es"></a>
## Español

La nueva carpeta contiene el archivo OSTF y pares WAV igualados en RMS. Compare /na/ al inicio y tras una pausa de 240 ms. Se atenúa el centro de /n/ hasta 2,5 dB y se recupera el nivel antes de /a/. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹包含 OSTF 文件和整体 RMS 匹配的 WAV 对比音频。比较开头和休止 240 毫秒后的 /na/。/n/ 中段最多衰减 2.5 dB，在 /a/ 前恢复原音量。尚未进行听感评价。

~~~text
--na-attack requires --nasal-n --rest-entry --nasal-blend
rest      ≤ 40 ms → 0%     ≥ 100 ms → 100% (also song start)
scale     × (1 − nasal_attack / 3 dB)
duration  ≤ 30 ms → 0%     ≥ 50 ms → 100%
Δ dB = RMS(/a/ 10…90 ms) − RMS(/n/ 10 ms…end−15 ms), before WAV matching
                 line 1           line 2
compact lead    −0.16 → 2.01     −0.14 → 1.90
compact lower    0.16 → 2.30      0.49 → 2.53
extended lead    0.18 → 2.35      0.19 → 2.22
extended lower   0.09 → 2.23      0.44 → 2.48
~~~

## 短い休符 / Short rests / Pausas breves / 短休止

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_short_na.py short-na-demo
~~~

~~~text
short-na.ostf · 125 BPM · 48 kHz · na × 7
rest (ms)          —    120    120    120    120     80     90
/n/ (ms)          30     35     40     45     50     40     40
Δ dB = RMS(/a/ 10…90 ms) − RMS(/n/ 6 ms…end−10 ms)
compact lead    0.99   1.15   1.38   1.76   1.89   1.07   1.15
compact lower   1.65   1.31   1.49   2.03   2.47   1.19   1.27
extended lead   1.34   1.52   1.77   2.10   2.24   1.47   1.55
extended lower  1.50   1.20   1.54   2.01   2.47   1.24   1.32
~~~

比較WAVの最後の2音を前半（無効）と後半（有効）で聴き比べる。naattack2 は40〜100 msの休符で補正を徐々に増やし、既存の鼻音補正分を差し引く。旧版の開始点は80 ms。再合成時は新しいエンジンIDを使う。

Compare the last two notes in each half of the WAV (off, then on). The naattack2 engine ID replaces naattack. The ramp now starts at 40 ms instead of 80 ms, reaches full strength at 100 ms and accounts for existing nasal attenuation.

Compare las dos últimas notas de cada mitad del WAV (sin ajuste y con él). El identificador naattack2 sustituye a naattack. La transición empieza a los 40 ms en lugar de 80 ms, llega al máximo a los 100 ms y descuenta la atenuación nasal existente.

比较 WAV 前后两段的最后两个音（先关闭，后开启）。引擎标识由 naattack 更新为 naattack2。渐变起点从 80 毫秒提前到 40 毫秒，在 100 毫秒达到最大值，并扣除已有的鼻音衰减。
