# --s-gate · IPA /isasa/

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/phoneme-window/multi-s.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/phoneme-window/multi-s.md) [![Español](../../../../../images/nav/lang-es.svg)](multi-s.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/phoneme-window/multi-s.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/phoneme-window/multi-s.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Engine](../../../../../../examples/sdk/offline-singing/continuous.py) · [Host](../../../../../../examples/sdk/phoneme-window/gate_release.py) · [Test](../../../../../../examples/sdk/phoneme-window/check_multi_gate_s.py) · [Metric](cycle-s.md)

Machine-assisted translations · 機械翻訳支援あり · Traducciones asistidas · 机器辅助翻译

Windows x64 · CPython 3.12.14 · mono 48 kHz s16le · 60 BPM

```powershell
$env:PYTHONPATH = "sdk/python/src;examples/sdk/offline-singing"
python -B -X utf8 examples/sdk/phoneme-window/check_multi_gate_s.py build/multi-s-demo
```

```text
plan_gates(takes, event_ids) -> (plan, edges)
--gate-s-release --s-gate=s.lead=cycle --s-gate=s.last=gate
いささ          i   s.lead  a   s.last  a
relative frame  0   1200        4400
```

| Peak change in dB | Off | Gate | Cycle | Mixed | Selected take |
|---|---:|---:|---:|---:|---|
| compact | 6.293 / 4.828 | 6.595 / 3.689 | 6.081 / 3.715 | 6.081 / 3.706 | mixed |
| extended | 5.990 / 5.609 | 4.553 / 4.178 | 4.547 / 4.261 | 4.547 / 4.190 | gate |

## en

Use a fresh folder. Supply verified off, gate and cycle takes in order for the same part and singer. Incompatible inputs raise ValueError. Override individual events with off, gate or cycle. Others use gate. Render the proposal again because earlier events affect later ones. Keep one whole take with its states. Eight mixed resumes matched exactly and harmony PCM stayed identical. WAVs play off then selected at matched RMS. No listening, DAW or realtime tests.

## ja

新しい出力先で実行します。同じ声部・シンガーの検証済み音声を off、gate、cycle の順に渡します。不一致は ValueError です。イベントごとに off、gate、cycle を指定でき、省略時は gate です。先行音の処理が後続音に影響するため、提案を再合成し、音声と再開状態を丸ごと選びます。混合方式で途中再開8件が完全一致し、コーラスのPCMも不変でした。WAVは実効値を合わせた補正なし、採用音の順です。試聴、DAW、リアルタイムは未検証です。

## es

Use una carpeta nueva. Entregue tomas verificadas de la misma parte y voz en orden off, gate y cycle. Una incompatibilidad genera ValueError. Cada evento admite off, gate o cycle con gate por defecto. Vuelva a sintetizar la propuesta porque cada evento puede afectar al siguiente. Conserve la toma completa con sus estados. Ocho reanudaciones mixtas exactas y coro idéntico. WAV con RMS igualado, primero off y luego la selección. Sin escucha, DAW ni tiempo real.

## zh

使用新目录。依次提供同一声部和歌手已验证的 off、gate、cycle 三个版本。不匹配会触发 ValueError。每个事件可选 off、gate 或 cycle，默认 gate。前音会影响后音，因此重新合成方案，整段音频和状态一起选择。混合方案八次恢复完全一致，和声 PCM 不变。WAV 匹配 RMS，先关闭再播放选中版本。未做听评、DAW 或实时测试。
