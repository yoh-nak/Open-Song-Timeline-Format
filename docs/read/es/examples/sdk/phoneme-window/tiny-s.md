# --brief-vowel-s · V → /s/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/tiny-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/tiny-s.md) [![Español](../../../../../images/nav/lang-es.svg)](tiny-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/tiny-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/tiny-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Test](../../../../../../examples/sdk/phoneme-window/check_brief_vowel_s.py) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [--short-vowel-s](body-s.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · offline-singing/0.2 · mono 48 kHz s16le

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_brief_vowel_s.py build/brief-demo
```

```text
--glottal --isolated-s-rise --short-s-rise --gap-s-rise --gap-s-join --short-vowel-s --brief-vowel-s
tick 1828                               1840             1920
     | 48 |       204 frames       | 48 |       /s/       | V
gain |  1 |  1 + g sin²(πt)        |  1 |        1        | 1
```

| 300 frames · RMS dBFS | no join | --short-vowel-s | + --brief-vowel-s |
|---|---:|---:|---:|
| compact-wide | −20.615 | −23.128 | −20.615 |
| extended | −19.032 | −21.732 | −19.123 |

3…12 ms × (48 /o/, 60 /i/, 71 /ɑ/, 76 /a/) × 2 · /s/ 42 ms · levels.json  
compact-wide.wav, extended.wav · A 625 ms · silence 250 ms · B 625 ms

## en

Optional offline example. For reset vowels strictly between 3 and 12 ms before anticipatory /s/, a parallel filter estimates energy without the early release. Only the center gets up to 55% more amplitude. Both 1 ms edges stay fixed. Compare the previous join (A) with this option (B). Median absolute RMS difference from no join fell from 2.04 to 0.39 dB across 80 probes, 62 closer and 18 unchanged. At 5 ms /o/ still lost up to 7.75 dB. Four resumes and two partial edits matched full output. No listening, external DAW or realtime test.

## ja

オフラインの試験用オプションです。先行する /s/ の直前で、初期状態から始まる3ミリ秒超12ミリ秒未満の母音を対象に、早期減衰がない場合の音量を並列フィルターで推定します。両端の各1ミリ秒を保ち、中央の振幅を最大55%増やします。試聴順は従来の接続処理（A）、今回の補正あり（B）です。接続処理なしを基準にしたRMS差の絶対値の中央値は2.04から0.39 dBに縮まり、80条件中62条件で改善、18条件で不変でした。5ミリ秒の /o/ では最大7.75 dBの低下が残ります。再開4件と部分編集2件は全体合成と一致しました。聴感、外部DAW、リアルタイム動作は未評価です。

## es

Ejemplo opcional sin conexión. Para vocales con estado inicial limpio de más de 3 y menos de 12 ms antes de /s/ anticipada, un filtro paralelo estima la energía sin caída anticipada. El centro gana hasta un 55 % de amplitud y se conserva 1 ms en cada extremo. A usa la unión previa y B añade la corrección. La mediana de la diferencia RMS absoluta respecto a la señal sin unión bajó de 2,04 a 0,39 dB. De 80 casos, 62 mejoraron y 18 quedaron iguales. La /o/ de 5 ms aún perdió hasta 7,75 dB. Cuatro reanudaciones y dos ediciones parciales coincidieron con el resultado completo. Sin evaluación auditiva, DAW externa ni pruebas en tiempo real.

## zh

离线示例的可选功能。对于提前发出的 /s/ 之前从初始状态开始、时长大于 3 且小于 12 毫秒的元音，并行滤波器估计没有提前衰减时的能量。中央振幅最多增加 55%，两端各保留 1 毫秒。A 为原有衔接，B 加入补偿。相对无衔接处理的 RMS 绝对差中位数从 2.04 降至 0.39 dB。80 项中 62 项改善，18 项不变。5 毫秒的 /o/ 仍最多降低 7.75 dB。4 次恢复和 2 次局部编辑与完整合成一致。未验证听感、外部 DAW 或实时运行。
