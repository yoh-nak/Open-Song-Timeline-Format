# --cycle-s-release · IPA /isa/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/cycle-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/cycle-s.md) [![Español](../../../../../images/nav/lang-es.svg)](cycle-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/cycle-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/cycle-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host](../../../../../../examples/sdk/phoneme-window/gate_release.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_cycle_s.py) · [--s-gate](multi-s.md) · [Metric](gate-s.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · compact / extended

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_cycle_s.py build/cycle-s-demo
```

```text
--gate-s-release → --cycle-s-release
select(pcms, edges) -> (take_index, costs_db)
いさい       i   | s   a      | i
clip tick   0   24  40     88
extra /isa/   MIDI 52 56 60 63 65 68 71 76 × 22/28 ticks × −60/0/+60 cents × 2
```

| Peak level change (dB) | Off | Gate | Cycle |
|---|---:|---:|---:|
| compact /isa/ MIDI 64 | 6.293 | 6.595 | 6.081 |
| extended /isa/ MIDI 64 | 5.990 | 4.553 | 4.547 |
| Original 90 median | 5.320 | 3.983 | 4.041 |
| Extra 96 median | 5.559 | 4.918 | 4.605 |
| Extra worse than off | — | 17 | 6 |

## en

Use a fresh folder. Settle gain up to one nominal MIDI period early, capped at one third of the release. All original 90 probes improved over off. The extra sweep still had six increases, up to 0.585 dB. For offline comparison supply aligned, equal-length decoded sample arrays with the baseline first and relative frame offsets with 720 frames before and 528 after. Invalid extents raise ValueError. Reject candidates worse at any supplied gate or beyond ±3 dB of local baseline RMS. Minimize summed peak changes, breaking ties by input order. Keep the selected take and checkpoints together. Extra selections were 4 off, 32 gate and 60 cycle for separate single-gate trials. The WAVs play gate then cycle at matched RMS. Six cycle restarts matched. No listening, DAW, realtime or speed tests.

## ja

新しい出力先で実行します。減衰区間の3分の1を上限に、MIDI音高から求めた1周期分だけ早く減衰を終えます。元の90条件はすべて補正なしより音量変化が小さくなりました。追加96条件では6件で増加し、最大増加は0.585 dB未満です。オフライン比較では同じスコアを同じ位置から合成した等長のサンプル列を基準音から順に渡します。境界は音声先頭からの相対フレームで、前720・後528フレームが必要です。範囲不正はValueErrorです。指定した境界のいずれかで悪化する候補や、局所実効値が基準の±3 dBを外れる候補を除き、最大変化の合計が最小の音声を選びます。同点では入力順を優先します。再開状態も同じ候補のものを使います。追加の単独境界試験では補正なし4、従来32、周期対応60件を選択しました。比較WAVは従来方式、周期対応の順で実効値を合わせています。途中再開6件が一致しました。試聴、DAW、リアルタイム処理、速度は未検証です。

## es

Use una carpeta nueva. La atenuación termina hasta un periodo MIDI antes, con un máximo de un tercio de su duración. Mejoraron las 90 pruebas iniciales frente al modo desactivado. En 6 de las 96 adicionales aumentó el cambio hasta 0,585 dB. Entregue muestras alineadas de igual longitud, referencia primero, y posiciones relativas con 720 muestras antes y 528 después. Límites inválidos producen ValueError. Se excluyen tomas que empeoran algún límite o superan ±3 dB de RMS local. Se minimiza la suma de cambios máximos y se prioriza el orden de entrada. Conserve la toma con sus estados. Se eligieron 4 referencias, 32 anteriores y 60 nuevas. Los WAV comparan anterior y nueva con RMS igualado. Seis reanudaciones exactas. Sin pruebas auditivas, DAW, tiempo real ni velocidad.

## zh

使用新目录。按 MIDI 音高提前最多一个周期结束衰减，上限为衰减时长的三分之一。原 90 项均优于关闭状态，新增 96 项中仍有 6 项增大，最大增幅小于 0.585 dB。传入对齐等长的采样数组，基准在前，边界为相对帧号，前后须有 720 和 528 帧。范围无效会触发 ValueError。任一边界恶化或局部 RMS 超出基准 ±3 dB 的候选均排除。选峰值变化总和最小者，同分按输入顺序。保留同一版本音频和状态。新增测试选出基准 4 项、旧版 32 项、新版 60 项。WAV 先旧后新，已匹配 RMS。六次恢复一致。未做听评、DAW、实时或速度测试。
