# OSTF 6.0.0 · offline-singing/0.2 · Blind ni

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/blind-ni.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/blind-ni.md) [![Español](../../../../../images/nav/lang-es.svg)](blind-ni.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/blind-ni.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/blind-ni.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · Machine-assisted translations

[Generator and scoring](../../../../../../examples/sdk/offline-singing/blind_ni.py) · [Checks](../../../../../../examples/sdk/offline-singing/check_blind_ni.py) · [Player template](../../../../../../examples/sdk/offline-singing/blind-turn.html) · [Engine options](phrase-v6.md) · [Index](README.md)

```powershell
$env:PYTHONPATH="sdk/python/src"
py -3 examples/sdk/offline-singing/blind_ni.py study
py -3 examples/sdk/offline-singing/check_blind_ni.py study
py -3 examples/sdk/offline-singing/blind_ni.py study listener/responses.json
```

| OSTF → PCM · 48 kHz mono | MIDI · lead / harmony | Pairs |
| --- | --- | ---: |
| high.ostf · lead + harmony + mix · two assignments | 86 / 85 | 6 |
| control.ostf · mix · two assignments | 65 / 64 | 2 |

## ja

試聴者には音声を埋め込んだ `study/compare.html` だけを渡す。AとBを聴き、聞こえた歌詞と自然さ（1〜5）を記録する。差がなければ「同程度」を選ぶ。ページを閉じる前に回答を保存する。自動送信はない。

評価者は新しいフォルダーに生成し、`key.json` は手元に残す。回答を別の `listener/responses.json` として集計する。各組は同じスコアで `--ni-range` の有無だけを変え、フレーズ全体のRMSを合わせた。低い音域では両方の合成結果が同一であることを確認し、対照の回答は `controls` に分ける。未回答は同点に含めない。歌詞の記入数は正答率を表さない。人による聴感評価は未実施。

## en

Give listeners only `study/compare.html` with embedded audio. Listen to A and B, transcribe the lyrics and rate naturalness from 1 to 5. Choose Tie for equal takes. Save before closing. Nothing is sent automatically.

Generate in a new directory and keep `key.json` private. Score a separate `listener/responses.json`. Each pair uses one score with and without `--ni-range`, matched by full-phrase RMS. Identical, independently rendered lower-register pairs are reported under `controls` and excluded from scores. Missing preferences are separate from ties. Transcription counts do not measure accuracy. No human ratings yet.

## es

Entregue únicamente `study/compare.html` con audio integrado. Escuche A y B, anote la letra y valore la naturalidad del 1 al 5. Elija Iguales si no hay diferencia. Guarde antes de cerrar. No se envían datos automáticamente.

Genere en una carpeta nueva, reserve `key.json` y analice una copia en `listener/responses.json`. Cada par usa la misma canción con y sin `--ni-range`, con RMS igualado en toda la frase. Las dos síntesis idénticas del registro inferior se contabilizan en `controls`, fuera de la puntuación. Una respuesta ausente no es un empate. El número de transcripciones no mide el acierto. Sin valoraciones humanas.

## zh

仅向听众提供内嵌音频的 `study/compare.html`。试听 A 和 B，写下听到的歌词，并为自然度打 1 至 5 分。听不出差异时请选择相同。关闭前保存回答，页面不会自动发送数据。

在新目录中生成文件，单独保管 `key.json`，使用另存的 `listener/responses.json` 汇总。每组使用同一首歌，仅切换 `--ni-range`，按完整乐句匹配 RMS。较低音区的两次独立合成结果相同，对照回答单列于 `controls`，不计入评分。未回答与平局分开。歌词填写次数不代表正确率。尚无人工听评。
