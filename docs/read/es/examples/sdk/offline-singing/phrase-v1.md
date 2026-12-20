# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v1.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v1.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v1.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v1.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v1.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_phrase_v1.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_v1.py phrase-demo
~~~

~~~text
phrase.ostf · 120 → 100 → 80 BPM · 48 kHz
なみのね、me mece。なみのね、me mece
compact lead   14 notes  ─────────── 240 ms ───────────
extended lower 14 notes  ───────────  rest  ───────────
PCM start 21600 · 213900 frames + 480 tail
lead.wav / duet.wav · RMS matched
FLAGS 4.466 s | silence 0.500 s | --phrase-v1 4.466 s
/mi/  0.188, 2.319 s              5.154, 7.285 s

/m/ RMS rise in dB · 10–25 ms to 35–50 ms (line 1) or 40–55 ms (line 2)
                     line 1           line 2
compact lead       4.665 → 4.325    5.266 → 3.320
extended lower     2.825 → 3.011    3.505 → 3.038
~~~

[FLAGS](../../../../../../examples/sdk/offline-singing/check_wave_lines.py) + [--na-attack](na-attack.md) + [--rest-nasal-slide](rest-nasal-slide.md) + [--me-recovery](me-recovery.md) + [--mi-recovery](mi-recovery.md) + [--s-sustain](wave-lines.md)

<a id="ja"></a>
## 日本語

新規フォルダにスコアと音量を合わせた比較WAVを出力する。前半は既存の FLAGS、後半は上記5項目も含む --phrase-v1。接続例 continuous.py のエンジン引数に指定できる。シンガーは別に選ぶ。表は音量合わせ前の値。1行目の下声では音量上昇が0.186 dB増えた。音程移行を有効にして短い「み」の補正だけを外すと3.076 dBだった。母音の周期推定誤差は28音で最大0.227セント。聴感は未評価。

<a id="en"></a>
## English

The new folder contains the score and RMS-matched pairs. The first half uses FLAGS. The second adds the five controls above via --phrase-v1 on continuous.py. Select the singer separately. Before matching, the first lower /mi/ rose 0.186 dB more than the baseline. Keeping pitch slides and disabling only mi recovery gave 3.076 dB. The largest vowel period error across 28 notes was 0.227 cent. Listening is pending.

<a id="es"></a>
## Español

La nueva carpeta contiene el archivo OSTF y pares igualados en RMS. La primera mitad usa FLAGS. La segunda añade los cinco controles anteriores con --phrase-v1 en continuous.py. La voz se elige aparte. Antes de igualar los niveles, la subida del primer /mi/ grave aumentó 0,186 dB. Al mantener el deslizamiento y desactivar solo la corrección de mi, fue de 3,076 dB. El error máximo de altura en 28 vocales fue de 0,227 cents. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

新文件夹包含 OSTF 文件和 RMS 匹配的对比音频。前半段使用 FLAGS，后半段通过 continuous.py 的 --phrase-v1 加入上述五项处理。歌手单独选择。匹配音量前，低声部第一个 /mi/ 的音量升幅比基准多 0.186 dB。保留滑音、仅关闭 mi 补偿时为 3.076 dB。28 个元音的最大音高估计误差为 0.227 音分。尚未进行听感评价。
