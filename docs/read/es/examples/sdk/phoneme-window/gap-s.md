# --gap-s-rise · /ɑ/ → /s/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/gap-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/gap-s.md) [![Español](../../../../../images/nav/lang-es.svg)](gap-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/gap-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/gap-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_gap_s_rise.py) · [--gap-s-join](join-s.md) · [--short-s-rise](rise.md) · [gap_plan](gaps.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · offline-singing/0.2

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_gap_s_rise.py build/gap-rise-demo
```

```text
--glottal --isolated-s-rise --short-s-rise --gap-s-rise
frame        103500 103600            105600
lead       ɑ───────|     |s───────────|i
gap probes   0 1 48 96 240 480 720 960 1200 1439 1440 1920 frames
```

| /s/ frames | compact-wide plain Δ dB | extended --sibilant Δ dB |
|---|---:|---:|
| 576 | 12.41 → 9.85 | 19.54 → 18.61 |
| 2000 | 20.42 → 9.85 | 29.05 → 20.81 |
| 4800 | 30.81 → 9.85 | 39.27 → 20.81 |

## en

Use a new folder. After a vowel, scale the extra attack attenuation in dB by a smooth transition over 30 ms of rest. A new checkpoint format preserves gap length. The table compares the first 3 ms RMS between connected and one-frame-gap probes, before and after. A substantial reset difference remains. The columns combine different singers and friction modes. In 72 probes, connected and ≥30 ms cases and all following vowels stayed identical. Two partial renders and four restarts matched. Matched WAVs play previous then new with 100 silent frames. No listening, intelligibility, DAW or realtime tests.

## ja

新しい出力先を使います。母音後の休符が30ミリ秒に達するまで、子音冒頭の追加減衰量をデシベル単位で滑らかに増やします。休符長を保存するため再開状態の形式が変わります。表は連続発音と1フレーム休符で /s/ 冒頭3ミリ秒の実効値がどれだけ異なるかを補正前後で示します。リセットによる差は残ります。列ごとに歌手と摩擦音の処理方式が異なります。72条件で、連続発音、30ミリ秒以上の休符の例、全後続母音は不変でした。差分合成2件、途中再開4件が一致しました。比較WAVは100フレームの無音を保ち、実効値を合わせた従来、新設定の順です。聴感、明瞭度、DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Tras una vocal se aumenta gradualmente la atenuación adicional en dB hasta una pausa de 30 ms. El estado nuevo guarda la pausa. La tabla compara el RMS de los primeros 3 ms entre enlace y pausa de una muestra, antes y después. Persiste una diferencia al reiniciar. Las columnas combinan voces y modos de fricción distintos. En 72 pruebas no cambiaron los enlaces, las pausas de al menos 30 ms ni las vocales posteriores. Dos síntesis parciales y cuatro reinicios exactos. WAV con 100 muestras de silencio y RMS igualado, anterior y nuevo. Sin escucha, inteligibilidad, DAW ni tiempo real.

## zh

使用新目录。元音后的间隔在 30 毫秒以内时，按间隔长度平滑增加起音附加衰减量（dB）。新恢复状态保存间隔长度。表格比较调整前后连读和一帧间隔时 /s/ 前 3 毫秒的 RMS 差。重置造成的差异仍然存在，两列同时使用不同歌手和摩擦音模式。72 项测试中连读、至少 30 毫秒的间隔和所有后续元音均不变。两次差分合成、四次恢复完全一致。WAV 保留 100 帧静音，匹配 RMS，先旧后新。未测听感、清晰度、DAW 或实时处理。
