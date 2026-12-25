# /ɕ ç ɸ/ · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/friction.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/friction.md) [![Español](../../../../../images/nav/lang-es.svg)](friction.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/friction.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/friction.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_friction.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_friction.py build/friction24
```

```text
stars.ostf    ひ   か   り   ふ   る   ほ   し   に
ipa.ostf      çi   ka   ɾi   ɸɯ   ɾɯ   ho   ɕi   ni

ɕ  ├─────────────────┤ 90 ms
ç  ├─────────────┤     72 ms
ɸ  ├────────────┤      64 ms
```

Windows x64 · CPython 3.12.14 · D4 · PCM16 · [200,600) · ΣΔx²/Σx²

| /i/ | s | ɕ | ç | ɸ | h |
|---|---:|---:|---:|---:|---:|
| warm |3.326|1.409|0.902|0.709|0.518|
| bright |3.326|1.645|1.061|0.777|0.609|

## en

The preview reads し/シ, ひ/ヒ and ふ/フ as ɕi, çi and ɸɯ. Each noise band blends toward the next vowel. Onsets are capped at one third of a note and the maximum shown above. The table measures sample differences with the same /i/ for all five attacks. The Japanese phrase uses /ɯ/ after /ɸ/. Previously these three syllables became schwa. Kana and explicit IPA now give identical PCM for this phrase. Listen to warm.wav and bright.wav at fixed gain. Tested at fixed tempo, no general text conversion, listening or DAW test.

## ja

「し・シ」「ひ・ヒ」「ふ・フ」をそれぞれ ɕi、çi、ɸɯ として合成します。摩擦音から次の母音の響きへ移ります。子音の長さは上図の時間と音符の3分の1の短い方です。表では母音をすべて /i/ に揃え、波形の隣り合うサンプルの差を測定しました。「光降る星に」の「ふ」には /ɯ/ を使います。従来は3音が ə に置き換わりましたが、今回は仮名とIPAで同一のPCMを得ました。warm.wav と bright.wav は音量を固定して比較してください。この例は一定テンポです。文章の自動読み、聴感、実DAWは未検証です。

## es

Se sintetizan し/シ, ひ/ヒ y ふ/フ como ɕi, çi y ɸɯ. El ruido se funde con la vocal. Cada ataque dura como máximo un tercio de la nota o el límite indicado. La tabla mide diferencias entre muestras con /i/ en los cinco casos. La frase usa /ɯ/ tras /ɸ/. Antes se sustituían tres sílabas por ə. El audio de la frase coincide con kana y con IPA. Compare warm.wav y bright.wav al mismo volumen. Prueba a tempo fijo, sin conversión general de texto ni pruebas auditivas o en DAW.

## zh

将 し/シ、ひ/ヒ、ふ/フ 分别合成为 ɕi、çi、ɸɯ。摩擦音逐渐过渡至后续元音。辅音时长不超过音符时长的三分之一及图中上限。表中统一使用 /i/ 测量相邻采样差异，实际歌词中 /ɸ/ 后接 /ɯ/。旧版将三个音节替换为 ə。此例的假名与显式 IPA 产生相同 PCM。请以固定音量比较 warm.wav 和 bright.wav。本例采用固定速度，不含通用文本转换，未验证听感或实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
