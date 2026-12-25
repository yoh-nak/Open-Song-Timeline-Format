# Phoneme candidates

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/candidates.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/candidates.md) [![Español](../../../../../images/nav/lang-es.svg)](candidates.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/candidates.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/candidates.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh)

[48 kHz · ipa-choice/5](voice-policies.md) · [JSON · 4 edits](batch.md) · [日本語](batch.md#ja) · [Español](batch.md#es) · [简体中文](batch.md#zh)

[IPA ↔ X-SAMPA · 45](delivery.md) · [Timing](timed-notation.md) · [Replay](../../../../../../examples/sdk/phoneme-window/check_recall.py) · [saved_pronunciation](saved-pronunciation.md) · [Node.js](receiver.md) · [Python](../../../../../../examples/sdk/phoneme-window/candidates.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/phoneme-window/check_recall.py
```

```python
# examples/sdk/phoneme-window
import json
from pathlib import Path
from candidates import propose, recall
from receiver_test_utils import receive

source = json.loads(Path("../offline-singing/mixed.ostf").read_bytes())
edited, audit, issues = propose(source, "unit.sa", "ja",
                                manual={"alphabet":"ipa", "symbols":["s","a"]})
request, errors = recall(source, edited, audit, ["s","a","ɯ"])
assert not errors
answer, = receive(edited, [request])
assert answer["code"] == "review-timed-events"
```

[Python](../../../../../../examples/sdk/phoneme-window/candidates.py) · [Check](../../../../../../examples/sdk/phoneme-window/check_candidates.py) · [Two voices](../../../../../../examples/sdk/offline-singing/mixed.ostf)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python examples/sdk/phoneme-window/check_candidates.py
```

```python
# From examples/sdk/phoneme-window
import json
from pathlib import Path
from candidates import propose, convert_tokens, locate

score = json.loads(Path("../offline-singing/mixed.ostf").read_bytes())
ipa = locate(score, "unit.sa")["phonetics"][0]
xs, errors = convert_tokens(ipa, "xsampa")
assert not errors and xs["symbols"] == ["s", "M"]
preview, audit, warnings = propose(score, "unit.sa", "ja",
                                  manual={"alphabet": "ipa", "symbols": ["s", "a"]})
```

```text
text    pronunciation    ipa       xsampa
 素  →      す       →   s ɯ    ⇄   s M
 see →      —        →   s i    ⇄   s i
 sí  →      —        →   s i    ⇄   s i

mixed.ostf   PPQ 960       -120     0                  960
lead                         |  s   |        ɯ          |
manual candidate                    s a
```

## en

To reuse an explicit selection, save the parsed input of each proposal and its audit separately. Pass that input, the current validated score, the audit and the singer’s available symbols to `recall(source, current, audit, inventory)`. It returns a Node request and diagnostics. A changed lyric, reading, phrase or document language, ambiguous candidate, inconsistent record or missing token yields no request. A title edit is allowed. The record checks consistency and cannot authenticate authorship. Review existing timings separately. The offline test used two preview timbres on one ja/en/es score. Only the edited note’s PCM changed per timbre. No listening or DAW test.

Windows x64, CPython 3.12.14. Local example only. On a valid Core score, `propose(score, unit_id, language, manual=None)` copies the score and appends a candidate. Pass manual by keyword. It returns the copy, optional separate origin record and diagnostics. Fourteen exact dictionary entries use the unit reading when present, otherwise display text. Supply ja, en or es explicitly. Manual alternatives may affect all voices sharing that unit. Neither preference nor timed events change. No audio or DAW test.

`convert_tokens(variant, target)` maps 45 tokens between IPA and X-SAMPA. An unsupported notation or unknown token returns no candidate and diagnostics. The hashes cover Python JSON objects (sorted keys, compact UTF-8), never the source file. Keep original bytes and the optional record separately. No API or schema migration.

## ja

明示的に選んだ候補を再利用するには、各提案の直前のスコアと由来記録を別途保存します。`recall(source, current, audit, inventory)` にそのスコア、検証済みの現行スコア、由来記録、シンガーの対応記号一覧を渡すと、Node.js向け要求と診断を返します。歌詞・読み・フレーズ・文書言語の変更、候補の重複、記録の不整合、未対応音素がある場合は要求を返しません。曲名変更は許容します。由来記録で確認できるのは整合性までです。既存の発音時刻は別途確認します。日英西混在のスコアを2音色でオフライン合成し、各音色で変更した音符だけPCMが変わりました。試聴と実DAWは未検証です。

Windows x64、CPython 3.12.14で確認したローカル例。妥当なCoreスコアに対して `propose` はコピー、任意の由来記録、診断を返します。言語を ja、en、es から明示し、読みがある場合は読みだけを、なければ表示文字列を14項目の辞書で完全一致検索します。キーワード引数 `manual` で手動候補を追加できます。共有単位の候補は複数声部に見えます。優先指定と既存の音素時刻は変えません。音声と実DAWは未検証です。

`convert_tokens` はIPAとX-SAMPAの45記号を相互変換し、未対応の表記や記号では候補を返さず診断します。ハッシュはキー順を揃え空白を省いたPythonのJSON表現をUTF-8化した値に対するものです。元ファイルのバイト列と由来記録は別に保存してください。APIやスキーマの移行は不要です。

## es

Para recuperar una selección explícita, guarde la entrada de cada propuesta y su registro aparte. `recall(source, current, audit, inventory)` recibe esa entrada, la partitura actual validada, el registro y los símbolos de la voz. Devuelve una solicitud para Node y diagnósticos. Cambios de letra, lectura, frase o idioma del documento, duplicados, registros incoherentes o símbolos ausentes impiden la solicitud. Se permite cambiar el título. El registro verifica la coherencia sin autenticar la autoría. Revise los tiempos por separado. En una partitura ja/en/es con dos timbres solo cambió el PCM de la nota editada para cada timbre. Sin escucha ni DAW.

Ejemplo local en Windows x64 con CPython 3.12.14. Para un documento Core válido, `propose` devuelve una copia, un registro de origen opcional y diagnósticos. Indique ja, en o es. El diccionario de catorce entradas busca la lectura exacta o, si falta, el texto visible. Use el argumento nombrado `manual` para añadir otra opción. Las voces que comparten la unidad ven la alternativa. Se conservan la preferencia y los tiempos. Sin pruebas de audio ni DAW.

`convert_tokens` convierte 45 símbolos entre IPA y X-SAMPA. Una notación o un símbolo desconocido produce diagnósticos sin candidato. Los hashes cubren objetos JSON de Python con claves ordenadas en UTF-8 compacto. Guarde los bytes originales y el registro por separado. No se requiere migración de API ni esquema.

## zh

要复用明确选定的候选，请分别保存每次提议前的乐曲数据和来源记录。向 `recall(source, current, audit, inventory)` 传入该数据、已验证的当前乐曲、来源记录和歌手支持的符号列表，得到 Node 请求及诊断。歌词、读音、乐句或文档语言变化、候选重复、记录不一致或缺少音素时不返回请求。允许修改曲名。记录只能核对一致性，不能证明作者身份。已有发音时刻需单独核对。用两种音色离线合成日英西混合乐曲时，每种音色都只有编辑过的音符发生 PCM 变化。尚未试听或验证实际 DAW。

本地示例已在 Windows x64、CPython 3.12.14 验证。对有效的 Core 文档，`propose` 返回副本、可选的来源记录和诊断。请明确指定 ja、en 或 es。十四条词典记录精确匹配读音，仅在没有读音时使用显示文本。用关键字参数 `manual` 添加人工候选。共享单元的声部都能看到该候选。保留原有首选项和音素时间。未测试音频或实际 DAW。

`convert_tokens` 在 IPA 和 X-SAMPA 之间双向转换45 个符号。遇到未知符号或不支持的记法时仅返回诊断。哈希针对按键排序的紧凑 UTF-8 Python JSON 对象。原始文件字节和来源记录应另存。无需迁移 API 或模式。

| Input | Result |
| --- | --- |
| missing or duplicate unit, empty language, invalid manual fields | ValueError |
| no-reading, already-present | copy, None, diagnostics |
| review-alternatives, timed-events-retained | copy with candidate, audit, diagnostics |
| unsupported-notation, unmapped-token | None, diagnostics |

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
