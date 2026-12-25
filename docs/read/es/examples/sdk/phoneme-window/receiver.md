# OSTF → Node.js

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/receiver.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/receiver.md) [![Español](../../../../../images/nav/lang-es.svg)](receiver.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/receiver.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/receiver.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/phoneme-window/check_receive.py) · [JS](../../../../../../examples/sdk/phoneme-window/receive.mjs) · [IPA ↔ X-SAMPA](candidates.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/phoneme-window/check_receive.py
node examples/sdk/phoneme-window/receive.mjs examples/sdk/offline-singing/mixed.ostf requests.json
```

`requests.json`

```json
[{"unitId":"unit.sa","language":"ja","alphabet":"ipa","inventory":["s","ɯ"],"symbols":["s","ɯ"]}]
```

`lyrics.units[]` · `mixed.ostf`

```json
{"id":"unit.sa","phraseId":"lite.lyric.phrase","text":"す","pronunciation":"ス","phonetics":[{"alphabet":"ipa","language":"ja","symbols":["s","ɯ"]}]}
```

```text
                    -120      0            960   clip ticks
lead                  |   s   |      ɯ      |
lower                         |      ɯ      |
```

Windows x64 · CPython 3.12.14 → Node.js 24.19.0 · ja/en/es × ipa/xsampa

## en

Pass a validated Core score and an array of local requests. Match the language tag ignoring case, with no locale fallback. Select an unnamespaced alphabet and optionally an exact token sequence. A single preferred candidate resolves a tie. The JSON array returns lyrics, the original variant and separate clip events per voice. Review timed events before rendering. No origin inference, timing conversion, engine or DAW test.

## ja

検証済みCoreスコアと受け側の要求配列を渡します。言語タグは大文字小文字だけを区別せずに照合し、地域違いは選びません。名前空間のない表記と、任意で記号列を完全一致指定できます。候補が複数なら優先指定が1件のときだけ選びます。JSON配列に歌詞、元の候補、各声部のクリップ内イベントを分けて返します。既存の時刻は合成前に確認してください。由来の推測、時刻変換、実エンジンやDAWの検証は行いません。

## es

Pase un Core validado y una lista local de solicitudes. La etiqueta de idioma solo ignora mayúsculas, sin sustitución regional. Elija un alfabeto sin espacio de nombres y, opcionalmente, la secuencia exacta. Un único preferido resuelve empates. La lista JSON devuelve letra, variante original y eventos por voz y clip. Revise los tiempos antes de sintetizar. Sin inferencia de origen, conversión temporal ni prueba de motor o DAW.

## zh

输入已验证的 Core 和本地请求数组。语言标签仅忽略大小写，不回退到其他地区。选择无命名空间的标记体系，可指定完全匹配的符号序列。多候选时仅选择唯一首选项。JSON 数组分别返回歌词、原始候选及各声部的片段事件。合成前请核对已有时间。未推断来源、转换时间或测试实际引擎与 DAW。

| code | variant |
|---|---|
| selected | ✓ |
| review-timed-events | ✓ |
| no-match / ambiguous-candidate / unit-not-unique | — |
| unsupported-request / unsupported-symbols | — |

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
