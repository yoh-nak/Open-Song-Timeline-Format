# Offline singing I/O · 0.2 draft

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/negotiation.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/negotiation.md) [![Español](../../../../../images/nav/lang-es.svg)](negotiation.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/negotiation.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/negotiation.md)

[Español](#es)


[シンガー切り替え / Singer switching / Cambio de cantante / 切换歌手](mapping.md)

[部分合成 / Partial renders / Síntesis parcial / 局部合成](range.md)

[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh)

[0.1](README.md) · [OSTF](../../../../../../examples/sdk/offline-singing/duet.ostf) · [Host](../../../../../../examples/sdk/offline-singing/negotiate.py) · [SDK adapter](../../../../../../sdk/python/src/ostf_sdk/_singing_transport.py) · [Python](../../../../../../examples/sdk/offline-singing/tone.py) · [Node](../../../../../../examples/sdk/offline-singing/harmonic.mjs) · [Checks](../../../../../../examples/sdk/offline-singing/check_negotiation.py)

<a id="ja"></a>
## 日本語

声部別にエンジンを選び、発音できない箇所を合成前に確認します。0.1 のホストはそのまま利用できます。0.2 は実験用のプロセス間通信で、OSTF 6.0.0 の規格と公開SDK APIは変えていません。

リポジトリ直下で実行します。最初の例は対応能力と未対応音素を表示し、音声ファイルを作りません。次の例は上声を Python、下声を Node.js で処理します。出力先には新しいフォルダーを指定してください。検査音のため、再生音量にご注意ください。

```powershell
$env:PYTHONPATH = "sdk/python/src"
$d = "examples/sdk/offline-singing"
python "$d/negotiate.py" --inspect "$d/duet.ostf" unused node "$d/harmonic.mjs"
python "$d/negotiate.py" --strict --route voice.lower '["node","examples/sdk/offline-singing/harmonic.mjs"]' "$d/duet.ostf" mixed
python "$d/check_negotiation.py"
python "$d/check.py"
```

PowerShell 7.3+ の標準引数渡しを想定。--strict を外すと未対応音素だけを無音にし、診断を残します。WAVは各 report.json の outputPcm.startFrame に置き、outputPcm.frameCount だけ再生します。先読みは処理遅延に加算しません。余韻の長さは声部ごとに変わります。

| 声部 | 処理遅延 | 先読み | 余韻 | WAVの長さ | 曲頭からの配置範囲 |
|---|---:|---:|---:|---:|---|
| 上声 Python | 0 | 0 | 0 | 39,000 | [21,000, 60,000) |
| 下声 Node.js | 256 | 64 | 960 | 39,960 | [21,000, 60,960) |

単位は48 kHzのフレーム。上声の子音の検査音は21,000、両声部の母音は24,000から。下声の余韻は試験用の減衰信号です。実機の遅延測定、歌唱品質、言語対応、実時間処理は未評価です。

<a id="en"></a>
## English

Use the commands above with a fresh output directory. The process transport, score subset, absolute source clock, unsupported-event diagnostics and mandatory silence in gaps are inherited from [0.1](README.md). The old host remains available. This opt-in draft uses trusted commands only. A command may be supplied after the destination or overridden per voice by --route VOICE JSON_ARGV. If omitted, the default is the Python probe. Query distinct commands before rendering. Reject unknown routes. No implicit downgrade, resampling or executable discovery.

1. Send `{"protocol":"offline-singing/0.2","operation":"capabilities"}` once per command. Echo both fields with a nonempty engineId, supportedIPA (unique strings), formats (array of complete format objects) and timing. The exact required format is `{"rateHz":48000,"channels":1,"format":"s16le"}`. Timing consists of latencyFrames, lookaheadFrames and tailFrames, each an integer in [0,96000]. Counts are fixed for that engine configuration.
2. --inspect returns voiceId, capabilities and unsupported event IDs, alphabets and symbols without rendering. --strict rejects unsupported events before any render call. Otherwise the engine must diagnose and mute them. A render request carries operation=render, the full capabilities snapshot, unsupported list and 0.1 score projection. The opaque requestId binds these fields. Echo it unchanged. The example processes reject a stale snapshot.
3. Reply with the 0.1 result fields under protocol offline-singing/0.2, plus engineId and timing. Echo the inventory unchanged. pcm describes the musical body. Base64 audio contains exactly latencyFrames of silent prefix, pcm.frameCount of body and tailFrames of release. Both counts apply even when the corresponding samples are silent. Lookahead is informational and adds no samples. The engine has the whole body and assumes silence beyond it for peak analysis.
4. The host checks identity, shape, length, prefix, body gaps and unsupported spans. Remove the prefix once. Preserve the full tail. WAV sample zero is pcm.startFrame. The report adds outputPcm with frameCount equal to body plus tail. A host mixing stems should extend the shorter one with silence. A tail may extend beyond the last note. Intermediate files are written only after all replies pass validation.

The Node timing probe uses a forward peak limiter over the current and next 64 available samples. Its 256-frame prefix and 960-frame fading replay are synthetic. The Python probe reports zero for all three counts. The measured duet starts at frame 21000, both vowel markers start at 24000, and the WAVs end exclusively at 60000 and 60960. This checks placement, not commercial engine latency, speech quality, language coverage or real-time performance.

<a id="es"></a>
## Español

La primera orden consulta las capacidades sin generar audio. La segunda asigna Python a la voz superior y Node a la inferior. Con --strict se rechaza cualquier fonema incompatible antes de sintetizar. El host elimina 256 fotogramas de latencia de la voz inferior, conserva 960 de cola y no desplaza la señal por los 64 de anticipación. Coloque ambos WAV en el fotograma 21000 según outputPcm. Las vocales empiezan en 24000. Solo se probaron señales sintéticas, sin evaluar calidad vocal, idiomas ni tiempo real.

<a id="zh"></a>
## 简体中文

第一条命令只查询能力，不生成音频。第二条命令将高声部分配给 Python，低声部分配给 Node。使用 --strict 时，遇到不支持的音素会在合成前停止。主机去除低声部的 256 帧延迟，保留 960 帧尾音，不再扣除 64 帧前瞻。根据 outputPcm 将两个 WAV 放在第 21000 帧。元音都从第 24000 帧开始。仅测试了合成信号，未评估歌声质量、语言覆盖或实时性能。

Machine-assisted text · 機械支援による記述 · Texto asistido por máquina · 机器辅助编写
