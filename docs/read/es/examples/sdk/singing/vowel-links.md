# a → o · i → a

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/vowel-links.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/vowel-links.md) [![Español](../../../../../images/nav/lang-es.svg)](vowel-links.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/vowel-links.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/vowel-links.md)

[Español](#es)


[25 ms](short-links.md) · [English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [ɯ → ɑ · cents](curve-links.md) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Python](../../../../../../examples/sdk/singing/refresh.py) · [Test](../../../../../../examples/sdk/singing/check_vowel_links.py) · [OSTF](../../../../../../examples/sdk/singing/voices.ostf)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_vowel_links.py build/vowel-links24
python -X utf8 examples/sdk/singing/preview.py build/linked-take --tracks lead --independent-attacks --vowel-link lead lead0 lead1 100 --vowel-link lead lead6 lead7 60
python -X utf8 examples/sdk/singing/refresh.py build/linked-edit examples/sdk/singing/voices.ostf --tracks lead --vowel-link lead lead0 lead1 100
```

```python
# examples/sdk/singing
from pathlib import Path
from refresh import PreviewSession
session = PreviewSession()
pcm, report = session.render(Path("voices.ostf").read_bytes(),
    {"lead":"warm", "upper":"bright"}, vowel_links=[("lead","lead0","lead1",100)])
assert report["vowelLinks"][0]["startFrame"] == 13800
assert report["vowelLinks"][0]["frameCount"] == 2400
```

```text
24 kHz          lead0   a          │  o    lead1
frames          13500   14400   15000   15600   16500
MIDI (PCM)      62.00   62.45   63.49   64.53   65.00
                         [13800,16200)

RMS ±96 frames      a → o             mi → a
warm             2219 → 10345       2343 → 9844
bright           1618 →  8570       2070 → 8953
```

Windows x64 · CPython 3.12.14 · 24 kHz mono PCM16 · 120000 frames · 8 MIDI lyrics

## en

Connect two separately written syllables without changing lyrics or note IDs. Repeat `--vowel-link TRACK LEFT RIGHT MS` for each boundary. The total glide spans 5–120 ms centered on the join. Each half is rounded to frames and capped at a third of either note. The report gives the actual interval. A recognized vowel must end the first note and start the next. Missing, repeated or already joined pairs, rests and unsupported sounds raise ValueError in Python. Omit the option for existing behavior. This local control stays outside MIDI and OSTF. The table compares raw RMS and estimated pitch. Compare warm-separate.wav and warm-linked.wav at matched RMS. Tested at fixed tempo, no listening or DAW test.

## ja

別々の歌詞とノートIDを保ちながら、母音を滑らかにつなぎます。境界ごとに `--vowel-link 声部トラックID 左ノートID 右ノートID 総ミリ秒` を指定します。指定範囲は5〜120ミリ秒です。境界の前後に半分ずつ振り分け、フレームに丸めて短い方の音符の3分の1を各側の上限とします。実際の区間は報告に残ります。左の末尾と右の先頭が対応母音であることが条件です。存在しない組、重複、連結済み、休符、未対応音はPythonで ValueError になります。省略時は従来どおりです。指定はホスト側で保持し、MIDIやOSTFには書き込みません。表は音量調整前の実効値と波形からの推定音高です。warm-separate.wav と warm-linked.wav は実効値を揃えています。一定テンポで検証し、試聴と実DAWは未検証です。

## es

Enlace sílabas sin cambiar la letra ni los ID de nota. Repita `--vowel-link PISTA IZQUIERDA DERECHA MS`. La transición de 5–120 ms se centra en el límite. Cada mitad se redondea a muestras y se limita a un tercio de la nota más corta. El informe indica el intervalo real. Debe haber vocales admitidas a ambos lados. Pares ausentes, repetidos o ya ligados, pausas y sonidos no admitidos producen ValueError en Python. Sin opción se conserva el comportamiento anterior. El ajuste local no se guarda en MIDI ni OSTF. La tabla muestra el valor eficaz original y la altura estimada. Compare warm-separate.wav y warm-linked.wav a igual nivel eficaz. Prueba a tempo fijo, sin escucha ni DAW.

## zh

在保留歌词和音符 ID 的情况下连接两个音节。每个边界可指定一次 `--vowel-link 音轨ID 左音符ID 右音符ID 总毫秒数`。以边界为中心，时长为 5–120 毫秒。每侧取一半并舍入到采样帧，最多为较短音符的三分之一。报告包含实际区间。前一个音符须以支持的元音结束，后一个须以元音开始。缺失、重复、已连接的音符对、休止及不支持的发音会在 Python 中触发 ValueError。省略时保持原行为。设置仅保留在宿主中，不写入 MIDI 或 OSTF。表中列出原始均方根和估计音高。可对比已匹配均方根的 warm-separate.wav 和 warm-linked.wav。本例采用固定速度，未试听或验证实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
