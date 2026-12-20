# Offline singing 0.2 · Two held vowels and offline-mix/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/held-duet.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/held-duet.md) [![Español](../../../../../images/nav/lang-es.svg)](held-duet.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/held-duet.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/held-duet.md)

[Español](#es)


[声部別の終端と余韻 / Voice endings / Final de cada voz / 分声部尾音](voice-ends.md)

[WAV開始位置の固定 / Fixed WAV start / Inicio fijo / 固定起点](origin.md)

[三声の並べ替え / Three voices / Tres voces / 三声部](trio.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Score](../../../../../../examples/sdk/offline-singing/held-duet.ostf) · [IPA choices](../../../../../../examples/sdk/offline-singing/duet.json) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Comparison](../../../../../../examples/sdk/offline-singing/check_duet.py) · [Index](README.md)

<a id="ja"></a>
## 日本語

主旋律は先行子音 s のあとに ɑ を3音、下声は少し遅れて a を2音伸ばします。最初の音の途中で120から60 BPMに変わります。下図の数値は曲頭からのフレームです。DAWでは両声部とミックスのWAV先頭を **21000** に置きます。下声の発音開始までの9000フレームはWAVに含まれます。

実験用ホストで `--mix` を付けると、声部別WAVに加えて mix.wav と配置情報 mix.json を保存します。エンジンの遅延は補正済みです。短い声部の終了後はゼロを足し、最後まで同じ声部数で割って小数点以下を負の方向に丸めます。`--inspect --mix` では予定範囲 mixPcm のみを追加し、ファイルは書きません。

<a id="en"></a>
## English

The lead sings s then ɑ across three notes. The lower voice enters later with a across two notes. Tempo changes from 120 to 60 BPM inside the first note. All diagram positions are absolute song frames. Place all WAVs at **21000**. The lower file already contains 9000 frames before its first sound.

The experimental host adds mix.wav and mix.json only with `--mix`. Latency is already removed. Sum signed samples with zero extension, divide by the original number of voices and round toward negative infinity throughout. `--inspect --mix` adds mixPcm per voice without writing files.

<a id="es"></a>
## Español

La voz principal canta s y sostiene ɑ durante tres notas. La segunda entra después y sostiene a durante dos. El tempo cambia de 120 a 60 BPM en la primera nota. Coloque todos los WAV en el fotograma **21000** de la canción. La segunda voz ya contiene 9000 fotogramas iniciales de silencio.

Con `--mix`, el anfitrión experimental añade mix.wav y mix.json. La latencia ya está compensada. Se completa la pista corta con ceros y se divide la suma por el número original de voces, redondeando hacia abajo. `--inspect --mix` indica mixPcm sin escribir archivos.

<a id="zh"></a>
## 简体中文

主声部先发 s，再跨三个音符延长 ɑ。低声部稍后进入，跨两个音符延长 a。第一音内速度从 120 变为 60 BPM。图中使用歌曲绝对帧。所有 WAV 均放在第 **21000** 帧，低声部文件已含开头的 9000 帧静音。

实验宿主使用 `--mix` 时另存 mix.wav 和 mix.json。延迟已补偿。较短声部结束后补零，总和始终除以原声部数并向下取整。`--inspect --mix` 只增加预计范围 mixPcm，不写文件。

### 48 kHz · Python + Node.js

```text
frame    21000  24000  30000  36000  60000  84000  108000  156000
BPM      120 ─────────────────60 ───────────────────────────────►
lead     [ s   )[ ɑ                  | ɑ           | ɑ     ) +480
lower                  [ a                  | a            ) +960
```

| WAV | Start | Frames | End (exclusive) |
|---|---:|---:|---:|
| 0.wav · [extended](../../../../../../examples/sdk/offline-singing/continuous.py) | 21000 | 135480 | 156480 |
| 1.wav · [harmonic](../../../../../../examples/sdk/offline-singing/harmonic.mjs) | 21000 | 135960 | 156960 |
| mix.wav | 21000 | 135960 | 156960 |

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_duet.py" duet-demo
python "$d/negotiate.py" --strict --mix --hold voice.lead sustain --hold voice.lower a.lower --ipa-choices "$d/duet.json" "$d/held-duet.ostf" both-demo python "$d/continuous.py" --singer extended
```

Use new directories. The first command renders the two-engine comparison in duet-demo/mixed and a lower-note edit in duet-demo/edited. The second uses extended on both voices, so both tails are 480 frames.

### mix.json · offline-mix/1

The host sidecar contains file, sourceSha256, pcm (startFrame, frameCount, rateHz, channels, format), bodyFrameCount, divisor and stems. Each stem lists file, voiceId, requestId, engineId, frameCount and timing. All stems share pcm.startFrame and the body clock. frameCount includes the retained tail. Never add latencyFrames or lookaheadFrames to the placement. Mismatched body clocks, request IDs or sample lengths fail before writing. The example supports 1–8 aligned mono s16le voices at 48 kHz. It adds no score or engine fields.

2声で全サンプルと差分合成を検証。自然さとリアルタイム性能は未評価です。

Two voices checked sample by sample, including an incremental edit. Naturalness and real-time performance are untested.

Se comprobaron dos voces muestra por muestra y una edición parcial. No se evaluaron naturalidad ni tiempo real.

已逐样本核对两个声部并验证局部编辑。未评估自然度或实时性能。
