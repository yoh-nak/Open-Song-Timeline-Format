# /p t k/ · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/stops.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/stops.md) [![Español](../../../../../images/nav/lang-es.svg)](stops.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/stops.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/stops.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_stops.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_stops.py build/stops24
```

```text
kana.ostf      ぱ   た   か   ピ   キ   て   ぷ   く
explicit.ostf  pa   ta   ka   pi   ki   te   pɯ   kɯ
tree.ostf      た   か   い   木   の   う   え   に
               ta   ka   i    ki   no   ɯ    e    ni
```

Windows x64 · CPython 3.12.14 · D4 · PCM16 · warm.wav / bright.wav · RMS 3000

| IPA | first nonzero frame | warm ΣΔx²/Σx² | bright ΣΔx²/Σx² |
|---|---:|---:|---:|
| pa |303|0.360|0.404|
| ta |253|1.539|1.912|
| ka |370|0.564|0.699|

## en

Each onset has a closure, a burst and aspiration shaped by the next vowel. The table measures the first 144 samples from the burst. Explicit IPA takes priority. Without phonetics the preview matches one kana from ぱぴぷぺぽ, たてと, かきくけこ or their katakana counterparts, using the reading before display text. No general text conversion. Compare warm-tree.wav and bright-tree.wav for a melody with dynamics, vibrato and breath. Previously unsupported syllables rendered as schwa. Tested at fixed tempo. No intelligibility or DAW test.

## ja

閉鎖、破裂、次の母音に合わせた息を順に合成します。表は最初の非ゼロ位置と、そこから144サンプルの波形変化量です。明示したIPAが優先されます。音素がなければ読みを使い、読みもなければ表示文字を使います。今回追加したのは「ぱぴぷぺぽ・たてと・かきくけこ」と対応するカタカナの1文字単位です。[「ち」「つ」](affricates.md#ja)は別の例で扱います。漢字の自動読みは対象外です。旧版では未対応音節を ə に置き換えていました。warm-tree.wav と bright-tree.wav では「高い木の上に」に強弱、ビブラート、語尾の息を加えています。一定テンポで検証し、聞き取りやすさと実DAWは未検証です。

## es

Se sintetizan cierre, explosión y aspiración según la vocal siguiente. La tabla mide las primeras 144 muestras desde la explosión. Se prioriza el IPA explícito. Sin fonética se busca un kana en la lectura o, si falta, en el texto visible. Se añaden ぱぴぷぺぽ, たてと y かきくけこ y sus equivalentes en katakana. Antes se sustituían por ə. Compare warm-tree.wav y bright-tree.wav con dinámica, vibrato y aire final. Prueba a tempo fijo. No se ha probado la inteligibilidad ni el uso en DAW.

## zh

依次合成闭塞、爆破和随元音变化的送气。表中测量了首个非零采样位置及从该处开始的144个采样的波形变化。优先使用显式 IPA。没有音素时匹配读音，缺少读音时使用显示文本。新增单个假名 ぱぴぷぺぽ、たてと、かきくけこ 及对应片假名。旧版将这些音节替换为 ə。请比较加入强弱、颤音和尾音气声的 warm-tree.wav 与 bright-tree.wav。本例采用固定速度，尚未验证可懂度及实际 DAW。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
