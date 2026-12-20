# OSTF 6.0.0 · offline-singing/0.2 · --phrase-v2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-v2.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-v2.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-v2.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-v2.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-v2.md)

[Español](#es)


[連続母音のレガート / Connected vowels / Vocales ligadas / 连续元音的连唱](phrase-v3.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_phrase_v2.py) · [母音の強弱 / Vowel levels / Nivel de las vocales / 元音强弱](phrase-level.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [v1](phrase-v1.md) · [ma](ma-contrast.md) · [no](linked-no.md) · [Falling no](falling-no.md) · [Breath before rests](breath-tail.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_phrase_v2.py lines-demo
~~~

~~~text
lines-demo/slow/
  song.ostf       mi mano、そのまま → なみのね、me mece → mi mano、さよなら
  new/mix.wav     --phrase-v2
  lead.wav        lead A/B
  lower.wav       lower A/B
  duet.wav        mix A/B

A   --phrase-v1 --glide-j --glide-balance --tap-r --tap-smooth
B   A + --nasal-curve --ma-contrast --linked-no  (= --phrase-v2)
    A → 0.5 s → B     RMS difference < 0.001 dB
~~~

| Folder | Lead / lower | BPM | First PCM frame | Frames incl. tail | Lead Δ5 (dB) | Lower Δ5 (dB) |
|---|---|---|---:|---:|---:|---:|
| lead | extended / compact | 200 → 160 → 120 → 176 → 104 | 12960 | 205740 | 6.64 → 5.25 | 2.64 → 3.74 |
| swap | compact / extended | 200 → 160 → 120 → 176 → 104 | 12960 | 205740 | 6.94 → 4.80 | 2.68 → 3.66 |
| slow | extended / compact | 104 → 84 → 72 → 96 → 66 | 24923 | 360292 | 2.74 → 2.70 | 2.29 → 2.29 |
| slow-swap | compact / extended | 104 → 84 → 72 → 96 → 66 | 24923 | 360292 | 2.60 → 2.57 | 2.35 → 2.35 |

<a id="ja"></a>
## 日本語

この合成例では、設定を一括で使う場合は B の代わりに `--phrase-v2` だけを指定します。v1 との同時指定はできません。音源は 48 kHz モノラルで、末尾の480フレームを含みます。各声部で21音、42音素、3本のピッチカーブを照合しました。子音はノートの96ティック前から始まります。

表の Δ5 は最初の /n/ 内で隣り合う5ミリ秒の区間を0.5ミリ秒刻みで動かしたときの最大音量上昇です。速い設定の下声部では、鼻音に入る段差が4.53→0.51 dB、交替時は4.66→0.35 dBに減りましたが、鼻音内の上昇は急になりました。最後の行の主声部を編集した差分合成は、個別設定による全体合成と一致しました。聴感は未評価です。

<a id="en"></a>
## English

Use `--phrase-v2` alone as shorthand for B in this renderer. The two bundle switches are mutually exclusive. Mono 48 kHz output includes a 480-frame tail. Checks covered 21 notes, 42 phones and three pitch curves per voice. Consonants start 96 ticks before their notes.

Δ5 gives the largest rise between adjacent 5 ms windows stepped by 0.5 ms inside the first /n/. On the faster lower line, the entry step fell from 4.53 to 0.51 dB (4.66 to 0.35 dB after swapping), while the internal rise steepened. An incremental last-line lead edit matched a fresh explicit-flags render. Listening is pending.

<a id="es"></a>
## Español

En este sintetizador, `--phrase-v2` equivale a B. Las dos opciones de conjunto se excluyen mutuamente. La salida mono a 48 kHz incluye una cola de 480 muestras. Se comprobaron 21 notas, 42 fonemas y tres curvas de altura por voz. Las consonantes se adelantan 96 ticks.

Δ5 indica la subida máxima entre ventanas contiguas de 5 ms desplazadas cada 0,5 ms dentro de la primera /n/. En la voz inferior rápida, el salto inicial bajó de 4,53 a 0,51 dB (de 4,66 a 0,35 dB al intercambiar voces), aunque la subida interna fue más brusca. La edición parcial de la última línea principal coincidió con la síntesis completa con opciones explícitas. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

此合成器可单独使用 `--phrase-v2` 代替 B。两个版本的选项互斥。48 kHz 单声道输出包含 480 帧尾音。每个声部核对了 21 个音符、42 个音素和 3 条音高曲线。辅音提前 96 tick 开始。

Δ5 为首个 /n/ 内相邻 5 毫秒窗口的最大音量升幅，步长 0.5 毫秒。较快版本的低声部起始跳变从 4.53 降至 0.51 dB，交换声部后从 4.66 降至 0.35 dB，但鼻音内部的升幅增大。编辑末句主声部后，增量合成与逐项指定参数的完整合成一致。听感尚未评估。
