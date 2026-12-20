# Offline singing 0.2 · --reattack EVENT_ID

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/reattack.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/reattack.md) [![Español](../../../../../images/nav/lang-es.svg)](reattack.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/reattack.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/reattack.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_reattack.py) · [Vowel entry](vowel-entry.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「ああ、あまい」の2つ目の「あ」を、実効値をそろえた connected.wav と repeat.wav で比較できます。主旋律に --reattack a.lead.1 を指定すると、声を止めずに境界の前後だけ音量を下げます。図は音量調整前の差です。聞き分けやすさは未試聴です。

歌い直す側の音素IDを声部ごとに指定します。複数回指定できます。各100ミリ秒以上の同じ IPA 母音が別々の歌詞単位とノートに属し、音素とノートの境界が一致する場合に有効です。該当しない指定は無視します。スコアへの書き込みはありません。

<a id="en"></a>
## English

Compare the second a in ああ、あまい on RMS-matched connected.wav and repeat.wav. The lead uses --reattack a.lead.1 to reduce level briefly without stopping voicing. The chart shows raw differences before matching. Listening evaluation is pending.

Pass the incoming event ID per voice. The option is repeatable. Identical IPA vowels must each last at least 100 ms, belong to distinct lyric units and notes, and meet at the note boundary. Ineligible IDs have no effect. The score stays unchanged.

<a id="es"></a>
## Español

Compare la segunda a de ああ、あまい en connected.wav y repeat.wav con el nivel RMS igualado. La voz principal usa --reattack a.lead.1 para bajar el nivel sin cortar la voz. La figura muestra diferencias antes de igualar niveles. Falta la evaluación auditiva.

Indique el ID del evento entrante por voz. Puede repetir la opción. Las vocales idénticas del AFI deben durar al menos 100 ms cada una, pertenecer a unidades de letra y notas distintas y coincidir en el límite de las notas. Se omiten los ID no válidos. El archivo original se conserva.

<a id="zh"></a>
## 简体中文

对比均方根电平一致的 connected.wav 和 repeat.wav 中「ああ、あまい」的第二个 a。主声部用 --reattack a.lead.1 在保持发声的同时短暂降低音量。图中为调整电平前的差值。尚未听评。

按声部指定后一个音素事件的 ID，可多次指定。相同的 IPA 元音各至少持续 100 毫秒，分属不同歌词单元和音符，在音符边界相接时才生效。不符合条件的 ID 会被忽略。原文件保持不变。

### 48 kHz · frame 60000 · Δ RMS (repeat / connected) · 4 ms

```text
ms   −24    −12     −4      0     +8    +16    +28
dB  −0.13  −3.96  −8.11  −8.28  −5.36  −2.29  −0.07
     █       ▅      ▁      ▁      ▃      ▆      █
```

### PowerShell · amai.ostf → connected.wav / repeat.wav / repeat/mix.wav / measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_reattack.py $r
```

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · --glottal --phrase-dynamics --vowel-entry --reattack a.lead.1 · glottal-repeat-state-le/1
