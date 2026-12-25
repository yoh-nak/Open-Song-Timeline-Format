# --short-vowel-s · V → /s/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/body-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/body-s.md) [![Español](../../../../../images/nav/lang-es.svg)](body-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/body-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/body-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_vowel_s.py) · [--brief-vowel-s](tiny-s.md) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--gap-s-join](join-s.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_short_vowel_s.py build/short-vowel-demo
```

```text
--glottal --isolated-s-rise --short-s-rise --gap-s-rise --gap-s-join --short-vowel-s
              102500       103200     103600           105600
BPM           60           120
lead          | ɑ                     | s              | i
probe ms      6 8 10 12 16 20 24 30 40 60 × s 8 42 80
MIDI / IPA    48/o 60/i 71/ɑ 76/a
```

| 1100-frame /ɑ/ RMS dBFS | Without join | Join | Join + support |
|---|---:|---:|---:|
| compact-wide | −15.959 | −18.837 | −16.686 |
| extended --sibilant | −14.406 | −16.942 | −14.803 |

## en

Use a fresh folder. Support the middle of a vowel longer than 8 ms and shorter than 58 ms within the engine lookahead. Gain increases by at most 30%. The table uses raw PCM. WAV comparisons match whole-take RMS and play join then join with support. Relative to no join, median absolute vowel level difference fell from 2.11 to 0.73 dB. Of 240 direct probes, 168 moved closer and 72 stayed identical. The 6 ms case still lost up to 5.23 dB. Following s, vowel and states were unchanged. Four exact restarts and two matching partial edits. No listening, intelligibility, DAW or realtime tests.

## ja

新しい出力先で実行します。8ミリ秒より長く58ミリ秒未満の母音で、エンジンが先読みできる範囲に限り、中央のゲインを最大30%上げます。表は元のPCMで測定しました。比較WAVは全体の実効値を合わせ、接続補正のみ、母音補正を追加した音声の順です。接続補正なしを基準とした母音の音量差の絶対値は、中央値で2.11 dBから0.73 dBに縮まりました。直接合成240条件のうち168条件で基準に近づき、72条件は同じでした。6ミリ秒の母音には最大5.23 dBの低下が残ります。後続の /s/ と母音、再開状態は不変でした。途中再開4件と差分編集2件が全体合成と一致しました。聴感、明瞭度、DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Entre 8 y 58 ms, sin incluir los límites, se refuerza el centro de la vocal hasta un 30 % dentro de la anticipación disponible. Tabla con PCM original. WAV con RMS global igualado, primero enlace y luego enlace con refuerzo. Frente al modo sin enlace, la mediana de la diferencia absoluta pasó de 2,11 a 0,73 dB. De 240 pruebas, 168 se acercaron y 72 no cambiaron. A 6 ms aún se pierden hasta 5,23 dB. La s, la vocal posterior y los estados no cambiaron. Cuatro reinicios y dos ediciones parciales exactas. Sin escucha, inteligibilidad, DAW ni tiempo real.

## zh

使用新目录。对长于 8 毫秒且短于 58 毫秒的元音，仅在前瞻范围内将中段增益提高最多 30%。表格使用原始 PCM。WAV 匹配整体 RMS，先播放仅连接处理，再播放增加元音补偿的版本。与关闭连接处理相比，绝对电平差中位数从 2.11 降至 0.73 dB。240 项中 168 项更接近基准，72 项不变。6 毫秒时仍最多降低 5.23 dB。后续 s、元音和恢复状态不变。四次恢复和两次差分编辑与完整合成一致。未测听感、清晰度、DAW 或实时处理。
