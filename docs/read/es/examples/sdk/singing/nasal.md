# /ɴ/ · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/nasal.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/nasal.md) [![Español](../../../../../images/nav/lang-es.svg)](nasal.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/nasal.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/nasal.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_nasal.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_nasal.py build/nasal24
```

```text
sky.ostf       き     ん     い     ろ     の     そ     ら     に
frame          0      7500   15000  30000
               ki ─── ɴ ──── i      ɾo     no     so     ɾa     ni
rest.ostf      ki   · ɴ    · i      ɾo     no     so     ɾa     ni
```

```json
{"alphabet":"ipa","language":"ja","symbols":["ɴ"]}
```

Windows x64 · CPython 3.12.14 · PCM16 RMS [boundary − 96, boundary + 96)

| frame | warm | bright |
|---|---:|---:|
| 7500 |13722|12910|
| 15000 |12141|12424|

## en

Use a single ん or ン reading, or the explicit standalone IPA candidate above. Previously replaced by schwa, this pitched nasal sustains on its own note. Adjacent voiced endings connect into it and a following vowel can continue without a new attack. A rest or a following consonant keeps a separate attack. The example retains all eight lyric events. See [automatic endings](nasal-context.md#en). Compare warm.wav and warm-rest.wav. The table measures waveform energy before level matching. Tested at fixed tempo. Listening and DAW tests pending.

## ja

「金色の空に」の「ん」は、読みを1文字の「ん」「ン」にするか、上記の単独IPA候補を指定します。旧版で ə に置き換わっていた撥音を音符の高さで伸ばし、直前の母音と直後の母音へつなぎます。休符を挟む場合と後続の子音は区切ります。MIDIには8音分の歌詞を残します。[後続子音による変化](nasal-context.md#ja)も参照してください。warm.wav と warm-rest.wav を比較してください。表は音量調整前の境界付近の実効値です。一定テンポで検証し、聴感と実DAWは未検証です。

## es

Use ん o ン como lectura individual o el símbolo IPA aislado del ejemplo. Antes se sustituía por ə. La nasal mantiene su propia altura y se enlaza con las vocales contiguas. Una pausa o una consonante posterior conserva un ataque separado. MIDI mantiene los ocho eventos de letra. Véanse las [terminaciones automáticas](nasal-context.md#es). Compare warm.wav y warm-rest.wav. La tabla muestra valores eficaces antes de igualar niveles. Prueba a tempo fijo. Faltan pruebas auditivas y en DAW.

## zh

可指定单个假名 ん 或 ン，也可使用上面的独立 IPA 候选。旧版将其替换为 ə。拨音按音符音高延续，并与相邻元音连接。休止或后续辅音保留独立起音。MIDI 保留八个歌词事件。参见[后续辅音的影响](nasal-context.md#zh)。请比较 warm.wav 和 warm-rest.wav。表中为音量匹配前边界附近的均方根值。本例采用固定速度，尚未验证听感或实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
