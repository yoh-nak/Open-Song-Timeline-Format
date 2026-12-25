# Phoneme notation · offline-singing/0.2

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/notation-matrix.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/notation-matrix.md) [![Español](../../../../../images/nav/lang-es.svg)](notation-matrix.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/notation-matrix.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/notation-matrix.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_notation_matrix.py) · [Delivery](delivery.md) · [offline-inventory/1](inventory-exchange.md) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Timing](timed-notation.md) · [Choices](candidates.md) · [Pitch](slide-region.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · OSTF 6.0.0 · 960 PPQ

```powershell
python -B -X utf8 examples/sdk/phoneme-window/check_notation_matrix.py
```

`lyrics.units[0]`

```json
{"id":"unit.sa","phraseId":"lite.lyric.phrase","text":"す","pronunciation":"ス","phonetics":[{"alphabet":"ipa","language":"ja","symbols":["s","ɯ"]}]}
```

`tracks[0].clips[0].vocalPerformances[0].phonemeEvents[0:2]`

```json
[{"id":"s.lead","unitId":"unit.sa","alphabet":"ipa","symbol":"s","start":-120,"duration":120},
 {"id":"a.lead","unitId":"unit.sa","noteId":"lead.a","alphabet":"ipa","symbol":"ɯ","start":0,"duration":960}]
```

## en

Keep display text, reading, ordered candidates and timed performance separate. The example stores dictionary/manual provenance outside Core. A candidate does not retime the performance. The leading consonant begins 120 clip ticks early and has no noteId. The test substitutes one token at a time in this slot for structural checks only. All 45 IPA ↔ X-SAMPA pairs round-tripped with timing intact. Three language labels survived each candidate conversion. Two namespace cases and an unmapped long consonant rejected the whole edit. No language coverage, external editor, audio or realtime claim.

## ja

表示歌詞、読み、音素列の候補、時刻付きの歌唱を区別します。辞書生成と手動修正の履歴はこの例ではCore外に保存します。候補を選んでも歌唱時刻は変わりません。先行子音には noteId がなく、クリップ先頭の120ティック前に始まります。この位置に試験用の記号を順番に入れ、IPA ↔ X-SAMPA 全45組で時刻を含めて元に戻ること、候補で3言語のラベルが残ることを確認しました。名前空間付き2例と未対応の長子音は編集全体を拒否しました。言語ごとの発音の可否、外部エディター、音声、実時間処理はこの試験の対象外です。

## es

Se separan texto, lectura, secuencias candidatas y ejecución temporizada. El ejemplo registra fuera de Core el origen manual o de diccionario. La elección no cambia los tiempos. La consonante anticipada no tiene noteId y empieza 120 ticks antes del clip. Al sustituir un símbolo por vez se recuperaron los tiempos y los 45 pares IPA ↔ X-SAMPA. Se conservaron las tres etiquetas de idioma. Dos casos con espacio de nombres y una consonante larga sin equivalencia impidieron toda la edición. No se evaluaron pronunciación, editor externo, audio ni tiempo real.

## zh

区分显示歌词、读音、候选音素序列与带时间的演唱事件。示例在 Core 外记录词典生成或手动编辑的来源。选择候选不改变时序。提前辅音没有 noteId，在片段起点前 120 tick 开始。逐个替换此位置的符号，45 对 IPA ↔ X-SAMPA 均可往返并保留时序。候选保留三种语言标签。两例带命名空间的输入和一个无法映射的长辅音均使整个编辑被拒绝。未验证语言发音、外部编辑器、音频或实时运行。
