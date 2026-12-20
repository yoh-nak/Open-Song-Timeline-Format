# OSTF 6.0.0 · offline-singing/0.2 · --tap-approach

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/repeated-taps.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/repeated-taps.md) [![Español](../../../../../images/nav/lang-es.svg)](repeated-taps.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/repeated-taps.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/repeated-taps.md)

[Español](#es)


[瑠璃いろの mar · 歌声切替 / Voice switch / Cambio de voz / 切换歌声](ruri.md)

[歌い出しの弾き音 / Tap entries / Vibrante inicial / 起始闪音](tap-entry.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_repeated_taps.py) · [Renderer](../../../../../../examples/sdk/offline-singing/continuous.py) · [Release](tap-release.md) · [Short taps](short-tap.md) · [Index](README.md)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_repeated_taps.py repeated-demo
~~~

~~~text
repeat.ostf · ららららら · 120 → 60 BPM · 48 kHz · PCM start 22600
extended.wav / compact-wide.wav / duet.wav · RMS
0      base       1.414      1.914    --tap-approach    3.328 s
├─ E4 A4 G4 E4 D4 ──┤         ├─ E4 A4 G4 E4 D4 ─────────┤
         ↑ 0.383 s                    ↑ 2.298 s  (/ɾ/)

           /a/                      /ɾ/
−32 ms             −16      −8      0    +4 ms
├────── R ──────────┤        ├── P ──┤
                    └──── gain ──────┴────┘

results.json · RMS(P) − RMS(R) · dB
start frame        35400          41000          46800          53200
extended        0.79 → 0.79    2.90 → 1.32   −1.75 → −1.75   0.52 → 0.52
compact-wide    1.73 → 1.23    1.44 → 1.31    0.98 → 0.98    0.53 → 0.53
~~~

<a id="ja"></a>
## 日本語

新規フォルダーを指定します。各 WAV は従来版、0.5秒の無音、補正版の順です。表は各声部の元の音声から測った、直前の母音内での音量変化です。最初の「ら」には先行母音がないため、2〜5音目を比較します。

--tap-approach は --glottal --tap-r --tap-smooth と併用します。1 dBを超える上昇に対し、母音末尾16 msから最大2.5 dB抑え、弾き音の最初の4 ms以内で戻します。先読みは768フレーム増え、再開状態に補正量を0.01 dB単位で1バイト追加します。4音目を E4 から F♯4 に変えた部分合成と全体合成は一致しました。聴感は未評価です。

<a id="en"></a>
## English

Use a new directory. WAVs play the original, 0.5 s of silence and the revision. The table measures the rise within the preceding vowel on each stem. Only taps 2–5 have a preceding vowel.

--tap-approach requires --glottal --tap-r --tap-smooth. A rise above 1 dB can trigger up to 2.5 dB attenuation over the last 16 ms, easing back within the first 4 ms of the tap. Lookahead grows by 768 frames. One checkpoint byte stores hundredths of a dB. Editing note four from E4 to F♯4 matched a fresh render. No listening ratings.

<a id="es"></a>
## Español

Use una carpeta nueva. Cada WAV contiene el original, 0,5 s de silencio y la revisión. La tabla mide el cambio de nivel dentro de la vocal anterior en cada pista. Solo las sílabas 2–5 tienen vocal previa.

--tap-approach requiere --glottal --tap-r --tap-smooth. Si la subida supera 1 dB se atenúan hasta 2,5 dB los últimos 16 ms. El nivel se recupera en los primeros 4 ms de la vibrante. Se añaden 768 fotogramas de anticipación y un byte de estado en centésimas de dB. La edición de la cuarta nota de E4 a F♯4 coincidió con la síntesis completa. Sin evaluación auditiva.

<a id="zh"></a>
## 简体中文

请使用新目录。每个 WAV 依次播放原版、0.5 秒静音和修订版。表中是各分轨前一个元音内部的电平变化，只有第 2 至 5 个音节有前置元音。

--tap-approach 需要 --glottal --tap-r --tap-smooth。电平升幅超过 1 dB 时，元音末尾 16 ms 最多衰减 2.5 dB，在闪音开始后 4 ms 内恢复。前瞻增加 768 帧，恢复状态增加 1 字节，以 0.01 dB 为单位保存衰减量。第四音从 E4 改为 F♯4 后，局部合成与完整合成一致。尚未进行听感评价。
