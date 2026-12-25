# /t͡ɕ t͡s/ · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/affricates.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/affricates.md) [![Español](../../../../../images/nav/lang-es.svg)](affricates.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/affricates.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/affricates.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_affricates.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_affricates.py build/affricates24
```

```text
moon.ostf   つ   き   み   ち   る   そ   ら   に
ipa.ostf    t͡sɯ  ki   mi   t͡ɕi  ɾɯ   so   ɾa   ni

t͡s   | 20 ms |────────────────────| 100 ms
t͡ɕ   | 23.75 ms |────────────────────| 108 ms
```

```json
[
  {"alphabet":"ipa","language":"ja","symbols":["t͡ɕ","i"]},
  {"alphabet":"ipa","language":"ja","symbols":["t͡s","ɯ"]}
]
```

Windows x64 · CPython 3.12.14 · D4 · PCM16 · [800,1400) · ΣΔx²/Σx²

| IPA | first nonzero frame | warm | bright |
|---|---:|---:|---:|
| t͡ɕi | 571 | 1.436 | 1.701 |
| t͡si | 481 | 3.396 | 3.396 |

## en

The two objects illustrate separate units. Keep each tied affricate in one IPA token. The preview does not combine separate tokens. After a closure the burst feeds sustained friction and blends into the vowel. The diagram shows maximum onset duration. Short notes use at most one third of their gate. The table compares both attacks before /i/. The song uses /ɯ/ for つ. Previously both syllables became schwa. Compare warm.wav and bright.wav at fixed volume. Tested at fixed tempo. Listening and DAW tests pending.

## ja

「月満ちる空に」の「ち・チ」は t͡ɕ と i、「つ・ツ」は t͡s と ɯ です。JSONの各行は別の歌詞単位の候補です。破擦音は結合記号を含む1要素で指定し、分割された音素は自動結合しません。閉鎖から破裂、摩擦、母音へ移ります。図は子音区間の最大長で、短音では音符の3分の1以内に収めます。表は母音を /i/ に揃えた単音の最初の非ゼロ位置と波形変化量です。従来は両音節とも ə に置き換わりました。warm.wav と bright.wav は再生音量を固定して比較してください。一定テンポで検証し、聴感と実DAWは未検証です。

## es

Cada objeto representa una unidad distinta. Escriba cada africada ligada como un solo símbolo IPA. No se combinan símbolos separados. Tras el cierre, la explosión da paso a la fricción y a la vocal. El diagrama indica el máximo, limitado a un tercio de la nota. La tabla compara ambos ataques ante /i/. La canción usa /ɯ/ para つ. Antes se sustituían ambas sílabas por ə. Compare warm.wav y bright.wav al mismo volumen. Prueba a tempo fijo. Faltan pruebas auditivas y en DAW.

## zh

两个对象分别对应不同的歌词单元。带连结符的塞擦音应作为单个 IPA 元素，分开的音素不会自动合并。闭塞之后是爆破、摩擦和元音。图中为辅音时长上限，短音不超过音符的三分之一。表中统一使用 /i/ 比较两种起音。实际歌词的 つ 使用 /ɯ/。旧版把这两个音节替换为 ə。请以固定音量比较 warm.wav 和 bright.wav。本例采用固定速度，尚未验证听感或实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
