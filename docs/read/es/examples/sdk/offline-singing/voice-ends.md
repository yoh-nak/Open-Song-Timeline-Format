# Offline singing 0.2 · Voice endings · offline-mix/2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voice-ends.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voice-ends.md) [![Español](../../../../../images/nav/lang-es.svg)](voice-ends.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voice-ends.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voice-ends.md)

[Español](#es)


[語尾の音高 / Pitch after note-off / Altura al final / 尾音音高](coda.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_voice_ends.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Projection](../../../../../../sdk/python/src/ostf_sdk/_offline_singing.py) · [Reuse](../../../../../../examples/sdk/offline-singing/reuse.py) · [Fixed origin](origin.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

五声目だけが次の拍まで伸びるとき、先に歌い終える四声の余韻を残すには `--voice-ends` を指定します。WAVの開始位置は共通です。各声部で最後のノートと最後の音素のうち遅い方を合成本体の終端にし、エンジンが返す余韻をそこから収録します。ノートより早く音素が終わる場合にエンジンがどんな音を出すかはエンジン側の処理に依存します。

`--mix` 併用時は mix.json に offline-mix/2 を出力します。各声部の bodyFrameCount は本体長、frameCount は余韻込みの長さです。各WAVは pcm.startFrame に置きます。ミックスは最も遅く終わるWAVまで続き、終了した声部を無音として全声部数で割ります。指定を省くと従来の共通終端と offline-mix/1 を使います。

<a id="en"></a>
## English

Use `--voice-ends` when a fifth singer sustains into the next beat. Each engine receives a shared origin and its own body ending at the later of the last note and last phoneme. Its advertised tail follows that body. Actual sound when a phoneme ends before its note depends on the engine.

With `--mix`, mix.json uses offline-mix/2. Place every stem at pcm.startFrame. Each stem records bodyFrameCount before the tail and frameCount with it. Mix through the latest WAV end, extending shorter voices with zeros and retaining the original divisor. Omit `--voice-ends` for the existing common end and offline-mix/1.

<a id="es"></a>
## Español

Use `--voice-ends` cuando la quinta voz se prolongue un pulso más. Todas las voces comparten el inicio. Cada cuerpo termina al finalizar la última nota o el último fonema, lo que ocurra después. La cola del motor comienza allí. Si el fonema termina antes que la nota, el sonido depende del motor.

Con `--mix`, mix.json usa offline-mix/2. Coloque cada WAV en pcm.startFrame. Cada voz indica bodyFrameCount sin cola y frameCount con cola. La mezcla dura hasta el final del último WAV. Se añaden ceros a las voces cortas y se mantiene el divisor. Sin `--voice-ends` se conservan el final común y offline-mix/1.

<a id="zh"></a>
## 简体中文

第五声部多唱一拍时，可使用 `--voice-ends` 保留其他声部的尾音。所有 WAV 的起点相同。每个声部以最后一个音符和最后一个音素中较晚的结束位置作为主体终点，再接上引擎返回的尾音。音素早于音符结束时，实际音响取决于引擎。

配合 `--mix` 使用时，mix.json 采用 offline-mix/2。每个 WAV 放在 pcm.startFrame。各声部的 bodyFrameCount 为主体长度，frameCount 包含尾音。混音持续到最晚结束的 WAV，短声部补零，除数保持不变。省略 `--voice-ends` 时仍使用统一终点和 offline-mix/1。

### 48 kHz · 120 → 60 BPM

```text
song frame     18000                 156000                    204000
voices 1,2,4   [ body                ) +480
voice 3        [ body                ) +960
voice 5        [ body                                          ) +480
mix            [                                                    ) 204480
```

| added/mix.json | bodyFrameCount | tailFrames | frameCount | End (exclusive) |
|---|---:|---:|---:|---:|
| middle, lead, early | 138000 | 480 | 138480 | 156480 |
| lower | 138000 | 960 | 138960 | 156960 |
| late | 186000 | 480 | 186480 | 204480 |

The top-level bodyFrameCount is the maximum stem body length. pcm.frameCount is the maximum of the individual sums of body and tail. In overlap/mix.wav the fifth note extends just 5 ticks (250 frames). Its WAV ends at 156730. The lower voice continues alone for 230 frames through the exclusive end at 156960.

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_voice_ends.py" ends-demo
python "$d/negotiate.py" --inspect --mix --voice-ends --start-frame 18000 --strict --hold voice.lead sustain --hold voice.lower a.lower --hold voice.middle a.middle --ipa-choices "$d/duet.json" ends-demo/quintet.ostf preview python "$d/continuous.py" --singer extended
```

Use a new directory. Compare four/mix.wav, added/mix.wav and overlap/mix.wav. The test uses the mixed routes from [the quartet](../../../../../../examples/sdk/offline-singing/check_origin.py). The inspection command uses extended for all five voices, so the lower tail there is 480 frames. Inspect pcm, outputPcm and mixPcm before rendering. The existing 30-second body limit, common clock, engine protocol and score remain unchanged. Reuse requires valid receipts. Unequal body lengths must match the per-voice ends computed from the requests.

五声の合成と波形を検証。6声以上、実DAW、自然さ、実時間処理は未評価です。

Five synthetic voices checked. Six or more voices, DAW integration, naturalness and real-time performance remain untested.

Se comprobaron cinco voces sintéticas. No se evaluaron seis o más voces, integración con DAW, naturalidad ni tiempo real.

已验证五个合成声部。六声部及以上、实际 DAW 集成、自然度及实时性能尚未验证。
