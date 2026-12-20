# Grouped meter · 0.1.0-rc.1

[![English](../../../../images/nav/lang-en.svg)](../../../en/sdk/grouped-meter/README.md) [![日本語](../../../../images/nav/lang-ja.svg)](../../../ja/sdk/grouped-meter/README.md) [![Español](../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../images/nav/lang-zh.svg)](../../../zh/sdk/grouped-meter/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../sdk/grouped-meter/README.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

Machine-assisted guide / 機械支援 / Traducción asistida / 机器辅助

<a id="ja"></a>
## 日本語
5/4 または 7/8 の1小節で、伴奏の発音位置と保持時間を計算します。分母の音価を単位に2か3のまとまりを指定します。出力の各組は小節先頭からの位置と長さで、単位は Tick です。

<a id="en"></a>
## English
Plan accompaniment attacks and durations for one 5/4 or 7/8 bar. Each group counts two or three denominator units. Each result pair gives an offset from the bar start and a duration in ticks.

<a id="es"></a>
## Español
Calcula los ataques y duraciones del acompañamiento en un compás de 5/4 o 7/8. Cada grupo suma dos o tres unidades del denominador. Cada par indica la posición desde el inicio del compás y la duración en ticks.

<a id="zh"></a>
## 简体中文
计算一个 5/4 或 7/8 小节的伴奏起音位置与时长。以分母所示音符为单位，每组包含两个或三个单位。返回的每对数值分别为相对小节起点的偏移和时长，单位为 Tick。

```text
480 PPQ · 7/8
2+2+3   |----|----|------|   0, 480, 960  → 1680
3+2+2   |------|----|----|   0, 720, 1200 → 1680
```

[Python](../../../../../sdk/grouped-meter/grouped_meter.py) · [JavaScript](../../../../../sdk/grouped-meter/grouped-meter.mjs) · [Cases](../../../../../sdk/grouped-meter/cases.json)

```python
from grouped_meter import group_spans
print(group_spans(480, 7, 8, [2, 2, 3]))  # [(0, 480), (480, 480), (960, 720)]
```

```js
import {groupSpans} from "./grouped-meter.mjs";
console.log(groupSpans(480, 7, 8, [2, 2, 3])); // [[0,480],[480,480],[960,720]]
```

`group_spans(ppq, numerator, denominator, groups) -> list[tuple[int, int]]`

`groupSpans(ppq, numerator, denominator, groups) -> Array<[number, number]>`

Integer PPQ from 1 to 536870911, even for 7/8. Supply a list or array of 2s and 3s summing to the numerator. Invalid inputs raise ValueError or RangeError. Run `python check.py` and `node check.mjs` separately. No external packages. This source unit computes timing only. It does not read projects or apply proposals.
