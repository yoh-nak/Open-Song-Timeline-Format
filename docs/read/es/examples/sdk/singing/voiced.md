# /b d ɡ/ · 24 kHz

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/voiced.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/voiced.md) [![Español](../../../../../images/nav/lang-es.svg)](voiced.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/voiced.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/voiced.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_voiced.py) · [CLI](../../../../../../examples/sdk/singing/preview.py)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_voiced.py build/voiced24
python -X utf8 examples/sdk/singing/preview.py build/take-voiced --score build/voiced24/voice.ostf --tracks lead --independent-attacks --vibrato lead 5.5 20 --dynamics lead 3 6 --breath lead 170 0.7
```

```text
僕の歌声だ     ぼ   く   の   う   た   ご   え   だ
IPA            bo   kɯ   no   ɯ    ta   ɡo   e    da
old            ə    kɯ   no   ɯ    ta   ə    e    ə
```

Windows x64 · CPython 3.12.14 · D4 · PCM16 RMS [192,540) · 8–22.5 ms

| /a/ | b | d | ɡ |
|---|---:|---:|---:|
| warm |2831|2992|3013|
| bright |2759|2788|2888|

## en

The preview keeps a quiet periodic source during closure, then blends a burst into the vowel. The table measures closure RMS in isolated notes. The example checks eight vowels and 26 kana. Use IPA ɡ (U+0261). Latin g is not an alias. Unsupported syllables still produce a warning and schwa.

With vibrato, earlier edits can shift later oscillator phase. Optional `--independent-attacks` records `independentAttacks: true` in plan.json and restarts oscillator and noise on separate attacks while preserving legato. Default off. This isolates phase and noise only. Timing, dynamics and shared score edits can still affect other notes. The CLI defaults to full audio. [--frames](window.md#en) No score or MIDI change. Tested at fixed tempo. Listening and DAW tests pending.

## ja

閉鎖中に弱い声を保ち、破裂を経て母音に移ります。表は単音の閉鎖中の実効値です。母音8種類と仮名26文字を検査しました。IPA の ɡ（U+0261）を使います。英字 g は自動変換せず、未対応音節は警告付きで ə に置き換えます。

ビブラート使用時は発音の編集で後続音の位相が変わることがあります。任意の `--independent-attacks` は plan.json に `independentAttacks: true` を記録し、独立した歌い出しで振動と雑音を初期化します。レガートは維持します。初期設定は無効です。時刻、強弱、共有歌詞などの編集は他の音にも影響します。CLI は既定で全曲を合成します。 [--frames](window.md#ja)スコアとMIDIには設定を追加しません。一定テンポで検証し、聴感と実DAWは未検証です。

## es

La voz mantiene una vibración débil durante el cierre y pasa por una explosión hacia la vocal. La tabla muestra el valor eficaz durante el cierre. Se probaron ocho vocales y 26 kana. Use ɡ (U+0261). La g latina no es equivalente. Las sílabas no admitidas generan una advertencia y ə.

Con vibrato una edición puede desplazar la fase posterior. La opción `--independent-attacks` guarda `independentAttacks: true` en plan.json y reinicia la fase y el ruido en ataques separados, respetando el legato. Está desactivada por defecto. Los cambios de tiempo, dinámica o letra compartida pueden afectar a otras notas. Por defecto se procesa la pista completa. [--frames](window.md#es) No cambia el archivo OSTF ni MIDI. Prueba a tempo fijo. Faltan pruebas auditivas y en DAW.

## zh

闭塞期间保持微弱的周期性发声，随后经爆破过渡到元音。表中为单音闭塞阶段的均方根值。已测试8种元音和26个假名。请使用 IPA ɡ（U+0261）。不自动转换拉丁字母 g。不支持的音节会给出警告并替换为 ə。

使用颤音时，编辑可能改变后续音符的相位。可选参数 `--independent-attacks` 在 plan.json 中记录 `independentAttacks: true`，独立起音时重置振动和噪声，保留连音。默认关闭。时间、强弱和共享歌词的修改仍会影响其他音符。CLI 默认渲染整条音轨。 [--frames](window.md#zh)OSTF 与 MIDI 不变。本例采用固定速度，尚未听评或在实际 DAW 测试。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
