# offline-singing/0.2 · paired-velocity/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/receive-velocity.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/receive-velocity.md) [![Español](../../../../../images/nav/lang-es.svg)](receive-velocity.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/receive-velocity.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/receive-velocity.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[Export](../../../../../../examples/sdk/offline-singing/export_velocity.py) · [Receiver](../../../../../../examples/sdk/offline-singing/receive_velocity.mjs) · [Isolation test](../../../../../../examples/sdk/offline-singing/check_receive_velocity.py)

~~~powershell
$env:PYTHONPATH="sdk/python/src"
$d="examples/sdk/offline-singing"
python -B -X utf8 "$d/swap_si.py" duet
python -B -X utf8 "$d/remix_si.py" duet/original lead clip.lead lead.1 48 joined --then lead.2 48 --then lead.3 32 --then lead.4 64 --then lead.5 72 --then lead.6 32
$pin=python -B -X utf8 "$d/export_velocity.py" duet/original joined transfer
node "$d/receive_velocity.mjs" transfer $pin stored saved.wav
node "$d/receive_velocity.mjs" transfer $pin replay rebuilt.wav
python -B -X utf8 "$d/check_receive_velocity.py" duet
~~~

~~~text
Windows x64 · CPython 3.12.14 · Python SDK 1.1.27 · Node.js 24.19.0
plan.json + trusted SHA-256
  stored + stored.wav                     → saved.wav
  replay + edited.ostf + base.pcm + lead.pcm → rebuilt.wav
mono s16le 48000 Hz [28800,191280) · 162480 frames · 325004 bytes WAV
100 → 80 BPM @ tick 3360 / frame 100800 · PPQ 960
gain = (velocity − 96) / 8 dB · ramp 480 frames
joinedFrom → 960 frames centered on gate · t = i / 959 · smooth = t²(3 − 2t)
PCM = roundEven(base + (roundEven(lead × 10^(dB/20)) − lead) / 2)
~~~

## ja

[区間](slice-velocity.md#ja)

[連続した弱音の例](legato-velocity.md#ja)専用です。出力先には新しい名前を指定します。受け側に渡すのは Node.js のスクリプト、計画ファイル、信頼できる経路で伝えた計画のハッシュ、選んだ経路の素材です。ハッシュ単独では配布者を認証できません。stored は保存音声を照合して取り出します。replay は強弱適用前のミックスと主旋律から強弱を再計算します。歌声の再合成やOSTFPの新仕様は含みません。

同じWindows環境の別フォルダーで2通りの割り当てを検証しました。両経路でWAV全体が一致しました。素材の欠落や変更、時刻、接続元、減衰量の不一致は拒否しました。聴感、他OS、実機DAW、リアルタイム動作は未評価です。

## en

[Range](slice-velocity.md#en)

For the [joined soft vowels fixture](legato-velocity.md#en) only. Choose fresh output names. Send the Node.js script, plan, trusted plan hash and assets for the chosen mode. A hash alone does not authenticate a publisher. Stored mode verifies and copies audio. Replay recalculates gain from the pre-velocity mix and lead. This example neither synthesizes voices nor extends OSTFP.

Two assignments in separate folders on one Windows host yielded byte-identical WAVs in both modes. Missing or modified assets and inconsistent timing, joins or gain failed. Listening, other OSes, DAWs and real-time operation remain untested.

## es

[Tramo](slice-velocity.md#es)

Solo para el [ejemplo de vocales suaves](legato-velocity.md#es). Use destinos nuevos. Envíe el script de Node.js, el plan, su resumen por un canal de confianza y los materiales del modo elegido. El resumen por sí solo no autentica al distribuidor. Stored verifica y copia el audio. Replay recalcula la ganancia con la mezcla y la voz principal previas al ajuste. No sintetiza voces ni amplía OSTFP.

Dos asignaciones en carpetas separadas del mismo equipo Windows produjeron WAV idénticos en ambos modos. Se rechazaron materiales ausentes o alterados y discrepancias de tiempo, enlace o ganancia. Sin evaluar escucha, otros sistemas, DAW ni tiempo real.

## zh

[区间](slice-velocity.md#zh)

仅适用于[弱音连接示例](legato-velocity.md#zh)。请使用新的输出名称。传给接收方 Node.js 脚本、计划文件、通过可信渠道发送的计划哈希和所选模式的素材。仅凭哈希无法认证发布者。stored 核对并复制音频。replay 根据力度处理前的混音和主旋律重新计算增益。本例不重新合成人声，也不扩展 OSTFP。

在同一台 Windows 设备的独立目录验证了两种声部分配。两条路径均生成逐字节一致的 WAV。缺失或修改的素材、错误的时刻、连接来源或增益均被拒绝。尚未评估听感、其他系统、真实 DAW 和实时运行。
