# --gate-s-release · IPA

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/gate-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/gate-s.md) [![Español](../../../../../images/nav/lang-es.svg)](gate-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/gate-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/gate-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_gate_s.py) · [--cycle-s-release](cycle-s.md) · [Vowels](local-late-core.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono s16le 48 kHz · compact / extended

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_gate_s.py build/gate-s-demo
```

```text
--glottal + lookahead ≥30 ms → --gate-s-release
fast.ostf       あさい     a    | s   a     | i
ticks @ 60 BPM           0     32  56     112
V + s + a        V = a i u e o     MIDI 57 / 64 / 72
duration (ticks @ 960 PPQ)   24/16/48   32/24/64   40/36/32
```

| 90 direct probes | Off | On |
|---|---:|---:|
| Median peak 4 ms RMS change (dB) | 5.320 | 3.983 |
| compact /isa/ · MIDI 64 · 24/16/48 (dB) | 6.293 | 6.595 |

## en

Use a new folder. The optional release reduces glottal excitation in the second half of a vowel, up to 18 ms, before a contiguous same-unit IPA /s/ at the next note onset. Timing stays fixed. Gain state carries over. The maximum measured change in the first 10 ms of the next vowel was 0.835 dB. Compare 6 ms RMS windows spaced 4 ms apart starting from 15 ms before the gate. Peak change decreased in 89 cases and increased in the row above. Six score restarts matched audio and checkpoints. Each RMS-matched WAV plays off then on with a 0.5 s gap. No listening, intelligibility, DAW or realtime evaluation.

## ja

新規出力先で実行します。同じ歌詞単位で次の音符の先頭にIPA /s/ が続く場合に、前の母音の後半で最大18 msかけて声帯の振動を弱めるオプションです。発音時刻は固定です。音量の状態は次に引き継がれ、後続母音の冒頭10 msの音量変化は最大0.835 dB未満でした。境界の15 ms前から、4 ms離れた6 ms窓の実効値の差を調べました。最大変化は89件で減少し、表の /isa/ で増加しました。スコアの途中再開6件は音声と内部状態が一致しました。比較WAVは実効値を合わせ、無効、0.5秒の無音、有効の順に収録しています。試聴、聞き取りやすさ、DAW、リアルタイム処理は未検証です。

## es

Use una carpeta nueva. La opción atenúa la excitación glótica hasta 18 ms en la segunda mitad de la vocal antes de /s/ contigua en la misma unidad al inicio de la nota siguiente. Los tiempos se conservan. El cambio de nivel en los primeros 10 ms de la vocal siguiente fue inferior a 0,835 dB. Desde 15 ms antes del límite se compararon ventanas RMS de 6 ms separadas por 4 ms. El máximo bajó en 89 casos y subió en /isa/ según la tabla. Seis reanudaciones conservaron audio y estado. Los WAV alternan opción desactivada y activada con RMS igualado y 0,5 s de silencio. Sin pruebas auditivas, de inteligibilidad, DAW o tiempo real.

## zh

使用新目录。同一歌词单元的下一音符以相邻的 IPA /s/ 起音时，可在前一元音后半段用最多 18 ms 减弱声门激励。发音时间不变，后一元音前 10 ms 电平变化小于 0.835 dB。从边界前 15 ms 起比较相隔 4 ms 的 6 ms RMS 窗口。最大变化在 89 项中减少，在表中 /isa/ 一项中增加。六次恢复的音频和状态均一致。WAV 先关闭再开启，中间静音 0.5 秒，已匹配 RMS。未做听评、听辨、DAW 或实时测试。
