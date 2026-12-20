# OSTF 6.0.0 · offline-singing/0.2 · --phrase-ends

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/staggered-preview.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/staggered-preview.md) [![Español](../../../../../images/nav/lang-es.svg)](staggered-preview.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/staggered-preview.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/staggered-preview.md)

[Español](#es)


[弾き音の開放 / Tap release / Apertura de la vibrante simple / 闪音释放](tap-release.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Preview](../../../../../../examples/sdk/offline-singing/duet_preview.py) · [Test](../../../../../../examples/sdk/offline-singing/check_staggered_preview.py) · [Vowels](vowel-preview.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_staggered_preview.py staggered-demo
python examples/sdk/offline-singing/duet_preview.py staggered-demo/full --phrase-ends
~~~

~~~text
full.ostf · ああ、ひゅうとそらへとびたい。Toca «Pira», Ana
48 kHz · PCM start 24000 · 120 → 100 → 80 BPM
                 と /t/     To /t/    ra /ɾ/   (frame)
lead             45600     143520    166200
lower            46800     142080    164400
Δ ms               +25        −30     −37.5

comparison.wav · RMS
0   vowels.wav       4.36    4.86    phrases.wav       9.22 s
├── と ───── い ───────┤      ├── と ───── い ─────────┤
  0.78–0.90  2.25–2.37          5.64–5.76  7.11–7.23

releases.json · Δ dB vs mix.wav · 20 ms RMS
                     −120    −100     −80     −60     −40    −20 ms
と   vowels.wav       +0.48   +0.56   +2.10   +3.48   +2.22   0.00
い   vowels.wav       +0.89   −0.76   −0.86   −1.71   −0.88   0.00
両方 phrases.wav       0.00    0.00    0.00    0.00    0.00   0.00
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。比較用 WAV は同じ二声を実効値でそろえ、母音限定版、休符前も保護した版の順に収録します。表は音量合わせ前の値です。「い」は先に終わる下声を基準にしました。

--phrase-ends は両声部の音素時刻から空白を別々に検出します。空白の長さに30 msを加え、40〜120 msの範囲で直前の音を保護します。補正はその手前の80 msで徐々に外します。今回の90 msの空白では語尾120 msと子音が元のミックスと一致しました。

下声の /ɾ/ 開始を変更すると主旋律を再利用し、下声を全体合成しました。時刻を維持した /pi/ → /pa/ の編集では両声部とも部分合成でした。どちらも全体合成と PCM、再開状態、試聴ミックスが一致しました。聴感は未評価です。

<a id="en"></a>
## English

Use a new directory. The RMS-matched pair plays the vowel-only preview then the protected one. Values precede matching. The earlier lower release anchors /i/.

--phrase-ends detects gaps separately in both phoneme timelines. It reserves the gap duration plus 30 ms, bounded to 40–120 ms, and eases correction out over the preceding 80 ms. Here the 90 ms gaps preserved 120 ms of release. Consonants also matched the original mix.

Moving the lower tap reused the lead and re-rendered the lower voice. Changing /pi/ to /pa/ at fixed times partially rendered both. PCM, checkpoints and previews matched fresh renders in both cases. No listening ratings.

<a id="es"></a>
## Español

Use una carpeta nueva. El par igualado por RMS presenta primero la versión solo para vocales y luego la protegida. La tabla precede al ajuste. La voz inferior termina antes y sirve de referencia para /i/.

--phrase-ends detecta pausas en cada voz. Reserva la duración de la pausa más 30 ms, entre 40 y 120 ms, y retira la corrección durante los 80 ms anteriores. Las pausas de 90 ms conservaron 120 ms del final y las consonantes coincidieron con la mezcla original.

Al mover la vibrante simple se reutilizó la melodía y se regeneró la voz inferior. El cambio de /pi/ a /pa/ sin mover los límites permitió síntesis parcial en ambas voces. PCM, estados y preescucha coincidieron con la síntesis completa. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请指定新目录。比较音频按 RMS 匹配，先播放仅处理元音的版本，再播放保护句尾的版本。表格为匹配前的数值。/i/ 以先结束的低声部为准。

--phrase-ends 分别检测两个声部的音素间隙。保护时长为间隙加 30 ms，限制在 40 至 120 ms，在此前 80 ms 逐步撤去补偿。此次 90 ms 间隙前的 120 ms 和辅音均与原混音相同。

移动低声部的闪音起点后，主旋律复用，低声部完整合成。保持时间不变，将 /pi/ 改为 /pa/ 时，两个声部均局部合成。两次的 PCM、恢复状态和试听混音均与完整合成一致。尚未进行听感评价。
