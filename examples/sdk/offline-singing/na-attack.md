# OSTF 6.0.0 · offline-singing/0.2 · --na-attack

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](check_na_attack.py) · [Engine](continuous.py) · [Score](wave-lines.md) · [Index](README.md)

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
rest      ≤ 80 ms → 0%     ≥ 100 ms → 100% (also song start)
duration  ≤ 30 ms → 0%     ≥ 50 ms → 100%
Δ dB = RMS(/a/ 10…90 ms) − RMS(/n/ 10 ms…end−15 ms), before WAV matching
                 line 1           line 2
compact lead    −0.16 → 2.01     −0.14 → 1.90
compact lower    0.16 → 2.30      0.49 → 2.53
extended lead    0.18 → 2.35      0.19 → 2.22
extended lower   0.09 → 2.23      0.44 → 2.48
~~~
