# Phoneme edits · JSON

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/batch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/batch.md) [![Español](../../../../../images/nav/lang-es.svg)](batch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/batch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/batch.md)

[Español](#es)


[48 kHz · ipa-choice/5](voice-policies.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/batch.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_batch.py) · [48 kHz · saved_pronunciation](saved-batch.md) · [Node.js](receiver.md) · [Candidates](candidates.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_batch.py build/phoneme-history24
```

```python
# examples/sdk/phoneme-window
import json
from pathlib import Path
from batch import record, restore
from receiver_test_utils import receive

source = json.loads(Path("../singing/voices.ostf").read_bytes())
score, journal, warnings = record(source, [
    dict(unitId="u0", language="ja", manual=dict(alphabet="ipa", symbols=["s","a"]))
])
rebuilt, requests, errors = restore(source, json.loads(json.dumps(journal)), [0], ["s","a"])
assert rebuilt == score and not errors
answer, = receive(rebuilt, requests)
assert answer["code"] == "selected"
```

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 24 kHz mono

| JSON | bytes |
|---|---:|
| 4 × (input + audit) | 24,163 |
| base.ostf + edits.json | 5,608 + 448 = 6,056 |

| lead | IPA | frames / 120,000 |
|---|---|---:|
| warm | s ɯ | 120,000 |
| warm | s a | 15,000 |
| bright | s a | 120,000 |
| bright | s a | 0 |
| bright | s ɯ | 15,000 |
| warm | s ɯ | 120,000 |

## en

Save the original validated score once. `record(source, edits)` returns a copy, a separate journal and warnings. `restore(source, journal, selections, inventory, *, current=None)` returns the reconstructed copy, requests in selection order and diagnostics. Select zero-based edit indices once per unit. Supply the current score only to check and select against later changes. Send the requests with that current score when supplied. Missing symbols or stale lyrics return no score or requests. Invalid history, source, selection or changed dictionary output raises ValueError. Checksums detect inconsistencies without authenticating authorship. Replay runs twice and requires the same dictionary results.

The four edits cover ja/en/es. Sizes exclude the final score on both sides and use compact UTF-8 JSON. Every incremental result matched a full render before WAV normalization. The inventory is simulated for selected units. No DAW, listening or real-time test.

## ja

検証済みの元スコアは一度だけ保存します。`record(source, edits)` はコピー、別ファイル用の履歴、警告を返します。`restore(source, journal, selections, inventory, *, current=None)` は復元したコピー、指定順の要求、診断を返します。編集番号は0始まりで歌詞単位ごとに1つ選びます。後から変更したスコアを current に渡すと候補の照合と選択に使います。この場合、受け側には current と要求を渡します。未対応記号や歌詞変更があればスコアも要求も返しません。履歴・元スコア・選択の不整合や辞書結果の変化は ValueError になります。照合値は作成者を証明しません。復元時は同じ辞書結果を前提に2回処理します。

日英西の4件を対象に、どちらも最終スコアを除いた空白なしのUTF-8 JSONで比較しました。WAVの音量を揃える前に、差分合成の全結果が全体合成と一致しました。選択した単位の対応記号一覧は模擬入力です。実DAW、試聴、リアルタイム動作は未検証です。

## es

Guarde una vez la partitura validada. `record` devuelve copia, historial separado y avisos. `restore` devuelve copia reconstruida, solicitudes en orden y diagnósticos. Elija un índice desde cero por unidad. Si aporta current, úselo con las solicitudes en el receptor. Símbolos ausentes o letra cambiada impiden devolver copia y solicitudes. Un historial, origen o índice inválido o un cambio del resultado del diccionario provoca ValueError. Se repiten dos pasadas y no se autentica la autoría.

Cuatro ediciones ja/en/es en JSON UTF-8 compacto sin la partitura final. El PCM incremental coincidió con el completo antes de normalizar los WAV. Inventario simulado para las unidades elegidas. Sin DAW, escucha ni tiempo real.

## zh

验证后的原始乐曲只需保存一次。`record` 返回副本、单独的历史记录及警告。`restore` 返回重建的副本、按选择顺序排列的请求及诊断。每个歌词单元选一个从零开始的编辑编号。若提供 current，接收端应将它与请求一起使用。符号缺失或歌词变化时不返回副本和请求。记录、来源或选择无效，或词典结果变化时抛出 ValueError。恢复需重放两遍，校验值不能证明作者身份。

日英西四项编辑均按紧凑 UTF-8 JSON 比较，两边都不含最终乐曲。WAV 归一化前，所有增量 PCM 与完整合成一致。仅为所选单元模拟符号清单。未验证实际 DAW、听感及实时运行。
