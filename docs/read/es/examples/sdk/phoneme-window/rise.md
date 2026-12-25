# --short-s-rise · IPA /s/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/rise.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/rise.md) [![Español](../../../../../images/nav/lang-es.svg)](rise.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/rise.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/rise.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_short_s_rise.py) · [--gap-s-rise](gap-s.md) · [--isolated-s-rise](gaps.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · compact-wide / extended

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_short_s_rise.py build/short-demo
```

```text
--glottal --isolated-s-rise --short-s-rise
probe ms    1 2 4 6 8 10 12 16 20 24 32 40 48 60 72 96 102 125
score       す  ah     | s       i
frame                 103600   105600
```

| Whole /s/ RMS vs off (worst dB) | Previous | Short |
|---|---:|---:|
| Plain | −0.673 | −0.289 |
| --sibilant | −0.367 | −0.153 |

## en

Use a fresh folder. Keep the original ramp through 12 ms and from 102 ms. Between them, add 1 ms of rise per 10 ms of extra gate beyond 12 ms, starting at 3 ms. Only applies at a voice reset. In 72 isolated probes, 36 retained more energy and 36 matched. The opening (first eighth, capped at 3 ms) stayed over 3 dB below off. All 72 linked probes and all following vowels were unchanged. Eight exact score restarts. Each WAV plays off, previous and short with whole-take RMS matched. No listening, intelligibility, commercial DAW or realtime test.

## ja

新しい出力先で実行します。発声状態のリセット時だけ適用します。音素長12ミリ秒以下と102ミリ秒以上は従来どおりです。その間は3ミリ秒から始め、音素長が10ミリ秒延びるごとに立ち上がりを1ミリ秒延ばします。単独発音72条件のうち36条件で音量低下が小さくなり、36条件は同じでした。冒頭8分の1（最大3ミリ秒）は補正なしより3 dB以上低く、連続発音72条件と後続母音は不変でした。途中再開8件が一致しました。WAVは全体の実効値を合わせた補正なし、従来、新設定の順です。聴感、明瞭度、市販DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Solo se aplica al reiniciar la voz. Hasta 12 ms y desde 102 ms se mantiene la rampa anterior. Entre ambos límites se parte de 3 ms y se suma 1 ms por cada 10 ms adicionales. De 72 pruebas aisladas, 36 conservaron más energía y 36 coincidieron. El primer octavo, limitado a 3 ms, quedó más de 3 dB por debajo del modo desactivado. Sin cambios en 72 enlaces ni en las vocales siguientes. Ocho reanudaciones exactas. WAV con RMS global igualado, sin ajuste, anterior y nuevo. Sin pruebas de escucha, inteligibilidad, DAW comercial ni tiempo real.

## zh

使用新目录。仅在发声重置时应用。音素时长不超过 12 毫秒或至少 102 毫秒时沿用原渐入。中间从 3 毫秒开始，每延长 10 毫秒增加 1 毫秒。72 项单独发音中 36 项保留更多能量，36 项不变。开头八分之一（最长 3 毫秒）比关闭时低 3 dB 以上。72 项连读和后续元音不变。八次恢复一致。WAV 按整段 RMS 匹配，依次关闭、原设置、新设置。未测听感、清晰度、商业 DAW 或实时处理。
