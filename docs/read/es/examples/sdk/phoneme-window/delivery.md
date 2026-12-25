# IPA ↔ X-SAMPA · 45

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/delivery.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/delivery.md) [![Español](../../../../../images/nav/lang-es.svg)](delivery.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/delivery.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/delivery.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/candidates.py) · [Node.js](../../../../../../examples/sdk/phoneme-window/receive.mjs) · [Test](../../../../../../examples/sdk/phoneme-window/check_delivery.py) · [45 × 3](notation-matrix.md) · [Origin](candidates.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · Node.js 24.19.0

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -B -X utf8 examples/sdk/phoneme-window/check_delivery.py
python -B -X utf8 examples/sdk/phoneme-window/check_notation_matrix.py
```

```text
prepare_receiver(source, current, audit, alphabet, inventory)
    -> (delivery, request, []) | (None, None, diagnostics)
source → propose → current + audit → prepare_receiver → receive.mjs
```

| Language | Text | Reading | IPA | X-SAMPA |
|---|---|---|---|---|
| ja | 詩 | し | ɕ i | s\ i |
| ja | ら | | ɾ a | 4 a |
| en | red | | ɹ ɛ d | r\ E d |
| en | sing | | s ɪ ŋ | s I N |
| es | coro | | k o ɾ o | k o 4 o |
| es | corro | | k o r o | k o r o |

## en

Pass the validated original and edited scores, saved selection record, target alphabet and singer token list. Only the delivery copy receives a missing candidate. Retain the originals for editing. Missing tokens return zero-based positions without substitutions. Six new readings use fixture-dictionary/2, the original eight retain /1. Twelve deliveries, twelve empty and twelve partial inventories and twelve stale edits checked. No timing edits, acoustic coverage or commercial host test.

## ja

検証済みの編集前後のスコア、保存した選択記録、受け側の表記方式とシンガーの対応記号一覧を渡します。候補がない場合は受け渡し用コピーだけに追加し、編集用原本を残します。未対応音素は置換せず、0から数えた位置を返します。新規6項目は fixture-dictionary/2、既存8項目は /1 を維持します。受け渡し、空の対応一覧、一音素だけ不足する一覧、歌詞編集後の拒否を各12件確認しました。時刻は変更せず、新規音素の実音合成と市販ホストは未検証です。

## es

Indique los dos documentos validados, el registro de selección, el alfabeto de destino y los símbolos de la voz. Solo se añade la variante que falta a la copia de entrega. Conserve los originales. Los símbolos ausentes se indican desde cero sin sustitución. Seis entradas usan fixture-dictionary/2 y ocho conservan /1. Se verificaron doce entregas, doce inventarios vacíos, doce parciales y doce ediciones obsoletas. Sin cambios de tiempo ni pruebas de sonido nuevo o editor comercial.

## zh

传入已验证的编辑前后文件、所选记录、目标记法和歌手支持的符号列表。仅向交付副本添加缺少的候选，保留编辑原件。不替换未支持的符号，返回从零开始的位置。新增六项使用 fixture-dictionary/2，原八项保留 /1。交付、空音素表、缺一个音素的列表、歌词修改后拒绝旧记录各验证十二次。未改时序，未测试新增音素的实际声音或商业宿主。
