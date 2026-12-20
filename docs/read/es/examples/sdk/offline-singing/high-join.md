# Offline singing 0.2 · --glottal --legato --high-vowels --high-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/high-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/high-join.md) [![Español](../../../../../images/nav/lang-es.svg)](high-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/high-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/high-join.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_high_join.py) · [High vowels](high-vowels.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「み」を3音に伸ばします。extended-control.wav と extended.wav は同じ高さ、extended-step.wav と extended-moving.wav は上行と下行の比較です。各組の主旋律は実効値をそろえています。compact でも同じ比較ができます。

同じ歌詞単位の同じ母音が途切れず、両側が100ミリ秒以上で高音補正の対象なら、同音またはレガートの境界で共鳴を引き継ぎます。ピッチカーブや歌い直しの指定を優先します。図は音量調整前の境界で測った次の音の基音レベルです。ビブラートなしの同音試験では、1音と3音の主旋律が全サンプルで一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Hold み across three notes. Compare extended-control.wav and extended.wav at one pitch, then extended-step.wav and extended-moving.wav for rising and falling intervals. Each pair has RMS-matched leads. The same pairs are available for compact.

Carry resonance across equal pitches or legato transitions for one continuous vowel in the same lyric unit when both phones qualify for high-register support and last at least 100 ms. Pitch curves and reattacks take precedence. The chart measures the incoming fundamental at the boundary before matching. Without vibrato the equal-pitch lead matched one held note sample for sample. Listening remains untested.

<a id="es"></a>
## Español

Sostenga み durante tres notas. Compare extended-control.wav con extended.wav a la misma altura y extended-step.wav con extended-moving.wav en el ascenso y descenso. Cada par tiene el mismo nivel RMS. También hay muestras de compact.

La resonancia continúa entre notas iguales o ligadas si la misma vocal de una unidad de letra se mantiene sin pausa y ambos segmentos admiten el refuerzo de agudos y duran al menos 100 ms. Las curvas de tono y los nuevos ataques tienen prioridad. El gráfico mide la fundamental entrante en el límite antes de igualar el nivel. Sin vibrato, las tres notas iguales coincidieron muestra por muestra con una nota sostenida. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

将「み」延长到三个音符。同音高对比 extended-control.wav 和 extended.wav，上行和下行对比 extended-step.wav 和 extended-moving.wav。每组主唱的 RMS 已对齐。compact 也提供相同的对比。

同一歌词单元的同一个元音连续发声，两段都符合高音补偿条件且各持续至少 100 毫秒时，同音高或连唱过渡会保留共振。音高曲线和重新起音指令优先。下图为音量对齐前在交界处测得的下一个音符的基频电平。关闭颤音时，三个同音高音符的主唱与一个长音逐采样一致。尚未进行听感评价。

### 120 → 60 BPM · 48 kHz · Hann 20 ms · H1 (dBFS) · control → join

```text
MIDI          profile      frame 60000        frame 108000
79 79 79      extended    -34.62 → -14.20    -34.68 → -14.25
              compact     -36.95 → -14.27    -36.98 → -14.31
75 79 75      extended    -35.07 → -13.90    -29.46 → -15.85
              compact     -36.14 → -13.16    -25.99 → -18.93
```

### PowerShell · single.ostf / split.ostf / moving.ostf + mi.json → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_high_join.py $r
```
