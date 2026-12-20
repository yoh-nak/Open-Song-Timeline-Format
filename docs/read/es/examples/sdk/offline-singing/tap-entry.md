# OSTF 6.0.0 · offline-singing/0.2 · --tap-entry

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/tap-entry.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/tap-entry.md) [![Español](../../../../../images/nav/lang-es.svg)](tap-entry.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/tap-entry.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/tap-entry.md)

[Español](#es)


[瑠璃いろの mar · 歌声切替 / Voice switch / Cambio de voz / 切换歌声](ruri.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Example](../../../../../../examples/sdk/offline-singing/check_tap_entry.py) · [Tap release](tap-release.md) · [Repeated taps](repeated-taps.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_tap_entry.py entry-demo
~~~

~~~text
entry.ostf · ららららら · 120 → 60 BPM · 48 kHz
frame    19800    24000      30000   31800    36000
         ├─ /ɾ/ ──┼── /a/ ─────┤     ├─ /ɾ/ ──┼── /a/ …
           87.5 ms             37.5 ms  87.5 ms
extended.wav / compact-wide.wav / duet.wav · RMS
0                 1.4725   1.9725                3.445 s
├── base ────────────┤      ├── --tap-entry ────────┤
↑     ↑                     ↑     ↑
0     0.250                 1.9725 2.2225

results.json · RMS dBFS · first 59.5 ms of /ɾ/
                     19800                   31800
extended          −15.22 → −19.55        −12.93 → −19.92
compact-wide      −14.34 → −19.75        −13.83 → −20.01
~~~

<a id="ja"></a>
## 日本語

新しい出力先を指定します。各 WAV は実効値をそろえた従来版と補正版です。最初の「ら」と短い休符後の「ら」を比較します。表は音量合わせ前の測定です。

--tap-entry は --glottal --tap-r --tap-smooth --tap-release と併用します。声道の再開状態から歌い出しを判定し、後続母音に比べて強い閉鎖前の声と開放音を抑えます。22 ms 以下と150 ms 以上の弾き音は対象外です。先読みが6720フレーム増えます。今回の二声では閉鎖中央と後続母音の波形、最終音の編集後の部分合成と全体合成の一致を確認しました。聴感は未評価です。

<a id="en"></a>
## English

Choose a new directory. Each RMS-matched WAV plays the baseline then the revision. Listen to the first /ɾa/ and the one after the short rest. The table uses original stem levels.

--tap-entry requires --glottal --tap-r --tap-smooth --tap-release. A reset vocal tract identifies fresh entries. The following vowel guides attenuation of loud pre-contact voicing and release. Taps of 22 ms or less and 150 ms or more are excluded. Lookahead increases by 6720 frames. The closure centre and vowel PCM matched the baseline in this duet. A final note edit matched a fresh render. No listening ratings.

<a id="es"></a>
## Español

Use una carpeta nueva. Cada WAV igualado por RMS reproduce la versión original y la revisada. Compare el primer /ɾa/ y el que sigue a la pausa. La tabla usa los niveles originales.

--tap-entry requiere --glottal --tap-r --tap-smooth --tap-release. El estado inicial del tracto vocal identifica la entrada. La vocal siguiente sirve de referencia para atenuar la voz previa al contacto y la apertura. Se excluyen duraciones de hasta 22 ms y desde 150 ms. Se añaden 6720 fotogramas de anticipación. En este dúo se conservó el PCM del centro del cierre y de las vocales. La edición de la última nota coincidió con la síntesis completa. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录。每个 WAV 按 RMS 匹配，先播放原版，再播放修订版。请比较第一个 /ɾa/ 和短暂停顿后的 /ɾa/。表中为匹配前的分轨电平。

--tap-entry 需要 --glottal --tap-r --tap-smooth --tap-release。根据声道的重置状态识别起音，以后续元音为参照，减弱接触前过强的发声和释放音。不处理时长不超过 22 ms 或达到 150 ms 的闪音。前瞻增加 6720 帧。本次二声部测试保留了闭合中段和后续元音的 PCM。末音编辑后的局部合成与完整合成一致。尚未进行听感评价。
