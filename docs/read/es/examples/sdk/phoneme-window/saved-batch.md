# Saved pronunciation batches · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/saved-batch.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/saved-batch.md) [![Español](../../../../../images/nav/lang-es.svg)](saved-batch.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/saved-batch.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/saved-batch.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Single](saved-pronunciation.md) · [Journal](batch.md) · [Host](../../../../../../examples/sdk/phoneme-window/xsampa_host.py) · [frame_moves](frame-boundaries.md) · [Python](../../../../../../examples/sdk/phoneme-window/check_saved_batch.py) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive_saved_batch.mjs)

Machine-assisted translations · 機械翻訳補助 · Traducción asistida · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0 · 48000 Hz · mono s16le  
`xsampa_host.render(..., saved_pronunciation=None) -> (reports, audit)`  
`before.ostf` + `journal.json` → `candidate.ostf` · `audit["savedPronunciations"]` · `journalSha256` + `entries`  
`base/mix.wav` → `lead/mix.wav` → `duet/mix.wav` → `undo/mix.wav`

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_saved_batch.py build/batch-demo
node examples/sdk/phoneme-window/receive_saved_batch.mjs build/batch-demo
```

Python · cwd `examples/sdk/phoneme-window` · PYTHONPATH = absolute `sdk/python/src`

```python
from pathlib import Path
from check_saved_batch import build, render, route
before, candidate, journal = build()
picked = dict(before=before, journal=journal,
              selections={"voice.lead":[2,0,1], "voice.lower":[3]})
plans, audit = render(candidate, Path("unused"), **route("alto.demo", True),
                      saved_pronunciation=picked, inspect_only=True, review=True)
assert len(audit["savedPronunciations"]["entries"]) == 4
```

| index | voice | text / pronunciation | origin | IPA |
|---:|---|---|---|---|
| 0 | lead | む / ム | manual · X-SAMPA m M | m o → m ɯ |
| 1 | lead | ぬ / ヌ | manual · X-SAMPA n M | n o → n ɯ |
| 2 | lead | mi / mi | es · fixture-dictionary/1 | m e → m i |
| 3 | lower | む / ム | manual · IPA | m o → m a |

## en

Pass the complete candidate score, original bytes (before), journal object and zero-based edit indices per voice. Pick one variant per unit per voice. Index 3 deliberately tests a different vowel on the shared lyric. It is not a reading rule. An invalid selection or stale journal raises ValueError before engine contact. Recheck the preview after changing picks. Omit the option to undo. Single selections still work. Only position-preserving vowel changes are supported. With alto.demo and extended, the unchanged voice was reused at each step. Both stems and the mix matched fresh IPA, and undo restored all three files. Node verified 82 events per pass. One engine and a fixture dictionary only. No listening, DAW or realtime test.

## ja

候補追加後のスコアに、元のバイト列 before、履歴オブジェクト journal、声部別に選んだ0始まりの編集番号 selections を添えます。同じ歌詞単位で選べる候補は各声部1件です。番号3は同じ「む」を下声だけ別の母音で歌わせる試験用の指定です。誤った選択や古い履歴はエンジン呼び出し前に ValueError になります。選び直したら再確認し、取り消すときは指定を外します。単独指定も引き続き使えます。音素位置を保つ母音置換に限ります。alto.demo と extended の組み合わせで、変更のない声部は各回再利用できました。両声部とミックスはIPAからの全体合成に一致し、取り消しで全3本が元に戻りました。Node.jsで各回82音素を照合しました。参照エンジン1種と試験辞書での結果です。聴感・実DAW・リアルタイムは未検証です。

## es

Pase la canción con las variantes, los bytes originales before, el objeto journal y los índices desde cero por voz en selections. Elija una opción por unidad y voz. El índice 3 prueba otra vocal con la misma letra. Una selección inválida o un historial obsoleto genera ValueError antes de contactar al motor. Repita la vista previa al cambiar opciones y omita el argumento para deshacer. Se conserva el modo individual. Solo se sustituyen vocales sin mover fonemas. Con alto.demo y extended se reutilizó la voz intacta. Las pistas y la mezcla coincidieron con IPA completo y se restauraron al deshacer. Node verificó 82 eventos por pasada. Un motor y un diccionario de prueba, sin escucha, DAW ni tiempo real.

## zh

传入添加候选后的歌曲、原始字节 before、历史对象 journal 和按声部选择的从零开始的索引 selections。每个声部的每个歌词单元只选一个候选。索引3用于验证同一歌词在低声部使用另一元音。无效选择或过期记录在调用引擎前触发 ValueError。更改选择后需重新预览，省略参数可撤销。保留单项模式。仅支持不改变音素位置的元音替换。使用 alto.demo 与 extended 时，每次均复用未改声部。分轨和混音与完整 IPA 合成一致，撤销后恢复三个原文件。Node 每次核对82个音素。仅测试一种引擎和示例词典，未验证听感、实际 DAW 或实时处理。
