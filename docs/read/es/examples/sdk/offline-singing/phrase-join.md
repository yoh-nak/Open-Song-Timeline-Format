# Offline singing 0.2 · --glottal --legato --phrase-dynamics --phrase-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/phrase-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/phrase-join.md) [![Español](../../../../../images/nav/lang-es.svg)](phrase-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/phrase-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/phrase-join.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_phrase_join.py) · [Vibrato](vibrato-join.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「み」を3音に伸ばしたときの強弱を比較できます。同音は extended-control.wav と extended.wav、上行と下行は extended-step.wav と extended-moving.wav です。各組は同じスコアで主旋律の実効値をそろえています。compact にも同じ組があります。

同じ歌詞単位で母音を伸ばすときは、母音全体で一度だけ音量を膨らませます。1.5秒を超える母音は単音でも最初と最後の750ミリ秒で強弱を付けます。語尾の減衰は短い最終ノートをまたいで始まります。ピッチカーブや歌い直しの指定がある境界では区切ります。オフラインで最大1.5秒先を参照します。

図は音量調整前の主旋律の境界を中心に40ミリ秒間の実効値を測った結果です。ビブラートと語尾の息遣いを有効にし、最初の母音IDをそろえた同音試験で、単音と3音の主旋律が全サンプル一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Compare the dynamics of み across three notes. Use extended-control.wav and extended.wav for unison, extended-step.wav and extended-moving.wav for rising and falling pitch. Each lead pair uses one score with matched RMS. The same pairs are available for compact.

One continuous vowel in a lyric unit gets one swell. For holds over 1.5 s, including single notes, the swell rises and falls over the first and last 750 ms. The final fade can begin before a short last note. Pitch curves and reattacks break the run. Offline lookahead is up to 1.5 s.

The chart uses 40 ms RMS centered on each boundary before matching. With vibrato, soft endings and matching initial vowel IDs, the three unison notes matched one held lead sample for sample. Listening remains untested.

<a id="es"></a>
## Español

Compare la dinámica de み en tres notas. Use extended-control.wav y extended.wav al unísono, extended-step.wav y extended-moving.wav en el ascenso y descenso. Cada par comparte la partitura y el nivel RMS. También hay pares para compact.

La vocal continua de una unidad de letra crece y decrece una sola vez. Si supera 1,5 s, incluso en una nota, el aumento y la reducción ocupan los primeros y últimos 750 ms. La atenuación final puede empezar antes de una última nota breve. Las curvas de tono y los nuevos ataques separan los tramos. El proceso sin conexión anticipa hasta 1,5 s.

El gráfico muestra el RMS de 40 ms centrados en cada límite antes del ajuste. Con vibrato, final suave e idéntico identificador de la primera vocal, las tres notas iguales coincidieron muestra por muestra con una nota larga. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

用三个音符延长「み」。同音高对比 extended-control.wav 和 extended.wav，上行和下行对比 extended-step.wav 和 extended-moving.wav。每组主唱使用同一份乐谱，RMS 已对齐。compact 也提供相同的对比。

同一歌词单元中连续的元音只做一次渐强和渐弱。超过 1.5 秒的元音，包括单个长音，分别在开头和结尾的 750 毫秒内渐强和渐弱。尾音衰减可以从最后一个短音符之前开始。音高曲线和重新起音指令会分隔连续段。离线处理最多前瞻 1.5 秒。

下图为音量对齐前以各交界点为中心的 40 毫秒 RMS。启用颤音和柔和收尾且首个元音 ID 相同时，三个同音高音符的主唱与单个长音逐采样一致。尚未进行听感评价。

### 120 → 60 BPM · 48 kHz · RMS (dBFS) · control → join

```text
MIDI          profile      frame 60000        frame 108000
79 79 79      extended    -13.62 → -12.39    -13.77 → -12.55
              compact     -12.37 → -11.16    -13.63 → -12.36
75 79 75      extended    -13.14 → -11.93    -15.08 → -13.79
              compact     -12.54 → -11.32    -14.49 → -13.19
```

### PowerShell · single.ostf / split.ostf / moving.ostf + mi.json → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_phrase_join.py $r
```
