# /ɾ/ · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/tap.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/tap.md) [![Español](../../../../../images/nav/lang-es.svg)](tap.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/tap.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/tap.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_tap.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_tap.py build/tap24
```

```text
petals.ostf    さ   く   ら   の   は   な   び   ら
ipa.ostf       sa   kɯ   ɾa   no   ha   na   bi   ɾa
warm.wav       ├──────────── 120000 frames ────────────┤
bright.wav     ├──────────── 120000 frames ────────────┤
```

Windows x64 · CPython 3.12.14 · isolated /ɾa/ · D4 · PCM16 RMS

| frames | [200,296) | [375,471) | [660,756) |
|---|---:|---:|---:|
| warm |6251|926|7304|
| bright |5263|672|6176|

## en

The tap has one brief reduction in level with continuous voicing. Its onset is capped at 42 ms or one third of the note, whichever is shorter. Use IPA ɾ (U+027E), distinct from r and l. The preview now reads 44 additional individual kana, including katakana counterparts of らりるれろ, さすせそ, はへほ, まみむめも and なにぬねの. Provide pronunciation for particles and kanji. No word segmentation. The melody rendered identically from kana and explicit IPA. Correcting the first tap to l recomputed [15000,30000) in the incremental example. Tested at fixed tempo. Listening and DAW tests pending.

## ja

「さくらの花びら」の読みとIPA指定から同じ波形を得ました。弾き音は声を止めずに一度だけ弱めます。上表は単音の接触前・接触中・接触後の実効値です。子音区間は42ミリ秒と音符の3分の1の短い方です。IPA は ɾ（U+027E）を指定し、r や l と区別します。

「らりるれろ・さすせそ・はへほ・まみむめも・なにぬねの」と対応するカタカナの計44文字を追加しました。1単位1文字で、漢字や助詞は発音する読みを指定してください。[「ん」](nasal.md#ja) は別の例で扱います。拗音は対象外です。[し・ひ・ふ](friction.md#ja) は別の例で扱います。最初の ɾ を l に直した場合、差分合成例は [15000,30000) だけを再合成しました。一定テンポで検証し、聴感と実DAWは未検証です。

## es

La vibrante simple mantiene la voz durante una breve caída de nivel. Su duración máxima es 42 ms o un tercio de la nota, lo que sea menor. Use ɾ (U+027E), distinto de r y l. Se añaden 44 kana individuales, incluidos los equivalentes katakana de らりるれろ, さすせそ, はへほ, まみむめも y なにぬねの. Especifique la lectura de partículas y kanji. No se segmentan palabras. Los kana y el IPA explícito produjeron el mismo audio. Cambiar la primera ɾ a l regeneró solo [15000,30000). Prueba a tempo fijo. Faltan pruebas auditivas y en DAW.

## zh

闪音保持发声，音量短暂下降一次。起音时长取42毫秒与音符时长三分之一中的较短值。IPA 使用 ɾ（U+027E），与 r 和 l 区分。新增 らりるれろ、さすせそ、はへほ、まみむめも、なにぬねの 及对应片假名，共44个单字。汉字及助词须指定读音，不自动分词。假名和显式 IPA 的音频完全一致。将首个 ɾ 改为 l 时，仅重新合成 [15000,30000)。本例采用固定速度，尚未听评或在实际 DAW 测试。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
