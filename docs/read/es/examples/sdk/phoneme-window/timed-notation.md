# IPA ↔ X-SAMPA · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/timed-notation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/timed-notation.md) [![Español](../../../../../images/nav/lang-es.svg)](timed-notation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/timed-notation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/timed-notation.md)

[Español](#es)


[21](fricative-map.md) · [45 × 3](notation-matrix.md) · [X-SAMPA → WAV](xsampa-host.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/timed_notation.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_timed_notation.py) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive.mjs) · [OSTF](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [JSON](candidates.md) · [e / o](tuned-vowels.md)

Windows x64 · CPython 3.12.14 · Node 24.19.0

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_timed_notation.py
```

```python
import json
from pathlib import Path
from timed_notation import transcribe

score = json.loads(Path("../offline-singing/mixed.ostf").read_bytes())
units = ["unit.sa", "u.1", "u.2"]
copy, issues = transcribe(score, units, "ipa", "xsampa")
assert not issues
assert transcribe(copy, units, "xsampa", "ipa") == (score, [])
```

| text | pronunciation | phonetics · IPA | voice.lead · X-SAMPA | voice.lower · X-SAMPA |
|---|---|---|---|---|
| す | ス | s ɯ | s M | M |
| ah | ah | ɑ | A | A |
| sí | sí | s i | s i | i |

```json
{
  "id":"unit.sa","phraseId":"lite.lyric.phrase","text":"す","pronunciation":"ス",
  "phonetics":[{"alphabet":"ipa","language":"ja","symbols":["s","ɯ"]}]
}
```

```json
{"id":"s.lead","unitId":"unit.sa","alphabet":"xsampa","symbol":"s","start":-120,"duration":120}
```

## en

For a validated Core score, select distinct unit IDs across all voices. Only alphabet and symbol change on the copied events. A Node reader found eight events including the consonant 120 ticks before the clip. Reversing the conversion recovered the parsed score. All 12 events round-tripped including y and ɛ. Four altered events with ʏ or œ were rejected. Missing events, mixed source alphabets or namespaces also prevent output. No product import, audio or realtime test.

## ja

検証済みのスコアで歌詞単位のIDを重複なく指定します。全声部の該当イベントを複製し、表記方式と記号だけを変更します。Nodeでクリップ開始の120ティック前の子音を含む8件を照合し、逆変換後のスコアは解析済みの原本と一致しました。y と ɛ を含む12件が往復で一致し、ʏ と œ に変更した4件は拒否しました。対象イベントの欠落、変換元の表記方式の混在、名前空間の指定も診断し、部分結果は返しません。製品への読み込み、音声、実時間処理は未検証です。

## es

Seleccione identificadores de unidad sin duplicados en una partitura validada. Solo cambian el alfabeto y el símbolo de los eventos copiados de todas las voces. Node comprobó ocho eventos, incluida la consonante 120 ticks antes del clip. La vuelta recuperó el objeto original. Se recuperaron los 12 eventos con y y ɛ. Se rechazaron cuatro eventos modificados con ʏ u œ. Tampoco hay salida si faltan eventos, se mezclan alfabetos de origen o hay espacios de nombres. Sin pruebas de importación comercial, audio ni tiempo real.

## zh

在已验证的歌曲中选择不重复的歌词单元 ID。仅修改所有声部中对应事件副本的标记体系和符号。Node 核对了八个事件，包括片段开始前 120 tick 的辅音。逆转换后与原始解析对象一致。包含 y 和 ɛ 的 12 个事件往返一致，改用 ʏ 和 œ 后拒绝了四个事件。缺少事件、混用源标记体系或指定命名空间时也不输出部分结果。未验证商业软件导入、音频或实时处理。

Machine-assisted translations · 機械翻訳支援 · Traducción asistida · 机器辅助翻译
