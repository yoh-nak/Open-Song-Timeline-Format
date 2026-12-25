# Singing host · singing-host/1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/singing-host.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/singing-host.md) [![Español](../../../../../images/nav/lang-es.svg)](singing-host.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/singing-host.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/singing-host.md)

[Español](#es)


[日本語](#ja) · [English](#en) · [Español](#es) · [简体中文](#zh) · 機械翻訳支援 / Machine-assisted / Traducción asistida / 机器辅助翻译

[OSTFP](singing-project.md) · [C++17](native-singing.md) · [OSTFPCM1](voice-session.md) · [Host](../../../../../../examples/sdk/offline-singing/singing_host.mjs) · [Worker](../../../../../../examples/sdk/offline-singing/singing_bridge.py) · [Test](../../../../../../examples/sdk/offline-singing/check_singing_host.mjs) · [Score](../../../../../../examples/sdk/offline-singing/duet.ostf) · [Formants](../../../../../../examples/sdk/offline-singing/continuous.py) · [Timing probe](../../../../../../examples/sdk/offline-singing/harmonic.mjs)

~~~powershell
$python = (Get-Command python).Source
node examples/sdk/offline-singing/check_singing_host.mjs $python new-output
~~~

~~~js
// Save beside singing_host.mjs and run with node demo.mjs <python-executable>
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { processEngine, singingHost, readBlock } from "./singing_host.mjs";
const local = name => fileURLToPath(new URL(name,import.meta.url));
const python = process.argv[2];
const host = singingHost(python, [
  ["voice.lead", processEngine(python, ["-B","-X","utf8",local("continuous.py"),"--singer","compact-unrounded"])],
  ["voice.lower", processEngine(process.execPath, [local("harmonic.mjs")])]
]);
const bytes = readFileSync(local("duet.ostf"));
const plan = await host.inspect(bytes);
if (!plan.ready) throw Error(JSON.stringify(plan.voices.map(v=>v.job.unsupported)));
const result = await host.render(bytes, plan);
const block = new Float32Array(512);
const count = readBlock(result, result.pcm.startFrame, block);
console.log(count, result.pcm, result.stems.map(s=>s.voiceId));
~~~

~~~text
Host ── inspect(score) ──► worker ── capabilities ──► host callbacks
     ◄── plan + unsupported ◄─────────────────────────┘
Host ── render(score, plan) ► worker ── recheck ──► render per voice
     ◄── aligned PCM + stems ◄──── validate all replies ──┘

48 kHz         21000     24000        36000               60000 60480 60960
voice.lead     | /s/     | /a/         120→60 BPM          | tail |
voice.lower    | silence | /a/                             | tail       |
~~~

## ja

[IPA → OSTFP → C#](voice-archive.md#ja)

[シンガーと声フォントの指定](voice-binding.md#ja)

[Node → C# · singing-stem-edit/1](stem-session.md#ja)

[refresh → C#](refresh-host.md#ja)

[C# · singing-stems/1](native-stems.md#ja)

外部アプリでスコアを開き、声部ごとに歌声エンジンを選ぶためのオフライン接続例。Windows、Node.js 24.19.0、Python 3.12.14、Python SDK 1.1.27 のソースで確認。上のコマンドはリポジトリまたは展開したキットのルートで実行し、新しい出力先に `plan.json` と `mix.wav` を作る。WAVの先頭をスコアの21000フレームに置く。上図の主旋律は母音合成、下声は時刻確認用の信号。自然さ、言語一般、実DAW、リアルタイム動作は未評価。

プラグイン側の処理はオーディオスレッド外で行う。声部IDに信頼できる関数を割り当て、各関数でエンジンの能力と合成応答を返す。実行コマンドはスコアから読まない。図の上段で歌詞、発音、IPA、ノート、音素時刻、ピッチと未対応音素を確認し、下段で同じ入力を再確認して合成する。未対応音素が1つでもあれば全声部を止める。音源やモデルを変更したらエンジンIDか能力情報も更新する。後述の通信仕様を参照。

## en

[IPA → OSTFP → C#](voice-archive.md#en)

[Select singer and voice font](voice-binding.md#en)

[Node → C# · singing-stem-edit/1](stem-session.md#en)

[refresh → C#](refresh-host.md#en)

[C# · singing-stems/1](native-stems.md#en)

Offline reference for assigning trusted callbacks to score voice IDs outside the audio thread. Run the command at the repository or extracted kit root with a fresh output folder. Windows, Node.js 24.19.0, Python 3.12.14 and Python SDK 1.1.27 sources tested. Place the first sample of `mix.wav` at frame 21000. The diagram shows a formant lead and a timing probe below it. The plan in `plan.json` carries the projected lyrics, pronunciation, IPA, note and phoneme timing, pitch and diagnostics. Any unsupported event blocks the whole render. Change the engine identity or capabilities when changing resources. No real DAW, live, listening or general language claim.

## es

[IPA → OSTFP → C#](voice-archive.md#es)

[Elegir cantante y voz](voice-binding.md#es)

[Node → C# · singing-stem-edit/1](stem-session.md#es)

[refresh → C#](refresh-host.md#es)

[C# · singing-stems/1](native-stems.md#es)

Ejemplo sin conexión para asignar funciones de confianza a las voces fuera del hilo de audio. Ejecutar desde la raíz del repositorio o del kit en una carpeta de salida nueva. Windows, Node.js 24.19.0, Python 3.12.14 y fuentes del SDK 1.1.27. Colocar el inicio de `mix.wav` en la muestra 21000. La figura muestra una voz por formantes y una señal de prueba. Revisar letra, pronunciación, IPA, notas, tiempos y tono en `plan.json`. Un fonema incompatible bloquea todas las voces. Actualizar la identidad del motor al cambiar recursos. Sin evaluación auditiva ni pruebas en DAW o en tiempo real.

## zh

[IPA → OSTFP → C#](voice-archive.md#zh)

[选择歌手和音色](voice-binding.md#zh)

[Node → C# · singing-stem-edit/1](stem-session.md#zh)

[refresh → C#](refresh-host.md#zh)

[C# · singing-stems/1](native-stems.md#zh)

在音频线程外按声部选择可信的回调函数。请在仓库或解压后的工具包根目录执行命令，使用新的输出目录。测试环境为 Windows、Node.js 24.19.0、Python 3.12.14 和 Python SDK 1.1.27 源码。将 `mix.wav` 起点放在第 21000 帧。图中主声部使用共振峰合成，低声部用于时序测试。通过 `plan.json` 检查歌词、发音、IPA、音符、音素时间和音高。任何不支持的音素都会阻止全部合成。资源变化时应更新引擎标识。尚未验证实际 DAW、实时性能或听感。

## Wire · example draft

* `singingHost(python, routes)` accepts an executable path and iterable of [voiceId, callback]. Callback signature `(message, AbortSignal) => reply | Promise<reply>`. Handle `offline-singing/0.2` capabilities and render messages. `processEngine(executable, args)` adapts a trusted single-request JSON process. Use explicit argv, no shell. Model and voicebank versions must be represented in capabilities or engineId for invalidation. Matching metadata alone cannot prove model availability or identical sound.
* `inspect(scoreBytes) => Promise<plan>` takes exact standalone OSTF bytes in the SDK projection subset. See `voices[].job` for units, alignments, resolvedNoteId, absolute frames, pitchCurves, body pcm, timing and unsupported event IDs. For verified stored playback use the separate [OSTFP adapter](singing-project.md).
* `render(scoreBytes, plan) => Promise<result>` repeats negotiation, compares the ordered request IDs via planId, and refuses stale or unsupported input before invoking synthesis. A changed callback must report changed dependencies. Reinspect after edits. Discard the complete transaction on missing route, invalid response, timeout, stale-plan or unsupported-phoneme. Worker errors expose `error.report`. A failure cannot undo a callback already executed.
* Result and stems have `pcm` and `audio` (Buffer, mono signed 16-bit little endian, 48000 Hz). Place at [startFrame, startFrame+frameCount). Latency prefix removed once. Each tail retained. Mix uses floor(sum / number of voices) with zero fill. `readBlock(resultOrStem, startFrame, Float32Array) => number` overwrites all samples with PCM / 32768 or silence and returns intersecting frames. This reads rendered audio only.
* Other host languages can launch `python -B -X utf8 singing_bridge.py` with SDK sources on PYTHONPATH. One transaction per process. UTF-8 JSON lines, LF, every envelope has protocol `singing-host/1`. Send `{kind:"inspect",score:base64}` or `{kind:"render",score:base64,planId}`. For each `{kind:"call",sequence,voiceId,message}` send `{kind:"reply",sequence,voiceId,message}` with engine reply. Echo the exact sequence starting at 1. Terminal kind plan, audio (base64), or error. Treat requestId as opaque. Worker input limit 64 MiB including LF per line. Example process engine timeout 30 s, transaction timeout 120 s. Use trusted bounded projects and engines. Full buffers are held in memory. No native ABI or changes to published OSTF, SDK exports or existing engine protocol.
