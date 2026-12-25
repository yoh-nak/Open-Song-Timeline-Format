# singing-host/1 → OSTFPCM1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/voice-session.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/voice-session.md) [![Español](../../../../../images/nav/lang-es.svg)](voice-session.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/voice-session.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/voice-session.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Cast worker](cast-worker.md) · [Host](singing-host.md) · [Session](../../../../../../examples/sdk/offline-singing/voice_session.mjs) · [CLAP group](clap/group.md) · [Test](../../../../../../examples/sdk/offline-singing/check_voice_session.mjs) · [CLAP build](clap/README.md) · [PCM](clap/worker.md) · [Score](../../../../../../examples/sdk/offline-singing/duet.ostf)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
$python = (Get-Command python).Source
node examples/sdk/offline-singing/check_voice_session.mjs $python
# After building the optional Windows x64 consumer
node examples/sdk/offline-singing/check_voice_session.mjs $python build/singing-clap-demo
~~~

~~~js
// In the offline-singing example directory. The application supplies both engine callbacks.
import { singingHost } from "./singing_host.mjs";
import { voiceSession } from "./voice_session.mjs";
const group = voiceSession();
async function update(python, scoreBytes, lead, lower) {
  const host = singingHost(python, [["voice.lead",lead],["voice.lower",lower]]);
  const ticket = await group.prepare(host, scoreBytes);
  group.commit(ticket);
  return ticket.voiceIds.map(id => [id,group.state(id)]);
}
~~~

## en

Use one session per ensemble on a control worker. Pass the full UTF-8 score bytes and host-owned engine callbacks for every voice after a committed edit or singer change. The example runs a full offline render. It requires no editor, clipboard or plug-in framework. Keep command paths and singer registrations local. The host supplies the engines and checks their identities. The packet carries audio only. Preserve the score, routes and dependencies separately.

| Operation | Result |
|---|---|
| voiceSession() | New isolated session |
| prepare(host, scoreBytes) | Promise of a local ticket with sourceSha256, planId, startFrame, frameCount, voiceIds and per-voice requestId, engineId and diagnostics |
| candidate(ticket) | Copy the pending packets by voice ID for receiver checks before commit |
| commit(ticket) | Consume the latest ticket once, replacing the entire prepared group in memory |
| cancel() | Invalidate outstanding results. Worker processes may finish |
| state(voiceId) | Independent Buffer copy of the active OSTFPCM1 packet |

A newer prepare invalidates earlier work even on failure. Unsupported pronunciation rejects with error.plan. Stale, foreign or repeated tickets, missing voices, mismatched IDs, wrong extents and invalid PCM reject without changing active audio. Before playback, stage all packets for the receiving host and swap at a safe boundary. Session commit does not synchronize separate plug-in instances in a DAW. Never spawn, allocate packets or load state in the audio callback.

Windows x64, Node 24.19.0 and CPython 3.12.14. The two engines are a formant example and a harmonic timing probe. The second is not a singing-quality evaluation. The independent C++17 host loaded the CLAP example and checked 1,131,684 samples per voice across 44.1/48/96 kHz. No commercial DAW, live synthesis, listening or other OS test. Existing SDK ABI, score format and singing-host/1 messages are unchanged.

| duet.ostf · 48 kHz | First frame | Body + tail | Zero padding | Packet end (exclusive) |
|---|---:|---:|---:|---:|
| voice.lead | 21000 | 39480 | 480 | 60960 |
| voice.lower | 21000 | 39960 | 0 | 60960 |

## ja

DAW側で声部ごとのエンジンを登録し、編集確定後にスコア全体を UTF-8 で渡します。上の表は子音の先行を含む実測です。エンジンの遅延は共通ホストが補正済みです。主声の末尾に無音を480フレーム足し、両声の終了を揃えます。歌詞・時刻・ピッチの原本と音源の指定は音声と別に保持します。

prepare は全声部をオフラインで再合成します。未対応発音は error.plan で確認できます。新しい要求や cancel で古い結果を無効化します。処理自体は終了まで続く場合があります。commit は最新の結果だけを一度採用し、失敗時は直前の音声を維持します。state で各声部のコピーを取得し、ホスト側で全声部を準備してから安全な時点で切り替えてください。別々のプラグインの同時切り替えはホストの責任です。音声コールバック内では実行しません。

Windows x64 の独立した C++17 ホストで CLAP 参照例を読み込み、44.1・48・96 kHz で各声部 1,131,684 サンプルを照合しました。下声はタイミング確認用の倍音エンジンです。市販DAW・実時間合成・聴感品質・他OSは未検証です。

## es

El anfitrión registra cada motor y entrega la partitura UTF-8 tras cada edición. prepare vuelve a sintetizar todas las voces sin conexión. error.plan informa de pronunciaciones incompatibles. Una nueva solicitud o cancel invalida resultados pendientes sin detener necesariamente los procesos. commit acepta una sola vez el último grupo válido. state copia cada pista. El anfitrión debe aplicar el grupo completo fuera de la llamada de audio. Guarde por separado la partitura y las dependencias.

En Windows x64 el anfitrión C++17 comprobó 1 131 684 muestras por voz con CLAP a 44,1/48/96 kHz. La voz principal añade 480 muestras de silencio final. La segunda es una prueba armónica de sincronización. Sin pruebas de DAW comercial, síntesis en tiempo real, calidad auditiva ni otros sistemas.

## zh

宿主为每个声部注册引擎，编辑后提交完整 UTF-8 文件。prepare 离线重新合成所有声部。通过 error.plan 查看不支持的发音。新请求或 cancel 会使旧结果失效，后台进程可能继续运行。commit 仅接收一次最新的完整结果。state 返回各声部的副本。宿主负责在音频回调之外准备好所有声部并统一切换。请单独保存原始文件和音源依赖。

Windows x64 独立 C++17 宿主通过 CLAP 在 44.1/48/96 kHz 下每声部核对了 1,131,684 个样本。主声部末尾补 480 帧静音。另一声部仅用谐波测试时序。未验证商业 DAW、实时合成、听感或其他操作系统。
