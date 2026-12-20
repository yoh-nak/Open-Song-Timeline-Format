# Offline singing 0.2 · WAV start frame

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/origin.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/origin.md) [![Español](../../../../../images/nav/lang-es.svg)](origin.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/origin.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/origin.md)

[Español](#es)


[声部別の終端と余韻 / Voice endings / Final de cada voz / 分声部尾音](voice-ends.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Example](../../../../../../examples/sdk/offline-singing/check_origin.py) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Projection](../../../../../../sdk/python/src/ostf_sdk/_offline_singing.py) · [Reuse](trio.md) · [Mix](held-duet.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

声部を増減してもDAW上のWAVの先頭を動かしたくないとき、最初の合成から `--start-frame 18000` を指定します。48 kHzでは曲頭から375 msです。四声目の子音 s はこの位置から始まります。三声版では冒頭の3000フレームが無音になります。DAWでは各ファイルの先頭を18000に置き、無音を残します。

省略時は最初のノートまたは音素のうち早い方を使います。指定値は曲頭の0からその位置までの整数です。ノートや子音を切る指定、先頭の無音を含め本体が30秒を超える指定は合成前に拒否します。終端や歌唱時刻は変えません。時間範囲やエンジンが変われば再合成します。

<a id="en"></a>
## English

To keep WAVs at the same DAW position as voices enter or leave, use `--start-frame 18000` from the first render. This is 375 ms from song zero at 48 kHz. The fourth voice starts its s here. The trio contains 3000 initial silent frames. Place each WAV at 18000 and retain the silence.

Omitting the option uses the earliest note or phoneme. Supply an integer between zero and that frame inclusive. Cropping a note or phone, or exceeding 30 seconds of body including pre-roll, fails before contacting an engine. The end and musical events stay fixed. Changing the body window or engine still requires rendering.

<a id="es"></a>
## Español

Para mantener la posición de los WAV al añadir o quitar voces, use `--start-frame 18000` desde la primera síntesis. A 48 kHz son 375 ms desde el inicio. La cuarta voz comienza su s en ese punto. Conserve los 3000 fotogramas de silencio inicial del trío y coloque cada WAV en 18000.

Por defecto se usa el comienzo de la primera nota o fonema, lo que ocurra antes. Se admite un entero entre cero y ese fotograma, ambos incluidos. Recortar notas o fonemas o superar 30 segundos de cuerpo con el silencio inicial provoca un error previo a la síntesis. El final y los eventos se conservan. Cambiar la ventana o el motor exige volver a sintetizar.

<a id="zh"></a>
## 简体中文

若增减声部时需要保持 WAV 在 DAW 中的位置，请从首次合成起指定 `--start-frame 18000`。在 48 kHz 下，该位置距曲首 375 ms。第四声部的 s 从这里开始。三声部版本开头的 3000 帧为静音。保留静音，将每个文件的起点放在第 18000 帧。

默认采用最早的音符或音素起点。指定值须为零到该帧之间的整数，包含两端。若截断音符或音素，或包含前置静音的主体超过 30 秒，则在调用引擎前拒绝。结束位置和音乐事件不变。更改时间范围或引擎时仍需重新合成。

### 48 kHz · 120 → 60 BPM

```text
song frame       18000     21000     24000      36000        156000    156960
WAV frame            0      3000      6000      18000        138000    138960
lead             | silence | s       | ɑ  .................. | +480
fourth           | s                 | a  .................. | +480
mix              |                   |          60 BPM       | +960    )
```

| check_origin.py | Voices | Start | Body frames | Mix frames | Render requests |
|---|---:|---:|---:|---:|---:|
| auto | 3 | 21000 | 135000 | 135960 | 3 |
| moved | 4 | 18000 | 138000 | 138960 | 4 |
| back | 3 | 21000 | 135000 | 135960 | 3 |
| fixed | 3 | 18000 | 138000 | 138960 | 3 |
| added | 4 | 18000 | 138000 | 138960 | 1 |
| removed | 3 | 18000 | 138000 | 138960 | 0 |

### PowerShell · Python 3.11+ · Node.js

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/check_origin.py" origin-demo
python "$d/negotiate.py" --inspect --mix --start-frame 18000 --strict --hold voice.lead sustain --hold voice.lower a.lower --hold voice.middle a.middle --ipa-choices "$d/duet.json" origin-demo/quartet.ostf preview python "$d/continuous.py" --singer extended
```

Use a new origin-demo directory. Compare fixed/mix.wav and added/mix.wav. The table uses the example's mixed routes, including harmonic on the lower voice. The separate inspection uses extended on all voices, so its longest tail is 480 frames and the mix has 138480 frames. Inspection writes no files.

| --inspect | 日本語 | English | Español | 简体中文 |
|---|---|---|---|---|
| pcm | 共通の本体 | Shared body | Cuerpo común | 公共主体 |
| outputPcm | 余韻を含む声部別WAV | Stem with tail | Voz con cola | 含尾音的声部 |
| mixPcm (--mix) | 最長の余韻を含む全体 | Mix with longest tail | Mezcla con la cola más larga | 含最长尾音的混音 |

Each range is [startFrame, startFrame + frameCount). Latency and lookahead are already accounted for. The experimental host uses the existing engine protocol and score fields.

四声の配置と波形を検証。実DAW、発音の自然さ、実時間動作は未評価です。

Four synthetic voices checked for placement and PCM. DAW integration, naturalness and real-time performance remain untested.

Se verificaron posición y PCM de cuatro voces sintéticas. No se evaluaron integración con DAW, naturalidad ni tiempo real.

已验证四个合成声部的位置和 PCM，未评估实际 DAW 集成、自然度或实时性能。
