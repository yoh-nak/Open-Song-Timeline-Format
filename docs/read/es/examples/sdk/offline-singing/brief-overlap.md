# Offline singing 0.2 · --vowel-blend --short-vowels --brief-overlap

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/brief-overlap.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/brief-overlap.md) [![Español](../../../../../images/nav/lang-es.svg)](brief-overlap.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/brief-overlap.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/brief-overlap.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_brief_overlap.py) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Level](vowel-level.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「雨」の y を50 msに縮め、「est」の ɛ へつなぎます。休符の後と、前の i を延ばした場合で、同じ歌手の主旋律を聴き比べます。各組の実効値をそろえました。--brief-overlap は --short-vowels が必要です。十分な発声周期があれば、この例の重なりを30 msから15 msに短縮します。休符をまたいだり、指定されたピッチカーブを変更したりしません。

表は試聴曲とは別の短い試験で測った音量の行き戻りです。五音高の平均は両歌手で減りました。compact-wide の連続発声で MIDI 65 は2.58から2.64 dBに増え、MIDI 57 は両歌手で変化なし。自然さは未評価です。

<a id="en"></a>
## English

Compare a 50 ms y before ɛ after silence and after a sustained i. Each pair of leads is RMS matched. --brief-overlap requires --short-vowels. With enough voiced cycles, the overlap in this example shrinks from 30 ms to 15 ms. Gaps and authored pitch curves bypass the new timing.

The table shows mean level reversal over five pitches in separate short probes. Both singers improved on average. Connected compact-wide at MIDI 65 rose from 2.58 to 2.64 dB. MIDI 57 was unchanged for both singers. Naturalness remains unrated.

<a id="es"></a>
## Español

Compare una y de 50 ms antes de ɛ tras una pausa o una i sostenida. Cada par de melodías tiene el mismo nivel eficaz global. --brief-overlap requiere --short-vowels. Con suficientes ciclos de voz, el solapamiento pasa de 30 a 15 ms en este ejemplo. Se respetan las pausas y las curvas de tono explícitas.

La tabla muestra la oscilación media del nivel en cinco alturas en pruebas cortas independientes. El promedio disminuyó en ambas voces. En compact-wide con enlace, MIDI 65 pasó de 2,58 a 2,64 dB. MIDI 57 no cambió en ninguna voz. Falta evaluar la naturalidad.

<a id="zh"></a>
## 简体中文

比较休止后和延长 i 后的 50 ms 元音 y 如何过渡到 ɛ。每组主旋律已匹配整体有效值。--brief-overlap 需要 --short-vowels。发声周期足够时，本例的重叠时间从 30 ms 缩短为 15 ms。遇到间隔或指定音高曲线时保留原有时序。

下表是独立短片段在五个音高上的平均音量往返波动。两位歌手的平均值均下降。compact-wide 连唱时，MIDI 65 从 2.58 升至 2.64 dB。两位歌手在 MIDI 57 均无变化。自然度尚未听评。

```text
48 kHz · y 50 ms → ɛ 100 ms · ɛ MIDI 57 / 62 / 65 / 69 / 72
dB                    extended          compact-wide
     y → ɛ            2.51 → 1.44       3.11 → 2.09
i → y → ɛ             2.85 → 1.91       3.12 → 2.25

OSTF · y [201600,204000) → ɛ [204000,252000)
     y → ɛ   extended-long.wav               → extended.wav
     y → ɛ   compact-wide-alternate-long.wav → compact-wide-alternate.wav
i → y → ɛ    extended-alternate-long.wav     → extended-alternate.wav
i → y → ɛ    compact-wide-long.wav           → compact-wide.wav
```

```sh
PYTHONPATH=sdk/python/src python examples/sdk/offline-singing/check_brief_overlap.py brief-output
```

```powershell
$env:PYTHONPATH="sdk/python/src"
python examples/sdk/offline-singing/check_brief_overlap.py brief-output
```
