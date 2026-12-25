# 24 kHz · 120 → 80 → 150 → 120 BPM

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/tempo.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/tempo.md) [![Español](../../../../../images/nav/lang-es.svg)](tempo.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/tempo.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/tempo.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Python](../../../../../../examples/sdk/singing/check_tempo.py) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [MIDI](import-smf.md) · [PCM](window.md)

```powershell
$env:PYTHONPATH = "sdk/python/src"
python -X utf8 examples/sdk/singing/check_tempo.py build/tempo-preview24
python -X utf8 examples/sdk/singing/preview.py build/tempo-window --score build/tempo-preview24/steps.ostf --tracks lead upper lower --frames 14500 1000 --vowel-link lead lead0 lead1 100
```

```text
steps.ostf    PPQ 960           3 voices
tick           0       480     960      1920     2880    …   7680
BPM            120     80      150               120
frame          0       6000    15000    24600    34200   …   94200
lead           |───── a ──────|─── o ──|── mi ──|
upper          |───── a ──────|─── o ──|── mi ──|
lower          |───── a ──────|─── o ──|── mi ──|
```

Windows x64 · CPython 3.12.14 · steps.wav · PCM16 mono · 3.925 s · steps.mid · SMF 1

## en

The first note slows halfway through. Its end stays at frame 15000 in all voices. The 100 ms link covers [13800,16200). The CLI window starts at 14500 and ends before 15500. It uses a lead link only. The test WAV uses links on all tracks, warm/bright/warm and lead vibrato.

Use 1–256 ordered tempo entries starting at tick zero, each with only `at` and `bpm` (1–1000), before the score end. No ramps. Round cumulative time once to the nearest output frame, ties to even. For multiple tempos, `plan.json` lists `tempoMap[].startFrame`. MIDI uses one simple meter. Check `midiTempoMap[].rounded` for integer microsecond rounding per quarter. Unrepresentable rates stop MIDI export. The 24 note gates survived MIDI readback. Four partial renders matched full PCM. No DAW, listening or real-time test.

## ja

最初の「あ」の途中でテンポを落とし、全声部が15000フレーム目で「お」に移ります。100ミリ秒の連結区間は [13800,16200) です。上のCLI例は主旋律だけをつなぎ、[14500,15500) を出力します。試験用の steps.wav は全声部をつなぎ、順に warm、bright、warm を使い、主旋律にビブラートを加えています。

テンポは先頭を0ティックとし、曲末より前に昇順で1〜256件指定します。各項目は `at` と `bpm`（1〜1000）だけを持ち、連続的な速度変化には対応しません。累積時間を出力フレームに一度だけ丸め、ちょうど中間なら偶数側を選びます。複数テンポの位置は `plan.json` の `tempoMap[].startFrame` に記録します。MIDIは単一拍子です。四分音符の長さを整数マイクロ秒に丸めた箇所は `midiTempoMap[].rounded` で確認できます。表現範囲外ならMIDI出力を停止します。読み戻した24音の開始と終了、途中4区間のPCMが一致しました。実DAW、聴感、リアルタイムは未検証です。

## es

La primera nota se ralentiza a mitad de camino y termina en la muestra 15000 en las tres voces. El enlace de 100 ms abarca [13800,16200). El ejemplo CLI enlaza solo la melodía y extrae [14500,15500). El WAV de prueba enlaza las tres voces, con warm/bright/warm y vibrato en la melodía.

Use de 1 a 256 entradas en orden creciente desde el tick cero y antes del final, solo con `at` y `bpm` (1–1000). Sin rampas. El tiempo acumulado se redondea una vez, al par en empates. Con varios tempos consulte `tempoMap[].startFrame` en `plan.json`. MIDI usa un solo compás. `midiTempoMap[].rounded` indica redondeo a microsegundos por negra. Un valor no representable detiene la exportación. Coincidieron las 24 notas al releer MIDI y cuatro intervalos PCM. Sin pruebas de DAW, escucha ni tiempo real.

## zh

第一个音符中途减速，三个声部都在第 15000 帧进入下一个音符。100 毫秒连接覆盖 [13800,16200)。命令行示例只连接主旋律并输出 [14500,15500)。测试 WAV 连接全部声部，依次使用 warm、bright、warm，并为主旋律添加颤音。

指定 1–256 个严格递增的速度事件，从第 0 tick 开始且早于曲末。每项仅含 `at` 和 `bpm`（1–1000），不支持渐变。累计时间只在输出时舍入一次，恰好居中时取偶数。多个速度事件的位置见 `plan.json` 的 `tempoMap[].startFrame`。MIDI 限单一拍号。每四分音符时长是否舍入到整数微秒见 `midiTempoMap[].rounded`，超出范围时停止导出。回读 MIDI 的 24 个音符起止时间和四段 PCM 均一致。未验证真实 DAW、听感或实时运行。

Machine-assisted translations · 機械翻訳補助 · Traducciones asistidas · 机器辅助翻译
