# OSTFPCM1 · CLAP group replacement

[![English](../../../../../../images/nav/lang-en.svg)](../../../../../en/examples/sdk/offline-singing/clap/group.md) [![日本語](../../../../../../images/nav/lang-ja.svg)](../../../../../ja/examples/sdk/offline-singing/clap/group.md) [![Español](../../../../../../images/nav/lang-es.svg)](group.md) [![简体中文](../../../../../../images/nav/lang-zh.svg)](../../../../../zh/examples/sdk/offline-singing/clap/group.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../../examples/sdk/offline-singing/clap/group.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Session](../voice-session.md) · [C++17](../../../../../../../examples/sdk/offline-singing/clap/prepared_group.hpp) · [Host](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Test](../../../../../../../examples/sdk/offline-singing/check_voice_session.mjs) · [Build](README.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

[VoiceFade](../../../../../../../examples/sdk/offline-singing/clap/group_fade.hpp) · [VoiceHandoff](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [VoiceSequence](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [2](../../../../../../../examples/sdk/offline-singing/clap/check.py) · [3](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

[previewBoundary · 120 → 60 BPM](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--boundaries-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const moves = [
  {voiceId:"voice.lead", left:"s.lead", right:"a.lead", currentFrame:24750, toFrame:25500},
  {voiceId:"voice.middle", left:"a.middle", right:"s.middle.inner", currentFrame:34500, toFrame:40500},
  {voiceId:"voice.middle", left:"s.middle.inner", right:"a.middle.tail", currentFrame:39000, toFrame:43500}
];
const batch = await controller.previewBoundary(hello, nextTicket, moves, nativeDir, exchange);
console.log(batch.before.timing["voice.middle"][1].frameCount); // 3000
~~~

[previewCombined](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--combined-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const pitch = [
  {voiceId:"voice.lower", clipId:"clip.lower", noteId:"lower.a", curveId:"curve.lower",
   at:480, currentCents:-20, cents:55},
  {voiceId:"voice.lead", clipId:"clip.lead", noteId:"lead.a", curveId:"curve.lead",
   at:0, currentCents:-32, reset:true}
];
const combined = await controller.previewCombined(hello, nextTicket,
  {boundaries:moves, pitch}, nativeDir, exchange);
const pins = combined.save(directory);
~~~

[openPairedWorker](../../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [--worker-exit-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [JSON lines](../../../../../../../examples/sdk/offline-singing/check_paired_worker.mjs)

~~~js
import {spawn} from "node:child_process";
import {openPairedWorker} from "./paired_worker.mjs";
const restartWorker = signal => openPairedWorker(spawn(python, args, {
  windowsHide:true, stdio:["pipe","pipe","pipe"]
}), undefined, signal);
~~~

[worker.exchange](../../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [--worker-timeout-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [CPython fixture](../../../../../../../examples/sdk/offline-singing/check_stalled_cast.py)

~~~js
async function exchangePair(worker, jobs, secondReplyTimeoutMs) {
  try {
    return await worker.exchange(jobs, secondReplyTimeoutMs);
  } catch (error) {
    if (error.reason === "timeout")
      console.warn(error.phase, error.limitMs, error.received, error.pendingTickets);
    throw error;
  }
}
// --worker-timeout-only   second-reply 1500 1 [10]
~~~

[AbortSignal](../../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [--worker-cancel-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const cancel = new AbortController();
const controls = {
  signal: cancel.signal,
  onFirstReply: ({received, pendingTickets}) => console.log(received, pendingTickets)
};
const send = jobs => worker.exchange(jobs, undefined, controls);
// DAW stop button → cancel.abort()
try {
  const preview = await draft.run(worker.hello, nextTicket, nativeDir, send);
  preview.save(directory);
} catch (error) {
  if (error.name !== "AbortError") throw error;
  console.log(error.received, error.pendingTickets);
} finally {
  controller.disconnect();
  await worker.close();
}
~~~

[latestCombined](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--latest-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
let ticket = 7;
async function audition(changes) {
  const first = ticket;
  ticket += 4;
  try {
    return await controller.latestCombined(hello, first, changes, nativeDir, restartWorker);
  } catch (error) {
    if (error.name !== "AbortError") throw error;
  }
}
// Each call supplies the full edit relative to the same selected take.
const preview = await audition({boundaries:moves, pitch});
if (preview) preview.save(directory);
~~~

[latestSinger](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--latest-singer-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const change = {
  voiceId: "voice.middle", side: "after",
  current: afterState.cast.voices["voice.middle"],
  selection: {route: "guest", binding: hello.routes.guest}
};
const take = await controller.latestSinger(hello, nextTicket, change, nativeDir, restartWorker);
const pins = take.save(directory);
~~~

[latestCombined · singer](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--singer-edits-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [--singer-pairs-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const edits = {
  singer: change,
  boundaries: moves,
  pitch: [{voiceId:"voice.middle", clipId:"clip.middle", noteId:"middle.a",
    curveId:"curve.middle", at:480, currentCents:27, cents:-73}]
};
const result = await controller.latestCombined(hello, nextTicket, edits, nativeDir, restartWorker);
const saved = result.save(directory);
~~~

[--replace-startup-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [latestCombined · retryTransport](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--singer-recovery-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const first = nextTicket;
nextTicket += 8;
const preview = await controller.latestCombined(
  hello, first, edits, nativeDir, restartWorker, {retryTransport:true}
);
~~~

[prepareCombined](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--combined-retry-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const draft = controller.prepareCombined({boundaries:moves, pitch});
let preview;
try {
  preview = await draft.run(hello, 7, nativeDir, exchange);
} catch (error) {
  if (draft.status !== "retryable") throw error;
  controller.disconnect();
  const worker = await restartWorker(); // host callback
  try {
    const recall = controller.connect(worker.hello, 11);
    if (recall.mode !== "pending") throw error;
    recall.accept(nativeDir, await worker.exchange(recall.requests));
    preview = await draft.run(worker.hello, 13, nativeDir, jobs => worker.exchange(jobs));
  } finally {
    await worker.close();
  }
}
~~~

[previewBoundary](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--boundary-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const move = {voiceId:"voice.lead", left:"s.lead", right:"a.lead",
  currentFrame:24750, toFrame:25500};
const preview = await controller.previewBoundary(hello, nextTicket, move, nativeDir, exchange);
console.log(preview.after.timing[move.voiceId][1].startFrame); // 25500
~~~

[previewPitch · reset](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--tempo-pitch-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const reset = {voiceId:"voice.lead", clipId:"clip.lead", noteId:"lead.a",
  curveId:"curve.lead", at:0, currentCents:-32, reset:true};
const restored = await controller.previewPitch(hello, nextTicket, [reset], nativeDir, exchange);
const [consonant, vowel] = restored.after.timing["voice.lead"];
console.log(consonant.endFrame, vowel.startFrame); // 24750 24750
~~~

`offline-cast-state/5 → /4 → /5` · `clip-point-cents/2`

[readAuthoredPitchPoint](../../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [previewPitch](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--tempo-pitch-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --tempo-pitch-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --boundary-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --boundaries-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --combined-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --combined-retry-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --worker-exit-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --worker-timeout-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --worker-cancel-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --latest-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --latest-singer-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --singer-edits-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --singer-recovery-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --replace-startup-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --history-recovery-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --history-missing-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --history-loss-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --history-overlap-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --same-revision-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --competing-loss-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --staged-banks-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --refresh-banks-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --competing-banks-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --close-banks-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --singer-pairs-only
node examples/sdk/offline-singing/check_paired_worker.mjs
~~~

| PPQ 960 | clip tick | song tick | BPM | frame @ 48 kHz | cents |
|---|---|---|---|---|---|
| lead · linear | 0 | 960 | 120 | 24000 | 0 → −32 |
| middle · step | 480 | 1440 | 60 | 36000 | +27 → −73 |
| lead · linear | 960 | 1920 | 60 | 60000 | +100 → +35 |

[candidate.save](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--open-mix](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [--pitch-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const pair = await controller.previewPitch(hello, nextTicket, [
  {voiceId:"voice.lower", clipId:"clip.lower", noteId:"lower.a", curveId:"curve.lower",
   at:480, currentCents:-20, cents:80},
  {voiceId:"voice.middle", clipId:"clip.middle", noteId:"middle.a", curveId:"curve.middle",
   at:480, currentCents:27, cents:-73}
], nativeDir, exchange);
const {requestSha256, pinsSha256, pcmSha256} = pair.save(newDirectory);
~~~

~~~text
python -I -B receive_transition.py --open-mix DIR REQUEST_SHA PINS_SHA NEW.wav
~~~

| 48 kHz · frame 36000 | lead | middle | lower |
|---|---|---|---|
| original | = | +27 | −20 |
| save → open | = | −73 | +80 |
| preview | = | −73 | −20 |

[controller.previewPitch](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [clip-point-cents/2](../cast-worker.md) · [--pitch-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const changes = [{
  voiceId: "voice.middle", clipId: "clip.middle", noteId: "middle.a",
  curveId: "curve.middle", at: 480, currentCents: 27, cents: -73
}];
const candidate = await controller.previewPitch(hello, nextTicket, changes, nativeDir, exchange);
~~~

| 48 kHz · 34000 ≤ frame < 40000 | lead | middle · tick 480 | lower |
|---|---|---|---|
| before | = | mid · +27 → −73 | = |
| after | = | alto · +27 → −73 | = |

~~~text
node examples/sdk/offline-singing/check_cast_trio_recall.mjs PYTHON NATIVE --pitch-only
~~~

[stored.bankRecovery](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--staged-banks-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const recovery = stored.bankRecovery(bankArgs);
const startWorker = (registration, signal) => openPairedWorker(
  spawn(python, [...workerArgsWithoutBanks, ...registration], {
    windowsHide: true, stdio: ["pipe", "pipe", "pipe"]
  }), undefined, signal
);
async function applyRecovery(operation) {
  try {
    present(await operation);
  } catch (error) {
    if (error.code !== "OSTF_STALE_RECALL") throw error;
  }
}
async function closeRecoveryPanel() {
  await recovery.close();
  return recovery.registration(); // only while the same revision remains selected
}
function recheckBanks(ticket) {
  return applyRecovery(recovery.refresh(ticket, nativeDir, startWorker));
}
function locateBank(sha256, absolutePath, ticket) {
  return applyRecovery(recovery.restore(
    new Map([[sha256, absolutePath]]), ticket, nativeDir, startWorker
  ));
}
function present(session) {
  if (!session.isCurrent()) return;
  if (session.mode === "stored") {
    console.log(session.missingBanks);
    playStored(session.pcm, session.rateHz, session.first, session.frames);
  } else {
    useEditor(session);
  }
}
~~~

[stored.recall](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--competing-loss-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [--same-revision-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [--history-overlap-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [--history-loss-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
try {
  const session = await stored.recall(worker.hello, nextTicket, nativeDir,
    (requests, limit, controls) => worker.exchange(requests, limit, controls));
  if (session.isCurrent()) {
    if (session.mode === "stored") {
      console.log(session.recallTicket, session.phase, session.missingBanks);
      playStored(session.pcm, session.rateHz, session.first, session.frames);
    } else {
      useEditor(session);
    }
  }
} catch (error) {
  if (error.name !== "AbortError") throw error;
} finally {
  await worker.close();
}
~~~

[stored.readFrames](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--history-missing-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const history = await controller.selectRevisionAndWait(
  requestBytes, placement, beforeBytes, afterBytes, pcmBytes
);
const status = controller.connect(hello, nextTicket);
if (status.mode === "stored") {
  console.log(status.missingBanks, status.diagnostics);
  const chunk = history.readFrames(history.first, Math.min(257, history.frames));
  playStored(chunk, history.rateHz, history.first, chunk.length / 4);
}
~~~

[controller.selectRevisionAndWait](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--history-recovery-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const stored = await controller.selectRevisionAndWait(
  requestBytes, placement, beforeBytes, afterBytes, pcmBytes
);
playStored(stored.pcm, stored.rateHz, stored.first, stored.frames);
~~~

[controller.selectRevision](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
controller.selectRevision(requestBytes, placement, beforeBytes, afterBytes, pcmBytes);
try {
  const current = await controller.reconnectBanks(bankArgs, selected, ticket, nativeDir, startWorker);
  if (current.mode === "editable") useEditor(current);
} catch (error) {
  if (error.code !== "OSTF_STALE_RECALL") throw error;
}
~~~

| 48 kHz | mid → alto | extended → alto |
|---|---|---|
| exchange | 13 + 14 · stale | 15 + 16 · editable |
| close | 17 + 18 · stale | 19 + 20 · editable |

[controller.reconnectBanks](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [launchBankWorker](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const result = await controller.reconnectBanks(
  bankArgs, new Map([[voicebank.sha256, absolutePath]]), nextTicket, nativeDir,
  args => launchBankWorker([...workerArgs, ...args])
);
if (result.mode === "editable") {
  const {pcm, receipt} = result.render({length48: 193});
}
~~~

| 48 kHz | ticket 5 | ticket 7 | ticket 9 | ticket 11 |
|---|---|---|---|---|
| 2 / 3 | mismatch | stored | stale | editable |

[controller.remapBanks](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const selected = new Map([[missingBanks[0].voicebank.sha256, absolutePath]]);
const next = controller.remapBanks(bankArgs, selected);
controller.disconnect();
const hello = await restartWorker(next);
const attempt = controller.connect(hello, nextTicket);
~~~

`--bank alias oldPath sha256 → --bank alias absolutePath sha256`

[missingBanks](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

| 48 kHz · ticket | local.formants.mid | local.formants.alto | mode |
|---|---|---|---|
| 39 + 40 | before · middle | before · lower / after · lower, middle | stored |
| 41 + 42 | before · middle | — | stored |
| 43 + 44 | — | — | editable |

[bank-digest-mismatch](../cast-worker.md) · [BankDigestMismatch](../../../../../../../examples/sdk/offline-singing/formant_bank.py)

| 48 kHz | ticket 33 | ticket 34 | ticket 35 | ticket 36 | ticket 37 + 38 |
|---|---|---|---|---|---|
| 2 | mismatch | OK | missing | mismatch | editable |
| 3 | OK | mismatch | missing | mismatch | editable |

[acceptOrKeep](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [offline-cast-worker/1](../cast-worker.md) · [check_cast_interruption.py](../../../../../../../examples/sdk/offline-singing/check_cast_interruption.py)

~~~js
const attempt = controller.connect(hello, 31);
const result = attempt.mode === "pending"
  ? attempt.acceptOrKeep(nativeDir, await exchange(attempt.requests)) : attempt;
if (result.mode === "stored") {
  showMissingBanks(result.missingBanks);
  if (result.diagnostics) showRouteStatus(result.diagnostics);
}
~~~

| 48 kHz | ticket 31 | ticket 32 | ticket 37 + 38 |
|---|---|---|---|
| 2 | before · voice.lower | OK | editable |
| 3 | OK | after · voice.lower + voice.middle | editable |

[createTransitionRecallController](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const controller = createTransitionRecallController(requestBytes, placement, beforeBytes, afterBytes, scoreBytes);
async function reconnect(ticket) {
  controller.disconnect();
  const attempt = controller.connect(await greetWorker(), ticket);
  if (attempt.mode === "stored") return attempt;
  return attempt.accept(nativeDir, await exchange(attempt.requests));
}
~~~

`pending → disconnect → stored → missing-bank → stored → reconnect → pending → editable`

[--reopen](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [prepareTransitionRecall](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
python -I -B receive_transition.py --reopen HISTORY.json HISTORY_SHA 2 REQUEST_2_SHA A2.json B2.json REQUEST_2.json PARTS_2 CURRENT.wav
~~~

~~~js
const recall = prepareTransitionRecall(requestBytes, placement, beforeBytes, afterBytes, scoreBytes, hello, ticket);
if (recall.mode === "pending") {
  const replies = await exchange(recall.requests);
  const session = recall.accept(nativeDir, replies);
  const {pcm, receipt} = session.render({length48: 193});
}
~~~

`CURRENT.wav → stored | pending → editable` · `ticket, ticket + 1`

[branch_parts · --branch](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
python -I -B receive_transition.py --branch HISTORY.json HISTORY_SHA 1 REQUEST_1_SHA A3.json B3.json REQUEST_3.json REQUEST_3_SHA PARTS_3 PINS_3.json PINS_3_SHA NEW_HISTORY.json
python -I -B receive_transition.py --undo NEW_HISTORY.json NEW_HISTORY_SHA 2 REQUEST_3_SHA A1.json B1.json REQUEST_1.json PARTS_1 UNDO.wav
python -I -B receive_transition.py --redo NEW_HISTORY.json NEW_HISTORY_SHA 1 REQUEST_1_SHA A3.json B3.json REQUEST_3.json PARTS_3 REDO.wav
~~~

`[0, 1, 2] → Undo → [0, 1, 3]` · `index = 2` · `discarded = 1`

[restore_parts · --undo / --redo](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
python -I -B receive_transition.py --undo HISTORY.json HISTORY_SHA 2 REQUEST_2_SHA A1.json B1.json REQUEST_1.json PARTS_1 UNDO.wav
python -I -B receive_transition.py --redo HISTORY.json HISTORY_SHA 1 REQUEST_1_SHA A2.json B2.json REQUEST_2.json PARTS_2 REDO.wav
~~~

~~~json
{
  "format": "offline-mix-history/1",
  "sourceSha256": "<score SHA-256>",
  "revisions": [
    {"requestSha256":"<request 0>","pins":["<receipt 0.0>"],"pcmSha256":"<bus 0>"},
    {"requestSha256":"<request 1>","pins":["<receipt 1.0>"],"pcmSha256":"<bus 1>"},
    {"requestSha256":"<request 2>","pins":["<receipt 2.0>"],"pcmSha256":"<bus 2>"}
  ]
}
~~~

`2 → 1 → 0 → 1 → 2` · 2/3 voices × 44.1/48/96 kHz · 24 WAV

[editMixParts · --edit-mix](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node render_transition.mjs --edit-mix NATIVE A B C D OLD.json NEW.json PARTS PINS.json NEW_PARTS > NEW_PINS.json
python -I -B receive_transition.py --join C/state.json D/state.json NEW.json NEW_PARTS NEW_PINS.json NEW.wav
~~~

| Hz × 2 orders | --edit-gains | → --edit-singer | → --edit-fade | --edit-mix |
|---|---|---|---|---|
| 44100 | 8 | 8 | 4 | 8 |
| 48000 | 8 | 8 | 4 | 8 |
| 96000 | 2 | 8 | 4 | 8 |
| Σ | 18 | 24 | 12 | 24 |

[editFadeParts · --edit-fade](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node render_transition.mjs --edit-fade NATIVE A B OLD.json NEW.json PARTS PINS.json NEW_PARTS > NEW_PINS.json
python -I -B receive_transition.py --join A/state.json B/state.json NEW.json NEW_PARTS NEW_PINS.json NEW.wav
~~~

`OLD.json` · `"start48":36001,"length48":257` · `NEW_PARTS/reuse.json`

| NEW.json start48 | length48 | render @ 44.1 kHz | render @ 48 kHz | render @ 96 kHz |
|---|---|---|---|---|
| 36000 | 257 | 2, 3 | 1, 2, 3 | 0, 1, 2, 3 |
| 36002 | 257 | 2, 3, 4 | 2, 3, 4 | 2, 3, 4, 5 |
| 36001 | 193 | 2, 3 | 2, 3 | 2, 3 |

[editSingerParts · --edit-singer](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node render_transition.mjs --edit-singer NATIVE A B C D OLD.json NEW.json PARTS PINS.json NEW_PARTS > NEW_PINS.json
python -I -B receive_transition.py --join C/state.json D/state.json NEW.json NEW_PARTS NEW_PINS.json NEW.wav
~~~

| 48 kHz · 36001 → 36257 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| A → C (B = D) | render | render | render | render | reuse | reuse |
| B → D (A = C) | reuse | reuse | render | render | render | render |

[editGainParts · --edit-gains](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [--join](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node render_transition.mjs --edit-gains NATIVE BEFORE AFTER FULL.json EDIT.json PARTS PINS.json NEW_PARTS > NEW_PINS.json
python -I -B receive_transition.py --join BEFORE/state.json AFTER/state.json EDIT.json NEW_PARTS NEW_PINS.json EDIT.wav
~~~

`gains["voice.lead"]` · 48 kHz · 35958 @ 0 → 0.5 · `NEW_PARTS/reuse.json`

| Hz | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 44100 | render | render | render | render | reuse | reuse |
| 48000 | render | render | render | render | reuse | reuse |
| 96000 | render | reuse | reuse | reuse | reuse | reuse |

[renderParts · --split](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [receive_parts · --join](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [checkJoinedBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
FULL.json · offline-gain-transition/1 · rateHz 48000 · first 35701 · frames 1537 · block 37
node render_transition.mjs --split NATIVE BEFORE AFTER FULL.json PARTS 36001 36002 36129 36257 36258 > PINS.json
python -I -B receive_transition.py --join BEFORE/state.json AFTER/state.json FULL.json PARTS PINS.json NEW.wav
~~~

| 48 kHz | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| first | 35701 | 36001 | 36002 | 36129 | 36257 | 36258 |
| frames | 300 | 1 | 127 | 128 | 1 | 980 |

[receive_transition.py](../../../../../../../examples/sdk/offline-singing/clap/receive_transition.py) · [check_gain_text.py](../../../../../../../examples/sdk/offline-singing/clap/check_gain_text.py) · [--reports-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
python -I -B receive_transition.py BEFORE/state.json AFTER/state.json REQUEST.json RECEIPT.json RECEIPT_SHA256 BUS.f32le NEW.wav
python -I -B check_gain_text.py
~~~

| REQUEST.json | BUS.f32le | NEW.wav | stdout · first |
|---|---|---|---|
| 48000 Hz · [36018, 36329) | 1244 bytes | mono float32 · 311 frames | 36018 |

[renderTransition](../../../../../../../examples/sdk/offline-singing/clap/render_transition.mjs) · [offline-gain-transition/1](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · offline-gain-result/1

~~~text
node render_transition.mjs NATIVE BEFORE AFTER REQUEST.json NEW.f32le
BEFORE/    state.json  voices.json  0.pcm  1.pcm  2.pcm
AFTER/     state.json  voices.json  0.pcm  1.pcm  2.pcm
~~~

~~~json
{
  "format": "offline-gain-transition/1",
  "beforeSha256": "<approved BEFORE/state.json SHA-256>",
  "afterSha256": "<approved AFTER/state.json SHA-256>",
  "voiceOrder": ["voice.lead", "voice.middle"],
  "voiceId": "voice.middle",
  "rateHz": 48000, "first": 36018, "frames": 311, "block": 37,
  "start48": 36001, "length48": 257,
  "gains": {
    "voice.middle": [[35738, 0], [36250, 1], [36762, 0.5]],
    "voice.lead": [[35701, 1], [35958, 0], [36212, 0], [36213, 0.75], [36725, 1]]
  }
}
~~~

| voiceId | BEFORE | AFTER | voiceOrder |
|---|---:|---:|---:|
| voice.middle | 0 | 2 | 1 |
| voice.lead | 1 | 1 | 0 |
| voice.lower | 2 | 0 | — |

[VoiceBus::render_transition](../../../../../../../examples/sdk/offline-singing/clap/group_bus.hpp) · [--gain-transition](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [checkGainBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
host.exe voice.clap --gain-transition DIR 2 48000 NEW.f32le
DIR/0.pcm   DIR/1.pcm   DIR/replacement.pcm   DIR/gains.txt   DIR/transition.txt
~~~

`transition.txt` · SLOT START48 LENGTH48

~~~text
1 36001 257
~~~

| 48 kHz | 36001 | 36129 | 36257 |
|---|---:|---:|---:|
| 1.pcm | 1 | 0.5 | 0 |
| replacement.pcm | 0 | 0.5 | 1 |

~~~cpp
// group and incoming are prepared, started and aligned by the host.
auto before = ostf_example::VoiceFade<2>::view(group);
auto after = before;
after[1] = incoming.front().get();
bool ok = bus.render_transition(before,after,36001,257,plan,first,frames,report);
~~~

[GainPlan · VoiceBus::mix_automated](../../../../../../../examples/sdk/offline-singing/clap/group_bus.hpp) · [--gain-bus](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [checkGainBus](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
host.exe voice.clap --gain-bus DIR 2 48000 NEW.f32le
DIR/0.pcm   DIR/1.pcm   DIR/gains.txt
~~~

`gains.txt` · FIRST COUNT BLOCK · POINT_COUNT (ABSOLUTE_FRAME LINEAR_GAIN)…

~~~text
35001 1537 257
5 35001 1 35258 0 35512 0 35513 0.75 36025 1
3 35038 0 35550 1 36062 0.5
~~~

| 48 kHz | 35001 | 35258 | 35512 | 35513 | 36025 |
|---|---:|---:|---:|---:|---:|
| 0.pcm | 1 | 0 | 0 | 0.75 | 1 |

~~~cpp
ostf_example::GainPlan<2> plan;
std::array<std::vector<ostf_example::GainPoint>,2> lanes;
lanes[0]={{35001,1.f},{35258,0.f},{35512,0.f},{35513,0.75f},{36025,1.f}};
lanes[1]={{35038,0.f},{35550,1.f},{36062,0.5f}};
bool ready=plan.prepare(48000,lanes);
// After a successful 48 kHz group render, with a separate VoiceBus<2> bus
bool ok=ready && bus.mix_automated(fade.output,plan,first,frames,48000,report);
~~~

[VoiceBus](../../../../../../../examples/sdk/offline-singing/clap/group_bus.hpp) · [--report-bus](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [resolveMix](../../../../../../../examples/sdk/offline-singing/clap/playback_reports.mjs) · [--reports-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~cpp
// After a successful two-voice fade.render_checked(first, frames, report)
ostf_example::VoiceBus<2> bus;
std::array<float,2> gains{1.f,1.f};
bool ok = bus.mix_checked(fade.output,gains,first,frames,hz,report);
~~~

~~~js
const {voiceIds, sample, outgoingStateSha256, incomingStateSha256} = pair.resolveMix(row);
~~~

| source | voice | voiceIds | singer |
|---|---|---|---|
| bus | -1 | [0 … N−1] → IDs | — |
| mix | i | [i] → ID | — |

[bindTransitionReports](../../../../../../../examples/sdk/offline-singing/clap/playback_reports.mjs) · [--report-transition](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [--reports-only](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
// Before launching the trusted child, snapshot both groups in player order.
const pair = bindTransitionReports(
  {bytes: oldState.bytes, sha256: oldState.sha256, orderedPackets: oldEntries},
  {bytes: newState.bytes, sha256: newState.sha256, orderedPackets: newEntries}
);
// Pass pair.runId to the host. After successful exit, resolve each JSON row.
const {voiceId, source, singer, requestId, packetSha256} = pair.resolve(row);
~~~

| 48 kHz · voice.middle | source | singer.route | [first, first + frames) |
|---|---|---|---|
| A | outgoing | mid | [36001, 36065) |
| B | incoming | alto | [36001, 36065) |

[bindIncomingReports](../../../../../../../examples/sdk/offline-singing/clap/playback_reports.mjs) · [--report-singer](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [offline-playback-report/1](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~powershell
node examples/sdk/offline-singing/check_cast_trio_recall.mjs (Get-Command python).Source build/singing-clap-demo --reports-only
~~~

~~~js
// Control thread, one binding per launch and incoming group
const binding = bindIncomingReports(state.bytes, state.sha256, orderedPackets);
const failure = binding.resolve(row);
~~~

| native order | voice | voiceId |
|---|---:|---|
| lead, middle | 1 | voice.middle |
| middle, lead | 0 | voice.middle |
| lead, lower, middle | 2 | voice.middle |
| middle, lead, lower | 0 | voice.middle |
| lower, middle, lead | 1 | voice.middle |

[PlaybackReport](../../../../../../../examples/sdk/offline-singing/clap/group_fade.hpp) · [VoiceHandoff](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [VoiceSequence](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_singer_recovery](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

~~~cpp
// VoiceFade<N>, VoiceHandoff<N>, VoiceSequence<N>
ostf_example::PlaybackReport report;
bool ok = player.render_checked(first, frames, report);
~~~

| 48000 Hz · incoming · voice 2 | first | frames | sample |
|---|---:|---:|---:|
| render_checked | 35984 | 216 | — |
| process_failed | 36001 | 64 | -1 |
| invalid_sample | 36001 | 64 | 36064 |

[VoiceSequence::render](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_singer_recovery](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

| 48 kHz · 64 frames | 36000 | 36064 | 36128 | 36200 | 36384 |
|---|---|---|---|---|---|
| A → B · ready | B | A | B | B | A |
| A → B · late | B | A | late | A | B |

| render(first, frames) | [first, first + 257) | [first + 257, first + 384) |
|---|---|---|
| false → true | 0 × 257 × N | PCM × 127 × N |
| N | 2, 3 | 2, 3 |

~~~powershell
# Fresh build directory with host.exe and voice.clap, as in README.md
$python = (Get-Command python).Source
$dir = "build/singing-clap-demo"
& $python -B examples/sdk/offline-singing/clap/check.py $dir
node examples/sdk/offline-singing/check_cast_trio_recall.mjs $python $dir
~~~

~~~powershell
# Build the current host.exe and voice.clap as in README.md first.
$python = (Get-Command python).Source
node examples/sdk/offline-singing/check_voice_session.mjs $python build/singing-clap-demo --group
~~~

`session.candidate(ticket) → Map<string, Buffer>`

`ostf_example::replace_group(Group& active, const std::vector<Bytes>& packets, Create create, uint32_t hz=48000, bool defer=false) → bool`

| 48 kHz · duet.ostf | Lead | Lower | Active output · [21000,60960) |
|---|---|---|---|
| 1 | 69 | 57 | 69 + 57 |
| 2 | 71 | truncated | 69 + 57 |
| 3 | 71 | origin +1 | 69 + 57 |
| 4 | 71 | 55 | 71 + 55 |

[GroupFade](../../../../../../../examples/sdk/offline-singing/clap/group_fade.hpp) · [CLAP host](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Node](../../../../../../../examples/sdk/offline-singing/check_cast_worker.mjs) · [mixed.ostf](../../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
# Optional final argument is an existing directory with no abrupt.wav or fade.wav.
node examples/sdk/offline-singing/check_cast_worker.mjs $python build/singing-clap-demo --fade build/singing-clap-demo
~~~

~~~cpp
// One host rate for all four players. Prepare before playback.
ostf_example::Group before, after;
if (!ostf_example::replace_group(before, oldPackets, create, 44100) ||
    !ostf_example::replace_group(after, newPackets, create, 44100)) return false;
// Schedule on the 48 kHz source clock. first and frames use 44.1 kHz here.
ostf_example::GroupFade fade{before, after, 87001, 480};
if (fade.render(first, frames)) { /* read fade.output[0..1][0..frames-1] */ }
~~~

`GroupFade::render(int64_t first, uint32_t frames) noexcept → bool`

~~~text
sourceFrame = hostFrame × 48000 / hz
48 kHz       87001                   87480
before  ────── 1 ────╲────── 0 ───────────
after   ────── 0 ────╱────── 1 ───────────
gain(new) = u²(3−2u), u = clamp((sourceFrame−87001)/479, 0, 1)
gain(old) = 1−gain(new)
max |Δ PCM / 32768|    abrupt.wav    fade.wav
lead  (L)                0.08368      0.06509
lower (R)                0.06979      0.05219
~~~

| Host Hz | max abs error · float32 | 1 / 257 / 512 | seek · 257 × 2 |
|---:|---:|---:|---:|
| 44100 | 2.62238e-8 | = | 5/5 |
| 48000 | 1.48758e-8 | = | 5/5 |
| 96000 | 1.48851e-8 | = | 5/5 |

[TrioHandoff](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [VoiceFade](../../../../../../../examples/sdk/offline-singing/clap/group_fade.hpp) · [--trio-handoff](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [test](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

`TrioHandoff(const Group& playing, int64_t start48, uint32_t frames48)` · `VoiceHandoff<3>`
```cpp
// Control thread. Keep playing, handoff and all players alive through audio stop and join.
ostf_example::TrioHandoff handoff(playing, 36000, 480);
bool published = handoff.publish(threePackets, create);
// Audio thread, after starting the three original players.
if (handoff.render(first, frames)) {
    for (unsigned v = 0; v < 3; ++v) consume(v, handoff.channel(v), frames);
}
// Audio thread after the final block.
handoff.stop();
```

| Host Hz | Frames per voice · seek | Max absolute error vs linear interpolation | Handoff · 257 frames/block |
|---:|---:|---:|---|
| 44100 | 5512 | 1.48 × 10⁻⁸ | on time / late / cancelled |
| 48000 | 6000 | 0 | on time / late / cancelled |
| 96000 | 11998 | 0 | on time / late / cancelled |

[GroupHandoff](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [check_handoff](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · `check_cast_worker.mjs --fade`

`GroupHandoff(const Group& playing, int64_t start48, uint32_t frames48)`

`publish(const std::vector<Bytes>& packets, Create create) → bool`

`render(int64_t first, uint32_t frames) → bool` · `channel(unsigned v) → const float*`

[GroupHandoff::cancel() noexcept → bool](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [--recall-rate](../cast-recall.md)

[TrioHandoff::cancel() noexcept → bool](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [check_cancel_cleanup](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [--trio-handoff](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

| Windows x64 · 2 / 3 voices · 44.1 / 48 / 96 kHz | stop_processing | Cases |
|---|---|---:|
| cancel during final start_processing | same render | 6 |
| cancel after the last original-only block | next render | 6 |
| cancel with no further render | stop() | 6 |

`last = floor(36001 × hostRate / 48000)` · `[last − 256, last + 1)` → `cancel()` → `[last + 1, last + 258)`


~~~cpp
// Control thread, when an edit supersedes a scheduled pair
if (generation != scheduledGeneration && !handoff.cancel()) {
    // Already cancelled or committed. Leave the current players alive.
}
~~~

`switching() → bool` · `stop() → void`

~~~text
control   prepare A       load B1   load B2    publish B             destroy B,A
audio         start A  →  A      →  A       →  start B → A+B → B → stop B,A
late          start A  →  A      →  A       →  A       → A   → A → stop A
                                      44.1 / 48 / 96 kHz · 257 frames
~~~

[TrioSequence](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [--trio-sequence](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

[openStoredCast](../../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_stored_recovery](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~powershell
# Rebuild both native files first. Node prepares the inputs for --trio-stored-recovery.
node examples/sdk/offline-singing/check_cast_trio_recall.mjs $python build/singing-clap-demo
~~~

| OSTFP · offline-cast-state/5 · 48 kHz source [34000,40000) | 36000 | 37000 | 38000 | saved players |
|---|---|---|---|---|
| A → B | start_failed | replacement accepted → B | B | 0 |
| A → B | start_failed | replacement cancelled → A | verified OSTFP → B | N |

[reschedule_retry](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_retry](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`VoiceSequence<N>::reschedule_retry(size_t missed, size_t later) noexcept → bool`

~~~cpp
// Control thread after retry_failed_voice(1,3,...). Confirm the take is still wanted.
const auto state=takes.status(3);
if (state==ostf_example::SequenceStatus::late ||
    state==ostf_example::SequenceStatus::cancelled) {
    if (takes.reschedule_retry(3,4)) {
        // Poll takes.status(4). Slot 3 keeps its original outcome.
    }
}
~~~

| check_retry · 48 kHz source | 36000 | 37000 | 38000 | new players after 36000 |
|---|---|---|---|---|
| 1 | start_failed (0) | late | accepted | 1 |
| 2 | start_failed (0) | cancelled | accepted | 1 |
| 3 | start_failed (0) | start_failed (N−1) | accepted | 2 |

[failed_voice / retry_failed_voice](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_retry](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Node](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

`VoiceSequence<N>::failed_voice(size_t index) const noexcept → std::optional<unsigned>`

`VoiceSequence<N>::retry_failed_voice(size_t failed, size_t later, unsigned voice, const Bytes& packet, Create create) → bool`

~~~cpp
// Single control producer. Schedule the recovery cut before starting transport.
// Slot 1 failed. Verify generation and routing before selecting the stem.
if (auto v=takes.failed_voice(1)) {
    if (takes.retry_failed_voice(1,3,*v,verifiedPackets.at(*v),create)) {
        // Poll takes.status(3) until the audio thread has decided.
    }
}
~~~

| check_retry · 48 kHz source | 36000 | 36500 | 37000 |
|---|---|---|---|
| slot | 0 → 1 | 2 | 3 |
| status | cancelled → start_failed | dependency_skipped | accepted |
| PCM | A | A | A → B |

~~~powershell
node examples/sdk/offline-singing/check_cast_trio_recall.mjs $python build/singing-clap-demo
~~~

[replace_pending_voice](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_voice_dependency / check_replacement_chain](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`VoiceSequence<N>::replace_pending_voice(size_t index, unsigned voice, const Bytes& packet, Create create) → bool`

~~~cpp
// Single producer. The host checks the generation and maps voice IDs to indices.
ostf_example::TrioSequence takes(initial);
if (!takes.schedule(36000,480) || !takes.reserve_replacement() ||
    !takes.reserve_replacement() || !takes.publish(0,original,create)) return false;
size_t current=0;
if (takes.replace_pending_voice(current,2,newSinger,create)) ++current;
if (takes.replace_pending_voice(current,1,newPitch,create)) ++current;
// Poll takes.status(current). Retain all slots until both threads have joined.
~~~

| Windows x64 · 44.1 / 48 / 96 kHz · N=2,3 | 7 edits · new players | PCM · rewind |
|---|---|---|
| replace_pending | 14 / 21 | = VoiceFade |
| replace_pending_voice | 7 / 7 | = VoiceFade |

[replace_pending](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_replacement_chain](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`VoiceSequence<N>::replace_pending(size_t index, const std::vector<Bytes>& packets, Create create) → bool`

~~~cpp
ostf_example::TrioSequence queue(initial);
if (!queue.schedule(36000,480)) return false;
for (int i=1;i<8;++i) if (!queue.reserve_replacement()) return false;
if (!queue.publish(0,original,create)) return false;
size_t pending=0;
// Control thread, for each full edit in the same verified voice order
if (queue.replace_pending(pending,edited,create)) ++pending;
// Poll queue.status(pending) to confirm adoption.
~~~

| Windows x64 · 44.1 / 48 / 96 kHz · N=2,3 | 0–5 | 6 | 7 | PCM · rewind |
|---|---|---|---|---|
| 7 edits | cancelled | cancelled | accepted | = fade A → C |
| deadline during edit 7 | cancelled | accepted | dependency_skipped | = fade A → B |

[reserve_replacement](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_replacement](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`GroupSequence::reserve_replacement() noexcept → bool` · `TrioSequence::reserve_replacement() noexcept → bool`

```cpp
// Control thread before playback. Slot 2 shares the time of slot 1.
ostf_example::TrioSequence edits(playing);
if (!edits.schedule(36000,480) || !edits.schedule(36480,480) ||
    !edits.reserve_replacement() || !edits.schedule(36960,480) ||
    !edits.schedule(37440,480)) return false;
if (!edits.publish(0, pitchEditedTrio, create) ||
    !edits.publish_voice(1, 2, newMiddle, create, 0) ||
    !edits.return_to_initial(3) || !edits.reuse(4, 1)) return false;
// Later, on control, before the first block needing slot 1.
// Use the original middle voice with the pitch-edited lower voice from slot 0.
if (edits.cancel(1)) {
    const bool staged = edits.publish_voice(2, 2, originalMiddle, create, 0);
    reportStaging(staged);
}
// Poll edits.status(2) for adoption. Slot 4 still refers to slot 1.
```

| --trio-sequence · 2 / 3 voices | Slot 1 | Slot 2 | Slot 4 = reuse(1) | Max absolute error |
|---|---|---|---|---:|
| 0 | accepted | dependency_skipped | accepted | 4.908 × 10⁻⁸ |
| 1 | cancelled | accepted | dependency_skipped | 4.717 × 10⁻⁸ |
| 2 | cancelled | late | dependency_skipped | 5.235 × 10⁻⁸ |


[start_group](../../../../../../../examples/sdk/offline-singing/clap/prepared_group.hpp) · [TrioHandoff](../../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [check_trio_failure](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`start_group(Group& group) noexcept → bool` · 44.1 / 48 / 96 kHz · 257 frames

| start_processing → false | Cases per rate | SequenceStatus · 0 → 1 → 2 |
|---|---:|---|
| TrioHandoff · lead / lower / middle | 3 | switching() = false |
| TrioSequence · lead / lower / middle | 3 | start_failed → dependency_skipped → accepted |
| TrioSequence · middle only | 1 | start_failed → dependency_skipped → accepted |


`GroupSequence::status(size_t index) const noexcept → SequenceStatus`

`TrioSequence::status(size_t index) const noexcept → SequenceStatus`

```cpp
// Control thread after scheduling. Read one snapshot per slot.
const auto decision = seq.status(1);
if (decision == ostf_example::SequenceStatus::late) showMissedEdit(1);
```

| Slot | On time | cancel(1) | Late singer |
|---:|---|---|---|
| 0 | accepted | accepted | accepted |
| 1 | accepted | cancelled | late |
| 2 | accepted | accepted | accepted |
| 3 | accepted | dependency_skipped | dependency_skipped |
| 4 | accepted | accepted | accepted |


`TrioSequence(const Group& playing)` · `VoiceSequence<3>` · `GroupSequence = VoiceSequence<2>`

```cpp
// Fixed player order: lead, lower, middle. All packets cover [34000, 40000).
ostf_example::TrioSequence seq(playing);
for (int i = 0; i < 5; ++i)
    if (!seq.schedule(36000 + i * 480, 480)) return false;
if (!seq.publish(0, pitchEditedTrio, create) ||
    !seq.publish_voice(1, 2, newMiddle, create, 0) ||
    !seq.reuse(2, 0) || !seq.reuse(3, 1) ||
    !seq.return_to_initial(4)) return false;
// On the audio thread, with the original three players started:
if (!seq.render(first, frames)) return false;
for (unsigned v = 0; v < 3; ++v) consume(v, seq.channel(v), frames);
// Call seq.stop() on the audio thread after the last block, then join.
```

| Slot | 48 kHz | Lead | Lower | Middle | cancel(1) |
|---:|---:|---|---|---|---|
| 0 | 36000 | original | −20 cents | +27 cents | ✓ |
| 1 | 36480 | original | −20 cents | +27 cents · alto | — |
| 2 | 36960 | original | −20 cents | +27 cents | ✓ |
| 3 | 37440 | original | −20 cents | +27 cents · alto | — |
| 4 | 37920 | original | original | original | ✓ |

| Host Hz | Max absolute error · 1 / 257 / 512 frames | cancel(1) or late |
|---:|---:|---:|
| 44100 | 5.464 × 10⁻⁸ | 5.374 × 10⁻⁸ |
| 48000 | 1.490 × 10⁻⁸ | 1.490 × 10⁻⁸ |
| 96000 | 1.490 × 10⁻⁸ | 1.490 × 10⁻⁸ |

[GroupSequence](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_sequence](../../../../../../../examples/sdk/offline-singing/clap/host.cpp) · `check_cast_worker.mjs --fade`

`GroupSequence(const Group& playing)`

`GroupSequence::cancel(size_t index) noexcept → bool`

~~~cpp
// Control thread, after scheduling eight slots and publishing slot 2.
if (!sequence.reuse(3,2)) return false;
if (!sequence.publish_voice(4,1,lowerPacket,create,3)) return false;
if (!sequence.cancel(2)) return false;
// Slots 3 and 4 now have no usable base. Independent slots 5–7 remain valid.
~~~

~~~text
index     0       1       2          3          4           5   6   7
48 kHz    87001   88001   89001      89065      89129       90001 90065 90129
target    B       late    cancel A   reuse 2    lower on 3  A   B   A
playing   B       B       B          B          B           A   B   A
~~~

`schedule(int64_t start48, uint32_t length48) → bool` · `publish(size_t index, const std::vector<Bytes>& packets, Create create) → bool`

`render(int64_t first, uint32_t frames) → bool` · `channel(unsigned v) → const float*` · `accepted(size_t index) → bool` · `stop() → void`

~~~cpp
// Control, before playback. Keep playing alive until both threads finish.
ostf_example::GroupSequence sequence(playing);
if (!sequence.schedule(87001,480) || !sequence.schedule(90001,480)) return false;
// Control, as the pairs become available. Host checks voice IDs and generation.
if (!sequence.publish(1,returnPackets,create)) return false;
if (!sequence.publish(0,newPackets,create)) return false;
~~~

~~~text
mixed.ostf    87001    88001    90001    90065    90129   (48 kHz)
index             0        1        2        3        4
length          480      480       64       64      480
requested    A → B     B → A    B → A    A → B    B → A
accepted         ✓       late       ✓        ✓        ✓
output       A → B       B      B → A    A → B    B → A
~~~

| Hz | max abs error · 2 voices | 3 changes / 512 frames |
|---:|---:|---:|
| 44100 | 2.87205e-8 | ✓ |
| 48000 | 1.48758e-8 | ✓ |
| 96000 | 1.48851e-8 | ✓ |

[GroupSequence](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_repeat](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`return_to_initial(size_t index) noexcept → bool` · `reuse(size_t index, size_t earlier) noexcept → bool`

~~~cpp
// A is the initial pair. Schedule before playback, publish on control.
ostf_example::GroupSequence repeat(playing);
for (int i=0;i<8;++i)
    if (!repeat.schedule(87001+12000*i,480)) return false;
if (!repeat.publish(0,packetsB,create)) return false;
for (int i=1;i<8;++i) {
    if (i%2 ? !repeat.return_to_initial(i) : !repeat.reuse(i,i-2)) return false;
}
~~~

~~~text
slot       initial   0   1   2   3   4   5   6   7
pair          A      B   A   B   A   B   A   B   A
players      18 → 4    PCM = 231480 × 2 bytes/player
~~~

| Hz | float32 · bit exact | seeks | slots |
|---:|---:|---:|---:|
| 44100 | 169908 | 16 | 8/8 |
| 48000 | 184208 | 16 | 8/8 |
| 96000 | 360208 | 16 | 8/8 |

[GroupSequence::publish_voice](../../../../../../../examples/sdk/offline-singing/clap/group_sequence.hpp) · [check_single_voice](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`publish_voice(size_t index, unsigned voice, const Bytes& packet, Create create, std::optional<size_t> base=std::nullopt) → bool`

~~~cpp
ostf_example::GroupSequence parts(playing);
for (int i=0;i<5;++i)
    if (!parts.schedule(87001+12000*i,480)) return false;
// Host verifies the snapshot and maps voice IDs to the fixed channel order.
if (!parts.publish_voice(0,0,leadB,create) ||
    !parts.publish_voice(1,1,lowerB,create,0) ||
    !parts.publish_voice(2,0,leadA,create,1) ||
    !parts.return_to_initial(3) || !parts.reuse(4,0)) return false;
~~~

~~~text
mixed.ostf   initial   0   1   2   3   4
voice.lead      A      B   B   A   A   B
voice.lower     A      A   B   B   A   A
new players            1   1   1   0   0
44.1 / 48 / 96 kHz   20540 / 20540 float32 = per rate
~~~

[check_cast_events.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_events.mjs) · [reopenCast](../cast-worker.md) · [host.cpp](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

~~~powershell
node examples/sdk/offline-singing/check_cast_events.mjs $python build/singing-clap-demo
# Direct probe with four OSTFPCM1 files in $dir
& "$out/host.exe" "$out/voice.clap" --seek $dir
~~~

~~~text
whole-lead   + whole-lower    [21000,252480)
region-lead  + region-lower   [103501,108501)
lead                          /s/ × 4499 | /i/ × 501
CLAP 48 kHz                   seek → isolated → rewind → seek
~~~

[sourceWindow(rateHz, first, count) → {start, frames}](../../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--seek-rate](../../../../../../../examples/sdk/offline-singing/clap/host.cpp)

~~~js
// DAW frames → 48 kHz worker request, outside the audio callback
const interval = sourceWindow(44100, 95092, 4594);
const region = {...reopenedJob, ticket:nextTicket, ...interval};
// Process only [95092,99686) on the DAW clock.
~~~

| window.txt · Hz | first | count | OSTFPCM1 · start | frames |
|---:|---:|---:|---:|---:|
| 44100 | 95092 | 4594 | 103501 | 5001 |
| 48000 | 103501 | 5000 | 103501 | 5000 |
| 96000 | 207002 | 10000 | 103501 | 5001 |

[joinTransportCast](../../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_events.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_events.mjs)

`joinTransportCast(windows, voiceOrder, rateHz, first, count, approved?) → Map<string, Buffer>`

~~~js
// Same score and cast, fresh tickets on one serial worker.
const parts = [];
let first = 207002;
for (const count of [257, 1, 9742]) {
  const request = {...reopenedJob, ticket:nextTicket(), ...sourceWindow(96000, first, count)};
  const reply = await exchange(request);
  parts.push({first, count, request, reply});
  first += count;
}
const packets = joinTransportCast(parts, voiceOrder, 96000, 207002, 10000);
~~~

~~~text
96 kHz   [207002,207259) [207259,207260) [207260,217002)
48 kHz   [103501,103630) [103629,103631) [103630,108502)
joined   [103501,108502)
~~~

## en

`candidate.save / --open-mix` · Save the current preview to a new directory. The six files are request.json, before.json, after.json, pins.json, 0.json and 0.f32le. Metadata is captured at render time. A stale preview or changed PCM fails. Only adopt the directory after save succeeds. Keep the returned digests separately and pass the first two to --open-mix. Python verifies and exports the mono mix without a worker. To edit again, use its placement JSON, the saved request and states, the original score and matching banks. The folder contains no score, banks or separate stems. Both edits in the table target existing overrides at clip tick 480.

`worker.exchange(requests, secondReplyTimeoutMs, controls)` · Pass an optional AbortSignal as controls.signal. The synchronous onFirstReply callback reports only received and pendingTickets after the first matching ticket in each pair. AbortError includes the same fields. A pre-aborted signal leaves the pipe usable. Aborting during exchange stops the dedicated child and discards both replies. Disconnect and close it, reconnect to the selected revision and start a new draft with a new signal. A cancelled draft cannot be retried. After delivery abort has no effect on that pair.

`worker.exchange(requests, secondReplyTimeoutMs)` · Optional secondReplyTimeoutMs (integer 1–2147483647) starts after the first complete matching reply. Omitting it keeps the pair timeout alone. The earlier deadline wins. Partial lines never extend it. OSTF_TRANSPORT_LOST with reason timeout reports phase (hello, pair, second-reply or close), limitMs, received and pendingTickets. Discard the pair and close the worker. Use the draft retry only for failed exchanges. The 1500 ms limit is for the test fixture.

`await recovery.close()` · When leaving the panel, await close() off the audio thread. It cancels only this recovery and waits for all its pending workers, including late launches. Repeated calls share one promise. A pending worker close failure rejects it with AggregateError. A launcher that never settles prevents completion. Use a new recovery for further requests. Closing preserves stored audio and an already committed edit session.

`startWorker(registration, signal)` · Forward the signal to openPairedWorker during startup. The controller also passes it to exchange. A validated newer request cancels the previous recovery. Ignore OSTF_STALE_RECALL and keep the latest result. A launcher that ignores cancellation must still return its worker for cleanup.

`recovery.refresh(ticket, nativeDir, startWorker)` · After reconnecting a drive, explicitly recheck the same paths with a fresh worker and two new tickets. Missing files return stored PCM and updated missingBanks. A digest mismatch rejects the call. Keep playing stored.readFrames(first, frames) on failure.

`stored.bankRecovery(registration)` · Create one recovery object per selected revision from trusted host registration arguments. Call restore(locations, ticket, nativeDir, startWorker) with one or more saved SHA-256 values mapped to absolute host paths. Reserve two new tickets per step. The controller closes each worker. Keep using the same object to accumulate verified paths. registration() returns a copy. Failed steps keep previous paths. The whole stored mix remains available until all banks are present and the new mix matches. No paths are written to the score.

`stored.recall(hello, ticket, nativeDir, exchange)` · Use two fresh tickets per attempt. Both stored and editable results expose recallTicket (the first ticket) and isCurrent(). Check it immediately before applying a queued result. A later reservation, disconnect or revision change makes it false. An invalid request rejected before reservation leaves it unchanged. The check tracks host requests, not filesystem changes. On the same revision a stale ticket, invalid greeting or binding mismatch is rejected before reserving tickets or interrupting a pending recall or live editor. A valid newer recall takes precedence even if issued from an abort listener. Use a separate dedicated worker for a competing exchange. Forward the third exchange argument (controls.signal) to cancel the dedicated worker when a verified revision replaces this one, another recall starts or the host disconnects. The retired recall rejects with AbortError. Late results from callbacks that ignore the signal are discarded. The host must close its worker separately. Failed revision validation leaves the recall running. A missing pinned bank at greeting returns the entire verified mix with phase hello without sending requests. If a bank disappears after greeting, both replies are checked before returning that mix with phase render. Inspect missingBanks for the saved identity and affected endpoints. A binding mismatch, unregistered route, stale reply or transport failure rejects the attempt. Restore the same bank and call recall again with fresh tickets. Only an exact live mix enables editing. The host owns the worker.

`stored.readFrames(first, frames)` · Read a positive integer frame count wholly inside the verified history mix, starting at an absolute host frame. Returns a new mono float32 LE Buffer. Missing banks and pending reconnection leave it readable without synthesis. The host can inspect missingBanks for side, voice, route and saved bank identity. A matching bank and successful live recall are required to edit. Selecting another revision invalidates the reader. Each read allocates a copy. Keep this off the audio callback.

`selectRevisionAndWait` · Use a previously verified receipt and its bound request, states and PCM. Invalid data leaves the current preview running. Valid selection cancels the latest preview and waits for its worker to retire before returning a copy of the stored mix with its frame placement. Reconnect only after success. A later selection, disconnect or connection invalidates an outstanding wait. A close error rejects the wait while the selected revision stays in stored mode. This does not wait for unrelated host processes.

`openPairedWorker(child, timeoutMs, startupSignal)` · Pass the optional startupSignal from launch(signal) on every launch including retries. A superseded greeting rejects with AbortError after the dedicated child closes. Invalid startup options also terminate that child. Once the greeting returns, cancellation uses the exchange controls. The host supplies a dedicated child with three pipes. Use trusted executable and argument lists. The adapter owns the child. Always await worker.close() in finally. Send one pair at a time in increasing ticket order. Each UTF-8 JSON line is limited to 4 MiB per request and 8 MiB per reply. The default timeout is 180 seconds per greeting, pair or close. A lost pipe discards the entire pair. Invalid complete replies and explicit cancellation do not trigger retry. The test terminates its own CPython process after the first render reply.

`latestSinger(hello, ticket, change, nativeDir, launch)` · Replace the before or after singer of the transition voice. Supply the full current route and binding from the selected endpoint and a different registered selection matching the greeting. Keep the two bindings distinct. Both reviewed sides need event plans. The host reserves four tickets. Only the chosen stem may change. Timing, pitch overrides and other packets are checked. Shares the latestCombined slot. For unsaved edits use latestCombined with singer and at least one of boundaries or pitch. Resubmit the complete desired changes relative to the selected revision. Only the chosen endpoint changes singer. Musical edits apply to both endpoints. The same shape works with previewCombined and prepareCombined. A different worker greeting requires a new review.

`latestCombined(hello, ticket, changes, nativeDir, launch, options)` · For continuous edits pass a full replacement relative to the selected take. Reserve four fresh tickets by default. With options.retryTransport set to true reserve eight even on first-attempt success. Only an exchange failure marked OSTF_TRANSPORT_LOST permits one automatic restart. Close the old worker, check the replacement greeting and repeat both reviews and renders with fresh tickets. No retry on cancellation, a changed bank or a protocol error. Local validation precedes cancellation. launch(signal) returns a dedicated openPairedWorker with the same greeting. The controller closes each worker before launching the next. An intervening edit may never launch. Superseded calls reject with AbortError and older previews cannot be saved. The host should keep the selected take until the latest preview succeeds. Disconnect cancels pending work. Offline only.

`prepareCombined` · In editable mode this captures an in-memory copy of the edits. run returns the same preview as previewCombined. Only a rejected exchange with error.code equal to OSTF_TRANSPORT_LOST permits one explicit retry. AbortError, invalid replies and engine refusals are terminal. After restarting the worker, verify the same revision before retrying with fresh tickets. Both review and render start over. A new edit dispatch or revision selection invalidates this draft. The example assumes ticket 7 is fresh.

`previewCombined` · Use the moves above with pitch changes from the same selected revision. Pass two nonempty arrays (1–64 entries each) under boundaries and pitch. Both casts need reviewed event plans and clip-point-cents/2 support. Reserve four consecutive tickets for one paired preflight and one paired render. Stale currentFrame or currentCents values stop both edits before dispatch. Save only the returned joint preview. On rejection keep the selected revision.

`previewBoundary` · Both reviewed casts must expose the same adjacent event IDs and current boundary in their event plans. Supply absolute 48 kHz frames. Keep both events audible within the requested range and use an exact score tick. Target the original frame to remove the move. Pass a single move or an array of 1–64 distinct boundaries across voices. All currentFrame values refer to the selected revision. The batch uses four fresh tickets. Adjacent boundaries may pass old positions together. A duplicate, stale handle or nonpositive final duration rejects the entire batch. Like previewPitch, it returns a preview with save(directory). Reopen the saved revision before the next cumulative edit. A stale position, pitch override drift or changed unrelated stem rejects the preview.

`previewPitch` · Read before.timing[voiceId] and after.timing[voiceId] for each singer. startFrame and endFrame are absolute 48 kHz frames in a half-open interval. offsetFrames and frameCount locate the clipped event within the requested PCM. When recalled events exist, pitch edits reject changed note assignments, phoneme intervals or boundary moves (changed phoneme timing). A /4 without an event plan has no earlier timings to compare. Use a reviewed /4 state or a /5 state with clip-point-cents/2 on each side. To remove an override send reset:true instead of cents and match currentCents on both sides. A numeric zero is a pitch value. The last reset removes pitchEdit entirely, keeping timing and singer choices. After reopening you can add overrides again. Use the new digests even when the audio matches an earlier take. Update or add overrides on existing score points, up to 64 total per cast. For a first override currentCents is the authored value. readAuthoredPitchPoint(score, edit) returns songTick, interpolation and value or undefined when no unique point matches. Tempo changes alone cannot create editable points. The table gives absolute frame positions, not the first affected samples of a linear ramp. at is a clip tick. currentCents must match both previews. cents replaces the offset, preserving the original score value in expectedCents. No score point insertion or deletion. Each call starts from the selected revision. Reserve four consecutive tickets. The host exchange callback takes two requests and returns two replies in order, first for pronunciation checks, then for rendering. Keep the approved session on failure. A later operation or disconnect invalidates pending previews. The candidate contains request, pcm, receipt and before/after with bytes, sha256 and packets. Adoption is separate. Both casts render in full. The equals signs mark byte-identical unchanged stems.

`selectRevision` · Choose another verified history entry for the same score. Use placement from a successful --reopen, --undo or --redo and its exact request, state files and mono float32 LE payload without the WAV header. The host verifies its history cursor first. A mismatched selection leaves the previous editor intact. Success retires pending calls and old editors, keeps ticket numbering and enters stored mode. Keep the selected WAV until the next session passes verification. Superseded reconnectBanks calls reject with OSTF_STALE_RECALL after cleanup. The worker may finish synthesis. useEditor is a host callback.

`reconnectBanks` · For overlapping launches use reconnectBanks. Pass trusted workerArgs without bank flags. The host starts a private worker with the supplied pinned registrations, cleans up failed starts and returns {hello, exchange, close}. The controller reserves two increasing tickets before awaiting startup and closes each returned worker, even a superseded one. A stale ticket cannot disconnect a newer session. The reference worker checks file digests again at startup. A missing file returns stored. A wrong file or superseded launch rejects the promise. Keep the approved WAV until the current call returns editable. The host handles timeouts and UI selection changes.

`remapBanks` · Use the host file picker for absolutePath. bankArgs is the trusted flat array of existing --bank groups only. Supply one or more saved digests and local paths. The helper checks the pinned request, cast states, score, aliases and selected files (16 KiB maximum each). It returns a new argument array or throws without changing the original. Pass the arguments separately to the worker via the host callback restartWorker. Never read local paths from the score. Repeat with the returned array to relocate another bank. Keep the WAV until both renders pass accept. This control-thread example does not scan disks, save paths or change singers.

`missingBanks` · For stored playback, showMissingBanks receives one row per missing file digest. Each row contains voicebank (id, version, sha256) from the approved state and uses (side, voiceId, route) across both casts. This applies at startup and after dispatch. The original side and voiceIds still describe the first failed reply. An empty list does not imply editability. Check mode and startup diagnostics via the host callback showRouteStatus. The table shows four uses of two banks, then one remaining use, then full recovery.

`bank-digest-mismatch` · acceptOrKeep throws on a bank digest mismatch. Read error.bankMismatch.side and voiceIds, keep the verified WAV and stop the edit. A missing first bank cannot hide an invalid second reply. Restore the approved file before retrying both sides with fresh tickets. The table continues the interruption test below.

`acceptOrKeep` · For a missing bank detected after dispatch, keep the approved WAV. acceptOrKeep reports the first failed side and saved voice IDs, including voices outside the playback subset. Never mix a successful half with the archive. Other failures still throw. After restoring the file, call connect with fresh tickets and submit both requests again. The table shows two same-process retries after test file removal between message decoding and route resolution. The host provides exchange and showMissingBanks.

`createTransitionRecallController` · Use one controller per verified revision. Serialize reconnects on the control thread. Call disconnect before restarting a worker or changing banks and on transport failure. Keep the saved WAV available separately. greetWorker and exchange are host callbacks. Each connect reserves two increasing safe integer tickets even if a bank is missing. A delayed reply, duplicate acceptance or edit from a disconnected session fails. On worker startup failure keep stored playback. Reconnect explicitly after restoring the approved file. Tests removed the alto file, substituted a different file under the original pin and restored the original. The example has no filesystem watcher.

`--reopen` · Reopen the current revision without moving the cursor. Keep the verified WAV and its placement JSON from stdout. No worker or voice files are needed for playback. For editing, provide the original request, both state files and score as Buffers plus a matching worker greeting. Missing or changed routes return stored with diagnostics.before and diagnostics.after for all saved voices. In pending mode send both requests in order and pass only their replies to accept. The control process checks saved voice packets, timing and the native mix digest before enabling gain and fade edits (gains, start48, length48). Each render starts from the reopened request. On any error keep the WAV. Recheck the history cursor before adoption.

`--branch` · After Undo, supply the approved new request, ordered pins file and their independently retained SHA-256 values. The receiver checks the new mix against the score and writes a separate history through the current index plus one revision. Existing files are untouched. Only adopt the returned historySha256, index and requestSha256 together if the original host cursor and history digest still match. Old Redo is excluded from the new branch. The original history remains readable with its own digest. This offline example rejects full histories, extra history fields and identical current revisions. It does not lock a DAW project.

`--undo / --redo` · The host keeps a trusted history SHA-256, zero-based index and current request SHA-256 separately. List 2–64 revisions oldest first (history ≤1 MiB). Replace placeholders with lowercase SHA-256 of exact file bytes, one pin per numbered receipt in order (1–64). Hash the joined float32 LE payload without the WAV header. Supply the target pair of state JSON files, request and saved parts. Only the adjacent target is verified and restored. Adopt its request and returned index only after success and only if the host cursor is still current. Discard the redo branch when editing after undo and pin the new history. No singer model or native player is needed. This example leaves persistence and concurrent edits to the host.

`--edit-mix` · When replacing a singer, the host can also edit gains and the fade in one request. A/B and C/D are the approved pairs before and after editing. Keep routing, block size, score and transport fixed. Reuse requires unchanged gain dependencies, fade and contributing samples for the entire part. For separate edits pass the latest request, parts and trusted pins into each step. Old pins can fail even for identical audio. The table counts native part renders for two and three voices combined. Changing the lead gain, outgoing chorus singer and fade length (257 to 193) took 54 renders in sequence or 24 together. Final pins and WAV samples matched. These counts exclude voice generation and do not measure latency.

`--edit-fade` · Copy the full request and change only start48 and/or length48. Both are in 48 kHz frames. Keep both approved states, original parts and trusted pins. The last fade frame is start48 + length48 − 1. Reuse whole parts through the earlier start or from the later end, comparing host positions without rounding. An unchanged request reuses everything. The table lists rerendered part indices (0–5) for the test cuts. Join with the new pins. Invalid ranges, fewer than two frames or unrelated changes are rejected.

`--edit-singer` · Replace the outgoing (A) or incoming (B) singer of voiceId with reviewed audio. C and D are the new pair. Copy OLD.json and update only beforeSha256 and afterSha256 from trusted states. Keep the score, extent and other routed voices unchanged. Each part compares the contributing source samples including interpolation neighbors. The first fade sample uses A alone and the last uses B alone. Join using the new pins even for reused audio. The table shows measured mix decisions at 44.1, 48 and 96 kHz. Voice generation is separate.

`--edit-gains` · Change only gains in a copy of the full request. Keep the original request, states, numbered audio, receipts and separately trusted pins. All parts are checked before native processing. A part is reused only when each lane has the same effective float32 control points including interpolation neighbors. Moving a point may trigger a conservative rerender. Read reuse.json for the decisions in playback order. Always join with the new pins, even when PCM is reused. The test edited the lead point at host offset 257 in each rate. This skips native mix renders, not voice generation.

`--split / --join` · Use one trusted full request. Supply up to 63 strictly increasing absolute host-frame cuts inside its half-open interval. Each part starts at its cut. The sender invokes the native host per part and writes numbered .json receipts and .f32le audio in a new directory. Capture successful stdout separately as a trusted UTF-8 JSON array of receipt hashes. Keep rate, block size, singer and absolute gains unchanged. The receiver verifies 1–64 consecutive parts and the entire requested extent before creating the WAV. Never append 48 kHz interpolation neighbors. Read first and partCount from stdout after exit 0. The 60-second limit applies to the full request.

`receive_transition.py` · Retain the trusted renderer’s stdout bytes and their SHA-256 separately at capture time, including the final newline. Pass that digest, the original request and both approved state files. The Python receiver checks the effective gain plan, singer assignments, request IDs, interval, PCM length, digest and finite samples. No voice bank, CLAP binary or stem files are needed. After exit 0 place the new WAV at first in rateHz frames from stdout. There is no leading padding or embedded placement. A digest does not authenticate a sender or prove synthesis quality.

`render_transition.mjs` · Run on the control thread with a trusted native build and request. Replace the placeholders with independently approved state hashes. Each directory uses its own saved order. Select two or three IDs in voiceOrder and one replacement in voiceId. Other selected assignments and PCM must match. Give each selected ID one gain curve in absolute host frames. The CLI verifies the states and selected packets before rendering. On exit 0 place the new mono float32 LE file at first. Stdout identifies the singers, requests, effective plan and PCM digest. A plan hash covers the block size and float32 lanes in player order. It is not a signature.

`--gain-transition` · For one singer change add transition.txt and replacement.pcm to the gain example. The trusted host maps a stable voice ID to a zero-based slot. Prepare both takes with identical source extents. The CLI rejects mismatched headers or fades outside the packet. The fade uses absolute 48 kHz frames, including both endpoints and at least two samples. Apply smoothstep to the replacement weight, then apply the same host-rate gain lane to the blended voice. Other voices are read once. Keep players alive through playback. The output is a new mono float32 LE file. Use it only after exit 0.

`--gain-bus` · Map voice IDs to numbered OSTFPCM1 files and gain lanes in the same order. Prepare 1–4096 strictly increasing absolute host frames per voice on the control thread and keep the plan immutable. Interpolate finite linear gains and hold the outer values. A failed prepare invalidates the plan. Rebuild on rate changes. The Windows probe accepts 2 or 3 voices with matching extents at 44100, 48000 or 96000 Hz, blocks of 1–512 and up to 60 seconds within the input including interpolation neighbors. Use the new mono float32 LE file only after exit 0. Sample zero maps to FIRST. This is host-side automation. No CLAP gain parameter is registered.

`VoiceBus<N>::mix_checked` · After a successful render, mix 2 or 3 mono channels with finite linear gains over 1–512 host frames. There is no limiter. A nonfinite or out-of-float32 sum silences the bus and reports its first bad absolute frame without changing the stems. Invalid gains or ranges return invalid_group_or_range. Retry with valid input. Use pair.resolveMix for bus or per-voice crossfade errors, never to identify a singer. The Windows x64 probe injected 15 bus overflows after playback, then recomputed the same blocks. Another 15 per-voice mix records were synthetic.

`bindTransitionReports` · For a single fade, verify both saved states and both sets of [voiceId, Buffer] pairs. Score digest, source window and native routing order must agree. Resolve the reported side to its saved singer.route, singer.binding, request and PCM. The same voice and time can refer to either singer. Reject mix and retained because neither identifies a unique side. Create a fresh binding for each transition. The local probe ran 90 failures in five orders at three rates. The incoming-only reader remains available.

`offline-playback-report/1` · Pass the approved incoming state and [voiceId, Buffer] pairs in actual player order. Binding checks the packet digests and snapshots the order. Give the trusted child binding.runId. After exit 0 resolve each incoming JSON line to voiceId, requestId and packetSha256. Reject mismatched runs, positions and intervals. Rebind on a new launch or routing change. The token correlates runs without authenticating the sender or deduplicating rows. This offline fixture injects failures into a replacement singer. It covers two or three players and does not extend the CLAP ABI.

`PlaybackReport` · Use render_checked to locate a failed player while retaining the original render call for callers needing only a boolean. On false discard the entire block. The caller-owned report describes the first failed slice [first, first + frames) at rate_hz. Map zero-based voice through the submitted group order. source distinguishes retained, outgoing, incoming and mix. sample is the first absolute nonfinite frame, including an unwritten sample. A process failure has no known sample (-1). invalid_group_or_range echoes the request with voice -1. Success clears the report to none. Copy the report before reuse and keep it separate from status(index), which records adoption.

`VoiceSequence` · A is the initial singer and B the replacement. The first three transitions fall inside one failed block. The host still decides every due slot, so material arriving afterward cannot change the third decision. At 36200 playback resumes with the accepted singer. The fourth fade stays pending until due. The Windows x64 probe compared recovery, the next fade and rewind to separate renders in 36 cases across two and three voices, three rates, three faults and two readiness states.

`render` · On a process error, incomplete write or nonfinite sample from any player, render returns false and clears every output channel, including any prefix already copied before a transition. Discard the block. Accepted changes remain scheduled. The stateless example can resume at the next absolute frame. On Windows x64 the host injected each fault in each position of two and three voices at 44.1, 48 and 96 kHz. After a failed 257-frame block the next 127 frames matched unaffected playback. No state rollback for third-party engines is implied.

The Node receiver verifies the saved state and approved OSTFP before passing stems by voice ID. The C++ host checks every packet against the reviewed take. A reserved same-time successor prevents moving the retry. Keep an accepted successor. In this example the host explicitly selects independent saved players after cancelling the successor. A wrong archive digest or changed PCM is rejected. The test generates the approval value locally. Production hosts must supply their own trusted value. Windows x64 simulated host, 12 cases across 2/3 voices and 44.1/48/96 kHz, exact reference fade including rewind.

A host may explicitly move an unstarted retry after late or cancelled to a later unused ordinary slot. Confirm the same take, routing and generation first. This transfers the prepared players once without another factory call. A same-time replacement reservation immediately after the source blocks transfer to prevent sharing. A second start failure requires retry_failed_voice on that new failure. Check destination status even on success. Windows x64 simulated host, 18 cases across 2/3 voices and 44.1/48/96 kHz, exact reference PCM including rewind and verified start, stop and destruction counts.

Only start_failed exposes a zero-based voice index. Keep the previous audio and retry with one verified packet at a later, unused ordinary slot. Invalid input or preparation failure leaves the retry available. Publication consumes the one retry even if late or cancelled. Check status for adoption. Restarting the other players after rollback assumes this stateless example. Windows x64 simulated host, 15 injected failures across all positions in 2/3 voices at 44.1/48/96 kHz. PCM matched the independent fade through rewind and lifecycle counts matched.

To edit one singer or pitch, pass one OSTFPCM1 packet with unchanged timing and a zero-based voice index. Only the edited player is created. Unchanged players remain owned by earlier slots, so storage grows until teardown. A false return keeps the previous selection. A true return preserves the original base dependency. If that base is later cancelled, status becomes dependency_skipped. The table excludes initial preparation. The simulated host checked 12 edit chains including late arrivals and 12 dependency cases.

Use one control producer. Reserve up to seven alternatives before playback. Each full edit uses the following slot at the same cut. Exhaustion, invalid packets, factory failure or losing the deadline leave the previous selection intact. Success only queues the edit. Check status for start failure or acceptance. The 12 simulated cases above compare preloaded PCM with a separate fade, including rewind. No live DAW tested.

Before playback, call reserve_replacement immediately after scheduling the edit you may replace. It takes one of eight slots and copies the previous start and fade length. An empty or full schedule returns false. Only a successful cancellation of the predecessor enables publication. Send the replacement before the first block that needs it. A missed deadline leaves the last active voices playing. Old references keep their original index. Windows x64 simulated 18 cases at 44.1/48/96 kHz, including rewind, with prepared PCM.

GroupHandoff and TrioHandoff stop the incoming players in reverse order when the audio thread observes a successful cancellation. If playback ends first, call stop() on the audio thread. Control retains all objects until join. In 18 simulated cases each incoming player stopped once on its startup thread, never entered process(), and was destroyed once. The original channels matched the reference. This is a lifecycle test with preloaded PCM, not a device latency measurement.

Use start_group on the audio thread for a newly prepared, stopped group. If a player fails to start, the helper immediately stops only the players started by that call, in reverse order. Keep the playing group active. Join before destroying instances on the control thread. In 21 Windows x64 simulations the host forced a startup refusal. The rejected group never processed audio, the original PCM matched through rewind, and every rejected instance was destroyed once. No actual device failure was tested.

After scheduling, the control thread can poll status(index) without reading audio-thread storage. An unknown index returns unscheduled. pending and deciding are provisional. A successful publish can still be late if the callback already needed that edit. accepted means the audio thread selected it. cancelled and dependency_skipped distinguish a cancellation from its effect on later edits. start_failed indicates player startup failure. At all three rates, the probe delayed preparation of slot 1 past its first required block. Rewind preserved the decisions. This simulates late delivery using pre-rendered audio.

TrioSequence follows the GroupSequence control and audio contract for three fixed voice positions. Schedule up to eight changes before playback. After reviewing the new singer, verify the two retained stems before replacing just the middle voice against slot 0. Cancelling slot 1 also skips its dependent slot 3. The Windows x64 probe compared five scheduled fades against three separate renders through seeks and block size changes. These tests use preloaded audio.

[check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [renderWindows](../cast-worker.md#en)

TrioHandoff schedules one switch for three voices in fixed order. The host checks IDs and generation before publishing three packets of matching extent. The 480-source-frame fade changed both chorus pitches together while the lead stayed identical. Late or cancelled publication kept the original trio. All nine simulated two-thread tests passed at 44.1/48/96 kHz. GroupHandoff and GroupSequence remain two-voice examples.

The --trio-seek-rate probe compares three separate CLAP outputs against full stems. The offline /5 test changed the availability of two file banks between requests. Partial recovery, loss and a simultaneous swap each matched 6000 source frames per voice at all three rates. No device test.

Cancel a zero-based GroupSequence slot from control before the audio thread decides it. True permanently skips it, even on rewind. An invalid, already decided or cancelled index returns false. A dependent reuse or single-voice replacement cannot silently borrow another base. Independent later switches keep their times. Retain players through stop and join. The eight-slot test above used 1, 257 and 512 frame blocks at all three rates.

For one scheduled GroupHandoff, cancel() competes with the first block that can mix B. True permanently excludes B even if switching() was true on a preceding block. False means already cancelled or committed. Keep both groups until stop and join. Cancellation does not interrupt synthesis or reclaim players. Use a new handoff for a later edit. The --recall-rate test covers cancellation before publication, during loading and after startup, plus refusal after the fade.

Use joinTransportCast on the control thread for contiguous DAW intervals in dispatch order. Supply held per part for state reuse and approved for verified recall. Each request must match sourceWindow. A shared interpolation sample is kept once only if it matches on every voice. A gap, conflicting sample or changed source rejects the group. The combined source must fit the worker limits. joinCast still requires disjoint source intervals.

Pass the first absolute host frame and positive frame count as integers. Request from floor(first × 48000 / rateHz) through ceil((first + count − 1) × 48000 / rateHz), inclusive. Play only the host interval. The extra sample supplies linear interpolation. Invalid clocks, unsupported rates and source windows over 60 s throw. The --seek-rate probe reads Hz, first and count from window.txt. Both casts matched full playback at all three rates with 1, 257 and 512 frame blocks.

The --seek probe reads the two pairs above. The region must fit in the full render and match its samples. After reopening the edit, both CLAP outputs matched every sample during seek, separate region playback, full rewind and repeat, with extended or alto on the lower part. Offline test host only.

To change one singer, supply its OSTFPCM1 packet and the base pair to retain the other voice from. Omitting base selects the initial pair, even after other switches. A supplied base must be an earlier published index. If that pair missed its deadline the dependent switch is skipped. The host checks IDs, generation and dependencies before publishing. A shared player runs once per segment with no fade applied to it. In this five-switch offline test, three single replacements and two recalls used 3 additional players versus 10 for fresh pairs. At each rate 4626 retained samples also matched the original voice directly. This tests playback of prepared audio, not synthesis cost.

To replay the exact same pair, select the initial pair or a previously published lower index on the control thread. Only an accepted source can play. A missed source stays unavailable through chained references. Invalid, forward, duplicate and ninth slots were rejected. Use fresh packets for changed lyrics, pitch, dependencies or voice order. Player count fell from 18 to 4 for this alternating example. Calculated PCM payload fell from 8,333,280 to 1,851,840 bytes. Process memory was not measured. The eight-switch test used prepared pairs. The separate five-slot test used two threads.

For multiple switches, use GroupSequence with the same initial pair and thread lifetime as GroupHandoff. Schedule up to eight nonoverlapping fades in order before playback, each at least two source frames. Publish complete pairs in any order by zero-based index from one control thread. A failed load may be retried before the deadline. On the audio thread, the first block needing each change fixes its acceptance, including on a forward seek. Late pairs remain unused on rewind. Read accepted and channel on the audio thread. Retain all players until stop and thread join. The offline test scheduled five changes, skipped the second and compared two voices with independently calculated samples. The three closely spaced cuts test block splitting. No device timing or listening test.

GroupHandoff schedules one change per run. Prepare A with defer=true, then call start() on each player on the audio thread. Keep A alive. After playback starts, one control thread checks the generation and voice order and calls publish with both B packets of matching extent. True means ready. The audio thread checks switching() after render to learn whether B was accepted, even before the fade. Read channels 0 and 1 only after success and before the next render. A late publication stays unused across seeks. Call stop() on the audio thread, stop A there too, then join before destruction on control. The two-thread offline test forced a callback between loading B1 and B2, rejected truncation, shifted origins and duplicate publication, and checked both on-time and late output. It used previously synthesized PCM and measured no hardware deadlines.

Pass the same host rate to both replace_group calls. Only 44100, 48000 (default) and 96000 Hz are accepted. GroupFade keeps start and length in 48 kHz source frames. render takes absolute first and count in host frames. A rate mismatch returns false. The rate table compares 2200 frames per voice against independent interpolation and gain calculations. Five 257-frame seeks and all block sizes matched continuous output exactly. The WAVs remain at 48 kHz.

For a scheduled singer change, prepare two groups of two reference players before playback. Keep both alive and unchanged. Render 1–512 frames per call, splitting at seeks. Discard both outputs on false. The separate Windows x64 offline probe used 1, 257 and 512 frames. Compare the two 2 s files at 1 s with identical gain. The table shows the largest adjacent sample difference over 480 frames including entry. No device deadline or listening test. The stopped replacement below is independent.

Use a serialized control path with playback stopped and no outstanding process calls. After prepare, candidate returns independent packet copies for the latest unconsumed ticket. Route by stable voice ID in a fixed host order. OSTFPCM1 carries no voice identity. Reject missing, foreign, cancelled and stale tickets before handing packets to receivers. Serialize the final handoff with new requests and cancellation. The Node test uses synchronous dispatch to a separate native probe, not a distributed transaction.

Include prepared_group.hpp with the CLAP headers. Supply a callable that creates one new uninitialized instance of the reference PCM player per call. Keep the host and module alive until the Group is destroyed. The helper checks common rate, origin and length, then loads and starts each new instance at 48 kHz with 1–512 frames per block. On failure, dispose of candidates, keep the old group and cancel the ticket. On success, replace the complete group and commit the ticket before resuming. Rebuild the group for a different voice count. This can temporarily double instance memory. No live swap or crossfade.

On Windows x64, two CLAP 0.2.0 example instances produced 319,680 matching samples across four passes. The second packet lost one byte or moved one frame. Both failures retained both prior outputs. Only the reference player was tested. No commercial DAW or third-party state format was tested.

## ja

`candidate.save / --open-mix` · 現在の試聴結果を新しいフォルダーに保存します。内容は request.json、before.json、after.json、pins.json、0.json、0.f32le の6件です。設定は合成時点の値を使います。古い試聴結果や変更された PCM は拒否します。保存成功後にだけフォルダーを採用し、返された照合値を別に保持します。先頭の2件を --open-mix に渡すと、Python がワーカーなしでモノラル音声を検証して書き出します。再編集にはその配置情報、保存した要求と前後の状態、元のスコア、一致する音源が必要です。スコア、音源、声部ごとの音声はフォルダーに含みません。表の2声はクリップ内の480ティックにある試聴値を変更しています。

`worker.exchange(requests, secondReplyTimeoutMs, controls)` · controls.signal に任意の AbortSignal を渡します。同期コールバック onFirstReply は各組の1件目のチケットが一致すると、受信件数 received と未受信の pendingTickets だけを通知します。AbortError にも同じ情報が入ります。送信前の中断なら通信を再利用できます。送信後の中断では専用プロセスを終了し、両側の応答を破棄します。切断してワーカーを閉じ、選択中の版に再接続して新しいシグナルと下書きで編集します。中断した下書きは再試行できません。受け渡しが済んだ組には後からの中断は影響しません。

`worker.exchange(requests, secondReplyTimeoutMs)` · 任意の secondReplyTimeoutMs（1〜2147483647の整数）は、1件目の完全な応答でチケットが一致してから計測します。省略時は組全体の期限だけを使い、指定時は先に達した期限を適用します。行の途中まで受信しても延長しません。時間切れでは OSTF_TRANSPORT_LOST の reason が timeout になり、phase（hello、pair、second-reply、close）、設定値 limitMs、受信件数 received、未受信の pendingTickets を返します。両側の結果を破棄してワーカーを閉じます。下書きの再試行は通信処理に失敗した場合に限ります。1500 ms は試験用の設定です。

`await recovery.close()` · 復元画面を閉じるときはオーディオスレッドの外で close() の完了を待ちます。この復元だけに中止を通知し、起動が遅れた分を含めて全ワーカーの終了を待ちます。繰り返し呼んでも同じ Promise を返します。終了処理の失敗は AggregateError で通知します。起動処理が応答しない場合は完了しません。再開には新しい復元オブジェクトを作ります。保存音声と確定済みの編集状態は維持します。

`startWorker(registration, signal)` · 起動時に signal を openPairedWorker に渡します。コントローラーは exchange にも同じ signal を渡します。新しい要求の検証が通ると前の復元に中止を通知します。OSTF_STALE_RECALL は破棄し、最新の結果を使います。起動中に中止できない場合も、終了処理のためにワーカーを返してください。

`recovery.refresh(ticket, nativeDir, startWorker)` · ドライブを再接続したら、新しい連番チケット2個と新規ワーカーで登録済みのパスを再確認できます。ファイルがなければ保存音声と最新の missingBanks が返ります。内容が異なる場合は呼び出しが失敗します。失敗時は stored.readFrames(first, frames) で保存音声を引き続き使えます。

`stored.bankRecovery(registration)` · 選択中の版ごとに、ホストが管理する登録引数から復元用オブジェクトを作ります。restore(locations, ticket, nativeDir, startWorker) に保存済みの SHA-256 とホスト上の絶対パスを対応付けた Map を渡します。毎回新しい連番チケットを2個使い、ワーカーはコントローラーが閉じます。同じオブジェクトで復元を続けると確認済みのパスを引き継ぎます。registration() は登録引数のコピーを返します。復元に失敗しても直前の登録は残ります。全音源がそろい再合成結果が一致するまでは保存ミックス全体を使えます。スコアにパスは書き込みません。

`stored.recall(hello, ticket, nativeDir, exchange)` · 毎回新しい連番チケットを2個使います。保存音声と編集可能な結果の両方に、先頭の要求番号 recallTicket と isCurrent() が付きます。保留した結果を反映する直前に確認します。新しい要求番号の確保、切断、履歴の変更で false になります。番号確保前に拒否した要求は影響しません。音源ファイルの変更を監視する機能はありません。同じ版への再要求でチケットが古い、初期応答が不正、音源の登録内容が異なる場合はチケットを消費せず、進行中の再合成や編集状態を維持します。中断通知の中から届いた要求も、正しい最新のものを優先します。重なる要求には別の専用ワーカーを使います。通信関数の第3引数にある controls.signal をワーカーへ渡します。照合済みの別の版への切替、次の再合成の開始、切断で以前の処理を中断し、AbortError を返します。中断に対応しない接続先から届く古い応答は破棄します。ワーカーの終了処理はホストが別途行います。履歴の照合に失敗しても進行中の処理は継続します。照合値が一致する音源の欠落が初期応答で分かれば、合成要求を送らず phase が hello の保存ミックス全体を返します。接続後の欠落なら両側の応答を確認し、phase が render の保存ミックス全体を返します。missingBanks で保存時の音源と対象声部を確認できます。登録内容の不一致、未登録の経路、古い応答、通信障害ではエラーを返します。同じ音源を復元したら新しいチケットで recall を呼び直します。再合成したミックスが一致した場合のみ編集可能になります。ワーカーはホストが管理します。

`stored.readFrames(first, frames)` · 確認済みの保存ミックス内で、ホストの絶対フレーム位置から正の整数フレーム分を指定します。モノラル float32 LE の Buffer を毎回コピーして返します。音源が不足している間や再接続中も合成せずに読み出せます。missingBanks で切替前後のどちらか、声部、経路、保存済み音源の識別情報を確認できます。再編集には一致する音源と再合成結果の照合が必要です。別の版を選ぶと以前の読み出しは無効になります。オーディオコールバックの外で使います。

`selectRevisionAndWait` · 確認済みの受領記録と、それに対応する要求、両配役の状態、PCMを渡します。照合に失敗しても現在の試聴は続きます。成功すると最新の試聴を中断し、担当ワーカーが終了してから保存ミックスのコピーとフレーム位置を返します。再接続は完了を待ってから行います。別の版の選択、切断、接続で古い待機は失効します。終了処理に失敗した場合はエラーを返し、選択した版を保存音声モードに保ちます。ホストが独自に起動した別のプロセスは待機対象外です。

`openPairedWorker(child, timeoutMs, startupSignal)` · 再起動時も含めて launch(signal) の引数を任意の startupSignal に渡します。初期応答を待つ間に次の編集が届くと、専用プロセスを閉じてから AbortError を返します。起動設定が不正な場合もプロセスを終了します。初期応答を受け取った後の中断は exchange の controls で指定します。ホストが信頼する実行ファイルと引数で専用の子プロセスを起動し、標準入出力と標準エラーをパイプで渡します。アダプターがプロセスを管理します。finally で必ず worker.close() の完了を待ちます。チケット昇順の2件を1組ずつ送ります。UTF-8のJSONは1行につき要求4 MiB、応答8 MiBが上限です。初期応答、各組の通信、終了の既定の制限時間はそれぞれ180秒です。通信断では両側の結果を破棄します。不正な完全行や明示的なキャンセルは再試行しません。試験では最初の合成応答を受けた時点で専用のCPythonプロセスを終了します。

`latestSinger(hello, ticket, change, nativeDir, launch)` · 歌手切替を設定した声部で、切替前（before）または切替後（after）の歌手を変更します。current は保存版の該当側の route と binding を両方渡し、selection は初期応答と一致する別の登録音源を指定します。前後で同じ音源は指定できません。両側の確認済み音素計画と連番チケット4個が必要です。発音時刻、ピッチ補正、変更対象以外の声部音声を照合します。latestCombined と同じ試聴枠を使うため、未保存の変更を残すには latestCombined に singer と boundaries、pitch の少なくとも一方を渡します。選択中の版を基準に、残したい変更をすべて再送します。歌手変更は指定側だけ、発音・音程の変更は両側に適用されます。previewCombined と prepareCombined でも同じ形式を使えます。ワーカーの初期応答が異なる場合は再確認が必要です。

`latestCombined(hello, ticket, changes, nativeDir, launch, options)` · 連続編集では選択中の版を基準に毎回すべての変更を渡します。通常は連番チケット4個、options.retryTransport が true の場合は初回成功時も8個確保します。通信処理で OSTF_TRANSPORT_LOST が返った場合だけ、自動で1回再起動します。前のワーカーを閉じ、再起動後の初期応答を照合し、新しいチケットで両側の事前確認と合成をやり直します。キャンセル、声フォントの変更、通信規約違反では再試行しません。入力を手元で検証してから古い合成を中断します。launch(signal) は初期応答が同じ専用の openPairedWorker を返します。前のワーカーを閉じてから次を起動し、待機中に置き換わった編集は起動せずに飛ばします。取り消された呼び出しは AbortError になり、古い試聴結果は保存できません。最新の試聴が成功するまで選択中の版を保持してください。切断時も待機中の処理を中断します。オフライン専用です。

`prepareCombined` · 編集可能な状態で変更内容をメモリにコピーします。run は previewCombined と同じ試聴結果を返します。通信関数が error.code に OSTF_TRANSPORT_LOST を設定して失敗した場合だけ、ホストから1回再試行できます。AbortError、不正な応答、エンジンの拒否は対象外です。ワーカー再起動後は同じ版を再照合し、新しいチケットで事前確認から合成までをやり直します。別の編集の送信や版の選び直しで下書きは失効します。例ではチケット7から使用できると仮定しています。

`previewCombined` · 上の moves と同じ保存版を基準に、音素境界とピッチをまとめて試聴します。boundaries と pitch に各1〜64件の配列を渡します。両配役の確認済み音素計画と clip-point-cents/2 への対応が必要です。連番のチケット4個で、両配役をまとめて事前確認と合成に各1回送ります。currentFrame または currentCents が古いと送信前に全件を拒否します。成功時は返された試聴結果をまとめて保存し、失敗時は選択中の版を維持します。

`previewBoundary` · 確認済みの両配役で、隣接する音素のイベントIDと現在の境界位置が一致する必要があります。48 kHzの絶対フレームで、両音素が要求区間に残り、スコアのtickに正確に対応する位置を指定します。元の位置に戻すと境界調整を解除できます。単独の変更、または声部をまたぐ1〜64件の変更を配列で渡します。すべての currentFrame は選択中の同じ版を基準にし、全体で新しい連番のチケットを4個使います。隣の境界があった位置を越えてまとめて移動できます。重複、古い位置、移動後の長さが0以下の音素があれば全件を拒否します。previewPitch と同様に試聴結果を save(directory) で保存し、次の変更を重ねる前に開き直します。現在位置が古い場合やピッチ補正、対象外の声部音声が変わった場合は拒否します。

`previewPitch` · 切替前後の歌手ごとに before.timing[voiceId] と after.timing[voiceId] を参照します。startFrame 以上 endFrame 未満は48 kHzの絶対位置です。offsetFrames と frameCount は要求区間のPCM内での位置と長さです。復元時に音素情報があれば、ピッチ編集でノートとの対応、発音区間、境界移動が変わった場合に changed phoneme timing で拒否します。音素計画のない /4 では過去の時刻と照合できません。前後の両方で確認済みの /4 または clip-point-cents/2 を持つ /5 を使います。解除するときは cents の代わりに reset:true を渡し、両側の現在値と currentCents を一致させます。数値の0は音程の指定です。最後の試聴値を解除すると pitchEdit 全体が外れ、発音時刻と歌手の指定は維持されます。再読込後も試聴値を追加できます。以前と同じ音声になっても、新しい保存結果の照合値を使います。スコアにある点の試聴値を追加・変更でき、変更後の合計は各側64点までです。初回の currentCents にはスコアの値を指定します。readAuthoredPitchPoint(score, edit) は songTick、interpolation、value を返します。点が一意に決まらなければ undefined です。テンポ変更で補間のために分割された位置だけでは編集点になりません。表は曲頭からのフレーム位置です。線形補間では点より前から音が変わる場合があります。at はクリップ内のティックです。currentCents は両方の試聴値と一致する必要があります。cents は変更後の値で、スコア上の元の値は expectedCents に残ります。スコア自体の点の追加・削除は対象外です。毎回選択中の版を基準にし、連続する要求番号を4個使います。ホストの exchange は発音確認と合成の順に呼ばれ、各回2要求を受け取り同順で2応答を返します。失敗時は元の編集状態を保持し、次の試聴や切断で古い応答を無効にします。候補には request、pcm、receipt と、前後の before、after（各 bytes、sha256、packets）が入ります。採用は別操作です。両方の全声部を再合成し、表の等号は変更していない声部のバイト一致を示します。

`selectRevision` · 同じスコアの確認済み履歴から別の版を選択します。ホストで履歴位置を確認し、--reopen、--undo、--redo のいずれかで得た placement と、対応する要求、前後の保存状態、WAV ヘッダーを除いたモノラル float32 LE の音声を渡します。不一致の場合は以前の編集状態を維持します。成功すると古い処理と編集セッションを無効にして stored に戻り、要求番号は引き継ぎます。再検証が済むまで選択先の WAV を保持します。古い reconnectBanks は終了処理後に OSTF_STALE_RECALL を返します。合成自体は最後まで実行される場合があります。useEditor はホスト側の関数です。

`reconnectBanks` · 起動処理が重なる場合は reconnectBanks を使います。workerArgs にはホストが管理する音源登録以外の起動引数を渡します。ホストは照合値付きの登録で専用ワーカーを起動し、失敗時は後始末を行い、成功時に {hello, exchange, close} を返します。制御側は起動を待つ前に要求番号を2個予約し、後の選択で無効になったワーカーも閉じます。古い番号で新しい接続を切断することはできません。参照ワーカーは起動時にも音源を照合します。ファイルがなければ stored を返し、別の内容に変わった場合や起動結果が古い場合は Promise が失敗します。最新の結果が editable になるまで確認済み WAV を保持します。時間制限と画面上の選択管理はホスト側で行います。

`remapBanks` · absolutePath はホストのファイル選択画面で指定します。bankArgs はホストが管理する既存の --bank 引数だけを並べた配列です。保存済みの照合値と移動先の組を1件以上渡します。要求、前後の保存状態、スコア、登録名、選択した音源（各16 KiB以下）を照合し、新しい引数配列を返します。失敗時は例外となり、元の配列は変わりません。ホスト側の restartWorker で各引数を個別に渡します。スコアからローカルパスは読みません。別の音源を移すときは返された配列を使います。両方の合成結果が accept を通るまで WAV を保持します。この制御スレッド用の例ではディスク探索、パスの保存、歌手の変更は行いません。

`missingBanks` · 保存音声を維持する場合、showMissingBanks には不足した音源の照合値ごとに1件を渡します。各項目には確認済み状態から取得した voicebank（id、version、sha256）と、切り替え前後での使用箇所 uses（side、voiceId、route）が入ります。起動時と送信後の両方で使えます。従来の side と voiceIds は最初の失敗応答を示します。一覧が空でも編集できるとは限らないため、mode と起動時の診断を確認します。showRouteStatus はホスト側の関数です。表は不足した2音源の使用箇所が4件から1件に減り、両方復旧した結果です。

`bank-digest-mismatch` · 音源の照合値が異なる場合、acceptOrKeep は例外を返します。error.bankMismatch の side と voiceIds を確認し、検証済み WAV を維持して編集を止めます。先に届いた切り替え前の音源不足で、切り替え後の不正な応答を見落とさないようにします。元の音源を戻してから新しい要求番号で両方を再試行します。表は下の音源取り外し試験の続きです。

`acceptOrKeep` · 要求送信後に音源が不足した場合は確認済みの WAV を維持します。acceptOrKeep は最初に失敗した側と保存声部IDを返します。再生対象外の保存声部も含みます。成功した片側と保存音声は混ぜません。他の失敗は例外になります。音源を戻した後、新しい番号で connect を呼び、両方を再要求します。表は要求を読み取った後、音源確認の直前に試験用ファイルを外し、同じプロセスで再試行した結果です。exchange と showMissingBanks はホスト側の関数です。

`createTransitionRecallController` · 確認済みの版ごとにコントローラーを作り、再接続は制御スレッドで順に実行します。ワーカーの再起動や音源交換の前、通信失敗時に disconnect を呼び、保存済み WAV は別に保持します。greetWorker と exchange はホスト側で用意します。connect は音源が不足していても、連続する新しい安全な整数の要求番号を2個使います。切断後の応答、同じ応答の二重採用、古いセッションからの編集は拒否します。起動失敗時は保存音声を維持します。試験では alto のファイルを外し、元の照合値のまま別の音源を同じ場所に置き、元のファイルを戻して再接続しました。ファイルの自動監視は含みません。

`--reopen` · 履歴位置を変えずに現在の版を開き、検証済みの WAV と標準出力の配置情報（placement）を保持します。再生には合成ワーカーも音源ファイルも不要です。再編集には要求、前後の保存状態、スコアの各ファイルを Buffer で渡し、ワーカーの初期応答を指定します。音源の未登録や不一致では stored が返り、diagnostics.before と diagnostics.after で保存した全声部を確認できます。pending の場合は2要求を順に送り、対応する応答だけを accept に渡します。制御側で各声部の音声、時刻、ミックスの照合値を確認してから音量とフェード（gains、start48、length48）を編集できます。render は毎回、開いた時点の要求を基準にします。失敗時は WAV を維持し、採用前に履歴位置を再確認します。

`--branch` · Undo 後の編集では、新しい要求と番号順の照合値一覧を、それぞれ別に保持した SHA-256 とともに渡します。受信側は新しいミックスをスコアと照合し、現在位置までの履歴に新しい1件を加えて別ファイルに保存します。既存ファイルは残ります。ホスト側で元の履歴の照合値と現在位置が変わっていない場合に限り、返された historySha256、index、requestSha256 を一緒に採用します。新しい履歴では以前の Redo を選べません。元の履歴は元の照合値で読み出せます。このオフライン例は上限超過、履歴の未知フィールド、現在と同一の記録を拒否します。DAW のプロジェクトロックはホスト側が担当します。

`--undo / --redo` · ホストは信頼できる履歴の SHA-256、0始まりの位置、現在の要求の SHA-256 を別に保持します。履歴は古い順に2～64件、全体で1 MiB以内です。例の山括弧は各ファイルの元バイト列の SHA-256（小文字の16進数）に置き換えます。pins は番号順の受領情報1～64件分です。pcmSha256 は WAV ヘッダーを除く結合後の float32 LE を対象とします。移動先の状態 JSON 2件、要求、保存済み区間を渡します。検証して復元するのは隣の1件です。成功後もホストの位置が変わっていないことを確認し、復元先の要求と返された位置を採用します。Undo 後に新しく編集した場合は先の履歴を外し、新しい履歴の照合値を保持します。歌手モデルやネイティブプレーヤーは不要です。永続化と同時編集の管理はホスト側で行います。

`--edit-mix` · 歌手の変更と同時に音量とフェードも編集できます。A/B は編集前、C/D は編集後の確認済み音声の組です。声部の割り当て、ブロック長、スコア、再生範囲とレートは固定します。音量の補間条件、フェード、ミックスに使うサンプルが区間全体で変わらない場合に再利用します。個別に編集するときは毎回、直前の要求、分割音声、照合値を引き継ぎます。音声が同じでも古い照合値は無効になる場合があります。表は2声と3声を合わせた区間の再処理回数です。主旋律の音量、切り替え前のコーラス歌手、フェード長（257から193）を順に変更すると54回、まとめると24回で、最終照合値とWAVの音声が一致しました。歌声の生成は集計対象外で、処理時間は測定していません。

`--edit-fade` · 全区間の要求を複製し、48 kHz 基準の開始位置 start48 と長さ length48 の一方または両方を変更します。確認済みの両音声、元の分割音声、信頼できる照合値を保持します。終点は start48 + length48 − 1 です。変更前後で早い方の始点まで、または遅い方の終点から先に収まる区間は、ホスト時刻を丸めずに判定して再利用します。変更がなければ全区間を再利用します。表の番号は試験の6区間（0～5）のうち再処理した区間です。結合には新しい照合値を使います。範囲外、長さ2未満、他項目の同時変更は拒否します。

`--edit-singer` · voiceId の切り替え前（A）または後（B）の歌手を変更し、確認済みの音声を用意します。変更後の組が C と D です。OLD.json を複製し、信頼できる保存状態に合わせて beforeSha256 と afterSha256 だけを更新します。スコア、収録範囲、ほかの再生声部は固定します。区間ごとに補間に必要な隣接サンプルまで比較します。フェードの始点では A だけ、終点では B だけを使います。再利用した音声も新しい照合値で結合します。表は 44.1、48、96 kHz で実測したミックスの処理区分です。歌声の生成は別処理です。

`--edit-gains` · 全区間の要求を複製し、gains だけを編集します。元の要求、保存状態、番号付き音声と受領情報、別に保持した照合値を使います。ホストを呼ぶ前に全区間を検証します。補間に必要な前後の点を含め、全声部の時刻と float32 の音量が一致した区間だけ再利用します。点を移動した場合は同じ音量でも再処理することがあります。reuse.json で再生順に判定を確認し、PCM を再利用した区間も新しい照合値で結合します。試験では各レートで先頭から257フレーム目の主旋律の音量点を変更しました。省略するのは合成済み音声のミックス処理です。

`--split / --join` · 信頼できる全区間の要求を1つ使います。開始と終了を除くDAWの絶対フレームを昇順で最大63点指定します。各分割位置は次の区間の先頭です。送信側は区間ごとにホストを呼び、新規フォルダーに番号付きの受領情報 .json と音声 .f32le を書きます。成功時の標準出力は照合値の配列として UTF-8 で別途保管します。レート、ブロック長、歌手、音量カーブの絶対位置は共通です。受信側は1～64区間の連続性と全区間の一致を検証してから WAV を作ります。48 kHz の補間用サンプルは追加しません。終了コード 0 の場合だけ標準出力の first と partCount を使います。最長60秒は全体に適用します。

`receive_transition.py` · 信頼できる合成処理の標準出力は末尾の改行まで保存し、受信時点でその SHA-256 を別に保持します。元の要求、承認済みの両状態、保持した照合値を Python 受信例に渡します。音量カーブ、歌手設定、合成要求ID、区間、PCM の長さ・照合値・全サンプルの有限性を確認します。声フォント、CLAP 本体、声部別音声は不要です。終了コード 0 の場合だけ、標準出力の rateHz を基準に新しい WAV を first に配置します。先頭の無音や配置情報は WAV に加えません。照合値は送信者認証や音質の保証には使えません。

`render_transition.mjs` · 制御側から信頼できるビルドと要求を使って実行し、例の照合値を別途承認した各 state.json の SHA-256 に置き換えます。保存順は両フォルダーで異なっても構いません。voiceOrder で2声か3声を選び、voiceId で1声を変更します。選択した他の声部は歌手設定と PCM が一致する必要があります。各IDにDAWの絶対フレームで音量カーブを1本ずつ指定します。状態と選択音声を照合してから処理し、終了コード 0 の場合だけ新規モノラル float32 LE を first に配置します。標準出力には歌手、合成要求、処理計画と音声の照合値を返します。計画の照合値はブロック長と処理順に並べた float32 の音量設定を含みます。電子署名ではありません。

`--gain-transition` · 歌手を1回切り替えるには、音量制御の例に transition.txt と replacement.pcm を追加します。ホストで声部IDを0始まりの処理番号に対応付け、切り替え前後を同じ音源区間で準備します。CLI は区間の不一致や音声範囲外の切り替えを拒否します。切り替えは48 kHz の絶対位置で両端を含む2フレーム以上です。新しい歌手の比率を smoothstep で変化させ、混合後の声にDAW側の同じ音量カーブを適用します。他の声部は1回だけ読みます。再生中は各プレーヤーを保持してください。終了コード 0 の場合だけ新規のモノラル float32 LE ファイルを使います。

`--gain-bus` · 声部IDを番号付きの OSTFPCM1 ファイルと音量カーブに同じ順で割り当てます。制御側で各声部に1～4096点を指定し、再生中は計画を変更しません。時刻はDAWの絶対フレームで昇順、重複不可です。有限の線形ゲインを直線補間し、範囲外では端の値を保ちます。prepare の失敗で計画は無効になります。レート変更時は再作成してください。Windows の例は区間が一致する2声・3声、44100、48000、96000 Hz、1～512フレームのブロックに対応します。補間用の隣接サンプルを含む入力範囲内で最長60秒です。終了コード 0 の場合だけ新規モノラル float32 LE 出力の先頭を FIRST に配置します。音量制御はホスト側で行い、CLAP の音量パラメーターは登録しません。

`VoiceBus<N>::mix_checked` · 再生成功後、2声または3声を有限の線形ゲインで1～512フレームずつモノラルにまとめます。リミッターはありません。合計が非有限値または float32 の範囲外なら、元の声部を維持し、バスだけを無音にして最初の異常フレームの絶対位置を返します。ゲインや区間が不正なら invalid_group_or_range を返します。正常な入力で再計算してください。pair.resolveMix はバスまたは声部内の切り替えの異常を扱い、歌手を特定しません。Windows x64 で再生後に15件のバスのオーバーフローを起こし、同じ区間の再計算を確認しました。声部内の混合診断15件は模擬データです。

`bindTransitionReports` · 1回の切り替えごとに両方の保存状態と [voiceId, Buffer] の組を照合します。スコアの照合値、合成元の区間、処理順が一致することが条件です。同じ声部・時刻でも、報告された側に従って singer.route、singer.binding、合成要求、PCM を特定します。mix と retained はどちらの歌手かを一意に決められないので拒否します。切り替えごとに新しく対応付けてください。ローカルで5通りの順序と3レート、計90件を検証しました。変更後だけを扱う従来の受信例も使えます。

`offline-playback-report/1` · 承認済みの切り替え先の状態と [voiceId, Buffer] の組を実際の処理順で渡します。PCM の照合値を確認して順序を固定し、信頼できる子プロセスに binding.runId を渡します。終了コード 0 の場合に限り、切り替え先の診断 JSON を1行ずつ読み、voiceId、requestId、packetSha256 に対応付けます。実行ID、位置、区間が不正なら拒否します。再起動時や配線変更時は作り直します。実行IDは送信者認証や重複排除には使えません。2声・3声の歌手変更時に異常を起こすオフラインの接続例で、CLAP ABI の変更はありません。

`PlaybackReport` · 失敗箇所を調べる場合は render_checked を使います。従来の render も利用できます。false の場合はブロック全体を破棄します。呼び出し側が用意する report は最初に失敗した区間 [first, first + frames) を rate_hz のフレームで示します。voice は渡した声部順の0始まりの番号です。source で継続、切り替え前、切り替え後、混合を区別します。sample は書き込み不足を含む最初の非有限値の絶対位置で、処理エラーで位置が不明なら -1 です。invalid_group_or_range は要求区間と voice -1 を返します。成功時に none に戻るため、再利用前にコピーしてください。採用結果は status(index) で別に確認します。

`VoiceSequence` · A は元の歌手、B は変更後の歌手です。最初の3回の切り替えを含むブロックが失敗しても、期限を迎えた予約はすべて判定します。後から素材が届いても3回目の判定は変わりません。36200 の位置で採用済みの歌手で再開し、4回目は予定時刻まで保留します。Windows x64 で2声・3声、3レート、3種類の異常、準備済み・遅延の計36条件を試し、復帰後、次の切り替え、巻き戻し後の音声を別途再生した結果と照合しました。

`render` · 1声でも処理エラー、書き込み不足、非有限値があれば render は false を返し、切り替え前にコピーした部分も含め全声部の出力を無音にします。ホストは失敗したブロックを破棄します。採用済みの切り替えは維持し、この再生例は次の絶対フレーム位置から復帰します。Windows x64 で2声と3声の各声部に3種類の異常を起こし、44.1、48、96 kHz で失敗した257フレームの直後の127フレームが正常再生と一致しました。外部エンジンの内部状態を巻き戻す機能はありません。

Node側で保存状態と承認済みOSTFPを検証し、声部IDで音声を渡します。C++ホストは全声部を確認済みテイクとバイト単位で照合します。同時刻の差し替え枠がある場合は再試行を移せません。差し替え採用時はその音声を維持し、取消後はホストが明示的に保存音声を選び、独立したプレーヤーで再生します。承認値の不一致とPCMの変更は拒否します。試験では承認値をローカルで生成しており、実運用では信頼できる値を別途指定します。Windows x64の模擬ホストで2声・3声、44.1/48/96 kHzの12条件を試験し、巻き戻し後も比較用フェードと全サンプルが一致しました。

期限超過や取消で未起動の再試行は、同じテイク・声部順・編集世代が今も必要とホストが確認した場合に限り、後の空き通常枠へ明示的に移せます。同じ枠からの移動は1回で、プレーヤーの追加生成はありません。二重使用を防ぐため、移動元の直後に同時刻の差し替え枠がある場合は拒否します。別の声部で起動に失敗したら、その失敗に対して retry_failed_voice を使います。移動成功後も移動先の status を確認します。Windows x64 の模擬ホストで2声・3声、44.1/48/96 kHzの計18条件を試験し、巻き戻しを含む参照PCMとの一致と起動・停止・破棄回数を確認しました。

起動失敗時だけ、失敗した声部の番号を0始まりで取得できます。再生中の歌声を保ち、後の未使用の通常枠に確認済みの1声部を渡します。入力や準備に失敗した場合はやり直せます。予約を送った後は期限超過や取消でも同じ失敗からの再試行はできません。採用結果は status で確認します。他声部の再起動は再生状態を持ち越さない参照例を前提とします。Windows x64 の模擬ホストで2声・3声の全位置、44.1/48/96 kHzの計15条件に起動失敗を挿入し、巻き戻しを含む比較用フェードとのPCM一致と起動・停止・破棄回数を確認しました。

歌手や音程を1声部だけ変えるときは、開始位置と長さを維持した OSTFPCM1 と、0から始まる声部番号を渡します。新規作成は1個です。以前の枠がプレーヤーを保持するため、終了までメモリ使用量は増えます。false なら以前の選択を維持し、true なら元の参照関係を引き継ぎます。後から参照元を取り消すと dependency_skipped になります。表の個数は初期準備を除きます。模擬ホストで期限超過を含む連続編集12条件と参照関係12条件を確認しました。

制御側は1スレッドで、再生前に最大7回分を予約します。全声部の差し替えには同じ切替時刻の次の枠を使います。枠切れ、データ不正、インスタンス生成失敗、期限超過では前の選択を維持します。成功は予約の成立を示し、起動失敗や採用は status で確認します。上表の12条件で事前合成PCMを別のフェード処理と照合し、巻き戻し後も一致しました。実DAWは未検証です。

再生前に、差し替える可能性がある変更を予約した直後に reserve_replacement を呼びます。全8枠のうち1枠を使い、直前の開始位置とフェード長を引き継ぎます。予約がない場合と満杯の場合は false を返します。元の予約の取り消しに成功したら、新しい音声を必要とする最初のブロックまでに別枠へ登録します。遅れた場合は直前の配役が続きます。元の予約を参照する変更は差し替え先を使いません。Windows x64で合成済み音声を使い、44.1・48・96 kHzで巻き戻しを含む18通りを検証しました。

GroupHandoff と TrioHandoff は、音声スレッドで取り消しを検出した時点で切り替え先のプレイヤーを逆順に停止します。次の再生処理がない場合は音声スレッドで stop() を呼びます。制御側は音声スレッドの終了までオブジェクトを保持します。模擬試験18通りで、切り替え先の各プレイヤーは起動したスレッドで1回だけ停止し、process() に入らず、破棄も1回でした。元の各声部は参照音声と一致しました。合成済み音声による試験で、実機の遅延は測定していません。

start_group は準備済みで停止中のグループに対して音声スレッドから呼びます。途中で起動に失敗すると、その呼び出しで起動したプレイヤーだけを逆順に停止し、元のグループの再生を維持します。音声スレッドの終了を待ってから制御側で破棄します。Windows x64の参照ホストで起動拒否を21通り模擬しました。失敗したグループは音声処理に入らず、巻き戻し後も元のPCMと一致し、各インスタンスの破棄は1回でした。実機の故障は検証していません。

予約後は制御スレッドから status(index) で各変更の採否を確認できます。範囲外は unscheduled、未確定は pending または deciding です。登録に成功しても、その音声が必要な最初のブロックに間に合わなければ late になります。採用は accepted、取り消しは cancelled、参照元を使えず見送った場合は dependency_skipped です。プレイヤーの起動失敗は start_failed です。合成済みの中声音声を使い、1番の準備完了を意図的に遅らせました。3レートとも巻き戻し後も判定は変わりませんでした。

TrioSequence は GroupSequence と同じ手順で、固定順の3声部を扱います。再生前に最大8回の切り替えを予約できます。例では歌手変更後に発音を再確認し、主旋律と下声の音声が一致することを確かめてから、0番の配役を基に中声だけを差し替えます。1番を取り消すと、その結果を使う3番も再生しません。Windows x64の模擬試験では3種類の合成済み音声を使い、巻き戻しやブロック長の変更を含め、5回のフェードを計算値と比較しました。

[check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [renderWindows](../cast-worker.md#ja)

TrioHandoff は固定順の3声部を1回まとめて切り替えます。ホストで声部IDと編集世代を確認し、開始位置と長さが同じ3つの音声を渡します。48 kHz基準の480フレームで、主旋律を変えずにコーラス2声のピッチを同時に切り替えました。遅延時と取り消し時は元の3声を維持します。44.1・48・96 kHzの2スレッド模擬試験9通りに合格しました。GroupHandoff と GroupSequence は従来どおり2声用です。

--trio-seek-rate は3つのCLAP出力を声部ごとに全体再生と比較します。/5 のオフライン試験では要求の間に2つのファイル音源の有無を変更し、一部復旧、追加消失、同時の入れ替わりで3レートとも各声部の元音声6000フレームが一致しました。実機の音声出力は未検証です。

制御スレッドからGroupSequenceの予約を0始まりの番号で取り消せます。音声側が採否を決める前に成功すると、巻き戻しても復活しません。範囲外、決定済み、取消済みの番号はfalseを返します。取り消した予約を参照する再利用や声部差し替えは、別の音声で補わずに飛ばします。独立した後続予約の時刻は変わりません。停止して両スレッドが終了するまでプレイヤーを保持します。上の8件を3レート、1・257・512フレームのブロックで確認しました。

GroupHandoffの予約を取り消すには、制御スレッドでcancel()を呼びます。Bを初めて混ぜるブロックの処理と競合し、trueなら直前のswitching()がtrueでも以後Bは鳴りません。falseは取消済みか切り替え確定済みです。合成は中断せず、両グループをstopとスレッド終了まで保持します。次の編集には新しいGroupHandoffを用意します。--recall-rateでは公開前、読み込み中、起動後の取消とフェード後の拒否を確認しました。

DAWの連続区間を要求順に並べ、制御スレッドでjoinTransportCastに渡します。状態を再利用する場合は各区間にheld、保存音声を使う場合は確認済みのapprovedを渡します。各要求はsourceWindowと一致させます。補間用に重なる1サンプルは全声部で照合し、一度だけ残します。欠落、値の不一致、音源の変更があれば全体を拒否します。結合後も取得上限が適用されます。従来のjoinCastでは重複を許しません。

ホストの絶対開始フレームと正の長さを整数で渡します。先頭位置を48 kHzに換算して切り下げ、最後のサンプル位置を換算して切り上げた位置まで取得します。末尾の追加サンプルは線形補間にだけ使い、再生区間は広げません。不正な時刻、表外のレート、取得範囲が60秒を超える場合は例外になります。--seek-rateはwindow.txtからHz、開始、長さを読みます。両配役とも3レート、1・257・512フレームのブロックで全体再生と一致しました。

検証ホストの--seekは上記の2組のファイルを読み、区間が全体に収まり、サンプルが一致することを確認します。編集後のスコアを再読込し、下声がextendedとaltoのどちらでも、途中再生、区間だけの再生、先頭からの再生、再シークでCLAPの両声部が全サンプル一致しました。オフライン検証用ホストでの結果です。

歌手を1人だけ替えるときは、その声部のOSTFPCM1と、もう一方の声部を引き継ぐ配役の番号を渡します。base を省略すると、途中で配役を変更していても初期の2声が基準になります。指定できるのは登録済みの小さい番号です。参照元の準備が間に合わなかった場合は、それに依存する変更も見送ります。ホストは登録前に声部ID、編集世代、依存素材を確認します。共通のプレイヤーは区間ごとに1回だけ処理し、フェードをかけません。試験の5回の切り替えでは、1声の変更3回と配役の再利用2回で追加プレイヤーが10個から3個に減りました。各レートで維持した声部の4626サンプルを元の音声とも直接照合し、一致しました。合成済み音声の再生試験で、合成負荷は測っていません。

同じ合成結果を再び使うときは、制御側で初期の2声か、登録済みの小さい番号を指定します。参照元が採用されなかった場合は、参照を重ねても再生しません。無効な番号、未来の参照、二重登録、9件目は拒否しました。歌詞・ピッチ・依存素材・声部順が変わった場合は、新しい音声を正しい順序で渡してください。2組を交互に使った例ではプレイヤー数が18から4になり、PCM本体のデータ量（計算値）は8,333,280バイトから1,851,840バイトに減りました。プロセス全体のメモリ使用量は未測定です。8件の試験は準備済みの音声、別の5件の試験は2スレッドで検証しました。

複数回切り替える場合は GroupSequence を使います。初期の2声の準備とスレッドの終了手順は GroupHandoff と同じです。再生前に48 kHz基準で2フレーム以上のフェードを時間順に最大8件登録します。重複は拒否します。制御スレッドは0始まりの番号で、準備できた順に2声をまとめて渡します。読み込み失敗時は期限前に再試行できます。音声スレッドは先送りを含め、新しい声が必要になる最初のブロックで採否を確定します。遅れた音声は巻き戻しても採用しません。accepted と channel は音声側で読み、停止して両スレッドが終了するまで全プレイヤーを保持します。オフライン試験は5件中2件目を見送り、2声の出力を別計算した波形と照合しました。短い間隔の3件はブロック分割の試験です。実機の処理期限と聴感は未検証です。

GroupHandoff は再生1回につき1回の切り替えに対応します。Aを defer=true で準備して保持し、音声スレッドで各プレイヤーの start() を呼びます。再生開始後、制御スレッドが編集世代と声部順を確認し、Aと同じ開始位置・長さのBを2声まとめて publish に渡します。true は準備完了を示します。音声側は render 成功後、次の呼び出しまでに channel(0) と channel(1) を読みます。switching() はフェード開始前でもBの採用を示します。間に合わなかったBは巻き戻し後も使いません。音声側で stop() とAの停止を行い、スレッド終了後に制御側で破棄します。2スレッドのオフライン試験ではBの1声目と2声目の準備の間にも再生し、欠損、開始位置のずれ、二重登録を拒否しました。合成済みPCMを使った試験で、実機の処理期限は測定していません。

新旧の replace_group に同じ再生レートを渡します。対応は44100、48000（既定）、96000 Hzです。GroupFade の開始位置と長さは48 kHz基準です。render の先頭位置は曲頭からの絶対位置で、処理数とともにホストのフレーム単位で指定します。レートの不一致はfalseを返します。上の表は各声部2200フレームを別計算した補間・ゲインの期待値と比べた結果です。5か所から各257フレームを取り出した結果と、処理幅を変えた結果は連続再生と完全に一致しました。比較用WAVは48 kHzです。

歌手の切り替え位置を事前に決め、再生前に新旧各2声の参照プレイヤーを準備します。両組を変更せず保持し、1回に1〜512フレームを処理します。シーク位置で区切り、falseなら両声の出力を破棄します。Windows x64のオフライン試験では1・257・512フレームで照合しました。各2秒のWAVは同じゲインで1秒目に切り替わります。表は開始点を含む480フレーム内の隣接サンプル差の最大値です。実機での処理期限と聴感は未検証です。以下の停止中の交換とは別の試験です。

再生を止め、音声処理が終わった状態で実行します。prepare の後、candidate で最新の未確定チケットから音声のコピーを取得します。OSTFPCM1 自体には声部 ID がないため、ホストが ID を照合し、毎回同じ順序で渡します。新しい要求・取消・最終切り替えは直列に処理します。Node の試験では別プロセスの検証ホストを同期呼び出しします。

CLAP ヘッダーと prepared_group.hpp を使い、呼び出すたびに初期化前の参照プレーヤーを作る関数を渡します。全声部の開始位置・長さ・レートを照合し、別インスタンスへ読み込みます。失敗時は候補を破棄してチケットを取り消し、成功時は全声部を切り替えてからチケットを確定します。声部数を変える場合はグループを作り直します。一時的に新旧両方のメモリが必要です。

表は Windows x64、48 kHz、2声部の実測です。下声のデータを1バイト削った場合も開始を1フレーム遅らせた場合も、主声と下声の両方が元のままでした。4回の出力計319,680サンプルが一致しました。市販DAW、他社製プラグインの保存形式、再生中の切り替えは未検証です。

## es

`candidate.save / --open-mix` · Guarde la vista vigente en un directorio nuevo con request.json, before.json, after.json, pins.json, 0.json y 0.f32le. Los metadatos se fijan al sintetizar. Se rechazan vistas obsoletas y PCM modificado. Adopte el directorio solo si save termina correctamente. Conserve los resúmenes aparte y pase los dos primeros a --open-mix. Python verifica y exporta la mezcla mono sin motor. Para editar se necesitan el JSON de posición, la solicitud, ambos estados, la partitura original y los bancos correspondientes. La carpeta no contiene partitura, bancos ni pistas individuales. Ambas voces se ajustaron en el tick 480 del clip.

`worker.exchange(requests, secondReplyTimeoutMs, controls)` · Pase AbortSignal en controls.signal. La función síncrona onFirstReply solo informa de received y pendingTickets al coincidir el primer ticket de cada par. AbortError incluye los mismos datos. Cancelar antes del envío deja el canal disponible. Durante el intercambio se termina el proceso dedicado y se descartan ambas respuestas. Desconecte y cierre el proceso, vuelva a conectar la revisión seleccionada y use un borrador y una señal nuevos. No se reintenta el borrador cancelado. La cancelación posterior a la entrega no afecta al par.

`worker.exchange(requests, secondReplyTimeoutMs)` · El plazo opcional secondReplyTimeoutMs (entero de 1 a 2147483647) empieza tras la primera respuesta completa con ticket correcto. Si se omite solo rige el plazo del par. Vence el primero de los dos y una línea parcial no lo amplía. OSTF_TRANSPORT_LOST con reason timeout informa de phase (hello, pair, second-reply o close), limitMs, received y pendingTickets. Descarte el par y cierre el proceso. Reintente el borrador solo si falla el intercambio. Los 1500 ms son para la prueba.

`await recovery.close()` · Al salir del panel, espere a close() fuera del hilo de audio. Solo cancela esta recuperación y espera a todos sus procesos pendientes, incluso si tardan en iniciar. Las llamadas comparten una promesa. Un fallo al cerrar un proceso pendiente produce AggregateError. Si el lanzador no responde, la espera no termina. Cree otra recuperación para continuar. Se conservan el audio guardado y la edición ya aceptada.

`startWorker(registration, signal)` · Pase signal a openPairedWorker al iniciar. El controlador también lo pasa a exchange. Una solicitud nueva validada cancela la recuperación anterior. Ignore OSTF_STALE_RECALL y mantenga el último resultado. Si el lanzador no admite cancelación, devuelva el proceso para que el controlador lo cierre.

`recovery.refresh(ticket, nativeDir, startWorker)` · Al reconectar una unidad, vuelva a comprobar las rutas con un proceso nuevo y dos tickets nuevos. Si faltan archivos, recibe el PCM guardado y missingBanks actualizado. Si cambia el contenido, se rechaza la llamada. En caso de error, use stored.readFrames(first, frames).

`stored.bankRecovery(registration)` · Cree un objeto de recuperación por revisión con los argumentos de registro del anfitrión. Pase a restore(locations, ticket, nativeDir, startWorker) un Map de SHA-256 guardados a rutas absolutas. Reserve dos tickets nuevos por paso. El controlador cierra cada proceso. Reutilice el objeto para conservar las rutas verificadas. registration() devuelve una copia. Un fallo conserva las rutas anteriores. La mezcla guardada sigue disponible hasta recuperar todos los bancos y verificar la síntesis. No se escriben rutas en la partitura.

`stored.recall(hello, ticket, nativeDir, exchange)` · Reserve dos tickets nuevos por intento. Los resultados almacenados y editables incluyen recallTicket (primer ticket) e isCurrent(). Compruebe su vigencia justo antes de aplicar un resultado pendiente. Otra reserva, una desconexión o un cambio de revisión lo invalidan. Una solicitud rechazada antes de la reserva no lo afecta. No detecta cambios del sistema de archivos. En la misma revisión se rechazan tickets antiguos, saludos inválidos y vinculaciones incompatibles sin consumir tickets ni interrumpir la recuperación o el editor. La solicitud válida más reciente tiene prioridad incluso si se inicia al recibir la cancelación. Use procesos dedicados distintos para solicitudes simultáneas. Reenvíe controls.signal en el tercer argumento de exchange. Otra revisión verificada, una nueva recuperación o una desconexión interrumpe la operación anterior con AbortError. Se descartan respuestas tardías si el transporte ignora la señal. El anfitrión debe cerrar el proceso. Una revisión inválida no interrumpe la recuperación. Si falta un banco identificado al inicio, se devuelve toda la mezcla verificada con phase hello sin enviar solicitudes. Si desaparece después, se comprueban ambas respuestas y se devuelve la mezcla con phase render. Consulte missingBanks para identificar bancos y voces. Se rechazan discrepancias, rutas no registradas, respuestas obsoletas o fallos de transporte. Restaure el mismo banco y repita recall con tickets nuevos. Solo una mezcla idéntica permite editar. El anfitrión gestiona el proceso.

`stored.readFrames(first, frames)` · Lea una cantidad entera positiva de cuadros dentro de la mezcla verificada desde una posición absoluta del anfitrión. Devuelve una copia Buffer mono float32 LE. Puede leer sin sintetizar mientras falten bancos o se restablezca la conexión. missingBanks identifica el extremo, la voz, la ruta y el banco guardado. Para editar, verifique el banco y la nueva síntesis. Otra revisión invalida el lector. Cada lectura asigna memoria y debe hacerse fuera del callback de audio.

`selectRevisionAndWait` · Use un recibo verificado con su solicitud, estados y PCM. Los datos inválidos no interrumpen la vista previa. Una selección válida la cancela y espera al cierre del proceso antes de devolver una copia de la mezcla guardada con su posición. Reconecte solo tras el éxito. Otra selección, desconexión o conexión invalida la espera. Si falla el cierre, se devuelve un error y la revisión sigue en modo almacenado. No se espera a procesos ajenos.

`openPairedWorker(child, timeoutMs, startupSignal)` · Pase la señal de launch(signal) como startupSignal opcional también en los reintentos. Si llega otra edición durante el saludo, se cierra el proceso dedicado antes de devolver AbortError. Las opciones de inicio inválidas también terminan el proceso. Tras el saludo use los controles de exchange para cancelar. El anfitrión inicia un proceso dedicado con ejecutable y argumentos de confianza y tres tuberías. El adaptador controla el proceso. Espere worker.close() en finally. Envíe un par a la vez con tickets crecientes. Cada línea JSON UTF-8 admite 4 MiB por solicitud y 8 MiB por respuesta. El límite predeterminado es de 180 segundos por saludo, par o cierre. Al perder la conexión se descarta el par. No se reintentan respuestas completas inválidas ni cancelaciones. La prueba termina su propio proceso CPython tras la primera respuesta de síntesis.

`latestSinger(hello, ticket, change, nativeDir, launch)` · Cambie el cantante anterior (before) o posterior (after) de la voz en transición. Incluya la ruta y la vinculación actuales del extremo guardado y una selección registrada distinta que coincida con el saludo. Los dos extremos deben ser distintos. Se requieren planes revisados y cuatro tickets. Se comprueban tiempos, ajustes de tono y las demás pistas. Comparte turno con latestCombined. Use latestCombined con singer y al menos uno de los campos boundaries o pitch. Reenvíe todos los cambios sin guardar respecto a la revisión seleccionada. Solo el extremo elegido cambia de cantante. Los cambios musicales afectan a ambos extremos. previewCombined y prepareCombined aceptan la misma estructura. Si cambia el saludo hay que volver a verificarlo.

`latestCombined(hello, ticket, changes, nativeDir, launch, options)` · Envíe todos los cambios respecto a la toma seleccionada. Reserve cuatro tickets por defecto u ocho con options.retryTransport en true incluso si el primer intento tiene éxito. Solo un fallo de intercambio OSTF_TRANSPORT_LOST permite un reinicio automático. Se cierra el proceso, se verifica el nuevo saludo y se repiten ambas comprobaciones y síntesis con tickets nuevos. No se reintenta tras cancelación, cambio de banco o error de protocolo. La validación local precede a la cancelación. launch(signal) devuelve un openPairedWorker dedicado con el mismo saludo. Se cierra cada proceso antes de iniciar otro. Las ediciones pendientes sustituidas pueden omitirse. Las llamadas sustituidas fallan con AbortError y las vistas previas anteriores ya no se pueden guardar. Conserve la toma hasta que la última edición tenga éxito. Desconectar cancela la espera. Solo sin conexión.

`prepareCombined` · En modo editable se copian los cambios en memoria. run devuelve la misma vista previa que previewCombined. Solo un fallo de exchange con error.code igual a OSTF_TRANSPORT_LOST permite un reintento explícito. AbortError, respuestas inválidas y rechazos del motor son definitivos. Tras reiniciar el motor, verifique la misma revisión y repita la comprobación y la síntesis con tickets nuevos. Otra edición enviada o selección de revisión invalida el borrador. El ejemplo supone que el ticket 7 está libre.

`previewCombined` · Combine los movimientos anteriores con el tono de la misma revisión. Pase dos listas de 1 a 64 cambios cada una en boundaries y pitch. Ambos repartos requieren planes revisados y soporte para clip-point-cents/2. Reserve cuatro tickets consecutivos para una comprobación y una síntesis por pares. Si currentFrame o currentCents está desactualizado, se rechaza todo antes del envío. Guarde la vista previa conjunta solo si tiene éxito. En caso de error conserve la revisión seleccionada.

`previewBoundary` · Ambos repartos revisados deben compartir los identificadores de eventos adyacentes y el límite actual. Use posiciones absolutas a 48 kHz que coincidan con un tick exacto y mantengan ambos eventos dentro del intervalo audible. Volver al cuadro original quita el ajuste. Pase un cambio o una lista de 1 a 64 límites distintos de varias voces. Todos los valores currentFrame se refieren a la revisión seleccionada. El lote usa cuatro tickets nuevos consecutivos. Los límites contiguos pueden rebasar posiciones anteriores juntos. Un duplicado, una posición obsoleta o una duración final no positiva invalida todo el lote. Guarde la vista previa con save(directory) y vuelva a abrirla antes de acumular cambios. Se rechazan posiciones obsoletas y cambios de ajustes de tono o pistas ajenas.

`previewPitch` · Consulte before.timing[voiceId] y after.timing[voiceId] por cantante. El intervalo absoluto a 48 kHz incluye startFrame y excluye endFrame. offsetFrames y frameCount ubican la parte del evento dentro del PCM solicitado. Si hay eventos recuperados, un cambio de nota asignada, intervalo o ajuste de límite durante la edición de tono produce changed phoneme timing. Sin plan de eventos en /4 no hay tiempos previos para comparar. Use estados revisados /4 o /5 con clip-point-cents/2 en ambos lados. Para quitar un ajuste envíe reset:true en lugar de cents. currentCents debe coincidir en ambos lados. Cero indica un valor de tono. El último restablecimiento elimina pitchEdit y conserva tiempos y cantantes. Tras reabrir puede volver a añadir ajustes. Use los nuevos resúmenes aunque el audio coincida con una toma anterior. Añada o sustituya ajustes sobre puntos existentes de la partitura hasta un total de 64 por reparto. En el primer ajuste currentCents es el valor original. readAuthoredPitchPoint(score, edit) devuelve songTick, interpolation y value o undefined si no hay coincidencia única. Un cambio de tempo por sí solo no crea un punto editable. La tabla indica posiciones absolutas. La interpolación lineal puede afectar a muestras anteriores. at indica ticks del clip. currentCents debe coincidir con ambas vistas. cents reemplaza el valor y expectedCents conserva el original. No se insertan ni eliminan puntos de la partitura. Se parte de la revisión seleccionada y se reservan cuatro números consecutivos. El host llama a exchange para comprobar pronunciación y luego sintetizar, con dos solicitudes y dos respuestas ordenadas por llamada. Un fallo conserva la sesión y una nueva vista o desconexión invalida la anterior. El candidato incluye request, pcm, receipt y before/after con bytes, sha256 y packets. La adopción es aparte. Se sintetizan todas las voces. El signo igual indica audio idéntico byte por byte.

`selectRevision` · Elija otra revisión verificada de la misma partitura. El host comprueba el cursor y entrega placement de --reopen, --undo o --redo con la solicitud, ambos estados y el audio mono float32 LE sin cabecera WAV. Una incoherencia conserva el editor anterior. Al aceptar se invalidan las llamadas y sesiones previas, se mantiene la numeración y se pasa a stored. Mantenga el WAV seleccionado hasta verificar la sesión nueva. Las llamadas sustituidas a reconnectBanks se rechazan con OSTF_STALE_RECALL tras la limpieza. La síntesis puede terminar. useEditor lo proporciona el host.

`reconnectBanks` · Use reconnectBanks para inicios simultáneos. Pase workerArgs de confianza sin registros de bancos. El host inicia un proceso privado con los registros verificados, limpia los inicios fallidos y devuelve {hello, exchange, close}. El controlador reserva dos números crecientes antes de esperar y cierra cada proceso devuelto, incluso uno sustituido. Un número antiguo no desconecta la sesión nueva. Al iniciar se comprueban de nuevo los archivos. Si falta uno se devuelve stored. Un archivo incorrecto o un inicio obsoleto rechaza la promesa. Mantenga el WAV hasta recibir editable de la llamada vigente. El host gestiona plazos y selección.

`remapBanks` · Elija absolutePath en el host. bankArgs es la lista plana de grupos --bank registrados por el host. Pase uno o más resúmenes guardados con sus rutas locales. Se comprueban solicitud, estados, partitura, alias y archivos elegidos (máximo 16 KiB cada uno). Se devuelve una lista nueva o se lanza una excepción sin cambiar la original. Pase cada argumento por separado a restartWorker del host. Nunca lea rutas locales de la partitura. Para trasladar otro banco use la lista devuelta. Conserve el WAV hasta validar ambas síntesis con accept. Este ejemplo de control no busca archivos, guarda rutas ni cambia cantantes.

`missingBanks` · En modo stored, showMissingBanks recibe una fila por resumen de archivo ausente. Cada fila contiene voicebank (id, version, sha256) del estado aprobado y uses (side, voiceId, route) de ambos repartos, al iniciar y tras el envío. Los campos originales side y voiceIds siguen indicando el primer fallo. Una lista vacía no garantiza la edición. Consulte mode y los diagnósticos iniciales mediante showRouteStatus del host. La tabla muestra cuatro usos de dos bancos, un uso pendiente y la recuperación completa.

`bank-digest-mismatch` · acceptOrKeep lanza una excepción si el resumen del banco no coincide. Consulte side y voiceIds en error.bankMismatch, conserve el WAV verificado y detenga la edición. La ausencia del primer banco no oculta una segunda respuesta inválida. Restaure el archivo aprobado antes de reintentar ambos lados con números nuevos. La tabla continúa la prueba inferior.

`acceptOrKeep` · Conserve el WAV aprobado si falta un banco tras el envío. acceptOrKeep indica el primer lado fallido y sus voces guardadas, incluso fuera de la selección de reproducción. No combine una mitad correcta con el archivo. Otros fallos lanzan excepciones. Tras restaurar el archivo llame a connect con nuevos números y repita ambas solicitudes. La tabla muestra dos reintentos en el mismo proceso tras retirar un archivo entre la lectura del mensaje y la resolución de rutas. El host aporta exchange y showMissingBanks.

`createTransitionRecallController` · Use un controlador por revisión verificada y serialice las reconexiones en el hilo de control. Llame a disconnect antes de reiniciar el motor, cambiar bancos o al fallar la comunicación. Conserve el WAV aparte. El host proporciona greetWorker y exchange. Cada connect reserva dos enteros seguros consecutivos y crecientes incluso si falta un banco. Se rechazan respuestas tardías, aceptación duplicada y ediciones de sesiones desconectadas. Si falla el inicio conserve el WAV. La prueba retiró el archivo alto, colocó otro con el resumen esperado original y restauró el correcto antes de reconectar. No se vigila el sistema de archivos.

`--reopen` · Abra la revisión actual sin mover el cursor. Conserve el WAV verificado y el JSON de posición de la salida estándar. La reproducción no necesita motor ni bancos. Para editar, pase la solicitud, ambos estados y la partitura como Buffer y el saludo del motor. Si faltan rutas o hay diferencias, stored incluye diagnostics.before y diagnostics.after para todas las voces guardadas. En pending envíe las dos solicitudes en orden y entregue solo sus respuestas a accept. Se verifican voces, tiempos y resumen de mezcla antes de editar gains, start48 o length48. Cada render parte de la solicitud abierta. Ante errores conserve el WAV y compruebe el cursor antes de adoptar cambios.

`--branch` · Tras deshacer, entregue la solicitud nueva y la lista ordenada de resúmenes con sus SHA-256 guardados por separado. El receptor verifica la mezcla contra la partitura y escribe otro historial hasta el índice actual más una revisión. Conserva los archivos. Adopte juntos historySha256, index y requestSha256 solo si el cursor y el resumen originales siguen vigentes. La nueva rama excluye el antiguo rehacer. El historial original sigue accesible con su resumen. El ejemplo rechaza desbordamientos, campos adicionales del historial y revisiones idénticas a la actual. El bloqueo del proyecto corresponde al host.

`--undo / --redo` · El host guarda por separado el SHA-256 de confianza del historial, el índice desde cero y el SHA-256 de la solicitud actual. Ordene de 2 a 64 revisiones de antigua a reciente (máximo 1 MiB). Sustituya los marcadores por SHA-256 hexadecimales en minúsculas de los bytes originales, con 1 a 64 recibos en orden. Para pcmSha256 use la mezcla float32 LE unida sin cabecera WAV. Pase ambos estados JSON, solicitud y partes del destino. Solo se verifica y restaura la revisión adyacente. Adopte su solicitud e índice tras el éxito si el cursor sigue vigente. Al editar tras deshacer descarte la rama futura y guarde el nuevo resumen. No se necesita modelo ni reproductor nativo. El host gestiona persistencia y concurrencia.

`--edit-mix` · Al sustituir un cantante también se pueden editar ganancia y fundido. A/B y C/D son los pares aprobados antes y después. Mantenga rutas, bloque, partitura y transporte. Solo se reutilizan partes con las mismas dependencias de ganancia, fundido y muestras utilizadas. Si edita por etapas, pase siempre la última solicitud, partes y resúmenes de confianza. Un resumen anterior puede fallar incluso con audio idéntico. La tabla suma los recálculos de dos y tres voces. Cambiar la ganancia principal, el cantante saliente del coro y el fundido (257 a 193) requirió 54 recálculos por etapas o 24 juntos. Coincidieron los resúmenes finales y las muestras WAV. Se excluye la síntesis y no se mide latencia.

`--edit-fade` · Copie la solicitud completa y cambie solo start48 o length48, o ambos, en muestras a 48 kHz. Conserve ambos estados aprobados, las partes originales y los resúmenes de confianza. El final es start48 + length48 − 1. Se reutilizan las partes completas hasta el inicio más temprano o desde el final más tardío, sin redondear la posición del host. Sin cambios se reutiliza todo. La tabla indica los índices recalculados (0–5) en la prueba. Una con los nuevos resúmenes. Se rechazan intervalos fuera de rango, longitudes inferiores a dos y otros cambios.

`--edit-singer` · Cambie el cantante saliente (A) o entrante (B) de voiceId con audio verificado. C y D son el nuevo par. Copie OLD.json y actualice solo beforeSha256 y afterSha256 con estados de confianza. Conserve la partitura, el intervalo y las otras voces enrutadas. Se comparan las muestras utilizadas, incluidas las vecinas de interpolación. El inicio usa solo A y el final solo B. Una con los nuevos resúmenes incluso si reutiliza audio. La tabla indica decisiones de mezcla medidas a 44,1, 48 y 96 kHz. La síntesis se realiza aparte.

`--edit-gains` · Modifique solo gains en una copia de la solicitud completa. Conserve la solicitud original, los estados, el audio numerado, los recibos y sus resúmenes de confianza por separado. Se comprueban todas las partes antes del procesamiento nativo. Solo se reutilizan las partes cuyos puntos float32 de todas las voces coinciden, incluidos los vecinos de interpolación. Mover un punto puede exigir recalcular. Consulte reuse.json en orden de reproducción y una con los nuevos resúmenes incluso si se reutiliza el PCM. Se editó el punto de la voz principal a 257 muestras del inicio en cada frecuencia. Se evita repetir la mezcla del audio ya sintetizado.

`--split / --join` · Use una solicitud completa de confianza y hasta 63 cortes absolutos del anfitrión en orden creciente, sin incluir los extremos. Cada corte inicia la parte siguiente. El emisor ejecuta el anfitrión por parte y guarda recibos .json y audio .f32le numerados en un directorio nuevo. Conserve por separado la salida correcta como una lista JSON UTF-8 de resúmenes fiables. Mantenga frecuencia, bloque, cantante y ganancias absolutas. El receptor comprueba la continuidad de 1 a 64 partes y la cobertura total antes de crear el WAV. No añada muestras de interpolación a 48 kHz. Lea first y partCount solo tras salir con código 0. El límite total es de 60 segundos.

`receive_transition.py` · Conserve los bytes de la salida estándar del proceso de confianza, incluido el salto final, y guarde por separado su SHA-256 al recibirlos. Pase ese resumen, la solicitud original y ambos estados aprobados. Python comprueba ganancias, cantantes, ID de solicitud, intervalo, longitud, resumen y muestras finitas. No requiere bancos, CLAP ni pistas individuales. Tras salir con código 0 coloque el WAV en first a la frecuencia rateHz indicada en la salida. El archivo no contiene silencio inicial ni posición. El resumen no acredita al remitente ni la calidad.

`render_transition.mjs` · Use una compilación y una solicitud de confianza en el hilo de control. Sustituya los marcadores por los resúmenes aprobados de cada estado. Cada directorio conserva su orden. Elija dos o tres ID en voiceOrder y uno para cambiar en voiceId. Las demás voces seleccionadas deben mantener asignación y PCM. Indique una curva por ID en posiciones absolutas del anfitrión. Se verifican estados y paquetes antes de procesarlos. Tras salir con código 0 sitúe el nuevo archivo mono float32 LE en first. La salida estándar identifica cantantes, solicitudes y resúmenes de plan y audio. El resumen incluye el bloque y las curvas float32 en orden de reproducción. No es una firma.

`--gain-transition` · Para un cambio de cantante añada transition.txt y replacement.pcm al ejemplo de ganancia. El anfitrión asigna el ID de voz a un índice desde cero. Prepare las dos tomas con el mismo intervalo. La CLI rechaza intervalos incompatibles y fundidos fuera del audio. Use posiciones absolutas a 48 kHz, con ambos extremos incluidos y al menos dos muestras. La curva smoothstep determina el peso del cantante entrante. Aplique después la misma ganancia de la voz a la frecuencia del anfitrión. Las otras voces se leen una sola vez. Mantenga los reproductores activos y use el nuevo archivo mono float32 LE solo tras salir con código 0.

`--gain-bus` · Asigne los ID de voz a archivos OSTFPCM1 numerados y curvas en el mismo orden. Prepare de 1 a 4096 posiciones absolutas estrictamente crecientes por voz en el hilo de control y mantenga el plan inmutable. Las ganancias finitas se interpolan linealmente y se mantienen los extremos. Un fallo de prepare invalida el plan. Reconstrúyalo al cambiar la frecuencia. El ejemplo de Windows admite 2 o 3 voces del mismo intervalo a 44100, 48000 o 96000 Hz, bloques de 1 a 512 y hasta 60 segundos cubiertos por la entrada y sus muestras de interpolación. Solo tras salir con código 0 sitúe el inicio del nuevo archivo mono float32 LE en FIRST. El anfitrión automatiza la ganancia sin registrar parámetros CLAP.

`VoiceBus<N>::mix_checked` · Tras una reproducción correcta, mezcle 2 o 3 canales mono con ganancias lineales finitas en bloques de 1 a 512 muestras. No hay limitador. Una suma no finita o fuera de float32 silencia el bus y señala la primera muestra absoluta afectada sin modificar las voces. Las ganancias o los intervalos no válidos devuelven invalid_group_or_range. Repita con datos válidos. pair.resolveMix informa del bus o del fundido de una voz sin atribuirlo a un cantante. En Windows x64 se provocaron 15 desbordamientos del bus y se recalcularon los bloques. Otros 15 informes de fundido fueron simulados.

`bindTransitionReports` · Para cada transición se comprueban ambos estados y los pares [voiceId, Buffer]. Deben coincidir el resumen de la canción, el intervalo de origen y el orden nativo. Con la misma voz y el mismo instante, el lado indicado determina singer.route, singer.binding, la solicitud y el PCM. Se rechazan mix y retained por ser ambiguos. Cree un enlace por transición. La prueba local verificó 90 fallos en cinco órdenes y tres frecuencias. Se conserva el lector de la voz entrante.

`offline-playback-report/1` · Pase el estado entrante aprobado y pares [voiceId, Buffer] en el orden real de reproducción. Se verifican los resúmenes y se fija el orden. Pase binding.runId al proceso de confianza. Tras salir con código 0, resuelva cada línea JSON entrante en voiceId, requestId y packetSha256. Se rechazan ejecuciones, índices e intervalos incorrectos. Cree otro enlace al reiniciar o cambiar las rutas. El identificador no autentica al emisor ni elimina duplicados. La prueba sin conexión inyecta fallos en la voz nueva con dos o tres reproductores sin modificar la ABI de CLAP.

`PlaybackReport` · Use render_checked para localizar el fallo o render para obtener solo un booleano. Si devuelve false descarte todo el bloque. El informe del llamador indica el primer tramo fallido [first, first + frames) a rate_hz. voice empieza en cero según el orden enviado. source distingue voz conservada, saliente, entrante y mezcla. sample es la primera posición absoluta no finita, incluida una muestra sin escribir, o -1 si falla el proceso. invalid_group_or_range devuelve el intervalo solicitado y voice -1. El éxito restablece none. Copie el informe antes de reutilizarlo y consulte la aceptación por separado con status(index).

`VoiceSequence` · A es la voz original y B la nueva. Aunque falle el bloque que contiene las tres primeras transiciones, se deciden todos los cambios vencidos. El material tardío no altera la tercera decisión. En 36200 se reanuda la voz aceptada y la cuarta transición queda pendiente hasta su turno. En Windows x64 se compararon la recuperación, la transición siguiente y el rebobinado con reproducciones independientes en 36 casos con dos y tres voces, tres frecuencias, tres fallos y dos estados de disponibilidad.

`render` · Si una voz falla, escribe menos muestras o devuelve un valor no finito, render devuelve false y silencia todos los canales, incluso el prefijo ya copiado. Descarte el bloque. Los cambios aceptados se mantienen. Este reproductor sin estado se reanuda en la posición absoluta siguiente. En Windows x64 se inyectaron los tres fallos en cada posición de dos y tres voces a 44,1, 48 y 96 kHz. Las 127 muestras posteriores al bloque fallido de 257 coincidieron con la reproducción normal. No se revierte el estado interno de motores externos.

Node verifica el estado y el OSTFP aprobado y entrega las pistas por ID de voz. El host C++ compara cada paquete con la toma revisada. Una reserva simultánea impide trasladar el reintento. Se conserva la sustitución aceptada. Tras cancelarla, el host elige explícitamente reproductores independientes para el audio guardado. Se rechazan un resumen incorrecto del archivo y PCM alterado. La prueba genera el valor de aprobación localmente. En producción debe proceder de una fuente de confianza. Host simulado Windows x64, 12 casos de 2/3 voces a 44,1/48/96 kHz, fundido idéntico incluso tras rebobinar.

El host puede trasladar un reintento sin iniciar tras late o cancelled a una posición normal posterior libre. Confirme toma, orden de voces y generación. Solo se permite un traslado desde cada posición sin crear otro reproductor. Se rechaza si hay una reserva de sustitución inmediatamente después del origen en el mismo instante. Un segundo fallo requiere retry_failed_voice para el nuevo fallo. Compruebe el estado de destino. Host simulado Windows x64, 18 casos de 2/3 voces a 44,1/48/96 kHz, PCM exacto incluso al rebobinar y recuentos de inicio, parada y destrucción verificados.

Solo start_failed indica el índice de voz desde cero. Mantenga el audio anterior y reintente con un paquete verificado en una posición normal posterior libre. Un fallo de preparación permite volver a intentarlo. La publicación consume el único reintento aunque se cancele o llegue tarde. Consulte status. El reinicio de los demás reproductores presupone este ejemplo sin estado. Host simulado en Windows x64, 15 fallos inducidos en todas las posiciones de 2/3 voces a 44,1/48/96 kHz. Coincidieron el PCM del fundido de referencia incluso al rebobinar y los recuentos de inicio, parada y destrucción.

Para cambiar un cantante o la afinación, entregue un paquete OSTFPCM1 con el mismo inicio y duración y un índice de voz desde cero. Solo se crea un reproductor. Los anteriores se conservan hasta el cierre y aumenta el uso de memoria. false conserva la selección y true mantiene la dependencia original. Si se cancela después la base, el estado es dependency_skipped. La tabla excluye la preparación inicial. El host simulado verificó 12 cadenas con casos tardíos y 12 casos de dependencia.

Use un solo hilo de control. Reserve hasta siete alternativas antes de reproducir. Cada edición de todas las voces ocupa la siguiente posición en el mismo instante. Si falta espacio, el paquete es inválido, falla la creación o vence el plazo, se conserva la selección anterior. El éxito confirma la reserva. Consulte status para comprobar el arranque y la aceptación. Los 12 casos simulados coincidieron con un fundido separado de PCM precargado, incluso al rebobinar. Sin prueba en una DAW real.

Antes de reproducir, llame a reserve_replacement justo después de programar el cambio. Ocupa una de ocho posiciones y copia el inicio y la duración del fundido anterior. Devuelve false si no hay cambios o no queda espacio. Solo se puede publicar tras cancelar el cambio anterior. Si no llega antes del primer bloque que lo necesita, siguen las voces activas. Las referencias conservan su índice original. En Windows x64 se simularon 18 casos con PCM preparado a 44,1/48/96 kHz, incluido el retroceso.

GroupHandoff y TrioHandoff detienen los reproductores entrantes en orden inverso cuando el hilo de audio detecta la cancelación. Si no se procesa otro bloque, llame a stop() en ese hilo. Conserve los objetos hasta que termine el hilo. En 18 simulaciones, cada reproductor entrante se detuvo una sola vez en el hilo de inicio, nunca entró en process() y se destruyó una vez. Las voces originales coincidieron con la referencia. Se usó PCM precargado sin medir la latencia del dispositivo.

Llame a start_group en el hilo de audio para un grupo preparado y detenido. Si falla un reproductor, se detienen de inmediato en orden inverso solo los iniciados en esa llamada. Se mantiene el grupo anterior. Destruya las instancias en el hilo de control tras finalizar el de audio. En 21 simulaciones de rechazo en Windows x64, el grupo rechazado no procesó audio, el PCM original coincidió al retroceder y cada instancia se destruyó una sola vez. No se probó una avería física.

Tras programar los cambios, el hilo de control puede consultar status(index). Un índice inexistente devuelve unscheduled. pending y deciding son provisionales. Aunque se publique el audio, el resultado es late si ya se necesitaba en un bloque anterior. accepted indica adopción, cancelled indica cancelación y dependency_skipped señala que faltó el cambio de origen. start_failed indica un fallo al iniciar el reproductor. La prueba retrasó la preparación de la voz intermedia ya sintetizada en la posición 1. Las decisiones se conservaron al retroceder a las tres frecuencias.

TrioSequence sigue el contrato de GroupSequence con tres voces en orden fijo. Programe hasta ocho cambios antes de reproducir. Tras revisar el nuevo cantante, verifique las dos pistas conservadas y sustituya solo la voz intermedia tomando como base la posición 0. Cancelar la posición 1 también omite la 3 que depende de ella. En Windows x64 se compararon cinco fundidos con tres versiones ya sintetizadas, con retrocesos y distintos tamaños de bloque.

[check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [renderWindows](../cast-worker.md#es)

TrioHandoff programa un cambio conjunto para tres voces en orden fijo. El anfitrión comprueba los identificadores y la revisión antes de entregar tres paquetes con igual inicio y duración. El fundido de 480 cuadros de origen cambió ambos coros sin alterar la melodía. Una entrega tardía o cancelada conservó las tres voces originales. Pasaron nueve simulaciones de dos hilos a 44,1/48/96 kHz. GroupHandoff y GroupSequence siguen siendo para dos voces.

--trio-seek-rate compara tres salidas CLAP con sus pistas completas. En /5 se cambió la disponibilidad de dos bancos entre solicitudes. La recuperación parcial, la pérdida y el intercambio simultáneo coincidieron en 6000 cuadros de origen por voz a las tres frecuencias. Sin prueba de dispositivo.

Cancele desde control una entrada de GroupSequence por índice desde cero antes de la decisión de audio. Si tiene éxito, seguirá omitida al retroceder. Un índice inválido, decidido o cancelado devuelve false. Las entradas dependientes se omiten sin sustituir su base. Las independientes conservan su horario. Mantenga los reproductores hasta detener y unir los hilos. Se probaron ocho entradas en bloques de 1, 257 y 512 fotogramas a las tres frecuencias.

En GroupHandoff, cancel() compite con el primer bloque que puede mezclar B. Si devuelve true, B queda excluido aunque switching() fuera true antes. False indica cancelación previa o cambio confirmado. Conserve ambos grupos hasta stop y la unión de hilos. No se interrumpe la síntesis ni se liberan reproductores. Use otro GroupHandoff para la siguiente edición. --recall-rate comprueba la cancelación antes de publicar, durante la carga y tras el arranque, y el rechazo tras el fundido.

En el hilo de control, entregue a joinTransportCast intervalos contiguos de la estación en orden de solicitud. Incluya held por parte para reutilizar estados y approved para audio verificado. Cada solicitud debe corresponder a sourceWindow. La muestra compartida se conserva una sola vez si coincide en todas las voces. Los huecos, diferencias o cambios de fuente invalidan el grupo. Se aplican los límites al conjunto. joinCast sigue sin admitir solapamientos.

Indique el primer fotograma absoluto y una cantidad positiva como enteros. Al convertir a 48 kHz, redondee el inicio hacia abajo y la última muestra hacia arriba, incluida. La muestra adicional solo sirve para interpolar. Se rechazan tiempos inválidos, frecuencias fuera de la tabla y ventanas fuente mayores de 60 s. --seek-rate lee Hz, inicio y cantidad de window.txt. Ambas selecciones coincidieron con la reproducción completa a las tres frecuencias en bloques de 1, 257 y 512 fotogramas.

La prueba --seek lee los dos pares indicados y exige que la región esté dentro de la toma completa y coincida muestra a muestra. Tras abrir la edición, con extended o alto en la voz inferior, ambas salidas CLAP coincidieron al saltar, reproducir la región aislada, volver al inicio y repetir. Solo se probó el anfitrión de prueba sin conexión.

Para cambiar una sola voz, entregue su paquete OSTFPCM1 y el índice del par del que se conserva la otra voz. Omitir base siempre selecciona el par inicial. El índice debe ser anterior y estar publicado. Si ese par llegó tarde se omite también el cambio dependiente. El anfitrión verifica identificadores, generación y dependencias. El reproductor compartido procesa una vez por segmento sin fundido. Tres cambios individuales y dos recuperaciones necesitaron 3 reproductores adicionales frente a 10. En cada frecuencia 4626 muestras conservadas coincidieron también con el original. Se midió la reproducción sin conexión, no el coste de síntesis.

Para repetir la misma toma elija el par inicial o un índice inferior ya publicado desde el hilo de control. Una fuente omitida tampoco se reproduce mediante referencias encadenadas. Se rechazaron índices inválidos, referencias futuras, duplicados y un noveno cambio. Si cambia la letra, afinación, dependencias u orden, entregue paquetes nuevos. Al alternar dos pares se pasó de 18 a 4 reproductores. El tamaño PCM calculado pasó de 8 333 280 a 1 851 840 bytes. No se midió la memoria del proceso. La prueba de ocho cambios usó pares preparados y la de cinco usó dos hilos.

Para varios cambios use GroupSequence con la preparación y el cierre de GroupHandoff. Antes de reproducir programe hasta ocho fundidos ordenados sin solapamiento, de al menos dos cuadros de origen. Un hilo de control entrega pares por índice desde cero en cualquier orden. Si falla la carga puede repetirla antes del plazo. El primer bloque que necesita el cambio decide su aceptación, incluso al saltar hacia delante. Retroceder no recupera un par tardío. Lea accepted y channel en audio y conserve los reproductores hasta detener y unir los hilos. Se probaron cinco cambios sin conexión, omitiendo el segundo y comparando ambas voces con un cálculo independiente. Tres cortes próximos prueban la división del bloque. Sin prueba de dispositivo ni escucha.

GroupHandoff permite un cambio por ejecución. Prepare A con defer=true y llame a start() para cada reproductor en el hilo de audio. Conserve A. Tras iniciar la reproducción, un hilo de control verifica generación y orden y entrega ambos paquetes B con igual inicio y longitud mediante publish. True indica preparación. Tras render correcto, switching() indica aceptación incluso antes del fundido. Lea channel(0) y channel(1) antes del siguiente bloque. Una entrega tardía no se activa al retroceder. Ejecute stop() y detenga A en audio. Espere al hilo antes de destruir en control. La prueba sin conexión con dos hilos reprodujo entre las cargas de B, rechazó datos truncados, inicios desplazados y entregas duplicadas y comprobó ambas llegadas. Usó PCM ya sintetizado, sin medir plazos físicos.

Use la misma frecuencia en ambas llamadas a replace_group. Se admiten 44100, 48000 (predeterminada) y 96000 Hz. GroupFade conserva inicio y duración en cuadros a 48 kHz. render recibe posición absoluta y cantidad en cuadros del anfitrión. Si las frecuencias difieren devuelve false. La tabla compara 2200 cuadros por voz con un cálculo independiente de interpolación y ganancia. Los cinco saltos de 257 cuadros y los tres tamaños de bloque coincidieron exactamente con la reproducción continua. Los WAV siguen a 48 kHz.

Prepare dos grupos de dos reproductores antes de reproducir y manténgalos intactos. Procese de 1 a 512 cuadros, divida en los saltos y descarte ambas salidas si recibe false. La prueba sin conexión en Windows x64 usó 1, 257 y 512 cuadros. Los WAV de 2 s cambian al segundo con igual ganancia. La tabla muestra la diferencia máxima entre muestras contiguas en 480 cuadros incluida la entrada. No se probaron los plazos del dispositivo ni la escucha. El cambio en parada se prueba aparte.

Con la reproducción detenida, candidate copia los paquetes del último ticket pendiente. El anfitrión ordena las voces por ID y serializa las solicitudes, cancelaciones y cambios. Cree una instancia nueva por voz. Si falla una carga, cancele el ticket y conserve el grupo anterior. Si todo sale bien, confirme el ticket tras sustituir el grupo. En Windows x64 a 48 kHz coincidieron 319 680 muestras. Quitar un byte o desplazar una muestra la segunda voz conservó ambas voces anteriores. Solo se probó el reproductor CLAP de ejemplo, sin cambios en vivo ni DAW comercial.

## zh

`candidate.save / --open-mix` · 把当前试听结果保存至新目录，包含 request.json、before.json、after.json、pins.json、0.json 和 0.f32le。元数据在合成时固定。拒绝过期试听或被修改的 PCM。仅在保存成功后采用该目录。单独保存返回的摘要，把前两个传给 --open-mix。Python 无需工作进程即可验证并导出单声道混音。重新编辑需要返回的位置 JSON、保存的请求和前后状态、原曲谱及匹配音源。目录不含曲谱、音源或独立声轨。两个声部都在片段内第 480 tick 修改试听值。

`worker.exchange(requests, secondReplyTimeoutMs, controls)` · 可在 controls.signal 中传入 AbortSignal。每对首条回复票号匹配时，同步回调 onFirstReply 仅提供 received 和 pendingTickets。AbortError 也包含这两个字段。发送前取消可保留连接。交换期间取消会终止专用进程并丢弃两侧回复。断开并关闭进程后，重新连接选定版本，使用新信号和新草稿编辑。已取消的草稿不能重试。交付后取消不影响该对结果。

`worker.exchange(requests, secondReplyTimeoutMs)` · 可选参数 secondReplyTimeoutMs（整数 1 至 2147483647）从首条完整回复票号匹配后开始计时。省略时仅使用整对时限。两者取先到者，收到部分行不会延长时限。超时时 OSTF_TRANSPORT_LOST 的 reason 为 timeout，提供 phase（hello、pair、second-reply 或 close）、limitMs、received 和 pendingTickets。丢弃两侧结果并关闭进程。仅在交换失败时重试草稿。1500 毫秒为测试设置。

`await recovery.close()` · 关闭面板时在音频线程外等待 close()。它只取消本次恢复，并等待所有待处理进程退出，包括延迟启动的进程。重复调用返回同一 Promise。关闭失败会报告 AggregateError。启动器一直不响应时，等待不会结束。继续操作请新建恢复对象。保留已保存音频和已确认的编辑状态。

`startWorker(registration, signal)` · 启动时将 signal 传给 openPairedWorker。控制器也将它传给 exchange。新请求通过校验后，控制器通知上一次恢复操作取消。忽略 OSTF_STALE_RECALL 并保留最新结果。即使启动器不支持取消，也应返回进程供控制器关闭。

`recovery.refresh(ticket, nativeDir, startWorker)` · 重新连接存储设备后，用新进程和两个连续的新票号主动复查已登记路径。文件缺失时返回保存的 PCM 和最新 missingBanks。内容不符时调用失败，可继续用 stored.readFrames(first, frames) 读取已保存音频。

`stored.bankRecovery(registration)` · 每个选定版本使用主机可信注册参数创建一个恢复对象。调用 restore(locations, ticket, nativeDir, startWorker)，传入已保存 SHA-256 到主机绝对路径的 Map。每步使用两个连续的新票号，控制器负责关闭进程。复用同一对象可保留已核验路径。registration() 返回注册参数副本。失败时保留此前的路径。全部音源就绪并核验重新合成的混音前，可继续使用整个已保存混音。路径不会写入曲谱。

`stored.recall(hello, ticket, nativeDir, exchange)` · 每次使用两个连续新票号。存储和可编辑结果都包含首个请求号 recallTicket 和 isCurrent()。应用排队结果前立即检查。预留新票号、断开连接或切换版本后返回 false。预留前拒绝的请求不影响结果。该检查不监控音源文件变化。对同一版本重复请求时，旧票号、无效握手或绑定不符会在占用票号前被拒绝，保留进行中的恢复或编辑状态。即使在取消回调中发出请求，也优先处理最新有效请求。重叠请求应使用不同的专用进程。向工作进程转发 exchange 第三个参数中的 controls.signal。选择已核验的其他版本、开始新的恢复或断开连接都会中止旧操作并返回 AbortError。即使连接忽略信号，迟到的回复也会被丢弃。主机须另行关闭进程。版本验证失败不会中断当前恢复。握手时发现已核验标识的音源缺失，无需发送请求，返回完整的已验证混音，phase 为 hello。握手后缺失则核验两侧回复，返回完整混音，phase 为 render。通过 missingBanks 查看音源和受影响声部。绑定不符、未注册路由、过期回复和通信故障均报错。恢复相同音源后用新票号再次调用 recall。仅在重新合成的混音一致后开放编辑。进程由主机管理。

`stored.readFrames(first, frames)` · 从主机绝对帧位置读取已验证混音范围内的正整数帧，每次返回新的单声道 float32 LE Buffer。音源缺失或重新连接时无需合成即可读取。missingBanks 标明切换前后、声部、路由及保存的音源标识。重新编辑前必须匹配音源并核验重新合成的音频。选择其他版本会使旧读取器失效。每次读取都分配内存，请在音频回调之外使用。

`selectRevisionAndWait` · 传入已核验的回执及对应的请求、两侧状态和 PCM。验证失败时保留当前试听。验证通过后取消最新试听，等待其进程退出，再返回已保存混音的副本及帧位置。成功后再连接。重新选择版本、断开或连接均使旧等待失效。关闭失败时返回错误，所选版本保持存储模式。不等待主机独立运行的其他进程。

`openPairedWorker(child, timeoutMs, startupSignal)` · 每次启动（包括重试）时将 launch(signal) 的信号传入可选参数 startupSignal。等待握手时若被新编辑替代，先关闭专用进程再返回 AbortError。启动选项无效时也会终止该进程。握手完成后使用 exchange 的 controls 取消。主机使用可信程序和参数启动专用子进程，以三个管道交给适配器管理。在 finally 中等待 worker.close() 完成。按票号递增顺序每次发送一对请求。每行 UTF-8 JSON 请求上限为 4 MiB，回复为 8 MiB。握手、每对请求和关闭的默认时限分别为 180 秒。断连时丢弃整对结果。完整但无效的回复和主动取消均不重试。测试在收到首个合成回复后终止专用 CPython 进程。

`latestSinger(hello, ticket, change, nativeDir, launch)` · 可更改过渡声部切换前（before）或切换后（after）的歌手。current 须提供所选版本对应侧完整的 route 和 binding，selection 须匹配握手中另一已注册音源。两侧绑定必须不同。两侧均须有已审核的音素计划，并预留四个连续票号。校验发音时间、音高调整和其他声部音频。与 latestCombined 共用试听队列。要保留未保存的修改，请通过 latestCombined 传入 singer 和 boundaries、pitch 中的至少一项。相对所选版本重新提交全部所需修改。歌手仅在指定侧更换，发音和音高修改应用于两侧。previewCombined 和 prepareCombined 也接受这一结构。握手不同须重新审核。

`latestCombined(hello, ticket, changes, nativeDir, launch, options)` · 连续编辑时提交相对选定版本的全部修改。默认预留四个连续新票号。options.retryTransport 为 true 时即使首次成功也预留八个。仅在交换出现 OSTF_TRANSPORT_LOST 时自动重启一次。关闭旧进程后核验新握手，使用新票号重新预检并合成两侧。取消、音源变更和协议错误均不重试。本地验证后才中止旧合成。launch(signal) 返回握手信息一致的专用 openPairedWorker。控制器先关闭旧进程再启动下一个，等待时已被替代的编辑可跳过启动。被替代的调用返回 AbortError，旧试听结果不能保存。最新试听成功前保留选定版本。断开连接也会取消待处理工作。仅限离线。

`prepareCombined` · 在可编辑状态下将修改复制到内存。run 返回与 previewCombined 相同的试听结果。仅当 exchange 失败且 error.code 为 OSTF_TRANSPORT_LOST 时，主机可显式重试一次。AbortError、无效回复和引擎拒绝均不可重试。重启工作进程后重新核验同一版本，再用新票号重新预检并合成。发送其他编辑或重新选择版本会使草稿失效。示例假设票号 7 可用。

`previewCombined` · 以上述 moves 和同一版本的音高调整进行联合试听。boundaries 和 pitch 各传入 1 至 64 项。两侧都需要已审核的音素计划和 clip-point-cents/2 支持。预留四个连续票号，两侧一起预检一次、合成一次。currentFrame 或 currentCents 过期时，发送前拒绝全部修改。成功后保存联合试听结果，失败时保留当前版本。

`previewBoundary` · 两个已审核的配唱方案必须具有相同的相邻事件 ID 和当前边界。使用 48 kHz 绝对帧，位置须精确对应曲谱 tick，且两个音素均须在请求区间内保留可听部分。回到原始位置即可移除调整。可传入单项调整或含 1 至 64 个不同边界的跨声部数组。全部 currentFrame 均以同一选定版本为准，整批使用四个连续的新票号。相邻边界可一起移过原位置。重复项、过期位置或调整后时长非正会导致整批被拒绝。用 save(directory) 保存试听结果，重新打开后再叠加修改。当前位置过期、音高覆盖变化或其他声部音频变化都会被拒绝。

`previewPitch` · 通过 before.timing[voiceId] 和 after.timing[voiceId] 查看切换前后每位歌手的音素。48 kHz 绝对帧区间包含 startFrame，不含 endFrame。offsetFrames 和 frameCount 标明请求的 PCM 中的偏移和长度。若已恢复音素事件，编辑音高时改变音符关联、发音区间或边界调整会触发 changed phoneme timing 并被拒绝。没有事件计划的 /4 无法比对之前的时间。两侧使用已审核的 /4 或含 clip-point-cents/2 的 /5 状态。要清除覆盖值，用 reset:true 代替 cents，currentCents 须与两侧当前值一致。数值零表示音高值。清除最后一个覆盖值后移除 pitchEdit，保留发音时间和歌手选择。重新打开后仍可添加覆盖值。即使音频与旧版本相同也应使用新保存的摘要。可在曲谱已有点上增加或修改试听覆盖值，每侧总计最多 64 点。首次覆盖时 currentCents 为曲谱原值。readAuthoredPitchPoint(score, edit) 返回 songTick、interpolation 和 value，无法唯一匹配时返回 undefined。仅因速度变化而分割的插值位置不可编辑。表中为绝对帧位置，线性插值可影响之前的采样。at 为片段内的 tick。currentCents 须与两侧试听值一致。cents 为替换值，expectedCents 保留原曲谱值。不支持增删曲谱点。每次以所选版本为基准，预留四个连续请求号。宿主的 exchange 先检查发音再合成，每次接收两个请求并按序返回两个响应。失败保留原编辑状态，新试听或断开使旧响应失效。候选结果含 request、pcm、receipt，以及分别含 bytes、sha256 和 packets 的 before 和 after。采用另行处理。两侧均重新合成全部声部。等号表示未编辑声部的音频逐字节一致。

`selectRevision` · 选择同一曲谱的另一已验证版本。宿主先核对历史位置，传入 --reopen、--undo 或 --redo 返回的 placement 及对应请求、前后状态和不含 WAV 头的单声道 float32 LE 音频。若不匹配则保留原编辑会话。成功后旧请求和旧编辑会话失效，继续使用递增编号并进入 stored。新会话通过验证前保留所选 WAV。过期的 reconnectBanks 在清理后以 OSTF_STALE_RECALL 拒绝。合成进程仍可能完成计算。useEditor 由宿主提供。

`reconnectBanks` · 启动过程重叠时使用 reconnectBanks。workerArgs 为宿主提供的可信启动参数，不含音源注册。宿主使用带摘要的注册参数启动专用进程，清理启动失败的进程，成功时返回 {hello, exchange, close}。控制器在等待启动前预留两个递增编号，关闭所有返回的进程，包括已过期的进程。旧编号不会断开新会话。参考进程启动时再次核对文件。文件缺失时返回 stored，文件内容不符或启动结果过期时 Promise 被拒绝。最新调用返回 editable 前保留已确认 WAV。超时和界面选择由宿主管理。

`remapBanks` · 通过宿主文件选择器指定 absolutePath。bankArgs 是宿主管理的现有 --bank 参数组的一维数组。提供一组或多组已保存摘要和本地路径。核对请求、前后状态、曲谱、别名和选中的文件（每个最多 16 KiB）。成功返回新参数数组，失败抛出异常，原数组保持不变。通过宿主的 restartWorker 逐项传递参数。不要从曲谱读取本地路径。继续迁移其他音源时使用返回的数组。两份合成结果通过 accept 前保留 WAV。此控制线程示例不搜索磁盘、不保存路径、不更换歌手。

`missingBanks` · 在 stored 模式下，showMissingBanks 按缺失文件摘要列出音源。每项包含已确认状态中的 voicebank（id、version、sha256）和切换前后的 uses（side、voiceId、route）。启动时与发送后均可用。原有 side 和 voiceIds 仍指首次失败的回复。列表为空不代表可以编辑，请检查 mode 并通过宿主的 showRouteStatus 查看启动诊断。表中两个音源的缺失使用位置由四处减至一处，随后全部恢复。

`bank-digest-mismatch` · 音源摘要不符时 acceptOrKeep 抛出异常。检查 error.bankMismatch 中的 side 和 voiceIds，保留已验证 WAV 并停止编辑。第一侧音源缺失不会掩盖第二侧的无效回复。恢复已确认文件后，用新编号重试两侧。表中为下方音源移除试验的后续步骤。

`acceptOrKeep` · 发送后发现音源缺失时保留已确认的 WAV。acceptOrKeep 返回首先失败的一侧和已保存声部 ID，包括播放范围外的声部。不要混合成功的一侧与存档音频。其他失败仍抛出异常。恢复文件后用新编号调用 connect 并重新提交两份请求。表中为读取消息后、解析路由前移走测试文件并在同一进程中重试的两例。exchange 和 showMissingBanks 由宿主提供。

`createTransitionRecallController` · 每个已验证版本使用一个控制器，在控制线程上依次重连。重启工作进程、更换音源前或通信失败时调用 disconnect，另行保留 WAV。greetWorker 和 exchange 由宿主提供。即使缺少音源，每次 connect 也会预留两个连续递增的安全整数请求号。拒绝迟到的回复、重复接收和断开后旧会话的编辑。启动失败时保留已存音频。测试移走 alto 文件，使用原摘要检查同一路径的另一音源，再放回原文件并重连。不含文件自动监视。

`--reopen` · 打开当前版本而不移动索引，保留已验证的 WAV 和标准输出的位置 JSON。播放无需合成进程或音源文件。重新编辑时将原请求、前后状态和曲谱作为 Buffer 传入，并提供工作进程的初始响应。音源未注册或不匹配时返回 stored，diagnostics.before 和 diagnostics.after 包含全部已保存声部。pending 时按顺序发送两个请求，仅将对应回复交给 accept。控制端验证各声部音频、时间和混音摘要后才能修改 gains、start48 和 length48。每次 render 均以重新打开的请求为基准。出错时保留 WAV，采用前复查历史位置。

`--branch` · 撤销后编辑时，提供新请求、按序排列的摘要列表文件和分别保存的 SHA-256。接收端核对曲谱及新混音，将当前位置及之前的历史加上新版本写入独立文件。保留原文件。仅当宿主的原始位置与历史摘要仍匹配时，才一起采用返回的 historySha256、index 和 requestSha256。新分支无法重做原来的版本。原历史仍可用原摘要读取。离线示例拒绝超出容量、历史含额外字段以及与当前版本完全相同的记录。工程锁由宿主管理。

`--undo / --redo` · 宿主单独保存可信的历史 SHA-256、从零开始的索引和当前请求 SHA-256。按时间顺序列出 2 至 64 个版本，历史文件不超过 1 MiB。用原始文件字节的 SHA-256 小写十六进制值替换占位符，pins 按编号列出 1 至 64 份回执摘要。pcmSha256 对应拼接后不含 WAV 头的 float32 LE 数据。传入目标版本的两份状态 JSON、请求及分段音频。仅验证并恢复相邻目标。成功后确认宿主位置仍未变化，再采用目标请求及返回的索引。撤销后重新编辑时丢弃后续分支并保存新历史摘要。无需歌手模型或原生播放器。持久化及并发由宿主管理。

`--edit-mix` · 更换歌手时可同时编辑增益和渐变。A/B 和 C/D 分别为编辑前后已确认的音频对。保持路由、块长、曲谱和播放参数不变。仅当整段的增益依赖、渐变和所用采样均未变化时才复用。分步编辑时，每次使用上一步的请求、分段音频和可信摘要。即使音频相同，旧摘要也可能失效。表中为两声部和三声部合计的分段重算次数。修改主唱增益、淡出端合唱歌手和渐变长度（257 到 193），分步需 54 次，合并需 24 次。最终摘要与 WAV 采样一致。不计歌声生成，未测延迟。

`--edit-fade` · 复制完整请求，仅修改以 48 kHz 帧计的 start48 或 length48，也可同时修改两者。保留两份已确认的状态、原分段音频和可信摘要。终点为 start48 + length48 − 1。比较宿主时间时不取整，完整处于较早起点及之前或较晚终点及之后的区间可复用。无变化时全部复用。表中列出测试中重新处理的分段编号（0–5）。请用新摘要拼接。拒绝越界、长度小于两帧及同时更改其他字段。

`--edit-singer` · 用已确认的音频更换 voiceId 淡出端（A）或淡入端（B）的歌手。C 和 D 为新组合。复制 OLD.json，仅根据可信状态更新 beforeSha256 和 afterSha256。保持曲谱、音频范围及其他播放声部不变。逐段比较实际参与混音的源采样，包括插值所需的邻点。渐变起点仅使用 A，终点仅使用 B。复用音频也要用新摘要拼接。表中为 44.1、48 和 96 kHz 下实测的混音决策。歌声合成另行进行。

`--edit-gains` · 复制完整请求，仅修改 gains。保留原请求、状态、编号音频、回执及单独保存的可信摘要。在调用本机宿主前验证全部区间。仅当所有声部影响该段的控制点时间与 float32 增益均一致时才复用，包括插值所需的相邻点。移动控制点可能导致保守重算。按播放顺序查看 reuse.json。即使复用 PCM，也应使用新摘要拼接。测试在各采样率下修改了距起点 257 帧的主唱增益点。节省的是已合成音频的混合处理。

`--split / --join` · 使用一份可信的完整请求。在区间内部按严格递增顺序指定最多 63 个宿主绝对帧作为下一段起点。发送端逐段调用宿主，在新目录中写入编号的 .json 回执及 .f32le 音频。成功后将标准输出的回执摘要数组单独保存为可信 UTF-8 JSON。各段采样率、块长、歌手及绝对增益曲线保持一致。接收端检查 1 至 64 段是否连续且覆盖整个请求，再创建 WAV。不附加 48 kHz 插值所需的相邻样本。退出码为 0 后读取 first 和 partCount。总长度不超过 60 秒。

`receive_transition.py` · 接收可信渲染进程的标准输出时，保留包括末尾换行的原始字节并单独保存 SHA-256。向 Python 接收端提供该摘要、原始请求和两个已批准的状态文件。校验实际增益曲线、歌手设置、请求 ID、区间、PCM 长度与摘要及样本有限性。无需声库、CLAP 或分声部文件。退出码为 0 时，按标准输出的 rateHz 将新 WAV 放在 first。文件不添加前置静音，也不嵌入位置。摘要不能认证发送者或保证音质。

`render_transition.mjs` · 在控制线程使用可信构建和请求。将占位符替换为独立批准的状态摘要。两个目录可采用不同保存顺序。用 voiceOrder 选择两个或三个声部，用 voiceId 指定一个更换歌手的声部。其他选中声部的歌手设置和 PCM 必须一致。每个 ID 对应一条以宿主绝对帧为单位的音量曲线。先校验状态和所选音频，退出码为 0 后将新建单声道 float32 LE 文件放在 first。标准输出提供歌手、请求、计划和音频摘要。计划摘要包含块长及按播放顺序排列的 float32 增益，不是数字签名。

`--gain-transition` · 若要切换一次歌手，在音量示例中添加 transition.txt 和 replacement.pcm。宿主将声部 ID 映射到从零开始的处理序号。切换前后准备相同源区间，命令行拒绝区间不一致或超出音频范围的淡化。使用 48 kHz 绝对帧，含两个端点，至少两帧。用 smoothstep 改变新歌手权重，再对混合后的声部应用同一条宿主采样率音量曲线。其他声部仅读取一次。播放期间保留所有播放器。仅在退出码为 0 时使用新建的单声道 float32 LE 文件。

`--gain-bus` · 按相同顺序将声部 ID 对应到编号的 OSTFPCM1 文件和音量曲线。在控制线程中为每个声部准备 1 至 4096 个严格递增的宿主绝对帧位置，播放时保持计划不变。有限线性增益按直线插值，范围外保持端点值。prepare 失败后计划失效。采样率变化时需重建。Windows 示例支持区间一致的两个或三个声部、44100、48000 或 96000 Hz、每块 1 至 512 帧。输入需覆盖插值所需的相邻样本，最长 60 秒。仅当退出码为 0 时将新建的单声道 float32 LE 文件起点放在 FIRST。由宿主控制音量，未注册 CLAP 增益参数。

`VoiceBus<N>::mix_checked` · 成功播放后，以有限线性增益将两个或三个声部按 1 至 512 帧混合为单声道，不限幅。若总和非有限或超出 float32 范围，仅将总线静音，保留各声部并报告首个异常绝对帧号。无效增益或区间返回 invalid_group_or_range。使用有效输入重新计算。pair.resolveMix 处理总线或声部内交叉淡化异常，不归因于某位歌手。在 Windows x64 上播放后注入 15 次总线溢出并重新计算相同区间。另有 15 条声部内混合诊断使用模拟数据。

`bindTransitionReports` · 每次切换均需校验双方保存状态与 [voiceId, Buffer] 数据对。歌曲摘要、源区间和实际处理顺序必须一致。即使声部与时间相同，也按报告的切换方向确定 singer.route、singer.binding、合成请求和 PCM。mix 和 retained 无法唯一确定一方，因此拒绝。每次切换都要重新绑定。本地以五种顺序和三种采样率验证了 90 个故障。原有只处理切入方的接收示例仍可使用。

`offline-playback-report/1` · 传入已批准的切入状态以及按实际处理顺序排列的 [voiceId, Buffer]。校验数据包摘要后固定顺序，将 binding.runId 传给可信子进程。仅在退出码为 0 时逐行解析切入诊断 JSON，得到 voiceId、requestId 和 packetSha256。拒绝不匹配的运行标识、序号和区间。重新启动或更改路由时重新绑定。运行标识不能验证发送者身份或去重。本离线示例在两个或三个播放器更换歌手时注入故障，不修改 CLAP ABI。

`PlaybackReport` · 需要定位故障时使用 render_checked，原 render 仍可用。返回 false 时丢弃整个块。调用方提供的 report 按 rate_hz 标识首个失败区间 [first, first + frames)。voice 为传入声部顺序中从零开始的序号。source 区分保留、切出、切入和混合。sample 为首个非有限值的绝对帧号，包括未写入的样本。处理失败时位置未知，返回 -1。invalid_group_or_range 返回请求区间及 voice -1。成功后重置为 none，请在复用前复制。另用 status(index) 查询切换是否被接受。

`VoiceSequence` · A 为原歌手，B 为新歌手。即使包含前三次切换的块失败，仍会判定所有已到期的切换，迟到的素材不能改变第三次判定。在 36200 处按已接受的歌手恢复，第四次切换保留到预定时间。Windows x64 下测试双声部与三声部、三种采样率、三种故障及两种就绪状态，共 36 种组合。恢复、下一次切换及回跳的输出均与单独播放的结果比对。

`render` · 任一声部处理出错、写入不完整或输出非有限值时，render 返回 false，并将所有声部输出清零，包括切换前已复制的部分。宿主应丢弃该块。已接受的切换保持有效，此无状态播放器从下一绝对帧恢复。在 Windows x64 上以 44.1、48、96 kHz 对双声部和三声部的每个位置分别注入三种故障。失败的 257 帧之后，接下来的 127 帧与正常播放一致。不回滚外部引擎的内部状态。

Node 验证保存状态与获批的 OSTFP，按声部 ID 交付音轨。C++ 宿主逐字节对照已核实的录音。同一时刻有替换预留槽时禁止移动重试。若替换已生效则保留，取消后由宿主明确选择独立播放器播放保存音频。归档摘要错误或 PCM 改动均拒绝。测试在本地生成批准值，实际应用需另行提供可信值。Windows x64 模拟宿主测试二声部与三声部、44.1/48/96 kHz 共 12 种情况，回退后仍与参考淡化逐样本一致。

遇到 late 或 cancelled 时，宿主确认仍需同一录音、声部顺序和编辑版本后，可将未启动的重试明确移至后续空闲普通槽位。每个来源只能转移一次，不额外创建播放器。若来源后紧跟同一时间的替换预留槽则拒绝转移，以避免重复使用。第二次启动失败时，对新的失败调用 retry_failed_voice。转移后仍需检查目标状态。Windows x64 模拟宿主在 44.1/48/96 kHz 下测试二声部与三声部共 18 种情况，含回退的 PCM 与参考一致，并核对了启动、停止和销毁次数。

仅 start_failed 返回从零开始的失败声部序号。继续播放原音频，在后续空闲普通槽位用一个已核实的数据包重试。准备失败可以再试。发布后即使用时过长或被取消，也会用完该次失败唯一的重试机会。用 status 确认是否采纳。其他播放器能重启依赖本示例的无状态设计。Windows x64 模拟宿主在 44.1/48/96 kHz 下对二声部和三声部的各个位置注入 15 次启动失败。含回退的 PCM 与参考淡化一致，启动、停止和销毁次数符合预期。

更换单声部歌手或音高时，传入起点与长度不变的 OSTFPCM1 数据包和从零开始的声部序号。每次只新建一个播放器。旧槽位保留播放器直到结束，内存占用会增加。返回 false 时保留上次选择，返回 true 时继承原有依赖。之后若取消来源，状态为 dependency_skipped。表中数量不含初始准备。模拟宿主验证了含超时的 12 组连续编辑和 12 组依赖场景。

在单个控制线程上操作，播放前最多预留七次替换。每次全声部编辑使用同一时刻的下一槽位。槽位耗尽、数据无效、实例创建失败或超时都保留上次选择。成功仅代表已排队，启动失败或采纳结果请查看 status。上表 12 种模拟情形使用预载 PCM，与单独的淡化处理逐样本一致，包括回退。未测试真实 DAW。

播放前，在安排可能需要替换的编辑后立即调用 reserve_replacement。它占用八个位置中的一个，沿用前一项的开始时间和淡化长度。没有前项或已满时返回 false。只有成功取消前一项后才可提交新音频。错过首次需要该音频的块时，继续播放当前声部。原有引用仍指向原编号。Windows x64 使用预先合成的音频，在 44.1、48、96 kHz 下验证了含回退的 18 种情况。

GroupHandoff 和 TrioHandoff 在音频线程检测到取消时逆序停止待切换的播放器。若不再处理音频块，请在音频线程调用 stop()。控制端须保留所有对象直到线程结束。18 项模拟测试中，每个待切换播放器均在启动线程上停止一次，未进入 process()，仅销毁一次。原声部均与参考音频一致。测试使用预加载 PCM，未测量实际设备延迟。

在音频线程中对已准备且停止的组调用 start_group。若启动失败，仅逆序停止本次已启动的播放器，原组继续播放。等待音频线程结束后由控制线程销毁实例。Windows x64 参考宿主模拟了 21 种启动失败。被拒绝的组未处理音频，回退后仍与原 PCM 一致，每个被拒绝的实例仅销毁一次。未测试实际设备故障。

安排切换后，控制线程可通过 status(index) 查询结果。索引越界返回 unscheduled，pending 和 deciding 表示尚未确定。即使提交成功，错过首次需要该音频的块仍返回 late。accepted 表示已采用，cancelled 表示已取消，dependency_skipped 表示因依赖项不可用而跳过。start_failed 表示播放器启动失败。测试使用预先合成的中声部音频，故意推迟第 1 项的准备完成时间。三种采样率下回退后均保持原判定。

TrioSequence 沿用 GroupSequence 的控制和音频流程，按固定顺序处理三个声部。播放前最多安排八次切换。更换歌手后重新预检，确认主旋律和低声部音频一致，再以第 0 项为基础仅替换中声部。取消第 1 项后，依赖它的第 3 项也会跳过。Windows x64 模拟测试使用三份预先合成的音频，对比五次淡化的计算结果，包括回退和改变块大小。

[check_cast_trio_recall.mjs](../../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [renderWindows](../cast-worker.md#zh)

TrioHandoff 按固定顺序一次切换三个声部。宿主先核对声部标识和编辑版本，再提交起点和长度相同的三个音频包。以 48 kHz 为基准的 480 帧交叉淡化同时改变两个和声音高，主旋律不变。迟到或取消时保留原三个声部。44.1、48、96 kHz 的九项双线程模拟测试均通过。GroupHandoff 和 GroupSequence 仍用于双声部。

--trio-seek-rate 将三个 CLAP 输出逐声部与完整播放比较。/5 离线测试在请求之间改变两个文件音源的可用性。部分恢复、新增缺失和同时互换时，三种采样率下每声部均匹配 6000 源帧。未测试实际音频设备。

在音频线程决定前，控制线程可按从零开始的编号取消 GroupSequence 预约。成功后即使回退也跳过该项。越界、已决定或已取消时返回 false。依赖该项的复用或单声部替换直接跳过，不另选基础音频。独立后续预约时间不变。保留播放器直到停止并等待线程结束。上例八项在三种采样率下均测试了 1、257、512 帧分块。

在控制线程调用 GroupHandoff 的 cancel()，与首个可混入 B 的处理块竞争。返回 true 时，即使上一块 switching() 为 true，之后也不会播放 B。false 表示已取消或切换已确定。取消不会中断合成或释放播放器。保留两组直到 stop 并等待线程结束。下一次编辑使用新的 GroupHandoff。--recall-rate 验证了发布前、加载中、启动后取消及淡化完成后拒绝取消。

在控制线程按请求顺序将连续的主机区间交给 joinTransportCast。复用状态时为每段提供 held，使用已验证的保存音频时提供 approved。每段必须符合 sourceWindow。插值共用的一个采样点须在各声部均一致，只保留一次。缺段、采样不符或音源改变会拒绝整组。合并后仍受总长度限制。joinCast 仍不允许重叠。

输入主机绝对起始帧和正帧数，均为整数。换算到 48 kHz 后，起点向下取整，最后一个采样点向上取整并包含在内。额外采样仅用于线性插值，不延长播放。无效时间、表外采样率及超过 60 秒的源区间会抛出异常。--seek-rate 从 window.txt 读取 Hz、起点和帧数。两组音源在三种采样率、1、257、512 帧分块下均与完整播放一致。

测试主机的 --seek 读取上述两对文件，要求区间位于完整音频内且采样一致。重新打开编辑结果后，下声部分别使用 extended 和 alto。定位播放、单独播放区间、回到起点及再次定位时，两路 CLAP 输出逐样本一致。仅在离线测试主机上验证。

单独更换歌手时，提交该声部的 OSTFPCM1 包和用于保留另一声部的组合序号。省略 base 始终使用初始组合。指定的序号必须更小且已提交。若来源未按时就绪，依赖它的切换也会跳过。主机在提交前核对声部标识、编辑版本及依赖。共享播放器每段仅处理一次，不施加淡化。五次切换包括三次单声部替换和两次组合复用，新增播放器由 10 个减少至 3 个。每个采样率另有 4626 个保留声部样本与原音频直接比对一致。此离线测试只测已合成音频的播放，未测合成负载。

重用相同合成结果时，在控制线程指定初始双声部或已提交的较小序号。未采用的来源即使通过多级引用也不会播放。无效序号、向前引用、重复提交和第九次切换均被拒绝。歌词、音高、依赖或声部顺序改变时请提交新音频。两组交替时播放器从 18 个降为 4 个，按 PCM 数据计算从 8,333,280 字节降至 1,851,840 字节。未测进程总内存。八次切换测试使用已准备的音频，另一次五项测试使用双线程。

多次切换使用 GroupSequence，初始双声部准备和线程结束流程同 GroupHandoff。播放前按时间顺序安排最多八段互不重叠的淡化，每段至少两个源帧。一个控制线程按从零开始的索引以任意顺序提交完整声部对，加载失败可在截止前重试。音频线程在首次需要新声音的块中决定是否采用，包括向前跳转。迟到的声音在回退后仍不采用。在音频线程读取 accepted 和 channel。停止并等待两个线程结束后再释放全部播放器。离线测试安排五次切换，跳过第二次，并与独立计算的双声部波形比较。三个紧邻的切换用于测试块拆分。未验证设备时限或听感。

GroupHandoff 每次播放支持一次切换。用 defer=true 准备并保留 A，在音频线程逐个调用 start()。播放开始后，单个控制线程核对编辑版本和声部顺序，通过 publish 一次提交与 A 起点和长度相同的两个 B 包。true 表示准备完成。render 成功后，switching() 表示已接受 B，即使淡化尚未开始。下一次调用前读取 channel(0) 和 channel(1)。迟到的 B 在回退后仍不会启用。在音频线程调用 stop() 并停止 A，等待线程退出后在控制端销毁。双线程离线测试在准备两个 B 声部之间执行播放，拒绝截断、起点偏移及重复提交，验证了按时与迟到两种情况。使用已合成的 PCM，未测硬件时限。

两次调用 replace_group 时使用相同的播放采样率，支持 44100、48000（默认）和 96000 Hz。GroupFade 的起点和长度按 48 kHz 源帧指定。render 的绝对起点和帧数按主机帧指定。采样率不一致时返回 false。上表将每声部 2200 帧与独立计算的插值和增益进行比较。五次跳转各 257 帧及三种块长的结果均与连续播放完全一致。比较用 WAV 仍为 48 kHz。

在播放前准备新旧各两个参考播放器并保持不变。每次处理 1 至 512 帧，在跳转处拆分。返回 false 时丢弃两个声部的输出。Windows x64 离线测试使用 1、257、512 帧。两个 2 秒 WAV 以相同增益在第 1 秒切换。表中为包含起点的 480 帧内最大相邻样本差。未验证设备时限或听感。下文的停止后切换另测。

停止播放后，candidate 复制最新待确认请求的音频包。宿主按固定声部 ID 顺序传递，串行处理请求、取消和切换。为每个声部新建实例。任一加载失败时取消请求，保留原有整组。全部成功后切换并确认请求。Windows x64、48 kHz 下共核对 319,680 个样本。第二声部少一个字节或偏移一帧时，两个声部都保留原音频。仅验证 CLAP 示例播放器，未验证实时切换或商业 DAW。
