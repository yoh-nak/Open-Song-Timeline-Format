# Offline singing 0.2 · --glottal --legato --vibrato --vibrato-join

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/vibrato-join.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/vibrato-join.md) [![Español](../../../../../images/nav/lang-es.svg)](vibrato-join.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/vibrato-join.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/vibrato-join.md)

[Español](#es)


[長母音の揺れ / Evolving vibrato / Vibrato variable / 长元音颤音](evolving-vibrato.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/offline-singing/check_vibrato_join.py) · [High notes](high-join.md) · [Level](vibrato-level.md) · [Index](README.md)

<a id="ja"></a>
## 日本語

「み」を3音に伸ばします。extended-control.wav と extended.wav で同音、extended-step.wav と extended-moving.wav で上行と下行を聞き比べられます。主旋律は組ごとに実効値をそろえました。compact にも同じ組があります。

同じ歌詞単位の同じ母音が連続し、同音またはレガートでつながるとき、全体が600ミリ秒以上なら最初の母音から260ミリ秒後にビブラートが始まります。ピッチカーブと歌い直しの指定を優先します。オフラインで最大600ミリ秒先を参照し、途中再開用に位相と音量補正の状態を保存します。

図は各境界の10〜250ミリ秒後の推定音程の振れ幅です。最初の母音のイベントIDをそろえた同音試験で、1音と3音の主旋律が全サンプル一致しました。自然さは未試聴です。

<a id="en"></a>
## English

Hold み across three notes. Compare extended-control.wav with extended.wav at one pitch, then extended-step.wav with extended-moving.wav for rising and falling intervals. Each lead pair is RMS-matched. The same pairs are available for compact.

For an uninterrupted vowel in one lyric unit, equal or legato notes count toward a shared 600 ms minimum. Vibrato starts 260 ms into the vowel. Pitch curves and reattacks take precedence. This offline option uses up to 600 ms of lookahead and checkpoints phase and level followers.

The chart shows estimated pitch range 10–250 ms after each boundary. With matching first vowel event IDs, the split unison lead matched one long note sample for sample. Listening remains untested.

<a id="es"></a>
## Español

Sostenga み durante tres notas. Compare extended-control.wav con extended.wav a la misma altura y extended-step.wav con extended-moving.wav en el ascenso y descenso. Cada par de voces principales tiene el mismo nivel RMS. También hay pares para compact.

Si una vocal de la misma unidad de letra continúa entre notas iguales o ligadas durante al menos 600 ms, el vibrato comienza a los 260 ms. Las curvas de tono y los nuevos ataques tienen prioridad. Esta opción sin conexión anticipa hasta 600 ms y guarda la fase y el estado del control de nivel.

El gráfico muestra la amplitud de la variación de tono entre 10 y 250 ms después de cada límite. Al igualar el identificador del primer evento vocálico, las tres notas iguales coincidieron muestra por muestra con una nota larga. Falta la evaluación auditiva.

<a id="zh"></a>
## 简体中文

将「み」延长到三个音符。同音高对比 extended-control.wav 和 extended.wav，上行和下行对比 extended-step.wav 和 extended-moving.wav。每组主唱的 RMS 已对齐。compact 也有相同的对比。

同一歌词单元的同一个元音以相同音高或连唱方式持续至少 600 毫秒时，颤音从元音开始后 260 毫秒起逐渐出现。音高曲线和重新起音指令优先。此离线选项最多前瞻 600 毫秒，并保存相位和电平跟踪状态以便恢复。

图中为每个交界点后 10 至 250 毫秒内的估计音高峰谷差。首个元音事件 ID 相同时，三个同音高音符的主唱与一个长音逐采样一致。尚未进行听感评价。

### 120 → 60 BPM · 48 kHz · max − min (cents) · control → join

```text
MIDI          profile      frame 60000     frame 108000
79 79 79      extended     0.24 → 44.50    0.22 → 44.50
              compact      0.19 → 44.58    0.21 → 44.40
75 79 75      extended     0.23 → 44.33    0.39 → 44.56
              compact      0.20 → 44.43    0.29 → 44.54
```

### PowerShell · single.ostf / split.ostf / moving.ostf + mi.json → WAV + measurements.json

```powershell
$env:PYTHONPATH = "sdk/python/src"
$r = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
python examples/sdk/offline-singing/check_vibrato_join.py $r
```
